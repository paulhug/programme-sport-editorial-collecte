import json,sys,urllib.request,urllib.parse
def s(lang,q,proj="wikisource"):
    u=f"https://{lang}.{proj}.org/w/api.php?action=query&list=search&format=json&srlimit=5&srsearch="+urllib.parse.quote(f'"{q}"')
    d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"GrokBot-research/1.0"}),timeout=30))
    return [(r["title"]) for r in d["query"]["search"]]
for line in sys.stdin:
    lang,q=line.rstrip("\n").split("|",1)
    try: print(lang,"|",q[:45],"=>",s(lang,q))
    except Exception as e: print("ERR",q,e)
