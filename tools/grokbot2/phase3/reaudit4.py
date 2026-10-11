import json,re,html,random,subprocess,unicodedata
R="/workspace/programme-sport-editorial-collecte/"
C=[json.loads(l) for l in open(R+"data/candidates.jsonl")]
C=[c for c in C if str(c.get("lot","")).isdigit() and 9012<=int(c["lot"])<=9063]
random.seed(20261012); S=random.sample(C,45)
def norm(s): s=unicodedata.normalize("NFC",s).replace("’","'").replace("‘","'").replace("“",'"').replace("”",'"'); return s
out=[];cache={}
for c in S:
    u=c["proof"]["url"]
    if u.lower().endswith(".pdf"): out.append((c["id"],c["lot"],u,"SKIP_PDF")); continue
    if u not in cache:
        r=subprocess.run(["curl","-sL","-A","GrokBot-research/1.0","--max-time","40",u],capture_output=True).stdout.decode("utf-8","ignore")
        r=re.sub(r"<(script|style)[^>]*>.*?</\1>"," ",r,flags=re.S); t=html.unescape(re.sub(r"<[^>]+>"," ",r))
        cache[u]=norm(" ".join(t.replace("\u200b","").split()))
    ws=re.findall(r"\w+",norm(c["text_witness"]))
    ok=bool(re.search(r"(?<!\w)"+r"\W+".join(map(re.escape,ws))+r"(?!\w)",cache[u])) if ws else False
    out.append((c["id"],c["lot"],u,"OK" if ok else "NOT_FOUND"))
from collections import Counter
print(Counter(x[3] for x in out)); [print(x) for x in out if x[3]!="OK"]
json.dump(dict(sample=len(S),seed=20261012,scope="lots 9012-9063",method="rechargement live de l'URL de preuve (révision figée), recherche du témoin mot à mot",results=out),open("reaudit4.json","w"),ensure_ascii=False,indent=1)
