# Final evidence for both modes

S is the skill directory. R is the private study. Use Python with Playwright, Chromium and Pillow. A working alternative here is to replace python3 with `uv run --offline --with playwright --with pillow python`. Preview only the site over local HTTP. Keep research, exploratory shots and failed attempts outside evidence/final. Use one fresh folder per route under evidence/final. Move superseded passes to evidence/archive before retrying.

    python3 -B "$S/scripts/audit.py" http://127.0.0.1:4173/ "$R/evidence/final/home"
    python3 -B "$S/scripts/proof.py" "$R"

Use actual URLs and include other critical routes and templates. Fast can use --widths 390 1280 for a bounded prototype. Check 320 separately. Full uses all seven widths by default. Both motion preferences are automatic. Use --still for no animation. For pinned storytelling supply --stage and the outer selector. If a page is interactive, exercise the actual task separately, including a failed attempt and recovery. Save the changed state and describe what you observed. Report omissions.

The checker writes report.json with images and hashes, then complete.json after the sweep. A setup error or incomplete run must be resolved. Open representative images from each width, every flagged condition and motion samples. Fix real defects, then recapture. Errors block completion. For a confirmed false signal only, create review.json beside the report mapping each image name and zero-based flag index to an observed justification. For example

    {"390-000.png#0":"The caption occupies a reserved opaque white strip over the photograph. Measured text contrast is 8.2 to 1."}

Never approve findings in bulk. Recheck the actual pixels. The text checker estimates solid sRGB backgrounds, nested transparency and text size. Gradients, photos, filters and unsupported colors need review. Pseudo-elements, canvas, overlapping layers and unusual blending can produce misses or false positives. Automated checks do not prove accessibility or taste.

If a preview reports a missing favicon, provide an actual icon or an explicit empty data URI for a prototype. Never suppress other asset failures.

Review reasons need at least 20 characters and three different words. Include the viewport or state, observation and consequence. The verifier decodes PNGs, compares dimensions and hashes, and requires a completed sweep including a phone (280–480 CSS px) and desktop (1024+), each in both modes. It detects changed artifacts. It cannot authenticate fabricated reports, detect omitted routes, establish the build revision or judge the truth of a review. On code changes rerun the audit. If the tool is unavailable document manual work and leave automated PASS open.

## Record the design that shipped

Write R/built.json after inspecting the result. Include layout, hero, palette, type and signature. Include all other slots actually used. Use exact eligible bank IDs where accurate. For original choices use a descriptive string starting with custom: and at least eight characters afterward. Example for a still commission

    {
      "layout":"custom:inventory grouped by workshop",
      "hero":"custom:full bleed copper etching",
      "palette":"custom:oxidized copper on cotton",
      "type":"custom:wide grotesque with narrow figures",
      "signature":"custom:etched skyline becomes an index",
      "scroll":"scroll.native"
    }

Do not copy suggested effects that did not ship. Full mode uses selected.json for the plan only. The picker penalizes repeated bank IDs in recent sibling studies. Read the last few custom values from history.jsonl yourself and vary the silhouette, subject, rhythm or operation. No automatic semantic matching. Avoid client data in history.
