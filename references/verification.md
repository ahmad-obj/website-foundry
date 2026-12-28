# Render, critique, repair and prove

Follow [final evidence](proof.md) in both modes. Diagnostic passes below can use any fresh folder outside evidence/final.

## First critique

Run the actual preview. View the entire site on desktop and mobile, then replay the primary journey from a direct URL. Capture the first screen, densest section, signature frames, closing action and errors. Inspect the screenshots visually. Code, geometry checks and accessibility trees cannot establish visual polish. Use [the review lenses](lenses.md) and [originality checks](originality.md).

Write 08-review.md against the expanded brief and the strongest reference examples. For each finding record the route, viewport, interaction, evidence, expected outcome and likely cause. Prioritize wrong or dangerous behavior, blocked tasks and inaccessible content first, then weak brand fit, motion, layout and polish. Record positive evidence when a check passes. Do not invent a quota of defects.

## Local capture helper

Use an environment with Python Playwright and Chromium, for automated PASS. Other browser tools can supplement the audit or provide a manual review. On hosts where the system Playwright driver is broken and uv already has Playwright cached, substitute `uv run --offline --with playwright --with pillow python -B` for `python3 -B`. The helper visits the supplied local preview only as an entry point. The site may still load third-party resources. Use a preview with synthetic data, no live mutations on load and no exposed credentials. Each run needs a new output directory.

```sh
python3 -B "$S/scripts/audit.py" http://127.0.0.1:4173/ "$R/evidence/home-pass1"
python3 -B "$S/scripts/audit.py" http://127.0.0.1:4173/work "$R/evidence/work-check" --widths 390 1440 --stage '.story-track' --settle 1400
```

Use the actual port, paths and selectors. --stage takes a selector for the **outer** track of pinned scenes. Omit it when absent. --settle is milliseconds after each change. Increase for long choreography. Supply --browser with an executable path if necessary. Use --limit only after confirming a finite intentional page length. Test each distinct route template, critical journey and unusual page. Check every other in-scope URL for missing content or wrong status. Add widths just above and below real breakpoints.

The default sweep covers 320, 390, 768, 1024, 1280, 1366 and 1440 CSS pixels, both normal and reduced motion, advancing half a viewport and sampling the end. Selected tall tracks include quarter positions. Read report.json and open the referenced frames. Exit 1 can mean review signals or an interrupted browser run. Check that the final count was printed and all expected viewports were captured. Exit 2 indicates invalid input or a setup error. A partial report never counts as full coverage.

The helper flags overflow, clipping, text collisions, text over objects, near-alignment, occluded controls, fragment links, missing alt attributes, broken images and runtime problems. It uses visible text ranges and bounding boxes. Optional data-qa-object or data-qa-align attributes identify extra regions. Intentional overlays require visual inspection and contrast evidence. Watch for icon buttons without names, clipping by masks, video frames, shadow DOM, transforms, animation gaps and focus hidden under fixed bars. Inspect actual in-between frames separately. A clean report only means no matching heuristic fired.

With other tools perform the same viewport and position sweep, evaluate scripts/geometry.js in the page as a function or inspect rectangles manually, save rendered evidence and note limitations. Emulation is distinct from physical-device testing. Never claim cross-browser coverage from Chromium alone.

## Absolute stillness and redesigns

For an explicit zero-animation brief set quiet and record **zero animation** in the brief, direction and acceptance IDs. Run audit.py with --still in both OS preference states (both are automatic). It flags animation/transition starts, running browser animations, playback and smooth scrolling. Additionally test hover, press, keyboard focus, menu changes, navigation, history, fragment jumps, loading indicators and media manually. Inspect scripts, animated image formats and canvas for motion outside browser animation APIs. Changes must be immediate and legible. Mark choreography playback checks inapplicable. A static design can earn full motion marks.

For redesigns compare the original route inventory, including supplied unlisted URLs, against direct loads of every preserved destination. Check status, content identity, query/fragment handling and authorized redirects. A catch-all route returning a homepage with HTTP 200 fails a preserved project URL.

## Manual and automated checks

- **Task.** Run every acceptance ID and the relevant failure rehearsals in the genre and production guides. Follow links and forms through the intended result. Test refresh, deep links, back, keyboard menus, retry, long names, missing images and clean first visit. Include both success and failure evidence for integrations.
- **Reading.** Inspect landmarks, headings, language, named controls, form labels, helpful errors, meaningful alternative text and reading order. Check Tab and Shift+Tab, Enter, Space, Escape, focus return and no traps. Verify an accessible alternative to gestures. Test 200% zoom, reflow at 320px, landscape and touch. Aim for generous 44px touch targets. Check contrast on actual backgrounds, aiming at 4.5:1 for normal text and 3:1 for large text and required control boundaries. Use available accessibility tools and manual review. Do not claim conformance from a scanner.
- **Motion.** Observe continuous playback and movement at 0/25/50/75/100%, then pause, reverse, fling, interrupt and resize. Verify focus and meaningful content at rest and during handovers. Check preferences on reload and while running. Look for flashing, jump cuts, stuck pins, accidental blank screens and focusable hidden layers.
- **Performance.** Test cold and warm loads, a slower mobile profile, throttled CPU where available, the heaviest scroll and interaction. Inspect asset weights, long tasks and layout shifts. Record the environment, test duration, frame gaps including p95 and count over 20ms for a 60Hz target. Use a performance trace or measured animation frames. Do not infer smoothness from screenshots or confuse lab results with real-user field data.
- **Finish.** Inspect tab titles, navigation labels, icon alignment, typography at awkward widths, selected states, loading order, footer and unavailable data. Check production build, runtime errors, broken requests and accidental private files in output.

## Repair loop and exit

For each confirmed issue record the reproduction, root cause, change, evidence before and after and regression check. Fix grids, document order, lifecycle, timing or data contracts at their source. Avoid masking an overflow with global clipping. Rerun the failing case, adjacent widths and related paths. Recheck the full affected sweep after the last change and review screenshots. Log intentional flagged overlays individually with evidence. If a cosmetic improvement damages usability, undo that specific change and try a simpler approach.

Complete 09-verification.md with final revision, conditions, results per ID and limits. For every acceptance ID include a standalone line in the exact form `PASS R1 — observed outcome and evidence path` only when verified. Keep the final checker outputs under evidence/final by route. Follow [proof](proof.md). Use 09-scores.json with one actual rendered assessment. Require a unique passing result from judge.py --final, no unresolved blocking or major issue, and real rendered evidence under R/evidence. Only then write a standalone line `VERDICT: PASS` and seal verify. If a material test is impossible, write the limitation and leave verification open. Record useful decisions even when blocked, without logging the build as successfully verified.

Hand off a concise summary with entry point, build and preview commands, practical evidence paths, assumptions and exact unresolved integrations. Avoid inflated quality or deployment claims.
