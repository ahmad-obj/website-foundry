"""Generate, check and record design hypotheses. Python 3.10+, standard library."""

import argparse
import json
import random
import sys
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1] / "references"
GENRES = json.loads((ROOT / "genres.json").read_text())
GOALS = json.loads((ROOT / "goals.json").read_text())
SLOTS = [
    "layout",
    "hero",
    "voice",
    "frame",
    "nav",
    "palette",
    "type",
    "imagery",
    "signature",
    "footer",
    "hover",
    "heading",
    "scroll",
    "pattern",
    "transition",
    "cursor",
    "move",
    "colour",
    "loader",
]
BANK = {s: json.loads((ROOT / "bank" / (s + ".json")).read_text()) for s in SLOTS}
BY_ID = {e["id"]: e for entries in BANK.values() for e in entries}
STATIC = {
    "voice": "still",
    "frame": "paper grid fields open",
    "heading": "set",
    "footer": "colophon handoff related dispatch source-ledger proof-return last-frame",
    "hover": "wash rule",
    "scroll": "native",
    "transition": "cut caption-carry",
    "loader": "none",
    "cursor": "native",
    "hero": "evidence choice specimen twin-scale folded-index",
    "pattern": "selection locator changed-lines shelf rehearsal",
    "signature": "comparison receipt annotation thread material-test",
    "nav": "landmarks breadcrumb side-rail side-index",
    "colour": "one-accent",
    "imagery": "diagram documentary studio-lit product-ui",
    "move": "annotation texture studio-photo hand-made big-text-low-load",
}
PAIRS = [
    (
        "scroll.infinite-field",
        "layout.pinned-stage layout.long-story layout.sticky-split frame.stack",
    ),
    ("layout.console-first", "hero.choice hero.names-over-video hero.lit-object"),
    ("layout.sticky-split", "hero.demo-centre"),
    ("frame.stack", "layout.pinned-stage layout.sticky-split scroll.pinned-chapters"),
    (
        "voice.still",
        "scroll.infinite-field scroll.glide scroll.pinned-chapters footer.field footer.ticker footer.ascii-field",
    ),
    ("voice.measured", "footer.ticker footer.ascii-field footer.field"),
    ("hero.names-over-video", "footer.index"),
    ("type.pixel", "heading.axis-sweep hover.axis"),
]
EXCLUDE = {frozenset([x, y]) for x, ys in PAIRS for y in ys.split()}
EXCLUDE.update(
    frozenset([e["id"], c["id"]])
    for e in BY_ID.values()
    for c in e.get("conflicts", [])
)
NEEDS = {
    "intro": "",
    "search": "",
    "video": "hero.names-over-video imagery.film loader.film-cut pattern.names-over-video",
    "photos": "hero.crop-key pattern.detail-loupe imagery.documentary imagery.studio-lit move.studio-photo hero.giant-wordmark hero.corner-anchored layout.one-ratio pattern.image-tilt pattern.scroll-image-swap hero.lit-object pattern.image-hover-slide",
    "ui": "imagery.product-ui hero.demo-centre footer.live-demo footer.overscroll pattern.cursor-demo layout.demo-stage layout.sticky-split layout.object-to-interface signature.demo-on-art transition.screen-to-device",
    "model": "signature.take-apart layout.object-to-interface",
    "data": "layout.big-numbers pattern.number-flip pattern.notification-corner",
    "code": "layout.console-first",
    "variable": "hover.axis heading.axis-sweep type.wide-variable",
}
REQUIRES = {
    "layout.pinned-stage": "scroll.pinned-chapters",
    "layout.long-story": "scroll.pinned-chapters",
    "pattern.chapter-labels": "scroll.pinned-chapters",
    "pattern.menu-morph": "nav.menu-sheet",
    "pattern.hold-to-act": "cursor.hold-ring",
    "cursor.hold-ring": "pattern.hold-to-act",
    "pattern.intro-lands": "loader.logo-morph loader.mark-made loader.name-build",
    "hero.names-over-video": "imagery.film",
    "hero.demo-centre": "imagery.product-ui",
    "hero.lit-object": "imagery.studio-lit",
    "move.studio-photo": "imagery.studio-lit",
    "layout.console-first": "imagery.product-ui",
    "hover.axis": "type.wide-variable",
    "heading.axis-sweep": "type.wide-variable",
}
for e in BY_ID.values():
    if "requires_any" in e:
        REQUIRES[e["id"]] = " ".join(e["requires_any"])


def slot(i):
    return i.split(".")[0]


