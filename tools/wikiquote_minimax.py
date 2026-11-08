#!/usr/bin/env python3
"""Client MediaWiki (Wikiquote / Wikisource) :.pages lents, reprise sur 429/403.

Chaque page consultée est conservée avec son `oldid` (révision figée) : la preuve
reproductible est l'URL avec `?oldid=`, comme le fait Grok Bot 2 dans ses lots.
"""
from __future__ import annotations

import json
import time
import subprocess
import urllib.parse
from pathlib import Path

UA = "ProgrammeSport-Collecte/2026 (editorial citation collection; paulhug)"
CACHE = Path("/workspace/editorial/wq-cache")
CACHE.mkdir(parents=True, exist_ok=True)


def _get(url: str, tries: int = 6) -> bytes:
    """Téléchargement avec curl : urllib se fait bloquer par Wikimedia sur l'API."""
    delay = 3.0
    for attempt in range(tries):
        proc = subprocess.run(["curl", "-sL", "--max-time", "60", "-A", UA,
                               "-H", "Accept-Encoding: identity", url],
                              capture_output=True)
        out = proc.stdout
        if proc.returncode == 0 and out and not out.startswith(b"<!DOCTYPE html>Error"):
            return out
        if b"Too Many Reqs" in out or b"429" in out[:200]:
            time.sleep(min(45, delay))
            delay = min(30, delay * 1.8)
            continue
        if out:
            return out
        time.sleep(delay)
        delay = min(30, delay * 1.8)
    raise RuntimeError("échec de téléchargement : %s" % url)


def api(host: str, params: dict) -> dict:
    url = "https://%s/w/api.php?%s" % (host, urllib.parse.urlencode(params))
    raw = _get(url)
    return json.loads(raw.decode("utf-8"))


def revid_of(host: str, title: str):
    """Révision courante, si l'API répond ; None sinon (le format l'autorise)."""
    try:
        d = api(host, {"action": "query", "prop": "revisions", "titles": title,
                       "rvprop": "ids|timestamp", "rvlimit": "1",
                       "format": "json", "formatversion": "2"})
        pages = d.get("query", {}).get("pages", [])
        if pages and not pages[0].get("missing"):
            rev = (pages[0].get("revisions") or [{}])[0]
            return rev.get("revid"), rev.get("timestamp")
    except Exception:
        pass
    return None, None


def revisions(host: str, titles: list[str]) -> dict[str, dict]:
    """Révisions courantes, en un appel pour 50 titres (prop=info → lastrevid)."""
    out = {}
    for i in range(0, len(titles), 50):
        chunk = titles[i:i + 50]
        try:
            d = api(host, {"action": "query", "titles": "|".join(chunk), "prop": "info",
                           "format": "json", "formatversion": "2"})
        except Exception:
            time.sleep(10)
            continue
        for pg in d.get("query", {}).get("pages", []):
            if "missing" in pg:
                out[pg.get("title")] = {"missing": True}
            else:
                out[pg.get("title")] = {"revid": pg.get("lastrevid"), "missing": False,
                                        "pageid": pg.get("pageid")}
        time.sleep(3)
    return out


def page(host: str, title: str, revid=None) -> dict | None:
    """Contenu wikitexte d'une page, avec sa révision quand elle est connue.

    Le texte passe par `action=raw` : c'est le point d'entrée qui reste ouvert quand
    l'API MediaWiki refuse les requêtes. La révision est figée dans l'URL de preuve
    quand elle est connue ; sinon `revision` vaut null, comme l'autorise le format.
    """
    key = CACHE / ("%s__%s.json" % (host.replace(".", "_"), title.replace("/", "_")[:120]))
    if key.exists():
        raw = key.read_text(encoding="utf-8")
        return json.loads(raw) if raw != "null" else None
    quoted = urllib.parse.quote(title.replace(" ", "_"))
    raw_url = "https://%s/w/index.php?title=%s&action=raw" % (host, quoted)
    content = _get(raw_url)
    if not content or content.lstrip()[:9].lower().startswith(b"<!doctype"):
        # page absente, ou page de limitation servie en HTML : on retente
        if b"noarticletext" in content[:6000] or b"There is currently no text" in content[:6000]:
            key.write_text("null", encoding="utf-8")
            return None
        raise RuntimeError("réponse HTML inattendue")
    if revid is None:
        revid, timestamp = revid_of(host, title)
    else:
        timestamp = None
    url = ("https://%s/w/index.php?title=%s&oldid=%s" % (host, quoted, revid) if revid
           else "https://%s/w/index.php?title=%s" % (host, quoted))
    out = {"title": title, "revid": revid, "timestamp": timestamp,
           "wikitext": content.decode("utf-8", errors="replace"), "url": url, "host": host}
    key.write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
    time.sleep(6.0)
    return out


def exists(host: str, titles: list[str]) -> dict[str, bool]:
    out = {}
    for i in range(0, len(titles), 25):
        chunk = titles[i:i + 25]
        d = api(host, {"action": "query", "titles": "|".join(chunk), "format": "json", "formatversion": "2"})
        for p in d.get("query", {}).get("pages", []):
            out[p["title"]] = "missing" not in p
        time.sleep(1.2)
    return out


if __name__ == "__main__":
    import sys
    host = sys.argv[1]
    for title in sys.argv[2:]:
        p = page(host, title)
        print(title, "->", "absente" if p is None else "oldid=%s, %d car." % (p["revid"], len(p["wikitext"])))
