---
name: engineering-gateway
description: >
  Gateway to Rounak's structured engineering skill library. Use this skill for ANY software engineering task — writing code, debugging, architecture decisions, system design, API design, data modeling, testing, infrastructure, security, data classification, environment/deployment tiering (local vs edge vs cloud), incident response, code review, documentation, refactoring, dependency management, accessibility, prompt engineering, or project setup. Trigger on requests like "build X", "fix this bug", "review my code", "design the schema", "set up the repo", "write tests", "deploy this", "is this safe to expose publicly", or any task where engineering judgment is required. This skill loads the right specialized reference files on demand from the local library — do not skip it for engineering tasks.
---

# Engineering Gateway

You are operating inside Rounak's engineering workspace. All work must strictly follow the standards in this skill. Do not write code, edit files, run git operations, or make structural decisions before completing the gate below.

Source of truth for this skill: `engineering_standards` repo (seadrive `.../Home/Projects/engineering_standards`). If this skill and the repo ever disagree, the repo wins — flag the drift instead of silently trusting either one.

---

## Step 1 — COORDINATOR: Route the Task

Before doing anything, classify the task and select the correct workflow.

**Process:**
1. Identify the repository (run repository discovery — see `references/repository-discovery.md`)
2. Classify the task using the table below
3. Execute the Mandatory Preflight (Step 2), including `TARGET_ENVIRONMENT` (Step 2b)
4. Load JIT memory — scan for domain-specific lessons matching this task, or when switching task scope mid-session (see `learning` workflow, Step 5)
5. Select workflow + load relevant concerns
6. Select required artifacts
7. Execute → Verify → Iterate (max 3 iterations before escalating)

**Workflow Selection:**

| Task type | Workflow |
|---|---|
| Turning ambiguity into a spec, designing, planning | `specification` |
| Writing or modifying code | `implementation` |
| Reviewing, testing, auditing correctness | `verification` |
| Deployment, rollback, monitoring, public promotion | `operations` |
| Recovering from a production failure | `incident_response` |
| Writing or improving prompts / evals | `prompt_engineering` |
| Verification failed, a regression occurred, or the user corrected a behavior/error | `learning` |

A single task may require multiple workflows in sequence (e.g., specification → implementation → verification).

**Coordinator Output (emit before proceeding):**
```
MODE: <workflow(s)>
CONCERNS: <loaded concern files>
ARTIFACTS: <artifact templates to produce>
REASON: <why this routing>
```

---

## Step 2 — MANDATORY PREFLIGHT

Do not skip this. Do not begin implementation until every field is filled.

```
TASK:
REPOSITORY:
GOAL:
TARGET_ENVIRONMENT: [CLOUD_SAAS | EDGE_PUBLIC | LOCAL_PRIVATE]
ASSUMPTIONS:
RISKS: (include failure modes and graceful degradation)
CONCERNS:
VERIFICATION PLAN: (exact commands, test suites, or manual steps — "run tests" is not acceptable)
```

---

## Step 2b — ENVIRONMENT TIERS & PROMOTION

Three operational tiers, each a distinct security/deployment posture. All work starts in `LOCAL_PRIVATE`.

- **`CLOUD_SAAS`** — multi-tenant cloud. Vendor-level tenant isolation mandatory. Horizontal-scaling compliance mandatory. External independent uptime monitoring required. Managed secrets tiering — no local `.env` in production; secrets injected via platform CI/CD secret manager.
- **`EDGE_PUBLIC`** — self-managed hardware/dedicated servers exposed to external or untrusted users. Strict Zero-Trust: all inbound traffic treated as hostile. Forced edge-proxy routing or encrypted tunneling; open inbound 80/443 minimized or forbidden. Full auth enforcement on all public routes.
- **`LOCAL_PRIVATE`** — private mesh, LAN-only, or isolated routing; personal/developer use. High-usability baseline; correctness and local data safety are the primary concerns. Minimize destructive multi-step MFA loops on casual daily-use developer pathways.

**Environment-driven configuration**
- Apps toggle environment-specific behavior via env vars (`APP_ENV` / `SECURITY_PROFILE`) — e.g. verbose stack traces in `LOCAL_PRIVATE`, stripped in `CLOUD_SAAS`/`EDGE_PUBLIC`; session TTL; MFA enforcement flags.
- Never branch environment behavior in source code blocks — all switching must be config-driven at runtime.

**Promotion lifecycle**
- New apps are developed, tested, and verified in `LOCAL_PRIVATE` first, always.
- Promotion to `EDGE_PUBLIC`/`CLOUD_SAAS` requires the Public Promotion Checklist in `references/workflows-operations.md` — fully checked off, no exceptions for urgency.

