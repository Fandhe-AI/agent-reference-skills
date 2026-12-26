# Providers

LLM and model providers (upstream title: "LLM and Model Providers"): cloud APIs, self-hosted endpoints (Ollama, vLLM, SGLang, llama.cpp, LM Studio), gateways, and custom OpenAI-compatible endpoints. At least one provider must be configured.

## Signature / Usage

```bash
hermes model                       # full setup wizard (terminal, outside a session)
hermes chat --provider anthropic --model claude-sonnet-4-6
```

```yaml
model:
  provider: "anthropic"
  default: "claude-sonnet-4-6"      # `model:` is an accepted alias for `default:`
```

Inside a chat session, `/model` only switches among already-configured providers; adding a provider needs `hermes model`.

```
/model custom:qwen-2.5            # model on your custom endpoint
/model custom                     # auto-detect (queries /models; picks if exactly one loaded)
/model custom:local:qwen-2.5      # named custom provider "local" with model qwen-2.5
```

## Provider setup (provider id and credential)

| Provider | Setup |
|----------|-------|
| Nous Portal (`nous`) | `hermes model` (OAuth subscription); `hermes setup --portal` on fresh install |
| OpenAI Codex (`openai-codex`) | `hermes model`, "ChatGPT or Codex Subscription" (ChatGPT OAuth) |
| Anthropic (`anthropic`) | `hermes model` (Claude Max + extra usage credits via OAuth), `ANTHROPIC_API_KEY`, or setup-token `ANTHROPIC_TOKEN` |
| OpenRouter (`openrouter`) | `OPENROUTER_API_KEY`, or `hermes auth add openrouter --type oauth` |
| Ramp Router (`router`) | `RAMP_ROUTER_API_KEY` |
| Fireworks AI (`fireworks`) | `FIREWORKS_API_KEY` |
| NovitaAI (`novita`) | `NOVITA_API_KEY` |
| AI Gateway (`ai-gateway`) | `AI_GATEWAY_API_KEY` |
| z.ai / GLM (`zai`) | `GLM_API_KEY` |
| Kimi / Moonshot (`kimi-coding`, `kimi-coding-cn`) | `KIMI_API_KEY` / `KIMI_CN_API_KEY` |
| Arcee AI (`arcee`) | `ARCEEAI_API_KEY` |
| GMI Cloud (`gmi`) | `GMI_API_KEY` |
| Nebius Token Factory (`nebius-token-factory`) | `NEBIUS_API_KEY` |
| Actual Computer (`actual`) | `ACTUAL_API_KEY` for hosted relay; `model.base_url` for local daemon |
| MiniMax (`minimax`, `minimax-cn`, `minimax-oauth`) | `MINIMAX_API_KEY` / `MINIMAX_CN_API_KEY` / browser OAuth |
| xAI (`xai`, `xai-oauth`) | `XAI_API_KEY` / browser OAuth (SuperGrok / Premium+) |
| Qwen Cloud (`alibaba`, `alibaba-cn`) | `DASHSCOPE_API_KEY` |
| Alibaba Coding Plan (`alibaba-coding-plan`, `alibaba-coding-plan-cn`) | `ALIBABA_CODING_PLAN_API_KEY` (falls back to `DASHSCOPE_API_KEY`); the `-cn` provider uses `ALIBABA_CODING_PLAN_CN_API_KEY` first, then the shared keys |
| Alibaba Token Plan (`alibaba-token-plan`, `alibaba-token-plan-cn`) | `ALIBABA_TOKEN_PLAN_API_KEY`; the `-cn` provider uses `ALIBABA_TOKEN_PLAN_CN_API_KEY` first, then the shared key |
| Kilo Code (`kilocode`) | `KILOCODE_API_KEY` |
| Xiaomi MiMo (`xiaomi`) | `XIAOMI_API_KEY` |
| Tencent (`tencent-tokenhub`, `tencent-tokenplan`) | `TOKENHUB_API_KEY` / `TOKENPLAN_API_KEY` |
| OpenCode (`opencode-zen`, `opencode-go`) | `OPENCODE_ZEN_API_KEY` / `OPENCODE_GO_API_KEY` |
| CommandCode (`commandcode`, `commandcode-anthropic`) | `COMMANDCODE_API_KEY` |
| DeepSeek (`deepseek`) | `DEEPSEEK_API_KEY` |
| Hugging Face (`huggingface`, alias `hf`) | `HF_TOKEN` |
| Google (Google AI Ultra plan or Gemini API key) (`gemini`, `google-ai-ultra`) | `hermes model` -> `Sign in with Google (AI Ultra)` for a Google AI Ultra plan, or `GOOGLE_API_KEY` / `GEMINI_API_KEY` in `~/.hermes/.env` for a Gemini API key |
| Google Vertex AI (`vertex`) | `hermes model`; OAuth2 via service-account JSON (`VERTEX_CREDENTIALS_PATH`) or ADC |
| OpenAI API direct (`openai-api`) | `OPENAI_API_KEY`, optional `OPENAI_BASE_URL` |
| Azure AI Foundry (`azure-foundry`) | `hermes model` |
| AWS Bedrock (`bedrock`) | boto3 credential chain |
| NVIDIA Build (`nvidia`) | `NVIDIA_API_KEY` |
| Ollama Cloud (`ollama-cloud`) | `OLLAMA_API_KEY` |
| Qwen OAuth (`qwen-oauth`) | Discontinued: Qwen ended the free tier on 2026-04-15; use Alibaba Cloud (Token Plan), Alibaba Cloud (Coding Plan) or Qwen Cloud instead |
| StepFun (`stepfun`) | `STEPFUN_API_KEY`; uses the StepFun Step Plan API by default (`https://api.stepfun.ai/step_plan/v1`), set `STEPFUN_BASE_URL` only for a different StepFun endpoint |
| LM Studio (`lmstudio`) | `hermes model`, optional `LM_API_KEY` |
| Custom endpoint (`custom`) | `hermes model`, "Custom endpoint"; saved in `config.yaml` |

