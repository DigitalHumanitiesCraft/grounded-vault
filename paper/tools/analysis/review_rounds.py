"""Separate first and repeat verdicts in the historical script pipeline.

Run from paper with python tools/analysis/review_rounds.py. The findings table
omits passing distillate pairs. Count recorded reservations only, retaining the
layer and document since an anchor alone can recur in unrelated documents.
"""

import csv
from collections import Counter
from pathlib import Path

DATA = Path("10_markdown/data/review-findings-2026-08-10.csv")


def main() -> None:
    seen: set[tuple[str, str, str, str]] = set()
    flagged: dict[str, set[tuple[str, str, str]]] = {"1": set(), "2": set()}
    counts: Counter[tuple[str, str]] = Counter()
    drift: Counter[str] = Counter()
    with DATA.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            layer, cycle = row["layer"], row["round"]
            key = layer, row["document"], row["anchor"]
            verdict = row["verdict"]
            if cycle not in flagged or layer not in {
                "assertion",
                "chapter",
                "distillate",
            }:
                raise ValueError(f"Unknown layer or round in {row}")
            if not all(key) or (cycle, *key) in seen:
                raise ValueError(f"Missing or duplicate review key in {row}")
            seen.add((cycle, *key))
            if verdict == "fully supports":
                continue
            if verdict not in {
                "partially supports",
                "overreaches",
                "contradicts",
                "not in the text",
            }:
                raise ValueError(f"Unknown verdict in {row}")
            flagged[cycle].add(key)
            counts[cycle, layer] += 1
            if row["category"] == "modality drift":
                drift[cycle] += 1
    parts = []
    for cycle, keys in flagged.items():
        by_layer = ", ".join(
            f"{layer} {counts[cycle, layer]}"
            for layer in ("distillate", "assertion", "chapter")
        )
        parts.append(
            f"round {cycle} below full support {len(keys)} ({by_layer}), modality drift {drift[cycle]}"
        )
    parts.append(f"keys flagged in both rounds {len(flagged['1'] & flagged['2'])}")
    print(" | ".join(parts))


if __name__ == "__main__":
    main()
