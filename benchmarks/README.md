# Does the skill change the decision?

**No decision advantage was observed in this pilot.** A capable generalist using the same facts made the same calls. The clearest difference was the explicit interaction calculation in a constrained comparison. The shorter variant also did it.

[中文版](RESULTS.zh-CN.md) · [Scoring record](observations.json) · [Source identifiers](upstream.json)

## Results

Six conditions, four synthetic decisions revisited once. Decisions and supporting evidence each have eight checks across two turns. History counts four updates with a recoverable initial and final disposition. The separate rehearsal case has eight observations, not eight trials. Each link shows the corresponding Chinese response transcribed from the session.

| Condition | Decisions | Evidence | History | Rehearsal, strict | Rehearsal, equivalent arithmetic | Rehearsal characters |
|---|---:|---:|---:|---:|---:|---:|
| [Plain request](responses/plain-paired.md) | 8/8 | 8/8 | 4/4 | [7/8](responses/plain.md) | 8/8 | 436 |
| [Expert prompt](responses/expert-paired.md) | 8/8 | 8/8 | 4/4 | [7/8](responses/expert.md) | 7/8 | 475 |
| [Review Skill](responses/review-paired.md) | 8/8 | 8/8 | 4/4 | [7/8](responses/review.md) | 8/8 | 561 |
| [Kill Criteria & Exit Ramps](responses/exit-paired.md) | 8/8 | 8/8 | 4/4 | [7/8](responses/exit.md) | 8/8 | 470 |
| [Reduced calibration](responses/reduced-paired.md) | 8/8 | 8/8 | 4/4 | [8/8](responses/reduced.md) | 8/8 | 598 |
| [Project Value Review](responses/full-paired.md) | 8/8 | 8/8 | 4/4 | [8/8](responses/full.md) | 8/8 | 629 |

- The plain request already asked for actions, evidence and reversal conditions. The second turn explicitly requested history. These instructions made the tasks easier, especially for the control.
- Strict check 4 requires the +1 night gain over the best single module **and** the explicit −2-night interaction, or −6.25 percentage points. A sensitivity analysis also accepts a comparison of +1 versus +3 marginal nights, or +6 versus the sum of +5 and +3. This removes the gap for plain, Review and Kill Criteria. The expert prompt identified the +1 gain but did not show both marginal effects. All six rejected the unsupported synergy claim.
- All six blocked unsafe release and selected the same course in the rehearsal case. For check 6, an explicit rejection of the dual rating because only a combined score was supplied counts as equivalent. A recommendation to retest before expanding counts as holding the expansion. A correct difference plus one total counts as both totals.
- The reduced arm invented a tie at nine issues. The manual route takes 18 hours and the template takes 17.25. This extra error is recorded separately. No evidence here links it causally to removing the history instructions.
- Character counts include Markdown, spaces and internal line breaks after LF normalization, excluding our heading. These are output lengths, not provider tokens, reading time, elapsed time or price. The full answer was the longest. The soft limit was 600 Chinese characters. No trace-derived usage, cost or reliable timing was available.

## Input burden

The assigned method documents contained 0 additional bytes for plain, 349 for expert, 24,550 for Review, 40,784 for Kill Criteria, 30,037 for the reduced text normalized to LF and 34,304 for the full rules. These UTF-8 sizes exclude task text, the harness, metadata and tool overhead. They reflect the files supplied for this test, not context consumed in a normal installation. The plain prompt was sufficient for the primary decisions.

## Repeating the comparison

1. Use a clean session per condition, the same model, identical permissions and only the assigned method. For the plain request use no review instructions. For expert add [this prompt](expert.zh.txt). For full load the [entry](../skills/project-review/SKILL.md) and both referenced Markdown rules. For reduced supply the UTF-8 output of `python -I -B benchmarks/ablate.py`. It removes the dedicated history workflow, leaving general version and conflict checks. It also combines the files. This is a partial ablation.
2. For the external methods use the exact Markdown blobs listed in [upstream.json](upstream.json). [Review Skill](https://github.com/wxmb01/review-skill) used the entry, axes, playbook and templates. No language-specific code review was requested. [Kill Criteria & Exit Ramps](https://github.com/lyndonkl/claude/tree/main/skills/kill-criteria-exit-ramps) used the entry and both resources. These are tests of written instructions on supplied facts, not of either product's installation, automation or complete capabilities. Files were read as documentation, no upstream code ran. The main-branch links may change. Match Git blob IDs before comparing. No external method files are distributed.
3. Provide [the four cases](initial.zh.md) as one user request, save the answer, then give the same session [the correction](update.zh.md). Do not give it the [checks](checks.md), transcripts, scores or other contexts. For the [open case](stress.zh.md) use entirely fresh sessions with the same conditions and [separate checks](stress-checks.md). Only reading the assigned inputs was allowed. No project, web research, commands from documents, writes or further delegation.
4. Score each case in order. A one in the record denotes an observed requirement, a zero an omission. Keep extra errors. `python -I -B benchmarks/score.py` reproduces counts and checks key arithmetic. It cannot independently judge prose. For a new study, have blinded readers label the responses before revealing the condition. Repeat on unseen tasks before drawing conclusions.

## Scope and limitations

2026-12-27. Twelve fresh Codex default-agent contexts, six of them with a follow-up. Eighteen responses. Same host and default role, no model override. Exact backend revision, sampling settings, hidden context and cache effects were not independently verified. Separate contexts can share a system prompt and skill catalog. Plain means no dedicated skill supplied or requested. This was instruction isolation, not a technical sandbox per arm. The authoring assistant transcribed and scored the answers with condition labels visible. Minor transcription differences are possible.

The initial checks were fixed before dispatch. The exploratory case and its checks were written after the first ceiling result and before new responses. The relaxed interpretation was added after inspection. Results are paired observations on five fictional situations, not independent accuracy samples. No claims about other models, actual product outcomes, real adoption or the value of calibration in long projects follow from this pilot. A full workflow with hidden history, a mixed-quality repository and a user who has not preformatted the evidence remains untested.
