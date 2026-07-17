# Agentic Engineering Standards

[![License: Apache 2.0](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](LICENSE)
[![Status: Release Ready](https://img.shields.io/badge/status-active-success.svg)](#)

A provider-agnostic, developer-first framework designed to guide AI coding assistants (such as Claude, Gemini, Cursor, Windsurf, and Copilot) to produce robust, secure, and well-verified software.

By loading these standards, your AI coding assistant is constrained to follow a rigorous engineering pipeline (coordinator routing, mandatory pre-flight checks, testing isolation, and environment-driven configurations) before writing or editing code.

---

## Repository Structure

```
├── README.md               <- This guide
├── LICENSE                 <- Apache 2.0 License
├── .gitignore              <- Excludes private local profiles
├── SKILL.md                <- Gemini Skill entrypoint
├── .cursorrules            <- Cursor editor rules
├── .windsurfrules          <- Codeium Windsurf rules
├── system_prompt.md        <- Copy-pasteable prompt for Claude/Custom GPTs
├── .github/
│   └── copilot-instructions.md <- GitHub Copilot rules
├── core/                   <- Abstract, core standards (Public)
│   ├── COORDINATOR.md       <- Routing & lifecycle execution
│   ├── ENGINEERING_STANDARD.md <- Core rules & preflight checklist
│   ├── REPOSITORY_DISCOVERY.md <- Pre-analysis file discovery rules
│   ├── concerns/            <- Domain-specific rules (security, observability, etc.)
│   └── workflows/           <- Phase-specific workflows (implementation, verification)
└── profiles/               <- Local env configurations (Example provided)
    └── homelab.md.example   <- Concrete mapping template for your homelab/servers
```

---

## Installation & Setup

### 1. Cursor
Copy `.cursorrules` to the root of your project workspace. Cursor will automatically read and apply the standards to all Composer and Agent prompts.

### 2. Codeium Windsurf
Copy `.windsurfrules` to the root of your project workspace. Windsurf will apply the instructions to all agent interactions.

### 3. GitHub Copilot
Copy `.github/copilot-instructions.md` to the root of your repository. Copilot will respect these rules during chat and workspace sessions.

### 4. Gemini / Antigravity
Clone this repository directly into your local Gemini global config directory:
```bash
git clone https://github.com/your-username/agentic-engineering-standards.git ~/.gemini/config/skills/agentic-engineering-standards
```
Gemini will automatically discover the skill and load it when the standards trigger is matched.

### 5. Claude Desktop App (Local Agent Mode)
Import the pre-packaged skill directly into Claude Desktop:
1. Open Claude Desktop.
2. Open the Skill Manager (Manage Skills) in the app settings.
3. Click "Install Skill" and select the `agentic-engineering-standards.skill` file located at the root of this repository.

### 6. Claude Projects / Custom GPTs / LLM API Tiers
Copy the formatted prompt template inside `system_prompt.md` and paste it directly into the system instructions or project instructions.

---

## Personalizing for Your Infrastructure (Profiles)

To keep the core standards clean and reusable for the public, they are written to refer to abstract environment tiers (`LOCAL_PRIVATE`, `EDGE_PUBLIC`, `CLOUD_SAAS`). 

To map your specific tools (e.g. Traefik, Tailscale, Docker services, backups) to these tiers:
1. Run the local discovery script to auto-generate your active profile from your running Tailscale configuration and Docker compose service mappings:
   ```bash
   python scripts/discover_homelab.py
   ```
   This will scan sibling workspaces and build your active local profile at `profiles/homelab.md`.
2. Alternatively, copy the example template to construct your own manually:
   ```bash
   cp profiles/homelab.md.example profiles/homelab.md
   ```
The `.gitignore` is configured to prevent your private `profiles/homelab.md` file from ever being committed to your public Git history, keeping your host details secure.

---

## Contribution

Contributions are welcome! Please open an issue or submit a pull request if you have ideas for improving the core developer/agent coordinator pipeline or adding more IDE adapters.

## License

This project is licensed under the Apache 2.0 License - see the [LICENSE](LICENSE) file for details.
