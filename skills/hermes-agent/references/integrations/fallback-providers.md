# Fallback Providers

Automatic failover to backup LLM providers when the primary model is unavailable. Three resilience layers: credential pools (same-provider key rotation, tried first), primary model fallback (different provider:model), and auxiliary task fallback (independent resolution for side tasks).

## Signature / Usage

```bash
hermes fallback          # interactive manager; subcommands: add, list (ls), remove (rm), clear
hermes fallback check            # static: resolve each entry and its credentials, no inference
hermes fallback check --live     # also send one minimal request per entry, in parallel
hermes fallback check --live --json
```

```yaml
fallback_providers:
  - provider: openrouter
    model: anthropic/claude-sonnet-5.5
```

Each entry requires both `provider` and `model`; entries missing either (and string entries such as `custom/my-model`) are ignored: Hermes logs one warning naming each ignored entry, and `hermes fallback list` / `hermes fallback check` list them by position with the missing key. Custom OpenAI-compatible endpoint entry:

```yaml
fallback_providers:
  - provider: custom
    model: my-local-model
    base_url: http://localhost:8000/v1
    key_env: MY_LOCAL_KEY            # env var name containing the API key
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `fallback_providers` | list | Top-level, current shape; tried in order. Written by `hermes fallback` |
| `fallback_model` | dict | Legacy single fallback; still honored, migrated on write. `fallback_providers` wins when both set |
| `fallback.min_switch_reset_seconds` | int, default `0` | A rate-limited primary whose declared reset is sooner than this many seconds is not swapped; retry backoff waits instead. `0` = always switch |
| `auxiliary.<task>.fallback_chain` | list | Per-task fallback policy. Entries need `provider`; `model`, `base_url`, `api_key`, `timeout` (seconds) optional |
| `delegation.fallback_providers` | list | Subagent fallback; `[]` disables |

Supported provider values (primary fallback): `ai-gateway`, `openrouter`, `nous`, `openai-codex`, `anthropic`, `zai`, `kimi-coding`, `kimi-coding-cn`, `minimax`, `minimax-cn`, `minimax-oauth`, `deepseek`, `nvidia`, `gmi`, `upstage` (alias `solar`), `stepfun`, `ollama-cloud`, `gemini` (also `google`, `google-gemini`, `google-ai-studio`), `xai` (alias `grok`), `xai-oauth` (alias `grok-oauth`), `bedrock`, `qwen-oauth`, `opencode-zen`, `opencode-go`, `commandcode` (Claude via `commandcode-anthropic`), `kilocode`, `router` (Ramp Router), `xiaomi`, `arcee`, `nebius-token-factory`, `alibaba`, `alibaba-coding-plan`, `tencent-tokenhub`, `tencent-tokenplan`, `azure-foundry`, `lmstudio`, `llamacpp`, `huggingface`, `custom`, `moa` (Mixture of Agents preset; runs the whole preset).

## Auxiliary tasks

| Task | Config key |
|------|-----------|
| Vision | `auxiliary.vision` |
| Compression | `auxiliary.compression` |
| MCP | `auxiliary.mcp` |
| Approval | `auxiliary.approval` |
| Title Generation | `auxiliary.title_generation` |
| Review | `auxiliary.review` |
| Triage Specifier | `auxiliary.triage_specifier` |

```yaml
auxiliary:
  vision:
    provider: glm   # per Hermes docs example; see Notes
    model: glm-4v-flash
    fallback_chain:
      - provider: openrouter
        model: google/gemini-3.8-flash
      - provider: nous
        model: anthropic/claude-sonnet-5.5
