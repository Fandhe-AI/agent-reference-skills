# Environment Variables

Complete reference of environment variables read by Hermes Agent. Secrets (API keys, bot tokens, OAuth secrets) belong in `~/.hermes/.env`; non-secret behaviour belongs in `config.yaml` when a config key exists.

## Signature / Usage

```bash
# Set via the CLI (writes UPPER_SNAKE names to ~/.hermes/.env, never config.yaml)
hermes config set OPENROUTER_API_KEY sk-or-...

# Process-level overrides
export HERMES_HOME=/path/to/home
export HERMES_WRITE_SAFE_ROOT=/path/to/project:/home/you/.hermes
```

## Options / Props

Core variables by group (the source page lists several hundred; per-platform allowlist / home-channel / `*_ALLOW_ALL_USERS` variants follow the same pattern as the groups shown).

### LLM providers

| Variable | Description |
|----------|-------------|
| `OPENROUTER_API_KEY` | OpenRouter API key (recommended for flexibility) |
| `OPENROUTER_BASE_URL` | Override the OpenRouter-compatible base URL |
| `OPENAI_API_KEY` | OpenAI API key, or the key for a custom endpoint when `OPENAI_BASE_URL` is set (sent only to that exact origin). Counts as an OpenRouter key only when it starts with `sk-or-` |
| `OPENAI_BASE_URL` | Base URL for a custom endpoint (VLLM, SGLang, etc.) |
| `ANTHROPIC_API_KEY` | Anthropic Console API key |
| `ANTHROPIC_BASE_URL` | Override the Anthropic API base URL |
| `ANTHROPIC_TOKEN` | Manual or legacy Anthropic OAuth/setup-token override |
| `GOOGLE_API_KEY` / `GEMINI_API_KEY` | Google AI Studio API key (`GEMINI_API_KEY` is an alias) |
| `VERTEX_CREDENTIALS_PATH` | Service account JSON for Vertex AI; falls back to `GOOGLE_APPLICATION_CREDENTIALS`, then ADC |
| `GLM_API_KEY` | z.ai / ZhipuAI key (aliases `ZAI_API_KEY`, `Z_AI_API_KEY`) |
| `KIMI_API_KEY` | Kimi / Moonshot AI key (`KIMI_CN_API_KEY` for China) |
| `MINIMAX_API_KEY` | MiniMax global key (`MINIMAX_CN_API_KEY` for China). Not used by `minimax-oauth` |
| `DEEPSEEK_API_KEY` | DeepSeek key |
| `XAI_API_KEY` | xAI (Grok) key for chat + TTS + web search |
| `NVIDIA_API_KEY` | NVIDIA NIM key; `NVIDIA_BASE_URL` can point at a local NIM |
| `HF_TOKEN` | Hugging Face Inference Providers token |
| `AZURE_FOUNDRY_API_KEY` / `AZURE_FOUNDRY_BASE_URL` | Microsoft Foundry / Azure OpenAI. Key not needed when `model.auth_mode: entra_id` |
| `AWS_REGION` / `AWS_PROFILE` | AWS region / named profile for Bedrock (read by boto3) |
| `HERMES_MODEL` | Override model at process level (used by the cron scheduler; prefer `config.yaml`) |
| `HERMES_INFERENCE_MODEL` | Force the model for the session / `hermes -z` / `hermes chat` without touching `config.yaml` (same as `-m` / `--model`) |

Each provider also has a `<PROVIDER>_BASE_URL` override (for example `GLM_BASE_URL`, `KIMI_BASE_URL`, `DEEPSEEK_BASE_URL`); defaults are listed on the official page.

### Core / home

