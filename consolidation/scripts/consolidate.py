#!/usr/bin/env python3
"""Import reproductible vers consolidation/. Ne modifie aucune branche source."""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "consolidation/scripts"))
import collect  # noqa: E402
import qualify  # noqa: E402

PRESERVE_STATUS = {"ready_for_review", "rejected", "rights_blocked"}
ORDER = ("work_2", "grok_classique", "grok_bot", "claude")


def git_show(repo: Path, rev: str, path: str) -> bytes:
    return subprocess.check_output(["git", "show", f"{rev}:{path}"], cwd=repo)


def load_jsonl_bytes(raw: bytes) -> list[dict]:
    rows = []
    for line in raw.splitlines():
        if line.strip():
            rows.append(json.loads(line))
    return rows


def load_manifest(repo: Path, rev: str, path: str) -> dict:
    data = json.loads(git_show(repo, rev, path))
    if isinstance(data, dict) and "sources" in data:
        data = data["sources"]
    return {item["id"]: item for item in data if isinstance(item, dict) and item.get("id")}


def grade_from_uncertainties(text: str, default: str) -> str:
    """Notes explicites seulement. « E. Flammarion » n'est pas une note."""
    blob = text or ""
    decision = [item.upper() for item in re.findall(r"Décision Grok Bot 2 phase 3\s*:\s*note\s*([ABCDE])\b", blob, re.I)]
    if "E" in decision:
        return "E"
    if "D" in decision:
        return "D"
    audit = re.findall(r"Audit Grok Bot 2 phase \d+[^:\n]{0,80}:\s*note\s*([ABCDE])\b", blob, re.I)
    if audit:
        return audit[-1].upper()
    marks = re.findall(r"(?:Note Grok Bot 2\s*:|Note d'audit\s*:)\s*([ABCDE])\b", blob, re.I)
    if marks:
        return marks[-1].upper()
    if re.search(r"erreur démontrée", blob, re.I):
        return "E"
    return default


def base_grade(nature: str | None, verification: str | None) -> str:
    if nature == "primary" and verification == "opened_text_match":
        return "A"
    if verification == "opened_text_match":
        return "B"
    return "C"


def translation_status(value: str | None) -> str:
    if not value:
        return "none"
    low = value.lower()
    if "travail" in low or "non officielle" in low or "programme sport" in low:
        return "working"
    if "officielle" in low or "doublage" in low:
        return "official"
    return "unknown"


def rights_of(record: dict, note: str | None = None) -> dict:
    protected = bool(record.get("protected"))
    review = bool(record.get("rights_review_required")) or protected
    return {
        "protected": protected,
        "rights_review_required": review,
        "reuse_status": "review_required" if review else "unknown",
        "note": note or "Disponibilité d'un témoin ne vaut pas une autorisation.",
    }


def from_candidate(row: dict, collector: str, branch: str, commit: str, manifest: dict) -> dict:
    source = manifest.get(row.get("source_id") or "", {})
    nature = source.get("nature")
    verification = row.get("verification")
    uncertainties = list(row.get("uncertainties") or [])
    grade = grade_from_uncertainties("\n".join(uncertainties), base_grade(nature, verification))
    work = row.get("work") or {}
    cid = f"cons-{collector}-{row.get('id')}"
    return {
        "record_type": "citation",
        "consolidation_id": cid,
        "source_candidate_id": row.get("id"),
        "collector": collector,
        "source_branch": branch,
        "source_commit": commit,
        "text_witness": row.get("text_witness"),
        "text_original": row.get("text_original"),
        "author": row.get("author"),
        "character": row.get("character"),
        "work": {
            "title": work.get("title"),
            "year": work.get("year"),
            "medium": work.get("medium"),
        },
        "original_language": row.get("original_language"),
        "witness_language": row.get("witness_language"),
        "translation_fr": row.get("translation_fr"),
        "translation_by": row.get("translation_by"),
        "translation_status": translation_status(row.get("translation_by") or row.get("translation_fr")),
        "locator": row.get("locator"),
        "kind": row.get("kind"),
        "source": {
            "id": row.get("source_id"),
            "url": source.get("url"),
            "title": source.get("title"),
            "revision": source.get("revision"),
            "nature": nature if nature in ("primary", "secondary") else None,
            "access": source.get("access") if source.get("access") in ("opened", "search_only") else None,
        },
        "verification": verification,
        "verified_fields": list(row.get("verified_fields") or []),
        "documentary_grade": grade,
        "rights": rights_of(row),
        "provenance": {
            "collector": collector,
            "retrieved_at": "2026-10-12T00:00:00Z",
            "path": "data/candidates.jsonl",
        },
        "consolidation_status": "contested" if grade in ("D", "E") else "pending_audit",
        "uncertainties": uncertainties,
    }


