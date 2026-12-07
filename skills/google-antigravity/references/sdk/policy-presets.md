---
source: https://antigravity.google/docs/sdk/policies
---

# Built-in policy presets

Preset functions configure common security postures without enumerating every tool.

## Signature / Usage

```python
workspaces = ["/abs/path/to/project"]
config = LocalAgentConfig(
    workspaces=workspaces,
    policies=[
        policy.workspace_only(workspaces),
        policy.allow_all(),
    ],
)
```

## Options / Props

| Preset | Returns | Behavior |
| --- | --- | --- |
| `policy.confirm_run_command(handler=None)` | `list[Policy]` | Default on local agent configs. Allows all tools with `"*"` while denying `run_command` (when `handler` is `None`) or prompting `handler` on `run_command` (when provided). |
| `policy.safe_defaults(handler)` | `list[Policy]` | Allows read-only tools (`view_file`, `read_url_content`, `schedule`, `finish`, plus legacy `list_directory`, `search_directory`, `find_file`) and prompts `handler` with `ask_user("*")` for everything else. |
| `policy.workspace_only(workspaces)` | `list[Policy]` | Preserves native runtime workspace path containment when combined with `policy.allow_all()` (pass `config.workspaces`; containment always enforces `config.workspaces` plus `app_data_dir`, configured skill paths, and the OS temp directory across file/directory tools, `run_command` working directories, and `run_workflow` scripts, and does not grant an allow rule on its own). |
| `policy.deny_all()` | `Policy` | Equivalent to `deny("*", name="deny_all")`. Pair with specific `allow()` and `ask_user()` rules for a strict allowlist posture. |
| `policy.allow_all()` | `Policy` | Equivalent to `allow("*", name="allow_all")`. Approves every tool call without confirmation, including `run_command`. |

## Notes

- Pair `allow_all()` with `workspace_only(workspaces)`: passing `policies=[policy.allow_all()]` on its own disables automatic workspace path containment for file tools in addition to permitting `run_command`. Combine both to allow autonomous tool and shell execution while keeping `view_file`, `create_file`, and `edit_file` confined to the project directory.
- Source: https://antigravity.google/docs/sdk/policies (retrieved 2026-12-07)

## Related

- [policy-builders.md](./policy-builders.md)
- [policy-auto.md](./policy-auto.md)
- [command-sandboxing.md](./command-sandboxing.md)
