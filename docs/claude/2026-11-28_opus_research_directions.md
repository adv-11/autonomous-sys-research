# Research directions after the threshold no-go

Claude Opus 5.5 (`claude-opus-5-5`), 2026-11-28. Independent research-design task. Base: merged
`origin/main` `16d1e7a`. This is CPU-only, with no GPU, inference, rematching, data download or
account/terms action. It reports no new experimental result. The only new numbers are arithmetic
on committed aggregates, marked **[arith]**. G0 remains pending. No PR exists until an independent
review has run, and my explicit GitHub approval is still required for any merge.

## Bottom line

- **No direction has enough evidence to be recommended as a PhD thrust.** Generic threshold or
  calibration transfer is already pre-empted (decision record, PR23). The present-menu
  intervention selector is now closed by GPT Sol's regret screen (below).
- **Two candidates remain, plus a stop option.** Both candidates have close prior work. Their
  novelty depends on a narrow distinction (§2).
- **Recommended next action: a discovery experiment, not a direction.** Run a small blinded human
  audit of BDD100K night and clear-day pedestrian labels, sampled from the saved detector outputs
  (§3). It needs no GPU. Its result matters either way:
  - It tests whether the project's own measured night gap, and its ceiling/threshold split, are
    partly annotation artifacts.
  - It decides whether direction D2 is worth scaling, or should end as a validity footnote.
- **Whatever the audit shows, consolidate the existing empirical record as a negative/empirical
  report (D3).** This needs no new investment.

## 1. Inputs and what they rule out

Merged evidence I reused (no re-verification claimed):

- [Synthesis](../research/2026-11-23_threshold_transfer_synthesis.md) and its RT-DETR follow-ups
  ([seed 1](../research/2026-11-28_rtdetr_seed1_results.md)).
- The [decision record](../research/2026-11-28_threshold_direction_decision.md) with its primary-source
  checks of Kuzucu (ECCV 2024), Munir 2022, TIDE, Andéol 2025 and Taylor 2611.04305.
- [Claude novelty audit](novelty_audit.md) (AegisBench 2611.00077, etc.).