def audit_ids(text: str) -> dict[str, str]:
    found: dict[str, str] = {}
    section = ""
    for line in text.splitlines():
        if line.startswith("## "):
            section = line.lower()
        match = re.search(r"`([^`]+)`", line)
        if not match or not section:
            continue
        if "douteuse" in section or "sans lien" in section:
            found[match.group(1)] = "D"
    return found


def from_claude(row: dict, path: str, meta: dict, proofs: dict, contested: dict) -> dict:
    cid_src = row.get("id")
    proof = proofs.get(cid_src) or {}
    level = proof.get("level")
    src = proof.get("src")
    grade = "C"
    if cid_src in contested:
        grade = "D"
    elif level == "exact" and src == "wikisource":
        grade = "A"
    elif level == "exact" and src in ("wikiquote", "web"):
        grade = "B"
    elif row.get("r") == "UNCERTAIN":
        grade = "C"
    elif row.get("r") == "SOURCED":
        grade = "C"
    use = row.get("use")
    if use == "PUBLIC_DOMAIN":
        rights = {
            "protected": False,
            "rights_review_required": True,
            "reuse_status": "noted",
            "note": "Le fichier Claude indique PUBLIC_DOMAIN. Ce n'est pas un avis juridique.",
        }
    elif use == "OWN":
        rights = {
            "protected": False,
            "rights_review_required": True,
            "reuse_status": "noted",
            "note": "Texte marqué OWN par Claude. Pas une citation externe vérifiée.",
        }
    else:
        rights = {
            "protected": True,
            "rights_review_required": True,
            "reuse_status": "review_required",
            "note": "Extrait court. Aucune autorisation de publication n'est déduite.",
        }
    work = row.get("w") if isinstance(row.get("w"), dict) else {}
    original = row.get("o")
    witness_language = "fr" if row.get("t") else row.get("l")
    uncertainties = []
    if row.get("r"):
        uncertainties.append(f"Repère Claude : {row.get('r')}.")
    if row.get("k") == "ORIGINAL" or use == "OWN":
        uncertainties.append("Texte d'expérience ou formulation propre, pas un témoin externe.")
    if proof:
        uncertainties.append(f"Preuve Claude : {src or 'source non nommée'}, niveau {level}.")
    if cid_src in contested:
        uncertainties.append("Audit Claude : page douteuse ou sans lien évident avec l'entrée.")
    url = proof.get("url")
    nature = "primary" if src == "wikisource" else ("secondary" if src in ("wikiquote", "web") else None)
    return {
        "record_type": "citation",
        "consolidation_id": f"cons-claude-{cid_src}",
        "source_candidate_id": cid_src,
        "collector": "claude",
        "source_branch": meta["branch"],
        "source_commit": meta["commit"],
        "text_witness": row.get("t"),
        "text_original": original,
        "author": row.get("a"),
        "character": row.get("c"),
        "work": {
            "title": work.get("title"),
            "year": work.get("year"),
            "medium": work.get("medium"),
        },
        "original_language": row.get("l"),
        "witness_language": witness_language,
        "translation_fr": row.get("t") if original else None,
        "translation_by": row.get("tr"),
        "translation_status": translation_status(row.get("tr")),
        "locator": row.get("src"),
        "kind": row.get("k"),
        "source": {
            "id": f"claude:{path}:{cid_src}",
            "url": url,
            "title": proof.get("page") or row.get("src"),
            "revision": str(proof.get("revid")) if proof.get("revid") else None,
            "nature": nature,
            "access": "opened" if proof else None,
        },
        "verification": "opened_text_match" if level == "exact" else None,
        "verified_fields": ["text_witness"] if level == "exact" else [],
        "documentary_grade": grade,
        "rights": rights,
        "provenance": {
            "collector": "claude",
            "retrieved_at": "2026-10-12T00:00:00Z",
            "path": f"editorial-2027/src/main/resources/editorial/{path}",
        },
        "consolidation_status": "contested" if grade in ("D", "E") else "pending_audit",
        "uncertainties": uncertainties,
    }


