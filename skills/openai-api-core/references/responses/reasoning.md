# Reasoning models

Reasoning models (e.g. GPT-6 Astra) use internal reasoning tokens before producing a response, improving planning, tool use, and multi-step tasks. Work best via the Responses API.

## Signature / Usage

```python
response = client.responses.create(
    model="gpt-6.3-astra",
    reasoning={"effort": "low"},
    input=[{"role": "user", "content": prompt}],
)
print(response.output_text)
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| reasoning.effort | `none` \| `minimal` \| `low` \| `medium` \| `high` \| `xhigh` \| `max` | model-dependent (`gpt-5.5` defaults to `medium`) | How much the model thinks before responding; supported values are model-dependent. GPT-6.3 Astra, GPT-6.2 Astra and GPT-6.2 Sol require at least `low`; GPT-6.2 Astra and GPT-6.2 Sol reject `none` (HTTP 400). GPT-6 Astra does not support `none` (HTTP 400); GPT-6.1 Sol supports neither `none` nor `minimal` and defaults to `medium` (GPT-6 Sol and GPT-6 Luna also default to `medium`) |
| reasoning.mode | `standard` \| `pro` | `standard` | GPT-5.6 and GPT-6 models; `pro` does more model work for harder tasks (higher latency/cost), independent of `effort`. GPT-6.3 Astra does not support `pro` |
| reasoning.experimental.persistent.deadline | `"24h"` | — | Beta, GPT-6.3 Astra: persistent reasoning instead of a fixed `effort` (see [persistent-reasoning](./persistent-reasoning.md)) |
| reasoning.context | `auto` \| `current_turn` \| `all_turns` | `auto` (→ model default) | Whether reasoning items from earlier turns are rendered into the next sample; GPT-5.6 defaults to `all_turns`, earlier models to `current_turn` |
| reasoning.summary | `auto` \| `concise` \| `detailed` | — | Opt in to a summary of the model's reasoning in the `reasoning` output item's `summary` array |
| `configuration_update` (input item) | `{"type": "configuration_update", "reasoning": {"effort": "high"}}` | — | Place before the next user message (HTTP Responses `input` or WebSocket `response.create`); applies to later responses until another `configuration_update` overrides it. Leave request-level `reasoning.effort` unchanged to preserve the prompt-cache prefix. GPT-6 and later, standard single-agent mode only; the item can update reasoning effort and response format (`text.format`, see [structured outputs](../structured-streaming/structured-outputs.md)) |
| max_output_tokens | integer | — | Caps total generated tokens (reasoning + visible + formatting); insufficient budget yields `status: incomplete` with `incomplete_details.reason: max_output_tokens` |
| phase (per assistant message item) | `commentary` \| `final_answer` | — | GPT-5.5/5.4 only; marks intermediate updates vs the completed answer to avoid early stopping |

## Notes

- Use the Responses API for function calling: Chat Completions does not support function calling with GPT-6.2 Astra, GPT-6.2 Sol, GPT-6 Astra or GPT-6.1 Sol (GPT-6.3 Astra also requires Responses for tool calling, per the deployment checklist).
- Reasoning tokens are billed as output tokens and occupy context window space, but are not returned as raw text (only optional summaries). OpenAI recommends reserving ≥25,000 tokens for reasoning + output when starting out.
- When function calling with a reasoning model, pass back all reasoning items since the last `user` message (via `previous_response_id`, or by replaying all `output` items) so the model can continue reasoning efficiently.
- In stateless mode (`store: false` or ZDR orgs), reasoning items include `encrypted_content` by default — replay them to preserve reasoning continuity without server-side storage.
- `reasoning.context: all_turns` only has an effect when the request can see earlier response items (`previous_response_id`, a Conversation, or manually replayed history); on the first request `current_turn` and `all_turns` behave the same.
- Organization verification may be required before using reasoning summaries with the latest models.

- Source for the GPT-6.3 Astra items: https://developers.openai.com/api/docs/guides/reasoning and https://developers.openai.com/api/docs/guides/deployment-checklist (Markdown twins, retrieved 2026-12-23; only those items were re-checked).

## Related

- [reasoning-best-practices](./reasoning-best-practices.md)
- [persistent-reasoning](./persistent-reasoning.md)
- [conversation-state](./conversation-state.md)
- [keep-prefix-unchanged](./keep-prefix-unchanged.md)
