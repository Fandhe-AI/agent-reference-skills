---
source: https://antigravity.google/docs/cli/headless#stream-prompts-from-stdin
---

# Headless stdin streaming (--input-format stream-json)

Maintain one continuous conversation process, feeding prompts on stdin; each prompt runs a full turn and emits its own `result` event.

## Signature / Usage

A prompt is a `user` event with a `message`, one JSON object per line:

```json
{ "event": "user", "message": { "content": "Reply with exactly the word: apple. Nothing else." } }
```

Pipe several prompts into a single session:

```bash
printf '%s\n' \
  '{"event":"user","message":{"content":"Reply with exactly the word: apple. Nothing else."}}' \
  '{"event":"user","message":{"content":"What word did I ask you to reply with in my previous message? Answer with just that word."}}' \
  | agy --input-format stream-json --output-format stream-json
```

`content` accepts a string or a list of text blocks; these are equivalent:

```json
{ "event": "user", "message": { "content": "Reply with exactly: banana" } }
{ "event": "user", "message": { "content": [{ "type": "text", "text": "Reply with exactly: banana" }] } }
```

Filter final responses:

```bash
printf '%s\n' \
  '{"event":"user","message":{"content":"Reply with exactly: one"}}' \
  '{"event":"user","message":{"content":"Reply with exactly: two"}}' \
  | agy --input-format stream-json --output-format stream-json \
  | jq -r 'select(.event=="result") | "\(.result.num_turns): \(.result.response)"'
```

Drive a session programmatically:

```python
import json
import subprocess

proc = subprocess.Popen(
    ["agy", "--input-format", "stream-json", "--output-format", "stream-json"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    text=True,
    bufsize=1,
)


def ask(prompt):
    """Send one prompt and return the response for that turn."""
    message = {"event": "user", "message": {"content": prompt}}
    proc.stdin.write(json.dumps(message) + "\n")
    proc.stdin.flush()
    for line in proc.stdout:
        event = json.loads(line)
        if event["event"] == "result":
            return event["result"]["response"]


first = ask("Name one popular version control system. Answer with one word.")
print(ask(f"Name a competitor to {first.strip()}. Answer with one word."))

proc.stdin.close()
proc.wait()
```

## Options / Props

`result` field scope across turns:

| Field | Scope |
| --- | --- |
| `response` | The turn that emitted it |
| `num_turns` | Cumulative over the session |
| `usage` | Cumulative over the session |
| `duration_seconds` | Cumulative over the session |

Unsupported input handling:

| Input | Result | Exit |
| --- | --- | --- |
| Unrecognized `event` name | Skipped: warning logged to `stderr` | — |
| `control_request` or `control_response` events | `ERROR` result, session ends | `2` |
| Slash command handled by the CLI such as `/model` | `ERROR` result, session ends | `2` |
| Message missing the `event` field | `ERROR` result, session ends | `1` |
| Invalid JSON line | `ERROR` result, session ends | `1` |
| Content block type other than `text` | `ERROR` result, session ends | `1` |

Common mistakes:

| Mistake | Why it fails | How to fix it |
| --- | --- | --- |
| **Pairing with `--output-format json` or `text`** | Those formats only emit a single output envelope when the process exits, causing every turn except the last one to be lost. | Always use `--output-format stream-json` with this input mode. |
| **Passing a prompt with the `-p` flag** | Streaming mode exclusively listens for prompts on `stdin`. Any prompt passed through a command-line flag is dropped. | Send the prompt into `stdin` as a `user` message instead. |
| **Sending `/model` or `/usage` into the stream** | The CLI handles these commands internally outside of the event stream, breaking the JSON flow. | Run `agy -p /model` as an entirely separate, standalone command. |
| **Treating `num_turns` as a per-turn count** | Metadata counters (like turns, duration, and usage) track the entire cumulative session, not just the active turn. | Use the `response` field to get the text for the current turn. |
| **Waiting for the process to exit before reading `stdout`** | The session stays open indefinitely until `stdin` is closed. If your script waits for an exit signal, it hangs. | Read the events line-by-line as they arrive, and manually close `stdin` when finished. |

## Notes

- `--input-format stream-json` requires `--output-format stream-json`; one `result` event per turn. The first turn emits `init` once; a single `conversation_id` tracks the session.
- Subsequent turns skip startup overhead, so this is faster than repeated `--continue` runs.
- `text` is the only supported content block type; any other type ends the session with an error rather than being dropped.
- Wait for the `result` event of the current prompt before writing the next one.
- End a session by closing `stdin`; the process exits after the current turn completes (a final prompt written right before closing still gets its `result`). Clean sessions exit `0`.
- Unrecognized `event` names are skipped with a warning such as `warning: ignoring unsupported stream input message event "future_thing"` so newer protocol clients don't crash older CLIs. Any other error terminates the session; completed turns keep their `result` events. Slash commands the CLI answers itself (such as `/model` and `/usage`) produce a text report and can't be used in a streaming session.
- Available on: Antigravity CLI.
- Source: https://antigravity.google/docs/cli/headless (retrieved 2026-12-07)

## Related

- [headless.md](./headless.md)
- [headless-options.md](./headless-options.md)
