# GraphOps roadmap

**Planning window: December 2026–May 2027.** These are proposed, capacity-dependent milestones, not commitments or claims of existing features. The objective is a reusable, inspectable foundation for evidence-grounded agent orchestration.

| Period | Focus | Proposed deliverables / acceptance criteria |
| --- | --- | --- |
| Dec 2026 | Open-source foundation | License and contribution/security policies; versioned demo release; reproducible installation and documented deployment; triage feedback. |
| Jan 2027 | Reliability and graph contracts | Document typed tool and evidence interfaces; add fixture cases for stale evidence, conflicting observations and partial graphs; explicit time/step budgets; expand tenant isolation and failure-mode tests. |
| Feb 2027 | Reusable GraphRoute | Separate ranking from incident-specific candidate generation behind interfaces; add pluggable scoring and reason traces; compare graph, lexical and simpler heuristic baselines using shared budgets. |
| Mar 2027 | Constrained AI and interoperability | Prototype optional LLM-assisted hypothesis suggestions and read-only MCP diagnostic adapters in a local sandbox; require typed, independently validated evidence, explicit tool allowlists, injection tests and deterministic gates; no live remediation. |
| Apr 2027 | Evaluation and safety | Build a larger varied, versioned synthetic task set with held-out scenarios; report top-k accuracy, evidence validity, task success, failure handling, token usage (where applicable) and latency with environment details; adversarial tests and documented reproducibility. |
| May 2027 | Developer experience | Provide extension examples and API contracts; improve documentation and accessibility; design authentication, role boundaries, persistence and approval provenance; publish an experimental version only after checks and review. |

## Non-goals for this window

Live remediation, production availability guarantees, real customer data ingestion, and broad claims of model superiority. Any future external integration should be opt-in and read-only by default. The core investigation and safety gates must continue to work without an LLM.

## Community participation

Open an issue to propose a small, well-scoped change, fixture, benchmark counterexample or integration idea. Discuss larger changes before implementation. Milestones may be revised in response to maintainer capacity, test findings and community feedback. See [CONTRIBUTING.md](CONTRIBUTING.md).
