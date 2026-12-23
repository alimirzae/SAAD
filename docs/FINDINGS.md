# یافته‌ها
هیچ نتیجه تجربی ثبت نشده. فقط یافته متصل به شاهد معتبر P و صفحه/جدول یا R و artifact وارد شود؛ فرضیه‌ها در GAP_REGISTER.

| ID | تاریخ | ادعا | شاهد | محدودیت | وضعیت |
|---|---|---|---|---|---|
| — | — | هیچ یافته ممیزی‌شده | — | — | pending |

## P01.1 — یافته‌های ادبیات (نه اجرای SAAD)
| ID | نتیجه | شاهد | محدودیت |
|---|---|---|---|
| F001 | AST-PB متن را حذف می‌کند و برای تنظیم از anomaly اعتبارسنجی استفاده کرده | EV003–006 | مقایسه صوت–متن انجام نشده؛ Track V |
| F002 | FC multi-branch LoRA و حفظ دانش سابقه دارند | EV007–009 | strict K و شاخه متن هدف مطالعه نیست |
| F003 | AnomalyCLIP سلامت معنایی را با anomaly کمکی یاد می‌گیرد | EV010–011 | تصویر؛ انتقال به N اثبات نشده |
| F004 | DCASE2026 دارای 990+10 و دو کانال و معیار دقیق domain AUC است | EV012–015 | official-like و strict K جدا؛ داده هنوز دانلود نشده |
| F005 | انطباق و نرمال‌سازی چگالی پیشینه مستقیم دارند | EV001–002 | تحلیل مشترک همه روش‌ها لازم |

## P01.2 batch A literature findings
| ID | Finding | Evidence |
|---|---|---|
| F006 | Local density needs independent reference neighborhoods | EV016–017 |
| F007 | Dynamic training and layer/backend controls prior art | EV018–021 |
| F008 | CLAP text for post-score explanation; test ROC caption threshold | EV022–024 |
| F009 | ESC 77.3 matched vs 62.9 unknown at -20 dB | EV025–026 |
| F010 | Dual-channel NA-BEATs not near-only semantic gain | EV027–028 |
| F011 | Synthetic validation prior art (summary only) | EV029 |

## P01.2 batch B
| ID | Finding | Evidence |
|---|---|---|
| F012 | M2D general/projected spaces differ; temporal resolution limitation | EV030–033 |
| F013 | GenRep official-like and low-shot results are separate | EV035–037 |
| F014 | Descriptor prompts and latent anomaly generation precedents | EV038 (abstract) |

## P01.2 batch C
| ID | Finding | Evidence |
|---|---|---|
| F015 | CLAP-S reports negative zero-shot transfer in fiber acoustic recognition | EV039–040 (adjacent) |
| F016 | Text-derived nuisance correction and ranking constraints already studied | EV041–043 (preprint; adjacent) |
| F017 | Audio-guided prompt/frame weighting and descriptive prompting have precedent | EV044–046 |
| F018 | Semantic latent-feature explanation in industrial ASD has precedent | EV047 (abstract) |

## P01.2 batch D
| ID | Finding | Evidence |
|---|---|---|
| F019 | Kim's synthesized anomalies are used in detector training rather than solely validation | EV048–050 |
| F020 | Sparse latent explanations can approximate raw BEATs detection; no direct text-based improvement | EV051–053 |
| F021 | Low-FPR fault-adaptation gain uses source recreated faults and extensive normal data | EV054–055 |
| F022 | Dual-modal prototype tuning has adjacent classification precedent | EV056 (metadata) |

## Batch E
| ID | Finding | Evidence |
|---|---|---|
| F023 | Far-manifold proxy selection saturates; minimum fusion not uniformly best | EV062–063 |
| F024 | Normal-score equalization needs viability guard; tail calibration unreliable under shift | EV064–065 |
| F025 | Context-aware synthetic audio can preserve relative difficulty; absolute AUC differs | EV066 |
| F026 | Physical pseudo-fault training already exists in vibration | EV067–068 |
| F027 | Healthy FPR transfer does not ensure sensitivity; speed uncertainty matters | EV069–070 |
| F028 | Acoustic modality and field validation challenges explicit in review | EV071 |

