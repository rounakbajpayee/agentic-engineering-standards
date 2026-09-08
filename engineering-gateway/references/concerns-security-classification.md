# DATA SECURITY CLASSIFICATION AND ROUTING STANDARD

## Purpose
Establishes data classification labels, inheritance rules, and routing boundaries for privacy, credential safety, and cloud LLM execution.

## Core Rules

### 1. Data Classification Matrix
Every data asset (file, note, DB record, image, API payload) MUST be categorized under one of 4 security classes:

| Class | Definition | Allowed Execution Boundaries |
| :--- | :--- | :--- |
| `RESTRICTED` | Air-gapped / Private credentials, master keys, sensitive personal media, health logs. | **LOCAL ONLY.** Strictly prohibited from external API or cloud LLM calls. Processed exclusively via local models (rapid-mlx / local MLX engines) or deterministic code. |
| `CONFIDENTIAL` | PII, financial records, personal emails, internal user logs, private client data. | Cloud LLM execution permitted **ONLY AFTER** automated PII redaction/masking. |
| `INTERNAL` | Personal project code, architecture docs, non-sensitive notes, homelab configs. | Commercial cloud LLMs permitted (Gemini, Claude, OpenAI) under standard privacy settings. |
| `PUBLIC` | Open-source code, public web data, published docs, open RSS feeds. | Zero network or model restrictions. |

### 2. Label Storage & Inheritance
- **Markdown / Notes:** Defined in YAML frontmatter (`security_class: RESTRICTED`).
- **Media & Binaries:** Stored in sidecar JSON metadata (`<filename>.meta.json`).
- **Database Tables:** Stored in mandatory `security_class` column on entity models.
- **Inheritance Rule:** Any derivative output, summary, note, or vector embedding generated from a source payload MUST inherit the highest security class of its inputs.

### 3. LLM Router Gatekeeping
- System routers MUST inspect input data tags before invoking external APIs.
- If payload is `RESTRICTED`, the router MUST reroute the request to local models (e.g., local rapid-mlx endpoint on LAN) or abort external transmission.
