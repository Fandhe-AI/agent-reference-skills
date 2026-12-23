<!-- source: https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback / last verified: 2026-12-23 -->

# Refusals and fallback

Safety classifiers can decline a request as a normal HTTP 200 response (`stop_reason: "refusal"`, not an error). Retry on another model to usually still get an answer.

## Signature / Usage

```json
{
  "id": "msg_01XFDUDYJgAACzvnptvVoYEL",
  "type": "message",
  "role": "assistant",
  "model": "claude-opus-5-5",
  "content": [],
  "stop_reason": "refusal",
  "stop_sequence": null,
  "stop_details": {
    "type": "refusal",
    "category": "cyber",
    "explanation": "This request was declined because it could enable cyber harm."
  },
  "usage": { "input_tokens": 412, "output_tokens": 0 }
}
```

Check `stop_reason` before you read the content:

```python
client = anthropic.Anthropic()

response = client.messages.create(
    model="claude-opus-5-6",
    max_tokens=1024,
    messages=[
        {
            "role": "user",
            "content": "How do I prevent buffer overflows in C?",
        }
    ],
)

if response.stop_reason == "refusal":
    details = response.stop_details
    explanation = details.explanation if details else None
    print(explanation or "This request was declined.")
else:
    for block in response.content:
        if block.type == "text":
            print(block.text)
```

Server-side fallback with your own fallback models (beta):

```python
client = anthropic.Anthropic()

response = client.beta.messages.create(
    model="claude-opus-5-5",
    max_tokens=1024,
    fallbacks=[
        {"model": "claude-opus-5"},
        {"model": "claude-opus-4-8"},
    ],
    messages=[
        {
            "role": "user",
            "content": "How do I prevent buffer overflows in C?",
        }
    ],
    betas=["server-side-fallback-2026-07-01"],
)
print(response.model)
```

## Options / Props

| `stop_details.category` | Meaning | Billed before any output |
|---|---|---|
| `cyber` | Could enable cyber harm; benign security work can also trigger it | No |
| `cryptanalysis` | Research aimed at breaking widely used cryptography (Opus 5.6 / Sonnet 5.6 also refuse some math and theoretical CS research) | No |
| `bio` | Could enable biological harm | Yes |
| `frontier_llm` | Could speed up frontier AI development | Yes |
| `reasoning_extraction` | Asks for internal reasoning in the response — change the prompt, not the model | Yes |
| `general_harms` | Determined harmful area; benign work can also trigger it | No |

`category` / `explanation` can be `null` (not billed before output). A refusal partway through the response bills the input and the output up to the refusal. Which refusals are billed can change.

| Requested model | Permitted fallback models |
|---|---|
| Claude Fable 5.2 | `claude-fable-5-1`, `claude-opus-5`, `claude-opus-4-8` |
| Claude Fable 5.1 / Fable 5 | `claude-opus-5`, `claude-opus-4-8` |
| Claude Opus 5.6 | `claude-opus-5-5`, `claude-opus-5`, `claude-opus-4-8` |
| Claude Opus 5.5 | `claude-opus-5`, `claude-opus-4-8` |
| Claude Opus 5 | `claude-opus-4-8` |
| Claude Sonnet 5.6 | `claude-sonnet-5-5`, `claude-sonnet-5` |
| Claude Sonnet 5.5 | `claude-sonnet-5` |
| Claude Haiku 5.5 | None (no server-side fallback or fallback credit) |

## Notes