def permitted(e, a):
    i = e["id"]
    s = slot(i)
    if i in a.exclude or a.genre in e.get("avoid", []):
        return False
    if e.get("opt_in") and not a.apple:
        return False
    if e.get("classy") and not a.heritage:
        return False
    if any(i in items.split() and cap not in a.assets for cap, items in NEEDS.items()):
        return False
    if (
        s == "layout"
        and i[7:] not in GENRES[a.genre]["layouts"] + ["field-guide", "task-path"]
        and not (a.apple and i == "layout.object-to-interface")
    ):
        return False
    if a.pages == "single" and i in (
        "layout.sub-sites",
        "pattern.page-transitions",
        "transition.heading-wipe",
        "transition.card-to-case",
        "nav.breadcrumb",
    ):
        return False
    if a.motion == "quiet":
        if s in STATIC and i.split(".")[1] not in STATIC[s].split():
            return False
        if i in (
            "layout.long-story",
            "layout.pinned-stage",
            "layout.sticky-split",
            "layout.object-to-interface",
        ):
            return False
    if i.startswith("loader.") and i != "loader.none" and "intro" not in a.assets:
        return False
    if i == "pattern.intro-lands" and "intro" not in a.assets:
        return False
    if i == "nav.goo-search" and "search" not in a.assets:
        return False
    if i == "hero.logo-flanked" and not {"photos", "ui"}.intersection(a.assets):
        return False
    if i == "pattern.formations" and not {"photos", "ui", "model"}.intersection(
        a.assets
    ):
        return False
    if a.motion != "expressive":
        if (
            e.get("loud")
            or (s == "loader" and i != "loader.none")
            or (s == "cursor" and i != "cursor.native")
        ):
            return False
        if i in (
            "pattern.pixel-edge-shift",
            "transition.mosaic",
            "scroll.infinite-field",
            "scroll.glide",
            "pattern.intro-lands",
            "pattern.hold-to-act",
            "pattern.liquid-field",
            "hero.blob-type",
            "footer.ticker",
            "footer.ascii-field",
            "footer.field",
            "layout.long-story",
        ):
            return False
    if a.motion != "quiet" and i == "voice.still":
        return False
    return not (
        a.genre
        in (
            "docs",
            "dashboard",
            "fintech",
            "wellness",
            "professional-services",
            "ecommerce-d2c",
            "marketplace",
            "real-estate",
        )
        and s == "cursor"
        and i != "cursor.native"
    )


def compatible(ids, remaining):
    if any(edge <= ids for edge in EXCLUDE):
        return False
    for i, needs in REQUIRES.items():
        if i in ids and not any(n in ids or n in remaining for n in needs.split()):
            return False
    return True


def check(c, a):
    if not isinstance(c, dict) or set(c) != set(SLOTS):
        raise ValueError("Expected exactly " + ", ".join(SLOTS))
    for s, i in c.items():
        if (
            not isinstance(i, str)
            or i not in BY_ID
            or slot(i) != s
            or not permitted(BY_ID[i], a)
        ):
            raise ValueError("Invalid or excluded " + s + " choice: " + str(i))
    if not compatible(set(c.values()), set()):
        raise ValueError("Conflicting choices or unmet dependency")


def actual(folder, a):
    """An intentionally sparse account of what shipped. Never impute unused effects."""
    c = json.loads((folder / "built.json").read_text())
    if (
        not isinstance(c, dict)
        or not {"layout", "hero", "palette", "type", "signature"} <= c.keys()
        or set(c) - set(SLOTS)
    ):
        raise ValueError(
            "Record actual layout, hero, palette, type, signature and other used slots in built.json"
        )
    for s, i in c.items():
        if not isinstance(i, str):
            raise TypeError(f"Check built {s}")
        if i.startswith("custom:") and len(i[7:].strip()) >= 8:
            continue
        if i not in BY_ID or slot(i) != s or not permitted(BY_ID[i], a):
            raise ValueError(f"Invalid built choice {s}: {i}")
    ids = set(c.values())
    if any(edge <= ids for edge in EXCLUDE):
        raise ValueError("Conflicting built choices")
    return c


def history(path):
    if not path.exists():
        return []
    rows = []
    for n, line in enumerate(path.read_text().splitlines(), 1):
        row = json.loads(line)
        if not isinstance(row, dict) or not isinstance(row.get("choices"), dict):
            raise TypeError(f"Invalid history line {n}")
        rows.append(row["choices"])
    return rows[-12:][::-1]


def prior_art(past):
    """Surface original treatments for a semantic comparison before designing."""
    for n, choices in enumerate(past[:3], 1):
        custom = [
            f"{key}={value[7:]}"
            for key, value in choices.items()
            if isinstance(value, str) and value.startswith("custom:")
        ]
        if custom:
            print(f"Previous build {n}:", " | ".join(custom))


