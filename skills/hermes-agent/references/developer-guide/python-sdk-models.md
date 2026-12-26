# Python plugin SDK: Model providers and CLI logins

## Signature / Usage

### DEFAULT_OAUTH_TIMEOUT_SECONDS

`from hermes_sdk.models import DEFAULT_OAUTH_TIMEOUT_SECONDS`

```python
DEFAULT_OAUTH_TIMEOUT_SECONDS = 600.0
```

### POOL_SOURCE

`from hermes_sdk.models import POOL_SOURCE`

```python
POOL_SOURCE = 'manual:loopback_pkce'
```

### AccountUsage

`from hermes_sdk.models import AccountUsage`

```python
AccountUsage(
    provider: str,
    title: str,
    fetched_at: float,
    plan: str = '',
    windows: tuple[UsageWindow, ...] = (),
    details: tuple[str, ...] = (),
    unavailable_reason: str = '',
    model_shares: tuple[tuple[str, float], ...] = (),
)
```

### AcpOptions

`from hermes_sdk.models import AcpOptions`

```python
AcpOptions(env: Mapping[str, str] = dict(), select_model: bool = True, timeout: float | None = None)
```

### ApiEndpoint

`from hermes_sdk.models import ApiEndpoint`

```python
ApiEndpoint(base_url: str, env_vars: tuple[str, ...])
```

### AsyncCompletions

`from hermes_sdk.models import AsyncCompletions`

```python
class AsyncCompletions(Completions, Protocol): ...
```

### AuthError

`from hermes_sdk.models import AuthError`

```python
AuthError(message: str, *, provider: str = '', code: Optional[str] = None, relogin_required: bool = False, retry_after: Optional[float] = None, retryable: Optional[bool] = None)
```

### CallUsage

`from hermes_sdk.models import CallUsage`

```python
CallUsage(
    input_tokens: int = 0,
    output_tokens: int = 0,
    cache_read_tokens: int = 0,
    cache_write_tokens: int = 0,
    reasoning_tokens: int = 0,
    reported: Mapping[str, object] = (lambda: MappingProxyType({}))(),
)
```

### ClientFactory

`from hermes_sdk.models import ClientFactory`

```python
class ClientFactory(Protocol): ...
```

### ClientOptions

`from hermes_sdk.models import ClientOptions`

```python
class ClientOptions(TypedDict, total=False):
    api_key: str | None
    base_url: str | None
    default_headers: dict[str, str] | None
    command: str | None
    args: list[str] | None
    acp_command: str | None
    acp_args: list[str] | None
    acp_cwd: str | None
    env: dict[str, str]
```

### Completions

`from hermes_sdk.models import Completions`

```python
class Completions(Protocol): ...
```

### CostBreakdown

`from hermes_sdk.models import CostBreakdown`

```python
class CostBreakdown(TypedDict, total=False):
    input: float
    output: float
    cache_read: float
    cache_write: float
    request: float
```

### ExternalLogin

`from hermes_sdk.models import ExternalLogin`

```python
ExternalLogin(
    id: str,
    label: str,
    kind: str,
    state: LoginState,
    reset_at: float | None,
    login_dir: str,
)
```

### ExternalLogins

`from hermes_sdk.models import ExternalLogins`

```python
ExternalLogins(provider: str)
```

### ExternalProcess

`from hermes_sdk.models import ExternalProcess`

```python
ExternalProcess(
    command: str,
    args: tuple[str, ...] = (),
    command_env_vars: tuple[str, ...] = (),
    args_env_var: str = '',
    login_args: tuple[str, ...] = (),
    login_dir_env_var: str = '',
    auth_handler: Callable[[str, Namespace], bool] | None = None,
    client: ClientFactory | None = None,
    keep_env: tuple[str, ...] = (),
    acp: AcpOptions | None = None,
)
```

### LoginState

`from hermes_sdk.models import LoginState`

```python
LoginState = Literal['active', 'ready', 'rate_limited', 'signed_out']
```

### ModelFacts

`from hermes_sdk.models import ModelFacts`

```python
class ModelFacts(Protocol): ...
```

### ModelRoute

`from hermes_sdk.models import ModelRoute`

```python
ModelRoute(provider: str, model: str, base_url: str = '')
```

### OAuthLoginCancelled

`from hermes_sdk.models import OAuthLoginCancelled`

```python
class OAuthLoginCancelled(AuthError): ...
```

### OAuthPKCEConfig

`from hermes_sdk.models import OAuthPKCEConfig`

```python
OAuthPKCEConfig(
    client_id: str,
    authorize_url: str,
    token_url: str,
    scopes: tuple[str, ...] = (),
    redirect_port: int = 0,
    redirect_path: str = '/callback',
    audience: Optional[str] = None,
    extra_authorize_params: Mapping[str, str] = dict(),
    extra_token_params: Mapping[str, str] = dict(),
    allowed_hosts: tuple[str, ...] = (),
    timeout_seconds: float = DEFAULT_OAUTH_TIMEOUT_SECONDS,
    label: str = '',
    token_request: Optional[Callable[[dict[str, str]], Mapping[str, Any]]] = None,
    scope_separator: str = ' ',
    redirect_host: str = '127.0.0.1',
    oidc_nonce: bool = False,
    allow_manual_callback_paste: bool = True,
    subject_extra_keys: tuple[str, ...] = ('sub',),
    redirect_tls: bool = False,
)
```

