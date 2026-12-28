"""Rank evidence-backed alternatives. No winner exits 1. Malformed input exits 2."""

import argparse
import json
import re
import sys
from pathlib import Path

WEIGHTS = {
    "brief": 18,
    "journey": 16,
    "composition": 14,
    "originality": 14,
    "motion": 14,
    "content": 8,
    "inclusion": 9,
    "delivery": 7,
}
GATES = ("requirements", "truth", "primary_path", "access", "assets", "distinctness")


def valid_text(x):
    return (
        isinstance(x, str)
        and "⟦" not in x
        and x.strip()
        and x.strip().lower() not in ("todo", "tbd", "unknown", "...", "n/a")
    )


def reason(x):
    if not valid_text(x):
        return False
    words = re.findall(r"[^\W_]+", x.casefold())
    return (
        len(x.strip()) >= 20
        and len(set(words)) >= 3
        and not re.search(
            r"\b(todo|tbd|placeholder|lorem ipsum|fill me|not tested|not checked)\b",
            x,
            re.IGNORECASE,
        )
    )


def rank(rows, final=False, *, compact=False):
    if not isinstance(rows, list) or len(rows) < (1 if final else 3):
        raise ValueError(
            "Supply at least three directions, or one rendered assessment with --final."
        )
    if final and len(rows) != 1:
        raise ValueError("Only one rendered assessment is allowed.")
    seen = set()
    results = []
    for row in rows:
        if not isinstance(row, dict):
            raise TypeError("Expected object")
        name = row.get("id")
        if not valid_text(name) or name in seen:
            raise ValueError("Missing or duplicate id")
        seen.add(name)
        gates = row.get("gates")
        scores = row.get("scores")
        if (
            not isinstance(gates, dict)
            or set(gates) != set(GATES)
            or any(type(x) != bool for x in gates.values())
        ):
            raise ValueError(f"{name}: supply booleans for {GATES}")
        if (
            not isinstance(scores, dict)
            or set(scores) != set(WEIGHTS)
            or any(type(x) != int or not 0 <= x <= 5 for x in scores.values())
        ):
            raise ValueError(f"{name}: supply integers 0-5 for {list(WEIGHTS)}")
        evidence = row.get("evidence")
        if not compact and (
            not isinstance(evidence, dict)
            or any(not reason(evidence.get(k)) for k in WEIGHTS)
        ):
            raise ValueError(f"{name}: every score requires a specific evidence note")
        if not reason(row.get("challenge")) or not reason(row.get("comparison")):
            raise ValueError(f"{name}: supply challenge and comparison")
        total = sum(w * scores[k] for k, w in WEIGHTS.items()) / 5
        failures = [k for k in gates if not gates[k]]
        failures.extend(
            k
            for k in scores
            if scores[k]
            < (
                4
                if k in ("brief", "journey", "inclusion", "motion", "originality")
                else 3
            )
        )
        if total < 85:
            failures.append("total below 85")
        results.append(
            {
                "id": name,
                "total": total,
                "failures": failures,
                "tie": [
                    scores[k] for k in ("journey", "brief", "inclusion", "delivery")
                ],
            }
        )
    results.sort(key=lambda r: (not r["failures"], r["total"], r["tie"]), reverse=True)
    top = results[0]
    tied = [
        r["id"]
        for r in results
        if not r["failures"] and (r["total"], r["tie"]) == (top["total"], top["tie"])
    ]
    return {
        "winner": tied[0] if len(tied) == 1 else None,
        "tied": tied if len(tied) > 1 else [],
        "ranking": results,
    }


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input", type=Path)
    p.add_argument("--final", action="store_true")
    a = p.parse_args()
    try:
        result = rank(json.loads(a.input.read_text()), a.final)
    except (TypeError, ValueError, OSError) as e:
        p.error(str(e))
    print(json.dumps(result, indent=2))
    sys.exit(0 if result["winner"] else 1)
