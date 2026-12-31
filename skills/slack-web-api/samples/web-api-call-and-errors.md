---
source:
  - https://docs.slack.dev/apis/web-api
  - https://docs.slack.dev/tools/node-slack-sdk/web-api
  - https://docs.slack.dev/tools/python-slack-sdk/web
---

# Call the Web API and handle errors

Post a message over raw HTTP, JavaScript or Python, and handle the `ok` / `error` result.

cURL, from <https://docs.slack.dev/apis/web-api>:

Adapted (not in the official docs): the token is replaced with `$SLACK_BOT_TOKEN` in double quotes, and a stray `<` after the URL is removed.

```bash
curl -X POST -H "Authorization: Bearer $SLACK_BOT_TOKEN" \
-H 'Content-type: application/json' \
--data '{"channel":"C123ABC456","text":"I hope the tour went well, Mr. Wonka.","attachments": [{"text":"Who wins the lifetime supply of chocolate?","fallback":"You could be telling the computer exactly what it can do with a lifetime supply of chocolate.","color":"#3AA3E3","attachment_type":"default","callback_id":"select_simple_1234","actions":[{"name":"winners_list","text":"Who should win?","type":"select","data_source":"users"}]}]}' \
https://slack.com/api/chat.postMessage
```

Success and failure responses, from the same page:

```json
{
    "ok": true,
    "stuff": "This is good"
}
```

```json
{
    "ok": false,
    "error": "something_bad"
}
```

JavaScript client setup, from <https://docs.slack.dev/tools/node-slack-sdk/web-api>:

```javascript
const { WebClient } = require('@slack/web-api');

// Read a token from the environment variables
const token = process.env.SLACK_TOKEN;

// Initialize
const web = new WebClient(token);
```

Posting a message, from the same page:

```javascript
// Given some known conversation ID (representing a public channel, private channel, DM or group DM)
const conversationId = '...';

(async () => {

  // Post a message to the channel, and await the result.
  // Find more arguments and details of the response: /reference/methods/chat.postMessage
  const result = await web.chat.postMessage({
    text: 'Hello world!',
    channel: conversationId,
  });

  // The result contains an identifier for the message, `ts`.
  console.log(`Successfully send message ${result.ts} in conversation ${conversationId}`);
})();
```

Error handling, from the same page:

```javascript
// Import ErrorCode from the package
const { WebClient, ErrorCode } = require('@slack/web-api');

(async () => {

  try {
    // This method call should fail because we're giving it a bogus user ID to lookup.
    const response = await web.users.info({ user: '...' });
  } catch (error) {
    // Check the code property, and when it's a PlatformError, log the whole response.
    if (error.code === ErrorCode.PlatformError) {
      console.log(error.data);
    } else {
      // Some other error, oh no!
      console.log('Well, that was unexpected.');
    }
  }
})();
```

Python, from <https://docs.slack.dev/tools/python-slack-sdk/web>:

Adapted (not in the official docs): the `DEBUG` log level is lowered to `INFO`, and an `assert` that silently swallows the failure is replaced with printing the error code.

```python
import logging
logging.basicConfig(level=logging.INFO)

import os
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError

slack_token = os.environ["SLACK_BOT_TOKEN"]
client = WebClient(token=slack_token)

try:
    response = client.chat_postMessage(
        channel="C0XXXXXX",
        text="Hello from your app! :tada:"
    )
except SlackApiError as e:
    # You will get a SlackApiError if "ok" is False
    print(f"Got an error: {e.response['error']}")
```

## Notes

- Fixed in the cURL example: the official command ends with a stray `<` after the URL.
- The JavaScript setup reads `SLACK_TOKEN`; the other examples use `SLACK_BOT_TOKEN`.
- With raw HTTP, check `ok` yourself. The Node client rejects the promise and the Python client raises `SlackApiError`.
- `ok: true` can still come with a `warning` code (or a comma-separated list).
- Posting needs `chat:write`; looking up a user with `users.info` needs `users:read`.
- The bot must be in the channel, unless it has `chat:write.public` and the channel is public.
- Corrected from the official docs: `DEBUG` logging writes request and response bodies to the log, and asserting a non-empty error code lets a failed call pass unnoticed; the `print` line is from the same Python SDK page.
