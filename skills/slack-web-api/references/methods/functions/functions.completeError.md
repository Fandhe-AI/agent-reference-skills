---
source: https://docs.slack.dev/reference/methods/functions.completeError
---

# functions.completeError

Reports that a custom function failed to complete.

## Signature / Usage

```http
POST https://slack.com/api/functions.completeError
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api functions.completeError` |
| JavaScript (Bolt) | `app.client.functions.completeError` |
| Python (Bolt) | `app.client.functions_completeError` |
| Java (Bolt) | `app.client().functionsCompleteError` |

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
| Rate limit | Tier 3: 50+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `function_execution_id` | string | yes | — | Context identifier of the function execution. Example: `Fx12345ABCDE`. |
| `error` | string | yes | — | Human-readable explanation of why the function could not complete. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `access_denied` | This actor can't access this function execution. |
| `execution_not_in_running_state` | The function execution's state no longer allows completing it. |
| `function_execution_not_found` | No matching function execution was found. |
| `unknown_method` | No such API method. |

## Notes

- The error message you send is shown to the end user in a Slack system message.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [functions methods](./README.md)
- [Scopes](../../scopes/README.md)
