# SAAD — Semantic Acoustic Anomaly Detection

پژوهش دکتری هوش مصنوعی: تشخیص دودویی ناهنجاری صوتی ماشین‌های دیده‌نشده با ۱ تا ۱۰ نمونه سالم، مدل‌های بنیادین صوتی/صوت–متن، انطباق دامنه و آزمون نقش دانش معنایی.

**وضعیت 2026-12-04:** زیرساخت پژوهش؛ هنوز شکاف اثبات نشده، مدل آموزش ندیده و نتیجه تجربی نداریم. SAAD نام کاری است.

## نقطه ورود
- [حافظه](docs/PROJECT_MEMORY.md)، [منشور](docs/CHARTER.md)، [نقشه راه](docs/ROADMAP.md)، [معیارهای پذیرش](docs/ACCEPTANCE.md)
- [روش مرور](literature/REVIEW_PROTOCOL.md)، [بانک منابع](literature/papers.csv)، [شکاف‌ها](docs/GAP_REGISTER.md)
- [پروتکل](experiments/PROTOCOL.md)، [پیش‌ثبت](experiments/PREREGISTRATION.md)، [طرح فنی](docs/ARCHITECTURE.md)
- [تصمیم‌ها](docs/DECISION_LOG.md)، [دفتر پژوهش](docs/RESEARCH_LOG.md)، [یافته‌ها](docs/FINDINGS.md)
- [برنامه انتشار](manuscripts/PUBLICATION_PLAN.md)، [داده](data/README.md)

## کنترل‌های اولیه (Python 3.10+)
```bash
python scripts/validate_project.py
python -m unittest discover -s tests -v
```
این تست‌ها فقط زیرساخت و توابع نمونه را می‌سنجند، نه عملکرد ASD. قبل از هر مرحله حافظه، نقشه راه و معیار پذیرش را بخوانید.

## داوری چندعاملی
[اشتراک نظرات](reviews/README.md) · [دستور reviewer](reviews/REVIEWER_PROMPT.md) · [نظرها](reviews/submissions/) · [جمع‌بندی](reviews/CONSENSUS.md) · [Novelty Matrix](literature/NOVELTY_MATRIX.md). نظر مستقل از یافته‌ها؛ PR/Issue/JSON. python scripts/validate_reviews.py.
