---
source: https://docs.slack.dev/tools/bolt-python/concepts/lazy-listeners
---

# Lazy listeners on AWS Lambda

Acknowledge a slash command within 3 seconds and run the slow work in a lazy listener on AWS Lambda.

`main.py`:

Adapted (not in the official docs): the lazy function stops when the command has no text.

```python
from slack_bolt import App
from slack_bolt.adapter.aws_lambda import SlackRequestHandler

# process_before_response must be True when running on FaaS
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
    ack=respond_to_slack_within_3_seconds,  # responsible for calling `ack()`
    lazy=[run_long_process]  # unable to call `ack()` / can have multiple functions
)

def handler(event, context):
    slack_handler = SlackRequestHandler(app=app)
    return slack_handler.handle(event, context)
```

IAM policy for the function:

Adapted (not in the official docs): `Resource` is narrowed from `"*"` in the source to this one function.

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

Deploy with `python-lambda`:

Adapted (not in the official docs): the signing secret and bot token are quoted placeholders.

```bash
pip install slack_bolt
# Save the source code as main.py
# and refer handler as `handler: main.handler` in config.yaml

# https://pypi.org/project/python-lambda/
pip install python-lambda

# Configure config.yml properly
# lambda:InvokeFunction & lambda:GetFunction are required for running lazy listeners
export SLACK_SIGNING_SECRET="your-signing-secret"
export SLACK_BOT_TOKEN="xoxb-your-bot-token"
echo 'slack_bolt' > requirements.txt
lambda deploy --config-file config.yaml --requirements requirements.txt
```

## Notes

- Bolt runs the lazy functions whatever `ack` answered, so each one has to check the input itself.
- Corrected from the official docs: the source has no such check, so a command without text still runs the long task and posts a completion message after the usage hint.
- Lazy listeners exist only in Bolt for Python. A lazy function cannot call `ack()`.
- In the app settings, create the `/start-process` command (`commands` bot scope) with the deployed function's HTTPS endpoint as its Request URL.
- The `export` lines only set variables in your shell. `config.yaml` has to pass `SLACK_SIGNING_SECRET` and `SLACK_BOT_TOKEN` on under `environment_variables`, as in the [Bolt for Python example config](https://github.com/slackapi/bolt-python/blob/main/examples/aws_lambda/lazy_aws_lambda_config.yaml).
- Running lazy listeners needs both `lambda:InvokeFunction` and `lambda:GetFunction`.
- The source calls the `python-lambda` configuration file both `config.yml` and `config.yaml`.