| Variable | Description |
|----------|-------------|
| `HERMES_HOME` | Configuration and user-data home. `~` and `$VAR` are expanded. Defaults to `~/.hermes` (POSIX) or `%LOCALAPPDATA%\hermes` (Windows); official Docker image uses `/opt/data` |
| `HERMES_CONFIG_BACKEND` | Where the profile's `config.yaml` user layer is read and written: `file` (default, local `config.yaml`) or `remote` (Remote Config). Any other value, or a remote backend that cannot serve config, stops Hermes at startup. Read from the launch environment and `.env`, never from `config.yaml` |
| `HERMES_CONFIG_REMOTE_URL` | Base URL of the Remote Config plane (default `https://config-config.nousresearch.com`; `https://` only, plain `http://` only to loopback) |
| `HERMES_CONFIG_INSTANCE_ID` | This agent's id in the Remote Config plane; required with `HERMES_CONFIG_BACKEND=remote` |
| `HERMES_TIMEZONE` | IANA timezone override (also exported as `TZ` to `execute_code` children on Linux/macOS) |
| `HERMES_DUMP_REQUESTS` | Dump API request payloads to log files (`true`/`false`) |
| `HERMES_PREFILL_MESSAGES_FILE` | JSON file of ephemeral prefill messages injected at API-call time |
| `HERMES_PROXY_TOKEN` | Pins the caller token `hermes proxy` clients must send as their API key. Unset: the token already published in `proxy_token` is reused, or one is minted. Secret; keep it in the profile's `.env` |

### Tool APIs

| Variable | Description |
|----------|-------------|
| `PARALLEL_API_KEY`, `FIRECRAWL_API_KEY`, `TAVILY_API_KEY`, `EXA_API_KEY`, `PERPLEXITY_API_KEY`, `BRAVE_SEARCH_API_KEY` | Web search / extract backends |
| `SEARXNG_URL` | SearXNG instance URL (keyless self-hosted search) |
| `BROWSERBASE_API_KEY` / `BROWSERBASE_PROJECT_ID` | Browserbase browser automation |
| `BROWSER_USE_API_KEY` | Browser Use cloud browser |
| `BROWSER_CDP_URL` | Chrome DevTools Protocol endpoint the browser tools attach to instead of launching Chromium (set by `/browser connect`; same as `browser.cdp_url`) |
| `CAMOFOX_*` | Read only by the Camofox plugin (`hermes plugins install camofox`); core Hermes ignores them |
| `AGENT_BROWSER_*` | No longer read. On update, values in the profile's `.env` are copied into config when the key is unset: `AGENT_BROWSER_EXECUTABLE_PATH` -> `browser.executable_path`, `AGENT_BROWSER_PROFILE` -> `browser.user_data_dir`, `AGENT_BROWSER_ARGS` -> `browser.chromium_args`, `AGENT_BROWSER_HEADED` -> `browser.headed`, `AGENT_BROWSER_ENGINE` -> `browser.engine` |
| `FAL_KEY` | FAL.ai image generation |
| `KREA_API_KEY` | Krea API key for Krea 3 and Krea 2 image generation |
| `GROQ_API_KEY` | Groq Whisper STT |
| `ELEVENLABS_API_KEY` | ElevenLabs TTS |
| `GITHUB_TOKEN` | Skills Hub (higher rate limits, publish) and desktop update check (`GH_TOKEN` honoured too) |
| `HONCHO_API_KEY`, `MEM0_API_KEY`, `HINDSIGHT_API_KEY`, `RETAINDB_API_KEY`, `SUPERMEMORY_API_KEY` | Memory provider keys (`RETAINDB_*` and `BRV_API_KEY` are read by the `retaindb` / `byterover` Hermes Labs plugins in v1.0) |
| `DAYTONA_API_KEY`, `VERCEL_TOKEN` (+ `VERCEL_PROJECT_ID`, `VERCEL_TEAM_ID`) | Cloud sandbox backends |
| `SPRITES_TOKEN` | Sprites cloud sandboxes, read by the `sprites` plugin |

### Terminal backend

