"""Manage local study artifacts. Run with python3 -B. No network or model calls."""

import argparse
import json
import os
import re
import shutil
import sys
from hashlib import sha256
from pathlib import Path
from urllib.parse import urlsplit

import combine
import proof
from judge import rank, reason

HOME = Path(__file__).resolve().parents[1]
STAGES = {
    "brief": ["01-brief.md"],
    "knowledge": ["02-context.md", "settings.json"],
    "study": ["03-study.md"],
    "concepts": ["04-concepts.md"],
    "combination": ["05-options.json", "05-combinations.md"],
    "direction": [
        "06-comparison.md",
        "06-scores.json",
        "06-direction.md",
        "selected.json",
    ],
    "build": ["07-production.md", "07-build.md"],
    "critique": ["08-review.md"],
    "verify": ["09-verification.md", "09-scores.json"],
    "record": ["10-decisions.md", "built.json"],
}


def paths(d, stage):
    files = [d / f for f in STAGES[stage]]
    if stage == "study":
        files += sorted((d / "sources").glob("*.md"))
    if stage == "verify":
        files += sorted(
            p
            for p in (d / "evidence").rglob("*")
            if p.is_file()
            and "references" not in p.relative_to(d / "evidence").parts
            and p.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp", ".json")
        )
    return files


def fingerprint(files):
    h = sha256()
    for path in files:
        h.update(str(path.relative_to(files[0].parent)).encode())
        h.update(sha256(path.read_bytes()).digest())
    return h.hexdigest()


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def options(d):
    return combine.settings(load(d / "settings.json"))


def validate(d, stage):
    files = paths(d, stage)
    for path in files:
        if path.suffix not in (".md", ".json"):
            continue
        body = path.read_text(encoding="utf-8")
        if not body.strip() or "⟦" in body:
            raise ValueError(f"Complete {path.name}")
    if stage in ("brief", "build", "verify"):
        ids = set(re.findall(r"\bR[1-9][0-9]*\b", (d / "01-brief.md").read_text()))
        if not ids:
            raise ValueError(
                "Give acceptance criteria IDs such as R1, R2 in 01-brief.md"
            )
        if stage == "build":
            covered = set(re.findall(r"\bR[1-9][0-9]*\b", files[0].read_text()))
            if ids - covered:
                raise ValueError(
                    "Map these IDs in 07-production.md: " + str(sorted(ids - covered))
                )
        if stage == "verify":
            passed = {
                key
                for key, note in re.findall(
                    r"^PASS (R[1-9][0-9]*) — (.+)$", files[0].read_text(), re.MULTILINE
                )
                if reason(note)
            }
            if ids - passed:
                raise ValueError(
                    "Missing passing evidence for: " + str(sorted(ids - passed))
                )
    if stage == "knowledge":
        options(d)
    if stage == "study":
        sites = set()
        for file in files[1:]:
            match = re.search(r"^URL: (\S+)\s*$", file.read_text(), re.MULTILINE)
            url = urlsplit(match[1] if match else "")
            if (
                url.scheme not in ("https", "http")
                or not url.hostname
                or url.username
                or url.password
            ):
                raise ValueError(f"Check URL in {file.name}")
            sites.add(url.hostname.removeprefix("www."))
        if len(sites) < 3 and not re.search(
            r"^RESEARCH LIMITED — \S.+", files[0].read_text(), re.MULTILINE
        ):
            raise ValueError(
                "Study three distinct sites or document the actual limitation."
            )
    if stage == "combination":
        rows = load(files[0])
        if not isinstance(rows, list) or not rows:
            raise ValueError("Missing design combinations")
        for c in rows:
            combine.check(c, options(d))
    if stage in ("direction", "verify"):
        if stage == "direction":
            combine.check(load(d / "selected.json"), options(d))
        result = rank(load(files[1]), stage == "verify")
        if not result["winner"]:
            raise ValueError(f"Revise or resolve tie: {result}")
        if (
            "Winner: " + result["winner"]
            not in (d / "06-direction.md").read_text().splitlines()
        ):
            raise ValueError("Winner must match the exact ID in 06-direction.md")
    if stage == "verify":
        if [
            x for x in files[0].read_text().splitlines() if x.startswith("VERDICT:")
        ] != ["VERDICT: PASS"]:
            raise ValueError("Review open issues before marking VERDICT: PASS")
        proof.review(d / "evidence/final")
    return fingerprint(files)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "action", choices=["init", "status", "seal", "pick", "describe", "record"]
    )
    parser.add_argument("folder", type=Path)
    parser.add_argument("stage", nargs="?", choices=STAGES)
    parser.add_argument("--history", type=Path)
    args = parser.parse_args()
    d = args.folder
    state = d / "progress.json"
    hist = args.history or d.parent / "history.jsonl"
    if args.action == "init":
        shutil.copytree(HOME / "assets/run", d)
        (d / "sources").mkdir()
        (d / "evidence").mkdir()
        state.write_text("{}\n")
    done = load(state)
    pending = None
    for key in STAGES:
        files = paths(d, key)
        if not all(p.is_file() for p in files) or done.get(key) != fingerprint(files):
            pending = key
            break
    if args.action == "describe":
        for n, c in enumerate(load(d / "05-options.json"), 1):
            print("Option", n)
            print(combine.explain(c))
        return
    if args.action == "pick":
        if pending != "combination":
            raise ValueError(f"Current checkpoint is {pending}. Pick after concepts.")
        recent = combine.history(hist)
        combine.prior_art(recent)
        rows = combine.pick(options(d), recent)
        with (d / "05-options.json").open("x") as f:
            json.dump(rows, f, indent=2)
        print(len(rows), "options. Use describe to read the treatments.")
        return
    if args.action in ("seal", "record"):
        stage = "record" if args.action == "record" else args.stage
        if (
            not pending
            or stage != pending
            or (stage == "record" and args.action != "record")
        ):
            raise ValueError(f"Current checkpoint is {pending}. Finish with record.")
        digest = validate(d, stage)
        if stage == "record":
            a = options(d)
            combine.history(hist)
            c = combine.actual(d, a)
            row = {
                "genre": a.genre,
                "motion": a.motion,
                "pages": a.pages,
                "choices": c,
                "verdict": "built",
            }
            hist.parent.mkdir(parents=True, exist_ok=True)
            if (
                not hist.exists()
                or not hist.read_text().splitlines()
                or json.loads(hist.read_text().splitlines()[-1]) != row
            ):
                with hist.open("a") as f:
                    f.write(json.dumps(row) + "\n")
        i = list(STAGES).index(stage)
        updated = {s: done[s] for s in list(STAGES)[:i]}
        updated[stage] = digest
        tmp = d / ".progress.tmp"
        tmp.write_text(json.dumps(updated, indent=2) + "\n")
        os.replace(tmp, state)
        pending = next((s for s in STAGES if s not in updated), None)
    print(
        "Next or changed: " + pending
        if pending
        else "All checkpoints recorded. Confirm code and evidence still match."
    )


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, TypeError, KeyError, IndexError, SyntaxError) as exc:
        sys.exit(str(exc))
