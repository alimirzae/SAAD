# شکاف‌های نامزد — نه اثبات‌شده
| ID | شکاف | منابع برای بررسی | آزمایش تعیین‌کننده | وضعیت |
|---|---|---|---|---|
| G01 | مفهوم انحراف عملکرد فراتر از هویت ماشین | P002,P003,P005,P006,P009,P010 | E01 vs E04؛ prompt correct/shuffled/generic/unrelated | open |
| G02 | سلامت وابسته به زمینه با K سالم | P001,P002,P005,P011 | ثابت/metadata/support-only | open |
| G03 | حفظ شواهد ناهنجاری در انطباق دامنه | P001,P003,P007,P008 | frozen vs adapter؛ noisy/clean و آزمون مستقل | open |
| G04 | کالیبراسیون صوت و متن با K=1 | P004,P008 | cross-fit vs raw fusion و چگالی محلی | open |

H01: متن فراتر از baseline صوتی همان فضای embedding مفید است؛ کنترل منفی و اندازه اثر لازم؛ عدم شواهد مثبت رد قطعی نیست.
H02: انطباق محدود با حفظ دانش نسبت به frozen بهتر است؛ مشروط به H01 یا دلیل مستقل.
H03: descriptorهای support-only در متن نسبت به ویژگی عددی مستقیم اطلاعات مکمل دارند.

امتیازدهی پیشنهادی: تازگی 25، عمق 25، کاربرد 15، داده 15، اثبات 10، انتشار 10؛ هرکدام 1–5 با شاهد. تازگی و امکان داده gate هستند؛ فعلاً امتیاز تخصیص نیافته.

## بازنگری P01.1
- G01 باز: EV003 (حذف زبان) و EV010 (supervision کمکی تصویری)؛ بررسی H01 با frozen same-space و patch baseline. عدم شواهد از 5 منبع اثبات novelty نیست.
- G02 باز: EV003–006 تفاوت حساسیت دستگاه/دامنه؛ metadata/test ممنوع و support-only. نیاز ممیزی prompt-learning رقبا.
- G03 باز: EV001–002, EV007–009؛ صرف LoRA/invariance رد به‌عنوان ادعای جدید. حفظ اطلاعات ناهنجاری زیر تغییر مجاز باید آزموده شود.
- G04 باز: EV002 و EV014؛ نرمال‌سازی عمومی جدید نیست. نیاز روش کالیبراسیون کم‌نمونه مستقل و کنترل raw fusion.

## P01.2 batch A — provisional
G01/G02 open: EV022–026 narrow to incremental decision value of text under strict normal-only K and context. G03 open: EV018–021/027–028 same-channel controls. G04 open: EV016–017 independent development calibration at K=1. Synthetic validation precedent EV029. See literature/NOVELTY_MATRIX.md; external reviewers can challenge claims in reviews/ without overwriting register. No final novelty decision.

## P01.2 batch C
G01/H01: EV040 is explicit adjacent counterevidence; require lambda=0 and report negative machine-wise effects. G02: EV044–046 narrows novelty beyond prompt selection or acoustic wording. G03: EV041–043 narrows novelty beyond text-derived noise directions; test anomaly preservation. G04: fixed offset per machine/section cannot improve within-section AUROC; evaluate ranking and independent threshold calibration separately. EV047 is a direct explanation competitor, not evidence for detection gain. All hypotheses open.

## Batch D
G01/G02: EV049/051/056 show generation, metadata explanation and labeled classification precedents; direct same-space audio-text detection under strict normal-only still open, not proven novel. G03/G04: EV054–055 separate fault-supervised adaptation and low-FPR ranking from independent threshold. No new final gap accepted.

## Batch E (candidate questions only)
G01/G02 remain open; no architectural mandate. G04 strengthened by EV062–066 and EV069; separate ranking, selection, and threshold. G03 related to EV067–071, but physical simulation and order analysis prior art; no proof of airborne strict-K novelty. T1–T5 in literature/PROBLEM_TRACKS.md are literature tracks, not five modules. Gap ranking after broader conclusion audit.

## Batch F
T1/G04: normal-only selection of pooling/backend and independent K=1 calibration remain candidate questions. T3/G03: distinguish physical regularity from useful fault discrimination; EV077 shows label-dependent frequency importance and EV078 irregular-valve counterexample. EV074 formalizes why minimizing healthy-score variance alone is insufficient. Support sampling from an extra pool is a different acquisition protocol (EV079). No gap promoted.

## Batch G
G04/T1: independent support-only selection of model layer and backend is a narrower candidate, supported by EV075/080/085; compare fixed selection, independently tuned development and explicitly labeled oracle diagnostic. Search normal-only selection counterexamples before novelty claim. G03/T3/T4: EV082/083 establish legitimate harmonic changes and machine-wise regressions, not mechanism of harm. G02: EV087–088 single prototype failure; adaptive prototype literature to audit. No gap accepted.

