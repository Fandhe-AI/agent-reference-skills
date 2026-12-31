---
source: https://docs.slack.dev/reference/methods/api.test
---

# api.test

Tests your API calling code.

## Signature / Usage

```http
POST https://slack.com/api/api.test
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api api.test` |
| JavaScript (Bolt) | `app.client.api.test` |
| Python (Bolt) | `app.client.api_test` |
| Java (Bolt) | `app.client().apiTest` |

Example success response:

```json
{
  "ok": true,
  "args": {
    "foo": "bar"
  }
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | — |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 4: 100+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `error` | string | no | — | Error value you want the response to return. Example: `my_error`. |

## Notes

- Also serves as a basic check that the Web API is working.
- A Sign in with Slack token cannot be used.
- Extra parameters such as `foo=bar` are echoed back.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [api methods](./README.md)
- [Scopes](../../scopes/README.md)
