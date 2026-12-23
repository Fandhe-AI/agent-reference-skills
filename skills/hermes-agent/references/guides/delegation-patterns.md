# Delegation Patterns

When and how to use subagent delegation (`delegate_task`) for parallel research, code review, and multi-file work.

## Signature / Usage

```python
delegate_task(tasks=[
    {
        "goal": "Research WebAssembly outside the browser in 2025",
        "context": "Focus on: runtimes (Wasmtime, Wasmer), cloud/edge use cases, WASI progress"
    },
    {
        "goal": "Research RISC-V server chip adoption",
        "context": "Focus on: server chips shipping, cloud providers adopting, software ecosystem"
    }
])

delegate_task(
    goal="Review src/auth/ for security issues and fix any found",
    context="""Project at /home/user/webapp. Python 3.11, Flask, PyJWT, bcrypt.
    Test command: pytest tests/auth/ -v"""
)
```

Gather then analyze: use `execute_code` for mechanical gathering (many sequential tool calls), then `delegate_task` for the reasoning-heavy step.

Tuning:

```yaml
delegation:
  max_concurrent_children: 30
  max_spawn_depth: 2
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `delegation.max_concurrent_children` | int (default 10, >=1) | Parallel batch size per `delegate_task` call |
| `delegation.max_spawn_depth` | int (default 1, >=1) | How many delegation levels can spawn further |
| `delegation.max_iterations` | int (no cap by default) | Positive integer caps each child's iterations; stuck children are stopped by the inactivity guards |
| `delegation.orchestrator_enabled` | bool | `false` disables orchestrator subagents globally |

## Notes

- Delegate: reasoning-heavy subtasks, context-flooding tasks, parallel independent work, fresh-context review. Do not delegate: single tool calls, mechanical logic (use `execute_code`), tasks needing user interaction (`clarify`), quick edits, or durable work (use `cronjob_manage` (survives both session closure and restart), or `terminal(background=true, persist_on_release=true)` (survives session closure; a gateway or host shutdown ends it)).
- Subagents know nothing about the conversation: pass file paths, errors, structure, and constraints in `goal` / `context`.
- Subagents inherit the parent's enabled toolsets; `delegate_task` has no model-facing `toolsets` parameter. Child-blocked tools: `clarify`, `memory`, `send_message`, `desktop_project`; children keep `execute_code`.
- Leaf subagents cannot call `delegate_task`, `clarify`, `memory`, `send_message`, `desktop_project`, or `cronjob_manage`. When `max_spawn_depth` > 1, children above the leaf depth keep `delegate_task`; the other restrictions remain blocked.
- Each subagent has its own terminal session, which starts in the parent's working directory and tracks its own `cd`s (a separate checkout needs `delegation.worktree_isolation`); avoid two subagents editing the same file.
- Top-level delegation is asynchronous but process-local: session closure, `/stop`, `/new`, or restart can cancel in-progress work.
- Failed subagents are reported as `⚠️ Subagent failed — "your goal": <reason>`.
- Verify subagent summaries yourself.
- Source: https://hermesagent.com/docs/guides/delegation-patterns (v1.0.3, retrieved 2026-12-13; updated to v1.0.8, 2026-12-23)

## Related

- [daily-briefing-bot](./daily-briefing-bot.md)
- [automate-with-cron](./automate-with-cron.md)
