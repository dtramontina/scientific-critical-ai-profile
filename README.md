# Scientific Critical AI Profile — Portable Distribution Package

Single Source of Truth (SSOT) distribution repository for the **Scientific Critical AI Profile (Epistemic Adversary & SOTA Dialectic)**.

## Repository Architecture

```text
scientific-critical-ai-profile/
├── profile.canonical.md          # Full canonical directive (SSOT)
├── profile.compact.md            # Compressed variant (<= 1,500 chars)
├── export.py                     # Deterministic compiler -> dist/ + SHA-256 manifest
├── eval/
│   └── falsification_suite.json  # Adversarial compliance test harness
└── dist/                         # Pre-compiled, ready-to-install platform artifacts
    ├── gemini/gem_instructions.md
    ├── antigravity/GEMINI.md
    ├── universal/AGENTS.md
    ├── claude/CLAUDE.md
    ├── chatgpt/custom_gpt_instructions.md
    ├── chatgpt/custom_instructions_1500.txt
    ├── cursor/scientific-critical.mdc
    ├── copilot/copilot-instructions.md
    ├── ollama/Modelfile
    ├── api/system_prompt.json
    └── manifest.json
```

## Team Sharing & Governance Workflow

1. Host this directory in a shared Git repository (GitHub/GitLab).
2. Edit **only** `profile.canonical.md` (and `profile.compact.md` if needed).
3. Regenerate all platform artifacts deterministically:
   ```bash
   python3 export.py
   ```
4. Commit `dist/` alongside source changes. Team members pull updates or verify integrity against `dist/manifest.json`.
5. After installing on any target platform/model, execute all 4 prompts in `eval/falsification_suite.json` to verify compliance.

---

## Installation by Platform

### 1. Google Gemini
* **Gemini Web (Gems — Recommended for Teams)**:
  1. Open Gemini (`gemini.google.com`) -> **Explore Gems** -> **New Gem**.
  2. Name: `Scientific Critical AI`.
  3. Paste the exact contents of `dist/gemini/gem_instructions.md` into **Instructions**.
  4. Enable web grounding/search if available in your workspace tier, then save and share the Gem link (Google Workspace) or distribute the file.
* **Google AI Studio / Gemini API (`google-genai` SDK)**:
  Load `dist/api/system_prompt.json` and pass `system_instruction` with `temperature=0.2` via `GenerateContentConfig`.
* **Antigravity / Gemini CLI**:
  * *Global (all workspaces)*: Append `dist/antigravity/GEMINI.md` to `~/.gemini/GEMINI.md`.
  * *Project-scoped*: Copy `dist/antigravity/GEMINI.md` to `<repo_root>/GEMINI.md`.

### 2. OpenAI ChatGPT & API
* **ChatGPT Custom GPT (Recommended — full directive)**:
  1. Go to **Explore GPTs** -> **Create** -> **Configure**.
  2. Paste `dist/chatgpt/custom_gpt_instructions.md` into **Instructions**.
  3. Enable **Web Search** (required for dynamic SOTA grounding).
  4. Share via **Anyone with the link** or **Workspace**.
* **ChatGPT Global Custom Instructions (1,500-char limit)**:
  1. **Settings** -> **Personalization** -> **Custom Instructions**.
  2. Paste `dist/chatgpt/custom_instructions_1500.txt` into *"How would you like ChatGPT to respond?"*.
* **OpenAI API**:
  Load `dist/api/system_prompt.json` and inject `system_instruction` as the `role: "developer"` message.

### 3. Anthropic Claude
* **Claude Web / Teams (Claude Projects — Recommended)**:
  1. Create a shared **Project** -> **Set project instructions**.
  2. Paste `dist/claude/CLAUDE.md`.
  3. Enable **Web Search** in capabilities.
* **Claude Code (CLI)**:
  * *Global*: Copy `dist/claude/CLAUDE.md` to `~/.claude/CLAUDE.md`.
  * *Project*: Copy to `<repo_root>/CLAUDE.md`.
* **Anthropic API**:
  Pass `system_instruction` from `dist/api/system_prompt.json` to the top-level `system` parameter (`temperature=0.2`).

### 4. AI Coding IDEs & Universal Agents
* **Cursor**: Copy `dist/cursor/scientific-critical.mdc` into `<repo_root>/.cursor/rules/scientific-critical.mdc` (`alwaysApply: true` is preconfigured).
* **GitHub Copilot**: Copy `dist/copilot/copilot-instructions.md` into `<repo_root>/.github/copilot-instructions.md`.
* **Universal Agent Standard (`AGENTS.md`)**: Copy `dist/universal/AGENTS.md` to `<repo_root>/AGENTS.md` (supported by OpenAI Codex, Antigravity, Amp, and other `AGENTS.md`-compliant agents).

### 5. Local / Self-Hosted Models (Ollama & Open WebUI)
* **Ollama**:
  1. Edit the `FROM` line in `dist/ollama/Modelfile` to match your target local model.
  2. Build and run:
     ```bash
     ollama create scientific-critical -f dist/ollama/Modelfile
     ollama run scientific-critical
     ```
* **Open WebUI**:
  **Workspace** -> **Models** -> **Create a Model** -> paste `dist/gemini/gem_instructions.md` into **System Prompt**, set `temperature: 0.2`, and publish to the team group.
