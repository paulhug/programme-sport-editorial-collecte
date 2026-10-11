"""Registre de statut Grok Bot 2 (lots 9001+). Recalculé depuis le dépôt ; ne modifie rien d'autre."""
import json,re,collections,sys
R=sys.argv[1] if len(sys.argv)>1 else "."
C=[json.loads(l) for l in open(f"{R}/data/candidates.jsonl")]
M=json.load(open(f"{R}/sources/manifest.json")); M=M if isinstance(M,list) else M.get("sources",M); S={s["id"]:s for s in M}
aud={}
for f in ("audit-phase2.json","audit-phase3.json"):
    for a in json.load(open(f"{R}/reports/grokbot2/{f}")): aud[a["id"]]=a["grade"]
dec={d["id"]:d["new_grade"] for d in json.load(open(f"{R}/reports/grokbot2/decisions-phase3-D.json"))}
out=[]
for c in C:
    lot=c.get("lot","")
    if not (lot.isdigit() and int(lot)>=9001): continue
    src=S[c["source_id"]]; url=src["url"]
    if c["id"] in dec: g=dec[c["id"]]; how="décision phase 3"
    elif c["id"] in aud: g=aud[c["id"]]; how="audit"
    else:
        m=re.search(r"Note Grok Bot 2 : ([A-E])",json.dumps(c["uncertainties"],ensure_ascii=False))
        if m: g=m.group(1); how="note de collecte"
        elif "wikisource.org" in url: g="A"; how="collecte phase 2 (témoin Wikisource)"
        elif "wikiquote.org" in url: g="C"; how="phase 1 non auditée (Wikiquote seul)"
        else: g="C"; how="non classée"
    if "wikisource.org" in url: level="transcription Wikisource consultée (fac-similé non contrôlé)"
    elif "wikiquote.org" in url: level="Wikiquote (source secondaire)"
    else:
        m=re.search(r"Niveau de témoin : ([^.]+)\.",json.dumps(c["uncertainties"],ensure_ascii=False)); level=m.group(1) if m else src["nature"]
    if g in "DE": st="exclue"
    elif g=="A" and not c["protected"]: st="prête_pour_usage_éventuel"
    elif g=="A": st="à_revoir (droits)"
    elif g=="B" and c["protected"]: st="à_revoir (preuve B + droits)"
    elif g=="B": st="à_revoir (preuve B)"  # B jamais « prête » sans revue humaine
    else: st="à_revoir (vérification)"
    out.append(dict(id=c["id"],lot=lot,grade=g,grade_basis=how,witness_level=level,protected=c["protected"],status=st,lang=c["original_language"],kind=c["kind"],source_nature=src["nature"]))
json.dump(out,open(f"{R}/reports/grokbot2/status-registry.json","w"),ensure_ascii=False,indent=0)
cnt=lambda k:dict(collections.Counter(o[k] for o in out))
print(json.dumps(dict(total=len(out),grades=cnt("grade"),status=cnt("status")),ensure_ascii=False))
