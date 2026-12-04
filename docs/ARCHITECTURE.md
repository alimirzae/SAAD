# طرح فنی پیشنهادی
- Python/PyTorch در P03–P04؛ فعلاً scaffold سبک.
- data manifest و split گروهی بر نوع/ماشین/جلسه/دامنه/کانال؛ development، calibration، support و test جدا.
- encoders: interface واحد، checkpoint و preprocess دقیق؛ CLAP/M2D-CLAP projected و general embedding جدا؛ BEATs audio-only؛ cache فقط inference مستقل.
- prompts: ثابت، metadata، support-only و کنترل منفی؛ مرجع از test ممنوع.
- scoring: cosine nearest normal، kNN و local density؛ text margin، cross-fit scaling و fusion. src/saad/scoring.py فقط توابع مرجع است.
- metrics: AUC/pAUC و Ω از evaluator رسمی؛ per-machine/domain، آستانه مستقل، clustered uncertainty.
- runs: config immutable، run_id، git_sha، manifest/checkpoint hash، env، seed، scores، metrics، log و failure status.
- research: بعد از H01، adapter سبک، preservation و noise invariance با ablation.
- outputs: results/index.csv و artifact بیرونی با hash، manuscripts و exporter پس از ممیزی قوانین.