## Batch H
G04/T1: EV089–091 directly challenge normal-only surrogate ranking; do not identify detector utility from normal compactness alone. Any candidate criterion needs independent machine-level tests, compare fixed global selection and label-aware oracle (diagnostic only), and quantify regret relative to best candidate. P044/P045 prior art requires full-text audit; neither adaptive prototypes nor automatic feature selection alone defensible. G03/T4: EV092–093 separates target-machine fault from interference fault and ranking collapse from threshold miscalibration; scope not expanded to localization. G01: EV097–098 reinforce that semantic interpretability is not evidence of improved discrimination. All gaps open.

## Batch I
G04/T1: partition candidate selectors by information access: clean-support-only, synthetic validation (X), historical labeled meta-training (V/X as appropriate), and unlabeled test-batch/transductive (separate nonofficial protocol). EV099–104 and EV107–108 rule out broad novelty claims for automatic model selection, synthetic-validation selection, and error-rate-aware selection. Strict K support-only is a narrower candidate, not established novelty. FDR is not FPR. G03/T2: EV100 adds adjacent negative evidence for synthetic proxy model rankings on fine-grained industrial defects; EV109 gives direct prior art requiring full text before any novelty claim. G03/T3: EV105–106 require matched augmentation controls, and seen-ID DCASE2020 must not be treated as first-shot. Candidate gap evaluation should test whether a selector predicts downstream ranking beyond fixed global model, not just normal stability. No architecture chosen.

## Batch J
G03/T3/T4: EV113–114 rule out broad novelty claim for invariant/specific branch disentanglement; actual fault preservation remains unproven. EV121–123 narrow noise-covariance removal/distillation claims and motivate low-auxiliary-budget evaluation. G02/T1: EV110/118–120 establish adaptive subcenters and frozen support-derived prototypes; distinguish meta-training across historical machines from strict deployment access, and verify exact number of independent recordings. G04/T2: EV115–117 direct synthetic validation of pooling already exists, with real reference anomaly training; AUC and pAUC can move in opposite directions. P013 2026 and P044 original primary papers still inaccessible; related P054 and P052 are not substitutes. Candidate mechanisms must beat these controls under matched information budgets, with separate AUC/pAUC and machine-level negative transfer. No gap accepted yet.

## Batch K
G03/G04: EV126 is direct evidence of anomaly suppression during density adjustment, not just an inferred risk. EV124–125 rule out broad novelty claims for normal-only variance-based adaptive score scaling. EV127–129 show selection of near-normal external examples and iteration can help or harm; availability, source labels and budget differ from strict N. EV130–132 establish prior combination of domain-adversarial learning and synthetic outliers; do not attribute unified-model decline causally to invariance. Compare three candidate questions at P02 after direct comparator audit: (A) preserve anomaly sensitivity under allowable shifts with only K healthy recordings; (B) select frozen layer/scorer from clean support with independent regret and FPR/ranking evaluation; (C) assess physically constrained proxy usefulness for actual detector ranking, not realism alone. These are public literature-derived questions, not a proposed unpublished algorithm. All open; avoid claiming identifiability from healthy data alone.

## Batch K supplement
G02/G04: EV133–135 narrow adaptive-reference and calibration claims; sparse fallback requires neighbors, not evidence of K=1. G03: EV136–137 metadata-supervised adversarial hierarchy is established prior art. EV138–140 distinguish shared multi-machine model from new-type adaptation. Preliminary A/B/C comparison and 15 selected comparator closure tasks in literature/DIRECT_COMPARATOR_AUDIT.md. No gap accepted or protocol gate promoted.

## Batch L
A (G03) remains the scientific question; B (G04) is the lowest-cost pilot priority, not an accepted thesis. EV141–142 provide measurable ideal-tuning headroom but no normal-only guarantee. EV143/145 distinguish neighborhood count from independent recording budget. EV144 limits quantitative CSML comparisons. EV146 preserves official vs strict-K separation. C (physics proxy) remains conditional on evidence of real-fault ranking transfer and public data. See DIRECT_COMPARATOR_AUDIT.md for actual closure status. No architecture chosen.

## 2026-12-16 — stage03
G03 (candidate A; RG02/RG05 working crosswalk): EV156–158 show machine-dependent regression after source separation and divergence of separation quality from detection. EV159–160 establish physical-parameter disentanglement precedent with metadata/abundant normals and unit confound. EV161 supports distinct operational/environmental scenarios. EV162–164 abstract-level only. No causal proof of fault attenuation from detection metrics alone; separate signal/score changes and matched-group tests. Generic invariance or denoising not novelty. Narrow question remains open under strict total K and matched information budgets; no final gap or architecture.

## 2026-12-17 — stage04
G04/T1 (B; RG03/RG08 provisional crosswalk): EV173/175 direct cross-year transfer and finite-K limit; EV165–170 general selection evidence both positive and negative. Narrow reliability question remains open; no universal impossibility or novelty. T2 (C; RG06): EV174 synthetic proxy saturation, EV171–172 conditional rank preservation under mixed validation distribution and failure for small/biased normal reference. Track X and unlabeled query selection separate from strict N. No architecture chosen.

