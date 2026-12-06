# GraphOps architecture

GraphOps is a Python/FastAPI educational MVP that investigates synthetic incidents. Its core is deterministic; an LLM or MCP service is not required or integrated today.

```mermaid
flowchart TD
    A["Dashboard / synthetic incident"] --> B["FastAPI API"]
    B --> C["Bounded investigation engine"]
    C --> D["GraphRoute candidate ranking"]
    D <--> E["Tenant-scoped graph store"]
    E --> F["Fixture graph (default)"]
    E --> G["FalkorDB named graphs (optional)"]
    D --> H["Allow-listed fixture tools"]
    H --> I["Typed observation ledger"]
    I --> J["Hypothesis validation"]
    J -->|"More evidence needed"| C
    J -->|"Recovery candidate"| K["Safety gate + reverse-dependency blast radius"]
    E --> K
    K -->|"Incomplete impact / unsupported evidence"| L["Blocked"]
    K -->|"Checks pass"| M["Pending explicit approval"]
    M -->|"Human approval"| N["Fixture-only simulation"]
    C --> O["SQLite audit trace"]
    K --> O
    N --> O
```

## Components

| Component | Responsibility |
| --- | --- |
| `api.py` | Dashboard hosting, health, incident lifecycle, trace and action-plan endpoints. |
| `engine.py` | Bounded diagnostic steps, orchestration and trace events. |
| `graph_store.py` | Fixture and optional FalkorDB graph traversal, context and reverse dependencies. |
| `graphroute.py` | Candidate generation and weighted tool ranking, with reason codes and graph facts. |
| `tools.py` | Deterministic diagnostic tool contracts and fixture observations. |
| `evidence.py` | Evidence ledger, support and counter-check validation. |
| `safety.py` | Fail-closed recovery plan validation, approval and simulation. |
| `trace_store.py` | Persisted local SQLite audit events. |
| `catalog_evaluation.py` | Synthetic rank-only comparison against an alert-only lexical baseline. |

GraphRoute's current ranking formula is 0.28 task relevance + 0.22 graph context + 0.32 evidence gap + 0.12 historical prior − 0.04 cost − 0.02 risk. It records the individual signals. First-call candidates do not require a preceding tool. Candidates remain incident-specific; this is not yet a general-purpose orchestration engine.

```mermaid
stateDiagram-v2
    [*] --> Investigating
    Investigating --> Investigating: collect typed evidence
    Investigating --> Blocked: plan checks fail
    Investigating --> InsufficientEvidence: bounded run cannot support a plan
    Investigating --> PendingApproval: checks pass
    PendingApproval --> Approved: explicit approval
    Approved --> Simulated: fixture-only verification
    Blocked --> [*]
    InsufficientEvidence --> [*]
    Simulated --> [*]
```

## Data and trust boundaries

Each tenant has an independent dependency graph. Edges point from service to dependency; reverse traversal identifies affected dependents. Graph isolation is structural and not a replacement for authenticated tenant authorization. Fixture mode does not contact external infrastructure; optional FalkorDB mode connects to a graph database, but the diagnostic data and simulator remain synthetic. An unavailable graph is surfaced as fixture fallback. The evidence ledger, active incident and approvals are in memory; SQLite audit events persist locally, but are not a durable authoritative incident state or tamper-evident audit system.

The bounded ranking benchmark uses six authored synthetic tasks, seeded distractors and a shared one-call budget. It measures ranking, not end-to-end operations, general LLM performance, or production reliability. See the README for the methodology and limitations.
