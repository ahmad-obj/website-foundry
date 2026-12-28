# Website Foundry v3

A Codex skill for taking a website brief through research, design, implementation and browser review. Start with a short prompt. Answer one batch of questions, then let the agent work through the site and its revisions.

> $website-foundry Build a site for a lettering studio. Editors should inspect two projects and commission work by email. I want an audacious visual direction and one tactile interaction.

## **[Download from Agensi](https://www.agensi.io/skills/website-foundry)**

Even less capable AI models can produce beautiful, deployable websites with the right workflow. Here are a few examples:

- **[Fusion Wok — DeepSeek V4.1 Flash](https://fusion-wok-2.vercel.app/)** — built from a single prompt.
- **[Fusion Wok — Helium](https://fusion-wok-1.vercel.app/)**
- **[Weberaise](https://weberaise.manbtd0.workers.dev/)**

The default opening works without operating the artwork. Visual ambition and motion intensity are independent of whether the hero needs an input.

## Choose the workflow

| Fast | Full |
|---|---|
| One concise study and fewer checkpoints | Separate source notes, plans, scores and resumable checkpoints |
| Useful for a focused commission | Useful for complex journeys and extensive creative exploration |
| Same functional scope and art direction standards | Same functional scope and art direction standards |

Workflow, visual ambition and motion are separate choices. To skip intake supply all consequential details or explicitly delegate them. For example

> $website-foundry Full mode. Design a bold, completely still editorial portfolio. Use only the approved project files here. Preserve every public URL and the contact form. Choose the remaining details.

## Install

Extract website-foundry.zip into your Codex skills directory. The resulting path should be ~/.codex/skills/website-foundry/SKILL.md with no extra nested folder. If a previous copy exists, move it aside before extracting. If the installed directory is already a link to your current source, update the source in place. Open a fresh session and invoke $website-foundry. Keep the included [MIT notice](LICENSE.dopedesign) with the catalogue.

For a fresh install on a POSIX host with unzip available, run from the archive directory.

    mkdir -p "$HOME/.codex/skills"
    unzip -n website-foundry.zip -d "$HOME/.codex/skills"

## Tools

Python 3.10+ runs the study helpers. Final automated verification uses Pillow, Python Playwright and Chromium. JavaScript runs inside the browser. The skill itself needs no standalone Node server, GSAP or paid service. A site's chosen framework may have additional dependencies.

    python3 -m venv "$HOME/.local/share/foundry-env"
    source "$HOME/.local/share/foundry-env/bin/activate"
    python -m pip install pillow playwright
    python -m playwright install chromium

If a working system Chromium exists, audit.py can use it via --browser. Use the same Python environment for the checker and completion commands. If evidence is incomplete the agent should report the specific gap. Manual review remains valuable.

## Explore

- [Entry and mode selection](SKILL.md) and [intake](references/intake.md)
- [Fast workflow](references/compact.md) and [Full checkpoints](references/workspace.md)
- [Creative direction](references/ambition.md), [26 genres](references/genres.md) and [design catalogue](references/bank/README.md)
- [Runnable motion examples](references/motion-lab.md) and [3D art direction](references/3d-product.md)
- [Verification requirements and design history](references/proof.md)

For an interrupted run give the next session the study path. Full runs use run.py status. Fast runs resume from study.md and options.json. Use a fresh directory for a separate commission. Existing v2 studies need new audit evidence and built.json to finish under v3. Keep earlier records. The skill needs an active agent and available tools. Ratings express a reviewer’s judgment. Browser reports establish specific observations.

## Credits

Website Foundry is a fork of [dopedesign](https://github.com/cheesesocrates/dopedesign) by [cheesesocrates](https://github.com/cheesesocrates). Full credit to the original creator for the foundation and design philosophy behind this project.
