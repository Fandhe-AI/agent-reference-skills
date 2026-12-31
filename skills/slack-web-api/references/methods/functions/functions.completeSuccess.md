---
source: https://docs.slack.dev/reference/methods/functions.completeSuccess
---

# functions.completeSuccess

Reports that a custom function completed successfully.

## Signature / Usage

```http
POST https://slack.com/api/functions.completeSuccess
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api functions.completeSuccess` |
| JavaScript (Bolt) | `app.client.functions.completeSuccess` |
| Python (Bolt) | `app.client.functions_completeSuccess` |
| Java (Bolt) | `app.client().functionsCompleteSuccess` |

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
| `outputs` | object | yes | — | JSON object of results matching the function's output parameters schema in the manifest. Example: `{"customer_id": "U0BPQUNTA"}`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `access_denied` | This actor can't access this function execution. |
| `execution_not_in_running_state` | The function execution's state no longer allows completing it. |
| `function_execution_not_found` | No matching function execution was found. |
| `parameter_validation_failed` | Validating the outputs against the Function parameters failed; see the API response for details. |
| `unknown_method` | No such API method. |

## Notes

- The `outputs` object must match the output parameters schema that the app manifest defines for the function.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [functions methods](./README.md)
- [Scopes](../../scopes/README.md)
