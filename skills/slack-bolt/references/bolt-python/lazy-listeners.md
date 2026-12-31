---
source: https://docs.slack.dev/tools/bolt-python/concepts/lazy-listeners
---

# Lazy listeners (FaaS)

A Bolt for Python only pattern for runtimes that stop once the HTTP response is sent: a fast `ack` function plus `lazy` functions for slow work.

## Signature / Usage

Adapted (not in the official docs): the lazy function stops when the command has no text.

```python
from slack_bolt import App
from slack_bolt.adapter.aws_lambda import SlackRequestHandler

app = App(process_before_response=True)

def respond_to_slack_within_3_seconds(body, ack):
    text = body.get("text")
    if text is None or len(text) == 0:
        ack(":x: Usage: /start-process (description here)")
    else:
        ack(f"Accepted! (task: {body['text']})")

import time
def run_long_process(respond, body):
    if not body.get("text"):
        return
    time.sleep(5)  # longer than 3 seconds
    respond(f"Completed! (task: {body['text']})")

app.command("/start-process")(
    ack=respond_to_slack_within_3_seconds,
    lazy=[run_long_process]
)

def handler(event, context):
    slack_handler = SlackRequestHandler(app=app)
    return slack_handler.handle(event, context)
```

The Lambda example needs these IAM permissions:

Adapted (not in the official docs): `Resource` is narrowed from `*` to one function ARN.

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "VisualEditor0",
            "Effect": "Allow",
            "Action": [
                "lambda:InvokeFunction",
                "lambda:GetFunction"
            ],
            "Resource": "arn:aws:lambda:<region>:<account-id>:function:<function-name>"
        }
    ]
}
```

## Options / Props

| Name | Description |
| --- | --- |
| `process_before_response` | `True` delays the HTTP response until the listener finishes |
| `ack` | Callable that must call `ack()` inside 3 seconds |
| `lazy` | List of callables for long work; they cannot use `ack()` |

## Notes

- Bolt runs the lazy functions whatever `ack` answered, so each one has to check the input itself.
- Corrected from the official docs: the source has no such check, so a command without text still runs the long task and posts a completion message after the usage hint.
- With `process_before_response=True`, listener work must still finish within 3 seconds, including event listeners that never call `ack()`.
- Lazy functions are passed as keyword arguments, not through a decorator.
- Corrected from the official docs: the sample IAM policy grants invoke and read access on every function (`"Resource": "*"`), more than lazy listeners need for their own function.

## Related

- [Adapters](./adapters.md)
- [Actions, commands, shortcuts and options](./interactivity.md)
