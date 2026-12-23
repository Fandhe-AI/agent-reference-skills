---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/06_reasoning_tokens.ipynb
---

# Reasoning replay

How reasoning carries across turns: stored by the server, or replayed by a client that uses `store: false`.

## Signature / Usage

Request encrypted reasoning:

```python
resp = client.responses.create(
    model="muse-spark-1.3",
    input="In one sentence, why is the sky blue?",
    reasoning={"effort": "low"},
    include=["reasoning.encrypted_content"],
    store=False,
)

print("output items:", [item.type for item in resp.output])
for item in resp.output:
    if item.type == "reasoning":
        print("reasoning id:", item.id)
        print("summary:", item.summary)
        print(
            "encrypted_content present:", bool(getattr(item, "encrypted_content", None))
        )
print("answer:", resp.output_text)
```

Swift backend: request the encrypted content with `store: false`:

```swift
    let body: [String: Any] = [
      "model": config.model,
      "instructions": system,
      "input": conversation,
      "tools": tools,
      "parallel_tool_calls": false,
      "stream": false,
      "store": false,
      "include": ["reasoning.encrypted_content"],
      "max_output_tokens": 128000,
      "reasoning": ["effort": reasoningEffort, "summary": "auto"],
    ]
```

It rebuilds each reasoning item as `id`, `summary`, and `encrypted_content`:

```swift
private func reasoningPassbackItem(from item: [String: Any]) -> [String: Any]? {
  guard let reasoningId = item["id"] as? String, !reasoningId.isEmpty else { return nil }
  let summaryParts = (item["summary"] as? [[String: Any]]) ?? []
  let reasoningText = summaryParts.compactMap { $0["text"] as? String }
    .filter { !$0.isEmpty }
    .joined(separator: "\n")
  let encryptedContent = item["encrypted_content"] as? String
  guard encryptedContent != nil || !reasoningText.isEmpty else { return nil }
  var passback: [String: Any] = [
    "type": "reasoning",
    "id": reasoningId,
    "summary": reasoningText.isEmpty ? [] : [["type": "summary_text", "text": reasoningText]],
  ]
  if let encryptedContent { passback["encrypted_content"] = encryptedContent }
  return passback
}
```

Python backend (no `include`): reasoning items are dropped from the replayed history.

```python
        # Replay messages and function calls, but drop reasoning items: with
        # store:false there is no server-side state to resolve their opaque ids
        # against, and echoing them back triggers the endpoint's "persistence
        # service error" on the next turn.
        replay_items = [item for item in output if item.get("type") != "reasoning"]
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Name | Description |
| --- | --- |
| `previous_response_id` | The simplest way: the server replays stored reasoning and history |
| `include` | `["reasoning.encrypted_content"]` returns the encrypted content |
| `store` | `False` for a client that holds its own history |
| `summary` | The notebook says it is empty for Muse Spark today |

## Notes

The sources handle `store: false` in three ways under different conditions. None is stated to be the only correct one.

| Source | `include` | What is replayed |
| --- | --- | --- |
| `metacua` Python `muse_spark.py` | none | Reasoning items are dropped; the source comment says echoing them triggers a "persistence service error" |
| `metacua` Swift `MuseSparkBackend.swift` | `reasoning.encrypted_content` | Reasoning rebuilt as `id` + `summary` + `encrypted_content` and sent back |
| legal-agent-workshop `loop.py` (see [Agent loop](./agent-loop.md)) | none | The whole `response.output`, reasoning included |

- Python `muse_spark.py` and the workshop `loop.py` both send `store: false` without `include`, yet one drops reasoning items and the other replays them. The sources give no reason for this difference.
- If you replay reasoning with `store: false`, the notebook and the Swift backend both request the encrypted content; verify the behavior against the API before relying on another combination.
- The encrypted content can be replayed but not read.
- The Swift backend also sends `reasoning.summary: "auto"`.
- `client`, `config`, `system`, `conversation`, `tools`, `reasoningEffort`, and `output` are set up outside these excerpts.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/06_reasoning_tokens.ipynb (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/03_use_cases/13_macos_cua/src/metacua/MuseSparkBackend.swift (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/03_use_cases/13_macos_cua/python/metacua/muse_spark.py (commit a734562; retrieved 2026-12-23)

## Related

- [Function tools](./function-tools.md)
- [Reasoning effort](../chat-completions/reasoning-effort.md)