## Batch F
| ID | Finding | Evidence |
|---|---|---|
| F029 | BEAM band-wise matching and conditional sensitivity proof prior art | EV072–074 |
| F030 | RDP gain depends on encoder; dev labels tune pooling | EV075–076 |
| F031 | F-ratio frontend needs healthy and anomaly classes despite normal-only AE | EV077–078 |
| F032 | Wu explicitly proposes representative support/patches; saturation shown on two types | EV079 |

## Batch G
| ID | Finding | Evidence |
|---|---|---|
| F033 | Local density normalization shifts source-target tradeoff; exceptions exist | EV080–081 |
| F034 | Healthy domain shift can erase harmonic structure; dynamic mixing prior art | EV082 |
| F035 | NA-BEATs aggregate gain coexists with ToyCar regression | EV083–084 |
| F036 | GenRep best-layer selection protocol concern; frozen upstream supervised checkpoint | EV085–086 |
| F037 | TD-CPA target prototype can invert ranking; K target not total K | EV087–088 |

## Batch H
| ID | Finding | Evidence |
|---|---|---|
| F038 | Proxy quality does not consistently rank ASD; multiplicity-adjusted associations not significant in expanded text | EV089–091 |
| F039 | Overlap degrades discrimination; unit-held-out collapse in AE study | EV092–093 |
| F040 | Adaptive multi-prototype and automatic feature selection direct prior art; metadata only | EV094–095 |
| F041 | LoRA/SSL future work generic; CLAP captions may describe interference; sparse probe fidelity degrades | EV096–098 |

## Batch I
| ID | Finding | Evidence |
|---|---|---|
| F042 | Synthetic validation selects models and CLIP prompts in vision; weak industrial rank preservation | EV099–100 |
| F043 | ASOI assumes contamination and predicted mixed-data partitions; overlap and low contamination reduce sensitivity | EV101–102 |
| F044 | AMP-OD active probes use labeled historical meta-training and unlabeled target dataset | EV103–104 |
| F045 | Temporal-pyramid/ECA benefit depends on augmentation controls; no strict-K evidence | EV105–106 |
| F046 | AutoMS selects on unlabeled test batch and controls FDR conditionally; not support-only or FPR | EV107–108 |
| F047 | Targeted attention-guided synthetic anomaly generation has direct ASD precedent, metadata only | EV109 |

## Batch J
| ID | Finding | Evidence |
|---|---|---|
| F048 | THUEE explicitly uses 16 adaptive subcenters and normal synthesis; generation comparison confounded by ensemble size | EV110–112 |
| F049 | Direct Audio DisMAE prior art for domain-invariant/domain-specific branches; mixed performance | EV113–114 |
| F050 | FS-TWFR-GMM synthetic data tunes pooling; gains in AUC but not pAUC over mean pooling; source real faults | EV115–117 |
| F051 | CSML frozen online prototype is direct few-shot prior art; support and comparator details pending | EV118–120 |
| F052 | Noise-robust pseudo-label distillation uses 100 auxiliary recordings; auxiliary budget explicit future work | EV121–123 |

## Batch K
| ID | Finding | Evidence |
|---|---|---|
| F053 | Adaptive variance minimization already exists; rare healthy reference can suppress true anomaly scores | EV124–126 |
| F054 | Similar external audio and iterative pseudo-labels have direct precedent; excessive external exposure and negative interactions occur | EV127–129 |
| F055 | Domain adversarial SSM plus pseudo-outlier exposure has direct precedent; unified result below AE in single-run test | EV130–132 |

## Batch K supplement
| ID | Finding | Evidence |
|---|---|---|
| F056 | CED adaptive reference truncation is direct prior art; modest average gain, no systematic gain in homogeneous data | EV133–135 |
| F057 | GRHD explicitly uses adversarial and hierarchical metadata constraints; per-type training and tuning remain | EV136–137 |
| F058 | Conditional shared diffusion improves reported hmean vs separate models, but requires known machine labels and does not address unseen types | EV138–140 |

