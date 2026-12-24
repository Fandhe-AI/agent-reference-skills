---
source: https://dev.meta.ai/docs/cookbook/deterministic-replay
---

# Deterministic replay in CI

Replay recorded Muse Code events offline with `muse trace inspect` and gate a merge on a golden fixture's projection diff count.

## Signature / Usage

Inspect the newest recorded session log:

```bash
SESSION_ROOT="${XDG_DATA_HOME:-$HOME/.local/share}/muse/sessions"
F="$(ls -1t "$SESSION_ROOT"/$(date +%Y/%m/%d)/*/session.jsonl | head -n 1)"
muse trace inspect --session-log "$F" --render-mode compact
```

A golden fixture pairs focused `agent.run` records with the expected model context (`golden-traces/checkout_probe.json`):

```json
{
  "schema_version": 1,
  "name": "checkout_probe",
  "run_records": [
    { "payload": { "kind": "started", "prompt": "Read tariff.py and tell me the exact final checkout total it prints after the Grintable surcharge. Give the number." } },
    { "payload": { "kind": "tool_result", "call_id": "c1", "text": "Final total: 138.00" } },
    { "payload": { "kind": "assistant_message_committed", "text": "Final total: 138.00", "message_id": "018f0000-0000-7000-8000-000000000301", "response_id": "resp_1" } },
    { "payload": { "kind": "terminal", "terminal": "completed", "reason": null } }
  ],
  "expected_model_context": {
    "messages": [
      { "role": "user", "text": "Read tariff.py and tell me the exact final checkout total it prints after the Grintable surcharge. Give the number." },
      { "role": "tool", "call_id": "c1", "text": "Final total: 138.00" },
      { "role": "assistant", "text": "Final total: 138.00" }
    ],
    "assistant_text": "Final total: 138.00",
    "terminal": "completed",
    "usage": { "input_tokens": 41, "output_tokens": 18, "cached_tokens": 0 }
  }
}
```

Replay the fixture:

```bash
$ muse trace inspect --fixture golden-traces/checkout_probe.json
Trace: checkout_probe
Result: completed
Records: run=7 task=0
Diffs:
  none
```

Gate on the diff count, not the exit code:

```bash
muse trace inspect --fixture <name> --format json | jq -e '.diffs | length == 0'
```

## Notes

- The JSON above abbreviates each record to its payload, as the recipe does. The committed fixture in the cookbook repository includes the full event envelopes that replay validates, so don't use the abbreviated JSON as a working fixture.
- Replay is offline and pure: no model, no tool, no network. `Diffs: none` is the pass signal; `muse trace inspect` is a read-only viewer and exits zero even when a fixture drifted.
- A raw session log has no expected projection, so `Diffs: 0` on `--session-log` is not a golden comparison. Fixture v1 is developer-authored; Muse Code does not convert a session log into a fixture directly.
- Pass the fixture filename with its extension (`checkout_probe.json`) or a full path, otherwise the report reads `Result: unknown`. Fixtures are `schema_version: 1`.
- The recipe's `artifacts/replay_gate.sh` and `ci-replay-gate.yml` live in the cookbook repository and are not reproduced here.
- Source: https://dev.meta.ai/docs/cookbook/deterministic-replay (retrieved 2026-12-24)

## Related

- [Audit and resume agent sessions](./audit-agent-sessions.md)
- [Headless and CI run](./headless-ci-exec.md)
