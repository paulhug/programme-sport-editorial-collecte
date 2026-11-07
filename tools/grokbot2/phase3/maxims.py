#!/usr/bin/env python3
"""Phrases autonomes (maximes, articles) sur pages Wikisource distinctes.

Réutilise le format de picks de pipe.py pour finalize. Une ou deux phrases
par page, dans la limite de 25 mots. Pas de récit.
"""
import re, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pipe
import collect
import webbuild

GEN = re.compile(
    r"("
    r"\b(tous|toutes|chaque|chacun|personne|nul|aucun|rien|jamais|toujours)\b|"
    r"il faut|il ne faut|il n['’]y a|on ne peut|on ne doit|"
    r"\b(bonheur|malheur|âme|vérité|mensonge|vanité|orgueil|misère|liberté|guerre|raison|"
    r"justice|mort|amour|haine|espoir|illusion|folie|sagesse|devoir|vice|vertu|nature|"
    r"dieu|peur|crainte|loi|tyran|fanatisme|préjugé|superstition|tolérance|"
    r"happiness|misery|truth|virtue|vice|death|love|fear|reason|nature|god|justice|"
    r"liberty|war|folly|wisdom|duty|soul|pride|vanity|fortune|honou?r|custom|knowledge|"
    r"stud(y|ies)|reading|speech|anger|mind|power|beauty|riches|friendship|adversity|"
    r"suspicion|cunning|ambition|praise|deformity|youth|marriage|discourse|counsel)\b|"
    r"\b(glück|wahrheit|tugend|laser|tod|liebe|furcht|vernunft|natur|seele|pflicht)\b|"
    r"\b(siempre|nunca|verdad|virtud|muerte|amor|razón|alma|deber)\b|"
    r"\b(sempre|mai|verità|virtù|morte|amore|ragione|anima|dovere)\b"
    r")",
    re.I)
NARR = re.compile(
    r"\b(prit|dit|répondit|répliqua|s'écria|s’écria|alla|entra|sortit|mourut|raconta|"
    r"déclara|ajouta|murmura|demanda|he said|she said|sagte)\b",
    re.I)
SKIP_TITLE = re.compile(r"table|notice|préface|avertissement|index|sommaire|appendice|notes|bibliographie|portrait|introduction|epistle", re.I)

def ok_sentence(sent, lang):
    if pipe.BAD.search(sent) or any(ch.isdigit() for ch in sent):
        return None
    if sent.count("(") != sent.count(")") or sent.count("«") != sent.count("»"):
        return None
    wc = pipe.words(sent)
    lo, hi = (7, 24) if lang == "en" else (8, 22)
    if wc < lo or wc > hi:
        return None
    if not re.match(r"^[«\"“]*\s*[A-ZÀ-ÖØ-ÞА-ЯЁ]", sent):
        return None
    if NARR.search(sent):
        return None
    if re.search(r"(c['’]était|y avait|on raconte|nous avons vu|\bfut\b|\bfurent\b|naquit|régna|mourut|veux-tu|je te dis)", sent, re.I):
        return None
    if re.match(r"^(Elle |Il l['’]|Cela |Cette |Ces |On lui |Celui-ci|Celle )", sent):
        return None
    if not GEN.search(sent):
        return None
    allow = {"Dieu", "Dieux", "Nature", "Raison", "Vérité", "Justice", "Homme"}
    caps = 0
    for w in sent.split()[1:]:
        bare = w.strip("«»\"“”'’,.;:!?()—–-")
        if len(bare) <= 2 or bare.isupper() or bare in allow:
            continue
        if bare[0].isupper():
            caps += 1
    if caps:
        return None
    sc = 6 + (2 if wc <= 16 else 0)
    return sc

