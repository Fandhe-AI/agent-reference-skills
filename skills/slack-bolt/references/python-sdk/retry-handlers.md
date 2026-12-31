---
source:
  - https://docs.slack.dev/tools/python-slack-sdk/web
  - https://docs.slack.dev/tools/python-slack-sdk/webhook
  - https://docs.slack.dev/tools/python-slack-sdk/audit-logs
  - https://docs.slack.dev/tools/python-slack-sdk/scim
---

# Retry handlers

The Web, webhook, Audit Logs and SCIM clients share a pluggable retry mechanism.

## Signature / Usage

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

### Custom handler

```python
import socket
from typing import Optional
from slack_sdk.http_retry import (RetryHandler, RetryState, HttpRequest, HttpResponse)
from slack_sdk.http_retry.builtin_interval_calculators import BackoffRetryIntervalCalculator
from slack_sdk.http_retry.jitter import RandomJitter

class MyRetryHandler(RetryHandler):
    def _can_retry(
        self,
        *,
        state: RetryState,
        request: HttpRequest,
        response: Optional[HttpResponse] = None,
        error: Optional[Exception] = None
    ) -> bool:
        # [Errno 104] Connection reset by peer
        return error is not None and isinstance(error, socket.error) and error.errno == 104

client = WebClient(
    token=os.environ["SLACK_BOT_TOKEN"],
    retry_handlers=[MyRetryHandler(
        max_retry_count=1,
        interval_calculator=BackoffRetryIntervalCalculator(
            backoff_factor=0.5,
            jitter=RandomJitter(),
        ),
    )],
)
```

## Options / Props

| Name | Description |
| --- | --- |
| `ConnectionErrorRetryHandler` | Only handler enabled by default: one retry with exponential backoff and jitter on connectivity failures |
| `RateLimitErrorRetryHandler` | Built-in, opt-in; retries on HTTP 429 |
| `retry_handlers` | Constructor argument and appendable list on the client |
| `max_retry_count` | Maximum number of retries |
| `interval_calculator` | Delay strategy, e.g. `BackoffRetryIntervalCalculator` |
| `RetryHandler`, `AsyncRetryHandler` | Base classes to inherit for sync and asyncio apps |

## Notes

- Passing a list to the constructor supplies your own set of handlers.
- asyncio apps use the `Async`-prefixed counterparts in the corresponding modules.
- For a sync handler, implement `_can_retry` (plus `prepare_for_next_attempt` if the delay logic differs) and leave `can_retry` alone, since it enforces `max_retry_count`; `AsyncRetryHandler` uses `_can_retry_async` and `prepare_for_next_attempt_async` ([handler.py](https://github.com/slackapi/python-slack-sdk/blob/main/slack_sdk/http_retry/handler.py), [async_handler.py](https://github.com/slackapi/python-slack-sdk/blob/main/slack_sdk/http_retry/async_handler.py)).
- Source of the async handlers: [async_handler.py](https://github.com/slackapi/python-slack-sdk/blob/main/slack_sdk/http_retry/async_handler.py).
- Module reference: [https://docs.slack.dev/tools/python-slack-sdk/reference/http_retry](https://docs.slack.dev/tools/python-slack-sdk/reference/http_retry).

## Related

- [Async client and rate limits](./web-client-async-and-rate-limits.md)
- [Webhook client](./webhook-client.md)
- [Audit Logs client](./audit-logs.md)
- [SCIM client](./scim.md)
