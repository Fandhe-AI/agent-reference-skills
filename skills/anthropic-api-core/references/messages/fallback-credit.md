<!-- source: https://platform.claude.com/docs/en/build-with-claude/fallback-credit / last verified: 2026-12-23 -->

# Fallback credit

Avoid paying the prompt-cache write cost twice when you retry a refused request on another model yourself (beta). Server-side and client-side fallback apply the credit for you; with Resumable Messages the resumption token replaces the fallback credit token.

## Signature / Usage

Send the beta on the first request and on the retry:

Adapted (not in the official docs): the imports are added.

```python
import anthropic
from anthropic.types.beta import BetaMessage, BetaMessageParam

client = anthropic.Anthropic()
messages: list[BetaMessageParam] = [
    {"role": "user", "content": "How do I prevent buffer overflows in C?"}
]


def send(
    model: str, messages: list[BetaMessageParam], token: str | None = None
) -> BetaMessage:
    return client.beta.messages.create(
        model=model,
        max_tokens=1024,
        cache_control={"type": "ephemeral"},
        messages=messages,
        fallback_credit_token=token or anthropic.omit,
        betas=["fallback-credit-2026-07-01"],
    )


response = send("claude-opus-5-5", messages)
details = response.stop_details
if details and details.type == "refusal":
    token = details.fallback_credit_token
    response = send("claude-opus-4-8", messages, token)
print(response.model)
```

## Options / Props

| Field | Type | Description |
|---|---|---|
| `stop_details.fallback_credit_token` | string \| null | One-time credit; `null` when there is nothing to credit |
| `stop_details.fallback_has_prefill_claim` | boolean \| null | `true`: the retry can continue the partial response with the refused `content` as one assistant message |
| `fallback_credit_token` (retry) | string or `{"token": ..., "mode": "strict" \| "best_effort"}` | `strict` (default): a failed token returns 400. `best_effort`: the retry is served at the normal price |
| `usage.fallback_credit` | object | Outcome of the retry (`redeemed`, or a reason such as `body_mismatch`, `invalid_target_model`, `expired`) |

## Notes

- Retry within 5 minutes on a permitted fallback model: Opus 5.6 → `claude-opus-5-5` / `claude-opus-5` / `claude-opus-4-8`; Sonnet 5.6 → `claude-sonnet-5-5` / `claude-sonnet-5`; Opus 5.5 → `claude-opus-5` / `claude-opus-4-8`; Sonnet 5.5 → `claude-sonnet-5`; Fable 5.2 → `claude-fable-5-1` / `claude-opus-5` / `claude-opus-4-8`; Fable 5.1 / 5 → `claude-opus-5` / `claude-opus-4-8`; Opus 5 → `claude-opus-4-8`. Haiku 5.5 has no fallback credit.
- **Must match:** `system`, `messages`, `tools`, `tool_choice`, `thinking`, `cache_control`, `output_config`, `mcp_servers`, `context_management`, `container`, and the betas (except `server-side-fallback` / `fallback-credit` betas and a few others). **Can change:** `model`, `max_tokens`, `stop_sequences`, `stream`, `metadata`, `service_tier`. `speed: "fast"` can be removed, not added; `fallbacks` must be removed. On some platforms and betas the retry can also change `output_config.effort` or drop `thinking`; see the official redemption page.
- To continue a partial response, leave out client `tool_use` blocks without a `tool_result` and earlier `fallback` blocks, and strip trailing whitespace from a final `text` block.
- Scope: the organization and workspace that received the refusal (caller identity on Amazon Bedrock and Google Cloud Google managed). A token from a message thread is single-use.
- After server tools have run, the token works only when the retry continues the response; a retry without it runs and bills the tools again.
- A request that enables `resumption` can't send a token, and its refusals return `null` token fields. Message Batches neither return nor redeem tokens.
- Beta header `fallback-credit-2026-07-01`; on Amazon Bedrock `bedrock-runtime` the listed models are Fable 5.2, Opus 5.6, and Sonnet 5.6. Check the official Availability tables.
- Adapted (not in the official docs): the Python examples import the types they use in annotations; without the imports the function definitions raise `NameError` on Python 3.13 and earlier.
- Source: https://platform.claude.com/docs/en/build-with-claude/fallback-credit, https://platform.claude.com/docs/en/build-with-claude/fallback-credit/redemption, https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/reference/fallback-models (retrieved 2026-12-23)

## Related

- [Refusals and fallback](./refusals-and-fallback.md)
- [Handling stop reasons](./handling-stop-reasons.md)
- [Resumable Messages](./resumable-messages.md)

Tool use・Agent Skills・MCP の詳細は anthropic-api-tools-mcp スキルを参照（server tools 実行後の refusal 挙動を含む）。