First-class API-key examples:

```bash
hermes chat --provider zai --model glm-5                  # GLM_API_KEY
hermes chat --provider kimi-coding --model kimi-for-coding  # KIMI_API_KEY
hermes chat --provider minimax --model MiniMax-M2.7       # MINIMAX_API_KEY
hermes chat --provider gmi --model zai-org/GLM-5.1-FP8    # GMI_API_KEY
```

Base URL overrides: `NOVITA_BASE_URL`, `GLM_BASE_URL`, `KIMI_BASE_URL`, `MINIMAX_BASE_URL`, `MINIMAX_CN_BASE_URL`, `DASHSCOPE_BASE_URL`, `XIAOMI_BASE_URL`, `GMI_BASE_URL`, `META_BASE_URL`, `TOKENHUB_BASE_URL`, `STEPFUN_BASE_URL`, `NVIDIA_BASE_URL`, `HF_BASE_URL`, `BEDROCK_BASE_URL`, `HERMES_QWEN_BASE_URL`.

## Custom endpoints and named providers

```yaml
model:
  default: your-model-name
  provider: custom
  base_url: http://localhost:8000/v1
  api_key: your-key-or-leave-empty-for-local
  # key_env: MY_PROVIDER_API_KEY  # env var holding the key (alternative to api_key)
```

Named custom providers under `providers:`:

```yaml
providers:
  local:
    api: http://localhost:8080/v1
  work:
    api: https://gpu-server.internal.corp/v1
    key_env: CORP_API_KEY
    transport: chat_completions
  anthropic-proxy:
    api: https://proxy.example.com/anthropic
    key_env: ANTHROPIC_PROXY_KEY
    transport: anthropic_messages  # for Anthropic-compatible proxies
```

