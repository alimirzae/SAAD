# دفتر تصمیم‌ها
| ID | تاریخ | تصمیم | دلیل | وضعیت |
|---|---|---|---|---|
| D001 | 2026-12-04 | binary ASD؛ نوع خرابی خارج | تمرکز و بنچمارک | working |
| D002 | 2026-12-04 | H01 قبل از تغییر CLAP | ارزش متن نامعلوم | working |
| D003 | 2026-12-04 | strict K-shot، DCASE-like و tracks جدا | اعتبار مقایسه | working |
| D004 | 2026-12-04 | cross-fit و واحد مستقل ماشین | جلوگیری از نشت و pseudoreplication | working |
| D005 | 2026-12-04 | بسته مستقل هنگام خطای GitHub | حفاظت از مخزن | superseded |
| D006 | 2026-12-04 | ثبت scaffold در main پس از بررسی README/LICENSE | دسترسی push تأیید شد؛ حفظ LICENSE و منع اطلاعات محرمانه | working |

working یعنی تصمیم کاری، نه تصویب رسمی دانشگاه.

| D007 | 2026-12-04 | AST-PB به کنترل صوتی اضافه شود؛ Track V برای تنظیم با anomaly validation | EV003–006 | working |
| D008 | 2026-12-04 | معیار DCASE2026 با normalهای دامنه مقابل anomalyهای مشترک و pAUC pooled | EV014 | working |
| D009 | 2026-12-04 | انتقال AnomalyCLIP بدون داده ناهنجاری نیاز فرضیه مستقل است | EV010–011 | working |

| D010 | 2026-12-04 | separate append-only opinions from findings; human resolution | user-requested collaboration | working |
| D011 | 2026-12-04 | first CLAP-ASD or synthetic-validation alone not new | EV022/EV029 | working |
| D012 | 2026-12-04 | matched and unknown query conditions separate | EV025 | working |

| D013 | 2026-12-04 | hourly research until full documented proposal draft | user request | working |
| D014 | 2026-12-04 | distinguish M2D 2024/25 and audio spaces | EV030–033 | working |
| D015 | 2026-12-04 | GenRep frozen comparator, separate protocols | EV035–037 | working |

| D016 | 2026-12-05 | Treat language as potentially harmful; include zero-text weight and machine-wise negative transfer | EV040 | working |
| D017 | 2026-12-05 | Distinguish score ranking from fixed threshold calibration; distinguish query scoring vs healthy-reference construction | EV043–044 | working |

| D018 | 2026-12-06 | distinguish low-FPR ranking from independently calibrated alarm threshold and track X fault adaptation | EV054–055 | working |
| D019 | 2026-12-06 | journal Q identity/category/year must match; no JCR inferred from SJR | journal rank audit | working |

| D020 | 2026-12-06 | problem-first review; preserve binary normal-only unseen-machine scope and no bespoke dataset | user direction | working |
| D021 | 2026-12-06 | distinguish author future work and reviewer inference; 20–30 recent conclusion audits | user direction | working |
| D022 | 2026-12-06 | physical fault literature optional; no claim impulse synthesis or dual-mic noise removal is novel | EV067–071 | working |

| D023 | 2026-12-06 | distinguish normal-only detector from full pipeline label access, including frontend design and hyperparameter tuning | EV075/EV077 | working |
| D024 | 2026-12-06 | distinguish within-K support/patch compression from selecting K out of extra recordings | EV079 | working |

| D025 | 2026-12-06 | treat evaluation-best layer as oracle-like reference unless independent selection established; distinguish upstream supervised pretraining from downstream adaptation | EV085–086 | working |
| D026 | 2026-12-06 | report machine/domain regression; do not equate loss of harmonics or noise with fault | EV080–084 | working |

| D027 | 2026-12-06 | validate any surrogate selector independently; proxy-task quality, objective transfer, and downstream detection ranking distinct | EV089–091 | working |
| D028 | 2026-12-06 | structured overlap and unseen physical-unit shift distinct; report ranking vs threshold failure | EV092–093 | working |

| D029 | 2026-12-07 | distinguish clean-support-only selection, synthetic validation, labeled historical meta-training and transductive target-batch selection; FDR not FPR | EV099–104/107–108 | working |
| D030 | 2026-12-07 | compare architectures under identical augmentation budgets; exclude seen-ID historical metrics from strict first-shot claims | EV105–106 | working |

