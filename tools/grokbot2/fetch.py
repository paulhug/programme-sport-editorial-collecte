import json,sys,urllib.request,urllib.parse,re,html
def get(lang,title):
    u=f"https://{lang}.wikiquote.org/w/api.php?action=parse&format=json&prop=text|revid&redirects=1&page="+urllib.parse.quote(title)
    r=urllib.request.Request(u,headers={"User-Agent":"GrokBot-research/1.0 (paulhug collecte)"})
    d=json.load(urllib.request.urlopen(r,timeout=30))["parse"]
    t=re.sub(r"<[^>]+>","",d["text"]["*"]); t=html.unescape(t)
    return d["title"],d["revid"],t
for line in sys.stdin:
    lang,title=line.strip().split("|",1)
    try:
        T,rev,t=get(lang,title)
        fn=f"{lang}__{T.replace('/','_')}.txt"
        open(fn,"w").write(f"{T}\n{rev}\n"+t)
        print("ok",lang,T,rev,len(t))
    except Exception as e: print("ERR",lang,title,e)
