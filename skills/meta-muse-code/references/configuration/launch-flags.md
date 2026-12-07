---
source: https://dev.meta.ai/docs/muse-code/configuration
---

# Launch flags

Muse Code has two launch surfaces with **separate** flag sets: the interactive TUI (`muse …`) and headless (`muse exec …`). Some flags exist on only one.

## Signature / Usage

```bash
muse --approval-mode untrusted
muse --approval-judge off
```

Headless-only flags (`muse exec …`), as listed in the source:

```
--json
--prompt-file <path>
--max-model-steps <n>
```

## Options / Props

| Flag | Surface | Description |
|------|---------|-------------|
| `--model <id>`, `--reasoning-effort <level>` | both | Model and reasoning depth |
| `--sandbox-network <mode>`, `--disable-sandbox`, `--disable-approval`, `--yolo`, `--trust-workspace` | both | Permissions and sandbox |
| `--approval-mode <mode>`, `--approval-judge <on\|off>` | both | Tune approvals |
| `--subagent-worktree-isolation` | both | Compatibility flag. Isolation is requested per subagent; the flag does not isolate every child |
| `--workspace <path>` | both | Root policy-gated workspace tools at a path |
| `--no-session-log` | both | Don't retain the session event log |
| `--contributor-mode <on\|off>` | both | Turn Contributor mode on or off for this run only, without changing your saved setting |
| `--json` | `muse exec` | Emit JSONL events |
| `--prompt-file <path>` | `muse exec` | Read the prompt from a file |
| `--max-model-steps <n>` | `muse exec` | Cap the run |

## Notes

- `muse exec` accepts both approval flags. They configure the policy before the run starts. A headless run has no interactive UI for answering a human approval prompt, so choose a policy that can complete unattended or expect the held action to remain unresolved.
- Both `muse --no-session-log` and `muse exec --no-session-log` run without retained session state, which disables resume and the other retained-session features. Generated inline workflow scripts then use process-lifetime temporary storage, which cannot support retained recovery.
- Set `MUSE_TRANSPORT_TRACE=1` to print raw provider request and response lines to stderr while debugging model calls. Credentials are scrubbed from the output.
- Source: https://dev.meta.ai/docs/muse-code/configuration (retrieved 2026-12-07)

## Related

- [Model and reasoning effort](./model-and-reasoning-effort.md)
- [Approval modes](./approval-modes.md)
- [Run without guardrails](./run-without-guardrails.md)