### ProcessClient

`from hermes_sdk.models import ProcessClient`

```python
class ProcessClient(Protocol): ...
```

### ProviderRow

`from hermes_sdk.models import ProviderRow`

```python
ProviderRow(
    id: str,
    label: str,
    custom: bool = False,
    base_url: str = '',
    sign_in: bool = False,
    model_count: int = 0,
)
```

### ReasoningEffort

`from hermes_sdk.models import ReasoningEffort`

```python
ReasoningEffort = Literal['none', 'minimal', 'low', 'medium', 'high', 'xhigh', 'max', 'ultra', 'persistent']
```

### RequestContext

`from hermes_sdk.models import RequestContext`

```python
RequestContext(
    model: str,
    effort: str | None = None,
    auxiliary: bool = False,
    delegated_child: bool = False,
)
```

### UnscopedSecretError

`from hermes_sdk.models import UnscopedSecretError`

```python
UnscopedSecretError(secret_name: str = '', developer_detail: str = '')
```

### UsageCost

`from hermes_sdk.models import UsageCost`

```python
class UsageCost(TypedDict):
    amount_usd: float | None
    status: Literal['actual', 'estimated', 'included', 'unknown']
    label: str
    notes: NotRequired[tuple[str, ...]]
    breakdown: NotRequired[CostBreakdown]
```

### UsageWindow

`from hermes_sdk.models import UsageWindow`

```python
UsageWindow(
    label: str,
    used_percent: float | None = None,
    reset_at: float | None = None,
    detail: str = '',
    scope: Literal['account', 'model'] = 'account',
)
```

### clamp_effort

`from hermes_sdk.models import clamp_effort`

```python
clamp_effort(effort: Optional[str], supported: Optional[Sequence[str]], overrides: Optional[dict[str, str]] = None) -> Optional[str]
```

### default_httpx_verify

`from hermes_sdk.models import default_httpx_verify`

```python
default_httpx_verify = _default_verify
```

### format_cost_label

`from hermes_sdk.models import format_cost_label`

```python
format_cost_label(amount: Decimal) -> str
```

### is_sibling_cache_scope

`from hermes_sdk.models import is_sibling_cache_scope`

```python
is_sibling_cache_scope(scope: Any) -> bool
```

### login

`from hermes_sdk.models import login`

```python
login(provider: str, cfg: OAuthPKCEConfig, *, open_browser: bool = True, manual_callback_reader: Optional[Callable[[], Optional[str]]] = None, force_consent: bool = False) -> dict[str, Any]
```

### make_user_dir

`from hermes_sdk.models import make_user_dir`

```python
make_user_dir(path: str | Path, mode: int = 511, *, parents: bool = False, exist_ok: bool = False, elevated: bool | None = None) -> Path
```

### normalize_type_array

`from hermes_sdk.models import normalize_type_array`

```python
normalize_type_array = _normalize_type_array
```

### parse_exact_service_tier

`from hermes_sdk.models import parse_exact_service_tier`

```python
parse_exact_service_tier(raw: Any) -> str
```

### parse_reasoning_effort

`from hermes_sdk.models import parse_reasoning_effort`

```python
parse_reasoning_effort(effort) -> dict | None
```

### parse_retry_after_seconds

`from hermes_sdk.models import parse_retry_after_seconds`

```python
parse_retry_after_seconds(value_or_headers: Any) -> Optional[float]
```

### provider_http_client

`from hermes_sdk.models import provider_http_client`

```python
provider_http_client(base_url: str) -> httpx.Client
```

### read_streaming_error_body

`from hermes_sdk.models import read_streaming_error_body`

```python
read_streaming_error_body(response: httpx.Response, *, max_bytes: int = DEFAULT_ERROR_BODY_MAX_BYTES, timeout_s: float = DEFAULT_ERROR_BODY_TIMEOUT_S) -> str
```

### start_pkce_session

`from hermes_sdk.models import start_pkce_session`

```python
start_pkce_session(provider: str, cfg: OAuthPKCEConfig, *, force_consent: bool = False) -> PKCELoopbackSession
```

### strip_nullable_unions

`from hermes_sdk.models import strip_nullable_unions`

```python
strip_nullable_unions(schema: Any, *, keep_nullable_hint: bool = True) -> Any
```

## Options / Props

