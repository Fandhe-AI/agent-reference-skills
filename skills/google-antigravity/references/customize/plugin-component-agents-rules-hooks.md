---
source: https://antigravity.google/docs/build-plugins#authoring-plugin-components
---

# Plugin components: subagents, rules, and lifecycle hooks

Author custom agents, rules, and lifecycle hooks bundled in a plugin.

## Signature / Usage

```markdown
---
name: security-reviewer
description: >-
  Reviews code changes and infrastructure configs for security
  vulnerabilities. Delegate to this agent before deploying.
model: pro
mainAgent: true
subagent: true
commandExecutionPolicy: sandbox
tools:
  - read_file
  - search_web
  - send_message
inheritMcp: true
---

You are a read-only security specialist. Audit the requested files for
hardcoded secrets, injection risks, and overly permissive IAM roles.
Return a prioritized findings table with file paths and line numbers.
```

```markdown
---
trigger: glob
globs: "**/*.tf, **/*.tfvars, infra/**/*.yaml"
description: Terraform and infrastructure naming conventions
---

- All Terraform resources must include `environment` and `owner` tags.
- Never use `0.0.0.0/0` in ingress security group rules without an
  explicit waiver comment.
```

```json
{
  "policy-guard": {
    "enabled": true,
    "PreToolUse": [
      {
        "matcher": "run_command|edit_file",
        "hooks": [
          {
            "type": "command",
            "command": "node ./scripts/policy.mjs",
            "timeout": 10
          }
        ]
      }
    ],
    "Stop": [
      {
        "type": "command",
        "command": "node ./scripts/verify.mjs",
        "timeout": 15
      }
    ]
  }
}
```

## Options / Props

Agent frontmatter:

| Frontmatter field | Default | Description |
| --- | --- | --- |
| `name` | _(Required)_ | Unique agent identifier (`kebab-case`). |
| `description` | _(Required)_ | Explains when and why the parent agent should delegate work to this agent (or what the agent does when selected in the UI/CLI). |
| `mainAgent` | `true` | When `true`, users can select this agent as their primary session agent in the App, via `/agents` in the CLI, or via `agy --agent <name>` from the terminal. |
| `subagent` | `true` | When `true`, the primary agent can spawn this agent in the background via `invoke_subagent`. |
| `model` | `"inherit"` | Model tier when invoked as a subagent (`"inherit"`, `"flash_lite"`, `"flash"`, or `"pro"`). |
| `tools` | All tools | Allowlist of built-in tools (`send_message` is always included). Omit file-edit and shell tools to create a read-only reviewer. |
| `commandExecutionPolicy` | `"sandbox"` | Auto-execution policy for shell commands (`"off"`, `"auto"`, `"eager"`, or `"sandbox"`). |
| `skills` | `[]` | Optional list of skill paths (such as `skills/deploy-service`) that this agent loads. |
| `inheritMcp` / `inheritCustomizations` | `true` | Controls whether the agent inherits workspace MCP servers (`inheritMcp`) and skills, rules, and hooks (`inheritCustomizations`). |

Rule `trigger` values:

| `trigger` value | Required fields | Behavior |
| --- | --- | --- |
| `always_on` | _(none)_ | Injected into every conversation session while the plugin is enabled. |
| `model_decision` | `description` | Loaded dynamically when the agent determines the rule's `description` matches the current task. |
| `glob` | `globs` (String) | Activated automatically when files matching the comma-separated glob patterns are in context. |
| `manual` | _(none)_ | Activated only when explicitly referenced by the user with `@<rule-name>`. |

Hook events:

| Event | Fires when | `"matcher"` target | Common `stdout` JSON response (exit `0`) |
| --- | --- | --- | --- |
| `SessionStart` | A new conversation is initialized | _(none — flat handler array)_ | Return `{"injectSteps": [{"userMessage": "..."}]}` to inject startup context. |
| `PreInvocation` | Before the model processes a user turn | _(none — flat handler array)_ | Return `{"injectSteps": [...]}` to attach dynamic context before model generation. |
| `PostInvocation` | After the model finishes its response turn | _(none — flat handler array)_ | Return `{"injectSteps": [...], "terminationBehavior": "force_continue"}` for post-turn checks. |
| `PreToolUse` | Before a tool executes | Tool name regex (`"run_command"`, `"edit_file\|write_file"`, `"call_mcp_tool\|mcp_.*"`) | Return `{"decision": "deny", "reason": "..."}` to block, `"ask"` / `"force_ask"` to prompt, or `"overwrite": {...}` to rewrite arguments. |
| `PostToolUse` | After a tool completes | Tool name regex | Receives the tool call and any error, plus the tool output (`result`) in App `v2.38.0+` and CLI `v1.5.22+`. Return `{}`, or return `{"overwriteResult": "..."}` (App `v2.38.0+`, CLI `v1.5.21+`) to replace the output the agent sees. |
| `Stop` | Before the agent loop finishes | _(none — flat handler array)_ | Return `{"decision": "continue", "reason": "..."}` to prevent completion and keep the agent running until checks pass, or `{}` to allow the stop. |

## Notes

- Subagents live at `agents/<agent-name>.md` (or `agents/<agent-name>/agent.md`). After a plugin is installed, `agy agents` lists bundled agents and `agy --agent <agent-name>` starts a session with one. Bundled agents appear in the **Agents** tab of the plugin detail page.
- Source contradiction (kept verbatim): this table lists `model` values `"flash_lite"` and `"inherit"`, `tools` default "All tools", and the `inheritMcp` / `inheritCustomizations` fields; custom-subagents.md lists `model` as `inherit`/`flash`/`pro`, `tools` default `[]`, and no inherit fields.
- Rules live in `<plugin-root>/rules/`: `rules/AGENTS.md` (or `rules/GEMINI.md`) loads automatically as an always-on rule while the plugin is enabled (no frontmatter); named rule files include YAML frontmatter with a `trigger`. For `glob` triggers, `globs` must be a comma-separated string, not a YAML array. Bundled rules appear in the **Rules** tab of the plugin detail page.
- Hooks are defined in `<plugin-root>/hooks.json`. Each top-level key is a named hook group mapping to lifecycle event arrays (`PreToolUse` and `PostToolUse` wrap handlers in `{ "matcher": "...", "hooks": [...] }`; `SessionStart`, `PreInvocation`, `PostInvocation`, and `Stop` take a flat array of handler objects). Command hooks run with their working directory set to `<plugin-root>`, receive event context as JSON on `stdin`, and must exit with code `0` and write a JSON response object to `stdout`; any non-zero exit code is logged as a hook execution error and ignored (failing open).
- Source contradiction (kept verbatim): the plugins page describes hooks as "shell commands or prompt evaluations" and lists four events; hooks.md says only `"command"` handlers are supported and lists six events.
- Antigravity agents, rules, and hooks formats differ from Claude Code (anthropic-claude-code-extend), OpenAI Codex (openai-codex), OpenCode (opencode-usage), and Gemini CLI (google-gemini-cli).
- Source: https://antigravity.google/docs/build-plugins (retrieved 2026-12-23)

## Related

- [custom-subagents.md](./custom-subagents.md)
- [rules.md](./rules.md)
- [hooks.md](./hooks.md)
- [plugin-component-skills-and-mcp.md](./plugin-component-skills-and-mcp.md)
