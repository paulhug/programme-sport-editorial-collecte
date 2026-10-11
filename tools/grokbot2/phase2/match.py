import json,re,sys,glob,unicodedata,html
def n(s):
    s=html.unescape(s); s=re.sub(r"<[^>]+>"," ",s)
    s=unicodedata.normalize("NFKC",s).lower().replace("’","'").replace("‘","'")
    s=re.sub(r"[^\w']+"," ",s); return " ".join(s.split())
files={f:n(open(f,errors="ignore").read()) for f in sys.argv[1:]}
R="/workspace/programme-sport-editorial-collecte/data/candidates.jsonl"
for l in open(R):
    c=json.loads(l)
    if not c.get("lot","").startswith("900"): continue
    t=n(c["text_witness"]); w=t.split()
    for f,txt in files.items():
        if t in txt: print("FULL",c["id"],f,c["text_witness"][:50])
        elif len(w)>=6:
            # partial: half-phrase
            h=" ".join(w[:max(4,len(w)//2)])
            if h in txt: print("PART",c["id"],f,c["text_witness"][:50])
