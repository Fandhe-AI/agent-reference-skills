# Adding Platform Adapters

How to add a messaging platform to the Hermes gateway, either as a plugin (recommended, no core changes) or built in (20+ files). An adapter extends `BasePlatformAdapter` from `gateway/platforms/base.py`, or implements the transport protocol without inheriting it (see [v1.0.8 additions](#v108-additions)).

## Signature / Usage

```
User <-> Messaging Platform <-> Platform Adapter <-> Gateway Runner <-> AIAgent
```

Plugin layout:

```
~/.hermes/plugins/my-platform/
  plugin.yaml      # Plugin metadata (kind: platform)
  adapter.py       # Adapter class + register() entry point
```

```yaml
# plugin.yaml
name: my-platform
label: My Platform
kind: platform
version: 1.0.0
description: My custom messaging platform adapter
requires_env:
  - MY_PLATFORM_TOKEN
optional_env:
  - name: MY_PLATFORM_HOME_CHANNEL
    description: "Default channel for cron delivery"
    password: false
```

```python
# adapter.py
from gateway.platforms._shared import extra_or_secret, get_scoped_secret
from gateway.platforms.base import BasePlatformAdapter, SendResult
from gateway.config import Platform, PlatformConfig

class MyPlatformAdapter(BasePlatformAdapter):
    def __init__(self, config: PlatformConfig):
        super().__init__(config, Platform("my_platform"))
        self.token = extra_or_secret(config.extra, "token", "MY_PLATFORM_TOKEN")

    async def connect(self, *, is_reconnect: bool = False) -> bool:
        self._mark_connected()
        return True

    async def disconnect(self) -> None:
        self._mark_disconnected()

    async def send(self, chat_id, content, reply_to=None, metadata=None):
        return SendResult(success=True, message_id="...")

    async def get_chat_info(self, chat_id):
        return {"name": chat_id, "type": "dm"}

def check_requirements() -> bool:
    return bool(get_scoped_secret("MY_PLATFORM_TOKEN"))

def register(ctx):
    ctx.register_platform(
        name="my_platform",
        label="My Platform",
        adapter_factory=MyPlatformAdapter,
        check_fn=check_requirements,
        required_env=["MY_PLATFORM_TOKEN"],
        cron_deliver_env_var="MY_PLATFORM_HOME_CHANNEL",
        allowed_users_env="MY_PLATFORM_ALLOWED_USERS",
        allow_all_env="MY_PLATFORM_ALLOW_ALL_USERS",
        max_message_length=4000,
        platform_hint="You are chatting via My Platform. It supports markdown formatting.",
        emoji="💬",
    )
```

Inbound messages: build a `MessageEvent` and call `self.handle_message(event)`:

```python
source = self.build_source(chat_id=chat_id, chat_name=name, chat_type="dm",
                           user_id=user_id, user_name=user_name)
event = MessageEvent(text=content, message_type=MessageType.TEXT, source=source, message_id=msg_id)
await self.handle_message(event)
```

## Options / Props

`BasePlatformAdapter` methods:

| Method | Kind | Description |
|--------|------|-------------|
| `connect()` | abstract | Establish connection (WebSocket, long-poll, HTTP server) |
| `disconnect()` | abstract | Clean shutdown |
| `send()` | abstract | Send a text message to a chat |
| `send_typing()` | optional | Typing indicator |
| `get_chat_info()` | abstract | Chat metadata |

`ctx.register_platform(...)` fields shown in the guide:

| Field | Description |
|-------|-------------|
| `name`, `label`, `adapter_factory` | Identity and adapter constructor |
| `check_fn` | Passive probe (deps/config present); must never pip-install |
| `ensure_deps_fn` | Optional active installer called when `check_fn` is false |
| `validate_config` | Config validation for connected-platform detection |
| `required_env`, `install_hint` | Env requirements and hint text |
| `env_enablement_fn` | Seeds `PlatformConfig.extra` (+ `home_channel`) from env before construction |
| `apply_yaml_config_fn` | Translates `config.yaml` platform keys into env vars / extras |
| `cron_deliver_env_var` | Makes `deliver=<name>` a cron target (home channel env var) |
| `standalone_sender_fn` | Out-of-process cron send: `async (pconfig, chat_id, message, *, thread_id=None, media_files=None, force_document=False)` returning `{"success": True, "message_id": ...}` or `{"error": ...}` |
| `send_message_handler`, `parse_target_ref_fn`, `validate_target_ref_fn` | Host-driven send path (`hermes send --to ...`, cron `deliver=platform:...`) |
| `allowed_users_env`, `allow_all_env` | Per-platform user authorization env vars |
| `group_allowed_chats_env` (str, default `''`) | Env var holding comma-separated group/forum chat IDs; any message from a listed chat is authorized even without a `user_id` (anonymous admins, channel posts). Telegram declares `TELEGRAM_GROUP_ALLOWED_CHATS`, QQ Bot `QQ_GROUP_ALLOWED_USERS` |
| `allowlist_suppresses_pairing` (bool, default False) | When `allowed_users_env` (or `group_allowed_chats_env`) is set, unknown DM senders are ignored rather than sent a pairing code. Most bundled chat platforms set it |
| `max_message_length` | Smart chunking limit (0 = none) |
| `platform_hint` | LLM guidance injected into the system prompt (declare on the registry entry; keep the text in a light sibling such as `adapter_hint.py`) |
| `platform_hint_tool_notes` | `{tool: sentence}` appended to the hint only when the session has that tool |
| `emoji`, `allow_update_command`, `pii_safe` | Display and policy flags |
| `trusted_inbound` (bool, default False) | Inbound events come from an authenticated service, not a human; skips user allowlists and DM pairing. Never set for chat platforms |
| `display_tier` (str, default '') | `'high'`, `'medium'`, `'low'`, `'minimal'` display defaults tier |
| `shared_env_prefixes` (tuple) | Env prefixes shared with non-channel capability; kept on agent clone when adapter not in use |
| `credential_exclusive` (bool, default `True`) | `False` when the credential is not a single-owner bot identity, so every agent may hold the same value (a push-relay install key). A multiplexed gateway then never parks a second agent's adapter over it, and `hermes profile list`, `hermes profile create --clone-channels`, `hermes gateway migrate --multiplex`, `hermes doctor` and `hermes gateway status` report no shared credential for the platform. Leave `True` for any chat bot token |

`plugin.yaml` env entries accept `name` (required), `description`, `prompt`, `url`, `password` (auto-detected from `*_TOKEN` / `*_SECRET` / `*_KEY` / `*_PASSWORD` / `*_JSON` when omitted), `category` (default `"messaging"`). `provides_tools` lists outbound client tools loaded from `tools.py` (`register_tools(ctx)`) while the adapter stays deferred.

Built-in path checklist (core contributors): `Platform` enum in `gateway/config.py`; adapter file; `get_connected_platforms()` / `load_gateway_config()` / `_apply_env_overrides()`; `_BUILTIN_ADAPTERS` table in `gateway/run.py`, authorization maps, `gateway/run_startup.py` `_ALLOWLIST_ENV_PLATFORMS`, `_UPDATE_ALLOWED_PLATFORMS`; webhook and `cron/scheduler_delivery.py` `_KNOWN_DELIVERY_PLATFORMS`; CLI integration (`hermes_cli/config.py`, `gateway.py`, `platforms.py`, `setup.py`, `status.py`, `dump.py`); `gateway/outbound/send.py`, `tools/cronjob_tools.py`; `toolsets.py` (`hermes-newplat` in `hermes-gateway`); tests and docs. (Platform hints: v0.23.1 declares them with `platform_hint=` on the registry entry; `agent/prompt_builder.py::PLATFORM_HINTS` now holds only core surfaces.)

Reference implementations:

| Adapter | Pattern | Good reference for |
|---------|---------|--------------------|
| `plugins/platforms/bluebubbles/adapter.py` | REST + webhook | Simple REST API integration |
| `weixin/adapter.py` in hermes-official-plugins (https://github.com/NousResearch/hermes-official-plugins/tree/main/weixin) | Long-poll + CDN | Media handling, encryption |
| `wecom/callback_adapter.py` in hermes-labs-plugins (https://github.com/NousResearch/hermes-labs-plugins/tree/main/wecom) | Callback/webhook | HTTP server, AES crypto, multi-app |
| `plugins/platforms/irc/adapter.py` | Long-poll + IRC protocol | Full-featured plugin adapter with scoped token lock |

## Notes

- Read credentials with `gateway.platforms._shared.get_scoped_secret` / `extra_or_secret` / `seed_extra_from_env`, never `os.getenv`: under `gateway.multiplex_profiles` a raw read could enable the platform for the wrong profile.
- `apply_yaml_bridge` writes each env var only when unset and never while a multiplexed secondary profile's config loads; exceptions in the hook are swallowed and logged at debug level.
- Without `standalone_sender_fn`, cron-side sends from a separate process fail with `No live adapter for platform '<name>'`.
- `send_message` is intentionally not an agent-callable model tool; plugins must not register an equivalent surface that lets the agent initiate outbound messages.
- Feature-detect newer `PlatformEntry` fields with `dataclasses.fields(PlatformEntry)` so the plugin loads on older cores.
- Slow-LLM UX (e.g. LINE reply-token expiry, WhatsApp 24h session): override `_keep_typing` while always awaiting `super()._keep_typing(...)`, tear down side tasks in `finally`; route `send` through a cache only for pending postbacks and let system busy-ack prefixes pass through visibly.
- Deduplicate inbound redelivery with `gateway.platforms.helpers.MessageDeduplicator(ttl_seconds=600)`; the reconnect watcher copies its live IDs to the replacement adapter.
- When the adapter holds a persistent connection with a unique credential, call `self._acquire_platform_lock(scope, identity, resource_desc)` in `connect()`. It returns `False` when another gateway already holds the credential, and records a retryable fatal error naming the conflict; `connect()` then only has to return `False`. Call `self._release_platform_lock()` in `disconnect()`. Both come from `BasePlatformAdapter`.
- For platforms with tight callback deadlines, acknowledge immediately and deliver the reply proactively via API.
- Run a parity audit against an established platform (search for files mentioning the reference platform vs the new one) before completing a new platform PR.
- Optional keywords added to the standalone sender later are forwarded only to a sender that declares them (by name or through `**kwargs`), so a sender written to the older signature keeps working: `notify=True` (cron's `cron.delivery.notify`: this delivery should ring even under a quiet notification mode) is one; Telegram's sender takes it. The bundled platforms use this same hook: Telegram's out-of-process sender is `plugins/platforms/telegram/standalone.py::standalone_send` and Signal's is `plugins/platforms/signal/standalone.py`; core reaches them only through the platform registry.
- v1.1.1: `ctx.register_platform` is deprecated for new Python plugins; use `plugin.platform(...)` with `Platform` and `PlatformAdapter` (see the [Python SDK guide](./python-sdk-guide.md)). Existing plugins keep loading, and this page documents their API. The built-in path for core contributors is unchanged.
- Source: https://hermesagent.com/docs/developer-guide/adding-platform-adapters (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24; v1.0.8 -> v1.1.1 differences applied 2026-12-26)

### Authorization fields for chat platforms

Feature-detect them with `dataclasses.fields(PlatformEntry)` so the plugin stays loadable on older cores.

```python
kwargs = dict(name="my_chat", label="My Chat", adapter_factory=MyChatAdapter, check_fn=check_requirements,
              allowed_users_env="MY_CHAT_ALLOWED_USERS", allow_all_env="MY_CHAT_ALLOW_ALL_USERS")
known = {f.name for f in dataclasses.fields(PlatformEntry)}
for key, value in (("group_allowed_chats_env", "MY_CHAT_GROUP_ALLOWED_CHATS"),
                   ("allowlist_suppresses_pairing", True)):
    if key in known:  # older cores reject unknown kwargs
        kwargs[key] = value
ctx.register_platform(**kwargs)
```

### Public helpers for platform plugins

These names are public: `hermes plugins validate` raises no private-import warning for them, and they keep their names and signatures across releases. Anything else under `gateway.*`, `tools.*` or `hermes_cli.*` is internal, and the validator lists each import of it.

| Need | Import |
|---|---|
| Adapter base class, send results, media cache helpers | `gateway.platforms.base` (public names) |
| SSRF-safe HTTP client: connect-time IP validation, per-redirect re-check, shared keepalive limits | `from gateway.platforms.helpers import platform_http_client` |
| The pieces of that client, to build your own | `gateway.platforms.base.ssrf_redirect_guard` (httpx `response` hook), `tools.url_safety.create_ssrf_safe_async_client` (sync: `create_ssrf_safe_client`), `tools.url_safety.is_safe_url`, `gateway.platforms._http_client_limits.platform_httpx_limits` |
| Own DM/group policy (`dm_policy` / `group_policy` / allowlists) | `from gateway.platforms.access_policy_mixin import OwnAccessPolicyMixin` |
| Resolve an approval from a native button | `from tools.approval import resolve_gateway_approval_card` (pass the card's request id; a call without one resolves nothing. Every request starts Deny-only: render through `_send_exec_approval_prompt` so the base `send_exec_approval` can lift the mark once the card shows the whole command. `resolve_gateway_approval` answers the oldest pending request) |
| Refuse a click from someone who may not answer the approval (not its requester when `approvals.approvers` is narrowed; not allowed `/approve` / `/deny` when the chat sets `allow_admin_from`) | `from gateway.approval_actor import approval_refusal, approval_is_list_only, refusal_text`: call `approval_refusal(session_key, clicker_id, extra=self.config.extra, request_id=..., choice=choice)` before resolving; a non-`None` result is the requester's name, reply privately with `refusal_text(name)` and leave the approval pending (stay silent instead when `approval_is_list_only(session_key, request_id)` is true: under `approvals.approvers_only` a visible refusal in a peer-bot room can become another bot's input). Then settle with `resolve_gateway_approval_card(session_key, choice, request_id, actor_id=clicker_id, extra=self.config.extra)`, which rechecks the clicker in the same critical section. Slash-confirm and clarify taps use `slash_confirm_refusal(session_key, confirm_id, clicker_id, extra=...)` and `clarify_refusal(clarify_id, clicker_id, extra=...)` the same way, before `approval.slash_confirm.resolve` / `resolve_gateway_clarify` / `mark_awaiting_text` |
| Refuse a picker-card (`send_model_picker` / `send_choice_picker`) or `/update` prompt click from someone other than its opener | `from gateway.approval_actor import picker_refusal, update_prompt_refusal, refusal_text`: `picker_refusal(on_selected, clicker_id, extra=self.config.extra)` with the callback the picker was sent with, or `update_prompt_refusal(clicker_id, extra=self.config.extra)`; a non-`None` result is the opener's name: reply privately with `refusal_text(name)` and leave the card |
| Fetch a URL with an existing `aiohttp.ClientSession`, every redirect hop SSRF-checked (credential-bearing cross-origin hops refused, one `total` timeout for the chain) | `async with gateway.platforms.helpers.ssrf_checked_aiohttp_get(session, url, **get_kwargs) as resp:` (raises `ValueError` on a blocked hop) |
| Recognize a silence marker (`[SILENT]`, `NO_REPLY`) in reply text and strip a closing one (text checks only; whether a turn may stay silent is the gateway's decision, so do not use them to drop text the gateway hands your adapter to send) | `from gateway.response_filters import is_intentional_silence_response, strip_trailing_silence_marker, is_autonomous_silence_response`: `is_intentional_silence_response(text)` is `True` only when the whole reply is a marker; `strip_trailing_silence_marker(text)` returns the reply without a closing own-line marker; for an autonomous run with no user waiting (cron, webhook) use `is_autonomous_silence_response(text)` |
| Native clarify buttons | `tools.clarify_gateway`: `get_pending(clarify_id)` (the pending entry or `None`; read `session_key`, `choices`, `multi_select`), `resolve_gateway_clarify(clarify_id, text)`, `mark_awaiting_text(clarify_id)`, `SKIPPED` |
| `setup_fn` wizard steps | `hermes_cli.gateway_setup_wizard`: `print_setup_header(title)`, `confirm_reconfigure(label, *env_vars)`, `offer_home_channel(home_var, user_id, what)`, `save_env_values(**values)`, `prompt_csv(text, default)`; prompts from `hermes_cli.setup` (`prompt`, `prompt_choice`, `prompt_yes_no`); output from `hermes_cli.cli_output` (`print_info`, `print_success`, `print_warning`, `print_error`); `.env` access through `hermes_cli.config` (`save_env_value`, `get_env_value`) |

```python
from gateway.platforms.helpers import platform_http_client

async def connect(self, *, is_reconnect: bool = False) -> bool:
    # timeout=30.0 and follow_redirects=True by default; any other httpx.AsyncClient kwarg passes through.
    self._http = platform_http_client(headers={"User-Agent": "my-chat-bot/1.0"})
    ...
```

The gateway always calls `connect(is_reconnect=...)` with the keyword, so every adapter must accept it: `False` on a cold first boot, `True` when the reconnect watcher re-establishes a dropped adapter. An adapter that buffers a server-side update queue should keep that queue on reconnect; others can ignore the flag.

`get_pending()` returns `None` once the clarify was answered, timed out or cleared, so compare the result by identity with the entry your card was rendered for before acting on a click.

### Resolve a slash-command confirm from a native card

`send_slash_confirm(chat_id, title, message, session_key, confirm_id, metadata=None)` renders Approve Once / Always Approve / Cancel for a slash command with an expensive side effect (`/reload mcp`). A click answers it with `approval.slash_confirm.resolve(session_key, confirm_id, choice)` (`"once"`, `"always"` or `"cancel"`); it runs the command's handler at most once and returns the text to show, or `None` when the confirm was already answered, superseded, or older than five minutes. Check the clicker with `slash_confirm_refusal` first. Releases up to 0.23.5 ship the module only as `tools.slash_confirm`; both spellings are public.

```python
from approval.slash_confirm import resolve
from gateway.approval_actor import refusal_text, slash_confirm_refusal

async def on_confirm_click(self, chat_id, session_key, confirm_id, choice, clicker_id, metadata):
    requester = slash_confirm_refusal(session_key, confirm_id, clicker_id, extra=self.config.extra)
    if requester is not None:
        return refusal_text(requester)  # reply privately; the confirm stays pending
    result = await resolve(session_key, confirm_id, choice)
    if result:
        # Same metadata the card was sent with, so the result lands in the card's thread.
        await self.send(chat_id, result, metadata=metadata)
    return None
```

### Read a conversation's model settings and picker providers

`BasePlatformAdapter.get_session_model_settings(source)` is a synchronous, read-only settings-display snapshot: a fresh `SessionModelSettings` dict (`from gateway.platforms.session_model import SessionModelSettings`) with exactly `session_key`, `model`, `provider`, `base_url` (all strings), or `None` for an unattached adapter or rejected agent route. It is not a credential or live-inference API; endpoint userinfo, query and fragment are omitted, and the display URL must not be used to build provider requests.

```python
# In a BasePlatformAdapter subclass, using the SessionSource built for this conversation:
settings = self.get_session_model_settings(source)
if settings is not None:
    current_model = settings["model"]
    current_provider = settings["provider"]
    current_base_url = settings["base_url"]
```

`BasePlatformAdapter.list_session_model_picker_providers(source, *, max_models=100, include_moa=True)` is the catalog counterpart: a detached list of `SessionModelPickerProvider` dicts (`slug`, `name`, `models`, `total_models`, `is_current`; no endpoints, keys, headers). Run it off the event loop (file reads and a short local LM Studio probe remain); custom endpoint live probes are disabled. Feature-detect for older Hermes and never substitute `get_session_model_settings()["base_url"]` for the raw endpoint.

```python
import asyncio

list_providers = getattr(self, "list_session_model_picker_providers", None)
providers = None
if callable(list_providers):
    providers = await asyncio.to_thread(list_providers, source, max_models=100, include_moa=True)
```

### Platform hint declaration (changed since v0.22.2)

The v0.22.2 step "add an entry to `PLATFORM_HINTS` in `agent/prompt_builder.py`" is replaced by declaring the hint on the registry entry (`platform_hint=` on `ctx.register_platform`):

```python
PLATFORM_HINT = (
    "You are chatting via NewPlat. It supports markdown formatting "
    "but has a 4000-character message limit."
)
```

### v1.0.8 additions

- `connect(is_reconnect=...)` is always called with the keyword, so every adapter must accept it.
- An adapter may implement the transport protocol instead of `BasePlatformAdapter`: register `adapter_factory=AdapterFactory(name, Transport, cards=...)` (from `gateway.platform_registry`) with `connect(dispatch, *, report_failure, is_reconnect)`, `disconnect()`, `get_chat_info()`, `send(message)`. If the listener stops unexpectedly, await `report_failure(reason, retryable=True)` to request a reconnect (`retryable=False` when the operator must intervene; no credentials in the reason). `send()` takes an `Outbound` and returns a `Receipt`; `get_chat_info(chat_id)` returns `ChatInfo(name, kind)`. Leave `cards` off for the built-in text prompts. Report success only for complete delivery; rendering an approval card does not authorize a response.

## Related

- [Build a Hermes Plugin](./plugins.md)
- [Adding Providers](./adding-providers.md)
