"""Mémoire de cycle. Le fichier survit au redémarrage du processus."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class History:
    cycle_shown: list[str] = field(default_factory=list)
    carry: list[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {"version": 1, "cycle_shown": list(self.cycle_shown), "carry": list(self.carry)}

    @classmethod
    def from_dict(cls, raw: dict) -> "History":
        return cls(
            cycle_shown=[str(item) for item in raw.get("cycle_shown") or []],
            carry=[str(item) for item in raw.get("carry") or []],
        )


class MemoryHistory:
    def __init__(self, history: History | None = None) -> None:
        self.history = history or History()

    def load(self) -> History:
        return self.history

    def save(self, history: History) -> None:
        self.history = history


class JsonFileHistory:
    def __init__(self, path: Path) -> None:
        self.path = Path(path)

    def load(self) -> History:
        if not self.path.exists():
            return History()
        return History.from_dict(json.loads(self.path.read_text(encoding="utf-8")))

    def save(self, history: History) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        payload = json.dumps(history.to_dict(), ensure_ascii=False, indent=2) + "\n"
        temporary = self.path.with_suffix(self.path.suffix + ".tmp")
        temporary.write_text(payload, encoding="utf-8")
        temporary.replace(self.path)
