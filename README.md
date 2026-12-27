# Project Value Review

**Before you build more, decide whether it's worth building.**

[简体中文](README.zh-CN.md) · [Example Review](examples/software-review.md) · [Benchmark Results](benchmarks/README.md) · [Licence (MITNC-1.0)](LICENSE)

A read-only [Agent Skill](https://agentskills.io/specification) for evaluating ongoing projects after the easy decisions have already been made. It helps developers, researchers, and independent builders separate what is already working from what is actually worth the next investment—using evidence-bound ratings, explicit confidence levels, and blind-first historical calibration.

> Repository: `project-value-review` · Installed skill name: `project-review` (`$project-review`)

## Why it exists

Most review prompts tell you whether a feature is important or whether code looks clean. They rarely stop you from spending weeks rewriting something that already works.

For example, in the [included software case](examples/software-review.md), a fictional lending desk handled 660 check-ins without error. Rewriting it would cost 90 hours to save at most 4, whereas fixing a smaller cross-branch bottleneck could save 13 hours net:

| Proposal | Current performance | Planned outcome | Value of the next investment | Decision |
|---|---|---|---|---|
| Rewrite check-in | 🔵 高 High | 🔵 高 High | 🟤 极低 Minimal | Keep existing version; stop rewrite |
| Add labels to returns | 🟡 中 Moderate | 🟢 较高 Above average | 🟢 较高 Above average | Limited rollout with a stop condition |

## What a review produces

- **Ten project-level dimensions first:** personal use, practical product value, engineering quality, technical innovation, research value, competitiveness, commercial viability, acquisition potential, open-source/public readiness, and portfolio value—with no arbitrary weighted total score hiding trade-offs.
- **Module-level investment decisions next:** connects individual components to observable outcomes, separating *what to do with existing work* (keep, reuse, retire) from *whether to fund the next step* (invest, validate first, defer, stop).
- **Evidence and confidence separated:** plans require a concrete implementation path; speculative upside is listed separately; missing market or user evidence is marked unverified (`⚪ 未验证`) rather than guessed.
- **Blind-first historical calibration:** records an independent initial assessment before comparing against older reviews, preventing silent anchoring to outdated scores.

## Quick start

### Install via skills CLI (Codex)

Requires Node.js 22.20+ and the [skills CLI](https://github.com/vercel-labs/skills). Run from your project root to copy the skill into `.agents/skills/project-review`:

~~~sh
npx --yes skills@1.12.2 add ErrorCodeEverywhere/project-value-review --skill project-review -a codex -y --copy
~~~

*(To pin an exact release instead of the default branch, download the [tagged source (`v0.1.0-rc.2`)](https://github.com/ErrorCodeEverywhere/project-value-review/tree/v0.1.0-rc.2/skills/project-review) and install manually below.)*

<details>
<summary>Manual install (PowerShell / macOS / Linux)</summary>

Copy [skills/project-review](skills/project-review) into a skill directory supported by your client (for example `~/.agents/skills/project-review`). The snippets below run from the repository root and refuse to overwrite an existing installation.

**PowerShell**

~~~powershell
$ErrorActionPreference = 'Stop'
$root = Join-Path $HOME '.agents/skills'
$target = Join-Path $root 'project-review'
if (Test-Path -LiteralPath $target) { throw 'project-review already exists' }
New-Item -ItemType Directory -Force -Path $root | Out-Null
Copy-Item -LiteralPath './skills/project-review' -Destination $target -Recurse
~~~

**macOS / Linux**

~~~sh
dest="$HOME/.agents/skills/project-review"
if [ -e "$dest" ] || [ -L "$dest" ]; then
  echo "project-review already exists"
else
  mkdir -p "$HOME/.agents/skills" && cp -R skills/project-review "$dest"
fi
~~~

</details>

### Run a review

Start a fresh session in your project and ask:

> Use $project-review to assess this project. What should I keep, fund, test, or stop? Use only the material I provide. Reply in English and keep the project read-only.

For cleaner historical calibration, request the initial review in turn 1 and share any prior report in turn 2.

*Language & removal notes:* The underlying rule files and rating labels are written in Chinese (as were the pilot evaluation prompts), and you can ask the agent to reply in English or another language. To uninstall, delete only the installed copy after checking whether it is a symlink.

## Evaluation & honest limits

We ran a controlled pilot comparing six approaches—plain prompt, structured prompt, two external review skills, an ablated version, and the full `project-review` skill—across four fictional cases, evidence updates, and an exploratory interaction case.

- **Key finding:** All six methods made the same eight go/no-go decisions on the core cases. On the exploratory case, the full and ablated skills laid out module interaction arithmetic explicitly, while plain and external methods reached equivalent checks under a looser arithmetic interpretation. The full skill also produced the longest output.
- **What this means in practice:** The pilot does **not** prove higher decision accuracy over a well-crafted short prompt. Use a quick prompt for straightforward, one-off questions. Reach for `project-review` when a project spans multiple iterations, has conflicting past assessments, or needs a structured, auditable decision trail across engineering, research, and career trade-offs.

Read the full methodology, transcripts, and limitations in [benchmarks/README.md](benchmarks/README.md) and the earlier calibration suite in [validation/protocol.md](validation/protocol.md). You can verify all local links, exports, and recorded counts offline with:

~~~sh
python -I -B tools/verify.py
~~~

## Client compatibility & offline snapshot

Because host permissions vary, discovering a skill and reading all three rule files are separate checks. Note that read-only mode is a skill convention—file permissions are enforced by your client.

| Host tested | Observed behaviour | Notes |
|---|---|---|
| Codex | Native discovery, full rule read, and completed reviews | Also verified by explicit path |
| DeepSeek Harness | Native filesystem provider and skill tool loaded all rules via test adapter | Loader check only (no model review run) |
| Antigravity CLI | Discovered entry; Gemini completed reviews with supplied rule text | Native file read was blocked under the tested policy |

For restricted hosts, generate a single self-contained Markdown snapshot locally (Python 3.10+, standard library only):

~~~sh
python -I -B -c "import subprocess,sys,pathlib; data=subprocess.check_output([sys.executable,'-I','-B','skills/project-review/scripts/portable_rules.py']); pathlib.Path('project-review-portable.md').open('xb').write(data)"
~~~

Pass the generated `project-review-portable.md` to your client alongside your review prompt, and regenerate it after skill upgrades.

## Repository guide

- **Core rules:** [SKILL.md](skills/project-review/SKILL.md) · [Rating criteria](skills/project-review/references/rating-criteria.md) · [Evidence & decisions](skills/project-review/references/evidence-and-decisions.md)
- **Example reviews:** [Software](examples/software-review.md) · [Research](examples/research-review.md) · [Tabletop game](examples/game-review.md) · [Physical product](examples/physical-product-review.md)
- **Evaluation & docs:** [Benchmark comparison](benchmarks/README.md) · [Calibration protocol](validation/protocol.md) · [Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md)

## Licence

Starting from `v0.1.0-rc.2`, this project is **source-available** under [MIT + NO CLAUDE (`MITNC-1.0`)](LICENSE)—the [original v1.0 text](https://github.com/the-shop/mitnc/blob/v1.0/LICENSE) with this project's copyright notice. Section 2 excludes Anthropic and defined related parties while preserving independent users' tool choices for their own non-Anthropic purposes under Section 2(c). Because of that exclusion, `MITNC-1.0` does not meet [section 5 of the Open Source Definition](https://opensource.org/osd). The earlier [`v0.1.0-rc.1` release](https://github.com/ErrorCodeEverywhere/project-value-review/blob/v0.1.0-rc.1/LICENSE) remains available under MIT.