| D031 | 2026-12-07 | distinguish related earlier versions/technical reports from inaccessible original publications; do not transfer exact results across records | EV110/EV115–117 | working |
| D032 | 2026-12-07 | compare AUC and pAUC separately, match ensemble size/augmentation and audit exact independent support recordings | EV112/EV116/EV119 | working |

| D033 | 2026-12-07 | adaptive score variance reduction is prior art and may suppress faults; separate score stabilization from discrimination | EV124–126 | working |
| D034 | 2026-12-07 | stop count-driven expansion after 30 conclusion rows; prioritize direct protocol coverage and comparative candidate dossier preparation | conclusion matrix coverage; EV127–132 | working |

| D035 | 2026-12-07 | stop count-driven expansion; close selected direct protocol audits; distinguish shared known-ID model and adaptive neighbor count from unseen-type and strict recording budget | EV133–140; comparator audit | working |

| D036 | 2026-12-07 | separate within-clip patch quantile from alarm threshold and ideal per-machine HT from independently chosen hyperparameters | EV141–142 | working |
| D037 | 2026-12-07 | prioritize a frozen-baseline selection pilot for falsification cost, not final scientific preference; report exact information budget and preserve concurrent commits | EV143–146; direct comparator audit | working |

### R019
D038 · working · 2026-12-22 · بودجهٔ مبدأ، مرجع سالم هدف، تماس آزمون و پیش‌آموزش جدا ثبت شوند. EV199–209. حذف صرف آموزش ادعای K=0 را توجیه نمی‌کند. شاخهٔ N اصلی محفوظ و استفاده از خرابی مبدأ در X0 صرفاً طرح مقایسه است.

### R021
D039 · 2026-12-23 · owner-directed · هدف فعال Proposal-Only؛ مراحل PR01–PR08 مستقل از اجرای رساله. P03–P07/P09 تاریخی محفوظ و اجرا معوق. انتخاب گپ و معماری همچنان باز. تصویب رسمی دانشگاه ادعا نمی‌شود.

D040 · 2026-12-23 · working · ثبت صف منابع و بازگشایی فقط هنگام دریافت متن یا نیاز تصمیم‌ساز؛ عدم دسترسی منابع غیرمحوری مانع عمومی پروپوزال نیست. PR02 باز؛ بدون ادعای مرور کامل.

D041 · 2026-12-23 · owner-directed · مرحله مطالعاتی 02 کافی برای پروپوزال، بازگشایی در صورت نیاز؛ 06 فعال، 07 باز؛ PR02 کل هنوز باز. CLAP اختیاری و K نهایی مصوب نیست.

D042 · 2026-12-23 · owner-directed · Whisper و سایر خانواده‌های بنیادین در مرحله 06 حفظ شوند؛ هیچ backbone از پیش الزام یا حذف نشود. CLAP اختیاری؛ انتخاب روش بعد از گپ، Proposal-Only.

### R028 — reviewer recommendation, not owner decision
Proposed G03/G01 as primary, G02/G04 as operational criterion, optional H01 and exploratory K0. Owner selection pending; no final gap or architecture; see literature/notes/2026-12-23-stage07-adversarial-gap-decision.md.


### 2026-12-24 — Owner-endorsed SC-SAAD direction (working; identifier pending maintainer)
مالک با مسیر پیشنهادی [SC-SAAD](../proposal/drafts/SC-SAAD-2026-12-24-FA.md) موافقت کرد. انتقال ترکیب‌پذیر مبتنی بر ساختار فیزیکی، هسته علمی؛ ناوردایی انتخابی و حفظ شواهد، شروط مکمل. CSML خط مبنا، خبره‌ها ابزار آزمون، ساختار prior نرم؛ آموزش سالم مبدأ، K=1,3,5,10 مستقل سالم مقصد، K=0 اکتشافی جدا. این تصمیم جهت پژوهش است، نه اثبات تازگی، امکان‌پذیری داده یا نهایی شدن معماری. PR03 باز برای دو شرط اعتبارسنجی؛ Proposal-Only محفوظ. شواهد و تصمیم‌های قبلی حذف نشوند.
