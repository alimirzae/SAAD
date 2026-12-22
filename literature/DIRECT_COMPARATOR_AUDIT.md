# Direct-comparator closure queue — 2026-12-07
Pinned evidence: 0c6fa05a22097f12f6865601e983ace509ae8dd0. This is a literature-based protocol checklist, not a declaration of full-text completion, a new experimental result, or a P02 gate pass. Fifteen comparator families selected for the present problem; the registry includes additional direct and adjacent records. Review current notes, then reconcile final versions and primary sources; replace a selected record only with documented rationale. Code, checkpoint, split, license, selection provenance and exact reported metric should be verified before closing each row. Historical dataset use is independent research, not a DCASE2026-compliant training claim.

| ID / family | Evidence already registered | Remaining decision-relevant audit |
|---|---|---|
| P002 AST-PB | EV003–006, EV079; frozen patch memory and low-shot | Exact K and sampling across domains, labeled development tuning, repository revision and reproducibility |
| P004 LDN | EV016–017, EV080–081; density scaling | Exact code/checkpoints, leave-one-out reference size, hyperparameter provenance |
| P007 dynamic BEATs | EV018–019, EV082 | Normal/attribute split and counts, training budget, exact backend, matched comparisons |
| P012 NA-BEATs | EV027–028, EV083–084 | Near/far channel provenance, paired conditions, external allowed-source checks, checkpoint and single vs ensemble |
| P016 GenRep | EV035–037, EV085–086 | Fixed vs evaluation-best layers, code/checkpoint, strict K vs separate low-shot experiment |
| P032 scorer comparison | EV062–063 | Preprint version, exact proxy source and label access, fixed-backend controls, reference sizes |
| P033 calibration | EV064–065 | Development-label veto, independent held-out calibration and evaluation, implementation and K=1 limitations |
| P034 MIMII-Agent | EV066 | Exact transformation/normal count, generator data provenance and matching of synthetic vs real test conditions |
| P038 BEAM | EV072–074 | Fixed encoder vs fine-tuned variants, band choices/tuning and reference counts |
| P039 pooling | EV075–076 | Reconcile manuscript revisions, verify labeled tuning, compare aggregation metrics on identical split |
| P042 proxy-task audit | EV089–091 | Pin expanded revision and distinguish labeled probes, oracle and genuinely normal-only selection |
| P054 FS-TWFR-GMM | EV115–117 | Confirm 2024 vs P013 2026 separate versions, reference real anomaly access and synthetic tuning budget |
| P055 CSML | EV118–120 | Retrieve supplement; independent recording count K, support/test split, training vs deployment update and baseline comparability |
| P057 VarMin | EV124–126 | Separate TrainAll from transductive TestAll; verify normalization and failure cases with pinned code |
| P060 CED | EV133–135 | Verify fixed/truncated neighbor and tuning provenance; support K distinct from neighbor count; no K=1 result |

P008/P013/P044/P045/P051 remain important unresolved direct papers, not omitted evidence or substituted by related work. Recheck if accessible. P061/P062 are direct corroborating alternatives, not a reason to expand count. Review quality requires closure of material uncertainties, not arbitrary 15 flags. Quartile claims require journal identity, year and category. Independent review still pending.

