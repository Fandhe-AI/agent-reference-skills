---
source:
  - https://docs.slack.dev/apis/web-api/pagination
  - https://docs.slack.dev/tools/node-slack-sdk/web-api
  - https://docs.slack.dev/tools/python-slack-sdk/web
---

# Fetch every item with cursor pagination

Collect a whole list by following `response_metadata.next_cursor` until it is empty.

First page over HTTP, from <https://docs.slack.dev/apis/web-api/pagination>:

Adapted (not in the official docs): the token is replaced with a placeholder.

```http
GET https://slack.com/api/users.list?limit=2
Authorization: Bearer xoxb-your-token
```

Next page, from the same page. The returned cursor goes back as `cursor`, URL-encoded:

Adapted (not in the official docs): the token is replaced with a placeholder.

```http
GET https://slack.com/api/users.list?limit=2&cursor=dXNlcjpVMEc5V0ZYTlo%3D
Authorization: Bearer xoxb-your-token
```

Node async iteration, from <https://docs.slack.dev/tools/node-slack-sdk/web-api>:

```javascript
(async () => {
  let result;

  // Async iteration is similar to a simple for loop.
  // Use only the first two parameters to get an async iterator.
  for await (const page of web.paginate('something.list', { name: 'value' })) {
    // You can inspect each page, find your result, and stop the loop with a `break` statement
    if (containsTheThing(page.something)) {
      result = page.something.thing;
      break;
    }
  }
})();
```

Python, collecting every conversation, from <https://docs.slack.dev/tools/python-slack-sdk/web>:

```python
import os
from slack_sdk import WebClient

client = WebClient(token=os.environ["SLACK_BOT_TOKEN"])
conversations = []
for page in client.conversations_list(limit=200):
    conversations.extend(page["channels"])
```

## Notes

- In the Node example, `something.list` and `containsTheThing` are placeholders, and `web` is an initialized `WebClient`. To fetch everything, use a real method and do not `break`.
- A page may hold fewer items than `limit` even when more remain. Stop only when `next_cursor` is empty, null or absent.
- 100 to 200 items per call are recommended. The `limit` maximum is 1000, may vary per method and can change.
- Do not persist cursors for hours or days. A bad or stale one returns `invalid_cursor`.
- `files.list` uses `page` / `count` paging. `search.messages` accepts `page` / `count` as well as `cursor` (send `*` on the first call).
- `users.list` needs `users:read`. `conversations.list` returns public channels by default and needs `channels:read` for them.
