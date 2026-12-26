"""Re-check the PDFs the first playback test called not_available: what does Wayback actually serve?
Records class in wb_play_class: pdf (after un-gzipping), zip_office, html, other, empty, err, nf (404/403/410)."""
import sys,subprocess,http.client,ssl,gzip,zlib,threading,queue,time,re,tempfile,os
from urllib.parse import urlsplit,quote
PSQL="/opt/homebrew/opt/postgresql@16/bin/psql"
UA="WaybackMachineLabs-check/1.0 (Internet Archive)"
def sql(q,stdin=None):
    return subprocess.run([PSQL,"-d","usaid_rebuilt","-At","-F","\t","-v","ON_ERROR_STOP=1"]+(["-c",q] if stdin is None else []),input=stdin,capture_output=True,text=True,check=True).stdout
def get(url,ts):
    host="web.archive.org";path=f"/web/{ts}id_/{url}"
    for _ in range(6):
        try:
            c=http.client.HTTPSConnection(host,timeout=60,context=ssl.create_default_context())
            c.request("GET",quote(path,safe="/:?=&%@~+,;()$!*'#[]"),headers={"User-Agent":UA})
            r=c.getresponse();st=r.status;loc=r.getheader("Location") or "";ct=r.getheader("content-type") or ""
            body=r.read(1<<20 if st==200 else 512);c.close()
        except Exception as e: return "err","",b""
        if st in(301,302,303,307,308) and loc:
            lp=urlsplit(loc);host=lp.hostname or host;path=(lp.path or "/")+(("?"+lp.query) if lp.query else "");continue
        return str(st),ct,body
    return "loop","",b""
def classify(st,ct,b):
    if st in("404","403","410"):return "nf",""
    if st!="200":return "err",st
    if b[:2]==b"\x1f\x8b":
        try: b=zlib.decompressobj(31).decompress(b,4096)
        except Exception: return "other","gzip-bad"
    if b.startswith(b"%PDF-"):return "pdf",""
    if b[:2]==b"PK":return "zip_office",""
    if b[:4]==b"\xd0\xcf\x11\xe0":return "zip_office","ole"
    if not b.strip():return "empty",""
    t=b[:4000].decode("latin1","replace");m=re.search(r"<title[^>]*>(.*?)</title>",t,re.I|re.S)
    if t.lstrip()[:1]=="<":return "html",(m.group(1).strip()[:80] if m else "")
    return "other",t[:30].replace("\t"," ").replace("\n"," ")
def main():
    sql("create table if not exists wb_play_class (norm_url text primary key, cls text, note text)")
    rows=[r.split("\t") for r in sql("""select distinct on (w.norm_url) w.norm_url,e.url,e.last200 from wb_play w join ever e using(kind,norm_url)
      where w.kind='pdf' and w.verdict='not_available' and w.status='200' and not exists (select 1 from wb_play_class c where c.norm_url=w.norm_url) order by w.norm_url,e.last200 desc""").splitlines()]
    print("to classify",len(rows),flush=True)
    q=queue.Queue();[q.put(r) for r in rows];out=[];lock=threading.Lock();n=[0]
    def flush():
        with lock: batch,out[:]=list(out),[]
        if not batch:return
        f=tempfile.NamedTemporaryFile("w",suffix=".tsv",delete=False)
        for u,c,t in batch:f.write(f"{u.replace(chr(92),chr(92)*2)}\t{c}\t{t.replace(chr(92),'/')}\n")
        f.close();sql(None,stdin=f"create temp table t(u text,c text,n text);\n\\copy t from '{f.name}'\ninsert into wb_play_class select * from t on conflict do nothing;\n");os.unlink(f.name)
    def work():
        while True:
            try:nu,url,ts=q.get_nowait()
            except queue.Empty:return
            st,ct,b=get(url,ts);c,t=classify(st,ct,b)
            with lock:out.append((nu,c,t));n[0]+=1
    ths=[threading.Thread(target=work) for _ in range(16)];[t.start() for t in ths]
    while any(t.is_alive() for t in ths):
        time.sleep(20);flush();print("done",n[0],flush=True)
    flush()
if __name__ == "__main__":
    main()
