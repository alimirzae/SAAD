# P01.2 batch A — provisional novelty matrix
| Claim | Counterevidence | Remaining question |
|---|---|---|
| First CLAP for ASD | EV022–024 | incremental text decision value, same-space strict K |
| Text anchors for noise invariance | EV025–026 | normal-only ASD and anomaly preservation |
| LoRA or domain mixing alone | EV007–009/018–021 | preservation of health-relevant features under strict K |
| Density normalization | EV016–017/020 | K=1 independent calibration |
| Synthetic anomalies only for validation | EV029 | prior art; not stand-alone novelty |
| Two-channel denoising | EV027–028 | separate channel effect from semantic contribution |

P01.2 in progress: six partial text audits plus one publisher summary; 12–15 close competitors gate not met. Complete methods, code, checkpoint, Q1 source/year/category and broader direct counterexample search pending. No proof of absence.

## Batch B
EV030–033: distinguish general vs projected features and related 2024/25 M2D versions; 160ms limit is a testable hypothesis, not a proven gap. EV035–037: GenRep frozen audio comparator; 990+10 domain shift and DCASE2020 low-shot separate. EV038: descriptor prompts for synthesis and latent anomalies are prior art. EV034: survey taxonomy, abstract only. P01.2 gate remains open; complete competitor text, provenance, Q and broader search pending.

## Batch C — counterevidence and adjacent methods (2026-12-05)
| Claim | Prior evidence | Implication |
|---|---|---|
| Combining CLAP text scores and few-shot support is intrinsically beneficial | EV039–040 | supervised fiber recognition shows negative transfer; normal-only industrial ASD must test rather than assume benefit |
| Text-derived noise directions are novel | EV041–043 | prior work; need anomaly preservation and strict support protocol |
| Query-guided prompt/frame weighting is new | EV044 | prior PAT; distinguish scoring vs construction of healthy reference |
| Acoustic descriptors as prompts are novel | EV045–046 | ReCLAP precedent; matched numerical descriptors and prompt budgets needed |
| Semantic interpretation and latent counterfactuals in ASD are new | EV047 (abstract) | existing sparse-feature explanation; direct detection benefit remains distinct |
Five retained sources: three partial text, two metadata. Not all direct competitors. P01.2 gate remains open; complete direct papers, Q rankings and broad search still required.

## Batch D — deeper primary-source audit
EV048–050: synthetic fault samples actually train Kim's detector; text-to-audio generation distinct from direct score. EV051–053: Paissan's frequency-group sparse explanation preserves roughly baseline performance, not proof of semantic text benefit. EV054–055: low-FPR few-shot fault adaptation is prior art, but source recreated fault data and abundant normals make it Track X. EV056: dual-modal prototype tuning has adjacent classification precedent; full paper unavailable. Journal ranking audit recorded separately; P01.2 gate remains open.

## Machine unlearning prior-art screen
EV057–061: unlearning for fault detection, lifelong anomaly correction, noisy multimodal alignment, concept erasure and speech have prior art. No first-use claim warranted. Distinguish removal of known training influence from nuisance invariance and anomaly restoration. Direct normal-only acoustic evidence remains unverified. Full-text and counterexample search pending.

## Batch E — conclusion-driven audit
EV062–065: backend selection and normal calibration evidence bounded by proxy saturation, labeled veto and weak cross-year transfer. EV066: relative synthetic evaluation precedes SAAD but does not establish absolute validity. EV067–068: physical impulse synthesis is prior art in vibration. EV069–070: false-alarm control does not ensure detection transfer. EV071: airborne modality gap and physics/data fusion precedents. See CONCLUSION_MATRIX.md and PROBLEM_TRACKS.md. No gate promotion.

