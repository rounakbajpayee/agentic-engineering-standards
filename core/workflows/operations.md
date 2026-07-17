# OPERATIONS

Checklist:
- Deployment path known
- Rollback path known
- Monitoring exists
- Recovery path exists

Outputs:
Deployment Plan
Rollback Plan
Operational Risks

---

## Tier 1: Critical (Mandatory)

### Automated SSL Standard
- `LOCAL_PRIVATE`: Automated certificate provisioning is recommended via built-in reverse proxy ACME engines.
  - Must use the **DNS-01 challenge** integrated with the DNS provider's API token.
  - HTTP-01 challenge is forbidden for private-network services; it requires public inbound port exposure.
  - Self-signed certificates are forbidden on any user-facing service; browser trust errors are not acceptable.
  - Certificate renewal must be fully automated; no manual renewal procedures permitted.
- `CLOUD_SAAS` & `EDGE_PUBLIC`: TLS termination handled at the edge (proxy tunnel or managed load balancer). Origin-to-proxy encryption is still required.

---

## Tier 2: Operational (Recommended — Required Before Public Promotion)

### Supply Chain Security & Patch Cadence
- Applies to: `CLOUD_SAAS` & `EDGE_PUBLIC`.
- Container base images must be pinned to a specific digest or immutable version tag; `latest` is forbidden in production.
- Automated vulnerability scanning must run in CI on every build:
  - Container images: vulnerability scanner; builds must fail on HIGH or CRITICAL CVEs unless suppressed with documented justification.
  - Python: `pip audit` or `safety check`.
  - Node: `npm audit` or `yarn audit`.
- Base image rebuild and redeploy cadence: within 7 days of upstream patch for any HIGH or CRITICAL CVE.
- Dependency audit failures must block merge; suppressions require an ADR entry with expiry date.

### Data Resilience Blueprint (3-2-1-1 Backup Standard)
- Applies to: `CLOUD_SAAS` & `EDGE_PUBLIC`. Strongly recommended for `LOCAL_PRIVATE` with persistent user data.
- **3** total copies of all persistent data.
- **2** different storage media types (e.g., local NVMe + object storage).
- **1** offsite encrypted backup via secure backup tools to an immutable object store.
- **1** fully immutable/read-only snapshot copy (object lock or append-only repository; cannot be deleted by application credentials).
- Backup encryption keys must be stored separately from backup credentials and version-controlled securely.
- Automated recovery drills must be scheduled and documented; untested backups are not valid backups.
- Recovery Time Objective (RTO): **4 hours** baseline target. Recovery Point Objective (RPO): **24 hours** baseline target. Both must be defined, recorded, and validated per service.

### Infrastructure Healing
- Applies to: `CLOUD_SAAS` & `EDGE_PUBLIC`. Recommended for `LOCAL_PRIVATE` multi-container setups.
- All containers must define explicit resource quotas:
  - CPU limits and memory caps (`deploy.resources.limits` in Compose or equivalent).
  - Unbounded containers are forbidden on shared hosts; noisy-neighbor starvation is a production incident.
- Automated ephemeral container recycling schedule must be enforced to purge in-memory payloads and prevent long-running process drift.
  - Implement via scheduled restarts, cron-triggered container resets, or orchestrator liveness policies.
- Health checks must be defined on all stateful containers.

### Public Promotion Checklist
- This gate is mandatory before any service is promoted from `LOCAL_PRIVATE` to `EDGE_PUBLIC` or `CLOUD_SAAS`.
- All items must be verified and checked off before traffic is routed to the public tier.

#### Uptime & Health
- [ ] External, independent network status page configured.
  - Status page must be hosted on infrastructure independent of the monitored service.
- [ ] Application `/healthz` or `/ready` endpoint implemented and bound to reverse proxy health checks or circuit-breaker middleware.
- [ ] Custom 5xx error pages configured at the reverse proxy layer to replace raw gateway error messages (`Bad Gateway`, `Service Unavailable`).
  - Error pages must not expose stack traces, internal hostnames, or path information.

#### Security Gate
- [ ] All Tier 1 security requirements verified (ingress tunnel, egress deny policy, IAM/MFA, asymmetric routing, anti-lockout whitelist).
- [ ] Verbose error stack traces confirmed stripped from all client-facing responses (verified via `APP_ENV` / `SECURITY_PROFILE` environment variable).
- [ ] Container hardening verified: `read_only: true`, `no-new-privileges:true`, `tmpfs` with `noexec,nosuid,nodev`.
- [ ] Supply chain scan passed with no unresolved HIGH/CRITICAL findings.
- [ ] Execute secret-scanning validation: Run a secret scanner (e.g. `gitleaks` or `trufflehog`) to ensure zero secrets exist in repository history.

#### Legal & Compliance
- [ ] Data minimization audit completed: confirm only data strictly required for service function is collected and retained.
- [ ] Privacy Policy accessible and linked from all user-facing surfaces.
- [ ] Terms of Service accessible and linked where user accounts or data processing are involved.
- [ ] GDPR/applicable data protection obligations reviewed if service handles EU resident data.

---

## Rollback Plan

- **State Migration Reversal**: <!-- List exact migration rollback commands (e.g., `alembic downgrade -1`, schema revert scripts). Confirm idempotency. -->
- **Traffic Draining**: <!-- Document steps to drain active connections before cutover (e.g., reverse proxy weight-to-zero, upstream removal from load balancer pool). -->
- **Proxy Rerouting**: <!-- Define the exact reverse proxy config change or DNS TTL-aware switch required to reroute traffic back to the previous stable deployment. -->
- **Health-Check Confirmation Loop**: <!-- Specify the polling command and success criteria used to confirm the rolled-back service is healthy before closing the incident (e.g., `curl -f https://<host>/healthz` returning 200 for N consecutive checks). -->

---

## Operational Risks

- **Infrastructure Dependency Failures**: <!-- Enumerate critical upstream dependencies (DNS provider, tunnel provider, secret manager, object storage). Define the degraded-mode behavior or SLA impact for each. -->
- **Data Sync Loss**: <!-- Identify replication lag windows, async write paths, or cache layers where data loss is possible on failure. State the max acceptable loss window. -->
- **Single Points of Failure (SPOF)**: <!-- List any components with no redundant path (e.g., single-node database, single reverse proxy instance). Document the mitigation plan or accepted risk. -->
- **Hardware Capacity Constraints**: <!-- Record current headroom for CPU, memory, and storage on the host. Flag services at risk if a co-located container spikes. -->

---

## Tier 3: Advanced (Optional Active Defense)

### Canary & Deception Infrastructure
- Deploy Canary Tokens in container filesystems and fake credential files to alert on unauthorized access.
- Monitor honeypot paths (e.g., `/.env`, `/wp-admin`, `/config.php`) at the edge; hits trigger immediate IP ban.
- Canary alerts must route to an out-of-band notification channel (separate from primary application alerting).
