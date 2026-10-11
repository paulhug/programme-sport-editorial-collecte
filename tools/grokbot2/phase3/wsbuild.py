import json,re,sys,time,urllib.request,urllib.parse,html,unicodedata,collections
UA={"User-Agent":"GrokBot-research/1.0 (paulhug collecte)"}
CACHE={}
def get(lang,title):
    k=(lang,title)
    if k in CACHE: return CACHE[k]
    u=f"https://{lang}.wikisource.org/w/api.php?action=parse&format=json&prop=text|revid|displaytitle&redirects=1&page="+urllib.parse.quote(title)
    for i in range(5):
        try:
            d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40))["parse"]; break
        except urllib.error.HTTPError as e:
            if e.code==429: time.sleep(8*(i+1)); continue
            raise
    t=re.sub(r"<style.*?</style>","",d["text"]["*"],flags=re.S)
    t=html.unescape(re.sub(r"<[^>]+>","",t)); t=re.sub(r"[ \t\u00a0\u202f]+"," ",t)
    CACHE[k]=(d["title"],d["revid"],t); time.sleep(0.5); return CACHE[k]
def find(text,q):
    ws=re.findall(r"\w+",q)
    pat=r"\W+".join(map(re.escape,ws))+r"(?!\w)"
    m=re.search(pat,text,flags=re.I|re.S)
    if not m: return None
    # extend to include trailing punctuation present in q
    end=m.end(); tail=re.search(r"[\s]*[!?.…»]+",text[end:end+4])
    s=text[m.start():end]
    if q.rstrip()[-1] in "!?.…" and tail: s=text[m.start():end+tail.end()]
    return " ".join(s.split())
def build(items,lot,ref,now):
    sources={};props=[];miss=[]
    for it in items:
        lang=it["lang"]; title=None
        if it["page"]!="?":
            try:
                title,rev,text=get(lang,it["page"])
                if not find(text,it["q"]): title=None
            except KeyError: title=None
        if title is None:
            key=" ".join(it["q"].split()[:8]); u=f"https://{lang}.wikisource.org/w/api.php?action=query&list=search&format=json&srlimit=15&srsearch="+urllib.parse.quote(f'"{key}"')
            r=json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40))["query"]["search"]; time.sleep(0.5)
            must=it.get("must",it["page"].split("/")[0][:15])
            r=[x for x in r if must in x["title"] and not any(b in x["title"] for b in ("Histoire de la littérature","Revue","Dictionnaire","Encyclop"))]
            if not r: miss.append("NOPAGE "+it["q"][:40]); continue
            print("   RESOLVED",it["page"],"->",r[0]["title"]); title,rev,text=get(lang,r[0]["title"])
        ex=find(text,it["q"])
        if not ex: miss.append(it["q"][:60]); continue
        i=" ".join(text.split()).find(ex); print("   CTX:", " ".join(text.split())[max(0,i-90):i+len(ex)+30].replace("\n"," "))
        sid=f"gb2-ws-{lang}-"+re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFKD',title).encode('ascii','ignore').decode().lower()).strip('-')[:60]+f"-{rev}"
        sources[sid]=dict(id=sid,url=f"https://{lang}.wikisource.org/w/index.php?oldid={rev}",title=f"{title} — Wikisource ({lang}), oldid {rev}",nature="primary",access="opened",checked_at=now,revision=f"oldid {rev}",
            rights=it.get("rights","Texte du domaine public transcrit sur Wikisource (édition indiquée par le titre de la page). Témoin primaire du texte ; transcription communautaire, fac-similé non contrôlé page à page."),quote_budget_words=25,retrieval_ref=ref)
        ol=it.get("olang",lang); wl=lang; isorig=(ol==wl)
        unc=["Transcription Wikisource : texte primaire, mais le fac-similé imprimé n’a pas été comparé ligne à ligne."]+it.get("unc",[])
        tr=it.get("fr") if wl!="fr" else None
        if tr: unc.append("Traduction française de travail Grok Bot 2, ni publiée ni officielle.")
        if not isorig: unc.append(f"Le témoin est une traduction ({wl}) ; original en {ol}.")
        fic=it["kind"]=="fiction_quote"
        vf=["text_witness","work.title","author"]+(["character"] if it.get("who") and it.get("who_verified") else [])
        props.append(dict(source_id=sid,locator=f"{title} | {ex[:50]}",text_witness=ex,witness_language=wl,original_language=ol,witness_is_original=isorig,
            translation_fr=tr,translation_by=("Grok Bot 2 — traduction française de travail, non officielle, non publiée" if tr else None),
            author=it["author"],character=it.get("who") if fic else None,work=dict(title=it["work"],year=it.get("year"),medium=it.get("medium","livre")),
            context_fr=it.get("ctx",""),reference=f"Wikisource {lang} « {title} », oldid {rev}"+(f" ; {it['ref']}" if it.get("ref") else ""),
            kind=it["kind"],verification="opened_text_match",verified_fields=vf,uncertainties=unc,categories=it["cats"],tones=it["tones"],
            protected=it.get("prot",False),rights_review_required=it.get("prot",False)))
    B=collections.Counter()
    for p in props: B[p["source_id"]]+=len(p["text_witness"].split())
    return {"lot":lot,"sources":list(sources.values()),"proposals":props},miss,[k for k,v in B.items() if v>25]
if __name__=="__main__":
    exec(open(sys.argv[1]).read())
    out,miss,over=build(ITEMS,sys.argv[2],sys.argv[3],sys.argv[4])
    json.dump(out,open(sys.argv[5],"w"),ensure_ascii=False,indent=1)
    print(len(out["proposals"]),"props; missing",miss,"; over",over)
    for p in out["proposals"]: print(" -",p["text_witness"][:90])
