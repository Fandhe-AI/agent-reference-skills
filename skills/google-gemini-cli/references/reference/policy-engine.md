---
source: https://geminicli.com/docs/reference/policy-engine
---

# Policy engine: quick start and core concepts

The policy engine provides fine-grained control over tool execution. It lets users and administrators define rules that determine whether a tool call should be allowed, denied, or require user confirmation.

## Signature / Usage

Create the policy directory if it doesn't exist (macOS/Linux):

```bash
mkdir -p ~/.gemini/policies
```

Windows (PowerShell):

```powershell
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.gemini\policies"
```

Create a new policy file (for example, `~/.gemini/policies/my-rules.toml`). You can use any filename ending in `.toml`; all such files in this directory will be loaded and combined:

```toml
[[rule]]
toolName = "run_shell_command"
commandPrefix = "rm -rf"
decision = "deny"
priority = 100
```

Run a command that triggers the policy (for example, ask Gemini CLI to `rm -rf /`). The tool will now be blocked automatically.

A rule that asks for user confirmation before executing any `git` command:

```toml
[[rule]]
toolName = "run_shell_command"
commandPrefix = "git"
decision = "ask_user"
priority = 100
```

## Options / Props

### Rule components

| Component | Description |
| --- | --- |
| Conditions | Criteria that a tool call must meet for the rule to apply. This can include the tool's name, the arguments provided to it, or the current approval mode. |
| Decision | The action to take if the rule matches (`allow`, `deny`, or `ask_user`). |
| Priority | A number that determines the rule's precedence. Higher numbers win. |

### Decisions

| Decision | Behavior |
| --- | --- |
| `allow` | The tool call is executed automatically without user interaction. |
| `deny` | The tool call is blocked and is not executed. For global rules (those without an `argsPattern`), tools that are denied are completely excluded from the model's memory, so the model will not even see the tool as an option. |
| `ask_user` | The user is prompted to approve or deny the tool call. (In non-interactive mode, this is treated as `deny`.) |

### Tool name wildcards

The `toolName` in the rule must match the name of the tool being called.

- `*`: Matches any tool (built-in or MCP).
- `mcp_server_*`: Matches any tool from a specific MCP server.
- `mcp_*_toolName`: Matches a specific tool name across all MCP servers.
- `mcp_*`: Matches any tool from any MCP server.

### Arguments pattern

If `argsPattern` is specified, the tool's arguments are converted to a stable JSON string, which is then tested against the provided regular expression. If the arguments don't match the pattern, the rule does not apply.

In the stable JSON string, each top-level argument is delimited by the `\x00` character, while nested objects and array items aren't. To match only a top-level argument, start the pattern with `\x00`, for example `'\x00"command":"git '`.

Patterns use RE2 syntax. RE2 differs from JavaScript regular expressions in the following ways:

- Lookahead (`(?=...)`, `(?!...)`), lookbehind (`(?<=...)`, `(?<!...)`), and backreferences (`\1`) aren't supported.
- `\uXXXX` escapes aren't supported. Use `\x{XXXX}` instead.
- A backslash in front of a non-ASCII character isn't supported. Write the character itself.
- A repetition count can't exceed 1,000. For example, `a{1001}` is rejected.
- `\s` matches ASCII whitespace only. It doesn't match a no-break space or other Unicode spaces.
- `.` matches every character except a newline, including a carriage return.

### Execution environment

If `interactive` is specified, the rule only applies if the CLI's execution environment matches the specified boolean value: `true` applies only in interactive mode; `false` applies only in non-interactive (headless) mode. If omitted, the rule applies to both.

## Notes

- Gemini CLI matches RE2 patterns in time proportional to the length of the arguments, so evaluation time stays predictable for large arguments. Gemini CLI also limits the compiled size of a pattern to 2,000 instructions. Repetition counts multiply the compiled size, so large counts are the usual reason a pattern exceeds this limit. For example, `.{1000}` is accepted, but `.{1000}.{1000}` and `.{0,1000}` aren't. Keep repetition counts small.
- If a pattern doesn't compile or exceeds the size limit, Gemini CLI skips that rule and reports the error when it starts.
- Earlier versions of Gemini CLI evaluated patterns as JavaScript regular expressions. If a rule that used to load now reports an invalid pattern, rewrite the pattern without the unsupported constructs.
- The `deny` decision is the recommended way to exclude tools. The legacy `tools.exclude` setting in `settings.json` is deprecated in favor of policy rules with a `deny` decision.
- For built-in tool names and per-tool argument keys, see the tools reference pages in this category.
- This is the Gemini CLI policy engine (TOML rules); it is distinct from the permissions systems of Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex) and OpenCode (opencode-usage).
- Source: https://geminicli.com/docs/reference/policy-engine (v0.72.1, retrieved 2026-12-07)

## Related

- [policy-priority-and-modes.md](./policy-priority-and-modes.md)
- [policy-configuration.md](./policy-configuration.md)
- [policy-toml-schema.md](./policy-toml-schema.md)
- [tools-reference.md](./tools-reference.md)
