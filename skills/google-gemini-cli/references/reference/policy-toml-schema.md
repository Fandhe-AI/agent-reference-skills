---
source: https://geminicli.com/docs/reference/policy-engine
---

# Policy engine: TOML rule schema and special syntax

Fields available in a TOML policy rule, plus shorthands for arrays, `run_shell_command`, MCP tools, and subagents.

## Signature / Usage

Adapted (not in the official docs): the source lists every field in one `[[rule]]`; `mcpName`, `argsPattern` and `commandRegex` are commented out so the block loads as a single valid `run_shell_command` rule (`commandPrefix` excludes both `argsPattern` and `commandRegex`, and `mcpName` would turn `toolName` into an MCP tool name).

```toml
[[rule]]
# A unique name for the tool, or an array of names.
toolName = "run_shell_command"

# (Optional) The name of a subagent. If provided, the rule only applies to tool
# calls made by this specific subagent.
subagent = "codebase_investigator"

# (Optional) The name of an MCP server. Can be combined with toolName
# to form a composite FQN internally like "mcp_mcpName_toolName".
# mcpName = "my-custom-server"

# (Optional) Metadata hints provided by the tool. A rule matches if all
# key-value pairs provided here are present in the tool's annotations.
toolAnnotations = { readOnlyHint = true }

# (Optional) A regular expression in RE2 syntax to match against the tool's
# arguments.
# argsPattern = '\x00"command":"(?:git|npm)'

# (Optional) A string or array of strings that a shell command must start with.
# This is syntactic sugar for `toolName = "run_shell_command"` and an
# `argsPattern`.
commandPrefix = "git"

# (Optional) A regular expression in RE2 syntax to match against the entire
# shell command.
# This is also syntactic sugar for `toolName = "run_shell_command"`.
# Note: This pattern is tested against the JSON representation of the arguments
# (e.g., `{"command":"<your_command>"}`). It matches only the top-level
# `command` argument and starts at the beginning of the command, so
# alternatives such as `ls|pwd` also apply from the start of the command.
# Anchors like `^` or `$` apply to the full JSON string,
# so `^` should usually be avoided here.
# You cannot use commandPrefix and commandRegex in the same rule.
# commandRegex = "git (commit|push)"

# The decision to take. Must be "allow", "deny", or "ask_user".
decision = "ask_user"

# The priority of the rule, from 0 to 999.
priority = 10

# (Optional) A custom message to display when a tool call is denied by this
# rule. This message is returned to the model and user,
# useful for explaining *why* it was denied.
denyMessage = "Deletion is permanent"

# (Optional) An array of approval modes where this rule is active.
# If omitted or empty, the rule applies to all modes.
modes = ["default", "autoEdit", "yolo"]

# (Optional) A boolean to restrict the rule to interactive (true) or
# non-interactive (false) environments.
# If omitted, the rule applies to both.
interactive = true

# (Optional) If true, lets shell commands use redirection operators
# (>, >>, <, <<, <<<). By default, the policy engine asks for confirmation
# when redirection is detected, even if a rule matches the command.
# This permission is granular; it only applies to the specific rule it's
# defined in. In chained commands (e.g., cmd1 > file && cmd2), each
# individual command rule must permit redirection if it's used.
allowRedirection = true

# (Optional) If true, lets shell commands use command substitution
# ($(), backticks, <(), >(), or PowerShell @()). By default, the policy
# engine asks for confirmation when substitution syntax is detected, even if
# inner subcommands are also allowed.
allowCommandSubstitution = true
```

An array of tool names (this single rule applies to both the `write_file` and `replace` tools):

```toml
[[rule]]
toolName = ["write_file", "replace"]
decision = "ask_user"
priority = 10
```

Shell shorthand (ask before any `git` command):

```toml
[[rule]]
toolName = "run_shell_command"
commandPrefix = "git"
decision = "ask_user"
priority = 100
```

MCP: allow the `search` tool on the `my-jira-server` MCP server:

```toml
# Allows the `search` tool on the `my-jira-server` MCP
[[rule]]
mcpName = "my-jira-server"
toolName = "search"
decision = "allow"
priority = 200
```

MCP: deny all tools from one server:

Adapted (not in the official docs): `toolName = "*"` is added because `toolName` is required in every rule.

```toml
# Denies all tools from the `untrusted-server` MCP
[[rule]]
mcpName = "untrusted-server"
toolName = "*"
decision = "deny"
priority = 500
denyMessage = "This server is not trusted by the admin."
```

MCP: ask for any tool call from any MCP server:

```toml
# Ask user for any tool call from any MCP server
[[rule]]
toolName = "*"
mcpName = "*"
decision = "ask_user"
priority = 10
```

Subagent: deny the `codebase_investigator` subagent:

