from __future__ import annotations

from pathlib import Path
from typing import Dict, Iterable, List, Optional, Set, Tuple
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.append(str(PROJECT_ROOT))

from src.config.settings import KB_PATH

try:
    from pyswip import Prolog
except ImportError as exc:  # pragma: no cover
    raise ImportError(
        "pyswip non installato. Installa le dipendenze da requirements.txt "
        "e assicurati di avere SWI-Prolog disponibile nel PATH."
    ) from exc


class CropReasoner:
    def __init__(self, kb_path: str | Path) -> None:
        self.kb_path = Path(kb_path)
        if not self.kb_path.exists():
            raise FileNotFoundError(f"Knowledge base non trovata: {self.kb_path}")

        self.prolog = Prolog()
        self.prolog.consult(str(self.kb_path.resolve()))

    def list_crops(self) -> List[str]:
        results = self.prolog.query("crop(C)")
        return sorted({row["C"] for row in results})

    def incompatible_with(self, crop: str) -> List[str]:
        query = f"incompatible({crop}, Other)"
        results = self.prolog.query(query)
        incompatible = sorted({row["Other"] for row in results if row["Other"] != crop})
        return incompatible

    def incompatible_pairs(
        self, crops: Optional[Iterable[str]] = None
    ) -> List[Tuple[str, str]]:
        selected = set(crops) if crops is not None else set(self.list_crops())
        pairs: Set[Tuple[str, str]] = set()

        for crop in sorted(selected):
            for other in self.incompatible_with(crop):
                if other in selected:
                    pair = tuple(sorted((crop, other)))
                    if pair[0] != pair[1]:
                        pairs.add(pair)

        return sorted(pairs)

    def incompatibility_map(
        self, crops: Optional[Iterable[str]] = None
    ) -> Dict[str, List[str]]:
        selected = sorted(set(crops) if crops is not None else set(self.list_crops()))
        mapping: Dict[str, List[str]] = {}

        for crop in selected:
            mapping[crop] = [
                other for other in self.incompatible_with(crop) if other in selected
            ]

        return mapping


if __name__ == "__main__":
    reasoner = CropReasoner(KB_PATH)

    print("Colture disponibili:", reasoner.list_crops())
    print("Mappa incompatibilità:", reasoner.incompatibility_map())
    print("Coppie incompatibili per CSP:", reasoner.incompatible_pairs())
