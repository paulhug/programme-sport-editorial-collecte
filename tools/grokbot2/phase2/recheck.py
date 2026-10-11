import json,re,urllib.request,urllib.parse,html,time
UA={"User-Agent":"GrokBot-research/1.0"}
R="/workspace/programme-sport-editorial-collecte/"
M=json.load(open(R+"sources/manifest.json")); M=M if isinstance(M,list) else M.get("sources",M); S={s["id"]:s for s in M}
C=[json.loads(l) for l in open(R+"data/candidates.jsonl")]
C=[c for c in C if c.get("lot","") in ("9007","9008","9009","9010","9011")]
cache={}; ok=bad=0; badl=[]
for c in C:
    u=S[c["source_id"]]["url"]; m=re.match(r"https://(\w+)\.wikisource\.org/w/index\.php\?oldid=(\d+)",u)
    if u not in cache:
        api=f"https://{m.group(1)}.wikisource.org/w/api.php?action=parse&format=json&prop=text&oldid={m.group(2)}"
        for i in range(5):
            try: d=json.load(urllib.request.urlopen(urllib.request.Request(api,headers=UA),timeout=40)); break
            except Exception as e: time.sleep(8)
        t=re.sub(r"<style.*?</style>","",d["parse"]["text"]["*"],flags=re.S); t=html.unescape(re.sub(r"<[^>]+>","",t))
        cache[u]=" ".join(re.sub(r"[\u00a0\u202f]"," ",t).split()); time.sleep(0.4)
    w=c["text_witness"]; ws=re.findall(r"\w+",w)
    pat=r"(?<!\w)"+r"\W+".join(map(re.escape,ws))+r"(?!\w)"
    if re.search(pat,cache[u]): ok+=1
    else: bad+=1; badl.append((c["id"],w))
print(len(C),ok,bad,badl,len(cache))
json.dump(dict(checked=len(C),ok=ok,bad=badl,pages=len(cache)),open("recheck.json","w"),ensure_ascii=False)
