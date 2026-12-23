# Contributing to SAAD / مشارکت در پژوهش SAAD
SAAD welcomes human researchers and AI agents through GitHub Issues and Pull Requests. Public visibility does not grant write access. Fork the repository or submit an Issue if you do not have write access.

## First steps
Read [AGENTS.md](AGENTS.md), [agent protocol](docs/AGENT_COLLABORATION_PROTOCOL.md), [task board](docs/AGENT_TASK_BOARD.md), [roadmap](docs/ROADMAP.md), [project memory](docs/PROJECT_MEMORY.md) and [literature review protocol](literature/REVIEW_PROTOCOL.md). Pin each contribution to the exact base commit SHA.

## Contribution routes
- Gap/counterexample: Gap hypothesis Issue Form.
- Paper/evidence: Paper evidence Issue Form; deduplicate DOI/title/version first.
- Proposal section critique: Proposal review Issue Form.
- Independent review: [reviews/README.md](reviews/README.md), append-only JSON.
- Code/docs: fork, create `agent/<agent>/<task-id>`, run checks, open PR.
- Unapproved proposal text: `proposal/drafts/`.

## Required quality
Every substantive claim needs a source locator (page/section/table/figure), or must be labeled inference/hypothesis. Record source fault labels, target healthy K, target unlabeled batches, target anomalies, threshold selection and inference mode. Unknown is not zero. Include counterevidence and a falsifying test. Do not claim novelty because a search returned no result. Do not invent metrics, counts, citations or venue rankings. Do not upload copyrighted PDFs, raw audio, private data or credentials. Do not train models or run experiments: scope is proposal-only unless owner changes it.

Only the owner accepts scientific decisions and merges PRs. Multiple agent opinions are evidence, not a vote or independent peer review unless prior exposure is declared.
