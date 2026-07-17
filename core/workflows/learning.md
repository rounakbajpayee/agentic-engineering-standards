# LEARNING & CONSOLIDATION WORKFLOW

## Purpose
Enforce continuous self-correction and memory consolidation for AI agents and developers. This ensures past mistakes, corrections, and lessons are carried forward without bloated context.

---

## 1. Just-In-Time (JIT) Memory Loading (Read Rule)
At the start of any session, or **immediately when switching contexts or domains mid-task**:
1. Scan the local `/memory` folder for domain-specific markdown files (e.g. `/memory/database_lessons.md` or `/memory/frontend_lessons.md`).
2. Read and load **only** the rules that correspond to the active task domain.
3. If changing tasks mid-session, unload previous rules and load the new domain-specific rules to maintain a low-token, high-relevance context.

---

## 2. Post-Mortem Logging Protocol (Write Rule)
When a verification fails, a regression occurs, or when the user corrects a behavior/error:
1. Write a structured lesson entry to the matching domain file in `/memory/` (or create a new domain file if none exists).
2. Do not append redundant lines. You must apply the **Consolidation Protocol**.

### Lessons Learned Schema:
```markdown
### [Scope / Topic Name] (e.g., Python 3.13 SQLite Mocking)
- **Context**: [Briefly state what triggered the issue]
- **Failure Mode**: [Describe why it crashed or failed]
- **Correction**: [The working code/config fix]
- **Prevention Rule**: [Write a single, generic imperative instruction to prevent this in the future]
```

---

## 3. Anti-Bloat & Consolidation Protocol
To prevent memory files from poisoning the LLM's context window over time:
- **Consolidation**: When writing, search `/memory` first. If a related issue is found, merge and generalize the prevention rules (e.g., generalizing "use exact tag for flask" and "use exact tag for postgres" into "pin container base digests").
- **Pruning**: Periodically scan and delete obsolete records (e.g., rules for a library version that has been upgraded, or workarounds for tools no longer in use).
- **Size Ceiling**: Individual domain memory files must never exceed **50 lines** of content. If a file grows beyond 50 lines, compile and compress the rules into high-density, general principles.
