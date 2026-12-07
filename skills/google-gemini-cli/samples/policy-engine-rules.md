---
source: https://geminicli.com/docs/reference/policy-engine
---

# Policy Engine Rules (TOML)

Allow, ask or deny tool calls (shell commands, MCP servers, subagents) with TOML rules in `~/.gemini/policies/`.

## Signature / Usage

```bash
mkdir -p ~/.gemini/policies
```

`~/.gemini/policies/my-rules.toml`:

```toml
[[rule]]
toolName = "run_shell_command"
commandPrefix = "rm -rf"
decision = "deny"
priority = 100
```

Ask before any `git` command:

```toml
[[rule]]
toolName = "run_shell_command"
commandPrefix = "git"
decision = "ask_user"
priority = 100
```

One rule for several tools:

```toml
[[rule]]
toolName = ["write_file", "replace"]
decision = "ask_user"
priority = 10
```

MCP server rules via `mcpName`:

```toml
# Allows the `search` tool on the `my-jira-server` MCP
[[rule]]
mcpName = "my-jira-server"
toolName = "search"
decision = "allow"
priority = 200
```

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

## Notes

- The highest-priority matching rule wins. TOML `priority` is 0 to 999; tiers Default (1) < Extension (2) < Workspace (3) < User (4) < Admin (5) add their base to `priority / 1000`.
- `ask_user` is treated as `deny` in non-interactive (headless) mode. A global `deny` rule (no `argsPattern`) hides the tool from the model.
- In v0.72.1 the Workspace tier (`.gemini/policies`) is documented as currently non-functional; use User or Admin policies.
- `argsPattern` / `commandRegex` use RE2 (no lookahead or backreferences).
- Avoid underscores in MCP server names; the policy parser splits fully qualified names on the first underscore.
- `commandPrefix = "rm -rf"` is only a prefix match; it does not cover every destructive form, so combine it with sandboxing.
- Gemini CLI policy TOML is unrelated to Claude Code permissions or Codex rules files.
- Adapted from the official docs: the source's `untrusted-server` example has no `toolName`, but the v0.72.1 TOML loader (`packages/core/src/policy/toml-loader.ts`, `PolicyRuleSchema`) requires `toolName`, `decision` and `priority`, and skips a file that fails schema validation. `toolName = "*"` with `mcpName` matches all tools from that server (`mcp_untrusted-server_*`).
- Source: https://geminicli.com/docs/reference/policy-engine (v0.72.1)

## Related

- [Policy engine](../references/reference/policy-engine.md)
- [Policy TOML schema](../references/reference/policy-toml-schema.md)
- [Policy priority and modes](../references/reference/policy-priority-and-modes.md)