| Variable | Description |
|----------|-------------|
| `TERMINAL_ENV` | Backend: `local`, `docker`, `ssh`, `modal`, `daytona`, `vercel_sandbox`, or a plugin backend (`singularity`, `sprites`) |
| `TERMINAL_DOCKER_IMAGE` | Docker image (default `nousresearch/hermes-sandbox:desktop`) |
| `HERMES_DOCKER_BINARY` | Container binary override (e.g. `podman`) |
| `TERMINAL_DOCKER_VOLUMES` | Extra volume mounts (comma-separated `host:container`) |
| `TERMINAL_TIMEOUT` / `TERMINAL_LIFETIME_SECONDS` | Command timeout / max session lifetime (seconds) |
| `TERMINAL_SSH_HOST` / `TERMINAL_SSH_USER` / `TERMINAL_SSH_PORT` / `TERMINAL_SSH_KEY` | SSH backend (port default 22) |
| `TERMINAL_CONTAINER_CPU` / `_MEMORY` / `_DISK` | Container resources (defaults 1 core, 5120 MB, 51200 MB) |
| `TERMINAL_CONTAINER_PERSISTENT` | Persist container filesystem across sessions (default `true`) |
| `SUDO_PASSWORD` | Enable sudo without interactive prompt; sent to the backend that runs the command |

### Messaging gateway

Each platform follows the pattern `<PLATFORM>_*` for credentials, `*_ALLOWED_USERS`, `*_ALLOW_ALL_USERS` (dev only) and `*_HOME_CHANNEL` (cron delivery).

| Variable | Description |
|----------|-------------|
| `TELEGRAM_BOT_TOKEN` | Telegram bot token (from @BotFather) |
| `TELEGRAM_WEBHOOK_URL` | Public HTTPS URL for webhook mode; `TELEGRAM_WEBHOOK_SECRET` is required whenever it is set (gateway refuses to start without it) |
| `TELEGRAM_WEBHOOK_HOST` | Local bind host for the webhook server (default unset: dual-stack on all interfaces; set on IPv6-only deployments); equals `platforms.telegram.extra.webhook_host` |
| `TELEGRAM_ALLOW_BOTS` | Process messages from other bots: `none` (default) / `mentions` / `all`; equals `telegram.allow_bots` |
| `TELEGRAM_GUEST_MODE` | Let non-allowlisted groups trigger the bot only by an explicit @mention (default `false`); equals `telegram.guest_mode` |
| `TELEGRAM_OBSERVE_UNMENTIONED_GROUP_MESSAGES` | Passively observe unmentioned group messages in allowlisted chats/topics (default `false`); equals `telegram.observe_unmentioned_group_messages` |
| `HERMES_TELEGRAM_FOLLOWUP_GRACE_SECONDS` | Seconds after a turn starts during which a plain text or voice-note follow-up joins the queue instead of interrupting the turn (default `3`; `0` disables) |
| `TELEGRAM_ALLOWED_TOPICS` | Comma-separated forum topic/thread IDs the bot handles; messages from any other group/forum topic are ignored (DMs never filtered; General topic is ID `1`; applied before `TELEGRAM_IGNORED_THREADS`). Same as `telegram.allowed_topics` |
| `TELEGRAM_FREE_RESPONSE_CHATS` / `TELEGRAM_FREE_RESPONSE_TOPICS` | Chat IDs / `<chat_id>:<thread_id>` pairs where `require_mention` is bypassed (same as `telegram.free_response_chats` / `telegram.free_response_topics`) |
| `DISCORD_BOT_TOKEN` | Discord bot token |
| `SLACK_THREAD_FOLLOWUP_SILENCE` | Let a bare silence marker stand on unaddressed Slack channel-thread replies instead of posting the unexpected-silence notice (default `false`) |
| `SLACK_BOT_TOKEN` / `SLACK_APP_TOKEN` | Slack `xoxb-` / `xapp-` (app token required for Socket Mode) |
| `WHATSAPP_ENABLED` / `WHATSAPP_MODE` | WhatsApp bridge; mode `bot` or `self-chat` |
| `HERMES_WHATSAPP_BRIDGE_TOKEN` | Set by the gateway on the bridge subprocess only (never in `.env`): per-session bearer secret every bridge HTTP route requires; a bridge started without it refuses to serve |
| `SIGNAL_HTTP_URL` / `SIGNAL_ACCOUNT` | signal-cli daemon endpoint / bot number (E.164) |
| `EMAIL_ADDRESS`, `EMAIL_PASSWORD`, `EMAIL_IMAP_HOST`, `EMAIL_SMTP_HOST` | Email adapter |
| `MATRIX_HOMESERVER` / `MATRIX_ACCESS_TOKEN` | Matrix homeserver / bot token |
| `MATTERMOST_URL` / `MATTERMOST_TOKEN` | Mattermost |
| `WEBHOOK_ENABLED` / `WEBHOOK_PORT` (default 8644) / `WEBHOOK_SECRET` | Webhook adapter |
| `API_SERVER_ENABLED` / `API_SERVER_KEY` | OpenAI-compatible API server; the key is required whenever it is enabled. Defaults: host `127.0.0.1`, port `8642` |
| `GATEWAY_ALLOWED_USERS` | Comma-separated user IDs allowed across all platforms |
| `GATEWAY_ALLOW_ALL_USERS` | Allow everyone (default `false`); also `gateway.allow_all_users` |
| `GATEWAY_PROXY_URL` / `GATEWAY_PROXY_KEY` | Forward messages to a remote Hermes API server (proxy mode) |