## Preliminary public gap comparison (not accepted novelty)
| Candidate | Supporting evidence and closest contrary results | Feasibility and falsification boundary |
|---|---|---|
| A: preserve anomaly discrimination under admissible acoustic shift with strict K healthy recordings | P007/EV082 healthy harmonic loss; P012/EV083 machine regression; P057/EV126 isolated-reference score suppression; P056/EV122 auxiliary recording budget; P061/EV136–137 existing metadata-supervised disentanglement | High scientific importance; compare raw frozen representation and existing nuisance correction on independent machines under known benign perturbations; assess target pAUC, FPR and per-machine regressions. Reject improvement claim if robustness gains erase real-fault ranking or require unavailable auxiliary recordings. No identifiability guarantee from normals alone. |
| B: support-only selection of fixed encoder layers or scoring rules | P016/EV085 best-layer concern; P032/EV062–063 proxy failure; P039/EV075 labeled tuning; P042/EV089–091 weak proxy correlation; P057/P060 existing adaptive score/density rules | Lower implementation cost; compare fixed global candidate and independent labeled-development diagnostic; selection regret vs labeled oracle reported only after evaluation, no test fitting. Reject if selection cannot beat fixed candidate consistently, or improvement depends on extra recording or label access. |
| C: physically constrained proxy usefulness for actual detector ranking | P035/EV067–068 vibration simulation; P034/EV066 synthetic relative evaluation; P046/EV099–100 industrial rank mismatch; P054/EV115–117 mixed AUC/pAUC; P058/EV127–129 external proxy prior art | Higher validity risk; separate X track; compare physically plausible proxies vs matched random/generic perturbations using existing independently held-out real fault labels only for evaluation. Reject if proxy rankings fail to transfer, or microphone transfer and data-license assumptions cannot be met. No new custom dataset. |

Preliminary recommendation for *pilot priority*, not final thesis choice: B can be evaluated cheaply with frozen baselines; A is the larger scientific question; C is conditional on validity and existing public data. A, B and C are alternatives, not required modules. Keep unpublished algorithm details outside this public repository. No final scoring or approval until direct comparator protocol checks and human review.

## Batch L — protocol-level audit update (2026-12-07)
Pinned d336ee67a3d669f57f1e5ddb9649fd5259d63c4b; preserve K supplement and existing 15-family queue. No new paper count. Primary PDF pp3385–3387 (P002) and index5 (P004) inspected visually; P038/P055 HTML inspected; P006 official page rechecked. P040 preprint and P057 official PDF abstract/method revisited without new result extraction. 
| Comparator | Resolved in this pass | Still open |
|---|---|---|
| P002 AST-PB | EV141–142: labeled MIMII validation, fixed 11 layers/.05 patch quantile, per-domain low-shot target HMean AUC 57.1/57.3/58.0 and ideal HT 67.7 on Eval; HT not independent N | exact sampling/ID provenance, checkpoint/code pin |
| P004 LDN | EV145: reference neighborhood excludes self and constants precomputed; K neighbor count not acquisition budget | code/checkpoint and hyperparameter provenance |
| P038 BEAM | EV143: frozen vs FT distinction; FT layer selection sec-dev, LDN neighborhood size 1 | band parameter tuning and code |
| P055 CSML | EV144: three train IDs, held-out fourth ID, healthy support and remaining query set; frozen mean | exact N' and independent segments, tau, supplement download failed |
| P006 benchmark (not counted among 15) | EV146: 990+10 and near/far official protocol and resources | data/checkpoint manifest and actual runs |
| P032/P033/P039/P054/P008 | retrieval of specified version/primary link failed on this pass; prior evidence retained with status | obtain original and verify numerical protocol; no new result claims |
The other queue rows retain their prior evidence and open checks. No demonstrated strict total-K match across all SAAD constraints established; P002 matches the low-shot inference regime but uses fault-labeled development tuning, P055 exact support count uncertain. This is not a proof of absence. Do not close P01.2 automatically.

Structural audit of pre-append registry, evidence and method CSVs (row widths, unique IDs, paper foreign keys): PASS. New six evidence IDs and paper links checked. Not CI or experimental validation.


## Batch M — DACo implementation audit (2026-12-07)
P033: author repository https://github.com/polestvr/daco-experiments ; README reports DCASE2025 eval official score 61.05 with label-free criterion + development viability veto, versus 55.83 dev-best; author cautions transfer concentrated in 2025. Source src/daco/criteria.py blob 4aad1d62814c5e141ae67dabed7e2f9fce78c3b6 read directly: repeated half-domain holdout, ten splits default, KS distance between held-out calibrated normal score distributions, training-domain labels needed; oracle assignment explicitly forbidden. With one recording in a domain, floor(n/2)=0 and that domain has no held-out score. Thus this criterion as written does not cover strict total K=1. PREREGISTRATION.md dated July 3 specifies bottom-decile development official-score veto and frozen BEATs config; audio and leaderboard already public at freeze per author, per-clip ground truth not yet released then. No claim about present-day ground-truth availability or independent reproduction. Author reports MIT code and checkpoint manifests; license and hashes not independently checked. Original versioned arXiv HTML P032/P033 unavailable; P032 abstract reports fusion 63.3 target HMean AUC vs 64.4 oracle, not same metric as P033 official score. P042 version reconciliation exists at 019894635b16632c5b546d0deeb2179060b67fd8; see P042_VERSION_RECONCILIATION.md. Generic selection/calibration alone is prior art. Distinguish normal-score balance from fault discrimination, development label access and strict acquisition budget. No new paper count, experimental result, gate promotion or final architecture. Next verify actual released DACo config selection script and checkpoint provenance, then remaining comparator queue. Public prior art only.

