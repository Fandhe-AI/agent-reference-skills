---
source: https://geminicli.com/docs/extensions/reference#custom-commands
---

# Extension contents: commands, hooks, skills, sub-agents

What an extension directory can bundle beyond the manifest: custom commands, hooks, agent skills, sub-agents, plus how command name conflicts resolve.

## Signature / Usage

For an extension named `gcp`:

- `commands/deploy.toml` becomes `/deploy`
- `commands/gcs/sync.toml` becomes `/gcs:sync` (namespaced with a colon)

Hooks are defined in `hooks/hooks.json`; skills in `skills/` (for example, `skills/security-audit/SKILL.md` exposes a `security-audit` skill); sub-agents as `.md` files in `agents/`.

```text
my-extension/
├── package.json
├── tsconfig.json
├── gemini-extension.json
├── src/
│   ├── index.ts
│   └── tools/
└── dist/
```

## Options / Props

| Directory / File | Description |
| --- | --- |
| `commands/` | TOML files providing custom commands; directory structure determines the command name. |
| `hooks/hooks.json` | Hooks for the extension. Hooks are not defined in the `gemini-extension.json` manifest. |
| `skills/` | Agent skill definitions, e.g. `skills/security-audit/SKILL.md`. |
| `agents/` | Sub-agent definition files (`.md`) in the extension root. |
| `policies/` | `.toml` policy files; see [extension-policy-engine.md](./extension-policy-engine.md). |

## Notes

- Sub-agents are a preview feature currently under active development.
- Conflict resolution: extension commands have the lowest precedence. If an extension command name conflicts with a user or project command, the extension command is prefixed with the extension name (for example, `/gcp.deploy`) using a dot separator.
- Gemini CLI extensions are a Gemini CLI mechanism, a different product from Claude Code plugins (anthropic-claude-code-extend), OpenAI Codex plugins (openai-codex), and OpenCode plugins (opencode-usage); the bundled skills and hooks are Gemini CLI's own, not Claude Code's.
- Source: https://geminicli.com/docs/extensions/reference (v0.72.1, retrieved 2026-12-07)
- The directory tree snippet is taken from https://geminicli.com/docs/extensions/best-practices.

## Related

- [extension-manifest.md](./extension-manifest.md)
- [agent-skills-overview.md](./agent-skills-overview.md)
- [hooks-overview.md](https://geminicli.com/docs/hooks)
