#!/usr/bin/env python3
"""
Deterministic compiler/exporter for the Scientific Critical AI Profile.
Generates platform-specific installation artifacts from a single canonical source
and emits a SHA-256 manifest to prevent team-wide prompt drift.
"""

from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CANONICAL_PATH = ROOT / "profile.canonical.md"
COMPACT_PATH = ROOT / "profile.compact.md"
DIST = ROOT / "dist"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def write_artifact(rel_path: str, content: str, manifest_files: dict[str, dict]) -> None:
    target = DIST / rel_path
    target.parent.mkdir(parents=True, exist_ok=True)
    encoded = content.encode("utf-8")
    target.write_bytes(encoded)
    manifest_files[rel_path] = {
        "bytes": len(encoded),
        "chars": len(content),
        "sha256": sha256_bytes(encoded),
    }


def main() -> None:
    canonical = CANONICAL_PATH.read_text(encoding="utf-8").strip() + "\n"
    compact = COMPACT_PATH.read_text(encoding="utf-8").strip() + "\n"

    if len(compact) > 1500:
        raise ValueError(
            f"profile.compact.md exceeds ChatGPT Custom Instructions 1500-char limit ({len(compact)} chars)."
        )

    manifest_files: dict[str, dict] = {}

    # 1. Google Gemini Gem (plain instructions)
    write_artifact("gemini/gem_instructions.md", canonical, manifest_files)

    # 2. Antigravity / Gemini CLI global & workspace rule
    write_artifact("antigravity/GEMINI.md", canonical, manifest_files)

    # 3. Universal Agent Standard (AGENTS.md — Codex, Antigravity, Amp, etc.)
    write_artifact("universal/AGENTS.md", canonical, manifest_files)

    # 4. Anthropic Claude (Claude Projects & Claude Code CLAUDE.md)
    write_artifact("claude/CLAUDE.md", canonical, manifest_files)

    # 5. OpenAI ChatGPT Custom GPT (up to 8,000 chars)
    write_artifact("chatgpt/custom_gpt_instructions.md", canonical, manifest_files)

    # 6. OpenAI ChatGPT Custom Instructions (<= 1,500 chars)
    write_artifact("chatgpt/custom_instructions_1500.txt", compact, manifest_files)

    # 7. Cursor IDE Rule (.cursor/rules/scientific-critical.mdc)
    cursor_mdc = (
        "---\n"
        "description: Scientific Critical AI Profile — Epistemic Adversary & SOTA Dialectic\n"
        "globs:\n"
        "alwaysApply: true\n"
        "---\n\n"
        f"{canonical}"
    )
    write_artifact("cursor/scientific-critical.mdc", cursor_mdc, manifest_files)

    # 8. GitHub Copilot Repository Instructions (.github/copilot-instructions.md)
    write_artifact("copilot/copilot-instructions.md", canonical, manifest_files)

    # 9. Ollama Modelfile (template for local models)
    escaped_system = canonical.replace('"""', '\\"\\"\\"')
    modelfile = (
        "# Replace base model with your preferred local weights (e.g., qwen3:32b, llama3.3:70b, deepseek-r1:32b)\n"
        "FROM qwen3:32b\n\n"
        "PARAMETER temperature 0.2\n"
        "PARAMETER top_p 0.85\n\n"
        f'SYSTEM """\n{escaped_system}"""\n'
    )
    write_artifact("ollama/Modelfile", modelfile, manifest_files)

    # 10. Unified API System Prompt JSON (Gemini API, OpenAI API, Anthropic API)
    api_payload = {
        "profile_name": "Scientific Critical AI Profile",
        "version": "1.0.0",
        "system_instruction": canonical.strip(),
        "recommended_sampling": {
            "temperature": 0.2,
            "top_p": 0.85,
            "rationale": "Low temperature reduces stochastic sycophancy and citation hallucination."
        },
        "sdk_mappings": {
            "google_genai": "config=types.GenerateContentConfig(system_instruction=payload['system_instruction'], temperature=0.2)",
            "openai": "messages=[{'role': 'developer', 'content': payload['system_instruction']}, ...]",
            "anthropic": "system=payload['system_instruction'], temperature=0.2"
        }
    }
    write_artifact("api/system_prompt.json", json.dumps(api_payload, indent=2) + "\n", manifest_files)

    # 11. Manifest with integrity hashes
    manifest = {
        "name": "scientific-critical-ai-profile",
        "version": "1.0.0",
        "built_at_utc": datetime.now(timezone.utc).isoformat(),
        "canonical_sha256": sha256_bytes(canonical.encode("utf-8")),
        "compact_sha256": sha256_bytes(compact.encode("utf-8")),
        "artifacts": manifest_files,
    }
    write_artifact("manifest.json", json.dumps(manifest, indent=2) + "\n", {})

    print(f"Exported {len(manifest_files)} platform artifacts to {DIST}")


if __name__ == "__main__":
    main()