Other platform families documented on the page (in v1.0 the `DINGTALK_*`, `FEISHU_*` and `QQ_*` variables belong to plugins: `dingtalk`, `feishu`, `qqbot`): Google Chat, Twilio SMS, DingTalk, Feishu/Lark, WeCom (+ callback), Weixin, BlueBubbles, QQ, LINE, ntfy, IRC, SimpleX, Photon, Buzz, Microsoft Teams, Microsoft Graph (`MSGRAPH_*`), Raft, Home Assistant (`HASS_*`, plugin).

### Agent behavior

| Variable | Description |
|----------|-------------|
| `HERMES_MAX_ITERATIONS` | Max tool-calling iterations per conversation (default: unlimited) |
| `HERMES_YOLO_MODE` | `1` bypasses dangerous-command approval prompts (equals `--yolo`) |
| `HERMES_ACCEPT_HOOKS` | Auto-approve unseen shell hooks (equals `--accept-hooks`) |
| `HERMES_IGNORE_USER_CONFIG` | Skip `~/.hermes/config.yaml` (equals `--ignore-user-config`; `--safe-mode` sets it too). `hermes` runs only commands that leave settings alone and refuses its own `config.yaml` writes with an error |
| `HERMES_INSTALL_STATE_DIR` | Set by a launcher that starts Hermes on an interpreter it prepared: absolute path of a folder standing in for `installs/<key>`; `hermes pm install --extra`, `pm repair` and other commands that would build a dependency environment are refused in such a process, before the PM runtime is prepared, and so is `hermes update`. Launch-only: a value in `.env` or from a secret source is ignored |
| `HERMES_IGNORE_RULES` | Skip auto-injection of `AGENTS.md`, `SOUL.md`, `.cursorrules`, memory, preloaded skills |
| `HERMES_SAFE_MODE` | Legacy in-process troubleshooting switch: skips plugin discovery, MCP server loading and shell-hook registration for that process. `hermes chat --safe-mode` no longer sets it (the gateway freezes the safe policy into the session and runs it in an isolated worker) |
| `HERMES_RESTART_DRAIN_TIMEOUT` | Overrides `agent.restart_drain_timeout`: seconds in-flight chat turns may keep running once the gateway stops or restarts before they are interrupted (default `0`, interrupt at once) |
| `HERMES_ACP_SKIP_CONFIGURED_MCP` | Obsolete: no longer read. `hermes acp` is a viewer of the gateway daemon and never starts `config.yaml` MCP servers itself |
| `HERMES_API_TIMEOUT` | LLM API call timeout in seconds (default 1800) |
| `HERMES_STREAM_READ_TIMEOUT` | Streaming socket read timeout (default 120) |
| `HERMES_STREAM_STALE_TIMEOUT` | Stale stream detection timeout (default 180) |
| `HERMES_STREAM_RETRIES` | Mid-stream reconnect attempts (default 3) |
| `HERMES_AGENT_TIMEOUT` | Gateway inactivity timeout for a running agent (default 1800; `0` disables) |
| `HERMES_CRON_TIMEOUT` | Inactivity timeout for cron agent runs (default 600; `0` unlimited) |
| `HERMES_CRON_MAX_PARALLEL` | Override `cron.max_parallel_jobs` for the scheduler pool; `1` = serial execution. With neither override, Python chooses the pool size |
| `HERMES_EXEC_ASK` | Enable execution approval prompts in gateway mode |
| `HERMES_ALLOW_PRIVATE_URLS` | Allow tools to fetch localhost/private-network URLs (off by default in gateway mode) |
| `HERMES_REDACT_SECRETS` | Secret redaction in tool output / logs / chat (default `true`) |
| `HERMES_WRITE_SAFE_ROOT` | Directory prefix(es) that hard-block `write_file` / `patch` outside them (separated by `:` on Unix, `;` on Windows) |
| `HERMES_ENABLE_PROJECT_PLUGINS` | Auto-discover repo-local plugins from `./.hermes/plugins/` (default disabled) |
| `HERMES_EPHEMERAL_SYSTEM_PROMPT` | Ephemeral system prompt injected at API-call time, never persisted |
| `DELEGATION_MAX_CONCURRENT_CHILDREN` | Removed from the v1.0 variable list; use `delegation.max_concurrent_children` (default 10; was 3 in v0.23.1) |
| `HERMES_TUI` | `1` launches the TUI (equals `--tui`) |
| `HERMES_SESSION_ID` | Exported automatically into every tool subprocess; do not set manually |
| `AI_AGENT` / `HERMES_AGENT` | Set by Hermes (`hermes-agent` / `true`) in terminal shells for child-process attribution; do not set manually |
| `AUXILIARY_VISION_PROVIDER` / `_MODEL` / `_BASE_URL` / `_API_KEY` | Override the auxiliary vision task |

