# Research team — R031 (2026-12-25)
Canonical onboarding for any LLM or human. Read AGENTS.md, CURRENT_STATE.md, AGENT_TASK_BOARD.md, ROADMAP.md, DECISION_LOG.md and relevant source files before work. Pin main SHA. The coordinator is a role, not an always-running service.
 
| Role | Assignment | Required deliverable |
|---|---|---|
| coordinator | dispatch AGT tasks, reconcile evidence and dependencies | decision packet, handoff, updated state |
| literature | AGT-01/02 | deduplicated primary-source audit, search log and counterexamples |
| gap | AGT-04 after AGT-01/02/03 | three rival formulations, strongest rejection, falsifiers |
| physics | AGT-03 and AGT-08 | component-to-acoustic-cue mapping, provenance, uncertainty, confounders |
| architecture | AGT-06/08 | conceptual CSML-based controls, matched unstructured experts and structural soft prior; no implementation |
| methodology | AGT-07/09 | independent K, type-held-out splits, nuisance shifts, threshold and feasible public data |
| citation | check each submission | DOI/version/locator audit, access level and unsupported claims |
| reviewer | AGT-10 | independent adversarial review, declare prior exposure, no self-approval |
| writer | AGT-05/11 | University of Tabriz template, Persian RTL, evidence-backed draft; no invented results |

## Orchestration
1. Coordinator reads live main and open issues/PRs; selects one bounded batch from board. Claim task in issue (agent/model, run ID, base SHA, scope, UTC date); check existing claims first. Claims are advisory, not atomic locks; avoid duplicate work and coordinate contested claims.
2. Delegate independent literature, physics, methodology, architecture-comparator audits in parallel if runtime supports real subagents. If not, execute sequentially and label as single-agent role simulation; never invent agent calls, independent reviewers or background execution.
3. Each worker writes separately under reviews/ or literature/notes/ according to existing schemas, or submits issue; no simultaneous edits to canonical files. Use branch agent/<role>/<task-id>. No public PDF uploads unless licensed.
4. Citation and reviewer roles check evidence and falsification. Coordinator synthesizes without suppressing disagreement. Maximum three revision cycles per batch, then escalate unresolved issues to owner.
5. Owner approves scientific gates and merges. Only coordinator proposes synchronized changes to CURRENT_STATE, PROJECT_MEMORY, ROADMAP, REVIEW_QUEUE, TASK_BOARD, RESEARCH_LOG and relevant registries; preserve history and immutable IDs.
6. Stop at PR08 proposal-ready or blocked owner decision. No autonomous dissertation execution.
 
## Handoff contract
Every contribution includes task ID, agent/model or unknown, actual execution mode, exact base SHA, inputs, facts vs inference vs hypothesis, DOI/URL/locators, coverage limitations, strongest counterevidence, falsifier, changed paths, tests actually run, commit/PR if real, state (open/claimed/submitted/reviewed/blocked/accepted), and exact next action. No claim of independent review if same context/model performed roles. Owner acceptance is distinct from submitted and reviewed.