def pick(a, past):
    rng = random.Random(a.seed)
    choices = []
    base = GENRES[a.genre]["base"]
    pools = {s: [e for e in BANK[s] if permitted(e, a)] for s in SLOTS}
    for s, pool in pools.items():
        if not pool:
            raise ValueError(f"No eligible {s}. Check asset and exclusion settings.")
    for iteration in range(3):
        remaining = {e["id"] for p in pools.values() for e in p}
        beam = [(0, ())]
        for s, pool in pools.items():
            remaining.difference_update(e["id"] for e in pool)
            new = []
            for e in pool:
                i = e["id"]
                fit = (
                    2.4
                    if a.genre in e["fits"]
                    else 2
                    if base in e["fits"]
                    else (1.3 if not e["fits"] else 0)
                )
                # A motion request alone does not make an adjustable demo the opening.
                if i in {"hero.live-specimen", "hero.reactive-type", "hero.crop-key", "hero.demo-centre"} and a.goal not in ("try", "compare", "operate") and i not in a.prefer:
                    fit -= 5
                if i in GOALS.get(a.goal, []):
                    fit += 2.2
                if s == "layout" and i[7:] in GENRES[a.genre]["layouts"]:
                    fit += 2
                fit += 2.8 * (i in a.prefer) + 3 * (
                    a.apple and e.get("opt_in") == "apple"
                )
                fit -= 1.3 * bool(e.get("rare") or e.get("bordered"))
                fit -= sum(3 * (0.78**n) for n, p in enumerate(past) if p.get(s) == i)
                fit -= sum(
                    10
                    if s == "layout"
                    else 6
                    if s in ("hero", "signature", "palette", "nav")
                    else 2.5
                    for c in choices
                    if c[s] == i
                )
                if s == "loader" and i == "loader.none":
                    fit += 1
                jitter = rng.uniform(-0.45, 0.45)
                for score, group in beam:
                    ids = group + (i,)
                    if not compatible(set(ids), remaining):
                        continue
                    bonus = sum(
                        0.85
                        for x in group
                        if x in e.get("pairs", []) or i in BY_ID[x].get("pairs", [])
                    )
                    new.append((score + fit + bonus + jitter, ids))
            if not new:
                raise ValueError(
                    "No viable combination near "
                    + s
                    + ". Revisit exclusions or design by hand."
                )
            beam = sorted(new, reverse=True)[:48]
        c = dict(zip(SLOTS, beam[0][1]))
        check(c, a)
        if c in choices:
            break
        choices.append(c)
    return choices


def settings(data):
    required = {"genre", "pages", "motion"}
    if (
        not isinstance(data, dict)
        or not required <= data.keys()
        or data.keys()
        - required
        - {"assets", "seed", "prefer", "exclude", "apple", "heritage", "goal"}
    ):
        raise ValueError("Check settings.json fields")
    a = SimpleNamespace(
        **dict(
            {
                "assets": [],
                "goal": None,
                "seed": 1,
                "prefer": [],
                "exclude": [],
                "apple": False,
                "heritage": False,
            },
            **data,
        )
    )
    if (
        (a.goal is not None and a.goal not in GOALS)
        or a.genre not in GENRES
        or a.pages not in ("single", "multi")
        or a.motion not in ("quiet", "balanced", "expressive")
    ):
        raise ValueError("Unknown genre, page structure or motion")
    for name, values in [("assets", NEEDS), ("prefer", BY_ID), ("exclude", BY_ID)]:
        items = getattr(a, name)
        if not isinstance(items, list) or any(i not in values for i in items):
            raise ValueError("Invalid " + name + " in settings.json")
    if (
        set(a.prefer) & set(a.exclude)
        or type(a.seed) != int
        or type(a.apple) != bool
        or type(a.heritage) != bool
    ):
        raise ValueError("Conflicting or invalid settings")
    return a


def explain(c):
    return "\n".join(
        i
        + " — "
        + BY_ID[i]["summary"]
        + " "
        + BY_ID[i].get("how", "")
        + (" " + json.dumps(BY_ID[i]["tokens"]) if "tokens" in BY_ID[i] else "")
        for i in c.values()
    )


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("action", choices=["pick", "check", "record"])
    p.add_argument("genre", choices=GENRES)
    p.add_argument(
        "--motion", required=True, choices=["quiet", "balanced", "expressive"]
    )
    p.add_argument("--pages", required=True, choices=["single", "multi"])
    p.add_argument("--goal", choices=GOALS)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--assets", nargs="*", choices=NEEDS, default=[])
    for k in ["prefer", "exclude"]:
        p.add_argument("--" + k, nargs="*", default=[])
    for k in ["apple", "heritage"]:
        p.add_argument("--" + k, action="store_true")
    p.add_argument("--history", type=Path, default=Path(".foundry/history.jsonl"))
    p.add_argument("--choices", type=Path)
    p.add_argument("--verdict", choices=["built", "kept", "rejected"], default="built")
    a = p.parse_args()
    if (set(a.prefer) | set(a.exclude)) - BY_ID.keys():
        p.error("Use full known IDs for preferences and exclusions.")
    if a.action == "pick":
        print(json.dumps(pick(a, history(a.history)), indent=2))
        return
    if not a.choices:
        p.error("--choices must point to one JSON object")
    c = json.loads(a.choices.read_text())
    check(c, a)
    if a.action == "record":
        history(a.history)
        row = {
            "genre": a.genre,
            "motion": a.motion,
            "pages": a.pages,
            "choices": c,
            "verdict": a.verdict,
        }
        a.history.parent.mkdir(parents=True, exist_ok=True)
        with a.history.open("a") as f:
            f.write(json.dumps(row) + "\n")
    print("OK", a.action)


if __name__ == "__main__":
    try:
        main()
    except (OSError, TypeError, ValueError) as e:
        sys.exit(str(e))
