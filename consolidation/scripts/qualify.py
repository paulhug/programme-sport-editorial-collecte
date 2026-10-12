"""Qualification, statuts d'usage personnel et export. Ne remplace aucun texte."""

from __future__ import annotations

import hashlib
from collections import defaultdict


def assign_clusters(citations: list[dict], links: list[dict]) -> None:
    parent = {row["consolidation_id"]: row["consolidation_id"] for row in citations}

    def find(item: str) -> str:
        while parent[item] != item:
            parent[item] = parent[parent[item]]
            item = parent[item]
        return item

    for link in links:
        left, right = find(link["left_id"]), find(link["right_id"])
        if left != right:
            parent[right] = left
    groups: dict[str, list[str]] = defaultdict(list)
    for row in citations:
        groups[find(row["consolidation_id"])].append(row["consolidation_id"])
    cluster_of = {}
    for members in groups.values():
        members.sort()
        digest = hashlib.sha256("|".join(members).encode()).hexdigest()[:16]
        cluster = f"cons-cluster-{digest}"
        for member in members:
            cluster_of[member] = cluster
    for row in citations:
        row["cluster_id"] = cluster_of[row["consolidation_id"]]


def personal_status(row: dict, conflict_ids: set[str]) -> str:
    if row["consolidation_id"] in conflict_ids or row["documentary_grade"] in ("C", "D"):
        return "RIGHTS_UNCERTAIN"
    if row["documentary_grade"] == "E":
        return "SOURCE_OR_RIGHTS_BLOCKED"
    source = row.get("source") or {}
    if (
        row["documentary_grade"] in ("A", "B")
        and source.get("access") == "opened"
        and row.get("verification") == "opened_text_match"
    ):
        return "PRIVATE_USE_REVIEWED"
    return "RIGHTS_UNCERTAIN"


def apply_personal_use(citations: list[dict], conflict_ids: set[str]) -> None:
    note = (
        "Application personnelle, un seul propriétaire, non distribuée. "
        "Ce statut n'est pas une autorisation de droits ni une licence."
    )
    for row in citations:
        row["personal_use_status"] = personal_status(row, conflict_ids)
        row["public_distribution_status"] = "PUBLIC_DISTRIBUTION_REVIEW_REQUIRED"
        rights = row.setdefault("rights", {})
        rights["note"] = note
        if row["personal_use_status"] == "SOURCE_OR_RIGHTS_BLOCKED":
            rights["reuse_status"] = "blocked"
        elif row["personal_use_status"] == "PRIVATE_USE_REVIEWED":
            rights["reuse_status"] = "noted"
        else:
            rights["reuse_status"] = "unknown"


def documented_choux_link(citations: list[dict], variants: list[dict]) -> None:
    found = [row for row in citations if "plantant mes choux" in (row.get("text_witness") or "")]
    if len(found) != 2:
        return
    left, right = sorted(found, key=lambda row: row["consolidation_id"])
    pair = {left["consolidation_id"], right["consolidation_id"]}
    if any({link["left_id"], link["right_id"]} == pair for link in variants):
        return
    variants.append({
        "record_type": "duplicate_or_variant",
        "left_id": left["consolidation_id"],
        "right_id": right["consolidation_id"],
        "relation": "variant",
        "note": "Même passage des Essais : formulation condensée et texte Michaud 1907. Non fusionné.",
    })