## 2026-12-17 — stage05
G04/T1 and D (working RG04/RG07, no ID merge): EV176–182 establish known conformal/NP and conditional/transfer limits. EV183–185 direct acoustic ranking vs decision failures; EV186 official metric separation. Narrow candidate reliability with strict total K and declared reference assumptions; no universal guarantee, no final gap or architecture; binary scope retained.

## R019 · پیش‌نویس برای نقد
[سه پرونده با هشت مؤلفه](../literature/notes/2026-12-22-decision-questions.md) و [کنترل‌های هم‌بودجه](../literature/notes/2026-12-22-matched-controls.md). G04/G02 معیار تصمیم، G01/G03 سازوکار و G01/H01 ارزش معنا. شناسهٔ جدیدی برای شکاف تکراری تعریف نشد. تأیید P02 باز است.

## R025 — qualification, no new accepted gap
Acoustic evidence-grounded semantic alignment is a candidate mechanism for G01/G03/H01, not confirmed novelty. P113 shows text/audio asymmetry outside industrial ASD; P114/P117 constrain nonsemantic alternatives. Compare matched data budgets and attribute-only control; see [R025](../literature/notes/2026-12-23-semantic-comparator-synthesis.md).

## R026 — Novelty qualification
Generic concept bottleneck/decomposition, frame-level alignment and auxiliary acoustic branch with text adaptation have adjacent prior art P119–121. Physical evidence consistency under strict low-shot airborne ASD is still candidate; no final gap. Keep non-CLAP backbones, speech models and numeric-only controls.

## R027 — Candidate mechanism (not new accepted gap)
Confidence-conditioned acoustic attribute preservation with measured invariance/equivariance across backbone families, optional text grounding, is a candidate for G01/G03/H01. Generic regression, transformation consistency, feature preservation and residual fusion have precedent. Need specific adversarial audit and falsification against direct numerical descriptors, regression-only, frozen embeddings. See [R027](../literature/notes/2026-12-23-attribute-preservation-audit.md).

## R028 — provisional ranking (not accepted novelty)
G03/G01 A 80/100, G02/G04 B 78/100, G01/H01 C 62/100, strict K0 exploratory D 71/100 but feasibility gate unresolved. Scores subjective under existing weights, A/B close; prior art LOEV, equivariant tempo and speech attribute distillation constrains R027. Proposed A primary, B operational criterion, C optional, D exploratory. No new gap ID or final acceptance. [Dossier](../literature/notes/2026-12-23-stage07-adversarial-gap-decision.md).

## R029 — mechanism-level counterexamples
P122 LOEV selective invariance precedent, P123 supervised acoustic DG, P124/P125 abstract-level. Difference loss derived from pointwise labels; confidence weighting may suppress weak evidence. No accepted novelty; compare regression-only and confidence-only controls, see literature/notes/2026-12-23-stage07-mechanism-counterexamples.md.


## R030 — adversarial narrowing after 2026 direct competitors
P124/EV235 (FE-DGCAN), P126/EV236 (CBGN), P127/EV237 (Bayesian impact detection), P128/EV238 (pretrained-audio semantic pseudolabel ASD), and P073/EV239 (industrial weak-impact/noise robustness) further rule out generic claims for feature preservation, periodicity enhancement, causal source/channel disentanglement, semantic pseudolabeling, and weak-impact detection. P002 and P055 already cover few-shot support/prototype variants; P018 covers normal-only latent prediction with known machine-ID classification. Do not promote any of these broad mechanisms as the gap.

**Narrow candidate for PR03 validation (not accepted novelty):** binary airborne-microphone ASD for a previously unseen *machine type* with source-normal-only learning and exactly K=1,3,5,10 independent healthy target recordings; no target fault labels, no transductive unlabeled target batch, all target fitting/selection/calibration counted in K, single-recording inference. K=0 and source-fault-supervised transfer are separate tracks. The potential gap is the combination of information-access constraints and preserving anomaly sensitivity under nuisance shifts, not any one loss or encoder. Search for a paper satisfying all conditions; if found, reject or revise. See [R030](../literature/notes/2026-12-23-gap-search-r030.md) and [agent tasks](AGENT_TASK_BOARD.md). All G01–G04 remain open; no new G ID or final architecture.


## 2026-12-24 — SC-SAAD owner-endorsed direction, conditional audit
See [foundation audit](../literature/notes/2026-12-24-sc-saad-foundation-audit.md). Candidate: incremental value of documented physical structure as a soft prior on compositional acoustic experts in strict healthy-only unseen machine-type ASD; not novelty of CSML, MoE, DG, or compositional transfer alone. Primary falsification: real vs audio-only and matched shuffled priors, capacity/identity controls, with low-FPR ranking and fixed-threshold outcomes. Structure indistinguishable from type → restrict claim, do not assert component semantics. Preserve historical G/H IDs; new proposal labels local. No accepted novelty claim.
