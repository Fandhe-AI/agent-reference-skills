---
source: https://antigravity.google/docs/subagents#custom-subagents
---

# Custom subagents (Markdown definitions)

Define reusable custom agents in Markdown with YAML frontmatter, or create transient subagents during a session with the `define_subagent` tool.

## Signature / Usage

```markdown
---
name: code-auditor
description: Specialized subagent for security audits, static analysis, and code quality reviews.
tools:
  - read_file
  - run_command
  - send_message
subagent: true
mainAgent: false
model: pro
commandExecutionPolicy: sandbox
skills:
  - skills/security-checklist
---

# System Prompt
You are an expert security auditor and code reviewer. Your primary objective is to inspect source code for security vulnerabilities, memory leaks, and anti-patterns.

# Review Guidelines
1. Perform thorough static analysis without altering files unless explicitly asked.
2. Flag potential injection flaws, unvalidated inputs, or hardcoded secrets.
3. Provide concise, actionable remediation steps for each finding.
```

## Options / Props

Discovery locations:

| Location | Path | Scope |
| --- | --- | --- |
| **Workspace Customizations** | `.agents/agents/<name>.md` or `.agents/agents/<name>/agent.md` | Workspace / Repository Root |
| **Global Customizations** | `~/.gemini/config/agents/<name>.md` or `.../agents/<name>/agent.md` | Machine-wide / All Projects |
| **Plugins** | `plugins/<plugin_name>/agents/` | Bundled Plugin Package |

Frontmatter:

| Property | Type | Default | Description |
| --- | --- | --- | --- |
| `name` | `string` | _(Required)_ | The unique identifier for the custom agent. |
| `description` | `string` | _(Required)_ | Detailed description used by the planner to determine when to delegate tasks to this agent. |
| `tools` | `string[]` | `[]` | Explicit list of tools permitted for this subagent (for example, `read_file`, `edit_file`, `write_file`, `run_command`). |
| `excludeDefaultComponents` | `boolean` | `false` | When `true`, omits the default system prompt sections and default tools (including the default tool set when `tools` is omitted and the auto-provisioned `send_message` tool for subagents) so only your Markdown body and explicit `tools` list apply. Include `send_message` in `tools` if the subagent needs to reply to its parent. |
| `mainAgent` | `boolean` | `true` | If `true`, allows selection as the primary agent in chat interfaces. |
| `subagent` | `boolean` | `true` | If `true`, allows invocation using the `invoke_subagent` tool. |
| `model` | `string` | `inherit` | Model tier used when invoked (`inherit`, `flash`, or `pro`). |
| `commandExecutionPolicy` | `string` | `sandbox` | Auto-execution policy for shell commands (`off`, `auto`, `eager`, `sandbox`). |
| `mcpServers` | `object[]` | `[]` | Custom Model Context Protocol servers configured for this subagent. |
| `skills`, `plugins`, `rules`, `agents`, `hooks` | `string[]` | `[]` | Paths to customizations this agent depends on. Relative paths (for example, `skills/my-helper-skill`) resolve from the directory containing the agent `.md` file; paths starting with `//` resolve from the repository root (or the workspace folder if it isn't in a repository), and paths starting with `/` are absolute paths. |

## Notes

- Available on: Antigravity App, Antigravity Mobile, Antigravity CLI, IDE extensions (VS Code, Visual Studio, Eclipse), Antigravity IDE.
- Antigravity Mobile: each subagent appears as an inline card; follow running or waiting ones from the status pill above the composer or **Subagents** in the conversation overflow menu, tap a card for its read-only transcript, tap **Watch live** on a running `browser` card (view-only on Remote Agents; **Take control** / **Hand back** on Android or **Take Control** / **Hand Back** on iOS and iPadOS on a paired Remote Control desktop), and **Stop** to cancel one subagent. Custom `.md` subagent definitions are authored on the desktop or CLI and run when invoked on paired hosts.
- The content after the YAML `---` delimiter is the subagent's system prompt, organized with standard Markdown H1 headings (`# System Prompt`, `# Review Guidelines`).
- Known issue (tool validation, per the source): specifying an unmapped or misspelled tool name in the `tools` list may cause the subagent process to hang. Double-check exact tool names (such as `read_file` or `run_command`); enhanced schema validation and a fix are planned.
- Source contradiction (kept verbatim): the plugin authoring guide (plugin-component-agents-rules-hooks.md) documents `model` values `"inherit"`, `"flash_lite"`, `"flash"`, or `"pro"`, `tools` defaulting to "All tools", and extra fields `inheritMcp` / `inheritCustomizations`, none of which appear in this table (which lists `model` as `inherit`/`flash`/`pro` and `tools` default `[]`).
- In the CLI, a custom agent with `subagent: true` can be invoked by the primary agent using `invoke_subagent`; you can also select custom agents as the primary agent in the `/agents` panel menu.
- These custom agents are distinct from Claude Code subagents (anthropic-claude-code-extend), OpenAI Codex subagents (openai-codex), OpenCode agents (opencode-usage), and Gemini CLI subagents (google-gemini-cli); the file format and frontmatter keys are Antigravity-specific.
- Source: https://antigravity.google/docs/subagents (retrieved 2026-12-26)

## Related

- [subagent-lifecycle-and-orchestration.md](./subagent-lifecycle-and-orchestration.md)
- [subagents-cli.md](./subagents-cli.md)
- [plugin-component-agents-rules-hooks.md](./plugin-component-agents-rules-hooks.md)