## 2026-12-11 — supplied final PDFs
P008 now available: correct authors Yu et al.; see notes/P008.md for Dev layer/fusion tuning, historical greedy selection bias, 384-component source whitening and strict K rank limitation. P013 now final DOI and full method verified: see notes/P013.md; reference faults train generator, synthetic faults tune detectors, 1000 normal clips/new type. P018 added full note: latent prediction alone weak, known-ID classifier drives scoring, 2020 protocol. P014 full survey taxonomy and author future challenges reviewed. All four existing IDs retained, not new sources. Remaining code/checkpoint, independent tuning, Q audits and other comparator checks keep P01.2 open. No experiment.

## 2026-12-16 — manual stages 01–02
See [source audit](overnight-2026-12-17/01-source-audit.md) and [strict low-shot audit](overnight-2026-12-17/02-strict-low-shot.md). P064/P065 prior art added; P066/P067/P068 adjacent and P069 candidate. P002 true 1/5/10 inference, but historical fault-labeled MIMII hyperparameter tuning, domain-specific reporting and session provenance caveats. P055 main text registered; supplementary retry failed. P041/P064/P065 rich same-machine source vs sparse target; P025 fault-assisted. No broad one/few-shot novelty. Original 15-family audit remains open; no stage promotion.

## 2026-12-16 — stage03
P070 and P071 add decision-relevant direct counterexamples to broad nuisance-preservation/physical disentanglement novelty; P072 benchmark, P073–075 abstract-level. Keep original 15-family queue; no count-driven closure. See overnight-2026-12-17/03-domain-nuisance-preservation.md. P01.2 remains open.

## 2026-12-17 — stage04
P032/P033 primary retrieved bodies rechecked, EV173–175; cross-year/45 vs 51 grid and fixed baseline distinction, proxy saturation, labeled veto and K1 limitation. Six adjacent methodological precedents P076–081; no direct count inflation. See overnight-2026-12-17/04-normal-only-selection-proxy-validity.md. No gate promotion.

## 2026-12-17 — stage05
P088 indexed Table6 direct frozen-threshold comparator, full page blocked; P089 secondary abstract. P006 official evaluation rechecked. P082–087 adjacent prior art; no broad calibration novelty. Report 05-calibration-uncertainty.md. Existing queue remains open; no stage promotion.

## 2026-12-16 — stage06
Input 751773cd8f43c4c8034361a53e1dd0995d939300; P090–095, EV187–192, S051; report 06-semantic-foundation-deployment.md. IMPACT/FISHER and Glitza direct use constrain industrial foundation novelty; P093/P094 supervised; P095 adaptive layer prior art. Four abstract-only, FISHER HTML failed; limited citation chain, temporal full text incomplete. No experiment, architecture or gate promotion. Next 07.

## 2026-12-17 — stage07
Report 07-adversarial-gap-audit.md in literature/overnight-2026-12-17/. Reconciled prior uncommitted stage07, P041 duplicate confirmed, P055 SJR 2025 Q1 seven categories verified, original 15-family queue retained. No new paper count, supplement or full comparator closure; P01.2 open. Next 08 Persian synthesis.

## R018 · 2026-12-22
[رقبای نوع ندیده و مسیر استنادی](notes/2026-12-22-cross-type-audit.md) · EV199–209. کنترل‌های اصلی MLFE، ANP، covariance و DANN مبدأ هستند.