def load_previous(path: Path) -> dict[str, dict]:
    if not path.exists() or not path.read_text().strip():
        return {}
    rows = {}
    for line in path.read_text().splitlines():
        if line.strip():
            row = json.loads(line)
            rows[row["consolidation_id"]] = row
    return rows


def apply_previous(row: dict, previous: dict[str, dict]) -> dict:
    old = previous.get(row["consolidation_id"])
    if not old:
        return row
    if old.get("consolidation_status") in PRESERVE_STATUS:
        row["consolidation_status"] = old["consolidation_status"]
        if old.get("documentary_grade"):
            row["documentary_grade"] = old["documentary_grade"]
    return row


def exact_and_variants(rows: list[dict]) -> tuple[list[dict], list[dict], int]:
    grouped: dict[str, list[dict]] = defaultdict(list)
    fingerprints = []
    for row in rows:
        fp = collect.fingerprint(row.get("text_witness") or "")
        fingerprints.append(fp)
        grouped[fp["sha256"]].append(row)
    duplicates = []
    for group in grouped.values():
        if len(group) < 2:
            continue
        anchor = group[0]
        authors = {(item.get("author") or "").strip().lower() for item in group}
        note = None
        if len(authors) > 1:
            note = "Même texte normalisé, attributions différentes. Non fusionné."
        for other in group[1:]:
            duplicates.append({
                "record_type": "duplicate_or_variant",
                "left_id": anchor["consolidation_id"],
                "right_id": other["consolidation_id"],
                "relation": "exact",
                "note": note,
            })
            if other["consolidation_status"] == "pending_audit":
                other["consolidation_status"] = "duplicate_candidate"
    variants = []
    postings: dict[str, list[int]] = defaultdict(list)
    for index, fp in enumerate(fingerprints):
        if fp["length"] < 24:
            continue
        for gram in fp["grams"]:
            postings[gram].append(index)
    seen = set()
    for indexes in postings.values():
        if len(indexes) < 2 or len(indexes) > 12:
            continue
        for left in range(len(indexes)):
            for right in range(left + 1, len(indexes)):
                a, b = indexes[left], indexes[right]
                if fingerprints[a]["sha256"] == fingerprints[b]["sha256"]:
                    continue
                pair = (a, b) if a < b else (b, a)
                if pair in seen:
                    continue
                ga, gb = set(fingerprints[a]["grams"]), set(fingerprints[b]["grams"])
                score = len(ga & gb) / len(ga | gb)
                if score < 0.85:
                    continue
                seen.add(pair)
                variants.append({
                    "record_type": "duplicate_or_variant",
                    "left_id": rows[a]["consolidation_id"],
                    "right_id": rows[b]["consolidation_id"],
                    "relation": "variant",
                    "note": "Forte proximité de formulation. Identité non tranchée, non fusionné.",
                })
    by_witness = defaultdict(list)
    for index, fp in enumerate(fingerprints):
        by_witness[fp["sha256"]].append(index)
    linked = set()
    for index, row in enumerate(rows):
        translated = row.get("translation_fr")
        if not translated:
            continue
        sha = collect.fingerprint(translated)["sha256"]
        for other in by_witness.get(sha, []):
            if other == index:
                continue
            pair = (index, other) if index < other else (other, index)
            if pair in linked:
                continue
            linked.add(pair)
            variants.append({
                "record_type": "duplicate_or_variant",
                "left_id": rows[pair[0]]["consolidation_id"],
                "right_id": rows[pair[1]]["consolidation_id"],
                "relation": "variant",
                "note": "La traduction française de l'une est identique au témoin de l'autre. Non fusionné.",
            })
    return duplicates, variants, len(grouped)


def source_rows(citations: list[dict]) -> list[dict]:
    seen = {}
    for row in citations:
        source = row.get("source") or {}
        key = source.get("id") or row["consolidation_id"]
        if key in seen:
            continue
        seen[key] = {
            "record_type": "source",
            "source_id": key,
            "collector": row["collector"],
            "source_branch": row.get("source_branch"),
            "source_commit": row.get("source_commit"),
            "url": source.get("url"),
            "title": source.get("title"),
            "revision": source.get("revision"),
            "nature": source.get("nature"),
            "access": source.get("access"),
            "rights_note": (row.get("rights") or {}).get("note"),
        }
    return list(seen.values())


