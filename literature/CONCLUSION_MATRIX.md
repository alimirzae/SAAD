# Conclusion / future-work matrix — problem-first review (batch E, 2026-12-06)
Author statements are paraphrases, not direct quotes. Separate reviewer inference. First six audited recent papers for this dedicated matrix; target 20–30 close sources; not a completed systematic review. Other earlier records must be rechecked before inclusion.

| ID | Method | Result | Author limitation/future work | Reviewer inference / possible gap | Evidence |
|---|---|---|---|---|---|
| [P032](notes/P032.md) | Frozen BEATs; four scoring backends and mean/GeM/max pooling; z-normalized minimum fusion. | DCASE2023 Dev (7 types): mean target AUC variation backend 13.75 pp vs pooling 3.23 pp (Table 2). Table 4 z-min 63.32 vs best fixed 63.29 and oracle 64.37; DCASE2025 Dev two types z-min 59.01 vs best fixed 60.96. Proxy selector 57.24/35.51; other-machine proxy AUC .965–1.0 saturates. | §3.4 and §4: clip-level only, one backbone, fixed hyperparameters, two-type cross-year replication. Authors suggest near-manifold same-machine embedding perturbation/interpolation or leave-one-out on 10 target normals. | Evaluate selection without fault labels against strong fixed backend; near-manifold proxy validity remains unproved. Self-score calibration requires audit at strict K=1. Historical datasets not admissible for official DCASE2026 fit. | EV062; EV063 |
| [P033](notes/P033.md) | Frozen embeddings, per-domain quantile calibration with shrinkage, normal-score CV balance criterion plus labeled development viability veto. | Table I DCASE2025 eval Ω 55.83→59.34; replication 2023/24 fixed equalization matches/beats selector. §VII realized FPR ~.21 at nominal .10 under session shift. | §VII–VIII: 10 target normals imply tail resolution 1/11; weak transfer across years; unguarded criterion may favor degenerate detector. Suggest weighted and group-conditional conformal refinements. Veto designed after failure, uses dev labels. | Normal-only model selection with sensitivity guard and independent low-K calibration, not mere equalization. Track V for published veto. No result from future 2026 forward test inferred. | EV064; EV065 |
| [P034](notes/P034.md) | LLM maps fault descriptions to audio transformation functions; normal-only convolutional AE, MSE and Mahalanobis scores. 900 normal, 50 real and 50 synthetic anomalies per type reported in Table 2. | Table 3 preserves difficulty ranking of five types between synthetic and real; synthetic generally easier. Bearing MSE AUC .85 synthetic vs .57 real, fan .92 vs .90. Random mapping fails ranking in Table 4. | §4.4 explicitly suggests better prompts and domain constraints to enhance realism. §5 focuses relative evaluation, not absolute validity or per-device threshold calibration. | Validate whether plausible near-normal pseudo anomalies predict detector sensitivity and calibration rather than only machine difficulty order. No claim that function calling or contextual audio synthesis is novel. Audit data/function provenance under DCASE2026 rules before reuse. | EV066 |
| [P035](notes/P035.md) | Known geometry and shaft speed determine local defect recurrence; damped impulse-resonance with load-zone modulation and noise added to healthy vibration. Wavelet packet + envelope features, HCANet and central clustering loss; synthetic labeled classes train model. | §4.1/4.2 Figs 5/9 average accuracy 92.50% Paderborn and 92.84% drivetrain simulator. Real faults reserved for testing under authors' protocol. Ten random initializations; exact unit split still needs audit. | §5 authors acknowledge noise robustness not fully assessed; propose improved synthesis, 3D dynamic simulation and noise-robust networks. | Physical impulse synthesis is prior art. Distinguish airborne microphone response from vibration; local damage model not broad wear/lubrication. No claim of strict K or cross-machine acoustic binary generalization. Track X, not strict normal-only N. | EV067; EV068 |
| [P036](notes/P036.md) | Order screening and squared-envelope analysis, empirical nulls, healthy-reference conformal calibration, two-stage detection/localization. Simulations, Paderborn unit-disjoint and locked UORED external test. | §6: Paderborn recording FPR 7.08%, one condition 17.5%. External bearing-state FPR 5% (1/20), detection/localization transfer poor. Nominal vs estimated speed discrepancy 1.94% plausibly misaligns BPFI/BPFO; not confirmed cause. | §6 authors propose validated speed, uncertainty-aware order tracking, adaptive resolution, larger healthy banks and condition-aware conformal models, additional independent preregistered validation. | FPR calibration does not guarantee sensitivity or mechanism localization. Unknown speed and small support limit physics-only inference. Audit modality precisely before classifying as acoustic evidence; no claim of strict K. | EV069; EV070 |
| [P037](notes/P037.md) | Review of airborne acoustic and vibration acquisition, signal features, ML/DL, multimodal integration and deployment. | Review distinguishes vibration-only benchmarks from airborne acoustic propagation and highlights laboratory noise and seeded local-defect biases. | §6–7 authors propose physics/data-driven multimodal alignment via fault orders, propagation delay and envelope alignment, LLM auxiliary role, lightweight deployment and field validation. | Airborne transfer and distributed wear need separate validation; multi-sensor physics fusion is not new. Do not equate acceleration, acoustic emission, and microphone recordings. No direct binary ASD performance. | EV071 |

