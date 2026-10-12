"""Tirage aléatoire culturel, avec cycle et assouplissement.

Le tirage n'accepte aucun contexte sportif. `draw` n'a pas de paramètre
d'entraînement, d'humeur, de performance ou de date.

Assouplissement, dans l'ordre, dès qu'un niveau ne donne aucun candidat :

0. pas encore montré dans le cycle, autre grappe, autre auteur, autre œuvre,
   autre franchise, autre thème
1. le thème n'est plus exigé
2. la franchise non plus
3. l'œuvre non plus
4. l'auteur non plus
5. la grappe non plus, tant que la fiche n'a pas été montrée
6. le cycle est épuisé : on en ouvre un nouveau

Deux fiches sans auteur, sans œuvre, sans thème ou sans franchise ne se
bloquent pas entre elles. Une valeur absente n'est pas une valeur commune.

Les fenêtres anti-répétition portent sur les derniers tirages, pas sur
une rotation de thèmes.
"""

from __future__ import annotations

from dataclasses import dataclass
from random import Random
from typing import Iterable, Sequence

from citation_engine.eligibility import is_eligible
from citation_engine.history import History, MemoryHistory
from citation_engine.model import Citation

AUTHOR_GAP = 3
WORK_GAP = 3
THEME_GAP = 2
FRANCHISE_GAP = 3
CARRY_SIZE = 3


class NoEligibleCitation(Exception):
    """Aucune fiche éligible. Le moteur n'invente pas de texte."""


@dataclass(frozen=True)
class Draw:
    citation: Citation
    relaxation: int
    new_cycle: bool


def _key(value: str | None) -> str | None:
    if value is None:
        return None
    text = value.strip().casefold()
    return text or None


class CitationEngine:
    def __init__(self, records: Iterable[dict | Citation], store=None, rng: Random | None = None) -> None:
        self._rng = rng or Random()
        self._store = store or MemoryHistory()
        self._history = self._store.load()
        self.replace_catalog(records, persist=False)

    def replace_catalog(self, records: Iterable[dict | Citation], persist: bool = True) -> None:
        by_id: dict[str, Citation] = {}
        for record in records:
            citation = record if isinstance(record, Citation) else Citation.from_record(record)
            if not citation.id:
                continue
            by_id.setdefault(citation.id, citation)
        self._by_id = by_id
        self._eligible = [item for item in by_id.values() if is_eligible(item)]
        if persist:
            self._store.save(self._history)

    @property
    def eligible_ids(self) -> tuple[str, ...]:
        return tuple(item.id for item in self._eligible)

    @property
    def cycle_shown(self) -> tuple[str, ...]:
        return tuple(self._history.cycle_shown)

    def draw(self) -> Draw:
        if not self._eligible:
            raise NoEligibleCitation("aucune citation éligible")
        eligible_ids = {item.id for item in self._eligible}
        new_cycle = False
        unseen = [item for item in self._eligible if item.id not in set(self._history.cycle_shown)]
        if not unseen:
            self._start_cycle()
            new_cycle = True
            unseen = list(self._eligible)
        chosen, level = self._pick(unseen)
        self._history.cycle_shown.append(chosen.id)
        self._history.cycle_shown = [item for item in self._history.cycle_shown if item in eligible_ids or item == chosen.id]
        self._store.save(self._history)
        return Draw(chosen, level, new_cycle)

    def _start_cycle(self) -> None:
        tail = (self._history.carry + self._history.cycle_shown)[-CARRY_SIZE:]
        self._history = History(cycle_shown=[], carry=tail)
        self._store.save(self._history)

    def _pick(self, unseen: Sequence[Citation]) -> tuple[Citation, int]:
        recent = self._history.carry + self._history.cycle_shown
        shown_clusters = {
            _key(self._by_id[item].cluster_id)
            for item in recent
            if item in self._by_id and _key(self._by_id[item].cluster_id)
        }
        steps = (
            {"theme", "franchise", "work", "author", "cluster"},
            {"franchise", "work", "author", "cluster"},
            {"work", "author", "cluster"},
            {"author", "cluster"},
            {"cluster"},
            set(),
        )
        for level, active in enumerate(steps):
            pool = [
                item
                for item in unseen
                if self._accepts(item, active, recent, shown_clusters)
            ]
            if pool:
                return self._rng.choice(pool), level
        return self._rng.choice(list(unseen)), 6

    def _accepts(self, item: Citation, active: set[str], recent: list[str], shown_clusters: set[str]) -> bool:
        if "cluster" in active:
            cluster = _key(item.cluster_id)
            if cluster and cluster in shown_clusters:
                return False
        if "author" in active and self._conflicts(item.author, recent, AUTHOR_GAP, "author"):
            return False
        if "work" in active and self._conflicts(item.work, recent, WORK_GAP, "work"):
            return False
        if "franchise" in active and self._conflicts(item.franchise, recent, FRANCHISE_GAP, "franchise"):
            return False
        if "theme" in active and self._conflicts(item.theme_key, recent, THEME_GAP, "theme"):
            return False
        return True

    def _conflicts(self, value: str | None, recent: list[str], window: int, field: str) -> bool:
        key = _key(value)
        if not key:
            return False
        for cited_id in recent[-window:]:
            previous = self._by_id.get(cited_id)
            if previous is None:
                continue
            if field == "theme":
                previous_key = _key(previous.theme_key)
            else:
                previous_key = _key(getattr(previous, field))
            if previous_key == key:
                return True
        return False