def write_jsonl(path: Path, rows: list[dict]) -> None:
    path.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows))


def validate(citations: list[dict], sources: list[dict]) -> None:
    ids = [row["consolidation_id"] for row in citations]
    if len(ids) != len(set(ids)):
        raise SystemExit("identifiants de consolidation en double")
    grades = {"A", "B", "C", "D", "E"}
    collectors = {"work_2", "grok_classique", "grok_bot", "claude"}
    for row in citations:
        if row["collector"] not in collectors:
            raise SystemExit(f"collecteur inconnu {row['consolidation_id']}")
        if not row.get("provenance", {}).get("path"):
            raise SystemExit(f"provenance absente {row['consolidation_id']}")
        if row.get("documentary_grade") not in grades:
            raise SystemExit(f"niveau absent {row['consolidation_id']}")
        if not row.get("cluster_id") or not row.get("personal_use_status"):
            raise SystemExit(f"qualification absente {row['consolidation_id']}")
        if row["public_distribution_status"] != "PUBLIC_DISTRIBUTION_REVIEW_REQUIRED":
            raise SystemExit(f"distribution publique inattendue {row['consolidation_id']}")
        if row["personal_use_status"] == "PUBLIC_DOMAIN_CONFIRMED":
            raise SystemExit(f"domaine public non démontré {row['consolidation_id']}")
    if len({row["source_id"] for row in sources}) != len(sources):
        raise SystemExit("sources en double")


def dashboard(citations, duplicates, variants, rejected_counts, contested_rows) -> str:
    raw = len(citations)
    exact = sum(1 for row in duplicates if row["relation"] == "exact")
    unique = len({row["cluster_id"] for row in citations})
    verified = sum(
        1
        for row in citations
        if row["documentary_grade"] == "A"
        and row.get("verification") == "opened_text_match"
        and (row.get("author") or row.get("character"))
    )
    usable = sum(1 for row in citations if row.get("personal_use_status") == "PRIVATE_USE_REVIEWED")
    blocked = sum(1 for row in citations if row.get("personal_use_status") == "SOURCE_OR_RIGHTS_BLOCKED")
    uncertain = sum(1 for row in citations if row.get("personal_use_status") == "RIGHTS_UNCERTAIN")
    primary_sources = len({
        (row.get("source") or {}).get("url")
        for row in citations
        if (row.get("source") or {}).get("nature") == "primary" and (row.get("source") or {}).get("url")
    })
    by_collector = Counter(row["collector"] for row in citations)
    by_grade = Counter(row["documentary_grade"] for row in citations)
    by_lang = Counter(row.get("witness_language") or "inconnue" for row in citations)
    by_medium = Counter((row.get("work") or {}).get("medium") or "non renseigné" for row in citations)
    authors = Counter(row.get("author") or "non nommé" for row in citations)
    works = Counter((row.get("work") or {}).get("title") or "non renseignée" for row in citations)
    contested = sum(1 for row in citations if row["documentary_grade"] in ("D", "E") or row["consolidation_status"] == "contested")
    review = sum(1 for row in citations if (row.get("rights") or {}).get("reuse_status") == "review_required")
    noted = sum(1 for row in citations if (row.get("rights") or {}).get("reuse_status") == "noted")
    sources = len({(row.get("source") or {}).get("id") for row in citations})

    def top(counter, limit=8):
        return ", ".join(f"{name} {count}" for name, count in counter.most_common(limit))

    return f"""# Tableau de bord

Consolidation du 2026-10-12. Les fiches restent séparées : un doublon exact n'est pas détruit.

| Indicateur | Valeur |
|---|---|
| Contributions brutes importées | {raw} |
| Entrées uniques (grappes, fiches conservées) | {unique} |
| Vérifiées (niveau A, témoin ouvert, auteur ou personnage) | {verified} |
| Exploitables pour l'usage personnel, sans licence | {usable} |
| Incertaines | {uncertain} |
| Bloquées (erreur de formulation démontrée) | {blocked} |
| Doublons exacts (liens, fiches conservées) | {exact} |
| Variantes non fusionnées | {len(variants)} |
| Sources distinctes | {sources} |
| Sources primaires distinctes (URL) | {primary_sources} |
| Contestées | {len(contested_rows)} |
| Domaine public confirmé | 0 |
| Distribution publique | examen requis pour toutes |

Aucune fiche n'est déclarée libre de droits, y compris pour l'usage personnel. `PRIVATE_USE_REVIEWED` signifie seulement : témoin ouvert de niveau A ou B, fiche non contestée, envisageable dans l'application privée d'un seul propriétaire. La distribution publique reste à examiner pour toutes. `PUBLIC_DOMAIN_CONFIRMED` n'est pas utilisé : le marquage `PUBLIC_DOMAIN` d'un fichier Claude n'a pas été vérifié.

## Par collecteur

| Collecteur | Fiches |
|---|---|
| Work 2 | {by_collector['work_2']} |
| Grok classique | {by_collector['grok_classique']} |
| Grok Bot 2 | {by_collector['grok_bot']} |
| Claude | {by_collector['claude']} |

## Niveau documentaire

| Niveau | Sens | Fiches |
|---|---|---|
| A | source primaire identifiée | {by_grade['A']} |
| B | source secondaire ouverte | {by_grade['B']} |
| C | vérification insuffisante | {by_grade['C']} |
| D | formulation ou attribution contestée | {by_grade['D']} |
| E | erreur démontrée | {by_grade['E']} |

Langues du témoin, les plus nombreuses : {top(by_lang)}.

Médiums, les plus nombreux : {top(by_medium)}.

Auteurs les plus présents : {top(authors)}.

Œuvres les plus présentes : {top(works)}.

Rejets d'ingestion laissés hors catalogue : Work 2 {rejected_counts['work_2']}, Grok classique {rejected_counts['grok_classique']}, Grok Bot 2 {rejected_counts['grok_bot']}.
"""


