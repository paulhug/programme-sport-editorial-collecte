#!/usr/bin/env python3
"""Collecte Grok Bot 2 : pages Wikisource ouvertes, phrases appariées, dédoublonnage.

Ne stocke pas le texte intégral des pages. Les témoins publiés sont les seuls
extraits retenus. Aucune écriture hors de la branche éditoriale.
"""
import argparse, hashlib, html, json, re, subprocess, sys, time, unicodedata, urllib.parse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PHASE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(PHASE))
import collect  # noqa: E402
import webbuild  # noqa: E402

FILTER = "gnomic-v1"
STATE = ROOT / "reports/grokbot2/queue-state.json"
QUEUE = PHASE / "queue_works.json"
HANDOFF = ROOT / "GROKBOT2-HANDOFF.md"
TMP = Path("/tmp/gb2")
UA = "GrokBot-research/1.0 (citation harvest; paulhug/programme-sport-editorial-collecte)"
MARK_S = "<!-- REPRISE-COURANTE-START -->"
MARK_E = "<!-- REPRISE-COURANTE-END -->"

# Marqueurs de phrases sentencieuses, mélancoliques, lucides ou mordantes.
# Ce ne sont pas des citations : seulement un filtre pour écarter le récit plat.
LEX = {
 "fr": {
  "words": "toujours jamais rien personne chacun bonheur malheur amour âme solitude vérité mensonge oubli mémoire destin ennui vanité orgueil misère pitié haine liberté silence absurde ridicule folie sagesse plaisir douleur espoir désespoir rêve larmes vie mort monde cœur temps dieu dieu passion désir illusion comique ironie bêtise sottise regret honte ennui néant vide ombre nuit larme".split(),
  "phrases": ["il faut", "il ne faut", "on ne", "c'est", "c’est", "il n'y a", "il n’y a", "la vie", "le monde", "le temps", "le cœur", "la mort", "le bonheur", "au fond"],
  "narr": ["dit-il", "dit-elle", "répondit", "répliqua", "s'écria", "s’écria", "murmura", "ajouta", "reprit-il", "demanda-t-il", "tout le monde", "en même temps", "de sa vie", "toute sa vie", "il y avait", "il y eut"],
  "soft": ["mourut", "le lendemain", "tout à coup", "à ce moment"],
  "contrast": ["mais", "pourtant", "cependant", "toutefois", "tandis", "plutôt", "au contraire"],
  "strong": "bonheur malheur âme solitude vérité mensonge vanité orgueil misère liberté absurde sagesse désespoir illusion néant ennui désir honte pitié haine destin oubli mémoire passion douleur espoir folie ridicule sottise bêtise regret larmes plaisir mélancolie angoisse remords".split(),
 },
 "en": {
  "words": "always never nothing nobody happiness misery love soul solitude truth lie memory fate destiny boredom vanity pride pity hate hatred freedom silence absurd ridiculous folly wisdom pleasure pain hope despair dream tears life death world heart time god passion desire illusion regret shame void shadow night grief sorrow".split(),
  "phrases": ["there is no", "it is", "one must", "the world", "the heart", "no one"],
  "narr": ["he said", "she said", "he replied", "she replied", "he cried", "she cried"],
  "soft": ["next morning", "suddenly"],
  "contrast": ["but", "yet", "however", "though", "although"],
  "strong": "happiness misery soul solitude truth vanity pride pity hatred freedom silence absurd wisdom despair illusion boredom desire shame sorrow fate oblivion memory passion folly regret tears grief remorse anguish longing".split(),
 },
 "de": {
  "words": "immer niemals nie nichts niemand glück unglück liebe seele einsamkeit wahrheit lüge erinnerung schicksal langeweile eitelkeit stolz mitleid hass freiheit stille schweigen absurd lächerlich weisheit lust schmerz hoffnung verzweiflung traum tränen leben tod welt herz zeit gott leid sehnsucht scham leere schatten nacht".split(),
  "phrases": ["es gibt", "man muss", "das leben", "die welt", "das herz"],
  "narr": ["sagte er", "sagte sie", "rief er", "antwortete"],
  "soft": ["plötzlich", "am nächsten"],
  "contrast": ["aber", "doch", "jedoch", "dennoch", "sondern"],
  "strong": "glück unglück seele einsamkeit wahrheit eitelkeit stolz mitleid freiheit schweigen weisheit schmerz hoffnung verzweiflung sehnsucht scham schicksal erinnerung leidenschaft langeweile verzweiflung reue".split(),
 },
 "es": {
  "words": "siempre nunca nada nadie felicidad desdicha amor alma soledad verdad mentira olvido memoria destino tedio vanidad orgullo miseria piedad odio libertad silencio absurdo ridículo locura sabiduría placer dolor esperanza desesperación sueño lágrimas vida muerte mundo corazón tiempo dios pasión deseo ilusión vergüenza vacío sombra noche".split(),
  "phrases": ["la vida", "el mundo", "el tiempo", "el corazón", "no hay"],
  "narr": ["dijo él", "dijo ella", "respondió", "exclamó"],
  "soft": ["al día siguiente", "de pronto"],
  "contrast": ["pero", "sin embargo", "aunque", "sino"],
  "strong": "felicidad desdicha alma soledad verdad mentira vanidad orgullo miseria libertad silencio absurdo sabiduría desesperación ilusión tedio deseo vergüenza destino olvido memoria pasión dolor esperanza locura lástima odio remordimiento angustia".split(),
 },
 "it": {
  "words": "sempre mai nulla niente nessuno felicità infelicità amore anima solitudine verità menzogna oblio memoria destino noia vanità orgoglio miseria pietà odio libertà silenzio assurdo ridicolo follia saggezza piacere dolore speranza disperazione sogno lacrime vita morte mondo cuore tempo dio passione desiderio illusione vergogna vuoto ombra notte".split(),
  "phrases": ["la vita", "il mondo", "il tempo", "il cuore", "non c'è", "non c’è"],
  "narr": ["disse", "rispose", "esclamò"],
  "soft": ["l'indomani", "a un tratto"],
  "contrast": ["ma", "però", "tuttavia", "sebbene"],
  "strong": "felicità infelicità anima solitudine verità menzogna vanità orgoglio miseria libertà silenzio assurdo saggezza disperazione illusione noia desiderio vergogna destino oblio memoria passione dolore speranza follia pietà odio rimorso angoscia".split(),
 },
 "pt": {
  "words": "sempre nunca nada ninguém felicidade desgraça amor alma solidão verdade mentira esquecimento memória destino tédio vaidade orgulho miséria piedade ódio liberdade silêncio absurdo ridículo loucura sabedoria prazer dor esperança desespero sonho lágrimas vida morte mundo coração tempo deus paixão desejo ilusão vergonha vazio sombra noite".split(),
  "phrases": ["a vida", "o mundo", "o tempo", "o coração", "não há"],
  "narr": ["disse ele", "disse ela", "respondeu", "exclamou"],
  "soft": ["no dia seguinte", "de repente"],
  "contrast": ["mas", "porém", "contudo", "embora"],
  "strong": "felicidade desgraça alma solidão verdade mentira vaidade orgulho miséria liberdade silêncio absurdo sabedoria desespero ilusão tédio desejo vergonha destino esquecimento memória paixão dor esperança loucura piedade ódio remorso angústia".split(),
 },
 "ru": {
  "words": "всегда никогда ничего никто счастье несчастье любовь душа одиночество правда ложь память судьба скука тщеславие гордость жалость ненависть свобода тишина молчание абсурд смешной мудрость удовольствие боль надежда отчаяние мечта слёзы слезы жизнь смерть мир сердце время бог страсть желание иллюзия стыд пустота тень ночь тоска".split(),
  "phrases": ["нет ничего", "жизнь есть"],
  "narr": ["сказал он", "сказала она", "ответил", "воскликнул"],
  "soft": ["на другой день", "вдруг"],
  "contrast": ["но", "однако", "хотя", "зато"],
  "strong": "счастье несчастье душа одиночество правда ложь тщеславие гордость жалость ненависть свобода молчание мудрость отчаяние мечта тоска стыд судьба память страсть скука боль надежда иллюзия забвение раскаяние".split(),
 },
}

