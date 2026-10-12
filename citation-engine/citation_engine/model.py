"""Fiche lue par le moteur. Les champs sportifs sont ignorés."""

from __future__ import annotations

from dataclasses import dataclass


def _clean(value) -> str | None:
    if value is None:
        return None
    text = str(value).strip()
    return text or None


@dataclass(frozen=True)
class Citation:
    id: str
    text: str
    cluster_id: str | None = None
    author: str | None = None
    work: str | None = None
    medium: str | None = None
    theme: str | None = None
    franchise: str | None = None
    grade: str | None = None
    personal_use_status: str | None = None

    @property
    def theme_key(self) -> str | None:
        """Pas de thème dans l'export : le médium sert de substitut, sans rotation imposée."""
        return self.theme or self.medium

    @classmethod
    def from_record(cls, record: dict) -> "Citation":
        return cls(
            id=_clean(record.get("id")) or "",
            text=_clean(record.get("text_witness") or record.get("text")) or "",
            cluster_id=_clean(record.get("cluster_id")),
            author=_clean(record.get("author")),
            work=_clean(record.get("work_title") or record.get("work")),
            medium=_clean(record.get("medium")),
            theme=_clean(record.get("theme")),
            franchise=_clean(record.get("franchise")),
            grade=_clean(record.get("documentary_grade") or record.get("grade")),
            personal_use_status=_clean(record.get("personal_use_status")),
        )
