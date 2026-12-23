<!-- source: https://platform.claude.com/docs/en/build-with-claude/fast-mode / last verified: 2026-12-23 -->

# Fast mode

Up to 2.5x higher output tokens per second from supported Claude models (Fable 5.2, Mythos 5.2, Opus 5.5; Opus 5.6 on Claude Models on Google Cloud only; Opus 5 is in research preview), at premium pricing. Same model weights/behavior — a faster inference configuration, not a different model.

## Signature / Usage

```python
response = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=1024,
    speed="fast",
    messages=[{"role": "user", "content": "Hello"}],
)
print(response.usage.speed)  # "fast" or "standard"
```

Set `speed: "fast"` on the Messages API request (Managed Agents: set `speed` on the agent's model object, e.g. `{"id": "claude-opus-5-5", "speed": "fast"}`). Only Claude Opus 5 (research preview) also needs `anthropic-beta: fast-mode-2026-02-01` and access via account manager or waitlist; the other supported models need neither the header nor an access request.

## Options / Props

| Model | Fast mode support |
|---|---|
| Claude Fable 5.2 / Claude Mythos 5.2 | Available on the Claude API and Claude Models on Google Cloud (Anthropic managed / Google managed); Microsoft Foundry via `-fast` model IDs |
| Claude Opus 5.6 (`claude-opus-5-6`) | Claude Models on Google Cloud only: Anthropic managed (incl. Managed Agents) and Google managed (Messages API only). Not listed for the Claude API |
| Claude Opus 5.5 (`claude-opus-5-5`) | Available on the Claude API (incl. Managed Agents) and Claude Models on Google Cloud (Anthropic managed); Microsoft Foundry (hosted on Azure) via `-fast` model IDs |
| Claude Opus 5 | Research preview on the Claude API (incl. Managed Agents); beta header required |
| Claude Opus 4.8 | Removed on 2026-11-30 — `speed: "fast"` now returns an error (the model itself stays available; drop `speed`) |
| Claude Opus 4.7 | Not available — `speed: "fast"` returns an error |
| Claude Opus 4.6 | Not supported — with the beta header the request runs at standard speed with `usage.speed: "standard"`; on Claude Models on Google Cloud (Anthropic managed) it returns `400` |

| Field | Description |
|---|---|
| `speed` | `"fast"` or omit for standard |
| `usage.speed` | Response field reporting which speed actually ran (`"fast"`/`"standard"`) |

Pricing (per MTok input / output): Fable 5.2 and Mythos 5.2 = $16 / $80; Opus 5.6 and Opus 5.5 = $8 / $40; Opus 5 = $10 / $50. Stacks with prompt-caching and data-residency multipliers. On Claude Models on Google Cloud (Google managed), Google Cloud sets fast mode prices.

Rate-limit headers: `anthropic-fast-input-tokens-limit/remaining/reset`, `anthropic-fast-output-tokens-limit/remaining/reset` — separate pool from standard limits; exceeding returns 429 with `retry-after`. Fast mode also has its own ramp limits (429 after a sharp usage increase even under the limit). Claude Opus 5.6 and Opus 5.5 share one fast mode rate limit on platforms where both have fast mode. On Google Cloud (Google managed), Google Cloud manages rate limits.

## Notes

- Benefits target output tokens/sec (OTPS), not time-to-first-token (TTFT); gains are most visible with streaming.
- Models that do not need an access request have a default fast mode rate limit in the Start, Build, and Scale usage tiers (Evaluation-tier organizations can use it once they move up).
- On Microsoft Foundry the deployment sets the speed (model IDs ending in `-fast`); send requests to a deployment of the fast mode model and leave out `speed`.
- Not available with the Batch API or with a Priority Tier commitment. Eligible for zero data retention (excluding Covered Models) and HIPAA readiness; applicable endpoint is `/v1/messages` with `speed: "fast"`.
- SDKs auto-retry fast mode 429s up to two times by default, waiting the `retry-after` delay. To fall back to standard speed instead of waiting, set `max_retries: 0` on the fast request, catch the rate-limit error, and resend without `speed: "fast"` (the official page has a full per-SDK fallback example; `max_retries: 0` also disables retries of 5xx errors, so resend those yourself).
- Switching speed (fast ↔ standard) invalidates the prompt cache — different speeds don't share cached prefixes.
- Opus 4.8 fast mode removal (2026-11-30): in Managed Agents, update each agent that set `speed: "fast"` on Opus 4.8 by sending a `model` object without `speed`. If fast mode requests can fall back to Opus 4.8, see `refusals-and-fallback/reference/fast-mode` (fallback with fast mode).
- Source: https://platform.claude.com/docs/en/build-with-claude/fast-mode, https://platform.claude.com/docs/en/release-notes/overview (retrieved 2026-12-23)

## Related

- [Effort](../thinking/effort.md)
- [Streaming](./streaming.md)
- [Task budgets](./task-budgets.md)