| Name | Members | Description |
| --- | --- | --- |
| `DEFAULT_OAUTH_TIMEOUT_SECONDS` | — | — |
| `POOL_SOURCE` | — | — |
| `AccountUsage` | — | A provider account's limits as its usage endpoint reports them, without credentials or the raw reply. |
| `AcpOptions` | — | Options for the host's Agent Client Protocol subprocess. |
| `ApiEndpoint` | — | An OpenAI-compatible endpoint. |
| `AsyncCompletions` | `create`, `acreate` | Completions that serve both kinds of caller: Hermes calls `create` from synchronous code and awaits `acreate` from asynchronous code, so neither has to inspect its caller. |
| `AuthError` | — | Structured auth error with UX mapping hints. |
| `CallUsage` | — | The tokens one model call used, as Hermes counted them for pricing. |
| `ClientFactory` | `__call__` | Builds a `ProcessClient` for an `ExternalProcess`. |
| `ClientOptions` | — | Keyword arguments Hermes can pass to a client factory. |
| `Completions` | `create` | `client.chat.completions` of a process client. |
| `CostBreakdown` | — | What each kind of token cost in US dollars, for the kinds the call used. |
| `ExternalLogin` | — | Account metadata only. |
| `ExternalLogins` | `logins`, `find`, `add`, `sign_out`, `reinstate`, `record_login_dir` | The pooled logins of one registered `external_process` provider in the active profile. |
| `ExternalProcess` | — | A CLI transport. |
| `LoginState` | — | Whether a pooled login is in use, ready, rate limited or signed out. |
| `ModelFacts` | `providers`, `models`, `efforts`, `known`, `normalize_provider`, `service_tier`, `route`, `account_usage` | What Hermes knows about models in this profile, for a plugin's own pickers and checks. |
| `ModelRoute` | — | The provider and model the profile's conversations use, as config.yaml has them now. |
| `OAuthLoginCancelled` | — | Neutral retryable cancellation when the user declines OAuth consent (`error=access_denied`). |
| `OAuthPKCEConfig` | — | Public-client OAuth metadata for one provider. |
| `ProcessClient` | `chat`, `close` | The client an `ExternalProcess` factory returns. |
| `ProviderRow` | — | A model provider the profile can use now: Hermes' own or a plugin's with credentials present, or a custom endpoint (`custom` True, `base_url` set without credentials, query or fragment). |
| `ReasoningEffort` | — | Every reasoning level Hermes accepts in config and routes, weakest first. |
| `RequestContext` | — | The request a `ModelProvider.request_options` hook adds fields to. |
| `UnscopedSecretError` | — | A secret was read in multiplex mode with no scope installed. |
| `UsageCost` | — | The price of one model call: Hermes' own, or the one a `ModelProvider.usage_cost` hook returns. |
| `UsageWindow` | — | One limit of a provider account. |
| `clamp_effort` | — | Clamp a requested reasoning effort onto a wire's supported levels. |
| `default_httpx_verify` | — | — |
| `format_cost_label` | — | Cost display label: zero → "$0.00"; sub-cent → "~$0.0046" (4 dp, or "~$&lt;0.0001" when it rounds to 0.0000 so the label never reads as zero); else "~$1.23". |
| `is_sibling_cache_scope` | — | True when *scope* is the one a parent's children share (`sibling_cache_scope`). |
| `login` | — | Run the browser Authorization-Code + PKCE flow; returns the pool fields for the new grant. |
| `make_user_dir` | — | `Path.mkdir` (same arguments and defaults) that keeps an elevated Windows creation usable by the same user unelevated. |
| `normalize_type_array` | — | — |
| `parse_exact_service_tier` | — | Strict `parse_service_tier` for an explicit client pick: `""` pins normal, an unknown word raises `ValueError` instead of silently reading as normal. |
| `parse_reasoning_effort` | — | Parse a reasoning effort level into a config dict. |
| `parse_retry_after_seconds` | — | Parse a `Retry-After` value (numeric / HTTP-date) or a headers mapping (both casings tried) into seconds, clamped at 0.0; None when absent / unparseable. |
| `provider_http_client` | — | A new HTTP client for a provider endpoint, with the proxy and TLS settings Hermes' own calls use. |
| `read_streaming_error_body` | — | Read a non-OK streaming body with a byte cap and a hard deadline. |
| `start_pkce_session` | — | Bind the loopback callback server and construct the PKCE authorize URL for in-app/Desktop flows. |
| `strip_nullable_unions` | — | Collapse `anyOf`/`oneOf` nullable unions (MCP/Pydantic optional fields) to the single non-null branch: Anthropic rejects the null branch and optionality already lives in the parent's `required`. |

## Notes

- A `—` in the Description column means the source page gives no description for that declaration.
- Beta: requires Hermes Agent v1.1.0 or later, and the API can still change while it is in beta.
- This page is condensed from a generated reference: it keeps the declaration signatures of the top-level declarations (member signatures are omitted) and the first sentence of each description. Read the source page for full descriptions.
- Source: https://hermesagent.com/docs/developer-guide/plugins/sdk/models (pinned to v1.1.1, retrieved 2026-12-26)

## Related

- [Write a Python plugin](./python-sdk-guide.md)