### Webapp and Desktop (was "Web dashboard" before v1.0)

| Variable | Description |
|----------|-------------|
| `HERMES_DASHBOARD_BASIC_AUTH_USERNAME` / `_PASSWORD` / `_PASSWORD_HASH` / `_SECRET` / `_TTL_SECONDS` | Bundled username/password sign-in provider (hash preferred; set interactively with `hermes webapp password`). Discouraged: a single shared credential with no MFA, for an isolated or offline LAN only, never for public-internet exposure |
| `HERMES_DASHBOARD_OAUTH_CLIENT_ID` | OAuth client id for hosted/container deploys using the Nous provider (Nous Portal OAuth, recommended for all remote access); for self-hosted Webapp installs use `hermes webapp register` (writes `<gateway_home>/webapp/sign-in-registration.json`) |
| `HERMES_DASHBOARD_OIDC_ISSUER` / `_CLIENT_ID` / `_SCOPES` | Self-hosted OIDC provider (default scopes `openid profile email`) |
| `HERMES_DASHBOARD_PUBLIC_URL` | Legacy public URL for the deprecated standalone `hermes dashboard` / `hermes serve` only; the gateway Webapp reads `webapp.public_url` and ignores this variable |
| `HERMES_DESKTOP_REMOTE_URL` | (Desktop side) base URL of the remote Hermes gateway Webapp, e.g. `https://hermes.example.com` or `http://host:9120`. Overrides the in-app Machine URL. Set it together with `HERMES_DESKTOP_REMOTE_TOKEN`: the Desktop page and the v1.0.8 app treat the URL alone as an error, although the environment-variable page says you can still sign in from the Machine settings panel |
| `HERMES_DESKTOP_REMOTE_TOKEN` | (Desktop side) session token used with `HERMES_DESKTOP_REMOTE_URL` for non-interactive session-token auth |
| `HERMES_DASHBOARD_SESSION_TOKEN` | Token-only sign-in for secret-managed deploys |

