# Project Value Review

**Before you build more, decide whether it's worth building.**

[简体中文](README.zh-CN.md) · [Example Review](examples/software-review.md) · [Benchmark Results](benchmarks/README.md) · [Licence (MITNC-1.0)](LICENSE)

A read-only [Agent Skill](https://agentskills.io/specification) for new ideas and existing projects. It assesses the project's own value, how much prior work could reduce the remaining cost, and which other projects could benefit. Full reviews retain the seven-level scale, confidence estimates and an independent assessment before comparison with earlier judgments.

> Repository: `project-value-review` · Installed skill name: `project-review` (`$project-review`)

## Why it exists

In the [fictional lending desk example](examples/software-review.md), three desks handled 660 check-ins without error. Keep check-in unchanged. A two-week trial suggests that labels could help with returns, but the rollout remains paused.

This component excerpt ranks proposals by net staff time saved in year one, assuming correct returns and supervisor fallback. Both use the current process as the baseline and include rollout, verification and support. There are no numerical weights. Novelty and resale value do not affect this ranking. The vision covers unaided completion if stable identifiers remain readable after stations change names.

| Proposal | Now | Plan | Full vision | Expected net benefit | Effort and implementation cost | Confidence (now / plan / vision / net benefit / cost) | Decision |
|---|---|---|---|---|---|---|---|
| Add labels to returns | 🟡 中 | 🟢 较高 | 🔵 高 | 🟢 较高 (13 hours saved) | 12 staff-hours | Strong / Limited / Weak / Limited / Strong | Keep paused until approved, then limit rollout to labels |
| Rewrite check-in | 🔵 高 | 🔵 高 | 🔵 高 | 🟤 极低 (at least 86 hours lost) | 90 staff-hours | Strong / Strong / Limited / Strong / Strong | Keep existing check-in |

In this excerpt, 🔵 高 means high, 🟢 较高 above average, 🟡 中 moderate and 🟤 极低 minimal. The pilot tested labels only. A conflicting catalog would weaken the case for the full vision.

Check the acceptance criteria against the original goal. Verify the answer key or approval record independently. Two versions can agree on the same mistake. If a metric improves while the user’s outcome gets worse, explain the discrepancy before recommending adoption.

## What a review produces

For a new idea, a brief reuse check identifies useful components, remaining work and any earlier decision worth revisiting. For cross-project reuse, check a case where the original behavior and the new requirement could diverge before estimating savings. Full reviews include the same check after the assessment tables. One component may help several projects, or different components may each help a different project. Compare the whole proposal with building just the parts that matter. State when records are unavailable. A recommendation to reconsider leaves any pause in place.

Identify each project, version, use case and acceptance criterion. Open with the main benefit, the biggest limitation and the first change worth considering. Put the assessment tables next. For each claim, show what prior work covers, what remains unresolved and what an improvement would cost. Close with the value worth keeping, the remaining limitation, the next step and the result that would justify continuing or stopping.

- **One product.** Assess the product across 20 dimensions in five groups, then judge how each component affects the shared outcome.
- **Independent projects.** Start with a named comparison, then give each project its own 20-row, five-column assessment. Ten projects need ten assessments. Never pool or average ratings for a batch or theme.
- **Mixed lists.** Separate the projects first and keep each module with its parent. Shared technology or users alone do not establish a common deliverable. Name the project, version, use case and alternative beside every assessment.

Project, component and follow-up reviews use five columns. The first four use a seven-level scale. The fifth lists resources. Each has its own confidence level. There is no weighted total.

1. **Current performance** covers what works today.
2. **Planned outcome** estimates what the entire valid roadmap can deliver, even during a pause.
3. **Full vision** evaluates each dimension under stated assumptions. Name the beneficiary and what the judgment includes and excludes. Practical value covers quality, rework and sustained use. Delivery odds, novelty, research contributions, costs and profit each need their own evidence.
4. **Expected net benefit** compares the proposal with the best feasible alternative after both options’ full costs over the same period. Separate observed totals from projections. Include failed attempts, rework and overhead once. Report unknowns and the break-even point when they affect the decision.
5. **Effort and implementation cost** lists the proposal’s own staff time, cash outlay, recurring support, dependencies and lead time. Count these costs once.

If another option saved the same 25 hours and required only nine, labels would lose three hours against it. Labels would still require 12 staff-hours. When a row describes a need without proposing any action, mark both final columns as inapplicable. If the benefit is uncertain, report known costs separately.

| Group | Four dimensions in a full review |
|---|---|
| Demand and personal value | Strength of need, practical product value, sustained personal use, personal learning and skill growth |
| Development and operations | Development feasibility, architecture and engineering quality, maintenance and operating costs, risk and safety |
| Innovation and validation | Technical innovation, research value, evidence quality and validation maturity, technical barriers to replication |
| Market and distribution | Competitiveness, commercial viability and profit, sale or acquisition potential, open-source adoption |
| Long-term choices | Future potential, strategic synergies, portfolio and career value, opportunity cost |

Higher ratings mean more affordable upkeep, better control of risks, greater difficulty matching the result and a better use of scarce resources. A serious unresolved risk can block rollout regardless of the other ratings. The [rubric](skills/project-review/references/rating-criteria.md) distinguishes project validation from confidence in the review. A well-documented negative result can have strong evidence.

The [eight checks for prior work and alternatives](skills/project-review/references/evidence-and-decisions.md) inform the review without adding points. Count shared costs once.

**Competitor source review is part of Project Value Review.** For each relevant software capability, trace a comparable implementation and its tests alongside your own before recommending improvements. Record the version, code location, evidence limits, reuse decision and a case that could overturn it. Keep candidates for unbuilt features in the report. A short report can reuse evidence from the same version. Closed or unavailable code stays explicitly unverified. This step is read-only.

- **Explain rankings.** Choosing a tool, choosing a research question and estimating long-term potential can give different orders. State the objective, decisive factors, exclusions, role of novelty and any weights or their absence. Explain close calls. Tie or group options when the evidence cannot separate them.
- **Justify integration separately.** Compare keeping the current process, using a checklist or occasional script, adopting a tool, adapting one and building from scratch. A permanent addition needs enough extra value to justify setup, interface complexity, support, privacy and the improvements it displaces. Leaving the host unchanged is a valid decision.
- **Separate retention from funding.** Keep useful work even when the next step should wait or stop.
- **Evidence limits.** Missing evidence gets an unverified status (`⚪ 未验证`). A compelling vision can coexist with a decision to defer investment. Compare old investment ratings with column four only when the action, baseline, period and cost coverage match. Look up missing cost or vision evidence separately.
- **Blind-first historical calibration:** records an independent initial assessment before comparing against older reviews, preventing silent anchoring to outdated scores.

## Quick start

### Install via skills CLI (Codex)

Requires Node.js 22.20+ and the [skills CLI](https://github.com/vercel-labs/skills). Run from your project root to copy the skill into `.agents/skills/project-review`:

~~~sh
npx --yes skills@1.12.2 add ErrorCodeEverywhere/project-value-review --skill project-review -a codex -y --copy
~~~

The five-column, 20-dimension rubric is on the default branch. The [older tagged version (`v0.1.0-rc.2`)](https://github.com/ErrorCodeEverywhere/project-value-review/tree/v0.1.0-rc.2/skills/project-review) retains the earlier rubric.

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

> Use $project-review for a full review of this project. Compare it with existing alternatives. What should I keep, fund, test or stop? Reply in English and keep the project read-only.

For an offline review, ask the agent to use only the supplied materials. It should flag any missing external comparisons.

For cleaner historical calibration, request the initial review in turn 1 and share any prior report in turn 2.

*Language & removal notes:* The underlying rule files and rating labels are written in Chinese (as were the pilot evaluation prompts), and you can ask the agent to reply in English or another language. To uninstall, delete only the installed copy after checking whether it is a symlink.

### Optional local reuse lookup

The review works without a catalog. To try the [lookup helper](skills/project-review/scripts/reuse_lookup.py) with Python 3.11+ and the standard library, run these commands from the repository root. The [fictional catalog](examples/reuse-catalog.json) uses illustrative paths and no real project records.

~~~sh
python -I -B -X utf8 skills/project-review/scripts/reuse_lookup.py --catalog examples/reuse-catalog.json --scenario --need "minute display" --offer "duration formatting" --json
~~~

`--need` finds candidate modules. `--offer` also looks up projects that might benefit. A display formatter can discard seconds a downstream calculation needs. Check the contract, counterexample and earlier stop condition before recommending reuse.

For personal use, keep a trusted catalog outside the repository and the installed skill. In the **installed copy only**, place a private `scripts/reuse.local.json` beside the helper with two fields, `path` (absolute catalog path) and `sha256` (lowercase digest of the catalog bytes). Without this file the agent skips automatic lookup. A direct invocation without a binding or explicit catalog exits with an error. An explicit `--catalog` selects a trusted file directly and does not check the binding.

Use absolute paths and SHA-256 digests for real sources, associated files and decision records. `--verify` checks the selected references. Review changes before updating a digest. Results can include local paths and prior decisions. Keep private queries, output and bindings out of shared material. The portable Markdown export contains the rules only, with no executable lookup or catalog.

## Evaluation & honest limits

The recorded pilot used the earlier rubric. It compared six approaches across four fictional cases, evidence updates and an exploratory interaction case. The results do not establish how well the five-column, 20-dimension version performs.

- **Key finding:** All six methods made the same eight go/no-go decisions on the core cases. On the exploratory case, the full and ablated skills laid out module interaction arithmetic explicitly, while plain and external methods reached equivalent checks under a looser arithmetic interpretation. The full skill also produced the longest output.
- **What this means in practice:** The pilot does **not** prove higher decision accuracy over a well-crafted short prompt. Use a quick prompt for straightforward, one-off questions. Reach for `project-review` when a project spans multiple iterations, has conflicting past assessments, or needs a structured, auditable decision trail across engineering, research, and career trade-offs.

Read the full methodology, transcripts, and limitations in [benchmarks/README.md](benchmarks/README.md) and the earlier calibration suite in [validation/protocol.md](validation/protocol.md). The offline checks cover the example report order, rating tables, local links, exports and recorded counts. Run the following command from the repository root.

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
- **Example reviews:** [Independent projects](examples/independent-projects.md) · [Software](examples/software-review.md) · [Research](examples/research-review.md) · [Tabletop game](examples/game-review.md) · [Physical product](examples/physical-product-review.md)
- **Evaluation & docs:** [Benchmark comparison](benchmarks/README.md) · [Calibration protocol](validation/protocol.md) · [Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md)

## Licence

Starting from `v0.1.0-rc.2`, this project is **source-available** under [MIT + NO CLAUDE (`MITNC-1.0`)](LICENSE)—the [original v1.0 text](https://github.com/the-shop/mitnc/blob/v1.0/LICENSE) with this project's copyright notice. Section 2 excludes Anthropic and defined related parties while preserving independent users' tool choices for their own non-Anthropic purposes under Section 2(c). Because of that exclusion, `MITNC-1.0` does not meet [section 5 of the Open Source Definition](https://opensource.org/osd). Copies of `v0.1.0-rc.1` distributed under MIT retain their original licence.
