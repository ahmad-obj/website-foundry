"""Short-run helper. Keep all ten decisions in one working study."""

import argparse
import json
import re
import sys
from pathlib import Path

import combine
import proof
from judge import GATES, WEIGHTS, rank

FIELDS = list(WEIGHTS)


def assess(lines, final=False):
    rows = []
    for line in lines:
        name, marks, gates, reason = line.split("|", 3)
        if not re.fullmatch("[0-5]{8}", marks) or not reason.strip():
            raise ValueError("Supply eight scores and a comparative objection")
        failures = [] if gates == "pass" else gates.split(",")

        if set(failures) - set(GATES):
            raise ValueError("Unknown failed gate")
        row = {
            "id": name,
            "scores": dict(zip(FIELDS, map(int, marks))),
            "gates": {k: k not in failures for k in GATES},
            "challenge": reason,
            "comparison": reason,
        }
        rows.append(row)
    return rank(rows, final=final, compact=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument("action", choices=["pick", "describe", "rank", "finish"])
    p.add_argument("--genre")
    p.add_argument("--motion")
    p.add_argument("--pages")
    p.add_argument("--goal")
    p.add_argument("--assets", nargs="*", default=[])
    p.add_argument("--apple", action="store_true")
    p.add_argument("--heritage", action="store_true")
    p.add_argument("--prefer", nargs="*", default=[])
    p.add_argument("--exclude", nargs="*", default=[])
    p.add_argument("--seed", type=int, default=1)
    args = p.parse_args()
    d = args.folder
    d.mkdir(parents=True, exist_ok=True)
    path = d / "options.json"
    history = d.parent / "history.jsonl"
    if args.action == "describe":
        for n, c in enumerate(json.loads(path.read_text())["rows"], 1):
            print("Option", n)
            print(combine.explain(c))
        return
    if args.action == "pick":
        data = {
            k: getattr(args, k)
            for k in [
                "genre",
                "motion",
                "pages",
                "goal",
                "assets",
                "seed",
                "apple",
                "heritage",
                "prefer",
                "exclude",
            ]
        }
        recent = combine.history(history)
        combine.prior_art(recent)
        rows = combine.pick(combine.settings(data), recent)
        with path.open("x") as f:
            json.dump({"settings": data, "rows": rows}, f, indent=2)
        for n, c in enumerate(rows, 1):
            print(
                n,
                *[
                    c[k]
                    for k in [
                        "layout",
                        "hero",
                        "type",
                        "palette",
                        "signature",
                        "voice",
                        "nav",
                    ]
                ],
            )
        return
    body = (d / "study.md").read_text()
    result = assess([x[6:] for x in body.splitlines() if x.startswith("SCORE ")])
    print(result)
    if not result["winner"]:
        sys.exit(1)
    if args.action == "rank":
        return
    if [x for x in body.splitlines() if x.startswith("Winner:")] != [
        "Winner: " + result["winner"]
    ]:
        raise ValueError("Confirm exactly one matching winner")
    final = assess(
        [x[6:] for x in body.splitlines() if x.startswith("FINAL ")], final=True
    )
    if final["winner"] != result["winner"]:
        raise ValueError(f"Review rendered winner: {final}")
    audits = proof.review(d / "evidence/final")
    if [x for x in body.splitlines() if x.startswith("VERDICT:")] != ["VERDICT: PASS"]:
        raise ValueError("Verify first")
    payload = json.loads(path.read_text())
    a = combine.settings(payload["settings"])
    c = combine.actual(d, a)
    row = {
        "genre": a.genre,
        "motion": a.motion,
        "pages": a.pages,
        "choices": c,
        "verdict": "built",
    }
    if not (d / "complete.json").exists():
        combine.history(history)
        with history.open("a") as f:
            f.write(json.dumps(row) + "\n")
        (d / "complete.json").write_text(
            json.dumps(
                {"concepts": result, "rendered": final, "built": c, "audits": audits},
                indent=2,
            )
        )
    else:
        raise ValueError("Already recorded")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, IndexError, SyntaxError, KeyError, TypeError) as e:
        sys.exit(str(e))