```

Auxiliary provider values: `auto` (default), `openrouter`, `nous`, `codex`, `main` (auxiliary only), `anthropic`, `llamacpp`. Setting `base_url` on a task bypasses provider resolution; `api_key` falls back to `OPENAI_API_KEY`, never `OPENROUTER_API_KEY`.

Auto chain with `provider: auto`: main provider + main model, then `auxiliary.<task>.fallback_chain`, then `fallback_providers` / `fallback_model`, then skip the task with a warning. Built-in discovery chains run only when no main provider is selected.

## Notes

- `hermes fallback check` reports whether each entry would work if the switch reached it, without starting an agent session. Each entry resolves exactly as the fallback switch resolves it and the chain is never walked. `--live` sends one short, non-retried completion per statically ready entry over that provider's own API; an empty or malformed answer, a `failed`/`cancelled` status or an error on the choice counts as a failure. Exit status is 1 when any entry is not ready (usable in cron and CI). `--json` prints `profile`, `live`, `ready`, `checked_at`, `dropped_entries` and one result per entry (`provider`, `model`, `base_url`, `api_mode`, `auth_source`, `configured`, `auth_ready`, `inference_ready`, `latency_ms`, `model_returned`, `error_class`, `error`, `ready`, `status`); `status` is `ready`, `ready (static)`, `config`, `auth`, `model_mismatch`, `live_response` or `live_<reason>` (`live_auth`, `live_timeout`, `live_rate_limit`, `live_model_not_found`, ...). Credentials are never printed. `hermes -p <profile> fallback check` checks another profile's chain.
- Every surface (CLI, TUI, Desktop, messaging platforms) shows a display-only notice when the switch happens, before the fallback model answers, e.g. `Model fallback: qwen4-max via alibaba could not respond (rate limit: HTTP 429: quota exceeded); using grok-5 via xai.` (provider error shortened, secrets masked); it is hidden when `display.suppress_warning_notifications` is on, never shown for background turns without a user message, and never enters the conversation the model reads.
- A custom `base_url` fallback entry uses its configured `api_key`; without one it falls back to `OPENAI_API_KEY` only for OpenAI hosts (`*.openai.com`, `*.openai.azure.com`) or the exact `OPENAI_BASE_URL` it is paired with, and never reuses `OPENROUTER_API_KEY`.
- Qwen Portal OAuth (`qwen-oauth`) is discontinued (existing `~/.qwen/oauth_creds.json` token only).
- Triggers: HTTP 429 and 500/502/503 after exhausting retries; 401/403 and 404 immediately; repeated invalid or empty responses.
- Fallback is turn-scoped: each new user message restores the primary; at most one activation per turn. It is reset-aware for long rate-limit resets (the primary is skipped until the reset passes).
- Fallback resets the prompt cache: the new provider:model has no cached prefix, so the next request re-reads full history at full input price.
- No environment variables exist for the primary chain; configure via `config.yaml` or `hermes fallback`.
- Explicit auxiliary provider: capacity errors (402, daily-quota 429, connection failure) walk primary aux provider, then `fallback_chain`, then main agent model, then warn and re-raise. Transient 429s with `Retry-After` do not trigger fallback. 401 walks only `fallback_chain`.
- Legacy migration: `compression.summary_model` / `summary_provider` / `summary_base_url` migrate to `auxiliary.compression.*` (config version 17). If no provider is available for compression, middle turns are dropped without a summary.
- Cron: unpinned jobs inherit the chain; a job with its own provider/model/base_url never falls back to it. Subagents inherit the parent chain unless pinned.
- A custom provider entry naming a `providers.<name>` block inherits its `transport` / `api_mode` unless the entry sets `api_mode` (alias `transport`).
- The upstream example uses `provider: glm`, which is not in the documented auxiliary provider values above; the main-provider ID for z.ai / GLM is `zai` (integrations/providers.md). Prefer a documented value (e.g. `openrouter` with its model ID), or set an explicit `base_url` + `api_key` for GLM.
- v1.0.8: Google AI Studio (`gemini`) is provided by the official `google` plugin, which new installs get by default; run `hermes plugins install google` if it is missing.
- Source: https://hermesagent.com/docs/user-guide/features/fallback-providers (pinned to v1.0.3, retrieved 2026-12-13; updated to v1.0.8, 2026-12-23)

### Migration (v0.22 -> v0.23)

- `auxiliary.skills_hub` (Skills Hub auxiliary task and its default-config / behavior-table rows) is removed from the v0.23.1 page; web extraction is no longer listed among the built-in text discovery chain tasks (now compression, title generation, etc.).
- `copilot` / `copilot-acp` are removed from the page's provider table and from the Providers page's fallback list (and from the "Supported provider values" list above); they moved to the `github-copilot` labs plugin (see Providers).

## Related

- [Credential Pools](./credential-pools.md)
- [Provider Routing](./provider-routing.md)
- [Providers](./providers.md)
