// Search across all USAID rebuilds. tools/build.py puts `const SITES = [...]` above this text and writes
// public/search/search.js. Each rebuild is asked for its own matches (the count and the first five); nothing is
// indexed here. A rebuild that does not answer is listed with a link to its own search page.
(function () {
  "use strict";
  var form = document.getElementById("find");
  var input = document.getElementById("q");
  var status = document.getElementById("status");
  var out = document.getElementById("results");
  var TIMEOUT = 30000;
  // Each static index loads its own worker and files. Asking all of them at once left a visitor's browser unable to
  // finish most of them in time, so only a few are asked at once.
  var AT_ONCE = 6;
  var waiting = [], busy = 0;

  function next() {
    while (busy < AT_ONCE && waiting.length) {
      busy += 1;
      waiting.shift()();
    }
  }
  // Runs task(signal) when a place is free. Its time limit starts then, not while it waits its turn. A static search
  // index gives no sign when it hangs, so the limit is kept here.
  function queued(task) {
    return new Promise(function (yes, no) {
      waiting.push(function () {
        var ctl = new AbortController(), timer;
        var limit = new Promise(function (_, late) {
          timer = setTimeout(function () { ctl.abort(); late(new Error("timeout")); }, TIMEOUT);
        });
        Promise.race([task(ctl.signal), limit]).then(yes, no).then(function () {
          clearTimeout(timer);
          busy -= 1;
          next();
        });
      });
      next();
    });
  }

  function el(tag, attrs, kids) {
    var n = document.createElement(tag);
    Object.keys(attrs || {}).forEach(function (k) {
      if (k === "text") n.textContent = attrs[k];
      else n.setAttribute(k, attrs[k]);
    });
    (kids || []).forEach(function (k) { if (k) n.appendChild(k); });
    return n;
  }
  function num(n) { return n.toLocaleString("en-US"); }
  function plain(htmlText) {
    var d = new DOMParser().parseFromString(String(htmlText || ""), "text/html");
    return (d.body.textContent || "").replace(/\s+/g, " ").trim();
  }
  // An address in a rebuild's answer is used only if it is a path on this site: "/dec/doc/…", never another
  // site's address or a "javascript:" one.
  function sitePath(u) {
    return typeof u === "string" && u.charAt(0) === "/" && u.charAt(1) !== "/" && u.indexOf("\\") === -1 ? u : null;
  }
  function count(r) {
    if (r.total === null || r.total === undefined) return "many matches";
    if (r.capped) return num(r.total) + " or more matches";
    return num(r.total) + (r.total === 1 ? " match" : " matches");
  }

  function askJson(site, q, signal) {
    return fetch(site.json + "?q=" + encodeURIComponent(q), { headers: { Accept: "application/json" }, signal: signal })
      .then(function (res) {
        if (!res.ok) throw new Error("HTTP " + res.status);
        return res.json();
      });
  }
  function askPagefind(site, q, attempt) {
    // A browser remembers a module that failed to load, so a second try asks under a new address.
    return import(site.pagefind + (attempt ? "?retry=" + attempt : "")).then(function (pf) {
      return pf.search(q).then(function (s) {
        var hits = (s && s.results) || [];
        return Promise.all(hits.slice(0, 5).map(function (h) { return h.data(); })).then(function (top) {
          return {
            total: hits.length,
            results: top.map(function (d) {
              return { title: (d.meta && d.meta.title) || d.url, url: d.url, note: plain(d.excerpt) };
            })
          };
        });
      });
    });
  }

  function section(site, q, r) {
    var own = site.own ? site.own.replace("{q}", encodeURIComponent(q)) : site.home;
    var list = el("ol", {}, r.results.map(function (x) {
      return el("li", {}, [el("a", { href: x.url, text: String(x.title || x.url) }), x.note ? el("div", { "class": "meta", text: String(x.note) }) : null]);
    }));
    var all = r.total === null || r.total === undefined || r.capped || r.total > r.results.length;
    var more = el("p", { "class": "more" }, [
      el("a", { href: all ? (sitePath(r.more) || own) : site.home, text: (all ? "See all of them in " : "Open ") + site.name + " →" }),
      site.inside ? el("a", { href: site.inside.replace("{q}", encodeURIComponent(q)), text: "Search inside its documents →" }) : null
    ]);
    return el("section", { "class": "hit", "aria-labelledby": "h-" + site.key }, [
      el("h2", { id: "h-" + site.key }, [el("a", { href: site.home, text: site.name }), el("span", { "class": "count", text: count(r) })]),
      el("p", { "class": "what", text: "Searched: " + site.what + "." }),
      list,
      more
    ]);
  }

  function run(q) {
    out.textContent = "";
    if (!q) { status.textContent = ""; return; }
    document.title = q + " · Search · USAID, Rebuilt";
    status.textContent = "Searching " + SITES.length + " rebuilt sites…";
    var slots = SITES.map(function () { var d = el("div"); out.appendChild(d); return d; });
    var empty = [], failed = [], found = 0, done = 0;

    function finish() {
      done += 1;
      if (done < SITES.length) {
        status.textContent = "Searching… " + done + " of " + SITES.length + " rebuilt sites have answered.";
        return;
      }
      status.textContent = found
        ? "Matches in " + found + " of " + SITES.length + " rebuilt sites. Each shows its first five."
        : "No matches in any of the " + SITES.length + " rebuilt sites.";
      function listOf(title, sites, link) {
        if (!sites.length) return null;
        return el("div", { "class": "none" }, [
          el("h2", { text: title }),
          el("ul", {}, sites.map(function (s) {
            var own = s.own ? s.own.replace("{q}", encodeURIComponent(q)) : s.home;
            return el("li", {}, [document.createTextNode(s.name + " (searched: " + s.what + ")" + (link ? ". " : "")),
              link ? el("a", { href: own, text: "Search it directly" }) : null]);
          }))
        ]);
      }
      [listOf("No matches in", empty, false), listOf("Could not be searched just now", failed, true)].forEach(function (n) {
        if (n) out.appendChild(n);
      });
    }

    function ask(site, attempt) {
      return queued(function (signal) {
        return site.pagefind ? askPagefind(site, q, attempt) : askJson(site, q, signal);
      }).catch(function (e) {
        if (attempt) throw e;
        return ask(site, 1);
      });
    }

    SITES.forEach(function (site, i) {
      ask(site, 0).then(function (r) {
        if (r && Array.isArray(r.results)) {
          r.results = r.results.filter(function (x) { return x && sitePath(x.url); });
        }
        if (r && r.results && r.results.length) {
          found += 1;
          slots[i].appendChild(section(site, q, r));
        } else {
          empty.push(site);
        }
      }).catch(function () {
        failed.push(site);
      }).then(finish);
    });
  }

  var q0 = (new URLSearchParams(location.search).get("q") || "").trim();
  input.value = q0;
  run(q0);
  // The form is a plain GET to this page, so a search has its own address and the Back button works.
  form.addEventListener("submit", function (e) {
    var q = input.value.trim();
    if (!q) e.preventDefault();
  });
})();