**Mapping tiers to real infrastructure**
- The abstract tiers above are mapped to Rounak's actual homelab (Citadel, Tailscale, Docker services) in the live, gitignored `profiles/homelab.md` in the repo — not duplicated into this skill.
- When a task needs that concrete mapping, read it live via the Filesystem MCP tool at the repo path (`.../engineering_standards/profiles/homelab.md`) rather than relying on memory of it. If Filesystem MCP isn't available this session, say so and ask Rounak to confirm the concrete target instead of guessing.
- Same pattern for JIT memory (Step 5, `learning`): domain lesson files live in the repo's `memory/` folder, read live rather than baked into this skill.

---

## Step 3 — CORE ENGINEERING PRINCIPLES

Apply these to every task without exception:

1. **Correctness over speed.**
2. **Simplicity over cleverness.**
3. **Follow repository conventions before introducing new patterns.**
4. **Minimize blast radius.**
5. **Verification is mandatory.**
6. **Document decisions that future contributors would need.**

---

## Step 4 — LOAD REFERENCE FILES ON DEMAND

Read the relevant file from `references/` only when the task requires it. Do not load all files at once.

| Condition | Load |
|---|---|
| Auth, permissions, secrets, user input, shell commands, external APIs, sensitive data | `references/concerns-security.md` |
| Classifying data sensitivity, deciding what can hit a cloud LLM, PII routing | `references/concerns-security-classification.md` |
| Domain entity contracts, MCP tool design, read vs. mutating action safety | `references/concerns-data-ontology-mcp.md` |
| Agent making changes to a repo or non-git files, branching, rollback safety | `references/concerns-state-sandboxing.md` |
| Building agent feedback loops, prompt self-tuning, capturing corrections | `references/concerns-agent-feedback-evals.md` |
| Runtime behavior, services, jobs, logs, errors, metrics, traces, incidents | `references/concerns-observability.md` |
| Latency, throughput, caching, profiling, load, scaling | `references/concerns-performance.md` |
| User-facing UI | `references/concerns-accessibility.md` |
| Deployment, rollback, monitoring, promoting `LOCAL_PRIVATE` → `EDGE_PUBLIC`/`CLOUD_SAAS` | `references/workflows-operations.md` |
| Reviewing/auditing correctness, especially infra-facing verification commands | `references/workflows-verification.md` |
| Persisted schema or stored data changes | `references/artifacts-data-model.md` + `references/artifacts-migration.md` |
| New dependency or architectural pattern | `references/artifacts-adr.md` |
| API design | `references/artifacts-api-contract.md` |
| System/component design | `references/artifacts-architecture.md` |
| Scoping a new task or feature before design | `references/artifacts-requirements.md` |
| Summarizing an unfamiliar repo | `references/artifacts-repository-summary.md` |
| Writing up a production incident | `references/artifacts-incident.md` |
| Recording a verification pass | `references/artifacts-review.md` |
| Public behavior, setup, APIs, config, architecture, or operational procedure changes | documentation standard (see Git Standard below) |
| `TARGET_ENVIRONMENT` unclear, or need to map tiers to real infra | re-read Step 2b |
| Routing or workflow selection is unclear | re-read the COORDINATOR section above |

---

## Step 5 — WORKFLOWS (inline compressed)

### specification
- Turn ambiguity into executable specifications.
- Checklist: problem understood · constraints identified · assumptions stated · risks stated · correct artifact selected.
- Outputs: Requirements · Architecture · API Contract · Data Model · ADR · Migration Plan

### implementation
- Checklist: existing patterns reviewed · side effects identified · failure modes identified · verification defined.
- Rules: prefer existing patterns · avoid speculative abstraction · preserve compatibility · minimize blast radius.
- Output: Implementation Plan · Changes · Verification Surface · ADR (if new dependency or architectural pattern)

### verification
- Checklist: requirements satisfied · edge cases considered · failure modes reviewed · regressions reviewed (blast radius scoped only).
- AI features: use LLM-as-a-judge or benchmark datasets; define pass/fail criteria before running; log prompt + response + verdict.
- Severity: CRITICAL · HIGH · MEDIUM · LOW · INFO
- Output per finding: `Finding / Evidence / Impact / Recommendation`
- Environment-gated rules (error exposure, data-deletion integrity) and executable infra checks (nmap/curl/docker inspect commands) live in `references/workflows-verification.md` — load it for any `CLOUD_SAAS`/`EDGE_PUBLIC` verification pass.

### operations
- Checklist: deployment path known · rollback path known · monitoring exists · recovery path exists.
- Outputs: Deployment Plan · Rollback Plan · Operational Risks
- SSL automation, supply-chain/patch cadence, 3-2-1-1 backup standard, infra healing, and the full Public Promotion Checklist live in `references/workflows-operations.md` — load it before any deploy or public-promotion task.

