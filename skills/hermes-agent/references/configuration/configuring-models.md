# Configuring Models

Hermes uses a main model slot (the agent's reasoning) and auxiliary model slots (side-jobs such as compression, vision, approval). Both are configured from the dashboard Models page, `/model`, `hermes model`, `config.yaml`, or a REST API.

## Signature / Usage

Main model written to `~/.hermes/config.yaml`:

```yaml
model:
  provider: openrouter
  default: anthropic/claude-opus-4.7
  base_url: ''        # cleared on provider switch
  api_mode: chat_completions
```

Auxiliary override (vision on gemini-flash):

```yaml
auxiliary:
  vision:
    provider: openrouter
    model: google/gemini-3.5-flash-lite
    base_url: ''
    api_key: ''
    timeout: 120
    extra_body: {}
    download_timeout: 30
```

Slash command and CLI:

```
/model gpt-5.4 --provider openrouter             # session-only
/model gpt-5.4 --provider openrouter --global    # also persists to config.yaml
/model claude-opus-4.6 --once                    # next turn only, then auto-restores
```

```bash
hermes model            # Interactive provider + model picker (the canonical way to switch defaults)
hermes setup --portal   # log in and set Nous as provider in one command
hermes portal info
```

**Persistent** reasoning effort is an opt-in mode for GPT-6.3 Astra (its extended-context option included), selected in the effort menu or with `/reasoning persistent` on a supported Codex subscription or direct OpenAI Responses route. Unlike **Max**, it lets Astra keep working on one task against a deadline (the Responses API allows up to 24 hours; the model can finish earlier, and Hermes iteration limits still apply). Long tasks can use more tokens. A fixed effort such as `/reasoning high` leaves the mode.

## Options / Props

Auxiliary task slots (one dashboard row per task; plugins can register more; each defaults to `provider: auto`, `model: ''` = use main model):

| Task | When to override |
|------|------------------|
| Title Gen | Pin a fast model, or `auxiliary.title_generation.prefer_fast_model: true` |
| Vision | Main model lacks vision (e.g. `google/gemini-3.5-flash-lite`, `gpt-4o-mini`) |
| Compression | Avoid burning reasoning tokens on summarization |
| Approval | `approval_mode: smart` — fast/cheap model decides auto-approval |
| Review | The `/review` reviewer subagent; `auto` uses the main model, pin a different (often stronger) model for reviews |
| MCP | MCP tool routing; usually `auto` |
| Voice Chat | Spoken voice-chat replies. Point it at a faster model than your main one; reasoning is off on voice turns by default (`""` inherits the session's thinking, which keeps Anthropic's cache shared with typed turns). GPT-Live, Grok and Gemini live voice never use this model, but their task delegations take its reasoning effort |
| Triage Specifier | `hermes kanban specify` |
| Kanban Decomposer | Splits a triage task into child tasks |
| Profile Describer | `hermes profile describe --auto` |
| Curator | Curator skill-usage review pass |

Per-provider request options (`providers.<name>`):

| Key | Description |
|-----|-------------|
| `extra_headers` | Extra HTTP headers on every request to that provider's base URL (OpenAI-compatible and `anthropic_messages` routes; not `bedrock_converse`) |
| `session_affinity_header` | Header NAME carrying Hermes' conversation id; off unless set |
| `discover_models` | `false` skips `/models` listing and uses only configured `models` (default `true`) |
| `capabilities.openai_native_compaction` | `true` only for trusted OpenAI-compatible endpoints; payload goes to the configured `base_url` |
| `models.<id>.prompt_caching` | Opt a model alias into (or `false` out of) prompt-cache markers |
| `models.<id>.answer_in_reasoning` | Treat `reasoning` field as the answer (provider-level via `capabilities:`) |

```yaml
providers:
  my-gateway:
    api: https://llm.internal.example.com/v1
    api_key: sk-...
    extra_headers:
      CF-Access-Client-Id: "xxxx.access"
      CF-Access-Client-Secret: "yyyy"
```

Task-specific fallback chain:

```yaml
auxiliary:
  title_generation:
    provider: auto
    model: ''
    fallback_chain:
      - provider: openrouter
        model: inclusionai/ring-2.6-1t:free
```

Mid-session switch confirmation:

```yaml
model:
  switch_context_confirm_tokens: 100000   # 0 disables
```

Nous Portal Claude wire:

```yaml
nous:
  anthropic_wire: chat     # default. "native" = the Anthropic Messages wire; "auto" = decide per session
```

Custom aliases:

```yaml
model_aliases:
  fav:
    model: claude-sonnet-4.6
    provider: anthropic
  theta:
    model: theta-1
    provider: custom
    base_url: "https://theta.example.com/v1"
    key_env: THETA_API_KEY        # or: api_key: "${THETA_API_KEY}"
```

```bash
hermes config set model.aliases.fav anthropic/claude-opus-4.6
```

REST API (dashboard; header `X-Hermes-Session-Token`):

```bash
curl -H "X-Hermes-Session-Token: $TOKEN" http://localhost:PORT/api/model/options
curl -H "X-Hermes-Session-Token: $TOKEN" http://localhost:PORT/api/model/auxiliary
curl -X POST -H "Content-Type: application/json" -H "X-Hermes-Session-Token: $TOKEN" \
  -d '{"scope":"main","provider":"openrouter","model":"anthropic/claude-opus-4.7"}' \
  http://localhost:PORT/api/model/set
```

## Notes

- Dashboard changes apply to new sessions only; use `/model` in an open chat to hot-swap. CLI: next `hermes chat`. Gateway: next new session (`hermes gateway restart` to force).
- A fresh install has `model: ""`; `hermes setup` / `hermes model` upgrades it to a mapping with `provider`, `default`, `base_url`, `api_mode`.
- `auto` for an auxiliary task tries the main model, then `auxiliary.<task>.fallback_chain`, then top-level `fallback_providers` / `fallback_model`. It never falls through to a provider you did not configure; the task is skipped with a warning.
- An auxiliary task assigned to a real provider that is not authenticated does not switch to another provider on its own: it tries that task's `fallback_chain` if you configured one, otherwise the task fails with an error such as `Provider 'minimax' is set in config.yaml but no API key was found`. Add the credential, declare a `fallback_chain`, or pick a different provider.
- Mid-session model switches reset the prompt cache (the next message re-reads the whole conversation at full input price). Confirmation is requested when the session exceeds `model.switch_context_confirm_tokens`.
- An explicit `/model` switch also rewrites the `Model:` (and `Provider:`) line inside the system prompt; the first request after the switch misses the cached prefix once, and everything after the system prompt stays byte-identical. Automatic fallbacks rewrite the same line only in memory, so the stored session keeps the primary's labels and a restored primary replays a byte-identical prompt.
- The dashboard auxiliary list no longer shows Web Extract and Skills Hub rows in v0.23.1; tasks the dashboard doesn't list remain configurable in `config.yaml` (see the Configuration page, Auxiliary Models).
- `--once` breaks the prompt-cache prefix twice (out and back); may cost more in long cached sessions.
- `-contributor` models (vendor may train on prompts): non-interactive startups (Kanban workers, cron) fail closed unless `hermes config set security.allow_data_training_tiers_noninteractive true`; revoke with `hermes config unset ...`.
- Subscription speed: `agent.service_tier` is `normal`, `fast` or `ultrafast`. For a time limit instead of an always-on preference, `/fast auto` applies to the first `agent.fast_auto_seconds` seconds of each turn, and `/fast cold` to that window only when there is no prior conversation; new requests after the window use standard speed. A `-900k` choice (for example `GPT-6.2 Sol-900k`) is offered for every model whose Codex catalog publishes a larger `max_context_window` than `context_window` (no Hermes update needed; without a readable catalog it falls back to the known GPT-6.2 / GPT-6.1 / GPT-6 / GPT-5.6 list). CLI, TUI and messaging `/model` list it as its own row; Desktop shows a **900K context** switch in Options. It is a local context choice; the `-900k` suffix is removed from the model ID sent to OpenAI.
- `hermes model` also writes `agent.reasoning_effort` (and `auxiliary.<task>.reasoning_effort` / `delegation.reasoning_effort`).
- Legacy top-level `custom_providers:` (with `base_url`) is auto-migrated to the `providers:` dict on `hermes update` (config v12).
- `model_aliases:` entries take precedence over `model.aliases:`; user aliases shadow built-in short names. If an alias sets neither `api_key` nor `key_env`, the key resolves from the alias host, never from the previously active provider.
- The REST session token rotates on every server restart unless you provision it: start the dashboard with `HERMES_DASHBOARD_SESSION_TOKEN=<token>` (or `file:<path>`) to script against it with a known token. No dashboard page carries it (v1.0.2; earlier versions injected it into the dashboard HTML).
- v1.0.3: the Voice Chat slot row changed: reasoning is off on voice turns by default (v1.0.2: unset model and effort followed the live session), and GPT-Live, Grok and Gemini live voice never use this model but their task delegations take its reasoning effort.
- Source: https://hermesagent.com/docs/user-guide/configuring-models (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24)

### Migration (v0.22 -> v0.23)

- Migration (v0.22 -> v0.23): the dashboard auxiliary table drops the Web Extract and Skills Hub rows and adds Review and Voice Chat; the "11 task slots" count is replaced by "one row per auxiliary task". The v0.23.1 page does not state that the underlying `web_extract` / skills-search slots were removed.

## Related

- [Configuration](./configuration.md)
