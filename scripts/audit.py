"""Capture a local route across viewport and motion states for visual review."""

import argparse
import json
import shutil
import sys
from pathlib import Path
from urllib.parse import urlsplit

from proof import digest

GEOMETRY = Path(__file__).with_name("geometry.js").read_text()
SIZES = {320: 640, 390: 844, 768: 1024, 1024: 768, 1280: 720, 1366: 650, 1440: 900}


def capture(browser, args, width, reduced):
    name = str(width) + ("-reduce" if reduced else "")
    height = SIZES.get(width, 850)
    context = browser.new_context(
        viewport={"width": width, "height": height},
        has_touch=width <= 768,
        is_mobile=width <= 390,
        reduced_motion="reduce" if reduced else "no-preference",
    )
    page = context.new_page()
    if args.still:
        page.add_init_script("""(() => {
          window.__foundryMotion = new Set();
          for (const type of ['animationstart','transitionrun','playing']) {
            document.addEventListener(type, e => window.__foundryMotion.add(type+' '+e.target.tagName),true);
          }
        })()""")
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)[:150]))
    page.on(
        "response",
        lambda r: (
            errors.append([r.status, urlsplit(r.url).path]) if r.status >= 400 else None
        ),
    )
    page.on(
        "requestfailed",
        lambda r: errors.append(["request failed", urlsplit(r.url).path]),
    )
    page.on(
        "console",
        lambda msg: errors.append(msg.text[:150]) if msg.type == "error" else None,
    )
    page.set_default_timeout(15000)
    response = page.goto(args.url, wait_until="load")
    if not response or not response.ok:
        raise ValueError("Route failed to load")
    page.evaluate("() => document.fonts.ready.then(()=>true)")
    page.wait_for_timeout(args.settle)
    bottom = page.evaluate(
        "Math.max(0,document.documentElement.scrollHeight-innerHeight)"
    )
    points = set(range(0, bottom, max(height // 2, 1))) | {bottom}
    if len(points) > args.limit:
        raise ValueError(
            f"{name} needs {len(points)} stops. Check infinite scroll or raise --limit."
        )
    if args.stage and not reduced:
        ranges = page.eval_on_selector_all(
            args.stage,
            "els=>els.map(el=>[el.getBoundingClientRect().top+scrollY,el.offsetHeight-innerHeight])",
        )
        if not ranges:
            raise ValueError("Stage selector did not match")
        for start, length in ranges:
            if length > 0:
                points.update(
                    round(start + length * f) for f in [0, 0.25, 0.5, 0.75, 1]
                )
    frames = []
    for n, y in enumerate(sorted(points)):
        page.evaluate("y=>window.scrollTo({top:y,behavior:'instant'})", y)
        page.wait_for_timeout(args.settle)
        screenshot = f"{name}-{n:03}.png"
        page.screenshot(path=args.output / screenshot)
        actual = page.evaluate("scrollY")
        flags = page.evaluate(GEOMETRY)
        if args.still:
            motion = page.evaluate("""() => {
              const active = new Set(window.__foundryMotion || []);
              for(const a of document.getAnimations()){
                if(a.playState==='running') active.add('running animation');
              }
              for(const el of document.querySelectorAll('*')){
                if(getComputedStyle(el).scrollBehavior==='smooth') active.add('smooth scroll '+el.tagName);
              }
              for(const el of document.querySelectorAll('video,audio')){
                if(el.autoplay||!el.paused) active.add('autoplay or playback '+el.tagName);
              }
              return Array.from(active);
            }""")
            flags.extend(["unexpected-motion", signal] for signal in motion)
        if abs(y - actual) > 3:
            flags.append(["scroll-position", y, actual])
        frames.append(
            {
                "image": screenshot,
                "sha256": digest(args.output / screenshot),
                "scroll": actual,
                "flags": flags,
            }
        )
    end = page.evaluate("Math.max(0,document.documentElement.scrollHeight-innerHeight)")
    if abs(end - bottom) > 3:
        errors.append(["document height changed", bottom, end])
    if page.evaluate("innerWidth") != width:
        errors.append("viewport width mismatch")
    if not page.locator("body").inner_text().strip():
        errors.append("No readable body text")
    context.close()
    return {
        "viewport": [width, height],
        "reduced": reduced,
        "errors": errors,
        "frames": frames,
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("url")
    p.add_argument("output", type=Path)
    p.add_argument("--widths", type=int, nargs="+", default=list(SIZES))
    p.add_argument("--settle", type=int, default=800)
    p.add_argument(
        "--still",
        action="store_true",
        help="Flag animation events, playback and smooth scrolling for zero-motion briefs",
    )
    p.add_argument(
        "--stage", help="Selector for outer scroll tracks taller than the viewport"
    )
    p.add_argument("--limit", type=int, default=120)
    p.add_argument(
        "--browser", default=shutil.which("chromium") or shutil.which("google-chrome")
    )
    a = p.parse_args()
    u = urlsplit(a.url)
    if (
        u.scheme not in ("http", "https")
        or u.hostname not in ("127.0.0.1", "localhost", "::1")
        or u.username
        or u.password
    ):
        p.error("Supply the local preview URL without credentials.")
    if len(set(a.widths)) != len(a.widths) or min(a.widths) < 240 or a.settle < 0:
        p.error("Check widths and settle time.")
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        p.error(
            "Python Playwright unavailable. Use the browser procedure in references/verification.md."
        )
    a.output.mkdir(parents=True, exist_ok=False)
    reports = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=a.browser, headless=True)
        for width in a.widths:
            for reduced in (False, True):
                report = capture(browser, a, width, reduced)
                reports.append(report)
                (a.output / "report.json").write_text(json.dumps(reports, indent=2))
        browser.close()
    (a.output / "complete.json").write_text(
        json.dumps(
            {
                "version": 3,
                "route": u.path,
                "widths": a.widths,
                "still": a.still,
                "frames": sum(len(r["frames"]) for r in reports),
                "report": digest(a.output / "report.json"),
            },
            indent=2,
        )
    )
    total = sum(
        len(r["errors"]) + sum(len(f["flags"]) for f in r["frames"]) for r in reports
    )
    print(
        sum(len(r["frames"]) for r in reports),
        "frames,",
        total,
        "review signals. Inspect screenshots and test interactions separately.",
    )
    return 1 if total else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError) as e:
        print(e, file=sys.stderr)
        sys.exit(2)
