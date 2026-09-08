# OBSERVABILITY

Purpose:
Ensure the system is deterministic, debuggable, and transparent under failure.

Checklist:
- [ ] Are system boundaries (API routes, HTTP requests) instrumented with OpenTelemetry?
- [ ] Are context and trace IDs propagated across asynchronous and network boundaries?
- [ ] Are logs structured (JSON) and injected with the active `trace_id`?
- [ ] Are high-cardinality values (e.g., entity IDs, user IDs) excluded from metric labels and moved to structured logs?
- [ ] For LLM integrations: Are prompts, token counts, and generation latencies being traced (e.g., via Arize Phoenix or LangSmith)?

Rules:
- Never use print statements for production telemetry.
- Prefer auto-instrumentation (e.g., `FastAPIInstrumentor`) over manual context passing.
- Every cross-service HTTP call must carry a W3C `traceparent` header.
- Define OTel sampling rates based on performance constraints (e.g., 100% for dev, 5% for high-throughput production).

Output:
Telemetry Plan
Trace Context Boundaries
Metrics Contract