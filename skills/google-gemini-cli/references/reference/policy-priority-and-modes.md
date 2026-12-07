---
source: https://geminicli.com/docs/reference/policy-engine
---

# Policy engine: priority tiers, approval modes and rule matching

How the policy engine resolves conflicts between rules: tier bases, the final priority formula, approval modes, and rule matching order.

## Signature / Usage

```text
final_priority = tier_base + (toml_priority / 1000)
```

## Options / Props

### Tiers

| Tier | Base | Description |
| --- | --- | --- |
| Default | 1 | Built-in policies that ship with Gemini CLI. |
| Extension | 2 | Policies defined in extensions. |
| Workspace | 3 | **(Currently disabled)** Policies defined in the current workspace's configuration directory. |
| User | 4 | Custom policies defined by the user. |
| Admin | 5 | Policies managed by an administrator (for example, in an enterprise environment). |

Within a TOML policy file, you assign a priority value from 0 to 999. This system guarantees that:

- Admin policies always override User, Workspace, and Default policies (defined in policy TOML files).
- User policies override Workspace and Default policies.
- Workspace policies override Default policies.
- You can still order rules within a single tier with fine-grained control.

Examples from the source:

- A `priority: 50` rule in a Default policy TOML becomes `1.050`.
- A `priority: 10` rule in a Workspace policy TOML becomes `2.010`.
- A `priority: 100` rule in a User policy TOML becomes `3.100`.
- A `priority: 20` rule in an Admin policy TOML becomes `4.020`.

### Approval modes

A rule in a TOML policy file can be associated with one or more modes (for example, `yolo`, `autoEdit`, `plan`). The rule will only be active if the CLI is running in one of its specified modes. If a rule has no modes specified, it is always active.

| Mode | Description |
| --- | --- |
| `default` | The standard interactive mode where most write tools require confirmation. |
| `autoEdit` | Optimized for automated code editing; some write tools may be auto-approved. |
| `plan` | A strict, read-only mode for research and design. |
| `yolo` | A mode where all tools are auto-approved (use with extreme caution). |

### Persistent approvals by mode

When you select "Allow for all future sessions", the policy engine explicitly includes the current mode and all more permissive modes in the hierarchy (`plan` < `default` < `autoEdit` < `yolo`).

- Approvals in `plan` mode: an intentional choice to trust a tool globally. The resulting rule explicitly includes all modes (`plan`, `default`, `autoEdit`, and `yolo`).
- An approval granted in `default` mode applies to `default`, `autoEdit`, and `yolo`.
- An approval granted in `autoEdit` mode applies to `autoEdit` and `yolo`.
- An approval granted in `yolo` mode applies only to `yolo`.

### Rule matching

When a tool call is made, the engine checks it against all active rules, starting from the highest priority. The first rule that matches determines the outcome. A rule matches a tool call if all of its conditions are met:

1. Tool name: the `toolName` in the TOML rule must match the name of the tool being called (wildcards `*`, `mcp_server_*`, `mcp_*_toolName` are supported).
2. Arguments pattern: if `argsPattern` is specified, the tool's arguments are converted to a stable JSON string, which is then tested against the provided regular expression. If the arguments don't match, the rule does not apply.

## Notes

- The Workspace tier (project-level policies) is currently non-functional. Defining policies in a workspace's `.gemini/policies` directory will not have any effect (https://github.com/google-gemini/gemini-cli/issues/18186). Use User or Admin policies instead.
- The source's tier table lists Workspace as base 3, User as 4 and Admin as 5, while its worked examples use bases 1 (Default), 2 (Workspace), 3 (User) and 4 (Admin); the source's text is reproduced as written.
- Plan Mode policies: see the Plan Mode documentation ("Customizing Policies").
- Distinct from the permissions models of Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex) and OpenCode (opencode-usage).
- Source: https://geminicli.com/docs/reference/policy-engine (v0.72.1, retrieved 2026-12-07)

## Related

- [policy-engine.md](./policy-engine.md)
- [policy-configuration.md](./policy-configuration.md)
- [policy-toml-schema.md](./policy-toml-schema.md)
