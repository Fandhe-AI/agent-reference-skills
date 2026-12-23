---
source: https://aistudio.google.com/docs/mid-conversation-instructions
---

# Mid-conversation system instructions

Preview (`v1beta`). On the Interactions API, a `system_input` step appends new rules or function tool changes while earlier turns stay cached.

## Signature / Usage

Send a system instruction (Python):

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

first = client.interactions.create(
    model="gemini-helium",
    input="Hi, I have a question about my account privacy settings.",
)

interaction = client.interactions.create(
    model="gemini-helium",
    previous_interaction_id=first.id,
    input=[
        {
            "type": "system_input",
            "content": [
                {
                    "type": "text",
                    "text": "The user is in California. Start your reply with a brief CCPA privacy rights notice.",
                }
            ],
        },
        {
            "type": "user_input",
            "content": [
                {"type": "text", "text": "How can I request a copy of the personal data stored on my account?"}
            ],
        },
    ],
)

print(interaction.output_text)
```

## Options / Props

| Field | Description |
|-------|-------------|
| `content` | Text only. Required unless the step adds or removes tools. |
| `added_tools` | Full function definitions, same schema as `tools` entries. |
| `removed_tools` | Tool objects with `"type": "function"` and `"name"`, not bare strings. |

## Notes

- Send `system_input` directly before a `user_input` step, at most one per turn, never alone or together with a `function_result`; violations return HTTP 400.
- Instructions accumulate; on conflict the model favors the most recent one.
- `added_tools` / `removed_tools` support custom `function` tools only. Keep passing the original `tools` list every turn (including removed tools), and don't re-declare added tools there.
- Adding a function name that is already active, or removing one that isn't active, returns HTTP 400. `removed_tools` is processed before `added_tools`, so listing the same name in both replaces a schema in place.
- `tool_choice` applies only to tools in the initial `tools` list; the model can still call tools added with `added_tools`.
- Each `system_input` stays in context for the rest of the conversation and can't be removed. To reverse one, tell the model to ignore the earlier rule.
- Stateless mode (`store=False`) works too: keep every prior step, including `system_input`, in the replayed history and pass the same original `tools` list.
- Supported models: `gemini-4-carbon`, `gemini-4-neon`, `gemini-helium`, `gemini-4-hydrogen`. Not supported by `generateContent` or `agent` interactions.
- Source: https://aistudio.google.com/docs/mid-conversation-instructions (fetched 2026-12-23)

## Related

- [Text generation](./text-generation.md)
- [Tool retrieval](../tools-grounding/tool-retrieval.md)
