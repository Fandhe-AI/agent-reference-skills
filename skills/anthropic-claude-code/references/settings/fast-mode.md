<!-- source: https://code.claude.com/docs/en/fast-mode.md / last verified: 2026-12-23 -->

# Speed up responses with fast mode

A high-speed configuration for supported models, up to 2.5x faster at a higher cost per token. Fast mode for Claude Fable 5.2 and Claude Opus 5.5 is available; fast mode for Claude Opus 5 is in research preview. Toggle with `/fast` for interactive work (rapid iteration, live debugging); toggle off when cost matters more than latency. Fast mode is not a different model. On the Anthropic API it is supported on Fable 5.2, Opus 5.5, and Opus 5, and isn't generally available for Opus 5.6 (not Sonnet or Haiku). Fast mode for Opus 4.8 was deprecated on October 30, 2026, and removed on November 30, 2026: if Opus 4.8 is still your model with fast mode on, the API rejects requests, so switch with `/model claude-opus-5-5` (Claude Code v2.1.280 or later) or run `/fast off`. Fast mode for Opus 4.7 was deprecated June 25, 2026 and removed July 24, 2026.

## Signature / Usage

Require per-session opt-in: with this in any settings file, every session starts with fast mode off, and users enable it with `/fast` (this does not turn fast mode on):

```json
{
  "fastModePerSessionOptIn": true
}
```

Non-interactive example (one prompt on Opus 5.5 in fast mode):

```bash
claude -p "Summarize this project" --model claude-opus-5-5 --settings '{"fastMode": true}'
```

Toggle with `/fast` (Space toggles, Enter confirms), the VS Code **Toggle fast mode** command, or `"fastMode": true` in user settings. Enabling it with `/fast` on the Anthropic API switches you from most models without fast mode to Opus 5.5 by default, shows "Fast mode ON", and adds a `↯` icon. Turning it off keeps the current model. `/fast` can be run while Claude is working; the change applies from the next turn.

## Options / Props

| Setting | Description |
| --- | --- |
| `fastMode` (settings) | Persists on/off across sessions when toggled in an interactive session (on Fable 5.2 only after you turn it on while using Fable 5.2) |
| `fastModePerSessionOptIn` | `true` starts every session with fast mode off; users enable it with `/fast`. When managed settings set it, `/fast on` works only in an interactive terminal session |
| `CLAUDE_CODE_DISABLE_FAST_MODE=1` | Disable fast mode entirely |

Pricing (per MTok, flat across the full 1M context window):

| Model | Input (MTok) | Output (MTok) |
| --- | --- | --- |
| Fable 5.2 | $16 | $80 |
| Opus 5.6 on Claude Models on Google Cloud (Anthropic managed) | $8 | $40 |
| Opus 5.5 | $8 | $40 |
| Opus 5 | $10 | $50 |

## Notes

### Opus 5.6 on the Anthropic API

With fast mode on, Claude Code uses Opus 5.5 where it can: new terminal, VS Code, and Agent SDK sessions start on Opus 5.5 at fast mode pricing until you select Opus 5.6 (when your default model or saved `opus` alias would start you on 5.6). If you select Opus 5.6 it runs at standard speed even though `/fast` shows **ON** (return with `/model claude-opus-5-5`), and background sessions don't switch to 5.5. After a flagged request moves the session from Opus 5.6 to a model with fast mode, later turns can be billed at fast mode pricing.

### Model switching

- Switching to most unsupported models (such as Opus 4.7) turns fast mode off; switching back to a supported Opus model turns it on again if your saved preference is on (with per-session opt-in, run `/fast`).
- Switching to Opus 4.8 on the Anthropic API keeps fast mode on and requests fail; run `/fast off` to use it at standard speed.
- Switching to Fable 5.2 turns fast mode off unless you turned it on while using Fable 5.2; that choice lasts across sessions on the Anthropic API unless per-session opt-in is set. `"fastMode": true` alone has no effect on Fable 5.2 until you run `/fast` there.

### Availability

