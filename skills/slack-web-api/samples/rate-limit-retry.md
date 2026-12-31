---
source:
  - https://docs.slack.dev/apis/web-api/rate-limits
  - https://docs.slack.dev/tools/python-slack-sdk/web
  - https://docs.slack.dev/tools/node-slack-sdk/web-api
---

# Retry after HTTP 429

Wait for the number of seconds in `Retry-After`, then repeat the rate-limited call.

The response, from <https://docs.slack.dev/apis/web-api/rate-limits>:

```http
HTTP/1.1 429 Too Many Requests
Retry-After: 30
```

Manual handling in Python, from <https://docs.slack.dev/tools/python-slack-sdk/web>:

> **Warning**: this demo posts in an endless loop. It retries a rate-limited call once; a second 429 on that retry ends the script with an exception. Do not run it against a real channel as is.

```python
import os
import time
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError

client = WebClient(token=os.environ["SLACK_BOT_TOKEN"])

# Simple wrapper for sending a Slack message
def send_slack_message(channel, message):
    return client.chat_postMessage(
        channel=channel,
        text=message
    )

# Make the API call and save results to `response`
channel = "#random"
message = "Hello, from Python!"
# Do until being rate limited
while True:
    try:
        response = send_slack_message(channel, message)
    except SlackApiError as e:
        if e.response.status_code == 429:
            # The `Retry-After` header will tell you how long to wait before retrying
            delay = int(e.response.headers['Retry-After'])
            print(f"Rate limited. Retrying in {delay} seconds")
            time.sleep(delay)
            response = send_slack_message(channel, message)
        else:
            # other errors
            raise e
```

The built-in Python retry handler, from the same page:

```python
import os
from slack_sdk.web import WebClient
client = WebClient(token=os.environ["SLACK_BOT_TOKEN"])

# This handler does retries when HTTP status 429 is returned
from slack_sdk.http_retry.builtin_handlers import RateLimitErrorRetryHandler
rate_limit_handler = RateLimitErrorRetryHandler(max_retry_count=1)

# Enable rate limited error retries as well
client.retry_handlers.append(rate_limit_handler)
```

Observing the Node client's automatic retries, from <https://docs.slack.dev/tools/node-slack-sdk/web-api>:

```javascript
const { WebClient, WebClientEvent } = require('@slack/web-api');
const token = process.env.SLACK_TOKEN;

const web = new WebClient(token);

web.on(WebClientEvent.RATE_LIMITED, (numSeconds, { url }) => {
  console.log(`A rate-limiting error occurred while calling ${url} and the app is going to retry in ${numSeconds} seconds.`);
});
```

Turning the automatic retries off, from the same page:

```javascript
const { WebClient } = require('@slack/web-api');
const token = process.env.SLACK_TOKEN;

// Setting the rejectRateLimitedCalls option to true turns off automatic retries
const web = new WebClient(token, { rejectRateLimitedCalls: true });
```

## Notes

- A 429 applies to that method for that workspace. Other methods, and other workspaces, are not restricted.
- With `rejectRateLimitedCalls`, errors have the code `ErrorCode.RateLimitedError` and a `retryAfter` property in seconds.
- In general, post no more than 1 message per second per channel; short bursts are allowed.