Entry keys: `api` (aliases `base_url` / `url`), `name`, `key_env` / `api_key` / `key_cmd`, `transport` (`chat_completions` / `anthropic_messages` / `codex_responses`), `default_model`, `models`, `context_length`, `discover_models`, `extra_body`, `extra_headers`, `session_affinity_header`, `ssl_ca_cert` / `ssl_verify`, `catalog_provider`, `enabled: false`. `hermes doctor` flags the active entry when its `key_env` names an unset variable and it has no `api_key` or `key_cmd` to fall back on.

An entry keyed like a built-in provider (`openrouter:`, `Anthropic:`, `deepseek:`, in any case) that sets its own `api` / `base_url` is what that name means: `--provider openrouter`, `/model`, `hermes model` and the dashboard save it as `custom:openrouter` and every turn goes to your endpoint. When the entry declares a key (`api_key`, `key_env` or `key_cmd`) that key is used and the built-in's own key is never sent. An entry with no key gets the built-in's env and pooled keys only while its address is on the built-in's own host (scheme, host and port); anywhere else it sends no key. To use the built-in's key on your endpoint, name it, e.g. `key_env: DEEPSEEK_API_KEY`.

Reasoning levels a custom model accepts (a llama.cpp Qwen template, for example, takes `low`, `high` and `xhigh` and answers HTTP 400 to `medium`, Hermes' default for custom endpoints):

```yaml
providers:
  qwen-local:
    base_url: http://localhost:8080/v1
    models:
      Qwen4-35B-A3B:
        reasoning_efforts: [low, high, xhigh]
```

The legacy form `custom_providers: [{name: ..., models: {<id>: {reasoning_efforts: [...]}}}]` works the same way. Allowed values are `minimal`, `low`, `medium`, `high`, `xhigh` and `max` (anything else is ignored; `none` always stays available). A requested level the model does not list is sent as the nearest weaker declared level (`medium` -> `low`, `max` -> `xhigh`), or the weakest declared level when nothing weaker exists. The declaration is looked up per endpoint; the Desktop effort menu, its step shortcut and `/reasoning` offer only the declared levels.

Chat request compatibility overrides, set for an exact provider/model under `model_overrides` when an endpoint needs a different Chat Completions request shape:

```yaml
model_overrides:
  custom:
    my-model:
      max_tokens_param: max_tokens
      system_role: system
      prompt_cache_key: false
      stream_usage: false
      unsupported_params: [temperature, stream_options]
```

`max_tokens_param` is `max_tokens` or `max_completion_tokens`; `system_role` is `system` or `developer`; `prompt_cache_key` and `stream_usage` are booleans. `unsupported_params` removes named optional top-level request keys after merging (nested fields are not removed; required `model` and `messages` cannot be removed); request and execution middleware run afterward and can reintroduce keys. A learned stream rejection overrides `stream_usage: true`. User declarations take precedence over profile declarations; invalid values are ignored with a debug log. A matching user entry that already contains one of these keys now takes effect even if it was previously ignored.

`key_cmd` mints short-lived bearer tokens from a command that prints a token (bare or JSON with `access_token`):

```yaml
providers:
  my-gateway:
    base_url: "https://gateway.internal.example.com/v1"
    api_mode: chat_completions
    key_cmd: "my-auth-cli print-token --profile prod"
```

Together AI / Groq / Perplexity recipes, switch with `/model custom:<name>:<model>`:

```yaml
providers:
  together:
    api: https://api.together.xyz/v1
    key_env: TOGETHER_API_KEY
model:
  default: MiniMaxAI/MiniMax-M2.7
  provider: custom:together
```

## Context length detection

Resolution chain: `model.context_length` (pin, highest) then `providers.<name>.models.<id>.context_length`, persistent cache, endpoint `/models`, Anthropic `/v1/models`, OpenRouter API, Nous Portal, models.dev, fallback defaults (128K).

```yaml
model:
  default: "qwen3.5:9b"
  base_url: "http://localhost:8080/v1"
  context_length: 131072  # tokens
```

## Self-hosted server requirements

| Server | Key setup |
|--------|-----------|
| Ollama | Default context is small (under 24 GB VRAM: 4,096; 24-48 GB: 32,768; 48+ GB: 256,000). Raise with `OLLAMA_CONTEXT_LENGTH=64000 ollama serve` or Modelfile `PARAMETER num_ctx 64000`; cannot be set via the OpenAI-compatible API. Verify with `ollama ps` |
| vLLM | `--enable-auto-tool-choice --tool-call-parser <name>` (`hermes`, `llama3_json`, `mistral`, `deepseek_v3`, `deepseek_v31`, `xlam`, `pythonic`); `--max-model-len` for context |
| SGLang | `--tool-call-parser` (`qwen`, `llama3`, `llama4`, `deepseekv3`, `mistral`, `glm`); `--context-length`; defaults to 128 max output tokens (set server-side) |
| llama.cpp | `--jinja` required for tool calling; set `-c` to at least 64000 explicitly (with `-np` slots, context divides among slots) |
| LM Studio | Tool calling since 0.3.6; `lms load <model> --context-length 64000`; `hermes config set model.lmstudio_load_mode jit` (default `explicit`) |

Hermes requires at least 64,000 tokens of context for agent use; smaller windows are rejected at startup. `model.ollama_num_ctx` is honored on every local endpoint.

## Notes

- Subscription plans: Anthropic OAuth only works on Claude Max with purchased extra usage credits (base Max allowance is not consumed); Claude Pro cannot use it, use `ANTHROPIC_API_KEY`. Codex plan-quota semantics, xAI inference quota beyond X Search, are stated as not currently documented upstream; Google consumer plans other than Google AI Ultra (e.g. Google AI Pro) have no sign-in path (see the Google AI Ultra note below). xAI OAuth may return HTTP 403 for tier restrictions; switch to `XAI_API_KEY`.
- GitHub Copilot (labs plugin): the `copilot` (Copilot API) and `copilot-acp` (Copilot CLI over ACP) providers are no longer built in; they ship as the `github-copilot` labs plugin (built by Nous Research, not supported): `hermes plugins install github-copilot`. Profiles already using them (main model, fallback, auxiliary, delegation, MoA, cron) get it installed automatically by `hermes update` or at the next agent/gateway start. Sign in with `hermes auth add copilot` (device-code), or set `COPILOT_GITHUB_TOKEN`, `GH_TOKEN` or `GITHUB_TOKEN`; `gh` CLI / Copilot CLI logins are no longer read. Setup, models and env vars: https://github.com/NousResearch/hermes-labs-plugins/tree/main/github-copilot
- Codex: device code by default; `hermes auth add openai-codex --browser` or `auth.codex_login_flow: browser` uses PKCE on fixed `localhost:1455` (needs `ssh -N -L 1455:127.0.0.1:1455 user@host` over SSH). `auth.adopt_external_logins` controls automatic adoption of Codex CLI / Claude Code logins.
- Nous Portal requests carry a `client=hermes-client-v<version>` tag and prefer scoped `inference:invoke` JWTs.
- Auxiliary tasks (vision, compression, MoA) default to the main chat model (`auxiliary.*.provider: "auto"`).
- xAI: Responses API (`codex_responses` transport); `x-grok-conv-id` header enables prompt caching automatically for `x.ai` base URLs. xAI retired `grok-4-0709`, `grok-4-fast-reasoning`, `grok-4-fast-non-reasoning`, `grok-4-1-fast-reasoning`, `grok-4-1-fast-non-reasoning`, `grok-code-fast-1`, `grok-3` (all replaced by `grok-4.3`) and `grok-imagine-image-pro` (replaced by `grok-imagine-image-quality`) on 2026-05-15; `grok-4.6` and `grok-4.3` are not affected; `hermes migrate xai` (dry run) and `hermes migrate xai --apply` rewrite config.
- `LLM_MODEL` in `.env` is removed; `config.yaml` is the single source of truth. `OPENAI_BASE_URL` is honored only for `openai-api`.
- Legacy `custom_providers:` list still works and auto-migrates to `providers:` (config v12; `model` becomes `default_model`, `api_mode` becomes `transport`).
- Output-token caps (`model.max_tokens`, `HERMES_MAX_TOKENS`, `max_output_tokens` overrides) are no longer read; Hermes stops repetition loops after about 130,000 characters.
- Vision on custom models: `model.supports_vision: true` (also `providers.<name>.models.<id>.supports_vision`). `catalog_provider` lets a gateway inherit a catalogued vendor's metadata.
- Meta `muse-spark-*-contributor` tiers may train on prompts; interactive selection asks for confirmation.
- Bedrock Converse omits `inferenceConfig.maxTokens` by default for most vendors (AWS documents the omitted value as the model maximum), but for Anthropic Claude Bedrock applies 4,096 output tokens (measured: `stopReason=max_tokens` at exactly 4,096 tokens on Claude Sonnet 5.5) and thinking counts toward that; Hermes therefore sends Claude's own output ceiling on Converse, as on the Messages wire.
- Bedrock uses the Converse API; configure `bedrock.region` / `bedrock.profile` / `bedrock.guardrail`. Vertex needs the `google/` model prefix and `vertex.project_id` / `vertex.region`.
- OpenRouter shortcuts: `:nitro` (throughput) and `:floor` (price); `openrouter/pareto-code` with `openrouter.min_coding_score` (default 0.65, only sent for that model).
- WSL2: mirrored networking (`networkingMode=mirrored` in `.wslconfig`, Windows 11 22H2+) or the Windows host IP; NAT mode needs servers bound to `0.0.0.0` (Ollama `OLLAMA_HOST=0.0.0.0`, llama-server/SGLang `--host 0.0.0.0`, LM Studio "Serve on Network") and a firewall rule.
- Optional API keys: `FIRECRAWL_API_KEY` / `FIRECRAWL_API_URL`, `BROWSERBASE_API_KEY` / `BROWSERBASE_PROJECT_ID`, `FAL_KEY`, `ELEVENLABS_API_KEY`, `VOICE_TOOLS_OPENAI_KEY`, `MISTRAL_API_KEY`, `HONCHO_API_KEY`, `SUPERMEMORY_API_KEY`. Self-hosted Firecrawl: `hermes config set FIRECRAWL_API_URL http://localhost:3002`.
- Model examples in this page (model IDs such as `claude-sonnet-4-6`, `glm-5`) are copied from upstream v0.23.1 docs verbatim and are not verified against provider catalogs.
- OpenAI GPT-6.2 Astra and Sol: select `gpt-6.2-astra` or `gpt-6.2-sol` with `hermes model` under OpenAI API (API key) or OpenAI Codex (ChatGPT subscription). With no model configured, OpenAI API defaults to `gpt-6.2-sol`; Codex uses the account catalog when available, with `gpt-6-sol` as its curated offline fallback (if the plan lacks GPT-6.2, select `gpt-6-sol`). If the optional Codex app-server runtime rejects GPT-6.2 on an older binary, update the binary Hermes launches (including any explicit `model.codex_bin`) to a compatible release such as 0.169.1, or use `/model --runtime auto` and start a fresh session. Both models use Responses for tool calling, accept text and images, support reasoning efforts `low`, `medium`, `high`, `xhigh` and `max` (an explicit `none` or `minimal` is clamped to `low`). The direct API has a 1,050,000-token window, a 922,000-token input cap and 128,000 maximum output tokens; Codex uses its account catalog's window (offline defaults 272,000 for Astra and 500,000 for Sol); the opt-in `gpt-6.2-sol-900k` / `gpt-6.2-astra-900k` picker choices raise the local window to the catalog maximum (872,000 today) and there are no `-pro` variants. `/fast` supports both models (Fast: US and EU processing; Ultrafast: US only, account-gated on Codex, with a launch discount through February 28, 2027, Pacific time). Sources: https://developers.openai.com/api/docs/models/gpt-6.2-astra, https://developers.openai.com/api/docs/models/gpt-6.2-sol, https://developers.openai.com/api/docs/guides/latest-model.
- Google AI Ultra plan: Ultra subscribers sign in through `hermes model` -> Google (Google AI Ultra plan or Gemini API key) -> Sign in with Google (AI Ultra); this uses a separate monthly bonus allowance pooled across the supported Gemini release models (cached input tokens discounted, rolling monthly reset), runs under the Gemini API Unpaid Services Terms (no Zero Data Retention), sign-in grants expire every 7 days, non-Ultra plans such as Google AI Pro are not eligible, and reaching the monthly allowance pauses all supported Gemini models together (wait for reset or switch to a Gemini API key). Use a Gemini API key on a billing-enabled project for Paid Services data governance. See the Hermes Agent with Gemini guide.
- Qwen OAuth is discontinued: `qwen-oauth` reads the token file the old Qwen CLI login wrote (`~/.qwen/oauth_creds.json`) and keeps working only while an existing token is still accepted (Hermes refreshes it in place but cannot create a new login). Qwen Plus subscription logins (`~/.qwen/subscription_credentials.json`) are not supported yet. Use `alibaba-token-plan`, `alibaba-coding-plan` or `alibaba` (Qwen Cloud, `DASHSCOPE_API_KEY`).
- NVIDIA NIM: if a local NIM model is not in the models.dev catalog and supports vision, set `model.supports_vision: true`; Nemotron model issues go to the NVIDIA Nemotron developer forum.
- v1.1.1 (macOS): a Claude Code Keychain item with extra data such as MCP logins can be too large for Hermes to update safely, and Hermes leaves it intact rather than spending a single-use token it cannot save. If Claude Code renews the login during that check, Hermes can use the new credentials when it can verify the same account; otherwise renew the login in Claude Code on that Mac and retry, or use `hermes auth add anthropic` for a separate login.
- Source: https://hermesagent.com/docs/integrations/providers (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24; v1.0.8 -> v1.1.1 differences applied 2026-12-26)

### Migration (v0.22 -> v0.23)

- `copilot` / `copilot-acp` providers moved out of core into the `github-copilot` labs plugin and were removed from the built-in provider table and the fallback "Supported providers" list; `hermes auth add copilot` replaces `gh auth token` / Copilot CLI session pickup, and the in-page Copilot token-type, API-routing and `HERMES_COPILOT_ACP_COMMAND` / `HERMES_COPILOT_ACP_ARGS` documentation was dropped (refer to the plugin docs).
- Context-length example now reads "smaller through some resellers and aggregators" instead of citing 128K on GitHub Copilot for `claude-opus-4.6`.
- The OpenCode `x-opencode-session` header list no longer mentions skills-hub lookups (the `auxiliary.skills_hub` task is gone, see Fallback Providers).

### Migration (v0.23 -> v1.0)

- Built-in keys and same-named entries: earlier releases sent the built-in's env key (for example `DEEPSEEK_API_KEY`) to a key-less `providers.deepseek` entry on any address; now that key stays on the built-in's own host. If such an entry now gets `401`, add `key_env: DEEPSEEK_API_KEY` (your provider's variable) to the entry; Hermes logs one warning per entry naming the remedy. Pooled keys added before addresses were recorded belong to the built-in's own address; to use one on the entry's host, re-add it with `hermes auth add custom:<name>` while the entry is configured (a bare `hermes auth add <name>` targets the built-in provider's pool; see credential-pools.md).
- Google: consumer Gemini plans had no sign-in path in v0.23; Google AI Ultra sign-in is new.
- Qwen OAuth free tier discontinued (see above).

### v1.0.8 additions

- Google Gemini (`gemini`, aliases `google`, `google-gemini`, `google-ai-studio`; and `google-ai-ultra`) is provided by the official `google` plugin. New installs get it by default and existing Gemini users are migrated automatically; if it is missing, run `hermes plugins install google`.

## Related

- [Provider Routing](./provider-routing.md)
- [Fallback Providers](./fallback-providers.md)
- [Credential Pools](./credential-pools.md)
- [Nous Portal](./nous-portal.md)
- [Integrations Overview](./overview.md)
