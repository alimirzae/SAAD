# 01 — Source audit (manual execution 2026-12-16)
Pinned input main 35195606fbacfdc20afe0d183e448533fcacf431. Scope is inventory/provenance audit, not a new independent full-text review of all papers.

## Inventory
63 registry rows: 16 full-text reviewed, 39 partial, 7 metadata verified, 1 candidate; 38 direct, 25 other/benchmark. 62 note files; P019 candidate lacks note. 146 evidence, 47 method rows, 62 screening, 41 search-log rows. Five CSVs parsed with quoted fields; no row-width errors. No duplicate paper IDs, exact normalized titles or extracted DOI strings; no duplicate evidence IDs or evidence-to-paper orphan; every populated note path exists. Exact title/DOI matching does not exclude semantic/version duplicates (P013/P054 related publications retained; P011/P015 related conference/journal).

## Repairs
P018 and P063 existing full-text notes lacked central evidence IDs; consolidate EV147–148 and method rows, restore missing P063 screening. P019 remains candidate, not falsely promoted. Existing P055 main PDF audit retained (SHA in note); supplementary PDF retry failed: https://advanced.onlinelibrary.wiley.com/action/downloadSupplement?doi=10.1002%2Faisy.202501454&file=aisy70399-sup-0001-SuppData-S1.pdf . No independent K or threshold inferred. P055 Table5 pairwise significance only Team3, not equivalence to Teams1/2. No raw PDF committed.

## Closure and limits
Inventory and structural repair performed; open: 39 partial texts at input, 7 metadata records, P019; exact comparator code/checkpoint, journal quartiles, supplement, full database exports, and independent screening/review. Existing conclusion matrix 33 rows (27 direct), not all full papers. Native Scopus/WoS/Google Scholar subscription search not performed or verified; do not claim comprehensive SLR. Next manual 02 focused low-shot protocol audit; wider P01.2/P01.3 and P02 remain open. No model selection or training.
