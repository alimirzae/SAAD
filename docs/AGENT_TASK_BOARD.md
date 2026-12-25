# SAAD agent task board — R031
Status: PR03 / gap validation active. Proposal-only. Open to human researchers and AI agents. No agent can approve the gap or merge.

## Research question under challenge
Can binary airborne-microphone ASD transfer to a previously unseen **machine type** with K=1,3,5,10 independent healthy target recordings, no target fault labels and no transductive unlabeled target batch, while retaining sensitivity to subtle anomaly evidence under nuisance shifts? This is a provisional protocol-defined gap, not accepted novelty. K=0 and source-fault-supervised methods are separate tracks.

## Dispatch
See [team](AGENT_TEAM.md) and [state](CURRENT_STATE.md). Check live issues. AGT-01/02/03/07/08 parallel; then AGT-04/09/10, owner gate, AGT-05/11. Citation audit throughout.

## Open tasks
| Task | Priority | Required output | State |
|---|---|---|---|
| AGT-01 | Critical | Audit P124/P126/P128: machine type/ID, source labels, target data access, target anomaly exposure, independent K, threshold and inference mode. | [Issue](https://github.com/alimirzae/SAAD/issues/1) · Open |
| AGT-02 | Critical | Search for a direct counterexample satisfying all strict Track N conditions; include query log and screened candidates, not just titles. | [Issue](https://github.com/alimirzae/SAAD/issues/2) · Open |
| AGT-03 | High | Compare weak-fault evidence under nuisance/noise: P073, P127, P071, P007, P124, P126; identify solved vs open aspects. | [Issue](https://github.com/alimirzae/SAAD/issues/3) · Open |
| AGT-04 | Critical | Propose at least three competing gap formulations; include strongest counterevidence, feasibility, falsification and reviewer-style rejection argument. | [Issue](https://github.com/alimirzae/SAAD/issues/4) · Open |
| AGT-05 | High | Draft proposal-ready problem statement/objectives/RQs only after AGT-01–04; clearly mark draft. | Blocked on AGT-04 |
| AGT-06 | Medium | Audit Whisper/BEATs/CLAP/FISHER as comparator context only. | [Issue](https://github.com/alimirzae/SAAD/issues/5) · Open |
| AGT-07 | High | Audit public datasets for independent rotating types, microphone modality, labels, sessions, nuisance factors and license. No download or experiment. | [Issue](https://github.com/alimirzae/SAAD/issues/6) · Open |

| AGT-08 | High | CSML/LFC-DGNet/YOTOnet audit, physical prior and matched expert controls | Open |
| AGT-09 | High | Strict-K, type holdout, source-only tuning and falsification design | Depends on AGT-08 |
| AGT-10 | High | Independent adversarial review and citation audit | Depends on AGT-04/08/09 |
| AGT-11 | High | Persian RTL University of Tabriz proposal synthesis | Owner gate |

## Deferred paper acquisition — owner will download later
These are intentionally deferred and do **not** block gap discovery. Do not mark as downloaded/full-text reviewed until actually supplied or examined from a verifiable source.

| Queue | Paper | Why needed | Current state |
|---|---|---|---|
| Q01 / P128 | Pseudolabel-Guided Disentangled Representation Learning for Cross-Domain ASD, DOI 10.1109/TII.2026.3697510 | Closest pretrained-audio + semantic pseudolabel + domain disentanglement competitor | Abstract only; owner download deferred |
| Q02 / P126 | Acoustic Fault Diagnosis in Heterogeneous Environments via Causal Disentanglement, DOI 10.1088/1361-6501/ae7aaa | Direct acoustic causal source/channel separation | Accepted manuscript readable online; local owner download deferred/optional |
| P124 | FE-DGCAN, DOI 10.1016/j.eswa.2026.133159 | Direct unsupervised cross-domain MASD | Publisher preview only; full text deferred |
| P125 | LoRA-Efficient Multi-Task Learning with Joint Semantic and Paralinguistic Distillation, DOI 10.3390/electronics15204741 | Foundation speech-model attribute distillation | Abstract/index only; deferred |
| P055 supplement | CSML Supporting Information, DOI 10.1002/aisy.202501454 | Exact K, segment grouping and threshold details | Retrieval failed; deferred |

[Deferred download issue](https://github.com/alimirzae/SAAD/issues/7). Owner may later attach PDFs for analysis. Do not commit copyrighted PDFs to this public repository.

## Contribution workflow
Read [agent protocol](AGENT_COLLABORATION_PROTOCOL.md), use [onboarding prompt](AGENT_ONBOARDING_PROMPT.md), and submit via GitHub Issue Forms or fork PR. Claim a task in its issue or state the task ID in the PR. Only the owner accepts findings, assigns official IDs and merges.
