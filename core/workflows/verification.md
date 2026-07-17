# VERIFICATION

Purpose:
Determine whether work is correct.

Checklist:
- Requirements satisfied
- Edge cases considered
- Failure modes reviewed
- Regressions reviewed (Scope limited to explicitly identified blast radius and direct dependencies).

AI / Non-Deterministic Features:
- For LLM-backed features, standard deterministic verification is insufficient.
- Use LLM-as-a-judge frameworks or benchmark datasets to evaluate outputs.
- Define pass/fail criteria before running evaluation (e.g., accuracy threshold, refusal rate).
- Log prompt, response, and judge verdict for auditability.

Severity:
CRITICAL
HIGH
MEDIUM
LOW
INFO

### Severity Grading Guidance
- `CRITICAL` / `HIGH`: Security control bypass; missing required encryption parameter; mandatory Tier 1 or Tier 2 enforcement absent; exposed secrets; unauthenticated access to protected resource.
- `MEDIUM`: Recommended hardening absent from a public-tier service; audit log gap; rate limiting missing on a non-auth endpoint.
- `LOW`: Style or convention deviation with no security or correctness impact.
- `INFO`: Optional active defense layer (Tier 3) not implemented; deception infrastructure absent.

Output:
Finding
Evidence
Impact
Recommendation

---

## Conditional Rules (Environment-Specific)

### Error Exposure (CLOUD_SAAS & EDGE_PUBLIC — Mandatory)
- Verbose error stack traces must be completely absent from all client-facing HTTP responses.
- Verify via:
  - Trigger a deliberate application error (e.g., invalid route, malformed payload, forced exception).
  - Confirm the response body contains only a generic error message with no stack trace, internal file path, module name, or line number.
  - Confirm the `APP_ENV` or `SECURITY_PROFILE` environment variable is set to the correct production value and the application branches correctly on it.
- `LOCAL_PRIVATE`: Stack traces may be present in responses for developer convenience. Must not be present if the service is accessible to any non-developer user.

### Data Deletion Integrity (CLOUD_SAAS & EDGE_PUBLIC — Mandatory)
- User-triggered account deletion or data purge requests must never execute direct, interactive SQL `DELETE` statements in the request lifecycle.
- Required implementation:
  - Deletion requests must write a soft-deletion state transition only (e.g., `is_deleted = true`, `deleted_at = NOW()`).
  - The actual data removal must be executed by a dedicated, low-privilege, offline background cron job running in a transaction-isolated context.
  - The cron job must operate under a database role with no `DROP`, `TRUNCATE`, or schema-modification privileges.
- Verify via:
  - Trigger a deletion request and inspect the database row immediately after; confirm the record is soft-deleted, not removed.
  - Confirm no `DELETE FROM` statement is present in the request handler code path for the deletion endpoint.
  - Confirm the background purge job exists, is scheduled, and its database role privileges are scoped correctly.
- Rationale: Direct `DELETE` in a request handler is exploitable via injection and creates unrecoverable data wipe vectors. Soft-deletion with offline purge provides an audit trail and injection blast-radius isolation.

---

## Executable Infrastructure Verification

Applies to: `CLOUD_SAAS` & `EDGE_PUBLIC`. Run all commands against the deployed target before closing a Public Promotion checklist.

### Ingress Tunnel Isolation Check
- **Command**: `nmap -p 80,443 <target_host_ip>`
- **Pass Criteria**: Both ports report `filtered` or `closed`. Any `open` result is a **CRITICAL** finding — raw inbound router port exposure confirmed.
- **Rationale**: Confirms the host is not accepting direct inbound connections; all traffic must transit the encrypted tunnel only.

### HTTP Security Headers Check
- **Command**: `curl -I -s -L https://<your-public-domain>`
- **Pass Criteria**: Response headers must contain all of the following:
  - `strict-transport-security` (value must include `max-age` ≥ 31536000 and `includeSubDomains`)
  - `content-security-policy` (non-empty explicit allowlist; absence or `*` wildcard is a **HIGH** finding)
  - `x-frame-options` (value `DENY` or `SAMEORIGIN`)
  - `x-content-type-options: nosniff`
- **Failure Action**: Any missing header on a public-tier service is graded `HIGH`. Absence of all headers is `CRITICAL`.

### Container Root Filesystem Hardening Check
- **Command**: `docker inspect --format='{{.HostConfig.ReadonlyRootfs}}' <container_id_or_name>`
- **Pass Criteria**: Output must return `true`.
- **Failure Action**: Output of `false` or empty is a **HIGH** finding — container is running with a writable root filesystem in violation of Tier 2 hardening requirements.
