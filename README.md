# Project Value Review

**Before you build more, decide whether it's worth building.**

[简体中文](README.zh-CN.md) · [Try a case](examples/software-review.md) · [Read the comparison](benchmarks/README.md) · [MIT + NO CLAUDE · MITNC-1.0](LICENSE)

A read-only [Agent Skill](https://agentskills.io/specification) for deciding what to keep, what to test and when to stop. Designed for people returning to a project after the easy decisions have already been made. The repository is named `project-value-review`. The installed skill is `project-review`.

> **Keep the working feature. Decline the rewrite.** A fictional lending desk processed 660 check-ins without error. Rewriting it would cost 90 hours to save at most four. Fixing a different bottleneck could save 13 hours net. [See the evidence and the break-even point](examples/software-review.md).

## What a review gives you

This excerpt uses the desk's next year as its horizon. Each row evaluates a specific proposal against the best feasible alternative. A color always travels with a label. Confidence is assessed separately.

| Proposal | Current performance | Planned outcome | Value of the next investment | Decision |
|---|---|---|---|---|
| Rewrite check-in | 🔵 高 High | 🔵 高 High | 🟤 极低 Minimal | Maintain the original |
| Add labels to returns | 🟡 中 Moderate | 🟢 较高 Above average | 🟢 较高 Above average | Limited rollout with a stop condition |

The complete review starts with ten questions covering personal use, practical value, engineering, innovation, research, competition, profitability, sale, open source and career evidence. It then connects individual components to outcomes. Plans require an implementation path. Speculative upside stays separate. Missing market evidence gets an unverified status. No weighted total hides these distinctions.

### Run it

**Install from GitHub for Codex.** Run this in a project that has no existing `project-review` installation. This non-interactive command uses Node.js 22.20+ and the [skills CLI](https://github.com/vercel-labs/skills). It copies the default branch into `.agents/skills/project-review` in the current project. The version number pins the installer. For the exact release, use the [tagged source](https://github.com/ErrorCodeEverywhere/project-value-review/tree/v0.1.0-rc.2/skills/project-review) with the manual instructions below.

~~~sh
npx --yes skills@1.12.2 add ErrorCodeEverywhere/project-value-review --skill project-review -a codex -y --copy
~~~

**Manual install or pinned version**

Copy [the complete skill folder](skills/project-review) into a skill root supported by your client. For clients that read `~/.agents/skills`, the following examples run from the extracted repository root. They stop when a destination already exists. Choose one method. Do not install a second copy over a working setup.

**PowerShell**
~~~powershell
$ErrorActionPreference = 'Stop'
$root = Join-Path $HOME '.agents/skills'
$target = Join-Path $root 'project-review'
if (Test-Path -LiteralPath $target) { throw 'project-review already exists' }
New-Item -ItemType Directory -Force -Path $root | Out-Null
Copy-Item -LiteralPath './skills/project-review' -Destination $target -Recurse
~~~

**macOS or Linux**
~~~sh
dest="$HOME/.agents/skills/project-review"
if [ -e "$dest" ] || [ -L "$dest" ]; then
  echo "project-review already exists"
else
  mkdir -p "$HOME/.agents/skills" && cp -R skills/project-review "$dest"
fi
~~~

Start a fresh session and ask:

> Use $project-review to assess this project. What should I keep, fund, test or stop? Use only the material I provide. Reply in English and keep the project read-only.

For a cleaner historical comparison, request the first report in one turn. Supply the old report in the next turn. If previous ratings were already visible, the reviewer should say so.

The instructions and rating labels are in Chinese. You can request another response language. The included evaluation used Chinese prompts. To uninstall, remove only the copy you installed after checking the path and preserving edits. If the directory is a link, identify its target first.

### When a client can see the skill but cannot read it

Discovery, reading both references and completing a review are different tests. The host enforces permissions. The skill does not sandbox an agent. Avoid sending private material to third parties.

| Host tested | Evidence from the local tests | Limit |
|---|---|---|
| Codex | Fresh agents read the rules and delivered reviews | This distribution was also tested by explicit path |
| DeepSeek Harness | Filesystem provider and native skill tool loaded the installed source via a test adapter | No model-generated review in the isolated profile |
| Antigravity CLI | Located the installed entry. Gemini completed reviews with supplied rule text | Native read was denied under the tested policy |

For restricted hosts, create a single Markdown snapshot locally using Python 3.10+ and the standard library. From the repository root, run this command in a UTF-8 terminal. The exclusive-create mode protects existing files.

~~~sh
python -I -B -c "import subprocess,sys,pathlib; data=subprocess.check_output([sys.executable,'-I','-B','skills/project-review/scripts/portable_rules.py']); pathlib.Path('project-review-portable.md').open('xb').write(data)"
~~~

Give the snapshot to a permitted client with a review request. It contains the three rule documents, their source fingerprints and the license. Regenerate after upgrades. Python is optional for normal use.

## What the pilot actually found

Six methods made the same eight decisions across four fictional cases and their updates. A second, exploratory case showed more explicit interaction arithmetic from the full and reduced skills. Under an equivalent-arithmetic interpretation, the plain request and both external skills matched them. The full response was the longest in that case. **No superiority in decision accuracy has been demonstrated.** [Methods, transcripts and limitations](benchmarks/README.md).

Use a short prompt for a clear, isolated choice. Use this skill when you want a reusable record of why a judgment changed, which parts retain value and what evidence would justify further spending. Get specialist review for high-stakes decisions.

## License

From `v0.1.0-rc.2`, this project is **source-available under [MIT + NO CLAUDE (MITNC-1.0)](LICENSE)**. This is a single license with an exclusion in Section 2, not a choice between MIT and MITNC. It excludes Anthropic and the related parties defined there. Section 2(c) preserves independent users’ choice of tools for their own non-Anthropic purposes. Keep the notice and the exclusion when redistributing. The [full text](LICENSE) controls.

This version uses the [original 1.0 text](https://github.com/the-shop/mitnc/blob/v1.0/LICENSE) with the project's copyright notice. The [earlier v0.1.0-rc.1 release](https://github.com/ErrorCodeEverywhere/project-value-review/blob/v0.1.0-rc.1/LICENSE) remains available under MIT. The change does not withdraw previous grants. The new terms do not meet [section 5 of the Open Source Definition](https://opensource.org/osd).

## Inspect the release

- [Skill entry](skills/project-review/SKILL.md) · [Rating boundaries](skills/project-review/references/rating-criteria.md) · [Evidence and decisions](skills/project-review/references/evidence-and-decisions.md)
- [Research](examples/research-review.md) · [Tabletop game](examples/game-review.md) · [Physical product](examples/physical-product-review.md)
- [Earlier calibration tests](validation/protocol.md) · [Contribution guide](CONTRIBUTING.md) · [Change log](CHANGELOG.md)

Run `python -I -B tools/verify.py` from this directory for an offline check. Counts come from recorded judgments. Replaying them does not rerun any model. The upstream methods are identified by source and hash and are excluded from the distribution.
