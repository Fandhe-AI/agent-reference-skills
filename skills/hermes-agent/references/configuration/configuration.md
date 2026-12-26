# Configuration

Hermes agent configuration reference. Settings are stored in `~/.hermes/` and can be managed via the `hermes config` commands. Recovery, display, tool and diagnostic defaults are in [Advanced Settings](../reference/advanced-settings.md).

## Directory Structure

```
~/.hermes/
  config.yaml      # Main settings (model, terminal, TTS, compression)
  .env             # API keys and secrets
  auth.json        # OAuth provider credentials
  SOUL.md          # Primary agent identity
  memories/        # Persistent memory files
  skills/          # Agent-created skills
  cron/            # Scheduled jobs
  sessions/        # Gateway sessions
  logs/            # Error and gateway logs
```

## Configuration Management Commands

```bash
hermes config           # View current configuration
hermes config edit      # Open config.yaml in editor
hermes config set KEY VAL  # Set a specific value
hermes config check     # Verify configuration after updates
hermes config migrate   # Add missing options with defaults
```

## Configuration Precedence

Highest to lowest priority:

1. CLI arguments (per-invocation overrides)
2. `~/.hermes/config.yaml` (primary non-secret settings)
3. `~/.hermes/.env` (secrets and fallback env vars)
4. Built-in defaults

## Environment Variable Substitution

Reference environment variables in `config.yaml` using `${VAR_NAME}` syntax:

```yaml
auxiliary:
  vision:
    api_key: ${GOOGLE_API_KEY}
    base_url: ${CUSTOM_VISION_URL}
delegation:
  api_key: ${DELEGATION_KEY}
```

- Multiple references work in single values: `url: "${HOST}:${PORT}"`
- Undefined variables remain verbatim as `${UNDEFINED_VAR}`
- Only `${VAR}` syntax is supported — bare `$VAR` is not expanded

## Local OpenAI-Compatible Servers (vLLM, Ollama, llama.cpp)

Point `model.base_url` at the server and set `model.provider` to **`custom`**:

```bash
hermes config set model.provider custom
hermes config set model.base_url http://<host>:8000/v1
hermes config set model.default <served-model-name>
```

`vllm`, `ollama`, and `llamacpp` are documented as aliases of `custom`, but `hermes doctor` in v0.18.x reports them as unknown providers (`model.provider 'vllm' is unknown`). Inference still works; the check does not recognize them. Use the canonical `custom` to keep `doctor` clean. LM Studio is first-class — use `provider: lmstudio`.

Local servers commonly need no API key. Leave `.env` empty rather than inventing a placeholder key.

## Quieting a Chat Bot

Gateway platforms stream by progressively editing the message, and each edit can fire a notification. To make a bot post exactly one finished answer:

```bash
hermes --profile <name> config set display.tool_progress off
hermes --profile <name> config set display.interim_assistant_messages false
hermes --profile <name> config set display.cleanup_progress true
hermes --profile <name> config set display.long_running_notifications false
hermes --profile <name> config set display.background_process_notifications error
hermes --profile <name> config set streaming.enabled false
```

Trade-off: the reply lands later, but the edit-per-token notification storm is gone. These are per-profile, so a chat bot can be quiet while the CLI profile keeps streaming.

Note that `hermes config set display.tool_progress off` stores the boolean `false` rather than the string `"off"`. That is handled — the loader maps `False` to `"off"` — so the setting takes effect as written.

## Terminal Backend Configuration

### Local (default)

No isolation. Commands run directly on the host machine. No additional configuration required.

```yaml
terminal:
  backend: local
```

### Docker

Containerized execution with security hardening.

```yaml
terminal:
  backend: docker
  docker_image: "nousresearch/hermes-sandbox:desktop"
  docker_mount_cwd_to_workspace: false  # Mount launch dir to /workspace
  docker_forward_env:                   # Env vars to forward into container
    - "GITHUB_TOKEN"
  docker_volumes:                       # Host directory mounts
    - "/home/user/projects:/workspace/projects"
    - "/home/user/data:/data:ro"        # :ro for read-only
  container_cpu: 1                      # CPU cores (0 = unlimited)
  container_memory: 5120               # MB (0 = unlimited)
  container_disk: 51200                # MB (requires overlay2 on XFS+pquota)
  container_persistent: true           # true = persist /workspace + /root, shared container; false = fresh container per session
  docker_persist_across_processes: true   # Reuse container across Hermes restarts
  docker_shared_container_key: ""         # Opt in trusted profiles to one container identity
  docker_orphan_reaper: true              # Sweep abandoned Exited containers at startup
  docker_network: true                    # false = --network=none
  docker_extra_args: []                   # Extra flags appended verbatim to `docker run`
```

Security hardening applied automatically: `--cap-drop ALL` with `DAC_OVERRIDE`, `CHOWN`, `FOWNER` re-added, plus `SETUID` / `SETGID` unless `docker_run_as_host_user` is in effect; `--security-opt no-new-privileges` unless `docker_snap_compat: true`; `--pids-limit 2048` (only when the pids cgroup controller is available); sized tmpfs mounts.

Container lifecycle (v0.22.x docs): Hermes starts one long-lived container shared across processes and sessions, found again by label (`hermes-agent`, `hermes-task-id`, `hermes-profile`, `hermes-environment`). Default cleanup on exit is a no-op. The container is torn down only with `docker_persist_across_processes: false`, by the idle reaper (`lifetime_seconds`, default 300, non-persist envs only), by the orphan reaper (Exited hermes-labeled containers older than `2 × lifetime_seconds`, profile-scoped; running containers never touched), or by direct user action. `docker_shared_container_key` lets trusted profiles share one container; the profile that creates it fixes its image and mounts. Every `terminal:` key has a `TERMINAL_<KEY_UPPERCASE>` env override (e.g. `TERMINAL_DOCKER_PERSIST_ACROSS_PROCESSES`, `TERMINAL_DOCKER_SHARED_CONTAINER_KEY`, `TERMINAL_DOCKER_ORPHAN_REAPER`); `HERMES_DOCKER_BINARY=podman` forces Podman. With `container_persistent: false` (one container per session) Hermes does not automatically mount uploaded files into the container.

### SSH

Remote execution via SSH.

```yaml
terminal:
  backend: ssh
  persistent_shell: true           # Carry exported env vars between commands (default: true)
```

Required environment variables:

```
TERMINAL_SSH_HOST=my-server.example.com
TERMINAL_SSH_USER=ubuntu
```

Optional:

```
TERMINAL_SSH_PORT=22                    # SSH port (default: 22)
TERMINAL_SSH_KEY=/path/to/private/key  # SSH private key path
TERMINAL_SSH_PERSISTENT=true            # Override persistent shell for SSH
```

Uses ControlMaster for connection reuse with 5-minute idle keepalive. Connects with `BatchMode=yes` and `StrictHostKeyChecking=accept-new`.

- File sync: by default (`terminal.ssh_sync_files: true`) Hermes uploads files such as skills to the SSH host and copies changes back at cleanup. `terminal.ssh_sync_files: false` stops automatic transfers in both directions.
- Env passthrough: by default (`terminal.ssh_passthrough_env: true`) variables a skill declares in `required_environment_variables`, or listed under `terminal.env_passthrough`, are forwarded with OpenSSH `SendEnv`. The remote `sshd` needs a matching `AcceptEnv`, otherwise it silently drops them; Hermes provider credentials are never forwarded even if listed. `terminal.ssh_passthrough_env: false` disables forwarding independently of file sync.

### Modal

Cloud sandbox execution.

```yaml
terminal:
  backend: modal
  modal_image: "nousresearch/hermes-sandbox:desktop"
  container_cpu: 1
  container_memory: 5120   # MB
  container_disk: 51200    # MB
  container_persistent: true  # Snapshot/restore filesystem
```

Required: `MODAL_TOKEN_ID` + `MODAL_TOKEN_SECRET`, or `~/.modal.toml`. When `container_persistent` is enabled, the sandbox filesystem is snapshotted on cleanup and restored on next session. Snapshots tracked in `~/.hermes/modal_snapshots.json`.

### Daytona

Managed workspace execution.

```yaml
terminal:
  backend: daytona
  daytona_image: "nousresearch/hermes-sandbox:desktop"
  container_cpu: 1
  container_memory: 5120   # MB, converted to GiB
  container_disk: 10240    # MB, max 10 GiB enforced
  container_persistent: true  # Stop/resume instead of delete
```

Required: `DAYTONA_API_KEY`. Sandboxes follow naming pattern `hermes-{task_id}`. Disk requests above 10 GiB are capped with a warning.

### Singularity / Apptainer