The `HERMES_DASHBOARD_*` sign-in variables win over `config.yaml` when set non-empty. Never port-forward port `9120` to the public internet without a reverse proxy or tunnel terminating TLS.

### Platform and service overrides

These depend on the installed plugin or service; for ordinary setup use its setup flow. Keep credentials in the agent's secret store or `.env`, not in a prompt, and do not point credentialed requests at an untrusted endpoint.

| Variable | Purpose |
|----------|---------|
| `A2A_AGENT_NAME` | Agent Card display name (default: derived from the host) |
| `A2A_HOST`, `A2A_PORT` | Inbound A2A listener (default `127.0.0.1:9900`); keep it local unless authentication and network access controls are configured |
| `A2A_BEARER_TOKEN`, `A2A_PEER_TOKENS` | Shared inbound credential or per-peer credentials (separate tokens identify individual peers) |
| `A2A_ALLOW_ALL_USERS` | Allow all authenticated peers; development only |
| `A2A_PUSH_SECRET` | Signing secret for push notifications (default: the shared bearer token) |
| `A2A_HOME_CHANNEL` | Task or context ID for A2A notifications and scheduled delivery |
| `BLUEBUBBLES_WEBHOOK_URL` | Callback URL registered with BlueBubbles, e.g. HTTPS via a TLS proxy or tunnel (default: built from host/port/path) |
| `BLUEBUBBLES_WEBHOOK_PATH` | Listener path, normally `/bluebubbles-webhook` |
| `BLUEBUBBLES_HOME_CHANNEL_NAME` | Display label for the home channel |
| `BLUEBUBBLES_REQUIRE_MENTION`, `BLUEBUBBLES_MENTION_PATTERNS` | Require a wake word in groups (off by default) and customize the matching patterns |
| `BLUEBUBBLES_SEND_READ_RECEIPTS` | Mark inbound messages read (on by default); requires the Private API helper |
| `BUZZ_REPLY_IN_THREAD` | Reply in the triggering thread by default; `false` posts to the channel timeline |
| `PHOTON_NODE_BIN` | Override the Node executable for the Photon sidecar |
| `PHOTON_SIDECAR_TOKEN` | Local sidecar credential, normally generated afresh at startup |
| `QQBOT_HOME_CHANNEL_THREAD_ID` | Thread ID when the QQ delivery target is a thread |
| `QQ_MARKDOWN_SUPPORT` | Enable Markdown for bots with permission to send it |
| `SIGNAL_HOME_CHANNEL` | Default notification recipient: a number or `group:<id>` |
| `SIGNAL_REQUIRE_MENTION` | Require a group mention to reply (off by default) |
| `TEAMS_REQUIRE_MENTION` | Require a mention or reply to the bot in channels and group chats |
| `WEIXIN_SPLIT_MULTILINE_MESSAGES` | Send each line separately instead of one multi-line reply |
| `COMMANDCODE_API_KEY` | CommandCode provider credential |
| `COMMANDCODE_BASE_URL`, `COMMANDCODE_ANTHROPIC_BASE_URL` | Override the endpoint for the standard or Anthropic-compatible API |
| `META_API_KEY`, `META_MODEL_API_KEY`, `MODEL_API_KEY` | Alternative credential names for the Meta Model API; use one, not three |
| `META_BASE_URL` | Override the Meta Model API endpoint |
| `KEENABLE_API_KEY` | Optional credential for Keenable web search and page retrieval |
| `CONNECTOR_GATEWAY_URL`, `TOOL_GATEWAY_URL` | Override the trusted origins for hosted connectors / the shared tool gateway; leave unset for normal installations |
| `HERMES_ANON_API_SECRET` | Deployment-only credential for gated free-tier registration; not needed for ordinary sign-in |
| `HERMES_MOBILE_PUSH_INSTALL_KEY`, `HERMES_MOBILE_PUSH_RELAY_URL` | Mobile connector pairing credential and push relay address, normally supplied by the app; do not share the key |

