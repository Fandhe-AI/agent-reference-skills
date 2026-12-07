---
source: https://antigravity.google/docs/cli/headless
---

# Headless Mode

Commands to run `agy` non-interactively for scripts and CI: single prompts, output formats, structured output, stdin streaming, permissions, and exit handling.

## Signature / Usage

### Run a single prompt

The response goes to `stdout`; diagnostics go to `stderr`.

```bash
agy -p "In one sentence, what is a git rebase?"
```

Capture only the model response:

```bash
# Capture only the model response; diagnostics still print to the terminal.
answer=$(agy -p "Name three popular version control systems, comma-separated.")
```

### Choose an output format

Default text output:

```bash
agy -p "In one sentence, what does the command git bisect do?"
```

One JSON envelope on completion (pipe through `jq` to pretty-print):

```bash
agy -p "In one sentence, what is a git rebase?" --output-format json | jq
```

Newline-delimited JSON events:

```bash
agy -p "In one sentence, what is a git rebase?" --output-format stream-json
```

### Enforce structured output with a schema

```bash
agy -p "Parse the semantic version string v2.14.3 into an object with integer fields major, minor, and patch." \
  --output-format json \
  --json-schema '{"type":"object","properties":{"major":{"type":"integer"},"minor":{"type":"integer"},"patch":{"type":"integer"}},"required":["major","minor","patch"]}' | jq
```

Read the parsed value from `structured_output`:

```bash
agy -p "Parse the semantic version string v2.14.3 into an object with integer fields major, minor, and patch." \
  --output-format json \
  --json-schema '{"type":"object","properties":{"major":{"type":"integer"},"minor":{"type":"integer"},"patch":{"type":"integer"}},"required":["major","minor","patch"]}' \
  | jq '.structured_output'
```

### Parse output with jq

Get the response text from a JSON run:

```bash
agy -p "Name three popular version control systems, comma-separated." --output-format json | jq -r '.response'
```

Concatenate streaming text as it arrives:

```bash
agy -p "Explain what a merge conflict is in two sentences." --output-format stream-json \
  | jq -j 'select(.event=="step_update") | .step_update.text_delta // empty'
```

Read token usage from the terminal `result` event:

```bash
agy -p "In one sentence, what is a git rebase?" --output-format stream-json \
  | jq 'select(.event=="result") | .result.usage'
```

### Continue a conversation

```bash
# Continue the most recent conversation.
agy -p "Now explain your previous answer in more detail" --continue

# Resume a specific conversation by ID.
agy -p "Summarize what we discussed" --conversation 055a398f-db14-4c5f-abbb-1bf03f8120a7
```

### Stream prompts from stdin

`--input-format stream-json` requires `--output-format stream-json`. Pipe multiple prompts into a single session:

```bash
printf '%s\n' \
  '{"event":"user","message":{"content":"Reply with exactly the word: apple. Nothing else."}}' \
  '{"event":"user","message":{"content":"What word did I ask you to reply with in my previous message? Answer with just that word."}}' \
  | agy --input-format stream-json --output-format stream-json
```

Show only the final responses:

```bash
printf '%s\n' \
  '{"event":"user","message":{"content":"Reply with exactly: one"}}' \
  '{"event":"user","message":{"content":"Reply with exactly: two"}}' \
  | agy --input-format stream-json --output-format stream-json \
  | jq -r 'select(.event=="result") | "\(.result.num_turns): \(.result.response)"'
```

### Select a model, effort, or agent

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

### Pre-approve tools with permission rules

Add an `action(target)` rule under `permissions.allow` in `~/.gemini/antigravity-cli/settings.json`:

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

### Auto-approve every tool for a run

> **Warning**: `--dangerously-skip-permissions` approves all tool calls, including file writes and command execution. Prefer scoped `permissions.allow` rules unless you fully trust the prompt and environment.

```bash
agy -p "Run the test suite and report failures" --dangerously-skip-permissions
```

### Handle exit codes and errors

A successful run exits `0`. Pinning an unknown model exits `1` and returns an error envelope:

```bash
agy -p "hi" --model does-not-exist-model --output-format json; echo "exit=$?"
```

### Set a time limit

```bash
agy -p "Summarize the design tradeoffs of optimistic locking." --print-timeout 15m
```

### Run the agent in CI

Fail the job on error and save the response:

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
| `--effort` | — | Reasoning effort: `low`, `medium`, `high`, `xhigh`, or `max` (depending on the model) |
| `--agent` | — | Agent for this run (refer to `agy agents`) |
| `--continue`, `-c` | `false` | Continue the most recent conversation |
| `--conversation` | — | Resume a conversation by ID |
| `--dangerously-skip-permissions` | `false` | Auto-approve all tool permission requests |
| `--print-timeout` | `0s` | Maximum time to wait for a response (`0s` means no limit) |
| `--sandbox` | `false` | Run with terminal sandbox restrictions enabled |

## Notes

- Headless mode uses cached credentials. Authenticate once with an interactive `agy` session first; an unauthenticated non-interactive run exits with an `authentication required` error.
- A tool action that requires approval it cannot obtain in headless mode is soft-denied: the run continues, exits `0`, and prints a notice to `stderr`.
- Streaming input: passing a prompt with `-p` is dropped, and slash commands such as `/model` or `/usage` cannot be sent into the stream; run them as a separate `agy -p /model` command.
- The Python `subprocess` driver example and the JSON event samples in the source are not copied here; see the references.
- Source: https://antigravity.google/docs/cli/headless (retrieved 2026-12-07)

## Related

- [Headless mode](../references/cli/headless.md)
- [Headless options](../references/cli/headless-options.md)
- [Headless stdin streaming](../references/cli/headless-stdin-streaming.md)
- [CLI launch, modes, and flags](./cli-launch-and-flags.md)