def qualifications(citations: list[dict]) -> list[dict]:
    by_id = {row["consolidation_id"]: row for row in citations}
    choux = [row["consolidation_id"] for row in citations if "plantant mes choux" in (row.get("text_witness") or "")]
    rows = []
    for row in citations:
        grade = row["documentary_grade"]
        interesting = grade in ("D", "E") or row.get("text_witness") == "Got to. This America, man."
        if not interesting:
            continue
        proposed = None
        related = []
        if "plantant mes choux" in (row.get("text_witness") or ""):
            related = [item for item in choux if item != row["consolidation_id"]]
            sibling = by_id.get(related[0]) if related else None
            if sibling and grade == "E":
                proposed = sibling.get("text_witness")
        if row["consolidation_id"] == "cons-grok_bot-w2-1e37b9ba36c95ff564ed8193":
            reason = "Le personnage importé était Martin Brody. Il est invalidé : les sources concordantes donnent Hooper. Le texte n'est pas remplacé et la fiche reste de niveau D."
        elif row["consolidation_id"] in ("cons-grok_classique-w2-c846f226776774621c612757", "cons-grok_bot-w2-a41ee64a7b0beed6314ad9a7"):
            reason = "Le locuteur est le personnage. David Simon est le scénariste, pas l'interprète. Les deux fiches restent. Aucun texte n'est fusionné."
            related = [
                item["consolidation_id"]
                for item in citations
                if item.get("text_witness") == row.get("text_witness") and item["consolidation_id"] != row["consolidation_id"]
            ]
        elif grade == "E" and proposed:
            reason = "Formulation condensée non attestée. Le texte d'édition déjà importé est une proposition, pas un remplacement."
        elif grade == "E":
            reason = "Formulation non attestée dans la source citée par Grok Bot 2. Aucun remplacement inventé."
        elif grade == "D" and row["collector"] == "claude":
            reason = "L'audit Claude a trouvé la phrase sur une page sans lien avec l'œuvre déclarée, ou en section douteuse. Cette page n'est pas une preuve. Le texte n'est pas déclaré faux."
        elif grade == "D":
            reason = "Attribution ou formulation contestée par une source déjà citée dans la fiche. Le personnage n'est pas remplacé."
        else:
            reason = "Même texte chez deux collecteurs. L'un nomme David Simon, l'autre ne nomme personne. Attribution laissée incertaine."
            related = [
                item["consolidation_id"]
                for item in citations
                if item.get("text_witness") == row.get("text_witness") and item["consolidation_id"] != row["consolidation_id"]
            ]
        rows.append({
            "consolidation_id": row["consolidation_id"],
            "original_text": row.get("text_witness"),
            "original_author": "David Simon" if row["consolidation_id"] == "cons-grok_classique-w2-c846f226776774621c612757" else row.get("author"),
            "original_character": "Martin Brody" if row["consolidation_id"] == "cons-grok_bot-w2-1e37b9ba36c95ff564ed8193" else row.get("character"),
            "documentary_grade": grade,
            "proposed_text": proposed,
            "proposed_author": None,
            "decision": "keep_original",
            "justification": reason,
            "related_ids": related,
            "personal_use_status": row.get("personal_use_status"),
        })
    return rows


def export_rows(citations: list[dict]) -> list[dict]:
    exported = []
    for row in citations:
        work = row.get("work") or {}
        source = row.get("source") or {}
        exported.append({
            "id": row["consolidation_id"],
            "cluster_id": row.get("cluster_id"),
            "text_original": row.get("text_original"),
            "text_witness": row.get("text_witness"),
            "translation_fr": row.get("translation_fr"),
            "translation_status": row.get("translation_status"),
            "author": row.get("author"),
            "character": row.get("character"),
            "work_title": work.get("title"),
            "work_year": work.get("year"),
            "medium": work.get("medium"),
            "original_language": row.get("original_language"),
            "witness_language": row.get("witness_language"),
            "source_url": source.get("url"),
            "source_revision": source.get("revision"),
            "source_nature": source.get("nature"),
            "documentary_grade": row.get("documentary_grade"),
            "verification": row.get("verification"),
            "personal_use_status": row.get("personal_use_status"),
            "public_distribution_status": row.get("public_distribution_status"),
            "collector": row.get("collector"),
            "source_candidate_id": row.get("source_candidate_id"),
            "source_branch": row.get("source_branch"),
            "source_commit": row.get("source_commit"),
            "kind": row.get("kind"),
            "consolidation_status": row.get("consolidation_status"),
        })
    return exported
