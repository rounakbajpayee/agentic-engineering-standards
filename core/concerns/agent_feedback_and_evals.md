# AGENT FEEDBACK AND EVALUATION STANDARD

## Purpose
Establishes implicit, zero-friction feedback collection and automatic prompt self-tuning from human edits and corrections.

## Core Rules

### 1. Implicit Shadow Capture
- Whenever an AI agent outputs a draft artifact (code file, document, PR body, email draft), a background watcher MUST save a raw shadow copy (`<filename>.agent_raw`).

### 2. Automatic Diff Detection
- When a developer edits or commits over an agent-generated file, Git post-commit hooks or file watchers MUST compute `diff(agent_raw, user_final)`.

### 3. Feedback Ingestion & Self-Tuning
- If `diff != 0`, the system MUST automatically record `(Task Prompt, Agent Output, User Correction)` to a local feedback log (`agent_feedback.jsonl`).
- Sub-agent routers MUST dynamically inject recent relevant feedback triplets into system prompts as **Few-Shot Examples** to continuously align model performance to developer preferences.
