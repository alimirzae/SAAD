"""Check scaffold integrity and evidence status; not a scientific validation."""
from pathlib import Path
import csv, json
root=Path(__file__).resolve().parents[1]
required=['README.md','AGENTS.md','docs/PROJECT_MEMORY.md','docs/ROADMAP.md','docs/ACCEPTANCE.md','docs/CHARTER.md','docs/DECISION_LOG.md','docs/RESEARCH_LOG.md','docs/FINDINGS.md','docs/GAP_REGISTER.md','docs/ARCHITECTURE.md','literature/REVIEW_PROTOCOL.md','literature/papers.csv','literature/search_log.csv','literature/screening.csv','literature/evidence.csv','literature/method_matrix.csv','experiments/PROTOCOL.md','experiments/PREREGISTRATION.md','configs/pilot.draft.json','data/manifest.template.csv','results/index.csv','manuscripts/PUBLICATION_PLAN.md']
missing=[p for p in required if not (root/p).is_file()]
assert not missing, missing
with (root/'literature/papers.csv').open(encoding='utf-8') as f: papers=list(csv.DictReader(f))
assert len({p['paper_id'] for p in papers})==len(papers)
for p in papers:
    if p['status']=='full_text_reviewed':
        assert p['evidence_locator'] and p['note_path'] and (root/p['note_path']).exists(), p['paper_id']
config=json.loads((root/'configs/pilot.draft.json').read_text())
assert not config['test_fit'] and not config['target_anomaly_training']
assert config['status']!='draft_not_locked' or not config['run_enabled']
print(f'PASS: {len(required)} required files; {len(papers)} literature records; draft safety checks.')
