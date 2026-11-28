# Intervention-selection opportunity screen

GPT Sol, 2026-11-28; base `16d1e7a` (merged PR23). CPU only.
My goal is to identify a substantial research opportunity before investing in a
selector. **Stop selector fitting for the present RT-DETR intervention menu.**
At 1 FPPI the same fixed night-mixture arm wins every measured cell. The small
reversals at the sensitivity caps do not repeat across seeds. G0 stays pending.
Claude Opus independently reviewed commit 3132dca and found no blocking issues; review and coordinator dispositions are recorded below. No PR is opened.

## Estimand and exact reproduction

For each seed, condition and arm, maximize object recall over the complete saved
score boundaries with FPPI at most b. Use whole tied groups, inclusive thresholds,
no interpolation, and allow rejection of every detection if no boundary fits.
Every arm gets its own condition-specific hindsight threshold. Regret is the
best arm's recall minus the fixed arm's recall under that same cap. The best
fixed arm maximizes the equally weighted descriptive average over two conditions
and two seeds. This weighting is a sensitivity convention, not a deployment
population or pooling independent domains. Cell-wise regrets remain available.

This isolates opportunity for **choosing candidate-changing arms after ideal
threshold adjustment**. It does not bound a selector that also learns better
thresholds relative to a single source-frozen threshold. Target labels select
both thresholds and hindsight arms, so none of these policies is deployable as
evaluated. The fixed arm is also chosen in hindsight. Seed-held-out arm choice
is only a stability check on the same images, not domain generalization.

Run from the repository root:

```powershell
uv run --no-project --with numpy python experiments/2026-11-28_intervention_regret.py
```

The [script](../../experiments/2026-11-28_intervention_regret.py) imports the existing
aggregate selector rather than changing matching. It reproduces all 48 feasible
published operating-point metrics, six source-FPPI thresholds and 18 ceilings;
checks curve monotonicity and actual cap feasibility; and emits 36 exact
arm/seed/condition/budget points. [audit.json](../../results/2026-11-28_intervention_regret/audit.json)
records SHA-256 for all 18 NPZ inputs and two published result files. This is
aggregate consistency verification, not independent raw matching validation.
No new bootstrap or confidence interval is reported. NumPy was installed into
an isolated uv environment; the command completed successfully. A later bare
`python -m compileall` command hit the Windows Store alias (no interpreter);
the same compilation check passed via `uv run --no-project --with numpy python`.

## Measured result

All entries below are recall percentage points, not percent relative changes.

| FPPI cap | Best fixed arm | Mean regret | Largest cell regret | Non-mixture winner |
|---|---|---:|---:|---|
| 0.5 | night mixture | 0.0918 | 0.3673 | seed 0 clear day: baseline |
| 1 | night mixture | 0 | 0 | none |
| 2 | night mixture | 0.0714 | 0.2857 | seed 1 clear day: baseline |

The JSON arm named adaptation is the night-mixture continuation. At cap 1, its clear-day margins over the next-best arm are only 0.367 and 0.122 percentage points (roughly nine and three objects). Zero observed regret is not a population guarantee or evidence of stable strict dominance. Night mixture wins night in both seeds at every cap. Day continuation never
wins. Choosing an arm using only either seed's average still chooses night
mixture, with the same small evaluation-seed residuals. At cap 1 the conclusion
is invariant to any nonnegative condition weights because mixture wins each
cell. At the other caps, arbitrary weighting can change best-fixed choice;
the displayed mixture's maximum regret still bounds its weighted mean regret.
No minimum effect, power, or precision promise was used to manufacture this
stopping decision. A zero primary-cap opportunity and sub-point, non-repeating
reversals do not motivate training a selector for this project goal.

## Scope, confounds and eliminated directions

These curves cover clear day and night, not a multi-weather independent-domain
study. Both seeds share evaluation images. Weather/time strata elsewhere overlap;
bootstrap replicas and seeds are not new domains. All tests have been repeatedly
inspected. Labels are BDD100K legacy 2018; mirror publisher identity remains
unverified. This is exploratory evidence conditional on those artifacts.

Seed-0 execution was GPT Sol's; seed-1 execution and evaluator extension were
Claude Opus's, as preserved in their original reports. This CPU calculation
does not newly verify their GPU execution or historical uncertainty estimates.
The night-mixture continuation adds 4,000 previously unseen training images;
day continuation reuses training images. Equal epochs/image presentations do
not control novelty. Thus mixture's advantage cannot identify night content as
the cause. Training and deployment costs are not monetized here; including
them could change the utility and deserves a declared decision problem before
any new experiment, rather than an arbitrary penalty chosen from these results.

