import re,html,json,subprocess,sys,concurrent.futures as cf,unicodedata
def get(u): return subprocess.run(["curl","-sL","-A","Mozilla/5.0","--max-time","40",u],capture_output=True).stdout.decode("utf-8","ignore")
def letter(i):
    u=f"https://www.darwinproject.ac.uk/letter/DCP-LETT-{i}.xml"; h=get(u)
    t=re.search(r"<title>(.*?)</title>",h,re.S); title=" ".join(html.unescape(t.group(1)).split()) if t else ""
    j=h.find('class="opener"'); k=h.find('>Footnotes<',j); body=h[j:k] if j>0 else ""
    body=re.sub(r'<sup[^>]*>.*?</sup>',"",body,flags=re.S)
    return i,u,title," ".join(html.unescape(re.sub(r"<[^>]+>"," ",body)).split())
def n(s): s=unicodedata.normalize("NFKD",s.lower()); return " ".join(re.findall(r"[a-z]+",s))
page=get(sys.argv[1]); txt=" ".join(html.unescape(re.sub(r"<[^>]+>"," ",page)).split())
ids=sorted(set(re.findall(r"DCP-LETT-(\d+)",page)))
Q=re.findall(r"'(.{25,240}?)'(?=\s*\()",txt)+re.findall(r"“([^”]{25,200})”",txt)+re.findall(r"‘(.{25,200}?)’(?=[\s,.;:)])",txt)
L=list(cf.ThreadPoolExecutor(12).map(letter,ids))
res=[]
for q in Q:
    nq=n(q)
    if len(nq.split())<5: continue
    for i,u,title,b in L:
        if title.startswith("To ") and nq in n(b):
            res.append(dict(q=q,id=i,url=u,title=title)); break
json.dump(res,open(sys.argv[2],"w"),ensure_ascii=False,indent=0)
for r in res: print(r["id"],"|",r["title"][:45],"|",r["q"])
