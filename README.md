# SAAD — Semantic Acoustic Anomaly Detection

**هدف فعال R021: Proposal-Only.** [نقشه راه پروپوزال](docs/ROADMAP.md) · [ارزیابی هشت گزارش مرور](docs/PROPOSAL_REVIEW_STATUS.md). اجرای رساله پس از تصمیم جدید مالک؛ هیچ نتیجه تجربی یا معماری نهایی ادعا نشده است.

پژوهش دکتری هوش مصنوعی: تشخیص دودویی ناهنجاری صوتی ماشین‌های دیده‌نشده با ۱ تا ۱۰ نمونه سالم، مدل‌های بنیادین صوتی/صوت–متن، انطباق دامنه و آزمون نقش دانش معنایی.

**شروع بدون سابقهٔ گفتگو** · [حافظه](docs/PROJECT_MEMORY.md) ← [نقشهٔ راه](docs/ROADMAP.md) ← [کار بعدی](docs/REVIEW_QUEUE.md) و [وضعیت تک‌تک منابع](docs/REVIEW_COVERAGE.md). مرور P01.2 باز است. معماری و ادعای نوآوری تأیید نشده‌اند. فعلاً نتیجهٔ آزمایشی خود پروژه نداریم.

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


## مشارکت پژوهشگران و عامل‌ها
هر پژوهشگر یا AI agent می‌تواند از طریق fork/PR یا GitHub Issue مشارکت کند؛ دسترسی مستقیم به main داده نمی‌شود. ابتدا [راهنمای مشارکت](CONTRIBUTING.md)، [پروتکل عامل‌ها](docs/AGENT_COLLABORATION_PROTOCOL.md)، [تابلوی وظایف](docs/AGENT_TASK_BOARD.md) و [پرامپت شروع](docs/AGENT_ONBOARDING_PROMPT.md) را بخوانید. قالب‌های Issue برای گپ، شاهد مقاله و داوری متن پروپوزال فعال‌اند. اعتبارسنجی ساختاری در GitHub Actions اجرا می‌شود؛ تأیید علمی و merge با مالک است.


## مشارکت پژوهشگران و عامل‌ها
هر پژوهشگر یا AI agent می‌تواند از طریق fork/PR یا GitHub Issue مشارکت کند؛ دسترسی مستقیم به main داده نمی‌شود. ابتدا [راهنمای مشارکت](CONTRIBUTING.md)، [پروتکل عامل‌ها](docs/AGENT_COLLABORATION_PROTOCOL.md)، [تابلوی وظایف](docs/AGENT_TASK_BOARD.md) و [پرامپت شروع](docs/AGENT_ONBOARDING_PROMPT.md) را بخوانید. قالب‌های Issue برای گپ، شاهد مقاله و داوری متن پروپوزال فعال‌اند. اعتبارسنجی ساختاری در GitHub Actions اجرا می‌شود؛ تأیید علمی و merge با مالک است.