Adapted (not in the official docs): the deprecated `deny_message` key is replaced with `denyMessage`.

```toml
[[rule]]
toolName = "codebase_investigator"
decision = "deny"
priority = 500
denyMessage = "Deep codebase analysis is restricted for this session."
```

## Options / Props

| Field | Type | Description |
| --- | --- | --- |
| `toolName` | string or array | A unique name for the tool, or an array of names. |
| `subagent` | string | The name of a subagent. If provided, the rule only applies to tool calls made by this specific subagent. |
| `mcpName` | string | The name of an MCP server. Can be combined with `toolName` to form a composite FQN internally like `mcp_mcpName_toolName`. |
| `toolAnnotations` | table | Metadata hints provided by the tool. A rule matches if all key-value pairs provided here are present in the tool's annotations. |
| `argsPattern` | string | A regular expression in RE2 syntax to match against the tool's arguments. |
| `commandPrefix` | string or array | A string or array of strings that a shell command must start with. |
| `commandRegex` | string | A regular expression in RE2 syntax to match against the entire shell command. Cannot be used together with `commandPrefix` in the same rule. |
| `decision` | string | Must be `allow`, `deny`, or `ask_user`. |
| `priority` | number | The priority of the rule, from 0 to 999. |
| `denyMessage` | string | A custom message to display when a tool call is denied by this rule. |
| `modes` | array | Approval modes where this rule is active. If omitted or empty, the rule applies to all modes. |
| `interactive` | boolean | Restrict the rule to interactive (true) or non-interactive (false) environments. |
| `allowRedirection` | boolean | If true, lets shell commands use redirection operators. |
| `allowCommandSubstitution` | boolean | If true, lets shell commands use command substitution. |

## Notes

- `commandPrefix` and `commandRegex` are policy-rule shorthands, not arguments of the `run_shell_command` tool itself. `commandPrefix` matches if the `command` argument starts with the given string; `commandRegex` matches if the `command` argument matches the given regular expression (RE2).
- `mcpName` is the recommended approach for MCP policies. When using `mcpName`, the `toolName` field should strictly be the simple name of the tool (for example, `search`), not the Fully Qualified Name (for example, `mcp_server_search`). `mcpName = "*"` applies to all tools from any registered MCP server. The source says to specify only `mcpName` to target every tool on one server and that this applies to all decision types; in v0.72.1 the rule also needs `toolName = "*"` (see the correction below).
- Do not use underscores (`_`) in your MCP server names (for example, use `my-server` rather than `my_server`). The policy parser splits Fully Qualified Names (`mcp_server_tool`) on the first underscore following the `mcp_` prefix, so wildcard rules and security policies can fail silently otherwise.
- Subagents: when the main agent invokes a subagent (for example, using the unified `invoke_agent` tool), the Policy Engine automatically treats the target `agent_name` as a virtual tool alias for rule matching. Rules written targeting historical 1:1 subagent tool names continue to match. To create rules based on who is calling a tool, use the `subagent` field.
- Adapted from the official docs: the field-list block comments out `mcpName`, `argsPattern` and `commandRegex`. The source comment states "You cannot use commandPrefix and commandRegex in the same rule", and the v0.72.1 loader (`packages/core/src/policy/toml-loader.ts`, `validateShellCommandSyntax`) also rejects `commandPrefix` / `commandRegex` combined with `argsPattern` or with a `toolName` other than `"run_shell_command"`. With `mcpName` set, the loader rewrites `toolName` to `mcp_<mcpName>_<toolName>`, so the rule would target an MCP tool instead of the built-in shell tool.
- Corrected from the official docs: the source's "deny all tools from one server" example has no `toolName`, but `PolicyRuleSchema` in the v0.72.1 loader declares `toolName` without `.optional()`, and a file that fails schema validation is skipped. `toolName = "*"` with `mcpName = "untrusted-server"` becomes `mcp_untrusted-server_*` (`formatMcpToolName` in `packages/core/src/tools/mcp-tool.ts`), which matches all tools from that server.
- Corrected from the official docs: the source's subagent example uses `deny_message`, which the v0.72.1 loader accepts only as a deprecated snake_case alias of `denyMessage` (`deny_message: z.string().optional(), // deprecated snake_case for backward compatibility`); the example uses the documented `denyMessage`.
- Distinct from MCP, hooks and subagent configuration of Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex) and OpenCode (opencode-usage).
- Source: https://geminicli.com/docs/reference/policy-engine (v0.72.1, retrieved 2026-12-07)

## Related

- [policy-engine.md](./policy-engine.md)
- [policy-priority-and-modes.md](./policy-priority-and-modes.md)
- [tool-argument-keys.md](./tool-argument-keys.md)
- [run-shell-command.md](./run-shell-command.md)