## Notes

- Some variables are process-only overrides or internal bridge variables (`HERMES_DATA_DIR_SUFFIX`, `HERMES_REPO_URL`, `HERMES_UPDATE_*`, `HERMES_KANBAN_TASK`, egress-proxy variables injected into Docker sandboxes); do not put them in `.env`.
- Context compression, fallback providers (`fallback_providers`), and provider routing (`provider_routing`: `sort`, `only`, `ignore`, `order`, `require_parameters`, `data_collection`) are `config.yaml` only; there are no environment variables for them.
- Do not point `HERMES_WRITE_SAFE_ROOT` at a project directory alone: writes to `~/.hermes/skills/` or cron files then fail with `outside HERMES_WRITE_SAFE_ROOT`. List both prefixes.
- `AUXILIARY_WEB_EXTRACT_*` variables are obsolete. `HERMES_TOOL_PROGRESS` is ignored (use `display.tool_progress`); `HERMES_HUMAN_DELAY_*` are no longer read (use the `human_delay` config section).
- `TERMINAL_CWD` and `MESSAGING_CWD` are deprecated in favour of `terminal.cwd` in `config.yaml`.
- Names on the env writer's denylist (`HERMES_HOME`, `HERMES_YOLO_MODE`, `PATH`, ...) are refused by `hermes config set`.
- `HERMES_LOCAL_STT_LANGUAGE` is now only a fallback STT language hint, used when both the provider's own `language` and the global `stt.language` are empty; command backends may apply their own default (`en`).
- `HERMES_TELEGRAM_TEXT_BATCH_DELAY_SECONDS` is the grace window before flushing Telegram text over 1,024 characters (default `1.5`; shorter text keeps the adaptive 0.18/0.24-second fast paths).
- `AUXILIARY_WEB_EXTRACT_*`: `web_extract` no longer uses an auxiliary LLM (long pages are truncated deterministically). `HERMES_DESKTOP_DEV_SERVER` / `HERMES_DESKTOP_CDP_PORT` are set by `pnpm run dev` in v0.23 (was `npm run dev`); `HERMES_TUI_DIR` skips the first-launch `pnpm install`. `NOTION_API_KEY` is now listed under the Teams meeting pipeline's Notion sink, not a `notion` skill.
- v1.1.1: `HERMES_FILE_MUTATION_VERIFIER` (and the file-mutation verifier footer, `display.file_mutation_verifier`) was removed from the official pages.
- Source: https://hermesagent.com/docs/reference/environment-variables (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24; v1.0.8 -> v1.1.1 differences applied 2026-12-26)

### Migration (v0.22 -> v0.23)

Migration (v0.22 -> v0.23): the GitHub Copilot variables (`COPILOT_GITHUB_TOKEN`, `HERMES_COPILOT_ACP_COMMAND`, `COPILOT_CLI_PATH`, `HERMES_COPILOT_ACP_ARGS`, `COPILOT_ACP_BASE_URL`, `COPILOT_API_BASE_URL`) are no longer in the environment-variable reference; `GH_TOKEN` / `GITHUB_TOKEN` remain as GitHub tokens for Skills Hub, git credentials and update checks. The `CAMOFOX_*` variables are read only by the Camofox plugin, and `AGENT_BROWSER_*` are no longer read (copied into `browser.*` config on update). `HERMES_ACP_SKIP_CONFIGURED_MCP` is obsolete. `singularity` is now a plugin terminal backend.

## Related

- [Tools Reference](./tools-reference.md)
- [Toolsets Reference](./toolsets-reference.md)
- [MCP Config Reference](./mcp-config-reference.md)
