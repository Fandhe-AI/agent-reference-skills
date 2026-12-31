---
source: https://docs.slack.dev/reference/events/function_executed
---

# function_executed

Fires when a custom function from your app runs as a step in a workflow.

## Signature / Usage

```json
{
    "token": "XXYYZZ",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "function_executed",
        "function": {
            "id": "Fn123456789O",
            "callback_id": "sample_function",
            "title": "Sample function",
            "description": "Runs sample function",
            "type": "app",
            "input_parameters": [
                {
                    "type": "slack#/types/user_id",
                    "name": "user_id",
                    "description": "Message recipient",
                    "title": "User",
                    "is_required": true
                }
            ],
            "output_parameters": [
                {
                    "type": "slack#/types/user_id",
                    "name": "user_id",
                    "description": "User that completed the function",
                    "title": "Greeting",
                    "is_required": true
                }
            ],
            "app_id": "AP123456789",
            "date_created": 1694727597,
            "date_updated": 1698947481,
            "date_deleted": 0
        },
        "inputs": {
            "user_id": "USER12345678"
        },
        "function_execution_id": "Fx1234567O9L",
        "workflow_execution_id": "WxABC123DEF0",
        "event_ts": "1698958075.998738",
        "bot_access_token": "abcd-1325532282098-1322446258629-6123648410839-527a1cab3979cad288c9e20330d212cf"
    },
    "type": "event_callback",
    "authorizations": [
        {
            "team_id": "T123ABC456",
            "user_id": "U123ABC456",
            "is_bot": false,
            "is_enterprise_install": false
        }
    ],
    "event_id": "Ev123ABC456",
    "event_time": 123456789
}
```

## Options / Props

| Item | Value |
| --- | --- |
| Required scopes | — |
| Delivered by | Events |

## Notes

- Generated within a workflow run: your app needs a function used as a workflow step, and an event is dispatched as steps execute for any function your app owns.
- The official page lists no required scope.
- The example is adjusted: trailing commas in the official sample were removed.

## Related

- [Events index](./README.md)
- [Scopes](../scopes/README.md)
