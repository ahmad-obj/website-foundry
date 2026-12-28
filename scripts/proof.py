"""Check completed local audit reports and decode every linked frame."""

import json
import sys
from hashlib import sha256
from pathlib import Path

from judge import reason


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def review(root):
    try:
        from PIL import Image
    except ImportError as exc:
        raise ValueError(
            "Install Pillow in the audit environment for image verification"
        ) from exc
    reports = sorted(d / "report.json" for d in root.glob("*") if d.is_dir())
    if any(not r.is_file() for r in reports):
        raise ValueError("Incomplete route audit under evidence/final")
    if not reports:
        raise ValueError("Run audit.py into evidence/final/<route> first")
    summary = {}
    for report in reports:
        folder = report.parent
        manifest = json.loads((folder / "complete.json").read_text())
        if manifest["report"] != digest(report) or manifest["version"] != 3:
            raise ValueError(f"Incomplete or changed report in {folder}")
        rows = json.loads(report.read_text())
        seen = set()
        images = set()
        problems = []
        exceptions = folder / "review.json"
        reviewed = json.loads(exceptions.read_text()) if exceptions.exists() else {}
        if not isinstance(reviewed, dict):
            raise TypeError("review.json must map finding IDs to observations")
        used = set()
        for row in rows:
            w, h = row["viewport"]
            mode = row["reduced"]
            if (
                type(w) != int
                or type(h) != int
                or type(mode) != bool
                or h < 320
                or (w, mode) in seen
            ):
                raise ValueError("Invalid or duplicate viewport")
            seen.add((w, mode))
            if (
                row["errors"] != []
                or not isinstance(row["frames"], list)
                or not row["frames"]
            ):
                raise ValueError(
                    f"Browser errors or missing frames at {w}: {row['errors']}"
                )
            for frame in row["frames"]:
                name = frame["image"]
                image = folder / name
                if (
                    Path(name).name != name
                    or image.is_symlink()
                    or name in images
                    or digest(image) != frame["sha256"]
                ):
                    raise ValueError(f"Invalid, repeated or changed frame {name}")
                images.add(name)
                with Image.open(image, formats=["PNG"]) as im:
                    if im.size != (w, h):
                        raise ValueError(f"Frame size mismatch in {name}")
                    im.verify()
                with Image.open(image, formats=["PNG"]) as im:
                    im.load()
                if not isinstance(frame["flags"], list):
                    raise TypeError("Missing findings")
                for n, flag in enumerate(frame["flags"]):
                    key = f"{name}#{n}"
                    used.add(key)
                    if not reason(reviewed.get(key)):
                        problems.append(f"{key} {flag[0]}")
        widths = manifest["widths"]
        if not (
            any(280 <= x <= 480 for x in widths) and any(x >= 1024 for x in widths)
        ) or seen != {(w, m) for w in widths for m in (True, False)}:
            raise ValueError(
                "Require complete phone and desktop audits in both motion modes per route"
            )
        if not images or len(images) != manifest["frames"] or set(reviewed) - used:
            raise ValueError("Frame count or finding IDs do not match report")
        if problems:
            raise ValueError(
                f"{folder.name}: {len(problems)} unresolved signals including {problems[:6]}"
            )
        summary[folder.name] = {
            "frames": len(images),
            "widths": widths,
            "reviewed": len(used),
            "report": manifest["report"],
        }
    return summary


if __name__ == "__main__":
    try:
        print(json.dumps(review(Path(sys.argv[1]) / "evidence/final"), indent=2))
    except (ValueError, TypeError, KeyError, IndexError, OSError, SyntaxError) as exc:
        sys.exit(str(exc))
