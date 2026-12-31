---
source:
  - https://docs.slack.dev/apis/web-api
  - https://docs.slack.dev/apis
---

# Web API basics

HTTP RPC-style methods at `https://slack.com/api/METHOD_FAMILY.method` for reading from and changing a Slack workspace.

## Signature / Usage

JSON body with a bearer token:

```http
POST /api/conversations.create
Content-type: application/json
Authorization: Bearer xoxp-your-token

{"name":"something-urgent"}
```

Form-encoded body:

```http
POST /api/conversations.create
Content-type: application/x-www-form-urlencoded

token=xoxp-your-token&name=something-urgent
```

Response envelope (success with a warning, and failure):

```json
{
    "ok": true,
    "warning": "something_problematic",
    "stuff": "Your requested information"
}
```

```json
{
    "ok": false,
    "error": "something_bad"
}
```

## Options / Props

| Request part | Rule |
| --- | --- |
| Arguments | GET query string, `application/x-www-form-urlencoded` POST (RFC 3986), or a mix of GET and POST parameters |
| JSON body | Supported by most write methods; requires `Content-type: application/json` |
| Token | `Authorization: Bearer` header (preferred) or `token` POST parameter; never in the query string |
| TLS | HTTPS with TLS 1.2 or above and the SNI extension |

| Response field | Meaning |
| --- | --- |
| `ok` | Boolean present on every response |
| `error` | Short machine-readable code on failure |
| `warning` | Code, or comma-separated codes, returned while `ok` is `true` |

| JSON body error | Cause |
| --- | --- |
| `invalid_json` | Body cannot be parsed (bad JSON, or possibly a wrong `Content-type`; keys need double quotes) |
| `json_not_object` | Parsed, but is not a key/value object (array, string, number) |

| Other Slack API | Use |
| --- | --- |
| [Events API](./events-api.md) | Slack pushes events to the app |
| [Slack Status API](./slack-status-api.md) | Health of the Slack service |
| [Admin API](https://docs.slack.dev/admins) | Subset of Web API methods for organization administration |
| [Legacy RTM API](https://docs.slack.dev/legacy/legacy-rtm-api) | Deprecated WebSocket API |

## Notes

- With a JSON body the token must be in the `Authorization` header; it is not accepted in the query string or as a JSON attribute.
- When sending a JSON body, put every argument there; do not also pass any in the query string or a form body.
- An explicit `null` JSON value gives the attribute's default behaviour.
- From 17 February 2027, GET or HEAD requests that carry a body fail with HTTP `400` (HTTP `403` once enforced at the CloudFront edge). See the [changelog entry](https://docs.slack.dev/changelog/2026-11-get-head-requests-with-body).
- For array arguments (for example on `chat.postMessage` or `dialog.open`), prefer JSON over form encoding.
- Do not pin Slack's certificates, intermediates or CAs; they can change without notice. Use the system trust store.
- Keep tokens private and out of public repositories.
- The source pages disagree on the method count ("over 100" in the API overview, "over 200" in the Web API guide).

## Related

- [Pagination](./pagination.md)
- [Rate limits](./rate-limits.md)
- [Postman](./postman.md)
- [Method reference](https://docs.slack.dev/reference/methods)
- [Token types](https://docs.slack.dev/authentication/tokens)
