---
source: https://antigravity.google/docs/sdk/workflows
---

# Workflow primitives (phase, agent, call_tool, parallel, pipeline)

Primitives are accessed as `workflows.<name>` inside `@workflows.define` functions and as bare globals inside standalone `.py` scripts.

## Signature / Usage

```python
@workflows.define
async def patch_and_verify() -> None:
    workflows.phase("Explore variants in parallel")
    approaches = ["iterative", "memoized"]
    proposals = await workflows.parallel(
        approaches,
        lambda approach: workflows.agent(
            f"Prototype a {approach} fix and report benchmark output.",
            schema={
                "type": "object",
                "properties": {
                    "approach": {"type": "string"},
                    "passed": {"type": "boolean"},
                    "summary": {"type": "string"},
                },
                "required": ["approach", "passed", "summary"],
            },
            role=f"Try {approach}",
            workspace="branch",
        ),
    )

    workflows.phase("Compare results")
    judge = workflows.agent("Compare candidate patches objectively.", role="Judge")
    winner = await judge(
        f"Pick the strongest passing proposal: {proposals}",
        schema={"type": "string"},
    )
    rationale = await judge(
        "List any follow-up edge cases to test before merging.",
        schema={"type": "array", "items": {"type": "string"}},
    )
    workflows.log(f"Selected: {winner}")
    for item in rationale:
        workflows.log(f"- {item}")
```

### Direct tool calls and `ToolError`

```python
@workflows.define
async def read_configs() -> None:
    workflows.phase("Load configuration files")
    for path in workflows.args.get("files", []):
        try:
            text = await workflows.call_tool("read_file", Path=path)
            workflows.log(f"Loaded {path} ({len(text)} chars)")
        except workflows.ToolError as err:
            workflows.log(f"Skipped {path} ({err.tool} failed: {err.message})")
```

## Options / Props

| Primitive | Signature or type | Description |
| --- | --- | --- |
| `phase` | `phase(name: str) -> str` | Starts a named workflow stage to structure progress reporting and output logs. |
| `log` | `log(*values: Any) -> None` | Appends a progress or result line (requires at least 1 value) to the current phase and `result.output`. Replaces `print()`. |
| `agent` | `agent(prompt: str \| None = None, schema: Any = None, role: str \| None = None, type_name: str = "self", workspace: WorkspaceMode = "inherit") -> WorkflowAgent` | Spawns a single-turn agent when awaited directly (non-empty `schema` required), or returns a reusable multi-turn `WorkflowAgent` handle when assigned and called with `await handle(prompt, schema=...)` (`schema` required on each turn). |
| `call_tool` | `call_tool(name: str, **tool_args: Any) -> Coroutine[Any, Any, str]` | Invokes a supported built-in tool (`read_file`, `write_file`, `edit_file`, `search_web`, `invoke_subagent`, `send_message`, or `manage_task`) directly from Python without a model turn and returns its output string. Raises `ToolError` on failure or if the tool is unsupported or disabled. |
| `parallel` | `parallel(items: Iterable[Any], fn: Callable[[Any], Awaitable[Any]]) -> Coroutine[Any, Any, list[Any]]` | Executes `await fn(item)` concurrently for every element in `items` and returns results in input order. |
| `pipeline` | `pipeline(items: Iterable[Any], fn: Callable[[Any], Awaitable[Any]]) -> Coroutine[Any, Any, list[Any]]` | Executes `await fn(item)` sequentially one item at a time and returns the collected list of results. |
| `args` | `dict[str, Any]` | JSON-serializable runtime arguments passed through `agent.beta.run_workflow(..., args={...})`. |
| `ToolError` | `ToolError(tool: str, message: str)` | Exception (subclass of `WorkflowError`) raised inside a workflow when `call_tool()` fails or is denied. Exposes `.tool` and `.message`. |

### `workspace` modes (`WorkspaceMode = Literal["inherit", "branch", "share"]`)

| Value | Behavior |
| --- | --- |
| `"inherit"` (default) | Runs directly in the parent agent's existing workspace directory. Best for read-only analysis or sequential edits. |
| `"branch"` | Forks an isolated workspace copy (a git worktree for Git repositories, or a directory copy for non-Git directories). Forked worktrees are not deleted automatically when the workflow finishes. |
| `"share"` | Creates a separate working tree sharing the parent's underlying Git repository storage (requires a Git/VCS repository; useful when parallel agents edit or test simultaneously). Created worktrees remain on disk after the workflow completes. |

## Notes

- Single-turn: `await workflows.agent(prompt, schema={...}, role="...")` returns the parsed JSON value matching `schema`. A non-empty JSON Schema `dict` (or JSON string), such as `{"type": "string"}`, is required whenever `agent(...)` is awaited directly; omitting it raises `ValueError("agent: schema is required")`.
- Multi-turn: bind `reviewer = workflows.agent("Standing instructions", role="Reviewer")` without awaiting, then call `await reviewer(prompt, schema=...)` across turns. The agent retains history; pass a non-empty `schema` on each turn unless a default was set.
- `type_name` defaults to `"self"` (clone of the parent); set it to the `name` of a `types.SubagentConfig` in `LocalAgentConfig(subagents=[...])` to pin its `model`, `system_instructions`, `capabilities`, `tools`, or `skills_config`. Use `role` as a human-readable per-invocation label in progress logs.
- `call_tool()` supports a fixed set filtered by the parent's `CapabilitiesConfig`: `"read_file"` (`BuiltinTools.VIEW_FILE`), `"write_file"` (`BuiltinTools.CREATE_FILE`), `"edit_file"` (`BuiltinTools.EDIT_FILE`), `"search_web"` (`BuiltinTools.SEARCH_WEB`), `"invoke_subagent"` and `"send_message"` (when subagents are enabled), and `"manage_task"` (`BuiltinTools.RUN_COMMAND` or `BuiltinTools.SCHEDULE`). File tools require absolute `Path` arguments. Custom Python tools, MCP tools, and `run_command` cannot be invoked through `call_tool()`. Direct `call_tool()` steps bypass declarative policies and tool lifecycle hooks, whereas `run_workflow` itself and every tool invoked by spawned `workflows.agent(...)` agents enforce them.
- Source: https://antigravity.google/docs/sdk/workflows (retrieved 2026-12-07)

## Related

- [workflows-authoring.md](https://antigravity.google/docs/sdk/workflows)
- [workflow-validation-and-results.md](./workflow-validation-and-results.md)
- [reference-tools-beta-utils.md](./reference-tools-beta-utils.md)