def coverage(config, counts, rejected_counts) -> str:
    commits = config["commits"]
    claude = config["claude"]
    lines = [
        "# Couverture des collecteurs",
        "",
        "Aucune branche source n'a été modifiée. Les fichiers d'origine n'ont pas été déplacés.",
        "",
        "| Agent | Dépôt | Branche | HEAD consulté | Importées | Exclues |",
        "|---|---|---|---|---|---|",
        f"| Work 2 | `{commits['work_2']['repo']}` | `{commits['work_2']['branch']}` | `{commits['work_2']['commit']}` | {counts['work_2']} | rejets d'ingestion {rejected_counts['work_2']} |",
        f"| Grok classique | `{commits['grok_classique']['repo']}` | `{commits['grok_classique']['branch']}` | `{commits['grok_classique']['commit']}` | {counts['grok_classique']} | rejets {rejected_counts['grok_classique']} ; les fiches déjà sur main ne sont pas comptées une seconde fois |",
        f"| Grok Bot 2 | `{commits['grok_bot']['repo']}` | `{commits['grok_bot']['branch']}` | `{commits['grok_bot']['commit']}` | {counts['grok_bot']} | rejets {rejected_counts['grok_bot']} ; la copie des fiches Work 2 et Grok classique présentes sur cette branche n'est pas réattribuée |",
        f"| Claude | `{claude['repo']}` | `{claude['branch']}` | `{claude['commit']}` | {counts['claude']} | mécanismes d'affichage Kotlin non importés ; `shards.txt` ignoré |",
    ]
    for item in config["excluded"]:
        lines.append(
            f"| non importé | `{item['repo']}` | `{item['branch']}` | `{item['commit']}` | 0 | {item['reason']} |"
        )
    lines += [
        "",
        "## Fichiers analysés",
        "",
        "- Work 2, Grok classique, Grok Bot 2 : `data/candidates.jsonl`, `sources/manifest.json`, `data/rejected.jsonl`. HANDOFF Bot : `GROKBOT2-HANDOFF.md`, `reports/grokbot2/RAPPORT-PHASE2.md`.",
        "- Claude : `editorial-2027/src/main/resources/editorial/*.jsonl`, `tools/editorial/verified.jsonl`, `docs/generated/editorial/AUDIT-SOURCED.md`.",
        "- Les branches Claude `dreamy-ride-lzuhsy` et `programme-sport-handoff-jjr9go` n'ont pas ce dossier.",
        "- `programme-sport-lab` : dépôts outdoor et sport, sans registre culturel importable à l'examen de `content/`.",
        "",
        "## Actualisation",
        "",
        "`python3 consolidation/scripts/consolidate.py` relit les commits fixés dans `consolidation/scripts/sources.json`.",
        "Un lot nouveau se prend en avançant le commit du collecteur dans ce fichier, puis en relançant le script.",
        "Une fiche déjà présente garde son statut s'il vaut `ready_for_review`, `rejected` ou `rights_blocked`.",
        "Les autres statuts sont recalculés. Les identifiants `cons-...` ne changent pas.",
        "",
    ]
    return "\n".join(lines)


