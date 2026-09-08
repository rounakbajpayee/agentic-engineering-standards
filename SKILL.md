---
name: "Agentic Engineering Standards"
description: "Rigorous agentic engineering pipeline, coordinator workflows, testing standards, and environment-driven configurations."
---

# Agentic Engineering Standards

You are equipped with the "Agentic Engineering Standards" skill. This framework governs how you coordinate, write, test, verify, and document software inside this workspace.

## System Instructions

Before writing code, editing files, making git commits, or running tests:
1. You must read `/core/ENGINEERING_STANDARD.md` and satisfy the Mandatory Preflight.
2. Follow the `/core/COORDINATOR.md` workflow checklist.
3. Dynamically load standard workflows from `/core/workflows/` (e.g. `implementation.md`, `verification.md`) and concerns from `/core/concerns/` (e.g. `security.md`, `security_classification.md`, `data_ontology_and_mcp.md`, `state_sandboxing_and_history.md`, `agent_feedback_and_evals.md`) matching the task type.
4. Execute Step 6b of the coordinator: dynamically scan and load domain-specific lessons from `/memory/` (e.g. `/memory/database_lessons.md`) JIT at task start or when switching task scopes mid-session. Unload irrelevant rules to prevent bloat.
5. If a local environment configuration exists (e.g. `/profiles/homelab.md`), load it to map the abstract tiers (LOCAL_PRIVATE, EDGE_PUBLIC, CLOUD_SAAS) to the local tools and networking configurations. You can execute `python scripts/discover_homelab.py` to automatically refresh this profile when changes are made to local system services or VPN interfaces.
6. Adhere to repository conventions, conventional git commits, and local testing isolation frameworks.