def harvest(lot, prefix, lang, author, must, work, died, year_hint, medium, cats, kind, target):
    pipe.TMP.mkdir(parents=True, exist_ok=True)
    dedup, official, _ = pipe.load_dedup()
    seen_titles, seen_urls = pipe.used_titles()
    st = pipe.load_state()
    empty = set(st.get("empty_scanned") or [])
    titles = pipe.leaves(pipe.list_pages(lang, prefix), prefix)
    titles = [t for t in titles if not SKIP_TITLE.search(t.split("/")[-1])]
    if len(sys.argv) > 13 and sys.argv[13] != "-":
        rx = re.compile(sys.argv[13], re.I)
        titles = [t for t in titles if rx.search(t.split("/")[-1])]
    pending = [t for t in titles if pipe.norm_title(t) not in seen_titles and pipe.norm_title(t) not in empty]
    print(f"leaves {len(titles)} pending {len(pending)}", flush=True)
    pending = pending[: max(target * 2, 40)]
    ids = pipe.revid_batch(lang, pending)
    from concurrent.futures import ThreadPoolExecutor, as_completed
    ready = {}
    with ThreadPoolExecutor(max_workers=3) as pool:
        futs = {}
        for t in pending:
            if t not in ids:
                continue
            canon, rev = ids[t]
            futs[pool.submit(pipe.fetch_html, lang, canon, rev)] = (t, canon, rev)
        for fut in as_completed(futs):
            t, canon, rev = futs[fut]
            ready[t] = (canon, rev) + fut.result()
    picks, scanned_empty, scanned_dup, scanned_pick = [], [], [], []
    for t in pending:
        if len(picks) >= target:
            break
        if t not in ready:
            continue
        canon, rev, url, full, content, validated = ready[t]
        if not full or not content:
            continue
        if url in seen_urls:
            continue
        if "plusieurs éditions" in content and len(content) < 800:
            scanned_empty.append(pipe.norm_title(canon))
            continue
        if must.lower() not in content.lower():
            scanned_empty.append(pipe.norm_title(canon))
            continue
        cands = []
        for sent in pipe.split_sentences(content, lang):
            sc = ok_sentence(sent, lang)
            if not sc:
                continue
            ex, ctx = webbuild.find(full, sent)
            if not ex or any(ch.isdigit() for ch in ex) or pipe.words(ex) > 22:
                continue
            if pipe.words(ex) > pipe.words(sent) + 3:
                continue
            after = (ctx or "")[-1:] 
            # contexte après la phrase : attribution d'un autre auteur
            tail = full[full.find(ex) + len(ex): full.find(ex) + len(ex) + 80] if ex in full else ""
            if re.match(r"\s*[.(]?\s*(Chamfort|La Bruyère|Pascal|Montaigne|Horace|Juvénal)\b", tail):
                print(" ATTR", tail[:50], "||", ex[:60], flush=True)
                continue
            cands.append((sc, ex, tail[:60]))
        def rank(trip):
            sc, ex, _tail = trip
            w = pipe.words(ex)
            bonus = 3 if 10 <= w <= 16 else (-3 if w < 9 else 0)
            if re.match(r"^(Je |Vous |Tu |Mais vous|Voilà |Pour finir|On répond)", ex):
                bonus -= 4
            bonus += len(GEN.findall(ex))
            return (-(sc + bonus), w)
        cands.sort(key=rank)
        if not cands:
            scanned_empty.append(pipe.norm_title(canon))
            continue
        budget = 0
        kept_here = 0
        for sc, ex, tail in cands:
            if len(picks) >= target or kept_here >= (2 if lang == "en" else 1):
                break
            if budget + pipe.words(ex) > 25:
                continue
            hit = dedup.near(ex)
            if hit and hit[0] in ("exact", "inclusion"):
                scanned_dup.append(pipe.norm_title(canon))
                print(" DUP", ex[:70], flush=True)
                continue
            fp = collect.fingerprint(ex)
            if official.matches(fp):
                scanned_dup.append(pipe.norm_title(canon))
                print(" OFF", ex[:70], flush=True)
                continue
            extra = []
            if hit and hit[0] == "near":
                extra.append(f"Voisin lexical non rejeté (Jaccard {hit[1]}, pas la même phrase) : {hit[2]} — {hit[3]}.")
                print(" VOISIN", hit[1], ex[:60], flush=True)
            dedup.add(f"p{lot}{len(picks)}", ex, work)
            year = year_hint if year_hint and str(year_hint) in content else None
            level = f"transcription Wikisource oldid {rev}, page ouverte, phrase appariée sur le HTML ; fac-similé non contrôlé par Grok Bot 2"
            if validated:
                level += " ; mention Validé (contributeur Wikisource, pas un contrôle indépendant)"
            unc = [
                f"Auteur « {author} » : le nom « {must} » est dans le HTML de cette page (oldid {rev}).",
                "Phrase tenue pour une formulation de l’auteur sur cette page, pas une réplique de fiction.",
            ]
            if year:
                unc.append(f"Année {year} lue sur la page ouverte.")
            else:
                unc.append("Année non lue sur la page : champ year laissé vide.")
            unc += extra
            rights = (f"{author}, mort en {died} : domaine public dans l’UE au 7 novembre 2026. "
                      "Transcription Wikisource à révision figée. Fac-similé non contrôlé.")
            item = dict(
                url=url, stitle=f"{author}, {work} — {canon}"[:180], rev=f"oldid {rev}",
                rights=rights, prot=False, lang=lang, q=ex, author=author, kind=kind,
                work=work, year=year, medium=medium, cats=cats, tones=pipe.tones_for(ex, lang),
                fr=None, level=level, grade="A",
                ctx=f"Article « {canon.split('/')[-1]} » du {work}. Phrase autonome, pas une réplique.",
                unc=unc,
                ref=f"{author}, {work}, « {canon} », {lang}.wikisource oldid {rev}.",
                olang=lang)
            picks.append({"score": sc, "title": canon, "item": item, "words": pipe.words(ex), "lang": lang, "tail": tail})
            budget += pipe.words(ex)
            kept_here += 1
        if kept_here:
            scanned_pick.append(pipe.norm_title(canon))
        else:
            scanned_empty.append(pipe.norm_title(canon))
    out = {"lot": str(lot), "filter": "maxime-v1", "picks": picks, "empty": scanned_empty,
           "dups": scanned_dup, "picked_titles": scanned_pick, "exhausted_add": [], "low_add": [],
           "fails": 0, "works": [{"work": work, "picked_running": len(picks)}]}
    dest = pipe.TMP / f"picks-{lot}.json"
    import json
    dest.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    lines = [f"{len(picks)} phrases, vides {len(scanned_empty)}, dups {len(scanned_dup)}"]
    for i, p in enumerate(picks, 1):
        lines.append(f"\n{i:02d} s={p['score']} m={p['words']} {p['title'].split('/')[-1]}\n{p['item']['q']}\nTAIL {p['tail']}")
    prev = pipe.TMP / f"preview-{lot}.txt"
    prev.write_text("\n".join(lines), encoding="utf-8")
    print(prev.read_text(encoding="utf-8"))
    print("WROTE", dest, flush=True)

if __name__ == "__main__":
    # lot prefix lang author must work died year medium
    lot = sys.argv[1]
    harvest(
        lot,
        sys.argv[2],
        sys.argv[3],
        sys.argv[4],
        sys.argv[5],
        sys.argv[6],
        int(sys.argv[7]),
        int(sys.argv[8]) if sys.argv[8] != "-" else None,
        sys.argv[9],
        sys.argv[10].split(","),
        sys.argv[11],
        int(sys.argv[12]),
    )
