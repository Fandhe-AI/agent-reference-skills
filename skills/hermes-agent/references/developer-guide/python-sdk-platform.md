# Python plugin SDK: Gateway platforms

## Signature / Usage

### ApprovalCard

`from hermes_sdk.platform import ApprovalCard`

```python
ApprovalCard(session_key: str, request_id: str | None, actions: tuple[tuple[str, str, str], ...])
```

### Attachment

`from hermes_sdk.platform import Attachment`

```python
Attachment(path: str, mime_type: str, text_inlined: bool | None = None)
```

### Authorized

`from hermes_sdk.platform import Authorized`

```python
class Authorized(Protocol): ...
```

### ButtonHandler

`from hermes_sdk.platform import ButtonHandler`

```python
ButtonHandler = Callable[[Services, 'ButtonPress'], str | None | Awaitable[str | None]]
```

### ButtonPress

`from hermes_sdk.platform import ButtonPress`

```python
ButtonPress(
    platform: str,
    chat_id: str,
    user_id: str,
    payload: str,
    message_id: str | None = None,
    thread_id: str | None = None,
)
```

### CardAdapter

`from hermes_sdk.platform import CardAdapter`

```python
class CardAdapter(PluginAdapter):
    opus_voice = False
```

### ChatInfo

`from hermes_sdk.platform import ChatInfo`

```python
ChatInfo(name: str, kind: Literal['dm', 'group', 'channel', 'forum'])
```

### ClarifyCard

`from hermes_sdk.platform import ClarifyCard`

```python
ClarifyCard(
    session_key: str,
    clarify_id: str,
    choices: tuple[str, ...],
    multi_select: bool,
)
```

### DeleteTransport

`from hermes_sdk.platform import DeleteTransport`

```python
class DeleteTransport(PlatformAdapter, Protocol): ...
```

### Dispatch

`from hermes_sdk.platform import Dispatch`

```python
Dispatch = Callable[[Inbound], Awaitable[None]]
```

### EditTransport

`from hermes_sdk.platform import EditTransport`

```python
class EditTransport(PlatformAdapter, Protocol): ...
```

### HomeChat

`from hermes_sdk.platform import HomeChat`

```python
HomeChat(chat_id: str, name: str = 'Home', thread_id: str | None = None)
```

### HttpMethod

`from hermes_sdk.platform import HttpMethod`

```python
HttpMethod = Literal['GET', 'POST', 'PUT', 'PATCH', 'DELETE']
```

### Inbound

`from hermes_sdk.platform import Inbound`

```python
Inbound(
    chat_id: str,
    user_id: str,
    text: str,
    message_id: str | None = None,
    thread_id: str | None = None,
    chat_type: Literal['dm', 'group', 'channel', 'forum'] = 'dm',
    chat_name: str | None = None,
    user_name: str | None = None,
    is_bot: bool = False,
    reply_to: str | None = None,
    media: tuple[Attachment, ...] = (),
    kind: Literal['text', 'command', 'photo', 'video', 'voice', 'audio', 'document', 'sticker', 'location'] = 'text',
    user_id_alt: str | None = None,
    allow_gateway_control: bool | None = None,
    reply_expected: bool | None = None,
    channel_prompt: str | None = None,
    reply_to_text: str | None = None,
    reply_to_author_id: str | None = None,
    is_own_message: bool = False,
    acl_chat_id: str | None = None,
)
```

### IntakeAllowed

`from hermes_sdk.platform import IntakeAllowed`

```python
class IntakeAllowed(Protocol): ...
```

### Media

`from hermes_sdk.platform import Media`

```python
Media(
    kind: Literal['image', 'image_url', 'voice', 'video', 'document', 'animation_url'],
    source: str,
    filename: str | None = None,
    is_voice: bool = False,
)
```

### Outbound

`from hermes_sdk.platform import Outbound`

```python
Outbound(
    chat_id: str,
    text: str,
    reply_to: str | None = None,
    thread_id: str | None = None,
    payload: Media | ApprovalCard | ClarifyCard | None = None,
    metadata: Mapping[str, object] | None = None,
    origin: str | None = None,
    interim: bool = False,
    plain_text: bool = False,
    origin_session_id: str | None = None,
    delegated: bool = False,
)
```

### Platform

`from hermes_sdk.platform import Platform`

