import json,sys,urllib.request,urllib.parse,re,html,unicodedata
def n(s):
    s=unicodedata.normalize("NFKC",s).lower().replace("’","'").replace("‘","'")
    s=re.sub(r"[^\w']+"," ",s); return " ".join(s.split())
def get(lang,title,proj="wikisource"):
    u=f"https://{lang}.{proj}.org/w/api.php?action=parse&format=json&prop=text|revid&redirects=1&page="+urllib.parse.quote(title)
    d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"GrokBot-research/1.0"}),timeout=40))["parse"]
    t=html.unescape(re.sub(r"<[^>]+>"," ",d["text"]["*"])); return d["revid"],t
out=[]
for line in sys.stdin:
    cid,lang,title,q=line.rstrip("\n").split("|",3)
    try:
        rev,t=get(lang,title); hit=n(q) in n(t)
        out.append(dict(id=cid,lang=lang,title=title,revid=rev,hit=hit,q=q))
        print(hit,rev,title[:60],"|",q[:40])
    except Exception as e: print("ERR",title,e)
json.dump(out,open(sys.argv[1],"a" if False else "w"),ensure_ascii=False,indent=0)