## Batch L
| ID | Finding | Evidence |
|---|---|---|
| F059 | AST-PB uses labeled MIMII validation and within-query patch quantile; ideal HT exposes substantial selection gap on Eval | EV141–142 |
| F060 | BEAM frozen and fine-tuned variants distinct; one density neighbor is not one healthy recording | EV143/EV145 |
| F061 | CSML held-out model IDs and frozen online prototype confirmed; numeric support count remains unresolved | EV144 |
| F062 | Official 2026 990+10 and near/far conditions confirmed; strict total-K separate | EV146 |

### R017
F063 · EV193–198. منشأ مرکزهای P096 آموزش است. P099 و P100 به اطلاعات تجمعی آزمون تکیه دارند. منشأ صفات P101 باز است. شاهدی بر سود مستقل زبان در ASD میان‌نوعی نیست.

### R018
F064 · EV199–205. حذف آموزش، حذف کالیبراسیون و حذف نوع سه سؤال مستقل‌اند. برتری متن احراز نشد.

F065 · EV206–208. پس‌زمینه، بانک سالم و نوع حسگر باید به اندازهٔ مرز train/test کنترل شوند.

### R019
F066 · EV119/144/209. CSML واقعاً بین نوع‌ها نیز آزموده شده، اما با چند صدای سالم نوع هدف. استنتاج تقدم صرف انتقال بین نوع‌ها رد می‌شود. سود خالص متن باز است.

## R025 — Semantic comparator synthesis
P113/EV219: decodability != text grounding; P114/EV220 and P117/EV223 strong audio-only counterexamples with rich normal reference budgets. See [selected full-text checks](../literature/notes/2026-12-23-semantic-comparator-synthesis.md). Language benefit remains untested and must be compared with numerical attributes without text and shuffled descriptors.

## R026 — Foundation and concept constraints
P118 supports non-speech information in frozen Whisper but not industrial ASD. P003 Table II compares speech/audio but excludes Whisper. P119 sparse concept decomposition, P120 frame alignment, P121 auxiliary audio + text adaptation constrain generic novelty. literature/notes/2026-12-23-foundation-models-and-concepts.md.

## R027 — Full-text evidence
EV228 concept decomposition not calibrated; EV229 fine-grained alignment requires heterogeneous temporal supervision; EV230 gated acoustic residual and text adapter prior art, supervised multimodal Task1. See [R027](../literature/notes/2026-12-23-attribute-preservation-audit.md).

## R028 — evidence synthesis
P070/EV156–158, P057/EV126 negative transfer; P071/EV159–160 physical disentanglement prior art; P033/EV173–175 calibration limits; EV228–230 semantic prior art. New opposing leads abstract/index only, listed in [R028](../literature/notes/2026-12-23-stage07-adversarial-gap-decision.md), not promoted to evidence registry. No new experiments.

## R029 — literature findings
EV231–234 constrain selective invariance, physical spectral DG, adversarial enhancement and foundation speech distillation. P007 already exists, not duplicated. Source regime and access limitations in literature/notes/2026-12-23-stage07-mechanism-counterexamples.md.


## R030 — literature findings (not SAAD experiments)
| ID | Finding | Evidence | Limitation |
|---|---|---|---|
| F064 | FE-DGCAN combines periodic/global feature enhancement with unsupervised graph/adversarial cross-domain MASD | EV235 | Exact target sample access, K and machine-type split unknown in preview |
| F065 | CBGN performs target-free acoustic causal source/channel disentanglement across held-out MIMII fan IDs | EV236 | Uses source fault labels; same machine type; not normal-only cross-type |
| F066 | Empirical-Bayesian multi-impact model detects weak periodic transients in correlated industrial noise | EV237 | Specific fault mechanism and one facility; no cross-type K protocol |
| F067 | Pretrained-audio semantic pseudolabeling and disentangled cross-domain ASD is a direct 2026 competitor | EV238 | Abstract only; target supervision/K and transductive access unknown |
| F068 | GMM, stationarity filtering and temporal integration reduce false alarms in one harsh industrial stock-house setting | EV239 | Recreated faults, fixed facility, no strict K or cross-type evaluation |