- **Providers**: Anthropic Console API, subscription plans (usage credits), and Google Cloud. Not Amazon Bedrock, Microsoft Foundry, or Claude Platform on AWS.
- Subscription plans need usage credits turned on, and fast mode draws from usage credits even with remaining plan usage. Console organizations pay per token; the free Evaluation plan can't use it.
- Team / Enterprise: disabled by default; an Owner must enable it. Console admins enable it under **Capabilities > Claude Code**.
- Fast mode with Fable 5.2 or Opus 5.5 also depends on your organization's usage tier. Console organizations using Opus 5 need provisioned access; without it, requests hit the fast mode rate limit and fall back to standard speed.
- `/fast` is refused when managed settings set `fastMode: false`, or when `availableModels` excludes the model it would switch to ("is not in your organization's allowed models"); on an already allowed fast-capable model it enables fast mode without switching.
- **Cloud sessions**: supported on Anthropic-managed infrastructure or a self-hosted runner on the Anthropic API (v2.1.271+). `/fast on` lasts for that session only; claude.ai/code also has a model menu switch.
- **Non-interactive mode**: outside cloud sessions, start the session with fast mode in `--settings`; a toggle then affects that session only.

### Google Cloud's Agent Platform

- Opus 5.6 (v2.1.354+) and Fable 5.2 (v2.1.322+). In the Claude Desktop Code tab, Opus 5.6 runs at standard speed.
- The region must be `global`, `us`, or `eu`, set in your shell before start:

```bash
export VERTEX_REGION_CLAUDE_5_6_OPUS=global
export VERTEX_REGION_CLAUDE_FABLE_5_2=global
```

- Run `/fast` in each interactive session, or pass `--model` and fast mode in `--settings` in non-interactive mode. `"fastMode": true` in settings files has no effect. If Agent Platform refuses fast mode, Claude Code falls back to standard speed.

### Claude Models on Google Cloud (Anthropic managed)

- Opus 5.5 and later and Fable 5.2 (v2.1.352+; v2.1.354+ for Opus 5.6). Not available in the Claude Desktop Code tab.
- Run `/fast` in each interactive session (it switches to Opus 5.5 from a model without fast mode), or pass `--model` and fast mode in `--settings`. A saved `"fastMode": true` is ignored.

### Proxies and LLM gateways

The availability check goes directly to `api.anthropic.com` (ignoring `ANTHROPIC_BASE_URL`, but using a configured HTTP proxy). `CLAUDE_CODE_SKIP_FAST_MODE_NETWORK_ERRORS=1` treats a failed check as available (still honors an org-disabled response); `CLAUDE_CODE_SKIP_FAST_MODE_ORG_CHECK=1` skips the check, needed when a proxy answers it with its own page or when you authenticate with `ANTHROPIC_AUTH_TOKEN` alone. Both change only the client-side check.

### Cost, rate limits, and defaults

- The first time you enable fast mode in a conversation, the conversation so far is billed as a cache write at fast mode pricing, and part or all of it is billed again on later switches. Enable it at session start.
- Rate limits are separate from standard speed. On hitting them, Claude Code falls back to standard speed (the `↯` icon turns gray) and re-enables after the cooldown. Running out of usage credits retries at standard speed with no cooldown.
- Fast mode vs. effort level: fast mode keeps quality with lower latency at higher cost; lower effort means less thinking and potentially lower quality.
- Before v2.1.280, fast mode defaulted to Opus 5 (from v2.1.219), Opus 4.8 (v2.1.154 through v2.1.218), and Opus 4.7 (v2.1.142 through v2.1.153). Before v2.1.221, fast mode stayed on after a switch to Opus 4.7 and the API rejected requests.
- Source: https://code.claude.com/docs/en/fast-mode.md (retrieved 2026-12-23)

## Related

- [model-config.md](./model-config.md): effort levels and the Opus/Sonnet/Haiku alias family
- [env-vars.md](./env-vars.md): `CLAUDE_CODE_DISABLE_FAST_MODE`, `CLAUDE_CODE_SKIP_FAST_MODE_NETWORK_ERRORS`, `CLAUDE_CODE_SKIP_FAST_MODE_ORG_CHECK`
- [statusline.md](./statusline.md): the `fast_mode` JSON field exposed to a custom status line
