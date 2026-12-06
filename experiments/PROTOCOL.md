# پروتکل اولیه — draft
A: DCASE-like؛ 990+10 فرض کاری 2026، تأیید از P006 پیش از اجرا. B: strict K-shot، K=1,3,5,10 سالم در مجموع، source-only و target-only جدا. K=0 فقط zero-shot سازگار. A/B جدا گزارش شوند. support و split گروهی مشترک بین مدل‌ها؛ ماشین validation و test نهایی مستقل. test و آمار جمعی test برای fit ممنوع؛ برچسب validation ناهنجار فقط V، نه N. هیچ ناهنجاری هدف در تنظیم.
| ID | روش | هدف |
|---|---|---|
| E00 | BEATs frozen + kNN | baseline مستقل |
| E01 | LAION-CLAP audio-only در فضای مشترک | کنترل متن |
| E02 | CLAP normal text score | zero-shot |
| E03 | CLAP abnormal-normal margin | اثر دو prompt |
| E04 | E01 + E02/E03 fusion کالیبره | H01 |
| E05 | M2D-CLAP معادل + general embedding | تعمیم |
| E06 | correct/shuffled/generic/unrelated | کنترل معنایی |
| E07 | near vs far و نویز کنترل‌شده | robustness |
E02/E03 ثابت مستقل از K؛ support-only جدا. abnormal prompt بدون noisy یا اطلاعات پنهان خرابی. فضای مشترک M2D-CLAP از عمومی جدا.
## امتیاز
sA=1-max cosine(z,z_i)؛ sT=cos(z,tA)-cos(z,tN). cross-fit روی normal query مستقل توسعه برای هر K/model/track؛ خودمقایسه support ممنوع. Z/robust scale با کف و گزارش degenerate. lambda ثابت یا validation مجاز (برچسب ناهنجار فقط V). fusion=(1-lambda)*sA_cal+lambda*sT_cal؛ مقایسه خام/تک‌شاخه/کالیبره؛ آستانه جدا.
## ارزیابی
AUC source/target، pAUC و Ω از evaluator رسمی همان سال؛ Ω strict K-shot هم‌فرمول نه امتیاز ارسال. FPR در آستانه پیش‌ثبت‌شده، AUPRC با شیوع، هزینه و پایداری. seeds 42,100,2026,777,999 مستقل نیستند؛ اختلاف زوجی سطح ماشین، CI خوشه‌ای با محدودیت n؛ معیار اصلی و حداقل اثر قبل اجرا ثبت شود.
## قوانین
مجوز داده/مدل/metadata و استقلال فایل آزمون در قوانین رسمی همان دوره تأیید؛ پژوهش مستقل جدا از submission؛ هیچ عدد قبلی نتیجه پروژه محسوب نشود.

## اصلاح مبتنی بر شواهد P01.1 (draft)
E00 علاوه بر BEATs، کنترل frozen AST-PB (P002) با بودجه support برابر و quantile از توسعه مجاز؛ تنظیم منتشرشده در Track V یا تنظیم از پیش تعیین‌شده N. E04 فقط با same audio representation مقایسه شود. EV014: در evaluator 2026 AUC هر دامنه، normalهای همان دامنه مقابل کل anomalyهای section است؛ pAUC pooled؛ معیار مقاله Wu HMean AUC نه Ω. کانال نزدیک ابتدا، emulated/real و کانال دور در E07. هیچ checkpoint یا evaluator اجرا نشده.

## P01.2 batch A refinement (draft)
Compare plain cosine to local density with explicit K=1 fallback; global vs selected-layer control (EV016/020). Separate near-only and dual-channel NA-SSL (EV027–028). No test ROC selection (EV024); no hidden true class prompt oracle (EV025). Explanation after score is not H01 evidence.

## Batch C guardrails (draft)
Add zero-text weight and negative-transfer diagnostics for H01 (EV040); compare scores with fixed offsets vs clip-dependent corrections (EV043), report within-section ranking separately from threshold calibration. Match prompt budgets and include numeric descriptors baseline (EV045–046). Query-conditioned scoring is distinct from query-conditioned normal reference; retain support-only reference contract; preregister any alternative separately. No tuning on evaluation machines.

## Batch D draft guardrails
Report low-FPR ranking (pAUC at .01 and TPR@.01/.001 only where normal test counts support resolution) separately from DCASE official pAUC at .1. Threshold chosen only with independent calibration, not test ROC. At FPR 0.001, one false alarm corresponds to 1000 independent negatives; correlated audio clips reduce effective count. Label Track X separately for synthetic or real auxiliary faults. Latent interventions measure representation fidelity, not physical causality.

## DCASE 2026 official resource rule rechecked 2026-12-06
https://dcase.community/challenge2026/task-first-shot-unsupervised-anomalous-sound-detection-for-machine-condition-monitoring#external-data-resources — rules 1–6: no dev/eval test training; ToyADMOS/ToyADMOS2/MIMII/MIMII DUE/MIMII DG and all DCASE2020–25 Task2 data barred; allowed list locked 1 June 2026. Reading historical papers is not importing data. Historical independent research separate from official challenge. A fixed monotone mapping/threshold cannot change within-section ROC ranking; domain-specific mapping may change pooled ranking. No claim of legal provenance for generator yet.