EXPORT_SCHEMA = """# Export citations v1

Fichier : `consolidation/export/citations.jsonl`. UTF-8, une fiche JSON par ligne.
Destiné à une lecture locale ultérieure. Ce n'est pas un import Android et ce n'est pas un APK.

| Champ | Sens |
|---|---|
| `id` | Identifiant stable `cons-{collecteur}-{id source}` |
| `cluster_id` | Grappe. Plusieurs fiches peuvent partager une grappe. Aucune n'est supprimée. |
| `text_witness` | Texte lu. Non réécrit même si une qualification propose autre chose. |
| `text_original` | Original lorsqu'il est distinct du témoin. Sinon null. |
| `translation_fr` | Traduction française de travail, ou null. |
| `translation_status` | `none`, `working`, `official` ou `unknown` |
| `author`, `character` | Peuvent rester null. |
| `work_title`, `work_year`, `medium` | Œuvre telle que la source l'a donnée. |
| `original_language`, `witness_language` | Langue de l'œuvre et langue du témoin. |
| `source_url`, `source_revision`, `source_nature` | Preuve. `primary` n'est pas une URL quelconque. |
| `documentary_grade` | A à E. |
| `verification` | `opened_text_match` seulement si le fragment a été lu. |
| `personal_use_status` | Usage privé examiné, incertain, ou bloqué. Jamais une licence. |
| `public_distribution_status` | Toujours `PUBLIC_DISTRIBUTION_REVIEW_REQUIRED` dans cette version. |
| `collector`, `source_branch`, `source_commit`, `source_candidate_id` | Provenance. |

Relancer `python3 consolidation/scripts/consolidate.py` reconstruit ce fichier. Les identifiants ne changent pas si les commits sources ne changent pas.
"""


def handoff_text(citations, duplicates, variants, contested_rows) -> str:
    grades = Counter(row["documentary_grade"] for row in citations)
    uses = Counter(row["personal_use_status"] for row in citations)
    verified = sum(
        1
        for row in citations
        if row["documentary_grade"] == "A"
        and row.get("verification") == "opened_text_match"
        and (row.get("author") or row.get("character"))
    )
    primary = len({
        (row.get("source") or {}).get("url")
        for row in citations
        if (row.get("source") or {}).get("nature") == "primary" and (row.get("source") or {}).get("url")
    })
    return f"""# HANDOFF — consolidation éditoriale

Pour Cursor, plus tard. Ne pas intégrer dans l'application à partir de ce seul document. Aucun APK.

## État

- Branche : `grok/consolidation-editoriale-2027`
- Collectées : {len(citations)}
- Uniques (grappes) : {len({row['cluster_id'] for row in citations})}
- Vérifiées (A, témoin ouvert, auteur ou personnage) : {verified}
- Exploitables pour l'usage personnel, sans être libres de droits : {uses['PRIVATE_USE_REVIEWED']}
- Incertaines : {uses['RIGHTS_UNCERTAIN']}
- Bloquées : {uses['SOURCE_OR_RIGHTS_BLOCKED']}
- Domaine public confirmé : 0
- Sources primaires distinctes : {primary}
- Niveaux : A {grades['A']}, B {grades['B']}, C {grades['C']}, D {grades['D']}, E {grades['E']}
- Doublons exacts : {len(duplicates)}. Variantes : {len(variants)}. Contestations ouvertes : {len(contested_rows)}.

## Fichiers

- `consolidation/export/citations.jsonl` : format de lecture.
- `consolidation/export/SCHEMA.md` : champs.
- `consolidation/catalogue/citations-consolidees.jsonl` : catalogue complet.
- `consolidation/audits/qualifications.jsonl` : originaux conservés et propositions, pour les fiches D, E et l'attribution contradictoire.
- `consolidation/audits/citations-contestees.jsonl` : registre distinct.
- `consolidation/scripts/sources.json` : commits des collecteurs. Aucun n'avait bougé au contrôle du 2026-10-12.

## Décisions encore ouvertes

- Les 13 fiches Claude de niveau D n'ont pas de preuve rattachée à l'œuvre. Le texte est gardé, non authentifié.
- *Jaws* : le personnage importé Brody est invalidé. Hooper est le locuteur retenu. Le texte n'est pas remplacé. La fiche reste de niveau D.
- Montaigne : la formulation condensée reste en E. Le texte Michaud 1907 est une autre fiche, reliée comme variante.
- Shackleton : la formulation courte n'est pas attestée. Aucun nouveau texte n'est inventé.
- « Got to. This America, man. » : le locuteur est le personnage. David Simon n'est pas l'interprète. Les deux fiches restent.
- Aucune fiche n'est `PUBLIC_DOMAIN_CONFIRMED`.

## Hors périmètre

Branches sources non modifiées. Pas de merge vers `main`. Pas d'APK. Pas de publication du catalogue.
"""


