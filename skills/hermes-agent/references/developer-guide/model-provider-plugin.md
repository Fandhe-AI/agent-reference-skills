# Model Provider Plugins

Model provider plugins declare an inference backend (OpenAI-compatible, Anthropic Messages, Codex-style Responses, Bedrock-native) that Hermes routes `AIAgent` calls through. Every built-in provider ships as one; third parties drop a directory under `$HERMES_HOME/plugins/model-providers/` with zero repo changes.

## Signature / Usage

```python
# plugins/model-providers/acme-inference/__init__.py
from providers import register_provider
from providers.base import ProviderProfile

acme = ProviderProfile(
    name="acme-inference",
    aliases=("acme",),
    display_name="Acme Inference",
    description="Acme — OpenAI-compatible direct API",
    signup_url="https://acme.example.com/keys",
    env_vars=("ACME_API_KEY", "ACME_BASE_URL"),
    base_url="https://api.acme.example.com/v1",
    auth_type="api_key",
    default_aux_model="acme-small-fast",
    fallback_models=("acme-large-v3", "acme-medium-v3", "acme-small-fast"),
)

register_provider(acme)
```

```yaml
# plugins/model-providers/acme-inference/plugin.yaml
name: acme-inference
kind: model-provider
version: 1.0.0
description: Acme Inference — OpenAI-compatible direct API
author: Your Name
```

Overridable hooks (subclass `ProviderProfile`):

```python
class AcmeProfile(ProviderProfile):
    def prepare_messages(self, messages): return messages
    def build_extra_body(self, *, session_id=None, **context) -> dict: return {}
    def build_api_kwargs_extras(self, *, reasoning_config=None, **context): return {}, {}
    def fetch_models(self, *, api_key=None, base_url=None, timeout=8.0) -> list[str] | None: ...
    def fetch_account_usage(self, *, api_key=None, base_url=None): return None
    def create_client(self, **client_kwargs): return None
```

## Options / Props

`ProviderProfile` fields (full definition in `providers/base.py`):

| Field | Type | Purpose |
|-------|------|---------|
| `name` | str | Canonical id; matches `model.provider` and `--provider` |
| `aliases` | tuple[str, ...] | Alternative names |
| `api_mode` | str | `chat_completions` \| `codex_responses` \| `anthropic_messages` \| `bedrock_converse` |
| `display_name`, `description`, `signup_url` | str | Picker and first-run setup text |
| `hidden` | bool | Pre-release: off discovery surfaces until `listed()` is true (resolution by name never gated) |
| `env_vars` | tuple[str, ...] | API-key env vars in priority order; final `*_BASE_URL` entry is the base-URL override |
| `base_url`, `models_url` | str | Default endpoint and optional catalog URL (falls back to `{base_url}/models`) |
| `supports_streaming` | bool \| None | `None` (default) preserves transport defaults; `True` opts streaming-capable `external_process` clients into host streaming; `False` disables provider streaming. ACP URLs and session-level streaming disables still take precedence. Only opt in when the client implements the selected API mode's streaming contract, including cancellation and cleanup |
| `auth_type` | str | `api_key` \| `oauth_device_code` \| `oauth_external` \| `aws_sdk` \| `external_process` \| any plugin-defined value (login is then provider-owned) |
| `auth_handler`, `refresh_credential` | Callable \| None | Provider-owned `hermes auth add/status/logout/refresh` and pooled-token rotation |
| `classify_api_error` | Callable \| None | Provider-scoped error classification override |
| `fallback_models` | tuple[str, ...] | Curated list when live catalog fetch fails |
| `supports_vision` | bool | API accepts images inside tool-result messages |
| `model_capabilities` | dict[str, dict] | Per-model `supports_reasoning`, `supports_vision`, `supports_tools`, `context_window`, `model_family` |
| `default_headers` | dict[str, str] | Sent on every request (e.g. an `Editor-Version` header an IDE-subscription API requires); also forwarded by the default `fetch_models()` catalog request. A value costly to compute at import (a User-Agent carrying the release) can be deferred with `providers.base.LazyHeaders({"User-Agent": lambda: hermes_user_agent("MyAgent")})`, a `dict` whose callable values run on first read (`hermes_user_agent` is in `hermes_cli.version_info`) |
| `fixed_temperature` | Any | `None` = caller's value; `OMIT_TEMPERATURE` = do not send |
| `default_max_tokens` | int \| None | Provider-level cap |
| `unsupported_response_formats` | tuple | `response_format` types omitted from auxiliary requests |
| `default_aux_model` | str | Cheap model for auxiliary tasks |
| `process_command`, `process_args`, `process_command_env_vars`, `process_args_env_var`, `login_args`, `login_dir_env_var` | — | External-process (ACP) launch and sign-in description |
| `native_reasoning_details_type` | str \| None | Namespaced `<provider>.native_assistant` carrier forwarded only to its declaring profile |