HPC-friendly containerization. In v0.23.1 it is the official `singularity` plugin (formerly built into core; `hermes update` installs it for profiles that already use it):

```bash
hermes plugins install singularity
```

```yaml
terminal:
  backend: singularity
  singularity_image: "docker://nousresearch/hermes-sandbox:desktop"
  container_cpu: 1
  container_memory: 5120   # MB
  container_persistent: true  # Writable overlay persists
```

Required: the `singularity` plugin and an `apptainer` or `singularity` binary in `$PATH`.

Scratch directory resolution order (v0.23.1):
1. `TERMINAL_SCRATCH_DIR`
2. `/scratch/$USER/hermes-agent` when `/scratch` is writable (HPC convention)
3. `TERMINAL_SANDBOX_DIR/singularity` (default `~/.hermes/sandboxes/singularity`)

Full namespace isolation with `--containall --no-home`.

### Sprites (plugin)

A [Sprite](https://fly.io/sprites) is a stateful cloud sandbox on Fly.io with checkpoint and restore, provided by the `sprites` plugin (NousResearch/hermes-plugin-sprites):

```bash
hermes plugins install NousResearch/hermes-plugin-sprites --enable
hermes config set terminal.backend sprites
```

```yaml
terminal:
  backend: sprites
  container_persistent: true       # Keep the Sprite between sessions (default)
```

Required: `SPRITES_TOKEN` in `~/.hermes/.env` (created in the organization's Sprites settings in the Fly.io dashboard; `sprite login` alone gives Hermes no token). A persistent Sprite is resumed by name (`hermes-{task_id}` on the default profile, `hermes-{profile}-{task_id}-{digest}` on named profiles); with `container_persistent: false` each run gets a uniquely named Sprite deleted on cleanup. Optional settings under `plugins.entries.sprites.settings`: `name_prefix`, `scope` (`session` or `instance`), `image`, `max_cpus`, `max_ram_gb`, `max_disk_gb`; an invalid value stops the backend from starting and `hermes doctor` names it. Gateway and WebUI sessions each get their own Sprite, `delegate_task` subagents share their parent's, and CLI / cron share the profile's default Sprite. Nothing is synced back to the host.

## Persistent Shell

```yaml
terminal:
  persistent_shell: true           # Carry exported env vars between commands (default: true)
```

Every command on the local and SSH backends runs in a fresh `bash` process. The working directory always carries over; exported env vars carry over while the setting is on (the default for both backends). Plain shell variables, and functions or aliases defined mid-session, do not carry over.

| Backend | Variable | Default |
|---------|----------|---------|
| SSH | `TERMINAL_SSH_PERSISTENT`, else `terminal.persistent_shell` (`TERMINAL_PERSISTENT_SHELL`) | `true` |
| Local | `TERMINAL_LOCAL_PERSISTENT` | `true` |

Docker, Modal, Daytona, Vercel Sandbox and plugin backends ignore these settings.

## Memory Configuration

```yaml
memory:
  memory_enabled: true        # Toggle memory persistence
  user_profile_enabled: true
  memory_char_limit: 2200     # ~800 tokens
  user_char_limit: 1375       # ~500 tokens
```

Persistent memory stored in `~/.hermes/memories/` (`MEMORY.md`, `USER.md`).

## File Read Safety

```yaml
file_read_max_chars: 100000  # default, ~25-35K tokens
```

Controls maximum characters returned per file read operation. Prevents large files (minified JS, data dumps) from flooding the context window. Agent deduplicates reads; counter resets on context compression.

## Git Worktree Isolation

```yaml
worktree: true   # Always create a worktree (same as hermes -w flag)
```

Each session creates a fresh worktree under `.worktrees/` with an isolated branch. Add a `.worktreeinclude` file in the repo root to list gitignored files that should be copied into each worktree.

```yaml
worktree_min_free_gb: 2   # Default; 0 turns the check off
```

Hermes refuses to create a new worktree when the disk is nearly full: the disk holding `.worktrees/` must keep `worktree_min_free_gb` free plus twice the size of the checkout. Free space with `hermes worktree prune --emergency`, lower or turn off the margin, or go ahead once (see [Git Worktrees](../user-guide/git-worktrees.md)).

## Context Compression

Adapted (not in the official docs): a subset of the official block; the omitted keys are not shown.

```yaml
compression:
  enabled: true                                     # Toggle compression on/off
  threshold: 0.50                                   # Compress at this % of context limit
  target_ratio: 0.20                                # Fraction of threshold to preserve as recent tail
  protect_last_n: 20                                # Min recent messages to keep uncompressed
  prepare_ahead: true                               # Prepare the next summary in the background — see below
  context_timeout_seconds: 120                      # Inactivity budget for in-agent compress_context (loop /compress / preflight) — see below
  context_hard_ceiling_seconds: 0                   # Opt-in outer limit on that wait that prompt reading cannot extend (0 = off) — see below

# The summarization model/provider is configured under auxiliary:
auxiliary:
  compression:
    model: ""                                       # Empty = use main chat model. Override with e.g. "google/gemini-3-flash-preview" for cheaper/faster compression.
    provider: "auto"                                # Provider: "auto", "openrouter", "nous", "codex", "main", etc.
    base_url: null                                  # Custom OpenAI-compatible endpoint (overrides provider)
```

`compression.context_total_ceiling_seconds` (default `600`) caps the pre-commit wait even while tokens stream, but time a llama.cpp server spends reading the prompt does not count toward it. `compression.context_hard_ceiling_seconds` (default `0`, off) is an outer limit that prompt-reading progress cannot push back: it counts from the moment compaction is requested (lease wait and request preparation included) and the summary-model fallback retry shares it. When it expires, compaction stops once, a late summary is not committed and the conversation keeps its previous transcript, so the next turn or `/compress` can try again. Time the machine sleeps during a call to a local server does not count. The deterministic fallback summary (no model call) is not bounded by it, and gateway session hygiene keeps its own `hygiene_*` limits.

Older configs with `compression.summary_model`, `summary_provider` and `summary_base_url` are migrated to `auxiliary.compression.*` on first load (config version 17).

`prepare_ahead` (v1.0.3: default `true`; v1.0.2 default `false`; set `false` to write every summary when compaction runs) writes the next compaction summary in the background once the session is close to the trigger; if the summarized messages still match when compaction fires, or when you type a plain `/compress`, the prepared summary is used (compaction waits for one still being written). A prepared summary that would not make the conversation smaller is skipped. A finished summary survives closing or switching chats (saved with the session); `/new` and `/reset` discard it; `/compress <focus>` and `/compress here [N]` always write a new summary. It spends an auxiliary call that may go unused, does not apply to plugin context engines or native compaction, and switches itself off after the first compaction when a memory provider adds context to summaries.

| `auxiliary.compression.provider` | `auxiliary.compression.base_url` | Result |
|--------------------|--------------------|--------|
| `auto` (default)   | not set            | Auto-detect best provider |
| `nous`/`openrouter`| not set            | Force that provider |
| any                | set                | Use custom endpoint directly |

## Iteration Budget

```yaml
agent:
  max_turns: none              # Iterations per conversation turn (default: none = unlimited)
                               # Set a positive integer to cap; "none"/"null"/
                               # "unlimited"/"inf"/"infinity"/"infinite"/0/-1 = no limit
  budget_warning_ratio: null   # Optional one-time checkpoint warning, e.g. 0.75
  api_max_retries: 3           # Retries per provider before fallback engages (default: 3)
  auto_recovery_cycles: 5      # Wait-and-retry cycles after retries + fallback are spent on an outage (0 = off)
  offline_wait_minutes: 360    # No network to the provider: wait this long for it to return, then continue (0 = off)
```

`agent.max_turns` is unlimited by default. To impose a cap set a positive integer; `"none"`, `"null"`, `"unlimited"`, `"infinite"`, `"infinity"`, `"inf"`, `0` and `-1` all mean no limit. Subagents follow the same rule: `delegation.max_iterations` is unlimited by default and accepts the same values.

Hermes does not inject mid-task pressure warnings at 70% / 90% (removed in April 2026). When a finite budget is exhausted it injects one message asking the model to wrap up and allows a single grace call. `agent.budget_warning_ratio` (strictly between `0` and `1`, with a finite `max_turns`) appends one checkpoint notice per turn to the latest tool result. It is off by default for ordinary and delegated conversations; dispatcher-owned Kanban workers with a finite budget get a completion checkpoint at 90% by default, and an explicit ratio changes that threshold.

### Provider outages and network loss

- `agent.auto_recovery_cycles` (default `5`, `0` = off): after retries and the fallback chain are spent on a transient outage (HTTP 5xx, `overloaded` / 529, connect or read timeout) and before any answer text has reached you, Hermes waits and tries again. Esc or `/stop` cancels the wait. Authentication, billing, request-format, entitlement, content-policy and account-policy errors never enter it.
- The cycles are one budget per outage, saved per chat and route (provider, base URL and model): one hour of wall-clock time from the first cycle plus the configured number of cycles. Later messages in that chat and a gateway restart continue the same budget. When it runs out, that chat's requests on the route end after the ordinary retries until the model answers again or an hour has passed since the give-up. Your Stop ends an open outage (the next message starts a fresh budget), but not a budget that already ran out. An outage with no cycle for a whole hour counts as over. A connection-level failure with no HTTP answer spends none of the budget.
- `agent.offline_wait_minutes` (default `360`, `0` = the old fail-after-retries behaviour): once retries and the fallback chain are spent, the failure is a connection error with no HTTP response, and a TCP check of the first hop (the proxy when one applies, else the provider host) also fails, the turn waits, shows `🌐 Waiting for network`, and resends the same request when the host answers. It spends no retries, recovery cycles or outage budget, and covers chats, subagents, `/goal` and `/loop` continuations, background-delegation completions, cron jobs and `hermes chat -q`. Esc or `/stop` ends it. Provider-side errors (5xx, 429, 4xx) never enter it, but a port that refuses connections looks the same as no network, so a stopped local model server also waits. Gateway and cron inactivity limits do not cut the wait short. After the limit the normal recovery ladder takes over.
- On Telegram, `/status` in the same chat shows when a foreground turn recorded its network wait and the original time limit (also when a restart left the turn unresolved). It is recorded history, not live connectivity.
- A failing messaging platform is retried indefinitely, except failures that can never self-heal, which are marked fatal: rejected tokens (`telegram_auth_error`, `discord_auth_error`), `email_auth_error` after 5 SMTP 5xx authentication replies since the last successful SMTP login (temporary 4xx replies leave the count unchanged and keep retrying), missing privileged intents (`discord_intents_required`), and Photon's `SIDECAR_DEPS_MISSING` / `SIDECAR_NODE_MISSING`. A platform retrying longer than `agent.reconnect_attention_after` (default `7200` seconds, `0` disables) gets `needs_attention: true` in `hermes status`; retries continue.

## Context Pressure Warnings

Automatic, no configuration required.

| Progress toward threshold | Level   | Behavior |
|---------------------------|---------|----------|
| ≥60%                      | Info    | Cyan progress bar (CLI); informational notice (gateway) |
| ≥85%                      | Warning | Bold yellow bar (CLI); warns compaction imminent (gateway) |

Does not modify the message stream or inject into model context.

## Credential Pool Strategies

```yaml
credential_pool_strategies:
  openrouter: round_robin   # cycle through keys evenly
  anthropic: least_used     # pick least-used key
```

| Strategy    | Behavior |
|-------------|----------|
| `fill_first` (default) | Use keys in order, move to next when depleted |
| `round_robin`          | Cycle through keys evenly |
| `least_used`           | Always pick the least-used key |
| `random`               | Random selection |

## Auxiliary Models

Universal config pattern for all auxiliary tasks:

Adapted (not in the official docs): a subset of the official reference block, with shortened comments.

```yaml
auxiliary:
  vision:          # Image analysis and browser screenshots
    provider: "auto"
    model: ""
    base_url: ""
    api_key: ""
    timeout: 120
    download_timeout: 30   # Image HTTP download timeout (vision only)

  approval:        # Dangerous command classifier (smart approvals)
    provider: "auto"
    model: ""
    base_url: ""
    api_key: ""
    timeout: 30

  compression:     # Context compression summarizer
    timeout: 120

  mcp:             # MCP tool dispatch
    provider: "auto"
    model: ""
    base_url: ""
    api_key: ""
    timeout: 30
```

Provider hierarchy: `base_url` (if set) overrides `provider`. `"auto"` selects best available. Supported providers: `auto`, `main`, `openrouter`, `nous`, `openai-codex`, `anthropic`, `gemini`, `qwen-oauth`, `zai`, `kimi-coding`, `kimi-coding-cn`, `minimax`, `minimax-cn`, `minimax-oauth`, `deepseek`, `nvidia`, `xai`, `xai-oauth`, `ollama-cloud`, `alibaba`, `bedrock`, `huggingface`, `arcee`, `xiaomi`, `kilocode`, `opencode-zen`, `opencode-go`, `commandcode`, `commandcode-anthropic`, `ai-gateway`, `azure-foundry`, plus any named custom provider from the `providers:` dict. `fallback_chain` is available on any auxiliary task (`compression`, `vision`, `approval`, `mcp`, ...). Tasks the dashboard does not list are configured here; dashboard slots include `review` and voice chat (see configuring-models.md).

## Reasoning Effort

```yaml
agent:
  reasoning_effort: ""  # empty = medium (default)
```

Valid values: `none`, `minimal`, `low`, `medium` (default), `high`, `xhigh`, `max`, `ultra`.

Runtime overrides: `/reasoning high`, `/reasoning none`, `/reasoning show`, `/reasoning hide`.

## Tool-Use Enforcement

```yaml
agent:
  tool_use_enforcement: "auto"  # "auto" | true | false | ["model-substring", ...]
```

| Value | Behavior |
|-------|----------|
| `"auto"` (default) | Enabled for models matching `gpt`, `codex`, `gemini`, `gemma`, `grok`, `glm`, `qwen`, `deepseek`, `muse`; disabled for all others (e.g. Claude) |
| `true`   | Always enabled |
| `false`  | Always disabled |
| `["gpt-", "o1-"]` | Enabled for models matching any listed substring |

## TTS Configuration

Adapted (not in the official docs): a subset of the official block, with shortened comments.

```yaml
tts:
  provider: "edge"              # "edge" | "elevenlabs" | "openai" | "minimax" | "mistral" | "gemini" | "xai" | "neutts" | "kittentts" | "piper" | "deepinfra"

  edge:
    voice: "en-US-AriaNeural"           # 322 voices, 74 languages

  elevenlabs:
    voice_id: "pNInz6obpgDQGcFmaJgB"
    model_id: "eleven_multilingual_v2"

  openai:
    model: "gpt-4o-mini-tts"
    voice: ""                   # unset: marin on gpt-*-tts (OpenAI/Nous), alloy on tts-1 / custom servers
    base_url: "https://api.openai.com/v1"  # Override for compatible endpoints

  neutts:
    ref_audio: ''
    ref_text: ''
    model: "neuphonic/neutts-air-q4-gguf"
    device: cpu
```

Controls both the `text_to_speech` tool and spoken replies in voice mode.

## Display Settings

Adapted (not in the official docs): a subset of the official block, with shortened comments.

```yaml
display:
  tool_progress: all           # off | new | all | verbose
  tool_progress_command: false # Enable /verbose in gateway
  skin: default
  streaming: false             # Stream tokens in real-time (CLI)
  program_status: true         # CLI + TUI: OSC 7501 Program Status reports (idle / working / blocked / done / error)
  program_resume: true         # CLI + TUI: OSC 7577 Program Resume reports so supporting terminals can restore the session
  show_reasoning: true         # Show model reasoning above each response (default: true)
  show_cost: false             # Show estimated $ cost
  bell_on_complete: false      # Terminal bell on task completion
  prompt_suggestions: true     # Desktop, TUI, CLI: ghost-text guess of your next message
```

`display.prompt_suggestions` (default `true`): after a turn, ghost text in the empty composer guesses your next message; Tab fills it in and it is never sent for you. It costs one extra request per turn on the session's own model, mostly read from its prompt cache, and is skipped on providers that report no caching and on a local server.

## Privacy

```yaml
privacy:
  redact_pii: false  # Redact PII from LLM context
```

## STT Configuration

Adapted (not in the official docs): a subset of the official block, with shortened comments.

```yaml
stt:
  provider: "local"  # local | groq | openai | mistral | xai | elevenlabs | deepinfra | gemini | ...
  local:
    model: "base"    # tiny, base, small, medium, large-v3, turbo
  openai:
    model: "whisper-1"  # whisper-1 | gpt-4o-mini-transcribe | gpt-4o-transcribe | gpt-transcribe
  groq:
    # Uses GROQ_API_KEY automatically
```

Environment variable overrides:

```
STT_GROQ_MODEL=whisper-large-v3-turbo
STT_OPENAI_MODEL=whisper-1
GROQ_BASE_URL=https://api.groq.com/openai/v1
STT_OPENAI_BASE_URL=https://api.openai.com/v1
```

Provider selection: an explicitly selected `stt.provider` is honored strictly; if it is unavailable, transcription errors with guidance to run `hermes tools` rather than switching providers. When no provider has ever been selected, Hermes uses the Nous Subscription route if the profile is signed in to a Nous Portal plan that includes speech-to-text, and Local Whisper otherwise (installed on first use). A cloud API key alone never selects that paid provider: set `stt.provider` to use it.

v1.0.3: `gemini` is a new `stt.provider` (Gemini Transcribe 1, `stt.gemini.model` default `gemini-transcribe-1`; reads `GEMINI_API_KEY` or `GOOGLE_API_KEY`). `stt.gemini.mode: smart` drops filler words and applies spoken self-corrections; the default `verbatim` keeps every word. `stt.gemini.language` wins over `stt.language`; blank auto-detects. Gemini does not support an STT `prompt`, gets the cloud pre-upload silence trim, and has a 70 MB inline-audio upload limit (longer recordings are re-encoded, then split at pauses).

Language hint: the first nonempty of `stt.<provider>.language` -> `stt.language` -> `HERMES_LOCAL_STT_LANGUAGE` wins; a blank value means "continue to the next source", not "force auto-detection". The global default is `stt.language: "en"`, so a blank provider language still resolves to `en`. For auto-detection with local faster-whisper set both blank and remove any `HERMES_LOCAL_STT_LANGUAGE`:

```yaml
stt:
  provider: local
  language: ""
  local:
    language: ""
```

ElevenLabs also accepts `stt.elevenlabs.language_code`. Command backends fall back to `en` for the `{language}` placeholder when nothing resolves, so blank settings do not guarantee auto-detection on a Whisper CLI fallback.

## Voice Mode (CLI)

```yaml
voice:
  record_key: "ctrl+b"         # Push-to-talk key
  max_recording_seconds: 120    # Hard stop for long recordings (CLI, TUI, Desktop); 0 = no limit
  auto_tts: false              # Enable automatic spoken replies in gateway chats
  auto_tts_mode: "all"         # "all" (legacy default) | "voice_only" (audio only when the triggering message is voice)
  concise_responses: true       # Brief, speakable replies on turns whose reply is heard
  instructions: ""              # Your own words for every voice conversation (spoken turns + GPT-Live)
  silence_threshold: 200       # RMS threshold for speech detection
  silence_duration: 3.0        # Seconds of silence before auto-stop
  streaming_stt: "auto"         # Desktop Voice Chat live STT: auto | on (also dictation) | off
  endpoint_ms: 600              # Desktop Voice Chat end-of-turn hold for a finished-sounding turn
  endpoint_max_ms: 1400         # ...and for one that trails off
```

CLI commands: `/voice on` to enable microphone mode, press `record_key` to start/stop recording, `/voice tts` to toggle spoken replies. Set `concise_responses: false` when dictation should behave like typed input, without the short spoken-reply guidance Hermes adds on turns whose reply is heard (CLI/TUI/Desktop voice, messaging chats in `/voice` mode). `voice.instructions` holds your own words for every voice conversation (spoken turns and the GPT-Live persona). This does not change transcription language, TTS, tools, or persisted conversation history. The Desktop live voice engines use `voice.voice_chat_mode` and `voice.gpt_live.*`; `voice.gpt_live.auth` is `auto`, `subscription`, `api_key` or `nous` (`nous` runs GPT-Live on a paid Nous account's credits; `auto` uses them last, after your ChatGPT sign-in and OpenAI key, including when those cannot take the call). See [Voice Mode](../features/voice-mode.md).

## Streaming

### CLI

```yaml
display:
  streaming: true          # Stream tokens to terminal in real-time
  show_reasoning: true     # Also stream reasoning/thinking tokens
```

Responses appear token-by-token in a streaming box. Falls back automatically if provider lacks streaming support.

### Gateway (Telegram, Discord, Slack)

```yaml
streaming:
  enabled: true           # Enable progressive message editing (default: false)
  transport: auto         # "auto" (default) | "edit" (progressive message editing) | "off"
  edit_interval: 0.8      # Seconds between message edits (default: 0.8)
  buffer_threshold: 24    # Characters before forcing an edit flush (default: 24)
  cursor: " ▉"            # Cursor shown during streaming
  fresh_final_after_seconds: 0    # Opt in to fresh final (Telegram) when preview is this old
```

Bot sends message on first token, progressively edits as tokens arrive. Platforms lacking edit support auto-detect and gracefully disable.

`streaming.enabled` is the master switch. Once it is on, streaming is decided per platform with `display.platforms.<platform>.streaming`: Telegram defaults to `true`, Discord and Slack to `false`, so those two keep whole-message replies until you change the toggle. The per-platform toggles are re-read on every message; the `streaming:` block is read once at gateway start, so restart the gateway after changing it.

## Group Chat Session Isolation

```yaml
group_sessions_per_user: true  # true = per-user isolation; false = shared session
```

- `true` (default): Each sender gets their own session in Discord channels, Telegram groups, and Slack channels (when platform provides user ID). DMs always per-user. Threads isolated from parent channel.
- `false`: One shared conversation per chat room.

## Unauthorized DM Behavior

```yaml
unauthorized_dm_behavior: pair

whatsapp:
  unauthorized_dm_behavior: ignore
```

| Value | Behavior |
|-------|----------|
| `pair` (default for chat-style DM platforms) | Deny access, reply with one-time pairing code |
| `ignore`         | Silently drop unauthorized DMs |
| `decline` | Hermes sends one short, polite decline instead of a pairing code, then stays silent toward that sender for 24 hours; override the text with `unauthorized_dm_decline_message` |

Email defaults to `ignore` unless `platforms.email.unauthorized_dm_behavior: pair` is set. Platform sections override the global value.

## Quick Commands

Define custom commands that either run a shell command without invoking the LLM (`type: exec` with `command`) or alias one slash command to another (`type: alias` with `target`):

```yaml
quick_commands:
  status:
    type: exec
    command: systemctl status hermes-agent
  disk:
    type: exec
    command: df -h /
  update:
    type: exec
    command: hermes update
  gpu:
    type: exec
    command: nvidia-smi --query-gpu=name,utilization.gpu,memory.used,memory.total --format=csv,noheader
  restart:
    type: alias
    target: /gateway restart
```

30-second timeout — long-running commands are killed with an error message. Quick commands are checked before skill commands, so you can override skill names.

## Human Delay

```yaml
human_delay:
  mode: "off"        # off | natural | custom
  min_ms: 800        # Minimum delay in ms (custom mode)
  max_ms: 2500       # Maximum delay in ms (custom mode)
```

Simulates human-like response pacing in messaging platforms. `natural` uses preset ranges; `custom` allows explicit min/max milliseconds.

## Code Execution

```yaml
code_execution:
  mode: project                # project (default) | strict
  timeout: 300                 # Max execution time in seconds
  max_tool_calls: 50           # Max tool calls within code execution
```

`project` runs scripts in the session's working directory with the active virtualenv / conda Python; `strict` runs them in a temp staging directory with Hermes's own Python, so project dependencies and relative paths do not resolve. Environment scrubbing and the tool whitelist are the same in both modes.

## Web Search Backends

```yaml
web:
  backend: firecrawl    # firecrawl | searxng | parallel | tavily | perplexity | keenable | exa

  # Or use per-capability keys to mix providers (e.g. free search + paid extract):
  search_backend: "searxng"
  extract_backend: "firecrawl"

  # Keyless free-tier fallback (default: true). With no backend configured
  # and no API keys present, web tools rotate across the Exa/Parallel/
  # Firecrawl/Keenable free tiers. Set false to disable.
  keyless_fallback: true

  # One-shot keyless rescue (default: true). When the chosen/keyed backend
  # fails a call, that single call retries on the keyless ring; the next
  # call attempts the chosen backend again (never sticky).
  keyless_rescue: true

  # Pin Exa/Parallel to a tier (set by the hermes tools Free/Paid rows).
  # free = always the anonymous endpoint; paid = always the keyed SDK path;
  # unset = auto (key present -> paid, otherwise free).
  provider_tier:
    parallel: free
    exa: paid
```

| Backend | Env Var | Search | Extract |
|---------|---------|--------|---------|
| `firecrawl` (default) | `FIRECRAWL_API_KEY` | yes | yes |
| `searxng` | `SEARXNG_URL` | yes | — |
| `parallel` | `PARALLEL_API_KEY` (optional: keyless free tier) | yes | yes |
| `tavily` | `TAVILY_API_KEY` (optional: keyless when selected) | yes | yes |
| `perplexity` | `PERPLEXITY_API_KEY` | yes | yes (query-relevant snippets) |
| `exa` | `EXA_API_KEY` (optional: keyless free tier) | yes | yes |

`keenable` (`KEENABLE_API_KEY`), `brave-free`, `ddgs` and `xai` are also accepted; see [Web Search](../features/web-search.md).

Backend selection:

- A stored `web.backend` selection (set via `hermes tools`) is always used; adding a key to `.env` afterwards does not change the route.
- Only if no web backend has ever been selected is one auto-detected from the available API keys (or `SEARXNG_URL`).
- With no selection and no credentials, requests rotate across the keyless Exa / Parallel / Firecrawl / Keenable free tiers, unless `keyless_fallback` is `false`.

Additional options:

- `FIRECRAWL_API_URL` — self-hosted Firecrawl instance URL
- `PARALLEL_SEARCH_MODE` — `fast`, `one-shot`, or `agentic` (default `agentic`)

## Browser

Every browser key lives under `browser:` (v0.23.1; see the Browser feature page for browser sources):

```yaml
browser:
  inactivity_timeout: 120        # Seconds before an idle browser is closed
  command_timeout: 30            # Chromium launch timeout floor (seconds)
  headed: false                  # true = visible Chromium window (local); keeps the browser open between turns
  engine: auto                   # auto (Chromium) | lightpanda ("chrome" is accepted as auto)
  # Local Chromium launched by Hermes
  executable_path: ""            # Chromium binary override; "" = the packaged Chromium
  user_data_dir: ""              # Persistent profile shared by every session; "" = fresh profile per session
  chromium_args: []              # Extra Chromium command-line flags, e.g. ["--lang=de-DE"]
  # Cloud browser selection (written by `hermes tools` -> Browser Automation)
  cloud_provider: local          # local | browserbase | browser-use | firecrawl | nous | <provider plugin>; unset = autodetect from credentials
  auto_local_for_private_urls: true  # With a cloud provider, open LAN/localhost URLs in a local Chromium
                                     # (ignores allow_private_urls; false = refuse them instead)
  allow_private_urls: false      # Legacy alias of security.allow_private_urls (guards cloud/CDP browsers, not the local Chromium)
  # Optional CDP override — when set, the browser tools attach to your own
  # Chromium-family browser (as /browser connect does) instead of launching one.
  cdp_url: ""
  use_real_profile: false        # Browse on a managed copy of your real browser profile (opt-in)
  # Dialog supervisor — how native JS dialogs (alert / confirm / prompt / beforeunload) are handled
  dialog_policy: must_respond    # must_respond | auto_dismiss | auto_accept
  dialog_timeout_s: 300          # Safety auto-dismiss under must_respond (seconds)
```

Executable resolution: `browser.executable_path` -> the Chromium installed by `hermes pm install chromium` -> `/etc/hermes/chromium-executable-path` (official Docker image) -> a system `chromium` / `chromium-browser` on `PATH`. There is no browser config switch to turn browsing off: disable the `browser` toolset with `hermes tools` (or `hermes tools disable browser [--platform NAME]`). Dialog policies: `must_respond` (default, waits for `browser_dialog(action=...)`, auto-dismissed after `dialog_timeout_s`), `auto_dismiss`, `auto_accept`.

## Timezone

```yaml
timezone: "America/New_York"  # IANA timezone (default: "" = server-local)
```

Affects cron scheduling and the time injected into the system prompt, not log files (always stamped in the machine's local time). Accepts any IANA timezone identifier; `HERMES_TIMEZONE` overrides this key when set.

## Discord

```yaml
discord:
  require_mention: true           # Require @mention in server channels
  free_response_channels: ""      # Comma-separated channel IDs (no mention required)
  auto_thread: true               # Auto-create threads on @mention
```

DMs always work without a mention. Free-response channels bypass the mention requirement.

## Security

```yaml
security:
  redact_secrets: true           # Redact API key patterns in tool output and logs
  redact_phone_numbers: true     # Mask E.164 phone numbers in replies sent to chats (on by default)
  website_blocklist:
    enabled: false
    domains: []                  # Exact or wildcard domain rules
    shared_files: []             # Paths to files with one rule per line
```

Blocklist supports: exact domains (`admin.example.com`), wildcard subdomains (`*.internal.company.com`), TLD wildcards (`*.local`). Policy cached for 30 seconds.

Removed in v0.22.0: the `security.tirith_*` keys (`tirith_enabled`, `tirith_path`, `tirith_timeout`, `tirith_fail_open`) for the bundled command scanner. Upgrading drops those keys; content-level command checks are described in the Security page.

## Prompt Caching

Cross-session prompt caching is automatic when the provider supports it (Claude on native Anthropic, OpenRouter, and Nous Portal get `cache_control` breakpoints with the 1-hour TTL by default; Qwen Cloud caps at 5 minutes). The one explicit knob:

```yaml
prompt_caching:
  cache_ttl: "auto"   # default; or pin "5m" / "1h"; "off" disables caching; any other value means "5m"
  route_ttl_ceilings: {}   # per-provider cap, e.g. {nous: "5m"}; {<provider>: "1h"} lifts a shipped cap
```

`cache_ttl: "off"` (also `false`, `none`, `disabled`, `no`) turns prompt caching off entirely, for OAuth plans that bill cache writes as extra usage or proxies that inject their own `cache_control`. `prompt_caching.route_ttl_ceilings` caps the tier per provider so a route that silently keeps less than it is asked for is not asked for (or billed for) the dearer tier; a ceiling also clamps what the cache clock believes.

`/context` shows one shared prompt-cache clock (warm-until time with tier and how sure Hermes is: proven / declared / assumed; `expired ... ago`; or `unknown` after a `/model` switch, fallback, endpoint change or compaction), saved with the session. The CLI and TUI status bars show `● live 4m` / `○ cold` (`cache_state` field; Desktop shows **Cache live** / **Cache cold**). On a local model Hermes runs itself, the time left is until the idle model is unloaded: it starts over when a message goes out and when each reply finishes. v1.0 also keeps the cache warm with no setting: shortly before an entry would expire Hermes re-sends the last request with the smallest output cap (at most 3 keep-alives per message you send, only when a keep-alive costs less than the re-send it prevents), may compact before expiry, and after expiry offloads old tool results to `$HERMES_HOME/cache/pruned/` with a `full result: <path>` pointer. Subagents, cron jobs, one-shots, `/bg`, `/btw` and the API server warm only while a tool is running.

`"auto"` (the default in v1.0) picks the tier per session from who paces it: a session a person types into (CLI, TUI, Desktop, messaging platforms) starts on `5m` (idle keep-alives run on the 5-minute cache) and moves to `1h` the first time its 5-minute cache expires, on the next message you send, then stays on `1h` for the session (`/new` starts on `5m` again); machine-paced sessions stay on `5m` (subagents, cron, `hermes -q` one-shots, webhooks, Kanban workers, API server, batch runs). v0.23.1 documented `1h` for human-paced sessions; the v1.0 page describes the start tier as `5m`. The 1h tier writes at 2x the base input price (5m at 1.25x). Delegated subagents are always clamped to `5m`.

## Sessions: auto-prune and reset

```yaml
sessions:
  auto_prune: true       # default false in v0.23.1 (opt in); true deletes ended sessions past retention_days
  retention_days: 90     # whole number >= 0
```

- With `auto_prune: true`, ended sessions inactive for `retention_days` (default 90) are pruned at CLI / gateway / cron startup; pinned and open sessions are never touched. While `config.yaml` has no `sessions.auto_prune` key, a low-disk prompt (`/autoprune on|off|later`) asks once (see sessions.md). A negative or missing `retention_days` skips the sweep with a warning.
- Retired in v0.22.0: `session_reset` idle / daily modes. Core ignores legacy `session_reset` settings, reset-policy overrides, and reset-timer environment variables (a config that still sets them logs a warning); `/new` or `/reset` starts a fresh session explicitly. To keep time-based resets, install the catalog plugin that reads the same block: `hermes plugins install hermes-session-reset-policy`.
- One multiplexed messaging gateway and desktop backend per machine serves all profiles by default; `hermes update` folds existing per-profile gateways into it when nothing conflicts.

## Smart Approvals

```yaml
approvals:
  mode: smart   # smart | manual | off
```

| Mode     | Behavior |
|----------|----------|
| `smart` (default) | Use an auxiliary LLM to assess flagged commands; low-risk ones are auto-approved for that command only, genuinely risky ones denied, uncertain ones escalated to the user |
| `manual` | Prompt the user before executing any flagged command |
| `off`    | Skip all checks (equivalent to `HERMES_YOLO_MODE=true`) |

## Checkpoints

```yaml
checkpoints:
  enabled: false                 # Enable automatic checkpoints (also: hermes chat --checkpoints). Default: false (opt-in).
  max_snapshots: 20              # Max checkpoints to keep per directory (default: 20)
```

Automatic filesystem snapshots before destructive file operations.

## Delegation

Adapted (not in the official docs): a subset of the official block; keys commented out there are shown with empty values, and some comments are shortened or extended.

```yaml
delegation:
  backend: default   # "default" = the keys below, or a plugin strategy (model_map, profile_routes, ...); settings under delegation.backends.<name>
  model: ""       # Override model for subagents (empty = inherit parent)
  provider: ""    # Override provider (empty = inherit parent)
  base_url: ""    # Direct OpenAI-compatible endpoint (highest precedence)
  api_key: ""     # API key for base_url (omitted = the parent agent's key on the parent's own origin, else the key resolved for that URL)
  max_iterations: null        # Tool-calling turns per child; null = unlimited (default), same values as agent.max_turns
  max_concurrent_children: 10 # Parallel children per batch and concurrent background units (floor 1, no ceiling; was 3 in v0.23.1)
  max_tasks_per_call: 0                     # Longest tasks list per call; above max_concurrent_children the rest queue and start as slots free. 0 = max_concurrent_children (longer lists refused).
  max_cost_usd_per_call: 0                  # Stop starting a call's queued children once its finished ones spent this much (USD, estimated). 0 = no ceiling.
  resumable_ttl_hours: 48     # A child stopped by a restart, crash or provider failure stays continuable (delegate_task action=continue) this long
  max_resumable: 32           # Per agent, how many such children keep their worktree pinned
  auto_resume: false          # Opt-in: the gateway resumes children stopped by a limit or a restart/crash, at most twice each; spends tokens unattended
  auto_resume_deadline_minutes: 360  # With auto_resume: give up this long after a child's first stop
  prefix_stagger_seconds: 0                 # Prompt-cache warm-up for batches: siblings start when their cache group's first child's response starts streaming; N (max 60) only caps that wait, it is not a fixed stagger. 0 = off.
  gateway_mode: auto          # Gateway sessions: auto | inline | background
```

Precedence: `delegation.base_url` → `delegation.provider` → parent provider. Setting only `model` changes the model within the same provider credentials. With `delegation.base_url` set and `delegation.api_key` omitted: if `delegation.provider` names a provider (anything but `custom` / `auto`), the subagent uses that provider's own key, never the parent's. Without a named provider it inherits the parent agent's key only when `delegation.base_url` has the parent's origin (same scheme, host and port); any other URL gets the key the main agent would use there (the `api_key` of a `providers:` / `custom_providers` entry for that URL, an environment key scoped to that host, the built-in provider's own credential for Codex or Anthropic, or the `no-key-required` placeholder for keyless local servers). A strategy backend whose plugin is missing or disabled fails closed: `delegate_task` returns a tool error naming it and the fix (`/delegation default`, or `hermes config set delegation.backend default`). One-shot runs (`hermes chat -q` / `--oneshot`) also run without the `clarify` tool and with a `delegate_task` schema that omits `action` / `subagent_id` / `message`; `skill_manage` stays available there (v0.22.2 docs said it was not offered).

## Clarify

```yaml
agent:
  clarify_timeout: 90   # Seconds to wait for user clarification response (0 or less = unlimited)
```

Controls how long Hermes waits for clarification when ambiguity requires user input. Canonical key is `agent.clarify_timeout` (v0.23.1 default `90`; v0.22.2 docs said `3600`); a legacy top-level `clarify.timeout` is still honored if set. On timeout the agent continues with `"outcome": "timed_out"`; on a messaging platform, sending any other message instead of an answer cancels the question at once.

## Context Files (SOUL.md, AGENTS.md)

| File | Purpose | Scope |
|------|---------|-------|
| `SOUL.md` | Primary agent identity (slot #1 system prompt) | `~/.hermes/` or `$HERMES_HOME/` |
| `.hermes.md` / `HERMES.md` | Project-specific instructions (highest priority) | Walks to git root |
| `AGENTS.md` | Project-specific conventions (hierarchical) | Recursive directory walk |
| `CLAUDE.md` | Claude context files | Working directory only |
| `.cursorrules` | Cursor IDE rules | Working directory only |
| `.cursor/rules/*.mdc` | Cursor rule files | Working directory only |

Priority (first match wins): `.hermes.md` → `AGENTS.md` → `CLAUDE.md` → `.cursorrules`. SOUL.md always loads independently. AGENTS.md is hierarchical — subdirectory files are combined. All context files are capped at `context_file_max_chars` with smart truncation (default `null`: scales with the model's context window, floor 20,000 and ceiling 500,000 characters).

## Working Directory

```yaml
# In ~/.hermes/config.yaml:
terminal:
  cwd: /home/myuser/projects
```

`MESSAGING_CWD` and direct `TERMINAL_CWD` entries in `~/.hermes/.env` are legacy compatibility fallbacks.

Defaults:
- CLI: directory where the command runs
- Messaging gateway: `terminal.cwd`; if unset, home directory `~`
- Docker / Singularity / Modal / SSH: user's home inside container/remote

## Notes

- Corrected: the official page gives `--pids-limit 256`; v1.0.8 passes `2048` (`_DEFAULT_PIDS_LIMIT` in `terminal_backends/docker.py`), and `_build_security_args` there also adds `SETUID` / `SETGID` by default, which the official list omits.
- v1.1.1: agent commands on Linux and macOS start with `nice -n 10` (a lower share, not a limit; install the gateway as a service so restarts from scripts do not inherit it). Background commands, cron and kanban workers each get a memory limit of RAM minus 2 GiB or 10% (half of RAM under 4 GiB); `TERMINAL_LOCAL_MEMORY_MAX_MB` in `.env` can only lower it.
- v1.1.1: leaving `hygiene_max_turn_hold_seconds` unset lets a text turn proceed while a local in-place compression finishes in the background; a set value keeps the bounded wait. An unfinished prepared summary no longer blocks automatic compaction when the request still fits. A queued steer that stalls is reported by queue ID (read, sent but unanswered, unconfirmed or not yet read), and `prompt.receipt` returns `steer_evidence`.
- v1.1.1: `privacy.private_account_usage: true` shows account detail in gateway `/usage`, `/billing` and `/topup` only in the owner's private chat.
- v1.1.1: prompt-cache warm-up for delegation batches groups children by provider, model, profile, credential, system prompt and tools; each group waits only on its own first child.
- v1.1.1: `webapp.isolate_listener` (Linux, `127.0.0.1`, fixed port) lets a separate process accept new connections; `hermes gateway restart --listener-only` replaces only that process.
- Source: https://hermesagent.com/docs/user-guide/configuration (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24; v1.0.8 -> v1.1.1 differences applied 2026-12-26)
- This page is a condensed digest; the v1.0.3 source is much larger. Only the changes since v0.23.1 (v1.0.0, v1.0.2 and v1.0.3) are folded in above and below.

### Credentials written by Hermes (v1.0)

When Hermes itself writes a credential for a config field, the value goes to the agent's `.env` and `config.yaml` stores only a reference.

```yaml
# config.yaml after `hermes config set model.api_key <key>`
model:
  api_key: ${HERMES_MODEL_API_KEY}
```

| Field | Saved in `.env` as |
|---|---|
| `model.api_key` | `HERMES_MODEL_API_KEY` |
| `auxiliary.<task>.api_key` | `AUXILIARY_<TASK>_API_KEY` |
| `delegation.api_key` | `HERMES_DELEGATION_API_KEY` |
| a new `custom_providers` entry | `HERMES_CUSTOM_<HOST>[_<PORT>][_<PATH>]_<HASH>_API_KEY` (`config.yaml` stores `key_env: <that name>`) |
| `providers.<name>.api_key` | `HERMES_PROVIDER_<NAME>_<HASH>_API_KEY` |

`<HASH>` is 8 hex characters derived from the exact endpoint URL (or provider name). A running gateway re-reads `.env` at the start of every turn; other processes pick the key up after `/reload` or a restart. Inline credentials already in `config.yaml` still work but are discouraged; `hermes config set <field> <value>` rewrites one as a reference. For custom auxiliary / delegation endpoints, `api_key` is used first; without one Hermes reuses the main model's key only on the main endpoint's exact origin, and `OPENAI_API_KEY` only on OpenAI hosts or the exact paired `OPENAI_BASE_URL`.

### Other v1.0 changes

- Foreground command isolation: on Linux when the gateway runs as a systemd service with a user systemd session, each foreground `terminal` command runs in its own transient user scope (`systemd-run --user --scope --unit hermes-fg-<gateway-pid>-<suffix>`), so an OOM inside it stops the command's cgroup instead of the gateway's; without a user session the command runs unwrapped and the gateway logs one warning (`sudo loginctl enable-linger <gateway-user>` fixes it).
- `skills.index_desc_limit` (default `60`, range 60-1024): characters of each skill description shown in the system prompt's skill index; longer rows cost prompt tokens on every session.
- `gateway.sessiondb_loop_guard: off | warn | raise`: debugging aid that flags synchronous `state.db` calls on the gateway event loop (process-wide; only the launching agent's config sets it).
- `agent.codex_request_compression` (default `true`): zstd-compresses request bodies to the ChatGPT Codex `/responses` endpoint on Python 3.14+, resending plain JSON once on a bare HTTP 400.
- Loop guardrails: a repeated identical call past `hard_stop_after` is steered (not run again, turn continues) on every surface; `hard_stop_enabled` now governs only the `same_tool_failure` halt.
- Write approval: `skills.write_approval` / `memory.write_approval` gate writes made through the `skill_manage` / `memory` tools only; neither covers direct edits by file tools or the terminal. Writes from the background self-improvement review are always scanned.
- `display.focus_view` is toggled with `/verbose focus` (was `/focus`); the battery status-bar toggle is `/statusbar battery`; status-bar field `cache_state` is new.
- Website blocklist now applies to `web_extract`, browser navigation, `vision_analyze` / `video_analyze` URLs and skills hub downloads (`web_search` is no longer listed).
- `dashboard.sessions: gateway | legacy` (default `gateway`): who runs a standalone `hermes serve` / `hermes dashboard`'s chats. `dashboard.public_url` is legacy and dashboard-only; the Webapp reads `webapp.public_url`. `dashboard` is deprecated in favor of the gateway Webapp; sign-in is set up with `hermes webapp register` / `hermes webapp password`.
- `onboarding.step` (internal resume position for the sessionless first-run guide) is new; `onboarding.run` now covers the guide or the classic onboarding chat.
- Voice chat (v1.0.2): with `auxiliary.voice_chat` unset or empty, voice turns inherit the live session's model and thinking settings, including session-scoped `/model` and `/reasoning` choices; with `provider: auto` or `main`, an empty model also follows the live session. A separate voice model with `reasoning_effort` unset or empty still inherits the live session's thinking settings. Set `auxiliary.voice_chat.reasoning_effort: low` or `none` only as an explicit latency/cost opt-in (on Anthropic, differing thinking settings between typed and voice turns can split the message cache). Saved `reasoning_effort: none` values stay explicit overrides and are not migrated; remove the value or set it to `""` to inherit.
- v1.0.3 voice chat: reasoning is off on voice turns by default again. With `provider: auto` (or `main`) and an empty model, voice turns run on the live session's model but with thinking off (`auxiliary.voice_chat.reasoning_effort: none`; a model that cannot switch reasoning off gets its lowest accepted level); the session's effort returns on the next typed turn. Live-voice delegations (GPT-Live, Grok Voice, Gemini Live) take the same effort on the session's own model. To keep one Anthropic message-cache namespace at the cost of slower spoken replies, set `reasoning_effort: ""`. This supersedes the v1.0.2 inherit-by-default behavior above.
- Auxiliary examples now use `google/gemini-3.5-flash-lite` instead of `google/gemini-2.5-flash`, and the Codex route example model is `gpt-6-sol`.

### Webapp

The gateway can serve the Desktop workspace in a browser on its own listener (see desktop.md). Off until enabled; restart the gateway after changing (`hermes gateway restart`).

```yaml
webapp:
  enabled: false     # true: the gateway serves the Webapp (set automatically by `hermes webapp`)
  isolate_listener: false  # Linux, fixed 127.0.0.1 port only
  host: 127.0.0.1    # 127.0.0.1, ::1, localhost, 0.0.0.0, ::, or one IP of this machine (remote binds require sign-in)
  port: 9120         # fixed, so the browser's address stays the same across gateway restarts
  public_url: ""     # the https:// address a reverse proxy or tunnel serves the Webapp at (sign-in required)
```

- `host`: `127.0.0.1`, `::1` or `localhost` keep the Webapp on this machine; `0.0.0.0` / `::` require a Webapp sign-in provider (`hermes webapp register` or `hermes webapp password`; without one the gateway serves native clients only and `hermes webapp --status` says why); one unicast IP of this machine (LAN or Tailscale, IPv4 or IPv6) serves it on that address behind the same gate plus a companion loopback listener on the same port. Hostnames, `127.0.0.2`, broadcast/multicast/reserved ranges, IPv6 link-local and IPv4-mapped IPv6 keep the Webapp off. In a container use `0.0.0.0`. `hermes webapp` turns `webapp.enabled` on automatically.
- `port`: a standalone profile's gateway needs a port other than the default gateway's; **Settings -> Machines -> Web access -> Start** picks the first free port above `9120` when unset and saves it, never replacing a port you set. If the port is already in use, the gateway serves native clients only and reports the conflict in `hermes webapp --status`.
- `public_url`: must be an `http://` or `https://` address with no credentials, query or fragment, else the Webapp stays off; turns on sign-in even on a loopback host. `dashboard.public_url` never applies to the Webapp, but `dashboard.trusted_proxies` does (the Webapp takes `X-Forwarded-*` only from loopback and listed addresses; `*` and `/0` networks are rejected).
- Native clients (CLI, TUI, Desktop) never sign in to the gateway's own listener.
- `gateway.api_port` (v1.0.2): with the Webapp off (or its listener unable to start), the gateway serves the CLI, TUI and Desktop on a private `127.0.0.1` listener with an ephemeral port. Set `gateway.api_port` to a port from 1 to 65535 to pin it (for an SSH `PermitOpen` rule or an OS sandbox that allows only known loopback ports); absent, `null`, `0`, `"0"` or `""` means ephemeral (default). The port must be free and differ from `webapp.port`. A value that is not a port stops the gateway start with an error naming `gateway.api_port` (exit status 78, which the generated service units do not restart); the value is checked before `--replace` stops a running gateway. Restart the gateway after changing it.

### Gateway restart drain

```yaml
agent:
  restart_drain_timeout: 0          # default: interrupt in-flight chat turns at once
  cron_drain_timeout: 30            # floor for cron jobs and api_server (/v1) runs
  restart_after_turn_timeout: 1800  # /restart and `gateway restart` restart when idle; warn (never interrupt) every N s
```

With `0` a restart interrupts a running turn immediately (it settles as interrupted, is never rerun; queued messages behind it run in order on the new gateway). `HERMES_RESTART_DRAIN_TIMEOUT` overrides the config value. The generated systemd unit sizes `TimeoutStopSec` from this value (the larger of `restart_drain_timeout` and `cron_drain_timeout` + 10 s, plus 30 s headroom, at least 60 s): after raising `restart_drain_timeout`, re-run `hermes gateway install`, otherwise systemd SIGKILLs the gateway mid-drain. launchd caps its stop timeout at 60 s.

### Native hosted-room discussion limits

```yaml
hosted_rooms:
  discussion:
    max_rounds: 3      # Default maximum scheduling rounds per discussion
    max_messages: 10   # Default total visible bot replies across all members
```

Positive integers only; an invalid value is ignored with a gateway-log warning and the defaults apply. Set in the `config.yaml` of the root Hermes home that holds the room store (beside `shared-state.db`), read once at startup (restart every process sharing the store). Reaching a ceiling pauses the discussion; **Continue** (`groups.continue`) grants one more budget, at most 5 times. Rooms with `routing: auto` make one short JSON model call per unaddressed message via `auxiliary.group_router` (default timeout 20 s).

### Other v0.23 changes

- `runtime.malloc_arena_max: 4` (Linux glibc): the gateway, `hermes serve` and `hermes dashboard` cap malloc arenas at startup; an explicit `MALLOC_ARENA_MAX` or `GLIBC_TUNABLES=glibc.malloc.arena_max=...` takes precedence; `0`, `false` or `null` keeps glibc's default; other platforms ignore it.
- `terminal.client_env_passthrough: []`: extra non-secret toolchain names (e.g. `GEM_HOME`) a local CLI/TUI session's tools take from the launching shell. The terminal backend list is six built-in backends (`local`, `docker`, `ssh`, `modal`, `daytona`, `vercel_sandbox`) plus plugin backends (`singularity`, `sprites`).
- Docker backend: with `container_persistent: true` and `docker_mount_cwd_to_workspace: false` (the defaults), sessions in the same profile share its original sandbox, and Desktop working-directory selection creates no separate workspace sandbox; with mounting on, containers are keyed by profile and selected workspace. A named profile's gateway, Desktop, cron and Kanban all use the profile's one sandbox (`profile_<name>-*` under `TERMINAL_SANDBOX_DIR/docker`); older `*_ws_*` and per-profile `default` sandbox directories are kept but unused. On Linux, removing a root container first hands its own sandbox bind-mount files (`/root`, `/workspace`) back to your user and strips setuid/setgid bits and file capabilities there. With `docker_mount_cwd_to_workspace: true` the mount is writable, so Hermes refuses to bind your home directory, a Hermes home (the active profile's, the one Hermes was launched with, and the root holding all profiles), any directory containing one of them, or profile state inside a Hermes home such as `sessions/`, the kanban board databases or another profile under `profiles/` (symlinks are resolved first). Kanban task workspaces, a profile's `workspace/` and a Docker sandbox's `workspace` stay mountable, trusted by location; the `hermes-agent` install checkout inside a Hermes home is refused too (mount it through `docker_volumes` if you work on Hermes itself). Launching from `~` with the flag on logs a warning and the container keeps its own `/workspace`; directories inside your home such as `~/projects/my-app` mount as before. Before an existing container is reused its mounts are checked: one that binds a refused directory, or whose mounts cannot be read, is not reused and is left in place, and Hermes tries the next candidate (running ones first, at most five) or starts a fresh container. Only binds requested as a separate `-v <source>:<destination>` pair (from `docker_volumes`, or `-v` in `docker_extra_args`) count as the profile's own request; the same bind written another way in `docker_extra_args` (`--volume`, `--volume=…`, `--mount`) is judged like any other, so use `docker_volumes` for a bind you want reuse to accept. Before removing a skipped container by hand (`docker rm -f <container>`), check which profile or session created it.
- Vercel Sandbox (v1.0.2): when one Hermes process serves several profiles (a multi-profile gateway), each profile's sandboxes run on that profile's own `VERCEL_TOKEN`, `VERCEL_PROJECT_ID` and `VERCEL_TEAM_ID`, so every such profile must set all three in its own secret scope (its `.env` or its configured secret source). A profile without them gets no Vercel sandbox and never falls back to another profile's credentials; `VERCEL_OIDC_TOKEN` works only for a single-profile Hermes. `hermes doctor` and `hermes status --full` report what the gateway's backend will do for each profile. Vercel fixes memory at 2048 MB per vCPU, so `container_cpu` sizes the sandbox (rounded down to 1 or an even number, at most 32; at least 1) and `container_memory` applies only when `container_cpu` is `0`.
- Scratch directory pruning runs in a background process after startup, ignores hardlinked files when judging idleness, never stops processes Hermes tracks (or the shell that started it), logs to `~/.hermes/logs/scratch-prune.log`, and skips (once, with the removal command logged) entries holding files your user cannot delete.
- `hermes update` auto-stashes dirty tracked files plus untracked files at paths the update adds; interactive updates ask whether to keep changes before stashing (answering no deletes them); only WhatsApp bridge and Photon sidecar `package-lock.json` diffs are auto-restored.
- Provider timeouts on AWS Bedrock: the resolved request timeout is the socket read timeout of the boto3 Converse client and the AnthropicBedrock client (connect timeout fixed at botocore's 60 s on Converse, 10 s on AnthropicBedrock; unset keeps a 60 s read on Converse, 900 s on AnthropicBedrock). `agent.stream_max_lifetime` (seconds, default `0` = off) is an opt-in cap on one streaming response's total wall-clock time for Chat Completions and Anthropic Messages streams (not Codex/Responses or Bedrock).
- `agent.daybreak: false`: on `openai-codex`, `true` requests OpenAI Daybreak (Trusted Access for Cyber) `access_programs.cyber: daybreak_blue` only when the account and model are listed in the Codex catalog; only your own CLI/TUI/Desktop chat turns use it, not messaging, rooms, A2A, ACP, cron or subagents. Desktop shows a **Daybreak** switch next to **Fast** on listed models.
- `vision.replay_recent_images` (default `3`, `0` = off) re-sends the newest user images on turns rebuilt from the session database. A local `hermes chat` / TUI session served by the gateway resolves `${VAR}` references, `provider_routing` and `prefill_messages_file` when the gateway creates the session. A spill file in `$HERMES_HOME/cache/spillover/` is kept while any session transcript points at it.
- Tool disabling by toolset is per tool: a listed toolset (e.g. `search`) also removes its tools from an enabled toolset sharing them (`web_search` from `web`); `hermes tools list` and `hermes doctor` flag the loss.
- Copilot is no longer named in the v0.23.1 docs for the provider setup pointer, auxiliary provider list, delegation provider list or the fast-mode "never receive" list; the page does not say why. The `same_tool_failure` warn-only tool list names `browser_exec` instead of `browser_navigate`.

### Migration (v0.22 -> v0.23)

- Migration (v0.22 -> v0.23): `browser.backend` is removed (`browser_exec` is the only browser path). `backend: off` becomes a notice to disable the `browser` toolset; other values are removed with a note (`camofox` -> the Camofox plugin, `local` -> the packaged Chromium, a cloud name -> `browser.cloud_provider`). `snapshot_threshold`, `record_sessions`, `allow_unsafe_evaluate` and `restrict_evaluate` no longer have any effect; `browser.camofox.*` is read by the Camofox plugin (`hermes plugins install camofox`). `AGENT_BROWSER_*` environment variables are no longer read; on update their values are copied from `.env` into unset keys (`AGENT_BROWSER_EXECUTABLE_PATH` -> `executable_path`, `AGENT_BROWSER_PROFILE` -> `user_data_dir`, `AGENT_BROWSER_ARGS` -> `chromium_args`, `AGENT_BROWSER_HEADED` -> `headed`, `AGENT_BROWSER_ENGINE` -> `engine`; a relative profile path is written as an absolute path with a notice).
- Migration (v0.22 -> v0.23): the `auxiliary.skills_hub` block is removed from the documented auxiliary config (and from the `fallback_chain` task list); Singularity/Apptainer moved from core to the `singularity` plugin and `terminal.singularity_image` is no longer in the documented `terminal:` block; `sessions.auto_prune` default flipped to `false`; `agent.clarify_timeout` default is `90`.
- Migration (v0.22 -> v0.23): STT language resolution is documented as "first nonempty string wins" (blank no longer means force auto-detect); v0.22.2 described `stt.language: ""` as restoring auto-detection.

### v1.0.8 additions

- Emergency disk reserve: `runtime.disk_reserve_mb` (default `16`; `0`, `false` or `null` keeps none). The gateway keeps `.disk_reserve` in the Hermes root and deletes it when the disk is found full, which gives enough room to start and clean up, not to keep working: free space soon, for example with `hermes worktree prune --emergency`. It is written only while at least 16 times its size is free, is one per Hermes root (read from the root profile's `config.yaml`), and is left out of `hermes backup` and `hermes profile create --clone-all`. On filesystems with snapshots (APFS, btrfs, ZFS) it may free nothing.
- A reply Hermes showed but could not save is flagged under it ("This reply was not saved…") in the CLI, TUI and Desktop. The stored session does not have it, so the exit summary prints no `--resume` command for that session.
- `gateway.managed_workers: true`: a CLI session on a custom OpenAI-compatible provider (`--provider custom --base-url ...`) runs each turn in its own worker process; safe-mode, config-only and Kanban sessions always do. By default a worker ends with its gateway.
- `gateway.detached_workers` (default `false`; Linux only, ignored on macOS and Windows) lets those turns survive a gateway restart. New workers read it from the session's frozen launch policy, so editing `config.yaml` does not change existing sessions. If a turn is still running after the shutdown drain of a gateway that has a successor, it is handed over and the next gateway reattaches it. A user Stop, or removing, deleting or parking the profile on a running gateway, still stops the turn.
- Detached workers under systemd run in their own user scope and need the gateway user's session bus (`sudo loginctl enable-linger <user>` for a system-level unit); without it the gateway warns and does not detach. A turn no gateway reattaches within 15 minutes, a crashed or killed worker, or a failed identity check is recorded `unknown`.
- When the gateway cannot tell whether a detached worker is still alive, the session is held: the turn and the messages behind it wait and `/discard` is refused. The gateway re-checks for 30 seconds and releases the hold as soon as it can tell. After that `gateway.log` names the session and the recorded pid; do not stop that process (the pid may have been reused), restore process inspection and restart the gateway.
- Before downgrading to a release without detached workers, Stop detached turns or wait for them to end; otherwise an orphaned worker can run for up to 15 minutes beside the older gateway.

## Related

- [Security](../security/security.md)
- [Tools & Toolsets](../features/tools.md)
- [Voice Mode](../features/voice-mode.md)
- [MCP](../features/mcp.md)
- [Memory](../features/memory.md)
- [CLI Commands](../cli/commands.md)
