# Threshold-transfer investment decision

GPT Sol, 2026-11-28. Independent Claude review of commit 25d38ef completed; coordinator dispositions below.
Base: merged main `7f5f38a`. My research goal is a useful, generalizable decision
about detector adaptation, rather than another small benchmark improvement.
**Recommendation: no-go for larger training or a threshold/calibration method claim
on the present evidence. Retain the empirical study; permit only a separately
approved, fresh-data falsification of a concrete contribution. G0 stays pending.**

## Evidence and reproduction

The [seed-1 report](2026-11-28_rtdetr_seed1_results.md) preserves Claude Opus's
execution and analysis attribution; the seed-0 execution remains GPT Sol's.
The [Nov27 plan](2026-11-27_rtdetr_interpretation_next_steps.md) is historical:
its local-GPU next step does not authorize future local GPU work. All future GPU
operations belong on the connected Colab account under one bounded allocation.

The bounded [audit script](../../experiments/2026-11-28_threshold_decision.py)
uses retained complete aggregate curves from the existing evaluator. It first
checks the published operating-point recall/FPPI, source FPPI selector and
candidate ceilings, then enumerates whole-score boundaries at night FPPI caps
0.5, 1 and 2. Input hashes and exact values are in
[audit.json](../../results/2026-11-28_threshold_decision/audit.json).
No interpolation, model inference, fitting or new bootstrap interval is used.
All 48 feasible published condition/metric/policy values reproduce exactly,
as do six source FPPI selectors and 18 population ceilings. This checks aggregate
consistency, not independent matching correctness or the published intervals.
Private per-image detections exist at the paths in the original evaluator.
A full rematching attempt was stopped after approximately two minutes without
a completed arm, to keep this pass focused on the available aggregate evidence;
no rematching success is claimed. The initial default Python lacked NumPy;
execution then used an isolated `uv run --no-project` environment.

![Exploratory night frontiers](../../results/2026-11-28_threshold_decision/frontiers.png)

| Seed / arm | Transferred night recall / FPPI | Night oracle recall at FPPI â‰¤1 | Ceiling |
|---|---:|---:|---:|
| 0 baseline | .5916 / .6503 | .6349 | .8196 |
| 0 day continuation | .5899 / .6859 | .6272 | .8160 |
| 0 night mixture | .5955 / .5912 | .6476 | .8354 |
| 1 baseline | .5825 / .6075 | .6303 | .8160 |
| 1 day continuation | .5797 / .6175 | .6229 | .8136 |
| 1 night mixture | .5927 / .5668 | .6483 | .8452 |

These are exploratory hindsight frontiers on the repeatedly inspected night
test population, **not deployable target-selected policies or test guarantees**.
Every arm is allowed its own oracle threshold using the same target labels.
The 1 FPPI cap is inherited from the existing source policy, not a validated
driving-system tolerance. The other caps are descriptive sensitivity choices.

The hindsight upper bound from lowering the baseline threshold is 4.33/4.78 recall points at cap 1, with
FPPI increases of .350/.392. This exceeds the transferred-threshold mixture
gain, but spends more false alarms. Thresholding does not explain all mixture
value: at cap 1, mixture minus day continuation is still 2.04/2.54 points.
At the mixture's transferred FPPI, the day-control oracle reaches .5790/.5744,
below mixture recall .5955/.5927 by 1.65/1.83 points. Thus a scalar threshold
cannot reproduce that particular tradeoff on these samples. This residual
is small, has no newly estimated uncertainty, and remains confounded by
4,000 additional unseen images. It establishes neither a night-content effect
nor a novel intervention.

The baseline ceilings leave 18% of pedestrians unmatched even before threshold
filtering. At cap 1 another approximately 18â€“19 points separate oracle recall
from ceiling; unlimited-candidate headroom substantially overstates affordable
headroom. Neither component identifies a mechanism. The merged two-seed,
short-training, legacy-label evidence and image bootstrap do not establish
route generalization, seed-population precision or an architecture effect.

## Primary-source novelty assessment

GPT Sol accessed these primary full texts on 2026-11-28. This is a focused
overlap check, not a systematic proof of novelty or a reproduction of their
results. Code availability is recorded, not independently executed or licensed
for reuse in this pass.

- [Kuzucu et al., ECCV 2024, pp. 2, 12â€“13](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/03148.pdf)
  already require detector-specific threshold selection and show threshold
  generalization failures under shifted validation data. They supply cheap
  post-hoc calibration baselines and public code. Calibration/accuracy
  separation and threshold-transfer failure are established observations.