Auth types:

| `auth_type` | Meaning |
|-------------|---------|
| `api_key` | Static API key in env var (most providers) |
| `oauth_device_code` | Device-code OAuth flow |
| `oauth_external` | User signs in elsewhere, tokens land in `auth.json` (Qwen Portal is legacy: reads `~/.qwen/oauth_creds.json` from older Qwen CLI versions) |
| *plugin-defined* | Any other value: login and refresh are provider-owned (`auth_handler`, `refresh_credential`, the credential hooks); `registry_auth_type` names the auth-registry row when it differs. E.g. `copilot` in the `github-copilot` labs plugin (https://github.com/NousResearch/hermes-labs-plugins/tree/main/github-copilot) |
| `aws_sdk` | AWS SDK credential chain (`bedrock` plugin only) |
| `external_process` | Auth handled by a subprocess the agent spawns (ACP); out-of-tree ACP plugins (e.g. `copilot-acp` in the `github-copilot` labs plugin) |

Declarative PKCE: `OAuthPKCEConfig(client_id, authorize_url, token_url, scopes, redirect_port, ...)` from `hermes_cli.auth_oauth_pkce_plugin` with `pkce_auth_handler(cfg)` / `pkce_refresh_credential(cfg)`; optional `audience`, `extra_authorize_params`, `extra_token_params`, `redirect_path`, `timeout_seconds`, `label`, `allowed_hosts`, `token_request`.

## Notes

- Discovery (lazy on first `get_provider_profile()` / `list_providers()`): bundled `plugins/model-providers/<name>/`, then user `$HERMES_HOME/plugins/model-providers/<name>/` (picked up without restart), then installed plugins declaring `kind: model-provider`, then legacy `providers/<name>.py`. `register_provider()` is last-writer-wins, so user plugins override bundled ones; user plugins are per profile home.
- A simple `api_key` profile auto-wires credential resolution, `--provider`, `/model`, the `hermes model` picker, `hermes doctor`, `hermes setup`, URL reverse-mapping, auxiliary model, runtime resolution and the chat-completions transport.
- A user override of a built-in name also rewrites the `PROVIDER_REGISTRY` row (`base_url` to `inference_base_url`, non-URL `env_vars` to `api_key_env_vars`, final `*_BASE_URL` to `base_url_env_var`); `kimi-coding`, `kimi-coding-cn`, `zai` keep bespoke resolution (`copilot` removed from this list in v0.23.1).
- `model_capabilities` precedence: user `model_overrides.<provider>.<model>` > plugin declaration > catalog > `_default`; restart Hermes after editing.
- `api_mode` selection order: user `model.api_mode`, OpenCode per-model dispatch, URL auto-detection, profile `api_mode`, default `chat_completions`. Register your own dialect with `agent.transports.register_transport("mydialect", MyDialectTransport)`.
- `fetch_account_usage` runs under a 10 s deadline (`PLUGIN_USAGE_HOOK_DEADLINE_S`); built-in usage fetchers always take precedence. Return a `hermes_sdk.models.AccountUsage` or the shared `agent.account_usage.AccountUsageSnapshot`.
- `auth_handler(action, args)` with actions `add` / `status` / `logout` / `refresh`: truthy = handled, falsy = built-in path; a non-api-key profile without `auth_handler` makes `hermes auth add <name>` fail with "ships no auth_handler". `refresh_credential(entry)` returns rotated values or `None`; raise `AuthError(..., relogin_required=True)` for a dead grant (row marked DEAD); other exceptions are transient. It runs under the shared `auth.json` lock and a peer's rotation is adopted first.
- `classify_api_error(error, *, status_code, error_code, message, body, model)` returns `{"reason": ..., "retryable", "should_compress", "should_rotate_credential", "should_fallback", "error_context"}` or `None`.
- `model-providers` is the folder from step 2, so `hermes plugins install` refuses a plugin whose own name is `model-providers` (any letter case), except a re-install of an existing install of that name from its recorded source.
- Updates reach a running process: `hermes plugins update`, the dashboard and Desktop update, and the gateway's auto-apply tick end in a forced plugin sweep that re-scans the agent's provider plugins. A plugin whose tree changed (its catalog pin in `.hermes-catalog.json`, else mtimes of its Python files and manifest) is dropped whole (package and submodules) and imported again; new requests use it, a client already built keeps its objects.
- Keep the test `HERMES_HOME` (e.g. `$HOME/hermes-plugin-test`) out of `~/.hermes/cache/scratch` and other age-cleaned temp directories: a running Hermes imports your plugin from a copy under the Hermes root's `runtime/provider-plugins/`, and a cleaner that deletes it makes later imports fail until restart.
- Multiplexed processes: steps 2 and 3 of discovery are per profile home; one process serving several profiles (the multiplex gateway a local Desktop attaches to, a `hermes serve` backend) resolves the plugins of whichever profile's `$HERMES_HOME` is bound at lookup time, so install the plugin in every profile that should use it (`hermes -p <profile> plugins install ...`).
- External-process (ACP) providers: the `copilot-acp` provider in the `github-copilot` labs plugin (https://github.com/NousResearch/hermes-labs-plugins/tree/main/github-copilot) is an out-of-tree worked example (v0.23.1; it was in-tree at `plugins/model-providers/copilot-acp/` in v0.22.2). Optional hooks `setup_status(**kwargs)`, `discover_models(**kwargs)`, `cancel(self)`, `model_aliases`, `get_model_context_length(model)`, `get_usage_cost(model, usage)`; `HERMES_SKIP_TRANSPORT_WRAP` / `HERMES_SKIP_ASYNC_WRAP` class attributes for complete async-safe clients.
- Pip distribution: entry point group `hermes_agent.plugins`; opt-in via `plugins.enabled`; lowest precedence (bundled and `$HERMES_HOME` profiles of the same name win).
- Testing: point `HERMES_HOME` at a scratch directory, then `hermes -z "hello" --provider my-provider -m some-model`; verify via `hermes doctor`.
- Reference plugins: `openrouter`, `gemini`, `kimi-coding`, `qwen-oauth`, `nous`, `custom`, `bedrock`.
- v1.1.1: `register_provider` is deprecated for new Python plugins; use `plugin.provider(...)` or `plugin.model_provider(factory)` with `ModelProvider` or `ProviderProfile` (see the [Python SDK guide](./python-sdk-guide.md)). Existing plugins keep loading, and this page documents their API.
- v1.1.1 profile fields: `request_timeout_seconds` / `stale_timeout_seconds` (default `None`) give defaults for `providers.<name>.request_timeout_seconds` / `stale_timeout_seconds`; the user's setting wins (and a run budget caps the stale timeout).
- Source: https://hermesagent.com/docs/developer-guide/model-provider-plugin (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24; v1.0.8 -> v1.1.1 differences applied 2026-12-26)

### Migration (v0.22 -> v0.23)

- `auth_type="copilot"` is no longer a built-in value; GitHub Copilot moved out of tree to the `github-copilot` labs plugin (`copilot` plugin-defined auth type, `copilot-acp` provider). Any non-built-in `auth_type` is now plugin-defined and provider-owned.
- `agent.copilot_acp_client.CopilotACPClient` is a deprecated alias of `agent.acp_client.ACPClient` with the old GitHub Copilot launch defaults. The module keeps its whole former surface for listed catalog plugins pinned to it (`ACP_MARKER_BASE_URL`, its former private helpers, `subprocess` for `Popen` patching); the first access of any of its names warns once per process. Subclass `ACPClient` instead (set `placeholder_model` to your own placeholder id). The alias stays for at least two minor releases.
- `copilot` was removed from the list of built-in providers with bespoke credential resolution and registry mirroring exclusions (`kimi-coding`, `kimi-coding-cn`, `zai` remain).

### Typed model declarations: `ModelProvider` (new in v1.0.8)

For an OpenAI-compatible endpoint or a command-line provider. The declaration registers with the same discovery and alias rules as `register_provider`; existing `ProviderProfile` plugins do not need to change.

```python
from providers import ApiEndpoint, ExternalProcess, ModelProvider

ModelProvider(
    name="example-http",
    transport=ApiEndpoint("https://api.example.com/v1", env_vars=("EXAMPLE_API_KEY",)),
).register()

cli = ModelProvider(
    name="example-cli",
    transport=ExternalProcess(command="example", args=("--stdio",), login_args=("login",)),
)
cli.register()
```

- Hermes resolves endpoint keys and command overrides. The default process transport uses `ACPClient` and its existing subprocess environment policy; for a different wire protocol, supply `client=` on `ExternalProcess`. Isolated discovery accepts the built-in ACP transport; a plugin-supplied client factory requires in-process loading.
- `ModelProvider` fields: `name`, `transport`, `aliases`, `display_name`, `models` (the curated fallback list), `supports_streaming`. `ExternalProcess` fields: `command`, `args`, `command_env_vars`, `args_env_var`, `login_args`, `login_dir_env_var`, `auth_handler`, `client`.
- The default ACP client uses the CLI's own login. Pooled accounts require a `client=` factory that applies the selected login reference; to sign in from Desktop, also declare `login_dir_env_var`, `login_args` and an `auth_handler` (`login_dir_env_var` without `client`, `login_args` or `auth_handler` raises `ValueError`).
- In that handler, `cli.logins()` opens the current profile's account list: `add(reference, *, label, kind, login_dir="", priority=None)`; `logins()` and `find(login_id)` return account metadata without the reference; `sign_out(login_id, message)` takes a row out of rotation; `reinstate(login_id)` makes it eligible again. Reopen the handle after a profile change.

### Public ACP client: `agent.acp_client.ACPClient`

For an agent CLI that speaks the Agent Client Protocol on stdio, return an `ACPClient` (or a subclass) from `create_client` instead of writing your own shim. It is an OpenAI-client facade (`client.chat.completions.create(...)`, streaming included) that starts one short-lived ACP session per request, applies the requested model over ACP (`session/set_config_option`, else `session/set_model`), forwards Hermes' tools as a prompt-level bridge, answers `fs/read_text_file` / `fs/write_text_file` inside the session cwd with Hermes' file-safety rules, cancels permission requests, and lists the session's models with `list_models(timeout_seconds=...)`. It already declares both `HERMES_SKIP_*` attributes.

```python
from agent.acp_client import ACPClient

class MyAgentClient(ACPClient):
    default_command = "myagent"            # used only when the caller passes no command/args
    default_args = ("--acp",)
    command_env_vars = ("MYAGENT_ACP_COMMAND",)
    args_env_var = "MYAGENT_ACP_ARGS"
    marker_base_url = "acp://myagent"
    placeholder_model = "myagent-acp"      # "session default": never sent as a model selection
    label = "MyAgent ACP"                  # product name in errors and logs
    auth_required_hint = "Run `myagent login`, then retry."  # optional: added to ACP's auth-required error (-32000)

    def model_entry_disabled(self, entry):  # optional: vendor _meta marking a model unavailable
        return False

    def early_exit_error(self, stderr_text):  # optional: friendlier error for a known crash banner
        return None

class MyAgentProfile(ProviderProfile):
    def create_client(self, **client_kwargs):
        return MyAgentClient(**client_kwargs)
```

Keep the class attributes in step with the profile's `process_*` fields. Override `_handle_server_message(msg, *, process, cwd, text_parts, reasoning_parts, allow_file_requests=True)` to render extra `session/update` kinds (call `super()` for the rest). `hermes_cli.auth.resolve_external_process_provider_credentials(name)` returns the resolved `command`/`args`/`base_url` for a `fetch_models()` probe. The `process_command_env_vars` and `process_args_env_var` names are executable authority: Hermes' generic env writers (dashboard, MCP and connector installs, `save_env_value`) refuse them, so set them in `.env` or the shell.

### Public helpers for native Gemini reasoning

A provider on the native Gemini wire (`generateContent`) maps the reasoning config with these, so its efforts follow the same per-model rules as the built-in `gemini` provider.

| Helper | What it does |
|---|---|
| `agent.reasoning_effort.gemini_thinking_config(model, reasoning_config)` | Native camelCase `thinkingConfig` for a Hermes reasoning config, or `None` for a non-Gemini model or no reasoning config |
| `agent.reasoning_effort.clamp_effort(effort, supported, overrides=None)` | Clamps an effort onto a declared level tuple: unchanged when supported, else the nearest weaker level |
| `agent.reasoning_effort.bare_gemini_model_id(model)` | The model id the native Gemini client sends (`gemini/` and `google/` prefixes stripped) |

### Several logins in one agent (credential pool)

An agent CLI keeps its login outside Hermes, so by default one agent means one login. To let a user put several logins in one agent, ship an `auth_handler` whose `add` step stores one credential-pool row per login (`agent.credential_pool.load_pool(name).add_entry(PooledCredential(...))`); the row's `access_token` names that login to your CLI. Core then calls `create_client(api_key=<row>, command=..., args=...)` with a pooled row (selection follows `credential_pool_strategies`); an error with `status_code = 429` benches the row and the next request rotates (`402` rotates at once); `status_code = 401` with `body = {"type": "invalid_token"}` takes the row out of rotation until `hermes auth reset <name> <row>`. Rows are per agent; rotation happens between requests, so a client keeps one login for its whole life. See the official page for the full table.

### External-process sign-in from Desktop and prompt-cache spec (new in v1.0.8)

- A profile that declares `login_args` gets a **Sign in** button on its Desktop card. The gateway runs `<binary> <login_args>` on its own machine with the profile's scrubbed environment plus its `login_env()` assignments, sets `BROWSER` to a recorder so the CLI opens no browser there, and relays to the app the URL the CLI prints and the one it hands `BROWSER`. The app opens the second when the gateway is the same computer, else the first, and types a code the user pastes into the CLI's stdin. The CLI's exit status completes the sign-in; Hermes never reads its tokens.
- With `login_dir_env_var`, **Add another account** runs the same login against a fresh `<HERMES_HOME>/cli-logins/<provider>/account-N` directory, then calls `auth_handler("add", args)` with `args.api_key` set to that directory and `args.keep_profile_login = True` (a handler whose first pooled row would replace the profile's own login should add that login as a row first). Core stores the directory on the row as `login_dir` (a handler may set it itself for rows added from the terminal). A row with one can be signed in again from Desktop, and removing a row deletes a directory under `cli-logins/`.
- A CLI that places its own `cache_control` markers (as Claude Code does) should declare `prompt_cache_spec` from its upstream's cache contract and report the reply's tier split in the usage it returns. Otherwise the prompt-cache clock cannot see the spec, gives the route no expiry estimate, and never offloads history for it on the clock. Declare it after construction (`profile.prompt_cache_spec = "anthropic_spec"`) when the plugin must also load on a Hermes that predates the field.

### Public helpers for a `model_setup_flow`

| Helper | What it does |
|---|---|
| `hermes_cli.model_setup.persist_model_selection(model, provider, *, base_url=None, api_mode=None)` | Writes the `model:` section (`provider`, then `base_url` / `api_mode` when given), scrubs inline endpoint credentials, saves `config.yaml` and deactivates the previously active OAuth provider. Returns the saved section. |
| `hermes_cli.model_setup.note_setup_failure(failure_class)` | Records why the flow ended without a pick (`"auth"`, `"no_models"`, ...) for the opt-in provider-setup metric; a no-op outside a tracked flow. |
| `agent.secret_scope.secret_source_label(name)` | `" (from Bitwarden)"`-style suffix naming the secret-source plugin that supplied env var `name`; `""` for `.env` / shell values. |

### ProviderProfile fields and hooks (official list, v1.0.8)

The fields and hooks that the official page lists, in declaration order. The page calls the list complete, but `providers/base.py` at v1.0.8 declares more, for example `secret_env_vars` (environment variable names that hold the provider's secrets, stripped from every spawned subprocess), `serves_cli_logins`, `disconnect_account` and `single_use_refresh_token`; read the source before you rely on a field being absent. Names ending in `()` are methods to override in a subclass; the rest are dataclass fields (a few, such as `picker_catalog` and the device-login callables, take a callable). Endpoint-keyed hooks (`client_headers`, `request_headers`, `max_tokens_param`) receive the request's `base_url` and return `None` / `{}` for an endpoint that is not yours; the `responses_*` and `message_carrier_*` fields and the reasoning-replay hooks apply only on hosts the profile lists in `hostnames`. Hot-path hooks must be pure and cheap (no I/O) unless the meaning says otherwise.

| Name | Meaning | Default |
|---|---|---|
| `name` | Canonical provider id (`model.provider`, `--provider`) | required |
| `api_mode` | Static wire protocol; `api_mode_for_model()` can vary it per model | `"chat_completions"` |
| `aliases` | Alternative names `get_provider_profile()` resolves | `()` |
| `display_name` | Human label in pickers | `""` |
| `description` | Picker subtitle | `""` |
| `signup_url` | Shown during setup | `""` |
| `hidden` | Pre-release: kept off discovery surfaces until `listed()` is true; resolution by name still works | `False` |
| `env_vars` | API-key env vars in priority order; a final `*_BASE_URL` entry is the base-URL override | `()` |
| `base_url` | Default inference endpoint | `""` |
| `models_url` | Explicit models endpoint (else `{base_url}/models`) | `""` |
| `auth_type` | `api_key` \| `oauth_device_code` \| `oauth_external` \| `external_process` \| `aws_sdk` \| plugin-defined | `"api_key"` |
| `supports_streaming` | `None` keeps transport defaults, `True` opts a process client into streaming, `False` disables it | `None` |
| `supports_health_check` | `False`: `hermes doctor` skips the `/models` probe | `True` |
| `supports_model_listing` | `False`: `fetch_models()` returns `None` without a network call | `True` |
| `auth_handler` | Provider-owned `hermes auth add\|status\|logout\|refresh <name>`; truthy return = handled | `None` |
| `refresh_credential` | Rotates a pooled OAuth row and returns the rotated fields | `None` |
| `classify_api_error` | Error classification for this provider's failures, before the built-in pipeline | `None` |
| `supports_vision` | API accepts images inside tool-result messages | `False` |
| `supports_vision_tool_messages` | API accepts list-type (multipart) tool message content | `True` |
| `supports_prompt_cache_key` | Chat Completions endpoint documents `prompt_cache_key` | `False` |
| `prompt_cache_spec` | Cache spec (`"anthropic_spec"`/`"openai_spec"`) of a route whose own runtime places the cache markers, so Hermes' payload carries none (Claude Code behind an external process). The cache clock applies it to the route's marker-less requests and gives the route that spec's expiry even when its base URL reads as local (`process://<name>`). On a marker-less Anthropic route only a reply's `usage.cache_creation` split proves a tier. `None`: markers mean Anthropic spec, none OpenAI spec, and a local URL never expires on the clock | `None` |
| `native_reasoning_details_type` | Namespaced `<provider>.native_assistant` reasoning carrier only this profile receives | `None` |
| `process_command` | External-process default binary | `""` |
| `process_args` | External-process default argv tail | `()` |
| `process_command_env_vars` | Env vars overriding the binary, in priority order | `()` |
| `process_args_env_var` | Env var overriding argv (shlex-split) | `""` |
| `fallback_models` | Curated picker list when the live fetch fails | `()` |
| `model_aliases` | Short name → model id; `/model <alias>` resolves here first | `{}` |
| `hostname` | Base hostname for URL → provider reverse mapping (derived from `base_url` when empty) | `""` |
| `default_headers` | Headers on every request and on the default catalog fetch | `{}` |
| `fixed_temperature` | `None` = caller's value; `OMIT_TEMPERATURE` = never send temperature | `None` |
| `default_max_tokens` | Provider-level max_tokens cap | `None` |
| `unsupported_response_formats` | `response_format` types auxiliary requests omit | `()` |
| `default_aux_model` | Cheap model for auxiliary tasks; empty = main model | `""` |
| `model_capabilities` | Per-model metadata in the `model_overrides` schema | `{}` |
| `account_card` | Accounts-tab card overrides `{name, flow, cli_command, docs_url}` (Desktop/dashboard) | `{}` |
| `account_status` | Live status for that card; subprocess- and network-free | `None` (`auth.get_auth_status(name)`) |
| `start_device_login` | In-app device-code sign-in: returns `{user_code, verification_url, expires_in, interval, state}` | `None` |
| `poll_device_login` | One poll of that login: `{status, interval?, credential?, message?}` | `None` |
| `save_device_login` | Persists the approved credential (core calls it in the session's profile scope) | `None` |
| `model_setup_flow` | The provider's own `hermes model` step (credential prompt, catalog, persist) | `None` (generic flow for `auth_type`) |
| `setup_reasoning_efforts` | Effort levels the setup picker offers for a model; `()` = no reasoning control | `None` (generic ladder) |
| `fetch_account_usage()` | `/usage` snapshot when no built-in usage fetcher owns the provider | `None` |
| `resolve_aux_model()` | Live cheap-model id for auxiliary tasks; cached, never raises | `""` (use `default_aux_model`) |
| `get_hostname()` | Provider hostname for URL detection | `hostname`, else from `base_url` |
| `prepare_messages()` | Message preprocessing after codex sanitization, before the developer-role swap | pass-through |
| `build_extra_body()` | Provider-specific `extra_body` fields | `{}` |
| `default_reasoning_config()` | Reasoning config sent when `agent.reasoning_effort` is unset | `None` |
| `build_api_kwargs_extras()` | `(extra_body_additions, top_level_kwargs)` split | `({}, {})` |
| `build_client_kwargs_extras()` | OpenAI-client kwargs defaults (explicit settings win; no I/O) | `{}` |
| `default_vision_model()` | Provider's default vision model id | `None` |
| `get_model_context_length()` | Provider-qualified context bound; explicit user overrides win | `None` |
| `get_usage_cost()` | `hermes_sdk.models.UsageCost` (or `CostResult`) from canonical usage (estimates are never `actual`) | `None` |
| `get_max_tokens()` | Per-model max_tokens cap when the user set none | `default_max_tokens` |
| `supported_reasoning_efforts()` | Effort vocabulary for a model: `None` unknown, `()` none, tuple = clamp; no I/O | `None` |
| `api_mode_for_model()` | Wire this provider serves a model on; `api_key` given only at resolution time | `None` (static `api_mode`) |
| `client_headers()` | Default headers for a client built for `base_url` (`has_images` for image requests) | `None` (static `default_headers`) |
| `request_headers()` | Per-request `extra_headers` for `base_url`; `user_initiated` on a turn's first call | `{}` |
| `max_tokens_param()` | `"max_completion_tokens"` or `"max_tokens"` for `base_url` | `None` (core heuristic) |
| `listed()` | Whether discovery surfaces may offer the provider | `True` unless `hidden` with no pool row |
| `create_client()` | Provider-specific client object (ACP shim, native SDK) | `None` (standard client) |
| `setup_status()` | External-process login state `{available, logged_in, plan, detail, login_command}` | `None` |
| `discover_models()` | External-process live picker `[{id, label, note}]` without inference | `None` (`fallback_models`) |
| `fetch_models()` | Live model ids | GET `{models_url or base_url}/models` |
| `hostnames` | Hosts (and subdomains) serving this API, so a `custom` endpoint or aux client there is recognised | `()` |
| `metadata_hostnames` | Hosts identifying this catalog for model metadata only (other credentials) | `()` |
| `models_dev_id` | models.dev provider id when it differs from `name` | `""` |
| `live_context_length()` | Context window from the live, credentialed catalog; after the persistent cache | `None` |
| `normalize_model_id()` | Provider-native id for a model (aliases, catalog repair) | `None` (generic normalization) |
| `ambient_credentials` | Credentials are ambient: never auto-detected; aux fallback skips unless configured | `False` |
| `resolve_api_key_secret()` | Provider-owned `(runtime_api_key, source)` | `None` (env/pool ladder) |
| `runtime_base_url(*, api_key, default, env_url)` | Credential-derived endpoint, or `None` to defer to the bundled profile, then env/default routing. Credential-pool env seeding and turn-boundary refresh use it for selected bundled providers; re-registering a bundled provider without overriding it retains its bundled routing | `None` (bundled profile, then env or default) |
| `prepare_pool_entry()` | Turns the selected pool row's secret into the runtime key | the secret as-is |
| `seed_pool_credentials(suppressed_sources, explicitly_configured)` | Pool rows `{source, access_token, base_url, label}` the provider seeds itself, skipping sources in `suppressed_sources` (plain values, so it works under `plugins.isolation: host`); overriding it replaces generic env seeding (return `[]` for none) | not overridden = generic env seeding |
| `remove_credential_source()` | `hermes auth remove`: `(sources_to_suppress, hints)` | `None` (generic removal) |
| `refresh_runtime_credentials()` | Re-mints `(api_key, base_url)` on `unauthorized` \| `stale` \| `auxiliary_unauthorized`; error path only | `None` |
| `is_stale_credential_error()` | A non-auth error really means the credential went stale (pure) | `False` |
| `credential_refresh_notice()` | Status line after a successful runtime refresh | `""` (generic wording) |
| `request_rejection_hint()` | User-facing lines for an endpoint's hard rejection of any route | `()` |
| `external_auth_evidence()` | Subprocess-free `(verified, source)` login evidence for an external CLI | `None` (binary resolves) |
| `missing_credentials_hint()` | One sentence appended to every "No usable credentials found" message (runtime resolution, CLI and Desktop readiness), e.g. the provider's sign-in command | `None` |
| `missing_command_hint()` | External-process providers: the next step when `process_command` resolves nowhere (chat replies, `hermes model`), e.g. the CLI's install command; pure | `None` ("Install it") |
| `login_env()` | External-process providers: env assignments the CLI's own sign-in needs for this profile's login (e.g. its config directory); sign-in hints show them before the binary and `hermes model` runs the login with them; pure | `{}` |
| `responses_replay_item_ids` | Replayed Responses `message` items keep their `id` | `True` |
| `responses_prompt_cache_key` | The Responses body carries `prompt_cache_key` | `True` |
| `responses_issuer_kind` | Persisted issuer stamp for encrypted reasoning minted here | `""` (URL-derived) |
| `responses_trusts_completed_status` | `False`: a reasoning-only `completed` response continues | `True` |
| `responses_native_compaction` | `False`: never send `context_management` | `True` |
| `responses_profile_reasoning` | `True`: `reasoning` = `reasoning_payload()` + summary, no `include` | `False` |
| `message_carrier_opaque` | Top-level assistant key of an opaque reasoning blob (latest streamed wins) | `""` |
| `message_carrier_text` | Top-level assistant key of readable reasoning text (streamed parts concatenate) | `""` |
| `replays_tool_call_signatures` | Tool calls keep Gemini `extra_content` signatures | `False` |
| `reasoning_payload()` | Verbatim `reasoning` object for a model (catalog-clamped) | `None` |
| `replay_message_carriers()` | Captured `message_carrier_*` values to put back on a replayed assistant message | `{}` |
| `replays_function_thought_signature()` | Replayed tool calls keep `function.thought_signature` | `False` |
| `picker_catalog` | `(force_refresh) -> list`: the provider's own model-picker catalog, tried before the generic fetch | `None` |
| `prompt_cache_max_ttl` | Longest prompt-cache tier the route really keeps (`"5m"`/`"1h"`); Hermes never asks for, or believes, more (`None` leaves a `1h` ask on an Anthropic-wire gateway unproven, so it is never warmed or compacted on). Config `prompt_caching.route_ttl_ceilings` overrides it | `None` |
| `login_args` | External-process CLI's own sign-in, as an argv tail after the resolved binary; sign-in hints show it | `()` |
| `login_dir_env_var` | Env var naming a directory the CLI keeps one login in (e.g. `CLAUDE_CONFIG_DIR`); lets Desktop add more accounts | `""` |
| `relay_aware_catalog` | `True`: the catalog source runs when `model.base_url` differs from `base_url` (a first-party plan or regional host) instead of core's relay probe; it lists what that endpoint serves, and for a host the provider does not run returns its curated list or `None` without sending the credential to its own host | `False` (core probes the configured URL and otherwise serves the curated list) |
| `static_models` | Curated ids answered as this provider's row of the static catalog (looked up per profile home, never copied into the shared table) | `()` |
| `catalog_credential_files` | Credential files whose mtime joins every cached catalog's fingerprint | `()` |
| `probe_models()` | `(ids or None, probed_url, resolved_base_url)` for a `/models` probe this provider answers | `None` (generic HTTP probe) |
| `invalidate_catalog_cache()` | Drops in-process catalog memos (`/model --refresh`) | no-op |
| `picker_after` | Provider slug this row follows in the provider list | `""` (appended) |
| `picker_group` | `(group_id, label, description)`: folds same-group rows in interactive pickers | `()` |
| `catalog_aliases` | `aliases` also normalize in the model catalog | `False` |
| `aggregator` | Catalog re-exposes many vendors' models | `False` |
| `provider_overlay` | HermesOverlay fields for the models.dev-keyed definition | `{}` |
| `overlay_aliases` | Extra names normalizing to the `provider_overlay` definition | `()` |
| `registry_auth_type` | Auth-registry row `auth_type` when credential resolution differs from the setup flow | `""` (`auth_type`) |
| `base_url_env_var` | Env var overriding `base_url` on the registry row when not in `env_vars` | `""` |
| `registry_after` | Registry id this row follows in priority-ordered scans | `""` (appended) |

## Related

- [Adding Providers](./adding-providers.md)
- [Memory Provider Plugins](./memory-provider-plugin.md)
- [Context Engine Plugins](./context-engine-plugin.md)
- [Build a Hermes Plugin](./plugins.md)
