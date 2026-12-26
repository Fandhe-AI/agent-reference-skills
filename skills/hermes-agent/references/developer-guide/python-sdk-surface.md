# Python plugin SDK: Approvals, prompts and session settings

## Signature / Usage

### ApprovalChoice

`from hermes_sdk.surface import ApprovalChoice`

```python
ApprovalChoice: TypeAlias = Literal['once', 'session', 'always', 'deny']
```

### ApprovalDecision

`from hermes_sdk.surface import ApprovalDecision`

```python
ApprovalDecision(request_id: str, request_digest: str, choice: ApprovalChoice)
```

### ApprovalRequest

`from hermes_sdk.surface import ApprovalRequest`

```python
ApprovalRequest(
    schema_version: int,
    request_id: str,
    digest: str,
    command: str,
    description: str,
    pattern_key: str,
    pattern_keys: tuple[str, ...],
    surface: str,
    timeout_seconds: float,
    allowed_choices: tuple[ApprovalChoice, ...],
)
```

```python
ApprovalRequest.respond(choice: ApprovalChoice) -> ApprovalDecision
```

### ApprovalTransport

`from hermes_sdk.surface import ApprovalTransport`

```python
ApprovalTransport(name: str, present: Presenter)
```

### Presenter

`from hermes_sdk.surface import Presenter`

```python
Presenter: TypeAlias = Callable[[ApprovalRequest], ApprovalDecision | Awaitable[ApprovalDecision]]
```

### PromptContent

`from hermes_sdk.surface import PromptContent`

```python
PromptContent: TypeAlias = str | Callable[[PromptSession], str] | Callable[[PromptSession, Services], str]
```

### PromptSession

`from hermes_sdk.surface import PromptSession`

```python
PromptSession(
    session_id: str = '',
    conversation_id: str = '',
    model: str = '',
    provider: str = '',
    platform: str = '',
    profile_name: str = '',
    cwd: str = '',
    client: str = '',
    client_version: str = '',
)
```

### RedactionPatterns

`from hermes_sdk.surface import RedactionPatterns`

```python
RedactionPatterns(patterns: tuple[str, ...])
```

### Resolver

`from hermes_sdk.surface import Resolver`

```python
Resolver: TypeAlias = Callable[[str], Mapping[str, str | None] | None]
```

### SessionEnv

`from hermes_sdk.surface import SessionEnv`

```python
SessionEnv(names: tuple[str, ...], resolver: Resolver)
```

### Surface

`from hermes_sdk.surface import Surface`

```python
Surface: TypeAlias = ApprovalTransport | SystemPromptSection | RedactionPatterns | SessionEnv
```

### SystemPromptSection

`from hermes_sdk.surface import SystemPromptSection`

```python
SystemPromptSection(id: str, content: PromptContent, max_chars: int | None)
```

## Options / Props

| Name | Members | Description |
| --- | --- | --- |
| `ApprovalChoice` | — | The host may offer fewer choices on an individual request. |
| `ApprovalDecision` | — | One answer bound to the request the human saw. |
| `ApprovalRequest` | `respond` | Redacted display text and the scopes Hermes permits for this request. |
| `ApprovalTransport` | — | An opt-in human approval presenter, selected by name in security.approval.transport. |
| `Presenter` | — | Show a human the redacted request and return the answer, optionally asynchronously. |
| `PromptContent` | — | Static text or a synchronous renderer of session-specific text, optionally taking `services` too. |
| `PromptSession` | — | Session facts at prompt creation. |
| `RedactionPatterns` | — | Additional token expressions. |
| `Resolver` | — | A synchronous lookup for one session ID. |
| `SessionEnv` | — | Resolve declared subprocess variables by session ID. |
| `Surface` | — | A local declaration copied in order by Plugin.include. |
| `SystemPromptSection` | — | Bounded text rendered once for a new session, after memory. |

## Notes

- Beta: requires Hermes Agent v1.1.0 or later, and the API can still change while it is in beta.
- This page is condensed from a generated reference: it keeps the declaration signatures (classes and members) and the first sentence of each description. Read the source page for full descriptions.
- Source: https://hermesagent.com/docs/developer-guide/plugins/sdk/surface (pinned to v1.1.1, retrieved 2026-12-26)

## Related

- [Write a Python plugin](./python-sdk-guide.md)