## Prioritization protocol
For each candidate gap, record at least two independent direct or relevant adjacent evidence items, strongest counterexample, scope and label access, feasibility without new recording, benchmark compatibility, falsification and reviewer disagreement. Provisional ratings only, never novelty by count. Do not equate a future-work suggestion with proof of novelty. Keep source and inference separate.

## Batch F — four direct conclusion audits (2026-12-06)
| Paper | Method | Result | Author conclusion/future work | Reviewer inference / limitation | Evidence |
|---|---|---|---|---|---|
| [P038](notes/P038.md) | Band-specific memory and equalized retrieval, LDN, mean/max fusion | Table III BEATs 2023 Eval 70.8→73.1; 2024 Eval 60.0→62.6 | §VIII adaptive bands and machine-specific calibration; §IV conditional sensitivity bound | Uniform subband fusion already exists; cross-band consistency and K=1 reference scale need tests; no guarantee from normal variance alone | EV072–074 |
| [P039](notes/P039.md) | RDP/GeM and frozen SSL | Table III BEATs 67.01→68.72; EAT 65.63→65.62 with RDP | §VI/p9 investigate embedding properties for principled pooling selection | Dev labels tune hyperparameters; distinguish normal-only selection and training-free. Version pin pending | EV075–076 |
| [P040](notes/P040.md) | F-ratio filterbank, spectral/temporal modulation, normal AE | §VIII–IX temporal modulation useful for regular fan/pump/slider but not uniformly for valve | §IX improve filterbanks and detectors | F-ratio requires both classes, not strict normal-only. Test frequency structure from healthy-only and irregular machines | EV077–078 |
| [P002](notes/P002.md) | AST patch-memory | §4.4 Fig3 two machine examples saturate beyond 10 shots | §5 representative support/patches and learned scoring | Sampling from extra healthy pool changes acquisition budget; within-support patch selection separate; prior tuning with anomalies EV003 | EV079 |
Four additional dedicated conclusion rows (three new references and one existing); total ten. ALPA full text inaccessible; remains candidate, not counted. No systematic or novelty proof.