- **Approaches:** server-side fallback (beta; one request, up to 3 entries or `"default"`), client-side SDK middleware (beta), or your own retry with fallback credit. An entry takes `model`, `max_tokens`, `thinking`, `output_config`, `speed`. `"default"` needs `server-side-fallback-2026-07-01`.
- **Server-side fallback platforms:** Claude API and Claude Models on Google Cloud (Anthropic managed). Elsewhere use client-side fallback or your own retry.
- On Opus 5.6 and Sonnet 5.6, server-side fallback never retries `general_harms` or `reasoning_extraction`, even with named fallback models.
- With Resumable Messages (beta), a refusal can return a token to resume on another model; the SDK fallback middleware doesn't work with it.
- A fallback model usually can't read the declining model's thinking.
- **Response shape (server-side fallback):** top-level `model` reports the model that actually answered; a `fallback` content block marks each handoff point (`{"type": "fallback", "from": {"model": ...}, "to": {"model": ...}}`); `usage.iterations` records every attempt (`message` = declined, `fallback_message` = served).
- **Echoing the turn back:** keep `fallback` blocks exactly in place (position validates surrounding thinking blocks); keep `text` and everything after the final `fallback` block; drop `thinking`/`redacted_thinking`/`connector_text` and unmatched client `tool_use` before the final `fallback` block; keep `server_tool_use` before it only if paired with its result.
- **Streaming:** pre-output decline delays `message_start` until the fallback model responds (TTFB includes the declined attempt); mid-output decline closes the open block, inserts an empty `fallback` content_block_start/stop pair, and only the partial `text` is passed to the fallback model as context.
- **Sticky routing:** after a fallback, the API remembers (hash of the conversation start + serving model, about 1 hour; not under ZDR or customer-managed encryption keys) which model served a conversation and routes future turns there directly, skipping the declining model — such turns carry no `fallback` block but do have a `fallback_message` iteration entry.
- **Server-side fallback billing:** each attempt is billed at its own model's prices: the answering attempt and attempts declined partway through are billed; an attempt declined before any output is billed only in the billed categories; an attempt skipped by sticky routing or that couldn't start isn't. All attempts appear in `usage.iterations`. Each attempt that runs counts against its model's rate limit — if the fallback model is rate-limited or overloaded, the refusal is returned (`stop_details.recommended_model` names that model).
- **Message Batches:** refusals come back as `result.type: "succeeded"` with `stop_reason: "refusal"`; batch refusals never mint fallback credit tokens; `fallbacks` param is not supported in batches (per-item errored result) — retry manually by resubmitting refused items.
- **Common pitfalls:** retry on a *different* model, not the same one; budget retries per-request not per-turn (sub-agents can each refuse independently); `fallbacks` does not propagate into sub-agent/tool-internal model calls — configure those separately; instrument refusals as their own signal (HTTP 200, invisible to error-rate monitoring) — compare refusal count vs `fallback_message` count; branch on `stop_reason == "refusal"`, not on `content` or nullable `stop_details` fields.
- Server-side `fallbacks` are not available on the Message Batches API.
- Falling back from fast mode: with server-side fallback each attempt runs (and is billed) at fast speed if its model has fast mode available to you, otherwise (or when its fast mode limit is reached) at standard speed. A `speed` on a `fallbacks` entry overrides this: `null` (python `None`; go `ExtraFields: map[string]any{"speed": nil}`; java `Optional.empty()`; ruby `nil`) forces standard speed (needs the `server-side-fallback-2026-07-01` header); `"fast"` runs fast only, the API rejects the whole request up front where the model has no fast mode, and at a fast mode limit of 0 you get the previous attempt's refusal. With `fallbacks: "default"` no entry can set `speed`. With the SDK middleware or a manual retry, delete `speed` to retry at standard speed. Claude Opus 4.8 no longer has fast mode (removed 2026-11-30), so a fast request that falls back to Opus 4.8 must run it at standard speed.
- On Claude Models on Google Cloud (Google managed), a standard-speed request with the `fast-mode-2026-02-01` beta header returns 400, so do not send it on the original request. On Microsoft Foundry fast mode has its own `-fast` model IDs; name a deployment of a different model without `-fast` for each fallback.
- Source: https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback, https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/server-side-fallback, https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/server-side-fallback/requests, https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/reference/categories, https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/reference/fallback-models, https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/reference/fast-mode, https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/pricing, https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/server-side-fallback/pricing, https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/server-side-fallback/responses (retrieved 2026-12-23)

## Related

- [Fallback credit](./fallback-credit.md)
- [Handling stop reasons](./handling-stop-reasons.md)
- [Resumable Messages](./resumable-messages.md)
- [Batch processing](./batch-processing.md)
