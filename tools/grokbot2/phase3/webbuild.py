import json,re,sys,html,subprocess,unicodedata,collections,hashlib
CACHE={}
def fetch(url):
    if url in CACHE: return CACHE[url]
    raw=subprocess.run(["curl","-sL","-A","Mozilla/5.0 (X11; Linux x86_64) GrokBot-research","--max-time","40",url],capture_output=True).stdout.decode("utf-8","ignore")
    if url.endswith(".pdf"):
        import os
        f="bbc/"+os.path.basename(url)[:-4]+".txt"
        if not os.path.exists(f):
            os.makedirs("pdfcache",exist_ok=True); p="pdfcache/"+os.path.basename(url)
            subprocess.run(["curl","-sL","-A","Mozilla/5.0 (X11; Linux x86_64)","-o",p,url]); f=p[:-4]+".txt"; subprocess.run(["pdftotext",p,f])
        t=" ".join(open(f,errors="ignore").read().replace("\u00a0"," ").split()); CACHE[url]=t; return t
    if url.endswith(".txt"):
        t=" ".join(raw.replace("\u00a0"," ").replace("_"," ").split()); CACHE[url]=t; return t
    raw=re.sub(r"<(script|style)[^>]*>.*?</\1>"," ",raw,flags=re.S|re.I)
    raw=re.sub(r"</?(a|span|i|b|em|strong|small|abbr)(\s[^>]*)?>","",raw)
    t=html.unescape(re.sub(r"<[^>]+>"," ",raw)); t=" ".join(t.replace("\u00a0"," ").split()); CACHE[url]=t; return t
def find(text,q):
    ws=re.findall(r"\w+",q); pat=r"(?<!\w)"+r"\W+".join(map(re.escape,ws))+r"(?!\w)"
    m=re.search(pat,text,flags=re.I)
    if not m: return None,None
    s=text[m.start():m.end()]; tail=re.match(r"[ ]?[!?.…»”\"]+",text[m.end():m.end()+3])
    if tail and q.rstrip()[-1] in "!?.…»”\"": s+=tail.group(0).strip()
    return s, text[max(0,m.start()-110):m.end()+40]
def build(items,lot,ref,now):
    S={};P=[];miss=[]
    for it in items:
        t=fetch(it["url"]); ex,ctx=find(t,it["q"])
        if not ex: miss.append(it["q"][:50]); continue
        print("   CTX:",ctx)
        sid="gb2-web-"+re.sub(r"[^a-z0-9]+","-",it["url"].split("//")[1].lower())[:70].strip("-")+"-"+hashlib.sha1(it["url"].encode()).hexdigest()[:6]
        S[sid]=dict(id=sid,url=it["url"],title=it["stitle"],nature=it.get("nature","primary"),access="opened",checked_at=now,revision=it.get("rev","page consultée le "+now[:10]),rights=it["rights"],quote_budget_words=25,retrieval_ref=ref)
        wl=it["lang"]; ol=it.get("olang",wl); fic=it.get("kind")=="fiction_quote"
        unc=[f"Niveau de témoin : {it['level']}. Note Grok Bot 2 : {it['grade']}."]+it.get("unc",[])
        tr=it.get("fr") if wl!="fr" else None
        if tr: unc.append(it.get("trnote","Traduction française de travail Grok Bot 2, non officielle, non publiée."))
        P.append(dict(source_id=sid,locator=f"{it['stitle'][:60]} | {ex[:50]}",text_witness=ex,witness_language=wl,original_language=ol,witness_is_original=(ol==wl),
          translation_fr=tr,translation_by=(it.get("trby","Grok Bot 2 — traduction française de travail, non officielle, non publiée") if tr else None),
          author=it.get("author"),character=it.get("who") if fic else None,work=dict(title=it["work"],year=it.get("year"),medium=it.get("medium","discours")),
          context_fr=it.get("ctx",""),reference=it.get("ref",it["stitle"]),kind=it.get("kind","real_quote"),verification="opened_text_match",
          verified_fields=["text_witness","work.title"]+(["author"] if it.get("author") else [])+(["character"] if fic and it.get("who_v") else []),
          uncertainties=unc,categories=it["cats"],tones=it["tones"],protected=it.get("prot",False),rights_review_required=it.get("prot",False)))
    B=collections.Counter()
    for p in P: B[p["source_id"]]+=len(p["text_witness"].split())
    return {"lot":lot,"sources":list(S.values()),"proposals":P},miss,[k for k,v in B.items() if v>25]
if __name__=="__main__":
    exec(open(sys.argv[1]).read())
    out,miss,over=build(ITEMS,sys.argv[2],sys.argv[3],sys.argv[4])
    json.dump(out,open(sys.argv[5],"w"),ensure_ascii=False,indent=1)
    print(len(out["proposals"]),"props; missing",miss,"; over",over)
