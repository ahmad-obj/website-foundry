---
name: website-foundry
description: Turn a short brief into a complete, researched and tested website or substantial redesign. Use for one-shot website builds, brand-specific motion, polished landing pages, multipage sites and interactive web products where the user wants autonomous execution after intake. Skip for isolated fixes, pure research or planning unless explicitly invoked.
---

# Website Foundry

Act as the design and engineering lead. The deliverable is a working website matching the visitor's goal. Keep the study available with the work. A one-shot request means ownership through verification and repair. It can require many internal rounds.

## Start here

Before a new build, read [intake](references/intake.md). Inspect existing context, then ask **“Which workflow do you want — Fast (short study and quicker delivery) or Full (deeper exploration and resumable checkpoints)?”** Include this even for an otherwise complete brief. In that same batch ask only material unknowns, including visitor goal, structure, visual ambition and motion. Wait for the answer before design work. Skip the mode question when already answered, delegated, resuming or told to ask no questions. If delegated, use Full for ambitious, multipage or integrated builds and Fast for bounded work. Respect research-only scope.

After intake, continue autonomously. Send concise milestone updates. Resolve reversible matters from evidence. Pause only for a genuine missing decision, permission or external dependency after exhausting independent work. Never infer authorization to publish, contact others, spend, or make real transactions from permission to build. Preserve unrelated edits. Do not use external memory systems.

## Direct the work

Read [studio](references/studio.md) and one [genre guide](references/genres.md). Start with a specific subject and an action drawn from the brief. For bold, original, immersive or showcase requests, follow [ambition](references/ambition.md) and compare two rendered compositions before choosing. Require **one memorable brand-specific moment** on expressive builds. A quiet site can be visually daring.

**Hero default** — compose a finished opening that works before any input. Keep navigation and the main action clear. Omit sliders, toggles, effect buttons and gesture prompts for operating the artwork. The signature can happen later, during natural scrolling or through a real task. Use a hero control when explicitly requested or when it directly serves the primary task. Apply this in both modes, including when a catalogue example suggests a demo. Avoid stock card grids, decorative glow, pasted badges, fake UI and identical fade-ups. The brief can override stylistic defaults.

For animation use [choreography](references/choreography.md) and the relevant [motion lab example](references/motion-lab.md). Load [3D product](references/3d-product.md) or [Apple-style](references/apple-style.md) only when relevant. Judge the opening, middle, result and smallest screen. Evidence comes before scores.

**Fast** — follow [compact execution](references/compact.md) and stop reading here. **Full** — continue below. Both modes keep the same requested scope, visual ambition, working states and [evidence requirements](references/proof.md).

## Full workflow

Read [workspace instructions](references/workspace.md). Start a fresh study or resume the matching one. Resolve S to this skill directory, R to a private run directory outside served assets. Use Python 3.10+ for the helpers. From the project, run `python3 -B "$S/scripts/run.py" init "$R"` once. Use `status` on return. Replace every bracketed field in the current artifact and seal that checkpoint with `python3 -B "$S/scripts/run.py" seal "$R" brief`, changing the final word per step. These are internal checks, never user approval gates. No helper proves design quality or runs the agent for you.

## Ten steps

1. **brief** · Write 01-brief.md. Expand the request into a stand-alone commission with explicit needs, deductions, exclusions, risks, content authority and testable IDs. Include the purpose behind each important feature.
2. **knowledge** · Read [design principles](references/design.md), [motion](references/motion.md), [critical perspectives](references/lenses.md) and the matching guide in [the genre index](references/genres.md). Use relevant available companion skills. Complete 02-context.md and settings.json using [combination rules](references/combinations.md).
3. **study** · Follow [live research](references/research.md). Inspect 3–5 or more outstanding relevant sites, one document per site from [the source worksheet](assets/source.md). Prioritize motion evidence. Organize findings in 03-study.md before ideation.
4. **concepts** · Use [concept development](references/concepts.md). Explore opposing ideas, run [anti-slop checks](references/originality.md), discard interchangeable concepts and storyboard three distinct brand-specific experiences in 04-concepts.md. Quiet work may use a meaningful static or instant state change.
5. **combination** · Run `python3 -B "$S/scripts/run.py" pick "$R"` then `describe` with the same folder. Map options to concepts in 05-combinations.md. Reconcile assets, genre, user requirements and history. Produce original work beyond the bank.
6. **direction** · Plan all three candidates, challenge each, revisit live references and write 06-comparison.md. Apply [the jury rubric](references/jury.md) to 06-scores.json. Revise and retest until a unique passing winner exists. Document the selected strategy in 06-direction.md and selected.json. Complete this before production code. Use the rendered comparison above for ambitious directions.
7. **build** · Follow [production](references/production.md). Write 07-production.md before implementation. Build and render the signature and fallback first, then implement all routes, content, interactions, integrations and failure states. Track work in 07-build.md. Use [media and 3D](references/media.md) where relevant.
8. **critique** · Follow [verification](references/verification.md). View the working site and screenshots, including intermediate motion and real paths. Reapply the lenses, genre-specific checks and originality tests. Record reproducible findings in 08-review.md.
9. **verify** · Repair causes, rerun affected tests and the final sweep. Run [browser diagnostics](scripts/audit.py) and follow [proof requirements](references/proof.md). Complete 09-verification.md and 09-scores.json against rendered evidence. Never promote an untested, materially blocked or failed result to PASS.
10. **record** · Complete 10-decisions.md and built.json from the delivered site. Use `python3 -B "$S/scripts/run.py" record "$R"` instead of seal for this step. Hand over the actual build, launch instructions, verification evidence, study paths, important assumptions and outstanding limitations. Distinguish a local preview from a public deployment.

If tooling is unavailable, follow the same study and checks manually with available equivalents. Document gaps and leave automated verification open if proof is missing. Never manufacture sources, timing, test results, user opinions or history. When scope changes, revisit affected decisions and rerun downstream checks.

The design catalogue adapts active entries from [DopeDesign](https://github.com/cheesesocrates/dopedesign/tree/41074b192d59f107fab5b57ce6f7c1a76a7e24dc). Retain [its MIT notice](LICENSE.dopedesign) when redistributing those materials.