def located(value: str) -> Path:
    raw = Path(value)
    found = raw if raw.is_absolute() else (ROOT / raw)
    if not found.exists():
        raise SystemExit(f"Chemin introuvable : {value}. Les sources se lisent dans le dépôt, pas dans un dossier /tmp.")
    return found.resolve()


def apply_ma09(citations: list[dict]) -> None:
    """Décisions d'audit déjà documentées. Le texte n'est pas réécrit."""
    jaws = "Décision MA-09 : le personnage importé Martin Brody est invalidé. Hooper est le locuteur retenu. Le texte n'est pas remplacé. La fiche reste de niveau D."
    wire = "Décision MA-09 : le locuteur est le personnage. David Simon est le scénariste, pas l'interprète. Les deux fiches restent."
    for row in citations:
        notes = row.setdefault("uncertainties", [])
        if row["consolidation_id"] == "cons-grok_bot-w2-1e37b9ba36c95ff564ed8193" and row.get("character") == "Martin Brody":
            row["character"] = "Hooper"
            if jaws not in notes:
                notes.append(jaws)
        if row["consolidation_id"] in ("cons-grok_classique-w2-c846f226776774621c612757", "cons-grok_bot-w2-a41ee64a7b0beed6314ad9a7"):
            if row.get("author") == "David Simon":
                row["author"] = None
            if wire not in notes:
                notes.append(wire)


def contest_claim(row: dict) -> str:
    if row["consolidation_id"] == "cons-grok_bot-w2-1e37b9ba36c95ff564ed8193":
        return "Attribution : Brody est invalidé. Le locuteur retenu est Hooper. La formulation n'est pas remplacée."
    if row["documentary_grade"] == "E":
        return "Formulation : le texte court n'est pas attesté dans la source citée. Aucun remplacement."
    if row["collector"] == "claude":
        return "Preuve : la page citée ne rattache pas la phrase à l'œuvre déclarée. Le texte n'est pas déclaré faux."
    return "Attribution ou formulation contestée. Le texte original est conservé."


