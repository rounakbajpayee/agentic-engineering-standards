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
3. Dynamically load standard workflows from `/core/workflows/` (e.g. `implementation.md`, `verification.md`) and concerns from `/core/concerns/` (e.g. `security.md`, `observability.md`) matching the task type.
4. If a local environment configuration exists (e.g. `/profiles/homelab.md`), load it to map the abstract tiers (LOCAL_PRIVATE, EDGE_PUBLIC, CLOUD_SAAS) to the local tools and networking configurations.
5. Adhere to repository conventions, conventional git commits, and local testing isolation frameworks.
