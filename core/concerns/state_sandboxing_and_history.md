# STATE SANDBOXING AND HISTORY STANDARD

## Purpose
Enforces execution isolation, state branching, and rollback capabilities for both Git-tracked repositories and non-Git assets.

## Core Rules

### 1. Code & Repository Sandboxing
- Automated agents and scripts MUST NOT write mutating code changes directly to `main` on first execution.
- All agent modifications MUST occur on ephemeral branches (`agent/task-{id}`) or isolated workspace directories (`/scratch/`).
- Merging to `main` requires passing automated verification suites or human-in-the-loop approval.

### 2. Non-Git File Sandboxing (`.sandbox/`)
- For non-git files (SQLite `.db` files, binary media, `.env` configs), mutations MUST execute against a staged draft copy inside `.sandbox/` (`<filename>.agent_draft`).
- Atomic swap to production target occurs ONLY after verification succeeds.

### 3. Local Shadow History & Rollbacks (`.shadow_history.db`)
- Non-git file staging events MUST register a snapshot entry in a local SQLite ledger (`.shadow_history.db`).
- Snapshot records MUST store `(file_path, sha256_hash, timestamp, diff_or_blob, author)`.
- System MUST support 1-command rollback for non-git files (`shadow-rollback --file <path>`).
