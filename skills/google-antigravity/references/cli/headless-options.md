---
source: https://antigravity.google/docs/cli/headless#select-a-model-effort-or-agent
---

# Headless model selection, permissions, exit codes, and CI

Pin a model, effort, or agent; understand headless permissions and exit codes; run in CI.

## Signature / Usage

```bash
agy models
```

```bash
# Pin a model by slug.
agy -p "Reverse the string antigravity." --model gemini-4-hydrogen-medium

# Set reasoning effort (low, medium, high, xhigh, or max, depending on the model).
agy -p "Outline a plan to add caching to this service." --effort high

# Select an agent (list them with `agy agents`).
agy -p "Review this function for edge cases." --agent <agent-name>
```

Pre-grant tools under `permissions.allow` in `~/.gemini/antigravity-cli/settings.json`:

```json
{
  "permissions": {
    "allow": [
      "command(git)",
      "command(regex:npm run (build|lint|test))",
      "write_file(/tmp/build-output)"
    ]
  }
}
```

Auto-approve every tool for a run:

```bash
agy -p "Run the test suite and report failures" --dangerously-skip-permissions
```

Set a time limit:

```bash
agy -p "Summarize the design tradeoffs of optimistic locking." --print-timeout 15m
```

Failure example (exit code is non-zero):

```bash
agy -p "hi" --model does-not-exist-model --output-format json; echo "exit=$?"
```

CI example, failing the job on error and saving the response:

```bash
#!/usr/bin/env bash
set -euo pipefail

result=$(agy -p "Name three popular version control systems, comma-separated." \
  --output-format json \
  --print-timeout 10m)

status=$(echo "$result" | jq -r '.status')
if [[ "$status" != "SUCCESS" ]]; then
  echo "Agent run failed: $(echo "$result" | jq -r '.error')" >&2
  exit 1
fi

echo "$result" | jq -r '.response' > result.txt
```

## Options / Props

| Flag | Default | Description |
| --- | --- | --- |
| `-p`, `--print`, `--prompt` | — | Run a single prompt non-interactively and print the response |
| `--output-format` | `text` | Output format: `text`, `json`, or `stream-json` |
| `--input-format` | `text` | Input format: `text` or `stream-json`; reads prompts on stdin |
| `--json-schema` | — | Schema string or file path to enforce structured output |
| `--model` | — | Model slug for this run (refer to `agy models`) |
| `--effort` | — | [Reasoning effort](https://antigravity.google/docs/cli/commands/effort): `low`, `medium`, `high`, `xhigh`, or `max` (depending on the model) |
| `--agent` | — | Agent for this run (refer to `agy agents`) |
| `--continue`, `-c` | `false` | Continue the most recent conversation |
| `--conversation` | — | Resume a conversation by ID |
| `--dangerously-skip-permissions` | `false` | Auto-approve all tool permission requests |
| `--print-timeout` | `0s` | Maximum time to wait for a response (`0s` means no limit) |
| `--sandbox` | `false` | Run with terminal sandbox restrictions enabled |

## Notes

- `agy models` prints slugs with labels (for example `gemini-4-hydrogen-medium  Gemini Hydrogen (Medium)`); the list in the source is abbreviated and model names change, so run it for the current list.
- Unlike the interactive UI, headless mode doesn't silently fall back when `--model` names an unknown model; it exits non-zero with an `ERROR` status.
- No interactive prompt exists in headless mode. Since `v1.5.7`, if `agentMode` isn't set, `agy -p` runs in `auto` mode where available, otherwise `default`; pass `--mode` or set `agentMode` to pin a mode in CI. In `default` mode, shell commands default to **Ask**; in `auto` mode, workspace edits, outside-workspace reads (`v1.5.14+`), and sandboxed or safe, reversible commands run automatically, while outside-workspace writes and risky or irreversible actions still require approval. Any tool action needing approval that can't be obtained is soft-denied: the run continues, exits `0`, and prints a notice to `stderr` naming the tool and how to allow it.
- Warning: `--dangerously-skip-permissions` approves all tool calls, including file writes and command execution. Prefer scoped `permissions.allow` rules unless you fully trust the prompt and environment. Rule syntax: https://antigravity.google/docs/permissions?tab=cli.
- A successful run exits `0`; a failed run exits non-zero (for example, `exit=1` for an unknown model) and writes the reason to `stderr`; in `json` and `stream-json` modes the failure also appears in `status` and `error`. By default there is no time limit; set `--print-timeout`.
- Status values are listed in headless.md.
- Available on: Antigravity CLI.
- Source: https://antigravity.google/docs/cli/headless (retrieved 2026-12-23)

## Related

- [headless.md](./headless.md)
- [headless-stdin-streaming.md](./headless-stdin-streaming.md)
- [modes.md](./modes.md)
