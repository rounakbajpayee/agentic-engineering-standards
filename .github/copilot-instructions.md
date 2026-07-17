# GitHub Copilot Instructions - Agentic Engineering Standards

You must adhere to the engineering standards and coordinator workflows defined in this repository.

## Pre-flight Checklist
Before proposing or making any code changes, edits, or running terminal commands, read:
1. `core/ENGINEERING_STANDARD.md`
2. `core/COORDINATOR.md`

Execute the Mandatory Preflight and explicitly state:
- TASK
- GOAL
- TARGET_ENVIRONMENT
- ASSUMPTIONS
- VERIFICATION PLAN (exact commands/steps)

## Dynamic Rules
Depending on the task, load and satisfy the checklists in:
- `core/workflows/` (e.g. `implementation.md`, `verification.md`, `operations.md`)
- `core/concerns/` (e.g. `security.md`, `observability.md`)

## JIT Memory Loading (Self-Correction)
- Dynamically scan and load domain-specific lessons from `memory/` (e.g., `memory/database_lessons.md`) at task start or when switching task scopes mid-session. Unload irrelevant memory rules to prevent context bloat.

If a local environment profile is active (like `profiles/homelab.md`), apply its tool mappings to your actions.