```python
@dataclass(frozen=True, slots=True, kw_only=True, config=ConfigDict(strict=True, extra='forbid'))
class Platform:
    name: str
    label: str
    available: Callable[[], bool] | Callable[[Services], bool] | Callable[[Services, PlatformSettings], bool]
    create: Callable[[Services], PlatformAdapter] | Callable[[Services, PlatformSettings], PlatformAdapter]
    cards: bool = False
    access_policy: bool = False
    access_policy_case_insensitive: bool = False
    access_policy_wildcard: bool = False
    streaming_voice: bool = False
    configured: Callable[[], bool] | Callable[[Services], bool] | Callable[[Services, PlatformSettings], bool] | None = None
    seed: Callable[[Services], Mapping[str, object]] | None = None
    home_channel_env: str = ''
    allowed_users_env: str = ''
    allow_all_env: str = ''
    allow_bots_env: str = ''
    group_allowed_chats_env: str = ''
    dm_policy_env: str = ''
    group_policy_env: str = ''
    allowlist_suppresses_pairing: bool = False
    credential: Callable[[Services], str | None] | Callable[[Services, PlatformSettings], str | None] | None = None
    standalone_send: Callable[[Services, Outbound], Receipt | Awaitable[Receipt]] | Callable[[Services, Outbound, PlatformSettings], Receipt | Awaitable[Receipt]] | None = None
    send_policy: SendPolicy | None = None
    parse_target: Callable[[str], tuple[str, str | None] | None] | None = None
    target_ref_syntax: Callable[[str], tuple[str, str | None] | None] | None = None
    config_connected: Callable[[Services], bool] | Callable[[Services, PlatformSettings], bool] | None = None
    binds_port: Callable[[PlatformSettings], bool] | None = None
    required_env: tuple[str, ...] = ()
    env_enable_credentials: tuple[str, ...] = ()
    env_value_rules: Mapping[str, tuple[Callable[[str], bool], str]] = field(default_factory=dict, hash=False)
    shared_env_prefixes: tuple[str, ...] = ()
    install_hint: str = ''
    dashboard: PlatformDashboard | None = None
    setup: Callable[[CliContext], None] | None = None
    traits: PlatformTraits = PlatformTraits()
```

### PlatformAdapter

`from hermes_sdk.platform import PlatformAdapter`

```python
class PlatformAdapter(Protocol): ...
```

### PlatformDashboard

`from hermes_sdk.platform import PlatformDashboard`

```python
PlatformDashboard(
    *,
    label: str = '',
    description: str = '',
    docs_url: str = '',
    env_vars: tuple[str, ...] = (),
)
```

### PlatformSettings

`from hermes_sdk.platform import PlatformSettings`

```python
PlatformSettings(
    enabled: bool = False,
    token: str | None = None,
    api_key: str | None = None,
    home_channel: HomeChat | None = None,
    reply_to_mode: str = 'first',
    typing_indicator: bool = True,
    typing_status_text: str | None = None,
    extra: Mapping[str, object] = _empty(),
)
```

### PlatformTraits

`from hermes_sdk.platform import PlatformTraits`

```python
PlatformTraits(
    *,
    max_message_length: int = 0,
    splits_long_messages: bool = False,
    supports_message_editing: bool = True,
    display_tier: Literal['', 'high', 'medium', 'low', 'minimal'] = '',
    platform_hint: str = '',
    emoji: str = '',
    command_prefix: str = '/',
    pii_safe: bool = False,
    thread_reply_anchor: bool = False,
    opus_voice: bool = False,
    listen_port: tuple[str, int] | None = None,
    supports_code_blocks: bool = False,
    serial_receive_loop: bool = False,
    serves_profile_prefix: bool = False,
)
```

### PluginAdapter

`from hermes_sdk.platform import PluginAdapter`

```python
PluginAdapter(config: PlatformConfig, platform: Platform, transport: PlatformAdapter, policy_env: PolicyEnv = PolicyEnv())
```

### ProcessingTransport

`from hermes_sdk.platform import ProcessingTransport`

```python
class ProcessingTransport(PlatformAdapter, Protocol): ...
```

### Receipt

`from hermes_sdk.platform import Receipt`

```python
Receipt(
    success: bool,
    message_id: str | None = None,
    error: str | None = None,
    retry_after: float | None = None,
    delivered_ids: tuple[str, ...] = (),
    final: bool = True,
    uncertain: bool = False,
    never_sent: bool = False,
    link_fallback: bool = False,
    delivered_text: str | None = None,
    permanent: bool = False,
    resume_token: str | None = None,
)
```

### ReportFailure

`from hermes_sdk.platform import ReportFailure`

```python
class ReportFailure(Protocol): ...
```

### ReportStatus

`from hermes_sdk.platform import ReportStatus`

```python
class ReportStatus(Protocol): ...
```

### ResumeTransport

`from hermes_sdk.platform import ResumeTransport`

```python
class ResumeTransport(PlatformAdapter, Protocol): ...
```

### RouteHandler

`from hermes_sdk.platform import RouteHandler`

```python
RouteHandler = Callable[[Services, 'RouteRequest'], 'RouteResponse | Awaitable[RouteResponse]']
```

### RouteRequest

`from hermes_sdk.platform import RouteRequest`

```python
RouteRequest(
    method: str,
    path: str,
    params: dict[str, str],
    query: dict[str, str],
    body: bytes,
    content_type: str,
)
```

### RouteResponse

`from hermes_sdk.platform import RouteResponse`

```python
RouteResponse(status: int = 200, body: str | bytes = '', content_type: str = 'text/plain')
```

### SendPolicy

`from hermes_sdk.platform import SendPolicy`

```python
SendPolicy(
    *,
    media: bool = False,
    captionable: bool = False,
    all_sends: bool = False,
    while_disabled: bool = False,
    max_length: int = 0,
    text_direct: bool = False,
)
```

### TypingTransport

