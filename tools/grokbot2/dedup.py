import json,re,sys,unicodedata
def n(s):
    s=unicodedata.normalize("NFKD",s or "").lower(); s="".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9\u0400-\u9fff ]+"," ",s).split()
R="/workspace/programme-sport-editorial-collecte/data/candidates.jsonl"
C=[json.loads(l) for l in open(R)]
idx=[(c["id"],set(n(t))," ".join(n(t)),c["work"]["title"]) for c in C for t in (c["text_witness"],c.get("translation_fr") or "") if t]
P=json.load(open(sys.argv[1]))["proposals"]
for p in P:
    for tt in (p["text_witness"],p.get("translation_fr") or ""):
     t=" ".join(n(tt)); ts=set(t.split())
     if not ts: continue
     for cid,s,full,w in idx:
        if not s: continue
        j=len(ts&s)/len(ts|s)
        if j>0.5 or (len(t)>15 and (t in full or (len(full)>15 and full in t))):
            print("NEAR",round(j,2),p["text_witness"][:60],"<->",cid,w,full[:60])
print("checked",len(P))
