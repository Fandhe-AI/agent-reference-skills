---
source: https://antigravity.google/docs/learn/verification-and-guardrails
---

# Verification and guardrails

AI models can write plausible code that breaks at runtime, misses an edge case, or calls an unrecognized API. Treat verification as part of the prompt, not an afterthought.

## Signature / Usage

Standing `Deny` rules in Permissions block destructive commands and protect sensitive paths regardless of preset:

```text
command(rm -rf)                    # Block destructive deletions
command(regex:curl .*)             # Block unvetted curl downloads
command(sudo)                      # Block sudo privileges
write_file(.git/)                  # Safeguard Git history
write_file(/home/user/.ssh)        # Safeguard SSH keys
```

A verification prompt:

```prompt
Run the unit tests, start the local dev server, and use /browser to verify the main flow loads with zero console errors and no horizontal overflow on desktop and mobile viewports.
```

## Options / Props

### Layered verification loop

| Verification layer | What it catches | Example in Antigravity |
| --- | --- | --- |
| **Type checks and linters** | Syntax errors, bad imports, and mismatched types. | Ask the agent to run `tsc --noEmit`, `eslint`, or `go vet` after edits. |
| **Unit tests** | Logic regressions and broken math or data transformations. | Keep pure logic separate from UI code so `npm test` or `pytest` finishes in milliseconds. |
| **Live browser checks** | Blank renders, broken layouts, 404 assets, and console errors. | Use Browser use or `/browser` to click through flows and inspect screenshots. |
| **Independent review** | Missed edge cases, weakened assertions, and unrequested edits. | Pair workers with `@verifier` in `/swarm` and inspect diffs in Review changes or `/diff`. |

### Failure modes unit tests miss

| Failure mode | Why unit tests miss it | Antigravity guardrail |
| --- | --- | --- |
| **Unrecognized API or outdated flag** | Mocks hide real upstream signatures. | Ground prompts in package manifests or the Google Developer Knowledge MCP server. |
| **Blank canvas, bad layout, or 404 assets** | Unit tests run without a live DOM or WebGL renderer. | Run Browser use or `/browser` to verify console output and screenshots. |
| **Weakened or deleted assertions** | The suite still passes after loosening checks. | Review test diffs first in **Review** or `/diff`, or run a cross-model `@verifier` in `/swarm`. |
| **Unsafe shell command or secret read** | Unit tests do not enforce host boundaries. | Combine the Terminal sandbox, `Deny` rules, and `PreToolUse` Hooks. |

## Notes

- Source: https://antigravity.google/docs/learn/verification-and-guardrails (retrieved 2026-12-26). The Permissions page is more specific on where **Auto** is available beyond personal accounts; see the permissions reference in this skill
- Antigravity permissions, sandbox, and hooks are separate from the same-named concepts in Claude Code, OpenAI Codex, and OpenCode (see the anthropic-claude-code-admin, anthropic-claude-code-extend, openai-codex, and opencode-usage skills).

### Guardrails that protect your machine

- **Permissions (`Deny > Ask > Allow`)**: control file access (`read_file`, `write_file`), shell commands (`command`), web URLs (`read_url`, `execute_url`, `download_url`), and MCP tools (`mcp`). Conflicting rules always evaluate in priority order: Deny > Ask > Allow.
- **Terminal sandbox**: isolates shell commands at the OS level (Linux namespaces, macOS `sandbox-exec`, and Windows process security environments on Windows 11 24H2+). Outbound network access is blocked by default (only `read_url` domains are allowlisted), and sensitive files like `~/.ssh` and `.env` are blocked.
- **Lifecycle hooks**: deterministic shell scripts in `.agents/hooks.json` or `~/.gemini/config/hooks.json` (`PreToolUse`, `PostToolUse`). Unlike prompt instructions, hooks run every time and can block unsafe commands or run linters automatically.
- **Plan approval (Artifact review)**: controls **Plan Review Policy** (**Always Ask** vs. **Always Proceed**) for implementation plans. Invoking `/plan` always pauses for your approval before code edits begin.
- **Diff review (Review changes)**: inspect Git diffs file by file, leave inline line comments for the agent, stage or discard files, and commit when satisfied.

### Guardrails by surface: Antigravity App

- **Permission presets**: choose **Request Review**, **Auto**, or **Turbo** (`v2.39.0+`; earlier versions had a separate **Default** row). **Request Review** runs commands in the sandbox when available and asks outside (or asks before every command if the sandbox isn't available). **Auto** checks safe host commands automatically (`v2.23.0+` macOS/Linux, `v2.26.0+` Windows, personal accounts). Switch presets in **Settings**, per project, or from the message box.
- **Built-in browser guardrails**: on personal Google Accounts, Google Workspace pay-as-you-go, Gemini Team, and Gemini Enterprise plans (with **Browser access** enabled), and connected Google Cloud pay-as-you-go projects, the built-in browser isolates `localhost` by port and masks sign-in or payment frames. File uploads (and `data:`/`blob:` downloads) require one-time approval, while standard file downloads (`v2.31.0+`) prompt per domain unless allowed by **Browser Actuation Rules** or **Turbo**. Free-tier or unmanaged Google Workspace accounts use `/browser` with local Chrome (`v144+`).
- **Review pane**: open **Review** from **Overview** (Cmd + Option + O or Ctrl + Alt + O). Inspect **Uncommitted**, **Branch**, or **Agent Edits** diffs and send inline comments.

### Guardrails by surface: Antigravity CLI

- **Execution modes**: press Shift + Tab to cycle between `default`, `accept-edits`, `auto`, and `plan`. `auto` is the default since `v1.5.7` where available and enables the sandbox automatically. Outside `auto` mode, enable the sandbox with `agy --sandbox` or `"enableTerminalSandbox": true`.
- **Browser checks**: run `/browser` against local Google Chrome (`v144+`) with remote debugging enabled.
- **Interactive diff viewer**: run `/diff` to inspect **All Changes**, **Per Turn**, and **Commit Tree** views. Press c on any line to attach feedback for your next prompt.

### Catch hallucinations before they ship

- Ground the agent in primary sources: real workspace files, package manifests (`package.json`, `pyproject.toml`), or the Google Developer Knowledge MCP server instead of model memory.
- Keep tests honest: review test diffs alongside implementation diffs so a failing assertion is fixed at the root cause, never deleted or loosened.
- Inspect visual output directly: for frontend, canvas, or 3D apps, passing unit tests do not prove the page renders cleanly.
- Check test files first when reviewing a diff in **Review** or `/diff`. For high-stakes changes, run `/swarm` and pin `@verifier` to a different model.

## Related

- [How AI agents work](./how-agents-work.md)
- [Build a playable 3D browser world](./build-3d-browser-world.md)
- [Learn overview](./overview.md)