`from hermes_sdk.platform import TypingTransport`

```python
class TypingTransport(PlatformAdapter, Protocol): ...
```

### VoiceTransport

`from hermes_sdk.platform import VoiceTransport`

```python
class VoiceTransport(PlatformAdapter, Protocol): ...
```

### button_data

`from hermes_sdk.platform import button_data`

```python
button_data(prefix: str, payload: str) -> str
```

### is_silent

`from hermes_sdk.platform import is_silent`

```python
is_silent(text: str, *, autonomous: bool = False) -> bool
```

### strip_silence_marker

`from hermes_sdk.platform import strip_silence_marker`

```python
strip_silence_marker(text: str) -> str
```

## Options / Props

| Name | Members | Description |
| --- | --- | --- |
| `ApprovalCard` | — | Approval buttons to render. |
| `Attachment` | — | A received file saved on this machine. |
| `Authorized` | `__call__` | Asks whether the gateway's allowlists and pairings admit a sender of this platform. |
| `ButtonHandler` | — | Handles an authorized button tap. |
| `ButtonPress` | — | A tap the gateway authorized on a button whose data starts with the declared prefix. |
| `CardAdapter` | `connect`, `disconnect`, `send`, `send_image`, `send_animation`, `send_voice`, `play_tts`, `send_video`, `send_document`, `send_image_file`, `get_chat_info`, `receive`, `send_clarify` | A `PluginAdapter` for transports that render approval and clarify buttons. |
| `ChatInfo` | — | A chat's display name and kind. |
| `ClarifyCard` | — | A clarify question's choices to render as buttons. |
| `DeleteTransport` | `connect`, `disconnect`, `send`, `get_chat_info`, `delete` | Removes messages it sent, with or without `EditTransport`. |
| `Dispatch` | — | Passes one inbound message to the gateway. |
| `EditTransport` | `connect`, `disconnect`, `send`, `get_chat_info`, `edit` | Changes messages it sent. |
| `HomeChat` | — | The chat where Hermes sends proactive messages for a platform. |
| `HttpMethod` | — | HTTP methods a plugin route can serve. |
| `Inbound` | — | A message the transport received. |
| `IntakeAllowed` | `__call__` | Asks whether `access_policy` lets a message in, before the transport downloads its files. |
| `Media` | — | A file or URL to send. |
| `Outbound` | — | A message for the transport to send. |
| `Platform` | — | Declare a gateway transport for one profile. |
| `PlatformAdapter` | `connect`, `disconnect`, `send`, `get_chat_info` | The transport a messaging platform plugin implements. |
| `PlatformDashboard` | — | The platform's card on the dashboard's Channels page. |
| `PlatformSettings` | — | One platform's own `platforms.<name>` section with its environment values applied. |
| `PlatformTraits` | — | Facts about the platform that change how Hermes formats and paces messages. |
| `PluginAdapter` | `opus_voice`, `connect`, `disconnect`, `receive`, `get_chat_info`, `send`, `send_image`, `send_animation`, `send_document`, `send_image_file`, `send_video`, `send_voice`, `play_tts` | The gateway's side of a plugin transport. |
| `ProcessingTransport` | `connect`, `disconnect`, `send`, `get_chat_info`, `processing_started`, `processing_finished` | Marks the message Hermes is working on, for example with a reaction. |
| `Receipt` | — | Success means the entire message was delivered, including attachments or buttons. |
| `ReportFailure` | `__call__` | Tells the gateway that the listener stopped. |
| `ReportStatus` | `__call__` | Shows the connection's state in `hermes gateway status` without ending the connection. |
| `ResumeTransport` | `connect`, `disconnect`, `send`, `get_chat_info`, `resume` | Finishes a message that was only partly sent. |
| `RouteHandler` | — | Handles an authorized API route request, synchronously or not. |
| `RouteRequest` | — | An API server request that already passed the server's key check. |
| `RouteResponse` | — | A plugin route's reply. |
| `SendPolicy` | — | When Hermes sends through `Platform.standalone_send` although the gateway is running. |
| `TypingTransport` | `connect`, `disconnect`, `send`, `get_chat_info`, `typing` | Shows that Hermes is working. |
| `VoiceTransport` | `connect`, `disconnect`, `send`, `get_chat_info`, `begin_voice`, `write_voice`, `end_voice` | Plays a reply while it is generated. |
| `button_data` | — | The callback data of a Telegram inline button that `plugin.button(prefix)` receives. |
| `is_silent` | — | Whether a reply says only that the agent has nothing to send, such as `NO_REPLY`. |
| `strip_silence_marker` | — | Drop a silence marker on the last line of a real reply. |

## Notes

- Beta: requires Hermes Agent v1.1.0 or later, and the API can still change while it is in beta.
- This page is condensed from a generated reference: it keeps the declaration signatures of the top-level declarations (member signatures are omitted) and the first sentence of each description. Read the source page for full descriptions.
- Source: https://hermesagent.com/docs/developer-guide/plugins/sdk/platform (pinned to v1.1.1, retrieved 2026-12-26)

## Related

- [Write a Python plugin](./python-sdk-guide.md)
