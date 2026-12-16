# Problem-first tracks (not a selected architecture)
| Track | Question for literature audit | Initial evidence | Next review |
|---|---|---|---|
| T1 | Reliable backend choice/calibration with few healthy samples | EV062–065, EV069 | temporal pooling, density, low-data conformal, representative support |
| T2 | Validity of synthetic near-normal anomalies | EV063/066–068 | Gen-ASD, pseudo anomaly selection, physical models; compare ranking vs sensitivity/threshold |
| T3 | Physical and periodic acoustic structure under shift | EV067–071 | FTE-Net, spectral-temporal modulation, ALPA, airborne propagation, psychoacoustics; distinguish local defect and distributed wear |
| T4 | Anomaly preservation under noise/domain changes | EV027–028/068–071 | NA-BEATs and dual-channel baselines; no claim simple denoising is new |
| T5 | Incremental semantic value | EV022/040/044–046 | frozen same-space controls; unlearning optional, no architecture mandate |
No final ranking or approved novelty. Preserve binary normal/anomalous on unseen machines, 1–10 normal clips, no new custom dataset. Fault mechanism is literature context, not output label. Public repo: no unpublished detailed design.

## Batch F comparison
T1 strengthened: EV075–076 selection by embedding properties still a question; EV079 support representativeness distinct from acquisition budget; EV072–074 band calibration with rich reference bank. T3 narrowed: EV077–078 physical/auditory modulation already exists, but normal-only filter design and irregular device coverage unresolved in inspected protocol. T4: EV074 demonstrates conditional variance/separation tradeoff, not universal noise immunity. T2/T5 unchanged. Prioritize direct tests and counterexamples before ranking.

## Batch G
T1: layer/backend choice from strict-K healthy support is a focused candidate question; EV085 raises evaluation-dependent selection concern, EV080/084 show tradeoffs. T3/T4: legitimate harmonic changes under domain shift (EV082); negative machine-wise adaptation (EV083) not proof of removed fault signal. T1/G02: EV087–088 require separating reference data budget from prototype membership, and testing inverse rankings. T2/T5 unchanged. Prioritize direct normal-only layer selection / score selection counterexample searches; no final ranking.

## Batch H
T1 remains a candidate but risk increased: proxy ranking is empirically unreliable (P042), direct adaptive prototype and feature-selection competitors P044/P045 require full text. T4 strengthened by P043's structured interference failure; no assumption denoising solves it. T5 negative examples P009 and P024; no evidence semantic labels improve score. T3/T2 retain previous caveats. Next: targeted search of unsupervised outlier/model selection, direct full-text P044/P045/Gen-ASD and recent direct conclusions. Twenty rows include adjacent sources; count direct competitors separately; do not pass P01.2 automatically.

## Batch I
T1 remains plausible but requires a precisely specified information budget; SWSA, ASOI, AMP-OD, AutoMS are important adjacent controls, not direct solutions to strict-K audio. T2 has increased risk: SWSA industrial rank mismatch and AG-StatEx prior art; no synthetic validation guarantee. T3/T4: P049 demonstrates need for augmentation-matched comparison and real field caveat. T5: SWSA prompt selection prior art in vision; text benefit in acoustic strict K remains open. Next prioritize recent direct full-text conclusions and unresolved P044/P045/P051; do not extend count with older adjacent foundations. Prepare comparison only after adequate direct coverage.

## Batch J
T1/G02: fixed WSN/metric meta-learning and adaptive multi-prototype are direct precedents (P052/P055). T2: synthetic tuning of energy pooling directly demonstrated in 2024 (P054); real reference anomalies and mixed AUC/pAUC gains narrow claim. T3/T4: DisMAE and NRFT provide direct nuisance-invariance alternatives; important open question is robustness with only K independent noisy healthy clips and no auxiliary noise recordings, not a claim that invariance is novel. T5 unchanged; no evidence of extra text benefit. Next prioritize three further recent direct conclusion audits, exact support budgets/protocol/code in P055/P056, unresolved original papers and journal Q verification; compare candidate gap feasibility and falsification without selecting final architecture. No stage promotion until direct comparator gate checked.

## Batch K — transition preparation
30-row recent conclusion target reached (24 direct / 6 other according to registry relation labels; not full-text equivalence). T1: P057 analytic normal-only adjustment precedes generic variance selection; compare P032/P033/P039/P042. T2: P058 external near-normal selection and P059 pOE precede generic proxy generation; contrast P034/P046/P054. T3/T4: P057's concrete anomaly suppression and P059's unified/specific discrepancy motivate protection of discrimination but do not establish an algorithm; compare P007/P012/P053/P056. T5 unchanged; no mandate for CLAP. Next: finalize protocol audit of 12–15 closest direct sources, separately mark missing primary text and Q/code verification; P02 dossiers only after gate or explicit documented acceptance of remaining limitations. Do not inflate counts with adjacent papers.

## Batch K supplement
Three extra direct audits retained after concurrent 30-row milestone (33 total, 27 direct by registry labels). No further count-driven expansion. 15-comparator closure queue and preliminary A/B/C feasibility and falsification comparison: DIRECT_COMPARATOR_AUDIT.md. B has cheaper frozen pilot, A broader scientific significance, C high proxy-validity risk; no selected architecture.

## Batch L
Maintain 15-family queue with material unknowns; no new paper count. B (support-only model/score selection) pilot first because frozen representations permit a relatively cheap falsification; A (anomaly-preserving robustness) is the larger scientific question; C only if proxy validity can be tested using existing recordings. These are alternatives, not modules. No gate promotion; next resolve essential direct protocol gaps, checkpoint and split access, then P02 dossiers. Do not equate reported ideal HT or small neighbor count with deployment performance.

## 2026-12-16 — stage03
A/T3/T4: Bührli P070 and Dohi P071 strengthen direct prior-art and negative cases; distinguish source separation quality, score normalization and actual fault ranking; P072 feasible domain-shift scenarios but pairing and grouping unverified. P073 temporal persistence abstract-level; brief fault risk hypothesis only. No architecture chosen; next B/T1 and C/T2 normal-only model selection/proxy validity.

## 2026-12-17 — stage04
B/T1 and C/T2 bounded audit completed. P080 is positive one-class prior art; P076 negative internal-selection evidence; P081 conditional proxy rank transfer requires representative normals and unlabeled mixture; P032/P033 direct failures and limits. Next stage05 statistical calibration. No final ranking or gate promotion.

## 2026-12-17 — stage05
T1 calibration and uncertainty bounded review completed. P082–087 are adjacent prior art; P088/P089 direct calibration counterexamples with incomplete full-text access. Statistical candidate D provisional; compare useful sensitivity vs false alarm control and distinguish marginal/conditional guarantees. Next T5 semantic/audio-language and citation chaining.
