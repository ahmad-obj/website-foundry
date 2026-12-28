# Jury and revision rules

Assess directions against the same brief and benchmarks, then assess the rendered build independently. Scores are structured opinions from evidence. The script checks supplied values and calculates the result. It cannot inspect a website. Do not call a model's own rating a human test.

Use at least 20 characters and three distinct words for each observation, challenge and comparison. Avoid placeholders. Compare first, then score. See [evidence](proof.md).

An expressive moment can live anywhere on the page. Reward the quality of the composition, timing and result. Give full credit to an opening without an interactive widget when it serves the brief.

## Six disqualifiers

A gate is true only when its condition holds. Write a concrete objection in challenge and identify the relevant benchmark and visible difference in comparison. Document failed conditions in 06-comparison.md or 09-verification.md.

- requirements — every nonnegotiable is covered, including motion and structure.
- truth — all factual claims, content and demonstrated outcomes are supportable.
- primary_path — the central visitor journey reaches its intended outcome.
- access — keyboard, legibility, touch and reduced motion preserve the journey.
- assets — the proposed media and dependencies have a feasible, appropriate source.
- distinctness — the concept survives the brand substitution and derivation checks.

At concept time evaluate a credible plan, recording what is uncertain. At verification time require actual results. Missing dependencies cannot be waved through. A sandbox passes when a sandbox was the requested scope. A mock cannot demonstrate an authorized live integration works.

## Scoring anchors

Fill each row in 06-scores.json with a unique descriptive ID, six boolean gates, eight integers and an evidence note for each integer. Use 0 for absent evidence, 1 for a contradiction, 2 for serious weakness, 3 for adequate, 4 for strong and 5 for exceptional with a specific comparison. Do not assign 5 because an idea sounds promising. Name the artifact, frame, task or test behind each judgment. Use the strongest objection to guard against optimism.

| Criterion | Weight | What earns a strong mark |
|---|---:|---|
| brief | 18 | Direct trace from each ID to an intended or observed outcome |
| journey | 16 | Clear next action, low friction, return path and recovery |
| composition | 14 | Directed hierarchy, responsive rhythm, careful edges and legible states |
| originality | 14 | Brand-specific, coherent form that earns its difference |
| motion | 14 | Appropriate restraint or high craft, readable stops, good interruption and fallback |
| content | 8 | Specific copy and credible evidence, including small states |
| inclusion | 9 | Equivalent access across input methods, widths and preferences |
| delivery | 7 | Feasible assets, integration, performance and maintenance |

A zero-motion brief can earn 5 on motion through exceptional state communication with no movement. The weighted sum is divided by five. The default threshold is 85/100 with at least 4 in brief, journey, inclusion, motion and originality, at least 3 elsewhere, and all gates true. These are working thresholds, not empirical quality guarantees.

```sh
python3 -B "$S/scripts/judge.py" "$R/06-scores.json"
python3 -B "$S/scripts/judge.py" "$R/09-scores.json" --final
```

Run the first command before any production implementation. Put the winning ID on a line exactly like `Winner: Proof table` in 06-direction.md. The second command is for the completed site, with a single fresh assessment under that same ID.

Exit 0 means a unique passing result. Exit 1 means revise or break a tie. Exit 2 means fix malformed evidence. Passing concepts rank by total, then journey, brief, inclusion and delivery. For an unresolved tie conduct a discriminating test on the weakest disputed assumption. If equivalent, develop a better distinct variant. If none passes, preserve the failed round, diagnose the common failure, revisit the missing evidence and generate revised alternatives. Never bump a score without new evidence. If the winning direction becomes infeasible during production, reopen step 06. Do not silently change the winner.

For rendered failures fix the site, rerun tests and score anew. A hard external block remains visible. Do not lower the threshold, falsify a pass or spin indefinitely on the same attempt.
