# Context Compression & Caching

Hermes uses a dual compression system (gateway session hygiene + agent `ContextCompressor`) and Anthropic prompt caching to manage the context window across long conversations.

## Signature / Usage

Source files: `agent/context_engine.py` (ABC), `agent/context_compressor.py` (default engine), `agent/prompt_caching.py`, `gateway/run_turn_hygiene.py` (session hygiene), `agent/compression_facade.py`.

```yaml
compression:
  enabled: true              # Enable/disable compression (default: true)
  threshold: 0.50            # Fraction of context window (default: 0.50 = 50%)
  target_ratio: 0.20         # How much of threshold to keep as tail (default: 0.20)
  tail_mode: lean            # Tail retention policy: lean | legacy (default: lean)
  protect_last_n: 20         # Minimum protected tail messages (default: 20)
  min_tail_user_messages: 1  # Real user messages guaranteed in the tail (default: 1)
  in_place: true             # Compact on the same session id, no rotation (default: true)
  prepare_ahead: true        # Prepare the next summary in the background (default: true)

# Summarization model/provider configured under auxiliary:
auxiliary:
  compression:
    model: null              # Override model for summaries (default: auto-detect)
    provider: auto           # Provider: "auto", "openrouter", "nous", "main", etc.
    base_url: null           # Custom OpenAI-compatible endpoint
```

Pluggable engine selection:

```yaml
context:
  engine: "compressor"    # default — built-in lossy summarization
  engine: "lcm"           # example — plugin providing lossless context
```

Prompt caching TTL:

```yaml
# config.yaml — TTL is configurable: "auto" (default), "5m", or "1h"
prompt_caching:
  cache_ttl: "auto"
```

## Options / Props

| Parameter | Default | Description |
|-----------|---------|-------------|
| `threshold` | `0.50` | Compression triggers when prompt tokens >= `threshold x context_length` (floored at 0.75 below 512K windows) |
| `threshold_tokens` | `null` | Optional absolute cap on the trigger; fires at the lower of ratio trigger and this count |
| `model_thresholds` | `{}` | Per-model overrides; substring match against model name, longest key wins; `"<provider>:<substring>"` keys are provider-scoped |
| `target_ratio` | `0.20` | Tail token budget = `threshold_tokens x target_ratio` (legacy mode only) |
| `tail_mode` | `lean` | `legacy` keeps a `target_ratio`-sized verbatim tail; `lean` keeps a clamped tail of 2.5% of the window (10K floor, 25K cap) and carries continuity in the summary |
| `protect_last_n` | `20` | Minimum number of recent messages always preserved |
| `min_tail_user_messages` | `1` | Minimum REAL user messages kept in the uncompressed tail |
| `protect_first_n` | `3` | (hardcoded) System prompt + first exchange always preserved |
| `idle_compact_after_seconds` | `0` | Opt-in: compact up front when a session resumes after this many idle seconds (measured from the newest transcript row before the turn); the gateway also runs it in the background from its cache-edge scan (every 30 s) on every route; per channel via `channel_overrides.<id>.idle_compact_after_seconds` |
| `codex_gpt55_autoraise` | `true` | Raise trigger to 85% for gpt-5.4/5.5/5.6 and gpt-6 Astra on the ChatGPT Codex OAuth route |
| `codex_gpt55_autoraise_notice` | `true` | Show the one-time autoraise notice |
| `codex_app_server_auto` | `native` | `native`, `hermes`, `off`: thread-compaction mode for Codex app-server sessions |
| `codex_responses_native` | `auto` | `auto`, `true`, `false`: request server-side compaction automatically on official Codex OAuth; `true` also enables other eligible Responses routes (direct OpenAI API: gpt-5.6 family only), `false` disables it. Local compression remains the fallback |
| `codex_responses_compact_threshold` | `null` | Server compaction trigger; read only when native compaction is active |
| `in_place` | `true` | Compact on the same session id (soft-archive old rows, `active=0, compacted=1`); `false` restores rotating sessions linked by `parent_session_id` |
| `prepare_ahead` | `true` | Near the trigger, write the next summary in the background and splice it at the next automatic compaction or plain `/compress` when it still covers the same messages |

## Notes