def n(s):
    s = unicodedata.normalize("NFKD", s or "").lower()
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9\u0400-\u9fff ]+", " ", s).split()

def words(text):
    return len(re.findall(r"\S+", text or ""))

def curl(url, timeout=40):
    p = subprocess.run(
        ["curl", "-sS", "-L", "-A", UA, "--max-time", str(timeout), "-w", "\n%{http_code}", url],
        capture_output=True)
    raw = p.stdout.decode("utf-8", "ignore")
    if "\n" in raw:
        body, code = raw.rsplit("\n", 1)
    else:
        body, code = raw, "0"
    return body, code.strip(), p.returncode

def api(lang, params):
    params = dict(params, format="json")
    url = f"https://{lang}.wikisource.org/w/api.php?" + urllib.parse.urlencode(params, safe="|")
    body, code, rc = curl(url, 30)
    if code == "429":
        time.sleep(8)
        body, code, rc = curl(url, 30)
    if code != "200" or not body.strip().startswith("{"):
        raise RuntimeError(f"API {lang} HTTP {code} {url[:120]}")
    return json.loads(body)

class Dedup:
    def __init__(self):
        self.exact = {}
        self.inv = defaultdict(list)
        self.entries = []
    def add(self, cid, text, work):
        toks = n(text)
        if len(toks) < 3:
            return
        full = " ".join(toks)
        if full in self.exact:
            return
        self.exact[full] = (cid, work)
        ent = (cid, set(toks), full, work or "")
        idx = len(self.entries)
        self.entries.append(ent)
        if len(toks) >= 3:
            for i in range(len(toks) - 2):
                self.inv[" ".join(toks[i:i+3])].append(idx)
    def near(self, text):
        toks = n(text)
        if len(toks) < 3:
            return None
        full = " ".join(toks)
        if full in self.exact:
            cid, work = self.exact[full]
            return ("exact", 1.0, cid, work)
        ts = set(toks)
        ids = []
        seen = set()
        for i in range(len(toks) - 2):
            for j in self.inv.get(" ".join(toks[i:i+3]), ()):
                if j not in seen:
                    seen.add(j)
                    ids.append(j)
                if len(ids) >= 60:
                    break
            if len(ids) >= 60:
                break
        for j in ids:
            cid, s, f, w = self.entries[j]
            if not s:
                continue
            jac = len(ts & s) / len(ts | s)
            contained = len(full) > 15 and (full in f or (len(f) > 15 and f in full))
            if contained:
                return ("inclusion", round(jac, 2), cid, w)
            if jac > 0.5:
                return ("near", round(jac, 2), cid, w)
        return None

def load_dedup():
    d = Dedup()
    paths = [ROOT / "data/candidates.jsonl", TMP / "gc.jsonl", TMP / "consol.jsonl", TMP / "mistral.jsonl"]
    nline = 0
    for path in paths:
        if not path.exists():
            continue
        for line in path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            c = json.loads(line)
            nline += 1
            work = (c.get("work") or {}).get("title")
            d.add(c.get("id"), c.get("text_witness") or "", work)
            if c.get("translation_fr"):
                d.add(c.get("id"), c["translation_fr"], work)
    snap = json.loads((ROOT / "reference/official-index.json").read_text(encoding="utf-8"))
    official = collect.FingerprintIndex(snap.get("rows") or [])
    print(f"dedup lines {nline} entries {len(d.entries)} official {len(snap.get('rows') or [])}", flush=True)
    return d, official, snap.get("commit")