def main() -> None:
    config = json.loads((ROOT / "consolidation/scripts/sources.json").read_text())
    repo = located(config["collecte_repo"])
    previous = load_previous(ROOT / "consolidation/catalogue/citations-consolidees.jsonl")
    owned = {
        "work_2": set(),
        "grok_classique": set(),
    }
    rows_by_id: dict[str, dict] = {}
    rejected_counts = {}
    for collector in ("work_2", "grok_classique", "grok_bot"):
        meta = config["commits"][collector]
        raw = git_show(repo, meta["commit"], meta["path"])
        rows = load_jsonl_bytes(raw)
        manifest = load_manifest(repo, meta["commit"], meta["manifest"])
        try:
            rejected = git_show(repo, meta["commit"], "data/rejected.jsonl")
            rejected_counts[collector] = rejected.count(b"\n")
        except subprocess.CalledProcessError:
            rejected_counts[collector] = 0
        if collector == "work_2":
            owned["work_2"] = {row["id"] for row in rows}
        elif collector == "grok_classique":
            owned["grok_classique"] = {row["id"] for row in rows} - owned["work_2"]
        for row in rows:
            if collector == "grok_classique" and row["id"] not in owned["grok_classique"]:
                continue
            if collector == "grok_bot" and (row["id"] in owned["work_2"] or row["id"] in owned["grok_classique"]):
                continue
            if collector == "work_2" or row["id"] in owned.get(collector, {row["id"]}):
                built = from_candidate(row, collector, meta["branch"], meta["commit"], manifest)
                rows_by_id[built["consolidation_id"]] = built
        # grok_bot ids are those not already owned; the loop above handles it
        # but work_2/classique condition is a bit tangled. Rebuild bot cleanly below if needed.
    # The loop's bot branch uses `row['id'] in owned` only when collector is bot via the continue.
    # work_2 always builds. classique builds only owned. bot builds only new. Good.
    claude_meta = config["claude"]
    claude_dir = located(claude_meta["dir"])
    proofs = {}
    for line in (claude_dir / claude_meta["verified"]).read_text().splitlines():
        if line.strip():
            item = json.loads(line)
            proofs[item.get("id")] = item
    contested = audit_ids((claude_dir / claude_meta["audit"]).read_text())
    claude_count = 0
    for path in sorted(claude_dir.glob("*.jsonl")):
        if path.name == claude_meta["verified"]:
            continue
        for line in path.read_text().splitlines():
            if not line.strip() or line.lstrip().startswith("//"):
                continue
            built = from_claude(json.loads(line), path.name, claude_meta, proofs, contested)
            rows_by_id[built["consolidation_id"]] = built
            claude_count += 1
    citations = [apply_previous(rows_by_id[key], previous) for key in sorted(rows_by_id)]
    apply_ma09(citations)
    # Stable order for duplicate anchors: collector order then id.
    rank = {name: index for index, name in enumerate(ORDER)}
    citations.sort(key=lambda row: (rank[row["collector"]], row["source_candidate_id"] or ""))
    duplicates, variants, _groups = exact_and_variants(citations)
    citations.sort(key=lambda row: row["consolidation_id"])
    contested_rows = [
        {
            "record_type": "contestation",
            "consolidation_id": row["consolidation_id"],
            "claim": contest_claim(row),
            "status": "open",
        }
        for row in citations
        if row["documentary_grade"] in ("D", "E")
    ]
    contested_ids = {row["consolidation_id"] for row in contested_rows}
    for link in duplicates:
        if link.get("note") and "attributions" in link["note"]:
            for cid in (link["left_id"], link["right_id"]):
                if cid not in contested_ids:
                    contested_rows.append({
                        "record_type": "contestation",
                        "consolidation_id": cid,
                        "claim": "Même texte, attributions différentes.",
                        "status": "open",
                    })
                    contested_ids.add(cid)
    qualify.documented_choux_link(citations, variants)
    qualify.assign_clusters(citations, duplicates + variants)
    conflict_ids = {
        cid
        for link in duplicates
        if link.get("note") and "attributions" in link["note"]
        for cid in (link["left_id"], link["right_id"])
    }
    qualify.apply_personal_use(citations, conflict_ids)
    sources = source_rows(citations)
    qualification_rows = qualify.qualifications(citations)
    exported = qualify.export_rows(citations)
    rights_rows = [
        {
            "record_type": "rights",
            "consolidation_id": row["consolidation_id"],
            "reuse_status": row["rights"]["reuse_status"],
            "personal_use_status": row["personal_use_status"],
            "note": row["rights"].get("note"),
        }
        for row in citations
    ]
    validate(citations, sources)
    out = ROOT / "consolidation"
    write_jsonl(out / "catalogue/citations-consolidees.jsonl", citations)
    write_jsonl(out / "provenance/registre-sources.jsonl", sources)
    write_jsonl(out / "audits/doublons-variantes.jsonl", duplicates + variants)
    write_jsonl(out / "audits/citations-contestees.jsonl", contested_rows)
    write_jsonl(out / "audits/droits-reutilisation.jsonl", rights_rows)
    write_jsonl(out / "audits/qualifications.jsonl", qualification_rows)
    (out / "export").mkdir(exist_ok=True)
    write_jsonl(out / "export/citations.jsonl", exported)
    counts = Counter(row["collector"] for row in citations)
    (out / "rapports/tableau-de-bord.md").write_text(dashboard(citations, duplicates, variants, rejected_counts, contested_rows))
    (out / "rapports/couverture-collecteurs.md").write_text(coverage(config, counts, rejected_counts))
    (out / "export/SCHEMA.md").write_text(EXPORT_SCHEMA)
    (out / "HANDOFF.md").write_text(handoff_text(citations, duplicates, variants, contested_rows))
    print(json.dumps({
        "raw": len(citations),
        "unique_clusters": len({row["cluster_id"] for row in citations}),
        "exact_duplicates": len(duplicates),
        "variants": len(variants),
        "contested": len(contested_rows),
        "by_collector": dict(counts),
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
