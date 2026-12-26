# Code Execution

The `execute_code` tool lets the agent write Python scripts that call Hermes tools programmatically (programmatic tool calling), collapsing multi-step workflows into one LLM turn. The script runs in a child process on the agent host and talks to Hermes over a Unix domain socket RPC; only its `print()` output returns to the LLM.

## Signature / Usage

```python
from hermes_tools import web_search, web_extract

results = web_search("Python 3.13 features", limit=5)
for r in results["data"]["web"]:
    content = web_extract([r["url"]])
    # ... filter and process ...
print(summary)
```

Tools available inside scripts: `web_search`, `web_extract`, `read_file`, `write_file`, `search_files`, `patch`, `terminal` (foreground only; no `background` / `pty`). Scripts cannot call `execute_code` recursively, `delegate_task`, or MCP tools. The agent passes `reset: true` to discard the kernel state.

## Options / Props

```yaml
# In ~/.hermes/config.yaml
code_execution:
  mode: project      # project (default) | strict
  timeout: 300       # Max seconds per script (default: 300)
  max_tool_calls: 50 # Max tool calls per execution (default: 50)
```

```yaml
# ~/.hermes/config.yaml
code_execution:
  kernel_idle_timeout: 1800   # seconds a kernel may sit idle before it is reaped
  max_session_kernels: 4      # kernels kept alive at once; oldest is evicted past this
```

| Mode | Working directory | Python interpreter |
|------|-------------------|--------------------|
| `project` (default) | Session's working directory (same as `terminal()`) | Active `VIRTUAL_ENV` / `CONDA_PREFIX` python, falling back to Hermes's own |
| `strict` | Isolated temp staging directory | `sys.executable` (Hermes's own) |

| Resource | Default limit |
|----------|-------|
| Timeout | 300s; SIGTERM, then SIGKILL after 5s grace |
| Stdout | 50 KB (head-and-tail inline; full text saved to `~/.hermes/cache/exec/`) |
| Stderr | 10 KB from subprocesses (included in the output; past the limit the start is kept with a notice) |
| Tool calls | 50 per execution; further calls return an error without running |

## Notes

- v1.1.1: stdout over 50 KB, including what subprocesses print, is shown head-and-tail with the full text saved under `~/.hermes/cache/exec/`.
- Source: https://hermesagent.com/docs/user-guide/features/code-execution (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24; v1.0.8 -> v1.1.1 differences applied 2026-12-26)
- Approvals (new in v0.23): gateway sessions approve a script as a whole before it runs. In a local CLI, TUI, Desktop or ACP session, a turn you typed gets no whole-script prompt: Python-level file and process operations in the script run unprompted and only its `terminal()` calls ask. Injected and automation turns keep the whole-script prompt.
- Use it for 3+ tool calls with processing logic between them, bulk filtering, loops. Use `terminal` for simple shell commands, builds, test suites, interactive/background processes.
- Limits: execution uses the current configuration, but the tool description shows the limits in effect when Hermes built it, so start a new session after editing them. Use a positive integer for `timeout` (local and remote kernels handle zero differently).
- Tool call limit: the first refused call also appears in `tool_errors`, even if the script finishes normally, and `tool_calls_made` counts only dispatched calls. Check for incomplete results and continue the remaining work in a new cell.
- Lost kernel state: a timeout or interrupt is reported in the result of that call itself, and the next call starts a fresh kernel. After an idle timeout, an eviction or a kernel that exited on its own, the next call that starts a replacement reports `state_lost: true` and a `note` naming the cause (a report that cannot be delivered waits for the following call). `reset=true`, `/new` and session close report nothing.
- All desktop chats and all chats a gateway serves share one backend process and one `max_session_kernels` cap (local and remote-backend kernels are counted separately). Raise it if more chats use `execute_code` at the same time; an idle kernel costs tens of MB.
- Persistent session kernel (local backend): variables, imports and loaded data persist between calls for the same session, mode, interpreter and tool set (v1.0.8: a `terminal` `cd` keeps the same kernel, and the next cell runs in the new directory). A timeout or interrupt kills the kernel; idle timeout and `max_session_kernels` eviction also end it. Subagents get their own kernel; kernels are never shared across sessions. A subagent's kernel lives exactly as long as the subagent: it is exempt from the live-kernel cap while the subagent runs and is disposed when the subagent finishes. The kernel environment is frozen at spawn, so use `reset: true` to pick up new passthrough variables. `code_execution.kernel_mode` is no longer a separate switch. Remote backends (Docker, SSH, Modal) use a remote session kernel, falling back to standalone scripts when it cannot spawn. Edited modules: a kernel keeps every module it has imported, so after a project file is edited the next cell still runs the code that was loaded earlier. The result then carries a warning naming the edited modules (`warning` on the local kernel, `kernel.warning` on remote backends) and the agent can either `importlib.reload()` them or pass `reset: true`; kernel state is never discarded for this, and standard-library and installed packages are not watched.
- Security: child env is scrubbed (names containing `KEY`, `TOKEN`, `SECRET`, `PASSWORD`, `CREDENTIAL`, `PASSWD`, `AUTH` excluded). Only `HERMES_HOME`, `HERMES_PROFILE`, `HERMES_CONFIG`, `HERMES_ENV` (plus RPC vars, `TZ`, `HOME`) pass by exact name; the former broad `HERMES_*` prefix passthrough was removed. Opt back in via `terminal.env_passthrough` or a skill's `required_environment_variables`. Debug log: `execute_code: dropped N non-allowlisted HERMES_* var(s)`.
- Skills declaring `required_environment_variables` get them passed through to `execute_code` and `terminal` children after loading.
- Result always includes `status` (success / error / timeout / interrupted), `output`, `tool_calls_made`, `duration_seconds`. Timeout message: `Script timed out after 300s and was killed.`; user interruption: `[execution interrupted — user sent a new message]`.
- Platforms: Linux, macOS (Unix socket) and Windows (loopback TCP fallback). Remote backends use file-based RPC and require Python 3 inside the backend.

### v1.0.8 additions

- A cell's own `os.chdir()` also carries over to later cells until the terminal directory changes again.

## Related

- [Delegation](./delegation.md)
- [Cron Jobs](./cron.md)