## Batch F
BEAM/AdaBEAM (EV072–074) invalidates generic first subband memory/normal-score variance reduction claims. RDP/GeM (EV075–076) establishes temporal weighting; supervised development tuning leaves strict N selection distinct. Li's modulation/filterbanks (EV077–078) invalidate first auditory or machine-specific modulation claims, but the F-ratio frontend needs anomaly labels. Wu explicitly suggests representative support and learned similarity-map scoring (EV079). Future-work suggestions do not establish novelty. No selected architecture.

## Batch G
EV080–084: domain calibration, dynamic alignment and dual-channel denoising prior art; report regressions per machine/domain. EV082 directly challenges a generic periodicity-loss detector. EV085–086: layer choice requires independent audit; no claims based on best evaluation layer as deployment protocol. EV087–088: mean prototype and multi-resolution normal representations prior art; adaptive multiple prototypes explicitly proposed, not novelty alone. Candidate selection and reference stability questions open.

## Batch H
P042 tests proxy-task ranking and finds no robust association in expanded text; generic proxy/normality metric is not a validated selection mechanism. P043 quantifies structured overlapping-source interference; distinguish from unstructured noise and unseen-unit shift. P044/P045 directly predate broad adaptive prototype/feature selection claims, but inaccessible full text blocks detailed comparison. P009/P024 already address meaningful acoustic descriptions and sparse attribution; incremental detection utility remains unproven. EV089–098. No novelty established.

## Batch I
P046 SWSA is an explicit vision precedent for selecting frozen detectors and prompts using synthetic data from a small healthy support. P047 ASOI evaluates detector-predicted partitions of a mixed pool. P048 AMP-OD learns from historical labels and probes the unlabeled target pool. P050 AutoMS controls FDR under assumptions while using an unlabeled test batch; not an inductive clean-support selector. These narrow T1 to the information regime and mechanism rather than a broad first model-selection claim. P049 augmentation-matched analysis cautions against architectural-only novelty; P051 AG-StatEx is direct targeted-proxy prior art (abstract only). EV099–109. No novelty established.

## Batch J
P052 direct adaptive subcenters and normal diffusion augmentation; P053 direct nuisance/invariant encoders; P054 direct synthetic anomaly validation of frequency-domain pooling with source real fault exposure; P055 direct fixed scattering + frozen online prototype; P056 direct PCA/GEVD noise robustness and pseudo-label distillation. All precede broad claims for these components. P055 Table3 valve ID06 contradicts an all-ID advantage claim. P054 synthetic tuning improves AUC but lowers pAUC vs uniform mean. No final novelty claim. Preserve source-specific label and recording budgets; P013/P044 original papers not replaced by related reports. EV110–123.

## Batch K
P057 direct analytic adaptive score variance minimization and documented pump failure; P058 direct similarity-selected external pseudo-anomalies and triplet/pseudo-label iteration; P059 direct domain-adversarial + pseudo-outlier training. Broad claims for any of those components are unsupported. EV124–132. Candidate novelty must specify additional assumptions/information access, mechanism and falsification under strict K. No final architecture.

## Batch K supplement
P060 CED precedes adaptive locality-based normalization; P061 GRHD precedes adversarial hierarchical metadata disentanglement; P062 known-ID shared diffusion precedes generic unified acoustic model. EV133–140. Neither shared model nor adaptive reference implies strict K or new-type evaluation. See DIRECT_COMPARATOR_AUDIT.md for concrete audit queue; no novelty claim.

## Batch L
Reopened AST-PB, LDN, BEAM, CSML and official DCASE protocol. EV141–146: no new broad novelty claim; existing patch selection and density calibration must remain baselines. HT results are an ideal labeled diagnostic, not a deployment result. CSML exact support count unresolved. Prior evidence for inaccessible versions retained but not reverified.

## R019 · اصلاح مرز ادعا
[پرسش‌ها و رقیب مخالف](notes/2026-12-22-decision-questions.md). انتقال بین گونه‌های ماشین با مرجع، هدف کلی DANN، هندسهٔ معنا و تقطیر صوتی‌زبانی سابقه دارند. نوآوری روش یا نتیجه ادعا نشده است.
