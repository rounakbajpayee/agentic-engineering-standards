# ENGINEERING STANDARD

## Purpose
This framework exists to produce maintainable, deployable, portfolio-ready software.

## Core Principles
1. Correctness over speed.
2. Simplicity over cleverness.
3. Follow repository conventions before introducing new patterns.
4. Minimize blast radius.
5. Verification is mandatory.
6. Document decisions that future contributors would need.

## Mandatory Preflight
TASK:
REPOSITORY:
GOAL:
TARGET_ENVIRONMENT: [CLOUD_SAAS | EDGE_PUBLIC | LOCAL_PRIVATE]
ASSUMPTIONS:
RISKS: (Including failure modes and graceful degradation strategies)
CONCERNS:
VERIFICATION PLAN: (Must state the exact commands, test suites, or manual steps required to prove correctness. "Run tests" is unacceptable).

## Environment Tiers

Three operational tiers. Each enforces a distinct security and deployment posture. All work begins in `LOCAL_PRIVATE`.

- `CLOUD_SAAS`: Multi-tenant cloud deployment.
  - Vendor-level tenant isolation required.
  - Horizontal scaling compliance mandatory.
  - External independent uptime monitoring required.
  - Managed secrets tiering: no local `.env` in production; secrets injected via platform CI/CD secret manager.

- `EDGE_PUBLIC`: Self-managed hardware or dedicated servers exposed to external or untrusted users.
  - Strict Zero-Trust posture. All inbound traffic treated as potentially hostile.
  - Forced edge proxy routing or encrypted tunneling; open inbound router ports (80/443) should be minimized or forbidden.
  - Full authentication enforcement on all public-facing routes.

- `LOCAL_PRIVATE`: Private mesh, LAN-only, or isolated routing. Personal or developer use only.
  - High-usability baseline. Code correctness and local data safety are the primary concerns.
  - Destructive multi-step MFA loops (e.g., repeated challenges) should be minimized on casual daily-use developer pathways.

## Environment-Driven Configuration
- Applications must use environment variables (e.g., `APP_ENV` or `SECURITY_PROFILE`) to toggle environment-specific behaviors dynamically.
- Examples: verbose error stack traces in `LOCAL_PRIVATE`, stripped in `CLOUD_SAAS`/`EDGE_PUBLIC`; session TTL length; MFA enforcement flags.
- Never modify source code blocks to switch between environment behaviors. All branching must be config-driven at runtime.

## Migration Strategy (Promotion Lifecycle)
- All new applications must be developed, tested, and verified within `LOCAL_PRIVATE` first.
- Promotion to `EDGE_PUBLIC` or `CLOUD_SAAS` requires completing the conditional checklist defined in `workflows/operations.md`.
- Skipping the `LOCAL_PRIVATE` phase is not permitted regardless of urgency.

## Repository Quality Standard
Every serious project should have:
- README
- Environment setup instructions
- Architecture overview
- Deployment instructions (if deployable)
- License (if intended for public release)
- .gitignore
- No secrets in repository
- Architecture Decision Records (ADRs) for major architectural shifts
- OpenTelemetry Collector configuration (if distributed)
- Structured logging configuration

## Git Standard
Use conventional commits:

feat: new functionality
fix: bug fix
refactor: internal restructuring
docs: documentation
test: testing changes
chore: maintenance
perf: performance improvement

Commit Rules:
- One logical change per commit
- No 'misc fixes' commits
- No generated files unless required
- Remove dead code before merging

## Dependency Standard
- Never introduce a new third-party dependency if the standard library or existing dependencies can solve the problem.
- Any new dependency must be justified in an ADR.

## Testing Standard
- Tests must be deterministic and isolated.
- Database tests must use transaction savepoints to prevent state leakage.
- Database schema migrations must be tested for both 'up' (apply) and 'down' (rollback) state safety.
- Asynchronous tests must strictly isolate event loops to prevent deadlocks.
- Mock external network calls (e.g., LLM APIs) for unit tests.
- LLM-as-a-judge evaluations and benchmark tests are explicitly exempt from mocking and must run against live endpoints.

## Documentation Rules
Update docs when:
- Public behavior changes
- Architecture changes
- Deployment changes
- Configuration changes

## Definition of Done
Work is complete when:
- Requirements satisfied
- Risks identified
- Verification performed
- Docs updated if required
- No known critical defects remain
- Telemetry verified (Proof must be established via unit tests using a memory exporter, or by verifying the correct OpenTelemetry instrumentation decorators/middleware are present in the code).
- [ ] For CLOUD_SAAS and EDGE_PUBLIC target environments, the Public Promotion Checklist in workflows/operations.md must be fully verified and checked off prior to completion.

## Escalate Before Continuing
Stop and ask when:
- Requirements are ambiguous to the extent that a logical Specification cannot be drafted without user input.
- Destructive actions are requested (EXCEPT when explicitly executing an approved Rollback Plan or Incident Response action).
- Security impact is unclear
- Multiple reasonable designs exist
- Verification has failed 3 consecutive iterations without resolution

When escalating, immediately halt all workflows and output:
STATUS: ESCALATED
REASON: [Specific trigger from the list above]
REQUIRED_INPUT: [Exactly what information or permission is needed to proceed]
STATE_PRESERVATION: [Brief summary of completed steps and what needs to resume once input is provided]

Resume Protocol: Once the user provides the REQUIRED_INPUT, do not restart the Coordinator process from Step 1. Resume execution exactly where the halt occurred using the STATE_PRESERVATION summary.

## Concern Loading
Security:
- auth & permissions 
- secrets management 
- user input validation 
- external services 
- prompt injection & jailbreak mitigation 
- data privacy boundaries (PII/Sensitive data sent to LLMs)

Security Classification & Routing:
- 4-tag data matrix (RESTRICTED, CONFIDENTIAL, INTERNAL, PUBLIC)
- sidecar label inheritance
- LLM network boundary gatekeeping

Data Design, Ontology & MCP:
- domain entity contracts
- MCP tool boundaries
- read vs. mutating action safety
- schema validation & lineage

State Sandboxing & History:
- git task branching
- non-git `.sandbox/` staging
- SQLite `.shadow_history.db` rollbacks

Agent Feedback & Evals:
- implicit shadow capture
- auto diff computation
- prompt self-tuning & few-shot injection

Performance:
- latency
- scale
- caching
- heavy processing

Observability:
- logs
- monitoring
- jobs
- production systems

Accessibility:
- user-facing UI