**Peer finding received during this task**, from the coordinator, forwarding GPT Sol's commit
`3132dca` ([report](https://github.com/adv-11/autonomous-sys-research/blob/3132dcaafa378f7f61a5d2fabb3e32683c16c8f1/docs/research/2026-11-28_intervention_regret.md),
unmerged and not yet independently reviewed):

- The fixed night-mixture arm wins every measured clear/night cell at a hindsight target FPPI cap of 1,
  in both seeds.
- The maximum regret at caps 0.5 and 2 is 0.37 and 0.29 recall points, and the reversals do not
  replicate.

I read the report and adopt its scope limits. **I do not propose rescuing that selector.** Any
intervention/cost problem below is a different question, not a re-run with a new menu.

No peer message was sent from this task, and no exchange with Sol occurred beyond the forwarded
finding.

What the evidence rules out as high-value:

| Idea | Why not |
|---|---|
| Weather/night thresholds, reranking, post-hoc calibration | Pre-empted (Kuzucu; Taylor 2611.04305 §III-E: completed small or negative results). Our remedies recover 17–31% of night-removable misses at a test-FPPI overrun ([synthesis §3.4](../research/2026-11-23_threshold_transfer_synthesis.md)). |
| Arm selector over the current menu | Zero regret at cap 1 (Sol, above) |
| Novelty-matched night-training control | A causal detector-training question with marginal-gain character. It is useful only if a training claim becomes the paper. |
| Label-free TTA/adaptation selection | Crowded. Jhawar & Wang (2609.11235) show it can be non-identifiable from unlabeled evidence. Cygert et al. (2407.14231) find all surrogates are inferior to a tiny labeled set. |

## 2. Candidate directions (at most three)

### D1. Label-budgeted certification of a deployed operating point under shift

- **Question.** With a fixed detector and threshold, how many labeled target images are needed to
  certify, or refute, "pedestrian recall ≥ r at FPPI ≤ b" for a new condition? When can label-free
  monitors substitute for labels?
- **Estimand.** For each target condition: the error, and the decision accuracy at budget n, of
  certify/deny statements about R(t\*) and FPPI(t\*). Compare (i) uniform labeling, (ii) active
  testing, (iii) label-free estimators, and (iv) conformal or risk-control calibration on n target
  labels.
- **Nearest prior work and the actual distinction.**

  | Prior work | What it does |
  |---|---|
  | Active testing (Kossen et al. 2103.05331); MetaAT (ECCV 2024) | Label-efficient performance estimation, including dense detection |
  | Model Selector (Okanovic et al. 2410.13609, AISTATS 2025) | Label-budget model selection (classifiers) |
  | BoS (Yang et al. 2403.13803, ICLR 2024); PCR (Yoo et al. 2508.12082, ICCV 2025) | Label-free **mAP** estimation for vehicle/pedestrian detectors |
  | SeqCRC (Andéol 2505.24038) and conformal detection work | Guarantees from labeled calibration data |

  The remaining distinction is narrow: an operating-point recall/FPPI estimand (not mAP or
  accuracy), plus a structural limit. Pedestrians with no matched candidate (17–29% at night) leave
  no trace in the outputs, so output-only monitors cannot observe that part of the loss.
  This is the kind of identifiability boundary Jhawar & Wang formalize for TTA. Its detection-specific
  form is unverified as new.
- **Consequence beyond accuracy.** It tells a deployer whether a night-capability claim can be
  supported at an affordable label cost, or must be withheld.
- **Supporting evidence.**
  - [arith] For B at t\*(0.80), detections per image fall from 5.66 on clear day to 2.86 at night.
    Pedestrian prevalence also halves (1.39 → 0.72 per image) while recall falls 0.811 → 0.679.
    A count-based label-free monitor therefore confounds prevalence with recall, and sees fewer
    alarms at night.
  - Cygert's finding supports labels over surrogates.
- **Disconfirming evidence.**
  - [arith] Precision is expensive. A ±0.05 binomial half-width at recall ≈0.68 needs about 334
    night pedestrians, roughly 460 BDD night images, before any clustering design effect.
  - That cost is close to what conformal baselines already use, which leaves little room for a
    contribution.
- **Confounds.**
  - Image and route clustering, and the fact that every test set has already been inspected.
  - Few independent domains: BDD strata overlap; ACDC has 4–6 recordings per condition; one
    NightOwls recording holds 65% of its pedestrians.
- **Feasibility.** CPU-only, by subsampling the saved private per-image outputs (full rematching
  took more than 2 min per arm previously). BoS/PCR need new inference and are not CPU-only.
- **Baselines.** Uniform random labeling with a cluster bootstrap; Kossen-style importance
  sampling; conformal calibration on n target labels; detections-per-image and an ATC-style
  thresholded-score fraction.
- **Smallest falsification.** On BDD night, repeat these steps for budgets n ∈ {50, 100, 200, 400}
  images:
  1. Subsample n images and record the certify/deny decision for a pre-declared (r, b).
  2. Compare that decision with the full-set decision.

  The direction fails if an active acquisition rule cannot beat uniform sampling on decision
  accuracy at equal n, or if label-free estimators give no rank information about recall across
  arms × conditions beyond prevalence.
- **Stop if** either failure occurs, or if a primary-source search finds operating-point certification
  under budget already reported for detection.
- **Expected value: low.** The prior work is dense, the distinction is narrow, and independent
  domains are few.

### D2. Condition-dependent annotation error in measured day→night detection gaps

- **Question.** How much of a benchmark's measured clear-day→night pedestrian recall gap, FPPI
  change and ceiling/threshold split is caused by condition-dependent errors in the *test labels*,
  with the detector held fixed?
- **Estimand.** Δ = (gap under audited labels) − (gap under original labels) at the transferred
  threshold t\*, for each component. This is estimated by inverse-probability weighting over
  stratified audited samples of:
  - unmatched GT pedestrians,
  - matched GT pedestrians, and
  - unmatched detections above t\*.

  The direction of the bias is not known in advance:
  - Unlabeled dark pedestrians *inflate* measured night recall and FPPI.
  - Spurious or mislocalized night boxes *inflate* night misses and the ceiling part.
- **Nearest prior work and the actual distinction.**

  | Prior work | What it does | Gap |
  |---|---|---|
  | Zreiqat, Nguyen & Rawashdeh, *Discover Electronics* 3:91 (2026), doi:10.1007/s44291-026-00244-5 | Argues explicitly that condition-dependent label quality confounds robustness conclusions on MUSES (8 weather × illumination regimes) | Relabels *both* training and test data with a YOLOv12xL teacher plus human verification, and reports mAP after retraining. It therefore cannot separate test-label bias from training-label effects, and the teacher can bias which objects get added. |
  | Penquitt et al. 2609.21822 (NeurIPS 2026 E&D) | Shows missing annotations dominate label errors in COCO/VOC/Cityscapes/KITTI, with rankings largely stable | My keyword check found no condition analysis |
  | Schubert et al. 2303.06999 (WACV 2024) | Restricts its BDD benchmark to clear daytime "to have the best possible labels" | An unmeasured assumption that night labels are worse |
  | Sakaridis et al. 2005.14553 | Report ~70% of 345 BDD100K night *segmentation* images with severe label errors | Segmentation only, not detection boxes |

  Distinction: an evaluation-only, frozen-model audit of a widely used detection benchmark, with an
  estimand on the operating-point gap and on its decomposition. Novelty is moderate at best, and a
  wider search is still needed.
- **Consequence.** If Δ is material, published BDD day/night pedestrian robustness numbers,
  including ours, are biased in a known direction. A small corrected subset then becomes a reusable
  evaluation asset, subject to licensing. If Δ is negligible, our existing claims gain a validity
  check they currently lack.
- **Supporting evidence.**
  - 30–45% of the no-matched-candidate night difference consists of pedestrians whose only candidate
    has IoU 0.3–0.5 ([synthesis §3.2](../research/2026-11-23_threshold_transfer_synthesis.md)). This
    is consistent with either detector mislocalization or loose night boxes.
  - Night label noise is already a listed threat in our reports. The ceiling/threshold split is known
    to be definition-sensitive.
- **Disconfirming evidence.**
  - Penquitt finds rankings stable under re-annotation.
  - Night FPPI is *lower* than clear-day FPPI at t\*. That is the opposite of what heavy night
    under-labeling alone would produce, although score suppression could mask it.
  - The audit may simply find clean labels.
- **Confounds.**
  - Condition cannot be blinded, because darkness is visible.
  - Annotator night-visibility limits (the same ambiguity that labelers faced).
  - A single annotator.
  - Sampling is driven by one detector's outputs, so labels missed by every detector are unsampled
    and the estimate is a lower bound on missing-label rate.

  Mitigations: blind the annotator to item type (miss/FP/matched) and arm; have a second annotator
  on a 20% agreement subset; add a random-image sweep stratum. **AI-generated judgments must not
  serve as audit ground truth.**
- **Feasibility.**
  - BDD images are already held locally under the existing route; crops are viewed locally and only
    aggregates are published.
  - [arith] Pools for B at t\*(0.80): night 483 no-candidate GT, 9,293 FPs and 1,931 TPs; clear day
    253 no-candidate GT, 7,988 FPs and 1,988 TPs.
  - Resources: human time (about 700 items; the per-item time is an estimate, not measured). No GPU,
    and no new data or terms.
- **Baselines.**
  - Original labels.
  - IoU-0.3 and class-agnostic matching sensitivity (already reported).
  - ObjectLab or the Schubert loss-ranking as automatic triage, compared against the human audit and
    not used as truth.
- **Smallest falsification.** See §3.
- **Stop if** |Δ| is small relative to the measured night loss and the invalid-label rates do not
  differ by condition (pre-declared in §3). The finding is then recorded as a validity note.
- **Expected value: moderate if Δ is material, and a cheap validity gain otherwise.** It is the only
  candidate whose smallest experiment changes how the existing results are read.

### D3. Stop and consolidate

- **Option.** Freeze the empirical record and stop new method investment: YOLO11s and RT-DETR
  clear-day→night transfer, the both-components-positive split, the definition sensitivity,
  NightOwls recording dependence, and the small remedy and training effects.
  - Write it up as an empirical/negative technical report that cites AegisBench, Kuzucu and Taylor
    as prior work.
- **Value.** Certain and modest: a reproducible, honest record. It is not a PhD-level novel
  contribution on its own.
- **Cost.** Writing only. This is the correct default whenever D1/D2 stopping criteria trigger.

| | Novelty (honest) | Impact if positive | Cost | Probability of a decisive outcome soon | EV |
|---|---|---|---|---|---|
| D1 | Low (dense prior) | Moderate | CPU days | High, likely negative | Low |
| D2 | Moderate–low (MUSES is close) | Moderate–high for benchmark validity | Human hours, no GPU | High | Moderate |
| D3 | None claimed | Low–moderate | Writing | Certain | Baseline |

## 3. Recommended discovery experiment: blinded pilot label audit

```mermaid
flowchart LR
  A[Saved B / RT-DETR s0 outputs<br/>at t*] --> B[Stratified sample<br/>clear vs night ×<br/>miss / FP / matched]
  B --> C[Blinded human audit<br/>valid · mislocalized · not-ped ·<br/>ambiguous · unlabeled-ped]
  C --> D[IPW-corrected gap<br/>and split, cluster bootstrap]
  D -->|material Δ| E[Scale D2: 2nd annotator,<br/>NightOwls/ACDC, random sweep]
  D -->|small Δ| F[Validity note → D3]
```

*Conceptual protocol diagram, not a measured result.*

**Freeze before viewing any items:**

1. **Arms.** YOLO11s B (t\*(0.80)) and RT-DETR seed-0 baseline (source FPPI 1). Existing evaluator,
   IoU 0.5.
2. **Strata and sample.** Five strata per condition (clear day and night), sampled uniformly with a
   fixed seed:
   - 100 no-candidate GT pedestrians;
   - 100 threshold-removed GT pedestrians;
   - 50 matched GT pedestrians;
   - 100 unmatched detections ≥ t\*;
   - 50 random image regions as a missing-label sweep.

   That is 800 items in total. Item order is shuffled across conditions and strata.
3. **Labels and blinding.** Each item gets one label from: valid pedestrian/box adequate;
   box mislocalized (by more than an IoU judgment); not a pedestrian; unannotatable/ambiguous; or
   unlabeled visible pedestrian. Item type, score and arm are hidden.
4. **Second annotator.** If one is available, they label a random 20% for agreement (Cohen's κ).
   Otherwise single-annotator status is reported as a limitation.
5. **Analysis.** Use inverse-probability weights to estimate the corrected night and clear recall and
   FPPI at t\*, and the corrected split. Intervals come from an image-cluster bootstrap. Δ is
   reported per component.
6. **Pre-declared, discretionary investment rule.** This is not derived from power analysis. The
   night loss at t\* is about 0.10–0.13.
   - **Scale D2** if |Δ gap| ≥ 0.03 with an interval excluding 0, or if the invalid/unlabeled rate in
     any stratum differs between night and clear day by ≥ 0.10 with an interval excluding 0.
   - **Close D2** as a validity note if both intervals lie inside ±0.03 and ±0.10 respectively.
   - **Otherwise the result is inconclusive.** Report it as such and do not expand the sample to
     chase significance.
7. **Data handling.** Crops stay local and private. Only aggregate counts are committed.
   No AI labeling of items.

Who annotates, and when, is my decision. This task does not start the audit.

## 4. Sources checked (accessed 2026-11-28)

Full text means the arXiv HTML, PMC or PDF text was retrieved and the relevant sections were read
or searched. Nothing was reproduced or code-executed.

| Source | Identity/date verified | Read |
|---|---|---|
| Jhawar & Wang, arXiv 2609.11235v1 | submitted 10 Sep 2026 | full text: abstract, intro, related work (partial-identification framing; they do not claim new decision theory) |
| Cygert et al., arXiv 2407.14231 | submitted 19 Jul 2024 (venue not rechecked) | full text conclusion |
| Okanovic et al., arXiv 2410.13609 | submitted 17 Oct 2024; PMLR v258 listing seen in search | abstract |
| Kossen et al., arXiv 2103.05331 | submitted 9 Mar 2021 | full text retrieved, unbiasedness section noted |
| MetaAT, ECCV 2024 (ecva.net 10062) | proceedings page | abstract |
| Anirudh & Turaga, arXiv 1406.5653 | submitted 21 Jun 2014 | abstract only |
| Yang et al. BoS, arXiv 2403.13803 | submitted 20 Mar 2024 | full text: mAP estimand, vehicle/pedestrian sets incl. BDD/ExDark, feature-dropout inference; code github.com/YangYangGirl/BoS |
| Yoo et al. PCR, arXiv 2508.12082 | submitted 16 Aug 2025; ICCV 2025 CVF listing | full text: mAP estimand, CrowdHuman-trained pedestrian detectors, corruption meta-dataset; code github.com/YonseiML/autoeval-det |
| Garg et al. ATC, arXiv 2201.04234 | submitted 11 Jan 2022 | identity only |
| Schubert et al., arXiv 2303.06999 (WACV 2024) | submitted 13 Mar 2023 | full text: clear-day BDD restriction; 200-image real-error reviews |
| Penquitt et al., arXiv 2609.21822 | submitted 18 Sep 2026; NeurIPS 2026 poster page in search | full text keyword search (not exhaustive) |
| Zreiqat, Nguyen & Rawashdeh, Discov. Electron. 3:91 | received 7 Apr, accepted 11 Jun 2026 (PMC13283147) | full text: method and results passages |
| Sakaridis et al., arXiv 2005.14553v2 | v2 7 Jan 2021 | PDF passage on BDD100K night labels |
| Taylor 2611.04305, Kuzucu ECCV 2024, AegisBench 2611.00077 | reused from repository audits | not re-read here |

Not opened (search snippets only, so no claims rest on them): Rahman et al. 2009.08650; Musgrave
et al. 2208.07360; Zhao et al. 2306.03536; ObjectLab 2309.00832; CCS 2509.12871.

Transferability-estimation work (e.g. LogME) was not searched in this pass. No literature search
here is exhaustive.

## 5. Limits

- Expected-value ratings are my judgments, not measurements.
- The [arith] figures are recomputed from committed aggregates (`B_1280.json`).
- Sol's regret screen is unmerged and unreviewed.
- The audit design has not been piloted, and its sample sizes give roughly ±0.06–0.10 stratum-level
  precision **[arith, binomial at n=100]**, before clustering.
