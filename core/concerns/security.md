# SECURITY

Check auth, authorization, secrets, validation, injection, data exposure.
Output only relevant findings.

Environment scope applies to all rules below:
- `CLOUD_SAAS`: Multi-tenant cloud. Highest enforcement.
- `EDGE_PUBLIC`: Self-managed hardware, external users. Zero-Trust mandatory.
- `LOCAL_PRIVATE`: Private mesh/LAN only. Usability-first, correctness-focused.

---

## Tier 1: Critical (Mandatory Enforcement)

### Ingress Controls
- `CLOUD_SAAS` & `EDGE_PUBLIC`: All traffic must route exclusively through outbound-only encrypted tunnels or reverse proxy ingress.
  - Raw port forwarding and open inbound router ports (80/443) are strictly forbidden without edge routing validation.
- `LOCAL_PRIVATE`: Services must bind exclusively to loopback, local LAN interfaces, or private overlay networks (VPNs).
  - Public DNS exposure or public routing of private services is forbidden.

### Egress Controls
- `CLOUD_SAAS` & `EDGE_PUBLIC`: Container egress must be restricted to an explicit allowlist of required destinations.
  - Default-deny outbound policy required; arbitrary outbound access from application containers is forbidden.
  - Implement at the container network level (Docker network policy, firewall rules, or security gateway).
- `LOCAL_PRIVATE`: Egress allowlisting is recommended but not mandatory. Uncontrolled egress must be documented as an accepted risk.

### Identity & Access Management (IAM)
- `CLOUD_SAAS` & `EDGE_PUBLIC`: Centralized Identity Provider (IdP) must enforce MFA via phish-resistant WebAuthn or hardware keys for all public-facing traffic.
  - Password-only authentication is forbidden for any externally routed service.
- `LOCAL_PRIVATE`: Single-factor or cookie-persistent authentication is standard.
  - Repeated authentication challenges should be minimized on casual daily-use routes unless dealing with destructive actions.

### Asymmetric Ingress Routing
- Applies to all environments.
- Infrastructure management surfaces (reverse proxy dashboards, container managers, database ports, SSH) must bind exclusively to the private administrative overlay network interface.
- These surfaces must never be mapped to public tunnels or public DNS records under any circumstances.

### Anti-Lockout Protection
- Automated log-parsing ban engines must enforce a hardcoded IP whitelist containing:
  - Local LAN subnets
  - Private VPN/overlay IP ranges
- Whitelist must be static and version-controlled. Runtime modification requires explicit operator action.

---

## Tier 2: Operational (Recommended Infrastructure Hardening)

### Container Hardening
- `CLOUD_SAAS` & `EDGE_PUBLIC`: Containers must run with:
  - `read_only: true` root filesystem
  - `security_opt: [no-new-privileges:true]`
  - Writable locations (`/tmp`, runtime scratch) mounted as size-capped `tmpfs` with `noexec,nosuid,nodev` flags.
- `LOCAL_PRIVATE`: Hardening is recommended but not enforced.

### Transport Timeouts
- `CLOUD_SAAS` & `EDGE_PUBLIC`: Reverse proxies must define explicit transport timeouts (read, write, idle timeouts).
  - Per-client connection limits enforced to neutralize resource starvation.

### HTTP Security Headers
- `CLOUD_SAAS` & `EDGE_PUBLIC`: All web-facing responses must include:
  - `Strict-Transport-Security` (HSTS, min 1 year, includeSubDomains)
  - `Content-Security-Policy` (CSP explicit allowlist)
  - `X-Content-Type-Options: nosniff`
  - `X-Frame-Options: DENY` or `SAMEORIGIN`
  - `Referrer-Policy: strict-origin-when-cross-origin`
- Headers must be set at the reverse proxy or API gateway layer, not solely in application code.

### Rate Limiting
- `CLOUD_SAAS` & `EDGE_PUBLIC`: Per-client/per-IP rate limiting must be enforced at the application or gateway layer.
  - Authentication endpoints must have stricter limits than general API routes.
  - 429 responses must not reveal internal quota logic.
- Distinct from transport-layer timeout configuration; both are required.

### Log Injection Protection
- Public-tier applications must not log raw unvalidated string parameters.
- All structured logs must enforce schema-validated JSON formatting.
- Log pipelines must sanitize newline characters (`\n`, `\r`) and ANSI escape sequences from user-controlled input before writing.

### Audit Log Requirements
- `CLOUD_SAAS` & `EDGE_PUBLIC`: The following event classes must produce structured audit log entries:
  - Authentication attempts (success and failure), including source IP and user agent.
  - Privilege escalation or admin action execution.
  - Access to PII or sensitive data fields.
  - Secret read/write events (where observable at application layer).
- Audit logs must be append-only, retained for a minimum of 90 days, and shipped to a WORM (Write Once, Read Many) tamper-proof log storage tier. Logs must be stored separately from application debug logs.
- `LOCAL_PRIVATE`: Audit logging is recommended for admin actions; not mandatory.

### Secret Storage & Rotation
- Never commit secrets. Use environment variables (`os.environ` / `process.env`) for all credentials.
- Document required environment variables in a `.env.example` file.
- `CLOUD_SAAS`: Migrate away from local `.env` storage. Inject secrets exclusively via the secure pipeline's secret manager.
- `EDGE_PUBLIC` & `LOCAL_PRIVATE`: `.env` files are acceptable; must be excluded from version control and stored with restrictive filesystem permissions (600).
- Rotation policy:
  - `CLOUD_SAAS`: Credentials for external services must have a documented maximum rotation interval of 90 days. This is a mandatory ceiling. Rotation must be automated where the provider supports it.
  - `EDGE_PUBLIC`: Rotation on suspected compromise is mandatory; scheduled rotation is recommended.
  - All environments: Revocation procedure must be documented alongside each credential's `.env.example` entry.

### Supply Chain & Dependency Security
- `CLOUD_SAAS` & `EDGE_PUBLIC`: Dependency vulnerability scanning must run in CI on every build:
  - Python: `pip audit` or `safety check`
  - Node: `npm audit` or `yarn audit`
  - Container images: `trivy` or `grype` image scan; builds must fail on HIGH or CRITICAL CVEs unless suppressed with documented justification.
- Container base images must be pinned to a specific digest or version tag; `latest` is forbidden in production.
- Base image update cadence: rebuild and redeploy when upstream patches a HIGH/CRITICAL CVE within 7 days of patch availability.
- `LOCAL_PRIVATE`: Scanning is recommended; `latest` pinning should be avoided.

---

## Tier 3: Advanced (Optional Active Defense)

### Cyber Deception Framework
- `CLOUD_SAAS` & `HOMELAB_PUBLIC`: Expose fake vulnerability paths (e.g., `/wp-admin`, `/.env`) configured to trigger an immediate edge-level IP ban.
- Plant Canary Tokens inside container file paths to alert on filesystem breach.

### Edge Triage
- `CLOUD_SAAS` & `HOMELAB_PUBLIC`: Enforce geographic ASN blocking and trigger silent CAPTCHAs or challenges at the Cloudflare edge for traffic originating from known cloud-hosting datacenter networks (AWS, Linode, DigitalOcean) to neutralize automated scanners.