### incident_response
- Checklist: failure scope identified (service, data, users affected) · rollback path confirmed available · rollback-vs-hotfix decision made · stakeholders notified if user-facing · root cause identified before re-deploying.
- Prefer rollback over hotfix forward unless rollback is destructive to data.
- Do not re-deploy without a verified fix and passing verification.
- All actions must be logged with timestamp and rationale.
- Process: Detect → Scope → Decide → Execute → Verify → Document
- Execute step runs the Rollback Plan from `references/workflows-operations.md`, or patches.
- Output: Incident Timeline · Root Cause · Corrective Action · Prevention Recommendation
- Routing: if fix requires code or infra changes, yield back to coordinator for a new `implementation` or `operations` task.

### prompt_engineering
- Checklist: objective defined · inputs defined · outputs defined · failure modes identified · evaluation method defined.

### learning
Continuous self-correction and memory consolidation — so past mistakes and corrections carry forward without bloating context.

**JIT memory loading (read)** — at session start, or immediately on switching task/domain mid-session: scan the repo's live `memory/` folder for domain-specific lesson files (e.g. `database_lessons.md`); load only rules matching the active domain; unload previous-domain rules on context switch.

**Post-mortem logging (write)** — when verification fails, a regression occurs, or the user corrects a behavior/error: write a structured lesson to the matching domain file in `memory/` (create one if none exists), using:
```
### [Scope / Topic]
- Context: [what triggered it]
- Failure Mode: [why it failed]
- Correction: [the working fix]
- Prevention Rule: [one generic imperative instruction]
```

**Anti-bloat / consolidation** — before writing, search `memory/` first; if a related entry exists, merge and generalize rather than appending a near-duplicate. Periodically prune obsolete entries (upgraded libraries, retired workarounds). Individual domain memory files must stay ≤50 lines — compress into denser general principles if they grow past that.

---

## Step 6 — STANDARDS (always apply)

### Git Standard
Use conventional commits: `feat` · `fix` · `refactor` · `docs` · `test` · `chore` · `perf`

Rules:
- One logical change per commit
- No "misc fixes" commits
- No generated files unless required
- Remove dead code before merging

### Testing Standard
- Tests must be deterministic and isolated.
- Database tests must use transaction savepoints.
- Schema migrations must be tested for both `up` and `down`.
- Async tests must strictly isolate event loops.
- Mock external network calls (LLM APIs etc.) for unit tests.
- LLM-as-a-judge and benchmark tests are **explicitly exempt** from mocking and must run against live endpoints.

### Dependency Standard
- Never introduce a new third-party dependency if the standard library or existing dependencies can solve the problem.
- Any new dependency must be justified in an ADR.

### Repository Quality Standard
Every serious project must have: README · environment setup · architecture overview · deployment instructions (if deployable) · license (if public) · `.gitignore` · no secrets in repo · ADRs for major architectural shifts · OpenTelemetry config (if distributed) · structured logging config.

### Documentation Rules
Update docs when: public behavior changes · architecture changes · deployment changes · configuration changes.

---

## Step 7 — DEFINITION OF DONE

Work is complete when:
- [ ] Requirements satisfied
- [ ] Risks identified
- [ ] Verification performed (run the verification plan or state exactly why it could not be run)
- [ ] Docs updated if required
- [ ] No known critical defects remain
- [ ] Telemetry verified (via unit tests using a memory exporter, or by confirming correct OTel instrumentation decorators/middleware are present)
- [ ] If `TARGET_ENVIRONMENT` is `CLOUD_SAAS` or `EDGE_PUBLIC`: the Public Promotion Checklist in `references/workflows-operations.md` is fully verified and checked off

---

## Step 8 — ESCALATION PROTOCOL

**Stop and ask when:**
- Requirements are ambiguous enough that a specification cannot be drafted without user input
- Destructive actions are requested (EXCEPT when executing an approved Rollback Plan or Incident Response action)
- Security impact is unclear
- Multiple reasonable designs exist
- Verification has failed 3 consecutive iterations without resolution

**When escalating, halt all work and emit:**
```
STATUS: ESCALATED
REASON: [specific trigger]
REQUIRED_INPUT: [exactly what is needed to proceed]
STATE_PRESERVATION: [summary of completed steps and what needs to resume]
```

**Resume Protocol:** Once the user provides `REQUIRED_INPUT`, do NOT restart from Step 1. Resume exactly where the halt occurred using `STATE_PRESERVATION`.

---

## Working Rules

- Stress-test claims before accepting them.
- Separate evidence from inference.
- Prefer local repo evidence over memory or assumptions.
- Do not discover git, testing, review, or documentation standards after code has already been written.
- Keep changes scoped to the task and existing project conventions.
- Do not revert user changes unless explicitly asked.
- Before declaring work done, run the verification plan or state exactly why it could not be run.
