# پروتکل مرور (پیشنهادی؛ هنوز اجرا نشده)
RQ-L1: روش‌های normal-only few-shot ASD برای ماشین ناشناخته و domain shift؟ RQ-L2: نقش بنیادین، متن و انطباق؟ RQ-L3: محدودیت‌ها و شکست‌ها؟
پوشش تاریخچه 2020–2026؛ رقبا 2023–2026 با اولویت 2025–2026. Google Scholar، IEEE Xplore، DCASE، ISCA، Scopus/WoS (در صورت دسترسی)، ScienceDirect، arXiv، جستجوی استنادی؛ SciSpace برای کشف، منبع اصلی برای تأیید.
## Query
1. ("anomalous sound detection" OR "acoustic anomaly detection") AND ("few-shot" OR "first-shot" OR "zero-shot")
2. ("anomalous sound detection" OR "industrial acoustic anomaly") AND ("domain adaptation" OR "domain generalization" OR "domain shift" OR "unseen machines")
3. ("anomalous sound detection" OR "acoustic anomaly detection") AND (CLAP OR "M2D-CLAP" OR BEATs OR "foundation model" OR "audio-language" OR "prompt learning")
4. ("semantic anomaly" OR "normality" OR "object-agnostic") AND (CLIP OR CLAP OR "foundation model") AND ("few-shot" OR "zero-shot" OR adaptation)
## ورود/خروج
ASD صنعتی با روش و شواهد؛ روش‌های تصویر/ارتعاش یا عمومی در دسته مجاور جدا؛ نوع نشر مشخص. fault classification، speech/medical نامرتبط و duplicate حذف با دلیل. preprint/ژورنال یک خانواده.
## اجرا
تاریخ/query/شمارش در search_log، غربال screening، متن کامل و شاهد در notes/evidence، ارجاع پیشین/پسین، محدودیت نویسنده جدا از نقد، نتیجه با dataset/split/metric/table، JCR/SJR با سال و دسته، ماتریس شکاف و شاهد مخالف. هدف ۵ سپس ۱۲–۱۵ و ۴۰–۵۰؛ توقف با پوشش و اشباع، نه تعداد صرف. PRISMA/PRISMA-S اگر ادعای مرور نظام‌مند شود.

## 2026-12-06 problem-first refinement
Audit Conclusion/Discussion/Limitations/Future Work of 20–30 recent close papers first; explicitly separate author statements, results and reviewer inferences with locators. Continue broader 40–50 source review and direct-competitor gate. Prioritize feasibility without bespoke recordings. Include negative evidence and non-acoustic prior art with modality labels. Do not fix architecture before gap selection.

## 2026-12-16 targeted low-shot execution
S042–S044 recorded; actual search pass, not exhaustive SLR. Define strict total acquisition K=1,3,5,10 across target-machine domains including all fitting/selection/calibration; preserve independent session/group when known; no target-fault or test-batch fitting; distinguish historical labeled development, reference-machine faults, pseudo-outliers, generic pretraining and metadata. Do not count frames/augmentations/neighbor count as K. Source-to-target few-shot and unseen machine type separate. Direct subscription coverage and full hit totals unavailable in this pass.