## Batch G — five direct conclusion audits (2026-12-06)
| Paper | Method | Result | Author conclusion/future work | Reviewer inference / limitation | Evidence |
|---|---|---|---|---|---|
| [P004](notes/P004.md) | Local density score normalization | Table II mixed 58.2→62.0 difference; source 65.0→62.4; target 52.8→60.5 | §VI other modalities, normalization combinations, ACT; §V-B exceptions | Aggregate gains hide domain regressions; density neighbor K=1 not one healthy clip | EV080–081 |
| [P007](notes/P007.md) | Dynamic masking/generation/mixing | §V-C static→dynamic 73.38→74.39 and 66.73→68.34 | §VI efficacy and ablations; no explicit future direction | Healthy ToyDrone can lose harmonic structure under domain shift; training with 990+10 differs from strict K | EV082 |
| [P012](notes/P012.md) | NA-SSL dual-mic and discriminative adaptation | Table1 ToyCar 58.85→54.16; valveEmu 69.68→95.63 | §5 compatibility across encoders/backends; no explicit future direction | Machine-level negative transfer and encoder-dependent LoRA/backend; no mechanism proven | EV083–084 |
| [P016](notes/P016.md) | Frozen BEATs/MemMixup/DN | Table2 73.79 supervised upstream checkpoint; 73.63 alternative | §4 efficacy under shift/low-shot; no explicit future direction | Best-layer per machine and evaluation-layer comparisons make label-free model-selection claim uncertain; low-shot separate | EV085–086 |
| [P041](notes/P041.md) | Multi-resolution Log-Mel/PCA and target cosine prototype | §4.4 K1 AUC .5448, K10 .6067; ToyTrain .3668 | §5 multiple/adaptive prototypes and broader pretrained models | 990 source normals remain; prototype quality not guarantee of discrimination; nonofficial HScore | EV087–088 |
Fifteen dedicated rows total; five added in this batch (four existing sources, one new). GenRep preprint 2024 / ICASSP 2025 acceptance as author-reported. P008 official PDF unavailable in this run; not counted. No systematic review claim.

## Batch H — five additional conclusion audits (2026-12-06)
| Paper | Method | Result | Author conclusion/future work | Reviewer inference / limitation | Evidence |
|---|---|---|---|---|---|
| [P042](notes/P042.md) | Five proxy-task families; LP and MD | Expanded §7: no within-family association significant after correction | Broader industrial data, multitask, architectural controls | Proxy quality not validated selector; expanded revision ID pending; LP labels separate | EV089–091 |
| [P043](notes/P043.md) | Eight-channel AE under digital overlap | Mixed AUC .709/.680; held-out unit .405/.483 | Real simultaneous recordings, different levels, alternative methods | Same-unit main protocol; ranking collapse distinct from threshold miscalibration | EV092–093 |
| [P003](notes/P003.md) | SSL + LoRA/group adapter/DLCL | DLCL used for 2024 comparison | §VI advanced SSL and domain adaptation | Not strict K nor evidence for text | EV096 |
| [P009](notes/P009.md) | CLAP audio score + RAG captions | Mean AUC 72.79 vs AE 73.51; fan explanation failure | §V partial explanation fidelity; no explicit future work | Text post-score; background confounds explanation | EV097 |
| [P024](notes/P024.md) | Sparse representation and probes | Relative probe F1 declines with extreme sparsity | Other encoders/scorers and human-centered evaluation | Latent attribution not physical fault causal proof | EV098 |
Twenty dedicated conclusion rows across direct and adjacent literature; not twenty fully audited direct competitors. P044/P045 metadata only; excluded from conclusion count.

## Batch I — four recent conclusion audits (2026-12-07)
| Paper | Method | Result | Author conclusion/future work | Reviewer inference / limitation | Evidence |
|---|---|---|---|---|---|
| [P046](notes/P046.md) | Synthetic validation for image detectors/CLIP prompts | MVTec one-vs-closest diffusion .670 vs largest .716 | Hybrid synthesis, meta/active learning, prompt refinement | Fine-grained industrial ranking weak; no tight bound; Track X | EV099–100 |
| [P047](notes/P047.md) | Predicted separation/overlap metric | 11 exact F1 selections, 4 within .02 | Low contamination and overlap limits; adaptive weighting/local density | Assumed contamination and mixed pool, not clean support | EV101–102 |
| [P048](notes/P048.md) | Historical meta-learning and active detector probes | AP .4146/.4848 Classical/Advanced | Adaptive probe pools, streaming | Historical labels and mixed target pool; preprint not accepted venue claim | EV103–104 |
| [P049](notes/P049.md) | Temporal pyramid/channel attention/augmentation | 95.22/90.43 AUC/pAUC, no augmentation trails strong baseline | Subtle-fault and field limits; SSL/multichannel | Matched augmentation controls; no strict K | EV105–106 |
24 dedicated recent conclusion rows total (direct and adjacent). P050 foundational 2022 conclusion separately audited in its note, not counted. P051 metadata only. No systematic or novelty proof.

