---
source: https://antigravity.google/docs/sdk/policies
---

# Policy evaluation precedence

Regardless of rule order in `policies=[...]`, the local runtime enforces built-in workspace path containment first, then groups rules by target specificity and safety outcome.

## Signature / Usage

```python
config = LocalAgentConfig(
    mcp_servers=[db_server],
    policies=[
        policy.deny_all(),
        policy.allow(db_server),
        policy.deny(
            db_server,
            ["drop_table", "truncate_table"],
            reason="Destructive schema operations are blocked.",
        ),
        policy.ask_user(
            db_server,
            ["run_migration"],
            handler=my_approval_handler,
        ),
    ],
)
```

## Options / Props

| Priority | Scope | Decision | Example |
| --- | --- | --- | --- |
| 1 (highest) | Specific tool or `server/tool` | `DENY` | `policy.deny("run_command", when=...)`, `policy.deny(mcp_cfg, ["drop_table"])` |
| 2 | Specific tool or `server/tool` | `ASK_USER` | `policy.ask_user("edit_file", handler=..., when=...)` |
| 3 | Specific tool or `server/tool` | `APPROVE` | `policy.allow("view_file")`, `policy.allow(mcp_cfg, ["query"])` |
| 4 | MCP server prefix (`server/*`) | `DENY` | `policy.deny(mcp_cfg)` |
| 5 | MCP server prefix (`server/*`) | `ASK_USER` | `policy.ask_user(mcp_cfg, handler=...)` |
| 6 | MCP server prefix (`server/*`) | `APPROVE` | `policy.allow(mcp_cfg)` |
| _Auto_ | Assessed execution/network tools (`run_command`, `read_url_content`) | `DENY` / `ASK_USER` / `APPROVE` | `policy.auto(handler=...)` (runs after specific and server-prefix rules; unassessed tools continue to global wildcards, or allow when `policy.auto()` is the sole policy) |
| 7 | Global wildcard (`*`) | `DENY` | `policy.deny_all()`, `policy.deny("*")` |
| 8 | Global wildcard (`*`) | `ASK_USER` | `policy.ask_user("*", handler=...)` |
| 9 (lowest) | Global wildcard (`*`) | `APPROVE` | `policy.allow_all()`, `policy.allow("*")` |

## Notes

- Containment comes first unless disabled by standalone `policy.allow_all()` without `policy.workspace_only()`. Within the same tier, rules evaluate in declaration order and the first matching rule wins (short-circuit). Any call matching no rule when explicit rules are present is denied (fail-closed).
- Static rules (no `when` predicate and not `ASK_USER`) evaluate inside the local runtime with zero IPC round-trips. Dynamic rules (with `when`, `ask_user`, or an `AutoPolicy` handler) call back into your Python process.
- Source: https://antigravity.google/docs/sdk/policies (retrieved 2026-12-07)

## Related

- [policy-builders.md](./policy-builders.md)
- [policy-auto.md](./policy-auto.md)