- [Munir et al., arXiv:2209.07601v2, 2022](https://arxiv.org/html/2209.07601)
  explicitly study detector calibration under domain shift, with train-time and
  self-training interventions. Merely demonstrating shifted calibration is
  not a new problem formulation.
- [Bolya et al., ECCV 2020, TIDE](https://www.ecva.net/papers/eccv_2020/papers_ECCV/papers/123480562.pdf)
  analyze detection errors from saved predictions and isolate error effects.
  Our ceiling/threshold accounting is a different estimand, but decomposition
  by itself is insufficient novelty relative to mature error analysis.
- [AndÃ©ol et al., arXiv:2505.24038v2, 2025, Â§IV-B](https://arxiv.org/html/2505.24038)
  calibrate detection confidence thresholds for declared losses. Their matching,
  prediction sets and risk unit differ from our one-to-one object recall.
  Their guarantees cannot be imported under arbitrary weather shift.
- [Taylor et al., arXiv:2611.04305v1, Nov 3 2026, Â§Â§III-Dâ€“F](https://arxiv.org/html/2611.04305v1)
  is especially close: weather-specific thresholds, explicit false-alarm/miss
  costs, frozen-detector score sweeps, in-sample reference bounds and a
  per-detection model using detector outputs. It reports some completed
  comparisons while marking CRC-over-lambda and further ablations as planned;
  do not treat the entire proposed program as verified. It links a repository,
  whose artifacts and licence were not audited here. A generic cost dial,
  weather threshold, or output reranker is therefore not a defensible novelty
  claim without a more specific distinction.

Potential contribution: a label-budget-aware rule that reliably selects
threshold adjustment versus candidate-changing intervention on unseen domains,
with measured decision regret and abstention when evidence is inadequate.
No such rule or novel theory exists in the present artifacts. The source check
does not establish that this narrower contribution is absent from prior work.

## Decision after independent review

I will stop investment in generic weather thresholds, frozen-detector reranking,
and larger training on the present evidence. The existing empirical results
remain useful, but they do not establish a novel method or a PhD-level
contribution. No GPU allocation follows from this decision.

Claude Opus independently reran the aggregate audit and obtained identical JSON.
Claude also checked the cited primary texts and reported that Taylor section
III-E contains completed negative or small-gain results: weather thresholds
cost 0.98-1.03 times the baseline, and the per-detection model costs 0.972 times
the context-only model. These cost ratios are not recall improvements and
cannot be compared directly with our recall-point differences. Its reported
11-18% never-detected fraction further overlaps our diagnostic motivation.
This reinforces the no-go decision, without proving that all alternatives fail.

The original proposed experiment is withdrawn. It tested a five-point gain
from reranking, whereas the proposed contribution concerned choosing between
interventions. The five-point cutoff was a discretionary investment threshold,
not an effect derived from the training contrast, prior work, or power analysis.
The proposed 200-image selection budget was not justified. Selection sample
size alone does not determine evaluation power; both label-budget adequacy and
independent evaluation precision require evidence. Existing repeatedly inspected
target candidates cannot satisfy a fresh-development gate. No fresh route or
location independence has been established; different BDD videos alone do not
establish that stronger independence.

## Remaining possibility, not an approved experiment

A decision rule choosing between threshold adjustment and candidate-changing
intervention could be worth investigating. Its novelty and feasibility remain
unverified. We do not adopt the reviewer's description of this as the only
PhD-level direction: neither exclusivity nor PhD-level value is established.

The smallest possible screen uses the saved multi-condition, multi-arm outputs
on CPU to ask whether intervention rankings vary enough for selecting an
intervention to matter. A useful hypothesis would concern selection regret:
on held-out conditions, does a locked selection rule outperform the best
fixed intervention under the same label and false-alarm budgets? Regret means
utility lost relative to the best available intervention for that condition.
The intervention menu, utility, label budgets and meaningful regret reduction
must be specified before fitting that rule. Training cost belongs in the
decision, alongside recall and false alarms.

Such a screen would remain exploratory because these test populations have
already been inspected, weather/time strata can overlap, the training arms
are novelty-confounded, and two seeds are not independent domains. It would
not establish transfer, unbiased generalization, or a night-content effect.
No screen is reported as executed in this package.

Stop this candidate direction if the intervention ranking is effectively
constant, the best fixed policy leaves little useful decision regret, or no
distinct contribution can be articulated against primary literature. A
candidate-changing pivot is subject to the same investment standard; it is
not an automatic fallback. Fresh data or inference should be considered only
after a substantial exploratory decision signal and a specific novelty case.
Any future GPU work is a separate bounded Colab allocation; there is none now.
G0 remains pending.

## Actual review and coordinator dispositions

Claude Opus reviewed commit 25d38ef8095d11f4d085403b4b2de95bc0605d61
read-only in a separately delegated review task. It reran the audit in scratch
space, reproduced the JSON exactly, and checked 48 point values, six source
selectors, 18 ceilings, monotone curves and the whole-tie selector. This does
not independently validate raw matching or bootstrap intervals.

Three blocking objections were raised:
1. Hypothesis/contribution mismatch: resolved by withdrawing the reranking
   hypothesis and retaining intervention selection only as an unverified possibility.
2. Unjustified five-point criterion and omitted closest prior evidence:
   resolved by withdrawing that criterion and recording the completed prior
   results above, without conflating cost ratios with recall gains.
3. Inadequate budget justification, unavailable fresh development candidates,
   ambiguous grouping and oracle/cross-fitting language: resolved by removing
   the infeasible gate and proposed experiment. No new data independence or
   power claim replaces it.

Minor corrections: 2.53 becomes 2.54; threshold gains are explicitly hindsight
bounds; CRC-over-lambda remains a planned component in the cited paper.
The approximately 18-19-point oracle-to-ceiling gap describes the baseline;
the seed-1 mixture gap is 19.7 points.

These dispositions are the coordinator's response to the actual review, not
a claim that Claude reviewed this revision or assented after its task ended.
The recommendation is a no-go decision record, not an approved method proposal.
My explicit GitHub approval remains necessary for merging.
