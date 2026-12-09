"""Second route for PDFs still not available: look for captures (status 200 or a revisit) of the same address AND, for DEC
addresses (.../pdf_docs/<CODE>.pdf), of the same code on the other DEC hosts (pdf.usaid.gov, dec.usaid.gov, usaid.gov,
www.usaid.gov, www.dec.usaid.gov). Play back up to 8 distinct captures per address, newest first; first that is a PDF
(after un-gzipping) or an Office file wins.  Table wb_alt2(norm_url, found_url, ts, cls, tried, ncap)."""
import sys,subprocess,json,threading,queue,time,tempfile,os,re,urllib.request,urllib.parse
src=open("/tmp/classify_na.py").read().replace("\nmain()\n","\n");ns={};exec(compile(src,"cl","exec"),ns)
get,classify,sql=ns["get"],ns["classify"],ns["sql"]
UA="WaybackMachineLabs-check/1.0 (Internet Archive)"
HOSTS=["pdf.usaid.gov","dec.usaid.gov","usaid.gov","www.usaid.gov","www.dec.usaid.gov"]
def cdx(u):
    q=urllib.parse.urlencode({"url":u,"output":"json","fl":"timestamp,statuscode,mimetype,digest","limit":"400"})
    for _ in range(3):
        try:return json.load(urllib.request.urlopen(urllib.request.Request("https://web.archive.org/cdx/search/cdx?"+q,headers={"User-Agent":UA}),timeout=60))[1:]
        except Exception: time.sleep(2)
    return None
def main():
    sql("create table if not exists wb_alt2 (norm_url text primary key, found_url text, ts text, cls text, tried int, ncap int)")
    rows=sql("""select w.norm_url from wb_play w where w.kind='pdf' and w.verdict='not_available' and not exists (select 1 from wb_alt2 a where a.norm_url=w.norm_url)""").split()
    if len(sys.argv)>1: rows=rows[:int(sys.argv[1])]
    print("to search",len(rows),flush=True)
    q=queue.Queue();[q.put(r) for r in rows];out=[];lock=threading.Lock();n=[0]
    def flush():
        with lock: batch,out[:]=list(out),[]
        if not batch:return
        f=tempfile.NamedTemporaryFile("w",suffix=".tsv",delete=False)
        for r in batch:f.write("\t".join(str(x).replace(chr(92),chr(92)*2) for x in r)+"\n")
        f.close();sql(None,stdin=f"create temp table t(u text,f text,ts text,c text,t int,n int);\n\\copy t from '{f.name}'\ninsert into wb_alt2 select * from t on conflict do nothing;\n");os.unlink(f.name)
    def work():
        while True:
            try:nu=q.get_nowait()
            except queue.Empty:return
            host,_,path=nu.partition("/")
            urls=[nu]
            if re.match(r"(pdf|dec|www\.dec|www)?\.?usaid\.gov/pdf_docs/",nu) or re.match(r"(pdf|dec|www)\.usaid\.gov/pdf_docs/",nu) or nu.startswith("usaid.gov/pdf_docs/"):
                code=nu.rsplit("/",1)[1]
                urls+= [f"{h}/pdf_docs/{code}" for h in HOSTS if f"{h}/pdf_docs/{code}"!=nu]
            cands=[];ncap=0;err=False
            for u in urls:
                r=cdx(u)
                if r is None: err=True;continue
                ncap+=len(r);seen=set()
                for ts,st,mt,dg in sorted(r,reverse=True):
                    if st not in("200","-") or dg in seen:continue
                    seen.add(dg);cands.append((ts,u))
            cands.sort(reverse=True)
            res=(nu,"","", "cdx_err" if err and not cands else "none",0,ncap);tried=0
            for ts,u in cands[:8]:
                st,ct,b=get(u,ts);c,_=classify(st,ct,b);tried+=1
                if c in("pdf","zip_office"): res=(nu,u,ts,c,tried,ncap);break
            else:
                if cands: res=(nu,"","", "miss",tried,ncap)
            with lock:out.append(res);n[0]+=1
    ths=[threading.Thread(target=work) for _ in range(12)];[t.start() for t in ths]
    while any(t.is_alive() for t in ths):
        time.sleep(20);flush();print("done",n[0],flush=True)
    flush()
main()
