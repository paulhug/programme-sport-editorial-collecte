import json,re,sys,hashlib,importlib.util
def norm(s): return s.replace("’","'").replace("‘","'").replace("“",'"').replace("”",'"').replace("\u00a0"," ")
def load(fn):
    L=open(fn).read().split("\n",2); return L[0],int(L[1]),L[2]
def build(spec, lot, checked_at, ref):
    sources={}; props=[]; miss=[]
    for page,meta in spec["pages"].items():
        title,rev,text=load(page+".txt")
        lang=page.split("__")[0]
        sid=f"gb2-wq-{lang}-"+re.sub(r'[^a-z0-9]+','-',title.lower()).strip('-')+f"-{rev}"
        ntext=norm(text)
        for q in meta["quotes"]:
            qt=q["q"]; i=ntext.find(norm(qt))
            if i<0: miss.append((page,qt)); continue
            exact=text[i:i+len(qt)]
            sources[sid]={"id":sid,"url":f"https://{lang}.wikiquote.org/w/index.php?oldid={rev}","title":f"{title} — Wikiquote ({lang}), oldid {rev}",
              "nature":"secondary","access":"opened","checked_at":checked_at,"revision":f"oldid {rev}",
              "rights":meta.get("rights","Page Wikiquote ouverte à la révision citée (API parse). Témoin secondaire : œuvre non visionnée/non relue. Extraits brefs ; aucune autorisation de publication déduite."),
              "quote_budget_words":25,"retrieval_ref":ref}
            fic=meta["kind"]!="real_quote" and meta["kind"]!="proverb"
            orig=q.get("olang",meta["olang"]); wl=q.get("wl",lang); isorig=(orig==wl)
            unc=["Témoin secondaire Wikiquote : œuvre non visionnée ou non relue, pas de timecode ni de page d’édition."]
            if not isorig: unc.append(f"Le témoin est en {wl}, pas dans la langue originale ({orig}) ; traducteur non nommé.")
            tb=None; tr=q.get("fr")
            if tr is not None and wl!="fr":
                tb="Grok Bot 2 — traduction française de travail, non officielle, ni doublage ni édition publiée"
                unc.append("Traduction française de travail, pas un doublage ni une traduction publiée attestée.")
            if lang=="fr" and orig!="fr": pass
            unc+=meta.get("unc",[])+q.get("unc",[])
            p={"source_id":sid,"locator":f"{title} | {q.get('who') or meta.get('author') or 'proverbe'} | {qt[:40]}",
               "text_witness":exact,"witness_language":wl,"original_language":orig,"witness_is_original":isorig,
               "translation_fr":tr if wl!="fr" else None,"translation_by":tb if wl!="fr" else None,
               "author":None if meta["kind"]=="proverb" else (meta.get("author") if not fic else meta.get("author")),
               "character":q.get("who") if fic else None,
               "work":{"title":q.get("work",meta["work"]),"year":q.get("year",meta.get("year")),"medium":q.get("medium",meta["medium"])},
               "context_fr":q.get("ctx",meta.get("ctx","")),"reference":f"Wikiquote {lang} « {title} », oldid {rev}"+(f" ; source citée par la page : {q['ref']}" if q.get('ref') else ""),
               "kind":q.get("kind",meta["kind"]),"verification":"opened_text_match",
               "verified_fields":["text_witness","work.title"]+(["character"] if fic and q.get("who") else [])+(["author"] if not fic and meta["kind"]!="proverb" else []),
               "uncertainties":unc,"categories":meta["cats"],"tones":q.get("tones",meta.get("tones",["NEUTRE"])),
               "protected":q.get("prot",meta["protected"]),"rights_review_required":q.get("prot",meta["protected"])}
            if fic and meta["kind"]=="fiction_quote" and meta.get("author") is None: p["author"]=None
            props.append(p)
    return {"lot":lot,"sources":list(sources.values()),"proposals":props},miss
if __name__=="__main__":
    spec=json.load(open(sys.argv[1])); out,miss=build(spec,sys.argv[2],sys.argv[3],sys.argv[4])
    json.dump(out,open(sys.argv[5],"w"),ensure_ascii=False,indent=1)
    print(len(out["proposals"]),"proposals; missing:",miss)
    import collections; B=collections.Counter()
    for p in out["proposals"]: B[p["source_id"]]+=len(p["text_witness"].split())
    print("over budget:",[k for k,v in B.items() if v>25])
