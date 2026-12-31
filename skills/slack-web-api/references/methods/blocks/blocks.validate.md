---
source: https://docs.slack.dev/reference/methods/blocks.validate
---

# blocks.validate

Validates Block Kit JSON for blocks, messages or views.

## Signature / Usage

```http
POST https://slack.com/api/blocks.validate
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api blocks.validate` |
| JavaScript (Bolt) | `app.client.blocks.validate` |
| Python (Bolt) | `app.client.blocks_validate` |
| Java (Bolt) | `app.client().blocksValidate` |

Example success response:

```json
{
  "ok": true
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
| Rate limit | Special rate limits apply. |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `blocks` | string | no | — | JSON-encoded blocks array (max 100000 characters). Exactly one of `blocks`, `view` or `message` is required. Example: `[{"type": "section", "text": {"type": "plain_text", "text": "Hello world"}}]`. |
| `message` | string | no | — | JSON-encoded message payload (max 100000 characters). Exactly one of `blocks`, `view` or `message` is required. Example: `{"blocks": [{"type": "section", "text": {"type": "plain_text", "text": "Hello world"}}]}`. |
| `view` | string | no | — | JSON-encoded view payload (max 100000 characters). Exactly one of `blocks`, `view` or `message` is required. Example: `{"type": "modal", "title": {"type": "plain_text", "text": "My Modal"}, "blocks": [{"type": "section", "text": {"type": "plain_text", "text": "Hello"}}]}`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `invalid_arguments` | Provide exactly one of `blocks`, `view` or `message` as valid JSON; see `response_metadata.messages` for details. |
| `invalid_blocks` | The blocks array failed validation; `errors` lists each issue with a JSON pointer to the element, the failed constraint and the expected value. |
| `invalid_message` | Payload validation failed; `errors` lists each issue with a JSON pointer to the bad element, the failed constraint, and the expected value. |
| `invalid_view` | View payload validation failed; `errors` lists each issue with a JSON pointer to the bad element, the failed constraint, and the expected value. |
| `ratelimited` | Too many requests; slow down and retry after a short wait. |

## Notes

- Checks against the Block Kit schema; send only one of a blocks array, a full message or a full view per call.
- Failures return an `errors` array with `pointer` (JSON pointer such as `/0/text/type`), `code` (such as `failed_constraint`), `message` and `constraint` (what was expected).
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [blocks methods](./README.md)
- [Scopes](../../scopes/README.md)