- v1.1.1: when no completed candidate fits but a still-running pass would, the turn loop now skips compaction if the next request still fits the window with its output cap (the cap the last request with the same model and settings was built with, or a higher one from a plugin); it is checked once more before sending. Otherwise compaction waits for the pass.
- Source: https://hermesagent.com/docs/developer-guide/context-compression-and-caching (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24; v1.0.8 -> v1.1.1 differences applied 2026-12-26)
- Prepared compaction (`compression.prepare_ahead`, on by default; read at agent construction so it applies to the next session or gateway agent rebuild; `agent/prepared_compaction.py`): when the last provider-reported prompt count is within 12% below the trigger (`threshold_tokens`), the turn loop starts one background pass (before a tool batch or at turn end; turn-end passes are skipped for cron runs, delegated children and one-shot sessions `hermes chat -q` / `-z`) that plans the same window as `compress()` and calls the same `_generate_summary` on copies, leaving the live transcript, system prompt and prompt cache untouched. One pass per compaction. At the next automatic threshold compaction, or a plain manual `/compress` (no focus topic, no `here [N]`), the summary is spliced when it still covers the same messages (same session, unchanged head boundary, same message structure: role, tool call ids/names, tool result ids, vouched by durable `message_uid`; a message without uid on one side is compared by text); a dropped/inserted message or a rewind/branch into the window is a miss and compaction summarizes inline. Everything after the candidate boundary is kept as tail. If a pass is still running and would fit, compaction waits for it (ends at the host's deadline, cancellation or session-boundary discard). `/compress <focus>`, `/compress here [N]`, provider-overflow recovery and compactions where a memory provider contributes summary context run inline; plugin context engines, Codex app-server sessions, native Responses compaction and micro-compaction are not prepared. A completed summary survives its chat closing: when the agent is released, the session ends, the user switches chats or the compressor is rebound, the summary, its window and message fingerprints are saved on the session row (`model_config` key `_prepared_compaction_summary`) and loaded once by the next agent of that session; a transcript that no longer matches refuses it, and `/new` / `/reset` drop it. A summary no smaller than the window it would replace never splices. The messaging gateway hands the cached live agent's prepared state to its throwaway compaction agent. Metric: `hermes.prepared_compaction.count`.
- Canonical `/compress` uses the session's frozen `compression.in_place` and `min_tail_user_messages`; in-place soft-archives the current physical transcript, rotating publishes a successor; both keep the logical admission owner and issued input IDs and commit transcript, generation, revision and retry receipt together. Safe-mode sessions use code defaults rather than agent compression settings.
- Lean-mode tail selection budget is also capped at half of a compression trigger above the 2K minimum summary budget (a `threshold_tokens` of 12K on a 1M window would otherwise keep a 25K tail and every pass would refuse as "would grow").
- Loaded skills across a compaction: every `skill_view` result a pass stubs or summarizes away carries `[SKILL_PRUNED: content lost in compression; reload with skill_view(name='…')]`, the summary lists them under `## Pruned Skills`, and whenever a marker survives the handoff summary ends with a `## Skill Safety Rule` telling the model to reload before relying on the skill. Skills loaded inline by `/skill-name`, bundles, stacked invocations and gateway channel auto-load get the same marker (the summary quotes the typed `/skill-name do X`); skills preloaded with `-s` or `skills.auto_load` live in the system prompt and are never compacted.
- Codex OAuth autoraise note: the same slug exposes 1.05M on OpenAI's direct API and OpenRouter, and smaller windows through some resellers (the v0.22 page cited 400K on GitHub Copilot). Native Responses compaction routes: see the v1.0.3 note below.
- Two layers: gateway session hygiene (fixed 85% of context, pre-agent safety net, only when `len(history) >= 4`) and agent `ContextCompressor` (50% default, in-loop with real token counts). Hygiene is higher on purpose: 50% caused premature compression on every turn.
- Token accounting uses a usage anchor (`agent/usage_anchor.py`): provider's last prompt/completion tokens plus a rough estimate of only newly appended messages. Not an exact-count-only policy; several local-estimate fallbacks remain.
- Failure cooldown after a failed or stalled summary escalates 60s -> 300s -> 900s (persisted in `state.db`). Manual `/compress` clears it; provider-proven context overflow ignores it for one bounded attempt.
- Every compression attempt logs one content-free INFO line, `context compression attempt telemetry: {...}` (`trigger_source`, `route`, `commit_status`, `method`, token counts).
- Algorithm (`ContextCompressor.compress()`): Phase 1 prune old tool results (>200 chars, replaced with `[Old tool output cleared to save context space]`); Phase 2 determine boundaries (head protected, middle summarized, token-budget tail; tool_call/tool_result groups kept intact); Phase 3 structured summary via auxiliary LLM (Goal / Constraints & Preferences / Progress / Key Decisions / Relevant Files / Next Steps / Critical Context); Phase 4 assemble and `_sanitize_tool_pairs()`. Re-compression updates the previous summary (`_previous_summary`).
- The summary model's context window must be at least as large as the main model's, otherwise the middle turns are dropped without a summary.
- Summary budget: `content_tokens x 0.20`, min 2,000, max `min(context_length x 0.05, 12,000)`.
- Prompt caching strategy `system_and_3`: breakpoints on the system prompt plus the last three non-system messages (Anthropic max 4). Marker: `{"type": "ephemeral"}` or `{"type": "ephemeral", "ttl": "1h"}`. Enabled automatically for Claude models on native Anthropic or OpenRouter.
- Model identity is part of the provider cache key: any mid-conversation model, fallback or credential change yields zero cache hits on the next request.
- v1.0.2: the `prompt_caching.cache_ttl` default is `auto` (the page said `5m` before); pin `5m` or `1h` to use one tier everywhere.
- `"auto"` TTL resolves once per session: `1h` for human-paced sources, `5m` for machine-paced sources (subagent, cron, oneshot, webhook, kanban, api, api_server, tool, batch, curator). Under `auto` a side agent (`/bg`, `/btw`, `/refine`) takes `5m`, and a background-review or `/btw` fork routed to a different model is clamped to `5m`.
- Prompt-cache lifecycle (`agent/prompt_cache_lifecycle/`, no config key): one `PromptCacheWarmer` per agent, driven by the shared clock `agent/prompt_cache_clock.py`. Before the cache expires it decides once: warm (replay the last request as a keep-alive, at most `WARM_BUDGET`=3 idle keep-alives per user message), else compact (cache-edge compaction, trigger `cache_expiry`), else expire and offload cold history. `human_paced` agents warm while idle; subagents, side agents and machine-paced sources do not. Nothing is sent after a compaction until the next user message. Clock rule per route: a request with `cache_control` markers follows the Anthropic spec (5m/1h); one without markers follows the spec its provider profile declares in `prompt_cache_spec` (for a runtime that places its own markers, such as Claude Code behind an external-process provider), and if that is the Anthropic spec only a reply's write split proves a tier, and a reply that names none leaves the window `unknown`; every other cached request follows the OpenAI spec (declared `30m`). A `process://<name>` route without a declared spec counts as a local host and is not cold-pruned on the clock.
- Every compaction path summarizes first and archives after: `_plan_compaction_window` is write-free and the originals of removed or shortened tool results are written byte-exact to `cache/pruned/` only once a summary exists (an aborted summary writes no archive).
- Opaque provider blobs are never priced by their bytes. Replayed reasoning is priced at the reasoning-token count the provider reported for the turn (`display_metadata.reasoning_tokens` on each assistant row) in every local estimate (preflight trigger, tail-budget walk, gateway hygiene); compaction checkpoints still contribute 0, and rows saved before the count existed fall back to a per-provider estimate from the ciphertext length.
- ChatGPT Codex backend: the advertised 272K window stays the default for the base slugs (500K for GPT-6.1 Sol/Terra and GPT-6.2 Sol); the large (~911K) window is opted into with an explicit `-900k` variant in `/model` (e.g. `gpt-6.2-sol-900k`). The account catalog decides which models get one (`agent/model_metadata.py::codex_extended_window`); without a readable catalog a known list applies.
- Intermediate context-pressure warnings were removed because they made models give up prematurely.
- Bedrock context-window cache (`context_length_cache.yaml`): explicit overrides win, provider-confirmed limits persist, failed probes cool down 5 minutes.
- v1.0.3: `compression.codex_responses_native` defaults to `auto` (v1.0.2 said `false`, opt-in). On official Codex subscription OAuth (provider `openai-codex` plus the official `https://chatgpt.com/backend-api/codex` endpoint; a proxy cannot opt in) Hermes requests server-side compaction for every model, including `-900k` picker aliases; on the direct OpenAI API it needs `true` and only the gpt-5.6 family is eligible (gpt-5.1/5.2 have returned HTTP 500 or stalled). Existing `true` / `false` values are preserved; older installers wrote `false` without a choice, so run `hermes config set compression.codex_responses_native auto` in the active profile on the gateway host to use the new default. Requesting compaction does not guarantee a checkpoint (local compression still fires at the local threshold); an explicit server rejection disables native compaction for that route and retries once without the field.
- v1.0.3: `compression.prepare_ahead` defaults to `true` (v1.0.2 said `false`, opt-in), and a plain manual `/compress` can splice a prepared summary.

### v1.0.8 additions

- Rapid-refill pause: after three consecutive compactions that leave less than 10% of the threshold free (judged by the provider's real prompt count) and are back over it within three calls, automatic compaction pauses and Hermes warns once, suggesting `/compress <topic>` or `/new`. Only elective passes pause: provider-proven overflow recovery and manual `/compress` still run. A refill caused by one large new input (a single step of at least 25% of the threshold) neither counts toward the pause nor resets it; any compaction that frees real headroom lifts it. The state is in memory, so a rebuilt agent starts unpaused (`agent/context_compressor_refill.py`).

## Related

- [Agent Loop](./agent-loop.md)
- [Prompt Assembly](./prompt-assembly.md)
- [Micro-compaction](./micro-compaction.md)
- [Session Storage](./session-storage.md)
