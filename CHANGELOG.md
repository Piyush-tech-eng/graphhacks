# Changelog

## 0.1.0 — experimental MVP

Initial versioned demo; no production readiness or live remediation is claimed.

### Features
- Tenant-scoped synthetic service topology with optional FalkorDB named graphs and explicit fixture fallback.
- Cold-start-aware GraphRoute tool selection with weighted scores, reason codes, graph context and evidence gaps.
- Typed fixture observations and evidence-linked hypotheses with counter-check validation.
- Reverse-dependency blast radius, fail-closed recovery proposals, explicit human approval and fixture-only simulation.
- FastAPI endpoints, interactive dashboard, trace export and local SQLite audit events.
- Four authored incident scenarios and reproducible six-task rank-only evaluation across synthetic catalogs of 20, 60, 150 and 300 tools.
- Python and JavaScript tests, cross-platform CI, optional FalkorDB integration tests, and Render deployment blueprint.

### Known limitations
- No integrated LLM, MCP, authenticated tenant authorization, production data or real infrastructure actions.
- Incident and approval state is in memory; SQLite audit persistence is local. Free demo hosting uses ephemeral storage.
- Benchmark tasks are authored and synthetic; the ranking results do not establish generalization, end-to-end superiority or production reliability.
- This is an early-stage release. APIs may change.
