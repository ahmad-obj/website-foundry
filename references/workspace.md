# Long-running work and recovery

Set S to the absolute directory containing this SKILL.md. Keep R in a private workspace outside the served site and build output. A suitable default is a new descriptive folder under the user's local state directory, grouped by account or client where separation matters. Avoid putting reference screenshots, planning material or diagnostics under a static server root. Follow any user-specified location. Use only relevant material and synthetic test data.

Example from a POSIX shell with the skill in the standard Codex location, using a fresh name for each build.

```sh
S="${CODEX_HOME:-$HOME/.codex}/skills/website-foundry"
R="${XDG_STATE_HOME:-$HOME/.local/state}/website-foundry/studies/ramen-01"
python3 -B "$S/scripts/run.py" init "$R"
python3 -B "$S/scripts/run.py" status "$R"
```

Init refuses an existing directory. Keep the path available in progress updates for resumption. Reestablish variables in fresh shells. Templates are Markdown and JSON. Replace every marked field, include actual evidence, and keep compact decisions and uncertainties. Omit private reasoning, transcripts, credentials and unrelated personal data. Do not upload the study or add it to public source.

Full mode requires the final [audit reports and built choices](proof.md) before completion. On older studies migrate the evidence before recording.

## Internal checkpoints

Call seal with the current stage. The sequence is brief, knowledge, study, concepts, combination, direction, build, critique, verify, then record via a separate command. Status detects missing or changed tracked documents. Editing an earlier stage invalidates later seals when the changed stage is sealed again. Review and update downstream artifacts before resealing. Source code and external files are outside the fingerprints. If source changes after testing, update the build record and rerun verification. Do not mark an earlier incomplete stage done simply to silence a diagnostic.

For interrupted work read NEXT.md, status, latest constraints, relevant artifacts, project changes and actual test output. Confirm the correct repository and route. Preserve user edits. Resume from the first affected decision. Before retrying an action that could have external effects, check what already happened. Never duplicate an order, message or deployment. Refresh NEXT.md after major decisions and working slices, including any known blocker.

Run independently through design, implementation and verification. Inspect results after each significant change. For a repeated failure, change the hypothesis or reduce the failing case. After two rounds with no improvement, revisit the upstream assumption, asset or interaction, and test a simpler equivalent. Continue useful independent work. If evidence or permissions genuinely prevent completion, leave the affected checkpoint open and report the precise boundary. An incomplete run may still contain a working partial build. No timer or iteration count establishes quality.

## Local history

Pick and record default to history.jsonl in R's parent, so sibling runs influence one another. Use the same --history path on both commands to isolate clients or share a design collection. A separate parent isolates a private assignment. If persistent history is prohibited, use temporary storage for the run and skip record, documenting that exception. Do not scan unrelated projects.

Record appends validated bank choices, genre, motion, page structure and built status. Consecutive identical rows are suppressed. No user names or prompts go into that file. Keep exact custom treatments, outcomes and reasons in 10-decisions.md. Preserve required brand continuity even if a recent choice is penalized. A later explicit user verdict may be logged via combine.py record with the same settings and --verdict kept or rejected. All recent rows reduce repetition, including rejected ones.

Python unavailable? Copy assets/run to R, make sources and evidence directories, track the same sequence and completion manually, and use the tables for comparisons. Use available browser tools for real inspection. State which checks were manual and which remain open.
