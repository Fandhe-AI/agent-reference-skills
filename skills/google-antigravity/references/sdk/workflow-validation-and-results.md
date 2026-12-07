---
source: https://antigravity.google/docs/sdk/workflows
---

# Workflow validation, run_workflow, and results

Workflow source is validated against `run_workflow` AST rules before execution. `agent.beta.run_workflow()` returns a `beta.WorkflowResult`.

## Signature / Usage

```python
from google.antigravity.beta import workflows

# Validate an external workflow script in unit tests without starting an Agent
with open("workflows/release_checklist.py", encoding="utf-8") as f:
    workflows.validate_workflow_source(f.read())
```

```python
result: beta.WorkflowResult = await agent.beta.run_workflow(
    workflow=None,      # WorkflowDefinition or zero-arg callable (mutually exclusive with script_path)
    script_path=None,   # str | os.PathLike[str] to a .py script (mutually exclusive with workflow)
    description="",     # Optional run label; defaults to workflow docstring or function/file name
    args=None,          # Optional JSON-serializable Mapping[str, Any] exposed as workflows.args
)
```

```python
    # Inspect step-level WorkflowProgress entries in conversation history
    for step in agent.conversation.history:
        if step.workflow_progress is not None:
            prog: beta.WorkflowProgress = step.workflow_progress
            print(
                f"Step {step.step_index} ({step.status.value}): "
                f"desc={prog.description!r} path={prog.script_path!r}"
            )
```

## Options / Props

### AST validation rules

| Construct | Allowed? | Notes |
| --- | --- | --- |
| Top-level `await`, `for` / `while` loops, `if` / `try` | Yes | Compiled with `ast.PyCF_ALLOW_TOP_LEVEL_AWAIT`. |
| Nested `def` / `async def` helpers and `lambda` | Yes | `return` statements are allowed inside nested helper functions passed to `parallel()` or `pipeline()`. |
| Parameters on `@workflows.define` functions | No | Raises `WorkflowError`. Pass runtime inputs through `args={...}` and read `workflows.args`. |
| Empty function body (or docstring-only body) | No | Raises `WorkflowError`. |
| Top-level `return` statement | No | Raises `WorkflowError`. Emit final outputs with `workflows.log(...)`. |
| `yield` or `yield from` (top-level or nested) | No | Raises `WorkflowError`. |
| `print(...)` (including `builtins.print(...)`) | No | Raises `WorkflowError` everywhere in the script (including nested helpers). Use `workflows.log(...)`. |

### `beta.WorkflowResult`

| Attribute or method | Type | Description |
| --- | --- | --- |
| `result.output` | `str` | Formatted phase, log, and execution output produced by the workflow script. |
| `result.response_text` | `str` | Final assistant response text summarizing the completed workflow turn. |
| `result.script_path` | `str` | Resolved path to the `.py` workflow script that executed. |
| `result.script` | `str` | Inline workflow script source (populated when the model invokes `run_workflow` with inline source). |
| `result.description` | `str` | Effective description used for the workflow run. |
| `result.usage_metadata` | `UsageMetadata \| None` | Accumulated token usage snapshot for the workflow turn (inherited from `ChatResponse`). |
| `result.stop_reason` | `StopReason` | Turn stop reason, such as budget or quota termination (inherited from `ChatResponse`). |
| `result.chunks` / `.thoughts` / `.tool_calls` | `AsyncIterator[...]` | Buffered streaming cursors plus `await result.text()`, `await result.resolve()`, and `await result.structured_output()` (inherited from `ChatResponse`). |

## Notes

- Both `@workflows.define` and `agent.beta.run_workflow()` validate source and raise `workflows.WorkflowError` on violations.
- `workflows.validate_workflow_source(source: str) -> None` parses and validates raw script text. `workflows.extract_workflow_source(fn_or_def) -> str` extracts, strips qualifiers from, validates, and returns standalone source for a zero-argument function or `WorkflowDefinition` (also stored on `my_workflow.source`).
- `run_workflow` requires exactly one of `workflow` or `script_path` (both or neither raises `ValueError`). `args` must be a JSON-serializable `Mapping` (non-mappings raise `TypeError`; non-serializable values or `NaN`/`Infinity` floats raise `ValueError`). For decorated functions, the SDK writes the extracted source to a temporary `.py` file inside the first writable workspace (falling back to the system temp directory) and deletes it when the call completes. If the `run_workflow` step ends in error (or is not invoked), a `ToolExecutionError` (`tool_name="run_workflow"`) is raised.
- `WorkflowResult` subclasses `types.ChatResponse`. Each `run_workflow` step in `agent.conversation.history` (including when the model calls `run_workflow` on its own during `agent.chat()`) populates `step.workflow_progress` with a `beta.WorkflowProgress` containing `script_path`, `script`, `description`, and `output`.
- Source: https://antigravity.google/docs/sdk/workflows (retrieved 2026-12-07)

## Related

- [workflows-authoring.md](https://antigravity.google/docs/sdk/workflows)
- [workflow-primitives.md](./workflow-primitives.md)
- [error-handling.md](./error-handling.md)