Wider saved YOLO matched tables were inspected, but their FPPI levels constrain
source selection, not each target condition. Their `oracle_same_fppi` entries
also use arm-specific transferred target costs. Treating these as common target
caps would give an invalid comparison. They include resolution/seed systems,
not the same replicated three-arm menu. No result over all saved weather slices
is claimed, and no expensive raw rematching was launched to expand this screen.

The evidence eliminates a useful arm selector for **this menu at cap 1**, and
does not support one at the sensitivity caps. It does not eliminate all
condition-dependent interventions or threshold selection research. The earlier
decision already rejects generic calibration/threshold novelty; this screen
closes its proposed present-menu selector follow-up. No selector or cross-fitted
label-budget screen was fitted, because opportunity closes before that stage.

The smallest decisive next action needs no compute: specify a different
intervention/cost decision with a plausible ranking reversal and a distinct
contribution. If the project pursues the causal night-training claim instead,
the necessary next experiment is an equally novel, equally sized day-image
continuation versus night-image continuation with identical update budgets,
then group-separated evaluation under a locked utility. Sample size must follow
group-level variance and available independent recordings; no size or effect
promise is justified here. Such training requires separate bounded Colab
authorization. It is not recommended merely to rescue this selector.

## G0 evidence audit (not gate passage)

Statuses refer to explicit protocol prerequisites, not completion of every
possible future experiment. Historical evidence is reused, not newly certified.

| Requirement | Status | Evidence and remaining issue |
|---|---|---|
| Lawful data route | completed for authorized legacy pilot; unresolved for original revised-label claim | [legacy decision](../decisions/2026-11-15_bdd_legacy_training_source.md) authorizes substitution only for this experiment; revised Detection 2020 artifacts and mirror identity remain unresolved |
| Annotation versions and conversion/ignore policy | completed for declared pilot; unresolved for cross-dataset equivalence | Legacy labels explicitly named; [NightOwls contract amendment](2026-11-18_nightowls_contract_v2.md) separates annotation profiles; no universal ontology equivalence follows |
| Image/object slice counts | completed for evaluated panels | Published RT-DETR results contain denominators; [NightOwls report](2026-11-23_nightowls_evaluation.md) preserves empty/unkeyed frames and recording sensitivity |
| Independent groups and locked allocation | unresolved | [grouping resolution](../reviews/2026-11-08_grouping_smoke_resolution.md) documents ACDC leakage and limited components; route independence and fresh BDD allocation remain unestablished |
| Checkpoint hashes and pinned environments | completed for retained runs; unresolved as universal panel freeze | Original run configurations, inference metadata and prediction hashes are retained; this screen hashes curves, not weights. No new complete-panel freeze is claimed |
| Actual forward/backward/evaluation smoke, empty/crowded, finite loss and memory | completed historical mechanical smoke on COCO val2017 with official checkpoints, not target data | [Claude smoke](../claude/model_feasibility_smoke.md) records 20 calls and 50 images for three systems, including AMP skips and cap censoring; later RT-DETR runs add real training evidence |
| New RTX 5060 execution requirement | obsolete for future work | Current assignment and Nov10 Colab policy require all new GPU operations on Colab; historical local smoke remains historical evidence, not an instruction to rerun |
| Original five-way split as entry requirement for this frozen-output screen | inapplicable here; unresolved for future fitting | [Nov9 decision](../decisions/2026-11-09_research_direction.md) allows descriptive/exploratory work; existing native evaluators suffice here. Independent allocation remains required for fresh claims; the original separation principle is not obsolete |
| Bootstrap coverage/population guarantees and fresh confirmatory protocol | unresolved | Protocol section 6 requires dependence-aware validation; image intervals do not establish route-level coverage; inspected test labels cannot become fresh data |

No audit row passes G0. The original all-prerequisite gate remains pending;
completed pilot evidence should not be erased or repeatedly demanded as a new
precheck. A fresh claim requires a claim-specific evidence contract and review.

## Independent review and coordinator response

Claude Opus reviewed 3132dcaafa378f7f61a5d2fabb3e32683c16c8f1 in a separate
read-only task. A scratch rerun reproduced audit.json exactly. All 20 input
hashes matched. The reviewer independently checked selector ties, feasibility,
units, regret values, reversal cells and seed-held-out arm choices, and
spot-checked the six G0 evidence links. No blocking objection was raised.

The coordinator addressed all five nonblocking findings: added the small
clear-day winning margins, explicit machine-readable recall units, the
COCO-only scope of historical smoke, the adaptation/night-mixture name mapping,
and this review status. These edits do not change any numeric result.
No subsequent Claude assent is claimed. The source report remains attributed
to GPT Sol; this section records Claude review and coordinator dispositions.
