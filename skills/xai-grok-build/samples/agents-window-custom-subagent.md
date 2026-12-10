---
source: https://docs.grok.com/build/agents-window/subagents
---

# Agents Window custom subagent file

Define a custom subagent as a markdown file with YAML frontmatter in `.cursor/agents/`.

## Signature / Usage

Ask Agent to create one:

```text
Create a subagent file at .cursor/agents/verifier.md with YAML frontmatter (name, description) followed by the prompt. The verifier subagent should validate completed work, check that implementations are functional, run tests, and report what passed vs what's incomplete.
```

Or write the file by hand:

```text
---
name: security-auditor
description: Security specialist. Use when implementing auth, payments, or handling sensitive data.
model: inherit
readonly: true
---

You are a security expert auditing code for vulnerabilities.

When invoked:
1. Identify security-sensitive code paths
2. Check for common vulnerabilities (injection, XSS, auth bypass)
3. Verify secrets are not hardcoded
4. Review input validation and sanitization

Report findings by severity:
- Critical (must fix before deploy)
- High (fix soon)
- Medium (address when possible)
```

## Options / Props

| Type | Location | Where it loads |
| --- | --- | --- |
| Project subagents | `.cursor/agents/` | Editor, legacy CLI (`cursor-agent`), and Cloud Agents, for the current project |
| | `.claude/agents/` | Current project only (Claude compatibility) |
| | `.grok/agents/` | Same as `.cursor/agents/` (Grok compatibility) |
| User subagents | `~/.cursor/agents/` | Editor, for every project you open, and self-hosted workers |
| | `~/.claude/agents/` | All projects for current user (Claude compatibility) |
| | `~/.grok/agents/` | Editor only (Grok compatibility) |

## Notes

- This sample covers the Agents Window. The Terminal UI reads `.grok/agents/` and `~/.grok/agents/` and has different built-ins (`general-purpose`, `explore`, `plan`).
- Project subagents take precedence when names conflict; `.cursor/` takes precedence over `.claude/` or `.grok/`.
- Subagents start with a clean context; the parent includes the needed information in the prompt.
- Grok Build subagents are separate from Claude Code subagents, OpenAI Codex subagents, and OpenCode agents, although it reads `.claude/agents/` for compatibility.
- Source: https://docs.grok.com/build/agents-window/subagents (retrieved 2026-12-07; product naming re-checked against the source 2026-12-10)

## Related

- [Agents Window skill folder](./agents-window-skill-folder.md)
- [subagents reference (Agents Window)](../references/agents-window/subagents.md)
- [subagents reference (Terminal UI)](../references/terminal-features/subagents.md)