## Batch J — three recent direct conclusion audits (2026-12-07)
| Paper | Method | Result | Author conclusion/future work | Reviewer inference / limitation | Evidence |
|---|---|---|---|---|---|
| [P052](notes/P052.md) | Multi-SSL full FT, adaptive subcenters, generated normal augmentation | 2025 dev 68.96→69.35 | §6 summarizes ensemble approach; no explicit future work | 15→74 models confound generation comparison; historical data | EV110–112 |
| [P055](notes/P055.md) | Wavelet scattering contrastive meta-learning; frozen online prototype | Table3 valve ID06 .6762 vs .7000 AE contradicts all-ID claim | §6 multimodal fusion and federated learning | Exact support independence/count and baseline protocol pending | EV118–120 |
| [P056](notes/P056.md) | Pseudo-label distillation with NRFT | params/MACs <10% of original SSL as reported | §IV-B4 auxiliary budget study; §V compactness | 100 extra clean/noise clips, attribute dependence, no strict K | EV121–123 |
27 dedicated recent conclusion rows total (direct and adjacent). P053 has no explicit conclusion section; P054 is 2024 foundational. Both audited separately and excluded from recent conclusion count. P013/P044 remain incomplete primary publications. No systematic or novelty proof.

## Batch K — three direct conclusion audits (2026-12-07)
| Paper | Method | Result | Author conclusion/future work | Reviewer inference / limitation | Evidence |
|---|---|---|---|---|---|
| [P057](notes/P057.md) | Analytic variance-minimized density correction | Fig3 pump AUC 86.69→43.98 | §5 adaptive correction generally effective; §4.2 isolated normal reference can suppress anomaly scores | Direct negative case; not strict K; TestAll transductive | EV124–126 |
| [P058](notes/P058.md) | Select near-normal external examples; triplet and iterative pseudo-labels | Table4 selected 1000/2000 AUC 66.1/63.8 on large-Nout 2024 group | §6 targeted selection generally helpful; excessive data can degrade | Group definition varies; real external labels and retraining; Track X | EV127–129 |
| [P059](notes/P059.md) | AudioMamba + pOE + GRL | Table2 specific .722 vs unified .600 and AE .641 | §5 improved pseudo-outliers, domain-aware weights, SSL and SSM | Single run, same core types, validation AUC, custom TOTAL | EV130–132 |
30 recent conclusion rows across direct and adjacent literature; not 30 fully reviewed direct papers. Count target reached; direct protocol gate still requires explicit audit. No systematic or novelty proof.

## Batch K supplement — three direct conclusions (2026-12-07)
| Paper | Method | Result | Author conclusion/future work | Reviewer inference / limitation | Evidence |
|---|---|---|---|---|---|
| [P060](notes/P060.md) | CED density adaptation | 65.90→66.09; VarMin66.89→66.96 | §7 locality preservation | Rich bank; fallback two neighbors; no strict K | EV133–135 |
| [P061](notes/P061.md) | GRHD adversarial hierarchy | HAUC65.93→74.72 | §IV efficacy | 150 epochs/type; metadata/tuning | EV136–137 |
| [P062](notes/P062.md) | Conditional shared diffusion/GMM | 77.16/62.80 vs73.72/60.28 | §3.2 known IDs; §4 efficacy | Not unseen-type or strict K | EV138–140 |
33 dedicated conclusion rows. P059 re-audited, not duplicated. No count-driven expansion after this supplement; direct protocol gate remains separate.

### R017 · P096–101
[گزارش نویسنده، محدودیت و پیشنهاد آینده در کنار نقد مستقل](notes/2026-12-22-attribute-provenance.md) · EV193–198.

## R018
[نتایج، دسترسی و تفکیک استنباط از نتیجه](notes/2026-12-22-cross-type-audit.md). به‌خصوص P103 Table I و P106 Table II؛ نتایج مستقل تکرار نشده‌اند.
