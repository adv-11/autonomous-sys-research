# Threshold-transfer investment decision

GPT Sol, 2026-11-28. Review candidate; independent Claude review has not occurred.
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

| Seed / arm | Transferred night recall / FPPI | Night oracle recall at FPPI ≤1 | Ceiling |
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

Lowering the baseline threshold buys 4.33/4.78 recall points at cap 1, with
FPPI increases of .350/.392. This exceeds the transferred-threshold mixture
gain, but spends more false alarms. Thresholding does not explain all mixture
value: at cap 1, mixture minus day continuation is still 2.04/2.53 points.
At the mixture's transferred FPPI, the day-control oracle reaches .5790/.5744,
below mixture recall .5955/.5927 by 1.65/1.83 points. Thus a scalar threshold
cannot reproduce that particular tradeoff on these samples. This residual
is small, has no newly estimated uncertainty, and remains confounded by
4,000 additional unseen images. It establishes neither a night-content effect
nor a novel intervention.

The baseline ceilings leave 18% of pedestrians unmatched even before threshold
filtering. At cap 1 another approximately 18–19 points separate oracle recall
from ceiling; unlimited-candidate headroom substantially overstates affordable
headroom. Neither component identifies a mechanism. The merged two-seed,
short-training, legacy-label evidence and image bootstrap do not establish
route generalization, seed-population precision or an architecture effect.

## Primary-source novelty assessment

GPT Sol accessed these primary full texts on 2026-11-28. This is a focused
overlap check, not a systematic proof of novelty or a reproduction of their
results. Code availability is recorded, not independently executed or licensed
for reuse in this pass.

- [Kuzucu et al., ECCV 2024, pp. 2, 12–13](https://www.ecva.net/papers/eccv_2024/papers_ECCV/papers/03148.pdf)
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
- [Andéol et al., arXiv:2505.24038v2, 2025, §IV-B](https://arxiv.org/html/2505.24038)
  calibrate detection confidence thresholds for declared losses. Their matching,
  prediction sets and risk unit differ from our one-to-one object recall.
  Their guarantees cannot be imported under arbitrary weather shift.
- [Taylor et al., arXiv:2611.04305v1, Nov 3 2026, §§III-D–F](https://arxiv.org/html/2611.04305v1)
  is especially close: weather-specific thresholds, explicit false-alarm/miss
  costs, frozen-detector score sweeps, in-sample reference bounds and a
  per-detection model using detector outputs. It reports some completed
  comparisons while marking CRC-over-cost and further ablations as planned;
  do not treat the entire proposed program as verified. It links a repository,
  whose artifacts and licence were not audited here. A generic cost dial,
  weather threshold, or output reranker is therefore not a defensible novelty
  claim without a more specific distinction.

Potential contribution: a label-budget-aware rule that reliably selects
threshold adjustment versus candidate-changing intervention on unseen domains,
with measured decision regret and abstention when evidence is inadequate.
No such rule or novel theory exists in the present artifacts. The source check
does not establish that this narrower contribution is absent from prior work.

## One falsifiable next hypothesis and gate

**H:** with at most 200 target-labelled selection images per condition, a
specified rank-changing frozen-detector rule improves object recall by at least
5 percentage points over a raw-score target-selected scalar threshold at
FPPI ≤1 on fresh, group-disjoint target evaluation, across two predeclared
conditions, without reducing clear recall by more than 1 point.

Five points means 50 additional matched pedestrians per 1,000 eligible GT at
the same false-alarm budget. It is an investment criterion intended to exceed
the current 1.6–2.5-point residual, not a user-approved safety requirement or
power calculation. A smaller gain would not justify this project's additional
method complexity. FPPI=1 and the clear tolerance need a stated downstream use
before making deployment claims.

Cheap baseline: identity scores, lowest observed target-selection boundary
with FPPI ≤1, whole ties; include source-only policy and strict monotone-map
invariance control. Use exactly the same target labels for every fitted arm.
If no feasible observed boundary exists, retain the failure. A fresh target
oracle is diagnostic only. A scalar score map with equivariant reselection
cannot improve the attainable frontier; proposing it would fail the gate.

Before any experiment: specify the actual rule and its distinction from the
closest sources above; freeze annotation and candidate policies; obtain fresh
recording groups with separate development/selection/evaluation; use group
uncertainty and estimate required group counts from development data. The
200-image budget is a proposed screening budget, not proven adequate. Current
BDD test results cannot serve as fresh validation. No additional held-out data
has been established in this pass.

**Compute gate:** no new GPU allocation now. A CPU feasibility test on existing
development candidates must show ≥5-point oracle advantage over scalar
thresholding at the same cost for the proposed rule family, using honest
cross-fitting where labels are fitted. Passing only permits a coordinator
proposal for one Colab inference allocation, with retrieved outputs, verified
resources, explicit dollar/time cap and teardown owner. Training requires a
separate case; more seeds or a longer recipe are not automatic next steps.

**Stop/pivot:** stop the method direction if no distinctive rule is specified,
honest development advantage is <5 points, fresh groups cannot be secured, or
the target-selected threshold closes the apparent gain. On fresh evaluation,
failure to meet the recall effect or FPPI/clear constraints rejects H; wide
intervals are inconclusive and do not trigger automatic compute expansion.
Preserve negative results. A candidate-changing pivot needs evidence that the
affordable frontier, rather than only the transferred threshold, is inadequate.

## Review handoff

No peer dialogue or agreement is claimed. The coordinator should launch a
separate independent Claude review of this commit, script and exact aggregate
evidence, focusing on oracle leakage, matching/selector consistency, the
minimum-effect rationale and novelty overlap. Resolve substantive objections
before any PR; my explicit GitHub approval remains necessary for merging.
