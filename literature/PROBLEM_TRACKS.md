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