def norm_title(t):
    return urllib.parse.unquote(t or "").replace("_", " ").strip()

def used_titles():
    mans = json.loads((ROOT / "sources/manifest.json").read_text(encoding="utf-8"))
    titles, urls = set(), set()
    for s in mans:
        urls.add(s["url"])
        q = urllib.parse.parse_qs(urllib.parse.urlparse(s["url"]).query)
        if "title" in q:
            titles.add(norm_title(q["title"][0]))
    return titles, urls

def list_pages(lang, prefix):
    titles, cont = [], ""
    while len(titles) < 2500:
        params = {"action": "query", "list": "allpages", "apnamespace": "0", "aplimit": "500", "apprefix": prefix}
        if cont:
            params["apcontinue"] = cont
        j = api(lang, params)
        titles += [p["title"] for p in j.get("query", {}).get("allpages", [])]
        cont = j.get("continue", {}).get("apcontinue", "")
        if not cont:
            break
    return titles

def sort_title(title):
    t = title.lower()
    for i, w in enumerate(["première", "premiere", "deuxième", "deuxieme", "troisième", "troisieme", "quatrième", "quatrieme", "cinquième", "cinquieme", "sixième", "septième", "huitième", "neuvième", "dixième", "first", "second", "third", "fourth", "fifth"], 1):
        t = t.replace(w, f"{i:02d}")
    return [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", t)]

def leaves(titles, prefix):
    titles = sorted({t for t in titles if t.startswith(prefix) or t == prefix.rstrip("/")}, key=sort_title)
    out = []
    for t in titles:
        if any(o.startswith(t + "/") for o in titles):
            continue
        low = t.lower()
        if any(x in low for x in ("sommaire", "texte entier", "bibliographie", "annexe", "/index", "notes et variantes", "/notes", "notes/", "scénario", "scenario", "opinion de", "presse", "variante", "procès", "proces", "réquisitoire", "plaidoirie", "témoignage")):
            continue
        if t.rstrip("/") == prefix.rstrip("/"):
            continue
        out.append(t)
    return out

def root_extract(lang, title):
    j = api(lang, {"action": "query", "prop": "extracts|revisions", "explaintext": "1", "exchars": "2500", "rvprop": "ids", "redirects": "1", "titles": title})
    page = next(iter(j["query"]["pages"].values()))
    if page.get("missing") is not None or "extract" not in page and "revisions" not in page:
        return None, "", ""
    rev = ""
    if page.get("revisions"):
        rev = str(page["revisions"][0]["revid"])
    return page.get("title") or title, page.get("extract") or "", rev

def revid_batch(lang, titles):
    found = {}
    for i in range(0, len(titles), 40):
        chunk = titles[i:i+40]
        j = api(lang, {"action": "query", "prop": "revisions", "rvprop": "ids", "redirects": "1", "titles": "|".join(chunk)})
        redir = {r["from"]: r["to"] for r in j.get("query", {}).get("redirects", [])}
        by_title = {}
        for page in j.get("query", {}).get("pages", {}).values():
            if "missing" in page or "revisions" not in page:
                continue
            by_title[page["title"]] = (page["title"], page["revisions"][0]["revid"])
        for t in chunk:
            canon = redir.get(t, t)
            if canon in by_title:
                found[t] = by_title[canon]
            elif t in by_title:
                found[t] = by_title[t]
    return found

def strip_full(raw):
    raw = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", raw, flags=re.S | re.I)
    raw = re.sub(r"</?(a|span|i|b|em|strong|small|abbr)(\s[^>]*)?>", "", raw)
    t = html.unescape(re.sub(r"<[^>]+>", " ", raw))
    return " ".join(t.replace("\u00a0", " ").replace("\u202f", " ").split())

def strip_content(raw):
    m = re.search(r'id="mw-content-text"', raw)
    raw = raw[m.start():] if m else raw
    raw = re.split(r'id="mw-data-after-content"|class="printfooter"|id="catlinks"', raw)[0]
    raw = re.sub(r"<ol[^>]*mw-references[\s\S]*?</ol>", " ", raw, flags=re.I)
    raw = re.sub(r"<sup[\s\S]*?</sup>", " ", raw, flags=re.I)
    raw = re.sub(r"<table[\s\S]*?</table>", " ", raw, flags=re.I)
    return strip_full(raw)

def fetch_html(lang, title, revid):
    time.sleep(0.3)
    url = f"https://{lang}.wikisource.org/w/index.php?title={urllib.parse.quote(title)}&oldid={revid}"
    body, code, rc = curl(url)
    if code == "429":
        time.sleep(8)
        body, code, rc = curl(url)
    if code != "200" or "mw-content-text" not in body:
        return url, None, None, False
    validated = "Validé" in body or "Validated" in body or ">Validé<" in body
    return url, strip_full(body), strip_content(body), validated

def split_sentences(text, lang):
    text = re.sub(r"\b([A-ZÀ-ÖØ-ÞА-ЯЁ]{2,}(?:\s+[A-ZÀ-ÖØ-ÞА-ЯЁ]{2,})*)\s+(?=[A-ZÀ-ÖØ-ÞА-ЯЁ])", r"\1. ", text)
    for a in ("M.", "Mme.", "Mlle.", "Dr.", "St.", "Mr.", "Mrs.", "Ms.", "etc.", "cf.", "vol."):
        text = text.replace(a, a.replace(".", "∯"))
    parts = re.split(r"(?<=[.!?…])\s+", text)
    out = []
    for p in parts:
        p = p.replace("∯", ".").strip(" \t")
        if p:
            out.append(p)
    return out

BAD = re.compile(r"wikisource|texte établi|djvu|http|www\.|isbn|catégorie|modifier|discussion|◄|►|\[|\]|\{|\}|\||<|>|_|@|\*", re.I)

def score_sentence(sent, lang):
    lex = LEX.get(lang)
    if not lex:
        return None
    if BAD.search(sent):
        return None
    if any(ch.isdigit() for ch in sent):
        return None
    wc = words(sent)
    if wc < 10 or wc > 24:
        return None
    if sent.isupper():
        return None
    if not re.match(r"^[«\"“]*\s*[A-ZÀ-ÖØ-ÞА-ЯЁ]", sent):
        return None
    if sent.count("(") != sent.count(")") or sent.count("«") != sent.count("»"):
        return None
    low = sent.lower()
    toks = set(re.findall(r"[^\W\d_]+", low, flags=re.U))
    strong = set(lex.get("strong") or [])
    if strong and not (toks & strong):
        return None
    hit = bool(toks & strong)
    for ph in lex["phrases"]:
        if ph in low:
            hit = True
            break
    if not hit:
        if toks & set(lex["words"]):
            hit = True
    if not hit:
        return None
    sc = 4
    if 8 <= wc <= 16:
        sc += 2
    else:
        sc += 1
    if any(re.search(rf"\b{re.escape(c)}\b", low) for c in lex["contrast"]):
        sc += 1
    if any(x in low for x in lex["narr"]):
        sc -= 2
    if any(x in low for x in lex["soft"]):
        sc -= 1
    if re.search(r"\b(prit|prirent|dit|dirent|fit|firent|alla|allèrent|vint|vinrent|sortit|objecta|fréquenta|fréquentait|s’écria|s'écria)\b", low):
        sc -= 3
    if any(x in low for x in ("avec plaisir", "fait plaisir", "par plaisir", "quel plaisir", "par bonheur", "heureusement")):
        sc -= 3
    caps = 0
    for w in sent.split()[1:]:
        bare = w.strip("«»\"“”'’,.;:!?()—–-")
        if len(bare) <= 2 or bare.isupper():
            continue
        if bare[0].isupper():
            caps += 1
    if caps >= 3:
        sc -= 2
    if sc < 5:
        return None
    return sc

def tones_for(sent, lang):
    low = sent.lower()
    t = []
    if any(x in low for x in ("bonheur", "malheur", "solitude", "ennui", "désespoir", "desesper", "larmes", "lágrimas", "lacrime", "tränen", "слёз", "слез", "grief", "sorrow", "seinsamkeit", "solitud", "mélanc", "melanc", "trist")):
        t.append("MELANCHOLIC")
    if any(x in low for x in ("mort", "muerte", "morte", "death", "tod", "смерть", "haine", "odio", "hate", "hass", "misère", "misère", "douleur", "pain", "schmerz", "nuit", "night", "noche", "notte", "ночь")):
        t.append("DARK")
    if any(x in low for x in ("ridicule", "absurde", "absurd", "rire", "drôle", "drole", "comique", "sottise", "bêtise", "betise", "ridiculous", "lächerlich", "ridícul")):
        t.append("FUNNY")
    if any(x in low for x in ("mais ", "pourtant", "cependant", "vanité", "orgueil", "ironie", "however", "aber ", "pero ", "però", "porém", "однако")):
        t.append("IRONIC")
    if any(x in low for x in ("toujours", "jamais", "vérité", "verité", "âme", "ame", "destin", "il faut", "always", "never", "truth", "seele", "wahrheit", "siempre", "nunca", "sempre", "sempre", "всегда", "правда")):
        t.append("REFLECTIVE")
    if not t:
        t = ["REFLECTIVE"]
    out = []
    for x in t:
        if x not in out:
            out.append(x)
    return out[:3]

def pick_page(content, full, lang):
    cands = []
    for sent in split_sentences(content, lang):
        sc = score_sentence(sent, lang)
        if sc is None:
            continue
        ex, _ctx = webbuild.find(full, sent)
        if not ex:
            continue
        if any(ch.isdigit() for ch in ex) or BAD.search(ex):
            continue
        if words(ex) > 25 or words(ex) > words(sent) + 3:
            continue
        cands.append((sc, ex))
    cands.sort(key=lambda x: (-x[0], -len(x[1])))
    chosen, used = [], 0
    for sc, ex in cands:
        if words(ex) + used > 25:
            continue
        if any(ex in c or c in ex for _, c in chosen):
            continue
        chosen.append((sc, ex))
        used += words(ex)
        if len(chosen) >= 2:
            break
    if len(chosen) == 2 and (chosen[0][0] < 6 or chosen[1][0] < 6):
        chosen = chosen[:1]
    return chosen

def load_state():
    if STATE.exists():
        return json.loads(STATE.read_text(encoding="utf-8"))
    return {"next_lot": 9083, "filter": FILTER, "empty_scanned": [], "dup_skipped": [], "low_yield": [], "exhausted": [], "last": None, "leads": []}

def save_state(st):
    STATE.parent.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(st, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

def prepare(lot, target):
    TMP.mkdir(parents=True, exist_ok=True)
    st = load_state()
    if str(st.get("next_lot")) not in (str(lot), str(int(lot))):
        print(f"WARNING state next_lot={st.get('next_lot')} args lot={lot}", flush=True)
    works = json.loads(QUEUE.read_text(encoding="utf-8"))
    dedup, official, _oc = load_dedup()
    seen_titles, seen_urls = used_titles()
    empty = set(st.get("empty_scanned") or [])
    dups = set(st.get("dup_skipped") or [])
    low = set(st.get("low_yield") or [])
    exhausted = set(st.get("exhausted") or [])
    picks, scanned_empty, scanned_dup, scanned_pick = [], [], [], []
    fails = 0
    work_summaries = []
    for wi, work in enumerate(works):
        if len(picks) >= target:
            break
        key = work["prefixes"][0]
        if key in exhausted or key in low:
            continue
        lang = work["lang"]
        if picks and works[0]["lang"] != lang and all(p["lang"] == picks[0]["lang"] for p in picks):
            # un lot = une langue, pour ne pas publier de témoin sans traduction
            if picks[0]["lang"] != lang:
                break
        if picks and picks[0]["lang"] != lang:
            break
        titles = []
        prefix_used = None
        for prefix in work["prefixes"]:
            try:
                titles = list_pages(lang, prefix)
            except Exception as e:
                print("LIST FAIL", prefix, e, flush=True)
                continue
            leaves_ = leaves(titles, prefix)
            if leaves_:
                prefix_used = prefix
                titles = leaves_
                break
        if not prefix_used:
            print("NO PAGES", work["work"], flush=True)
            exhausted.add(key)
            continue
        root_title, extract, rootrev = root_extract(lang, work["root"])
        blob = (extract or "") + " " + (root_title or "")
        if work["author_must"].lower() not in blob.lower():
            # deuxième essai : le premier chapitre
            print("AUTHOR NOT ON ROOT", work["work"], "root=", root_title, flush=True)
            work["_author_ok"] = False
        else:
            work["_author_ok"] = True
            work["_rootrev"] = rootrev
            work["_year_ok"] = str(work.get("year")) in blob if work.get("year") else False
        pending = [t for t in titles if norm_title(t) not in seen_titles and norm_title(t) not in empty and norm_title(t) not in dups]
        print(f"WORK {work['work']} leaves {len(titles)} pending {len(pending)}", flush=True)
        if not pending:
            exhausted.add(key)
            continue
        # assez de pages pour remplir le lot, pas tout le roman d'un coup
        pending = pending[: max(24, (target - len(picks)) * 3)]
        ids = revid_batch(lang, pending)
        miss_run = 0
        got = 0
        with ThreadPoolExecutor(max_workers=3) as pool:
            futs = {}
            for t in pending:
                if t not in ids:
                    fails += 1
                    continue
                canon, rev = ids[t]
                futs[pool.submit(fetch_html, lang, canon, rev)] = (t, canon, rev)
            ready = {}
            for fut in as_completed(futs):
                t, canon, rev = futs[fut]
                url, full, content, validated = fut.result()
                ready[t] = (url, full, content, validated, canon, rev)
        for t in pending:
            if len(picks) >= target + 8:
                break
            if t not in ready:
                continue
            url, full, content, validated, canon, rev = ready[t]
            if not full:
                fails += 1
                continue
            if url in seen_urls:
                continue
            if prefix_used.endswith("/") and "/" not in canon:
                scanned_empty.append(norm_title(canon))
                continue
            root_name = work["work"].lower().replace("’", "'").replace("'", "")
            canon_n = norm_title(canon).lower().replace("’", "'").replace("'", "")
            if not canon_n.startswith(root_name[:24].rstrip()):
                scanned_empty.append(norm_title(canon))
                continue
            if re.search(r"auteurs contemporains|source principale|origine de|écriture de", canon, re.I):
                scanned_empty.append(norm_title(canon))
                continue
            if work["author_must"].lower() not in (content or "").lower():
                scanned_empty.append(norm_title(t))
                continue
            chosen = pick_page(content, full, lang)
            if not chosen:
                scanned_empty.append(norm_title(t))
                miss_run += 1
                continue
            miss_run = 0
            edition = ""
            m = re.search(r"Texte établi[^.]{0,140}", content or "")
            if m:
                edition = m.group(0)
            year = work.get("year") if work.get("year") and str(work["year"]) in (content or "") else None
            author = work["author"]
            level = f"transcription Wikisource oldid {rev}, page ouverte, phrase appariée sur le HTML de cette révision ; fac-similé non contrôlé par Grok Bot 2"
            if validated:
                level += " ; la page porte la mention Validé (statut contributeur Wikisource, pas un contrôle indépendant)"
            unc = ["Personnage non vérifié : la phrase n’est pas isolée comme réplique attribuée à un rôle nommé."]
            where = f"le nom « {work['author_must']} » est dans le HTML ouvert de cette page (oldid {rev})"
            if work.get("_author_ok"):
                where += f" ; il figure aussi sur la page d’œuvre « {work['root']} » (oldid {work.get('_rootrev')})"
            unc.append("Auteur « " + author + " » : " + where + ".")
            if year:
                unc.append(f"Année {year} lue sur la page ouverte.")
            else:
                unc.append("Année de publication non lue sur la page : champ year laissé vide.")
            rights = (f"{author or work['work']} : auteur mort en {work['died']}, domaine public dans l’UE au 7 novembre 2026. "
                      "Transcription Wikisource à révision figée. Fac-similé non contrôlé. L’hébergement Wikisource n’est pas un avis juridique.")
            ctx = f"Page « {canon} ». Phrase narrative ou générale ; locuteur non établi."
            ref = f"{author or 'auteur non lu'}, {work['work']}, « {canon} », {lang}.wikisource oldid {rev}."
            if edition:
                ref += " " + edition
            budget = 0
            kept_here = 0
            for sc, ex in chosen:
                if budget + words(ex) > 25:
                    continue
                hit = dedup.near(ex)
                extra = []
                if hit and hit[0] in ("exact", "inclusion"):
                    scanned_dup.append(norm_title(t))
                    print(" DUP", hit[0], hit[1], hit[2], (hit[3] or "")[:40], "||", ex[:70], flush=True)
                    continue
                if hit and hit[0] == "near":
                    print(" VOISIN non rejeté", hit[1], hit[2], (hit[3] or "")[:40], "||", ex[:70], flush=True)
                    extra.append(f"Voisin lexical non rejeté (Jaccard {hit[1]}, pas la même phrase) : {hit[2]} — {hit[3]}.")
                fp = collect.fingerprint(ex)
                off = official.matches(fp)
                if off:
                    scanned_dup.append(norm_title(t) + " :: " + ex[:40])
                    print(" OFFICIAL", off[:4], ex[:70], flush=True)
                    continue
                dedup.add(f"pending-{lot}-{len(picks)}", ex, work["work"])
                item = dict(
                    url=url, stitle=f"{author or work['work']}, {work['work']} — {canon}"[:180],
                    rev=f"oldid {rev}", rights=rights, prot=False, lang=lang, q=ex,
                    author=author, kind=work["kind"], work=work["work"], year=year,
                    medium=work["medium"], cats=work["cats"], tones=tones_for(ex, lang),
                    fr=None, level=level, grade="A", ctx=ctx, unc=unc + extra, ref=ref, olang=lang)
                picks.append({"score": sc, "title": canon, "item": item, "words": words(ex), "lang": lang})
                budget += words(ex)
                kept_here += 1
                got += 1
            if kept_here:
                scanned_pick.append(norm_title(canon))
            else:
                if not any(norm_title(t) == e or e.startswith(norm_title(t)) for e in scanned_dup):
                    scanned_empty.append(norm_title(t))
            if got >= 45:
                break
        work_summaries.append({"work": work["work"], "prefix": prefix_used, "picked_running": len(picks)})
        if len(picks) >= 25 and got > 0 and len(picks) >= target - 5:
            break
    # une langue seulement
    if picks:
        lang0 = picks[0]["lang"]
        picks = [p for p in picks if p["lang"] == lang0]
    picks = picks[:target]
    out = {"lot": str(lot), "filter": FILTER, "picks": picks, "empty": scanned_empty, "dups": scanned_dup,
           "picked_titles": scanned_pick, "exhausted_add": sorted(exhausted), "low_add": sorted(low),
           "fails": fails, "works": work_summaries}
    dest = TMP / f"picks-{lot}.json"
    dest.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    prev = TMP / f"preview-{lot}.txt"
    lines = [f"{len(picks)} phrases, fails {fails}, empty {len(scanned_empty)}, dup markers {len(scanned_dup)}"]
    for i, p in enumerate(picks, 1):
        it = p["item"]
        lines.append(f"\n{i:02d} score={p['score']} mots={p['words']} tons={','.join(it['tones'])}\n{p['title']}\n{it['q']}\nAuteur lu: {it.get('author')} année: {it.get('year')}")
    prev.write_text("\n".join(lines), encoding="utf-8")
    print(prev.read_text(encoding="utf-8"))
    print("WROTE", dest, flush=True)

def finalize(lot, drop):
    src = json.loads((TMP / f"picks-{lot}.json").read_text(encoding="utf-8"))
    drop_i = {int(x) for x in drop.split(",") if x.strip()}
    items = []
    for i, p in enumerate(src["picks"], 1):
        if i in drop_i:
            continue
        items.append(p["item"])
    if len(items) < 12:
        raise SystemExit(f"seulement {len(items)} phrases après retrait : lot trop mince")
    now = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    ref = f"grokbot2-2026-11-07-lot{lot}"
    built, miss, _over = webbuild.build(items, str(lot), ref, now)
    print("webbuild", len(built["proposals"]), "miss", len(miss), flush=True)
    if len(built["proposals"]) < 12:
        raise SystemExit("trop de phrases introuvables au rechargement")
    # budget réel et saleté
    by = defaultdict(list)
    for p in built["proposals"]:
        by[p["source_id"]].append(p)
    kept = []
    for sid, group in by.items():
        acc, n = [], 0
        for p in group:
            w = words(p["text_witness"])
            if any(ch.isdigit() for ch in p["text_witness"]):
                print("DROP digit", p["text_witness"][:80], flush=True)
                continue
            if w > 25 or n + w > 25:
                print("DROP budget", w, p["text_witness"][:60], flush=True)
                continue
            acc.append(p)
            n += w
        kept.extend(acc)
    # locators uniques
    seen = set()
    for p in kept:
        if p["locator"] in seen:
            p["identity_namespace"] = hashlib.sha1(p["text_witness"].encode()).hexdigest()[:8]
            # locator inchangé : l'espace de noms distingue l'identifiant
        seen.add(p["locator"])
    sources = {s["id"]: s for s in built["sources"] if any(p["source_id"] == s["id"] for p in kept)}
    payload = {"lot": str(lot), "sources": list(sources.values()), "proposals": kept}
    # pré-vol
    smap = {s["id"]: s for s in payload["sources"]}
    for p in payload["proposals"]:
        collect.validate_proposal(p, smap[p["source_id"]])
    outp = PHASE / f"in{lot}.json"
    outp.write_text(json.dumps(payload, ensure_ascii=False, indent=1), encoding="utf-8")
    spec = PHASE / f"l{lot}.py"
    blob = json.dumps(items, ensure_ascii=False, indent=1)
    if "'''" in blob:
        raise SystemExit("quote triple dans le témoin, arrêt")
    spec.write_text("# spécification du lot, relue par webbuild au moment de l'ingestion\nITEMS = " + blob + "\n", encoding="utf-8")
    kept_titles = {p["title"] for i, p in enumerate(src["picks"], 1) if i not in drop_i and any(k["text_witness"] == p["item"]["q"] or p["item"]["q"] in k["text_witness"] for k in kept)}
    dropped_pages = [p["title"] for i, p in enumerate(src["picks"], 1) if i in drop_i and p["title"] not in kept_titles]
    meta = {"accepted_ready": len(kept), "miss": miss, "dropped_indices": sorted(drop_i),
            "empty": list(dict.fromkeys(src["empty"] + [norm_title(t) for t in dropped_pages])),
            "dups": src["dups"], "picked_titles": src["picked_titles"],
            "exhausted_add": src["exhausted_add"], "low_add": src["low_add"],
            "works": sorted({p["work"]["title"] for p in kept}),
            "langs": sorted({p["witness_language"] for p in kept}),
            "words": sum(words(p["text_witness"]) for p in kept)}
    (TMP / f"advance-{lot}.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    print("FINAL", len(kept), "works", meta["works"], flush=True)

def apply_reprise(lot, parent, sha):
    st = load_state()
    last = st.get("last") or {}
    if str(last.get("lot")) == str(lot) and sha:
        last["sha"] = sha
        last["parent"] = parent
        st["last"] = last
        save_state(st)
        write_handoff(st)
        print("SHA", sha, flush=True)
        return
    adv = json.loads((TMP / f"advance-{lot}.json").read_text(encoding="utf-8"))
    empty = list(dict.fromkeys((st.get("empty_scanned") or []) + adv["empty"]))
    dups = list(dict.fromkeys((st.get("dup_skipped") or []) + adv["dups"]))
    low = sorted(set(st.get("low_yield") or []) | set(adv["low_add"]))
    exhausted = sorted(set(st.get("exhausted") or []) | set(adv["exhausted_add"]))
    st.update({"next_lot": int(lot) + 1, "filter": FILTER, "empty_scanned": empty, "dup_skipped": dups,
               "low_yield": low, "exhausted": exhausted,
               "last": {"lot": str(lot), "ready": adv["accepted_ready"], "sha": sha, "parent": parent,
                        "works": adv["works"], "langs": adv["langs"], "words": adv["words"]}})
    st["leads"] = lead_list(st)
    save_state(st)
    write_handoff(st)
    print("STATE next", st["next_lot"], "sha", sha, flush=True)

def lead_list(st):
    works = json.loads(QUEUE.read_text(encoding="utf-8"))
    low = set(st.get("low_yield") or [])
    exhausted = set(st.get("exhausted") or [])
    leads = []
    for w in works:
        key = w["prefixes"][0]
        if key in low or key in exhausted:
            continue
        leads.append(f"{w['lang']}:{w['work']}")
        if len(leads) >= 12:
            break
    leads.append("Puis : Zola (La Curée, Pot-Bouille, L'Œuvre), Balzac suite, Dumas, Sand, Maupassant (Bel-Ami, Une vie), Dickens suite, Tolstoï Guerre et paix, Proust si pages séparées, Aozora (Ōgai, Higuchi, Nakajima, Kajii), Eça (O Crime do Padre Amaro), Pirandello novelle, Strindberg, Lagerlöf.")
    return leads

def write_handoff(st):
    last = st.get("last") or {}
    sha = last.get("sha") or "en attente de confirmation post-push"
    body = f"""{MARK_S}
## REPRISE COURANTE

Les lignes plus anciennes qui annoncent le lot 9074 sont périmées. Reprendre ici.

- Branche exclusive : `grokbot/editorial-citations-2027` (fast-forward uniquement, pas de PR, pas de fusion).
- Dernier lot publié : **{last.get('lot')}**
- SHA de ce lot : `{sha}`
- Parent avant le lot : `{last.get('parent')}`
- Phrases prêtes dans le fichier d'entrée : {last.get('ready')} ; langues : {', '.join(last.get('langs') or [])} ; mots témoins : {last.get('words')}
- Œuvres du lot : {', '.join(last.get('works') or [])}
- Prochain lot : **{st.get('next_lot')}**
- Filtre de sélection : `{st.get('filter')}` (phrases générales, 8–24 mots, page Wikisource rouverte). Ce n'est pas une sélection éditoriale finale.
- Préfixes sans pages ou déjà parcourus : {', '.join(st.get('exhausted') or []) or 'aucun'}
- Faible rendement (laissés de côté) : {', '.join(st.get('low_yield') or []) or 'aucun'}
- Pages ouvertes sans phrase retenue (ne pas les rouvrir avec le même filtre) : {len(st.get('empty_scanned') or [])}
- Prochaines pistes : {'; '.join(st.get('leads') or [])}
- Outil : `tools/grokbot2/phase3/pipe.py` ; file : `queue_works.json` ; état : `reports/grokbot2/queue-state.json`.
- Contrôle au moment du push : `python3 tools/collect.py verify` et `python3 -m unittest discover -s tests`.
- Correction durable : `w2-8370557de28142f199346310` est l’épigraphe de Chamfort (« toute idée publique »), lue dans le Dictionnaire des idées reçues, pas une phrase de Flaubert. Si la page nomme un autre auteur juste après la phrase, ne pas garder l’auteur du volume.
- Lecture humaine obligatoire avant ingestion : le filtre `gnomic-v1` laisse passer du récit. Écarter les phrases coupées, les pages d’apparat (notes, presse, procès, « auteurs contemporains ») et les épigraphes mal attribuées.
- Titres Wikisource sans chapitres séparés (ne pas insister) : L’Éducation sentimentale, Trois contes.
- Session 9083–9085 : 79 fiches A, roman français. Ne pas enchaîner un autre roman français du XIXe.
- Lot 9086 : Voltaire, Dictionnaire philosophique, 41 fiches A, SHA `cd0c3ac92ff6225fd10f24b99d3ee0d8a6a76e3d`.
- Lot 9087 : Bacon, Essays, 36 fiches A (message de commit « 37 » inexact), SHA `8c3b9fd3727d6f5bef84981015664e766480138f`, traductions de travail. « Revenge is a kind of wild justice » déjà à l’index officiel.
- Lot 9088 : Pascal, Pensées, Desprez 1670, 25 fiches A, SHA `7e426f4e63267227a53f3ce5d792360604904f2c`.
- Lot 9089 : Bierce, The Devil’s Dictionary, 26 fiches A, SHA `8f82952ee4dc51075436daa7701f064426f73440`. Réutiliser les sources du lot 9033 sans les réécrire ; respecter le budget déjà entamé. Ne pas reprendre l’entrée « AFRICAN ».
- Pudd’nhead Wilson : épigraphes du calendrier déjà dans l’index officiel, sauf quelques phrases trop longues pour 25 mots. Lichtenberg et Goethe Maximen : pas de sous-pages. Gracián : une douzaine d’URL. Reste utile en pages uniques (25 mots) : Vauvenargues (3), La Rochefoucauld, Wilde Phrases and Philosophies, Pascal XXVIII–XXXII. Outil : `maxims.py`.
- SHA antérieurs : 9083 `59c4667b4d4f6e26f8bec6f05fe052a3c73ce63c`, 9084 `3716e46790a04ad3312788d206b14c5ab7f3b852`, 9085 `33e0ba7c614c9dea9e26e727f6cf8a427a7ede91`.
- Session 9096–9101 : Confucius (Legge) 19 `5d0d50d` ; Marc Aurèle (Long) 17 `32f3628` ; Wilde pièces 14 entrées `91430c8` ; Épictète I–III (Long) `d4d3559`, `43f57a4`, `2050cee`.
- Session 9146–9153 : Aozora Akutagawa 14 `76ed919` ; Leopardi Pensieri 11 `0fd8d09` ; Courteline 14 `371ab7f` ; Bécquer 14 `e8e2a36` ; Tchekhov 10 `e20163c` ; Miller Center 12 `3977606` ; Miyazawa 10 `f6c1381` ; Sōseki suite 12 `10344fb`. Renard Journal, Kafka, Rilke, Machado : pas de découpage propre. Intertitres muets non ouverts. Prochain lot 9154.
- Langues sans espaces : 50 caractères utiles par page, cumulés, hors ponctuation et rubi. `ingest` refuse le dépassement. L’historique n’est pas réécrit. Sept pages déjà au-dessus sont listées dans `reports/grokbot2/unspaced-char-budget.json` pour décision de Claude. Les lots 9146, 9152 et 9153 restent sous le plafond (max 36, 40 et 36). Le lot 9082 dépasse par cumul de page : 草枕 68, 人間失格 57.
{MARK_E}
"""
    text = HANDOFF.read_text(encoding="utf-8")
    if MARK_S in text:
        pre, rest = text.split(MARK_S, 1)
        _old, post = rest.split(MARK_E, 1)
        text = pre + body + post
    else:
        if not text.endswith("\n"):
            text += "\n"
        text += "\n" + body
    HANDOFF.write_text(text, encoding="utf-8")

ALLOWED = re.compile(r"^(data/(candidates|rejected)\.jsonl|sources/manifest\.json|cache/.+|batches/lot-\d+\.json|reports/grokbot2/.+|tools/grokbot2/.+|tools/collect\.py|tests/test_collect\.py|GROKBOT2-HANDOFF\.md)$")

def guard():
    out = subprocess.check_output(["git", "diff", "--cached", "--name-only"], cwd=ROOT, text=True)
    names = [n for n in out.splitlines() if n.strip()]
    bad = [n for n in names if not ALLOWED.match(n)]
    if bad:
        raise SystemExit("chemins refusés:\n" + "\n".join(bad))
    status = subprocess.check_output(["git", "diff", "--cached", "--name-status"], cwd=ROOT, text=True)
    modified_cache = []
    for line in status.splitlines():
        if not line.strip():
            continue
        code, path = line.split("\t", 1)
        if path.startswith("cache/") and code != "A" and path != "cache/ingest-ledger.json":
            modified_cache.append(path)
    if len(modified_cache) > 8:
        raise SystemExit("trop de reçus anciens modifiés:\n" + "\n".join(modified_cache[:20]))
    print(f"guard OK {len(names)} fichiers, cache modifiés hors grand livre: {len(modified_cache)}", flush=True)

def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("prepare")
    p.add_argument("lot")
    p.add_argument("--target", type=int, default=40)
    p = sub.add_parser("finalize")
    p.add_argument("lot")
    p.add_argument("--drop", default="")
    p = sub.add_parser("reprise")
    p.add_argument("lot")
    p.add_argument("--parent", required=True)
    p.add_argument("--sha", default="")
    sub.add_parser("guard")
    args = ap.parse_args()
    if args.cmd == "prepare":
        prepare(args.lot, args.target)
    elif args.cmd == "finalize":
        finalize(args.lot, args.drop)
    elif args.cmd == "reprise":
        apply_reprise(args.lot, args.parent, args.sha or None)
    else:
        guard()

if __name__ == "__main__":
    main()
