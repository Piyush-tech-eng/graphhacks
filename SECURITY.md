# Security policy

## Scope and supported versions

GraphOps 0.1.x is an experimental synthetic incident-investigation demo. Only the current main branch and latest published release are targeted for best-effort fixes; there is no guaranteed response time, security SLA or production-support commitment.

The current application uses deterministic fixtures for diagnostic observations and recovery simulation. FalkorDB named graphs provide structural separation in graph queries, **not** authenticated multi-tenant authorization. The FastAPI endpoints do not currently implement user authentication or role-based access control. Active incidents and approvals are held in process memory; local audit data is not tamper-proof. Do not use the application to handle sensitive logs, credentials, customer data or live infrastructure.

## Reporting a vulnerability

If you discover a security issue, please do not open a public issue containing an exploit, secrets or sensitive data. Visit the repository's [Security tab](https://github.com/Piyush-tech-eng/graphhacks/security) and use private vulnerability reporting if it is available. Otherwise, contact the maintainer through a private channel listed on their [GitHub profile](https://github.com/Piyush-tech-eng); if none is listed, open an issue asking for a private contact method without including details.

Include the affected commit or version, environment, impact, minimal synthetic reproduction, and any suggested fix. Please allow a reasonable opportunity to investigate and remediate before publishing details. This is a best-effort project; no bounty is promised.

## Safety invariants

- Diagnostic tool outputs must be fixture-backed, typed, and scoped to the current incident and tenant.
- Missing, stale or mismatched evidence must not support a root-cause claim.
- An incomplete dependency inventory or unknown blast radius blocks recovery planning.
- Recovery proposals must link to supporting observations; simulation requires explicit approval.
- The simulator must not gain shell, cloud, credential, network-control or real remediation capabilities.
- Graph-store failures must be disclosed as fallback, not mistaken for a fresh successful graph query.

Use only synthetic data in public deployments. Restrict access to any non-demo instance; do not expose a real FalkorDB instance publicly. Authentication, authorization, durable state, quotas and hardened deployment are roadmap items rather than current guarantees. See [architecture](docs/architecture.md) and [roadmap](ROADMAP.md).
