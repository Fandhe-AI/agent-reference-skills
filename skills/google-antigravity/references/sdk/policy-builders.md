---
source: https://antigravity.google/docs/sdk/policies
---

# Policy rule builders (allow, deny, ask_user) and predicates

Every rule produces a frozen `Policy` dataclass (`tool`, `decision`, `when`, `ask_user`, `name`, `reason`) with a `Decision` enum outcome (`Decision.APPROVE`, `Decision.DENY`, or `Decision.ASK_USER`).

## Signature / Usage

```python
def approve_shell(tool_call: types.ToolCall, reason: str = "") -> bool:
    print(f"Confirm {tool_call.name}: {tool_call.args} ({reason})")
    return False


async def main() -> None:
    config = LocalAgentConfig(
        policies=[
            policy.deny_all(),
            policy.allow(types.BuiltinTools.VIEW_FILE.value),
            policy.allow(types.BuiltinTools.SEARCH_WEB.value),
            policy.ask_user(
                types.BuiltinTools.RUN_COMMAND.value,
                handler=approve_shell,
                name="confirm-shell",
                reason="Shell commands require explicit review.",
            ),
        ],
    )
```

### MCP server overloads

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

### Conditional predicates with `when`

```python
class RunCommandArgs(pydantic.BaseModel):
    command_line: str = pydantic.Field(
        validation_alias=pydantic.AliasChoices("command_line", "CommandLine")
    )


def blocks_destructive_rm(args: RunCommandArgs) -> bool:
    return "rm " in f"{args.command_line} "


async def touches_secret_file(call: types.ToolCall) -> bool:
    raw = (
        call.args.get("TargetFile")
        or call.args.get("AbsolutePath")
        or call.args.get("file_path")
        or call.args.get("path")
        or ""
    )
    path = os.path.normpath(str(raw)) if raw else ""
    return path.endswith((".env", ".pem", ".key"))
```

## Options / Props

| Builder | Signature | Description |
| --- | --- | --- |
| `policy.allow` | `allow(tool, mcp_tools=None, *, when=None, name="")` | Approves matching calls (`Decision.APPROVE`). Returns `Policy` for a tool string or `list[Policy]` for an MCP server config. |
| `policy.deny` | `deny(tool, mcp_tools=None, *, when=None, name="", reason="")` | Blocks matching calls (`Decision.DENY`) and returns `reason` (or a default policy message) to the model. |
| `policy.ask_user` | `ask_user(tool, mcp_tools=None, *, handler=None, when=None, name="", reason="")` | Prompts `handler` (`Decision.ASK_USER`) before execution. Approves when `handler` returns `True` and denies when `False` (provide a non-`None` `handler`; omitting it auto-denies at runtime on local configs and raises `ValueError` in `enforce()`). |

### `when` predicate parameter styles

| Style | Parameter | Description |
| --- | --- | --- |
| Argument dictionary (default) | unannotated or `dict` | Receives `tool_call.args` as `dict[str, Any]`. |
| Typed Pydantic model | first parameter annotated with a `pydantic.BaseModel` subclass | Validates and parses `tool_call.args` before checking fields. |
| Full `ToolCall` | first parameter annotated with `types.ToolCall` | Inspect `name`, `args`, and `server_name`. |

## Notes

- The `tool` target accepts an exact built-in tool name (such as `types.BuiltinTools.VIEW_FILE.value` or `"run_command"`), an exact custom Python tool function name, `"*"` for all tools, or a `types.BaseMcpServerConfig` instance (server-wide `server/*` or per-tool rules); general glob or regex patterns are not interpreted. Passing `policies=[...]` replaces the default `confirm_run_command()`, and unmatched calls fail closed (denied) when explicit rules exist without a catch-all wildcard.
- MCP overloads accept `types.McpStdioServer` or `types.McpStreamableHttpServer` plus an optional `mcp_tools` sequence (`list[str]` or `tuple[str, ...]`, not a single string). Omit `mcp_tools` for `"server_name/*"`, or pass names for `"server_name/tool_a"`. Specific rules outrank server-prefix rules.
- Predicates can be sync or `async` functions returning `bool`. On local agent configs, `canonical_path`, `id`, and `step_id` are `None` inside dynamic policy `when` and `ask_user` callbacks; normalize path entries directly from `call.args`.
- Fail-closed: if a `when` predicate or `ask_user` handler raises (including a Pydantic validation error), the tool call is denied.
- Sample: `policies.py` in the SDK repository.
- Source: https://antigravity.google/docs/sdk/policies (retrieved 2026-12-07)

## Related

- [policy-presets.md](./policy-presets.md)
- [policy-precedence.md](./policy-precedence.md)
- [mcp-policies-and-errors.md](./mcp-policies-and-errors.md)
