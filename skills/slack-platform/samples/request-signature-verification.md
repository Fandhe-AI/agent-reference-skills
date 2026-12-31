---
source:
  - https://docs.slack.dev/tools/python-slack-sdk/web
  - https://docs.slack.dev/tools/python-slack-sdk/reference/signature
  - https://docs.slack.dev/tools/bolt-js/creating-an-app
  - https://docs.slack.dev/ai/slackbot-mcp-client
  - https://docs.slack.dev/authentication/verifying-requests-from-slack
---

# Request signature verification

Reject requests that are not signed by Slack, using the verifiers of the Python SDK and Bolt for JavaScript.

(excerpt) Start of the Flask route in [the Python SDK web guide](https://docs.slack.dev/tools/python-slack-sdk/web). The payload handling after the check is omitted, as is `import os`, which appears earlier on that page.

```python
from slack_sdk.signature import SignatureVerifier
signature_verifier = SignatureVerifier(os.environ["SLACK_SIGNING_SECRET"])

from flask import Flask, request, make_response, jsonify
app = Flask(__name__)

@app.route("/slack/events", methods=["POST"])
def slack_app():
    if not signature_verifier.is_valid_request(request.get_data(), request.headers):
        return make_response("invalid request", 403)
```

The check behind it, from [the `slack_sdk.signature` reference](https://docs.slack.dev/tools/python-slack-sdk/reference/signature), rejects old timestamps and compares in constant time:

```python
def is_valid(
    self,
    body: Union[str, bytes],
    timestamp: Optional[str],
    signature: Optional[str],
) -> bool:
    """Verifies if the given signature is valid."""
    if timestamp is None or signature is None:
        return False

    try:
        request_time = int(timestamp)
    except (TypeError, ValueError):
        return False
    if abs(self.clock.now() - request_time) > 60 * 5:
        return False

    try:
        calculated_signature = self.generate_signature(timestamp=timestamp, body=body)
    except UnicodeError:
        return False
    if calculated_signature is None:
        return False
    return isinstance(signature, str) and signature.isascii() and hmac.compare_digest(calculated_signature, signature)
```

In Bolt for JavaScript, pass the signing secret to the app ([creating an app](https://docs.slack.dev/tools/bolt-js/creating-an-app)):

```javascript
import { App } from '@slack/bolt';

// Initializes your app with your bot token and signing secret
const app = new App({
  token: process.env.SLACK_BOT_TOKEN,
  signingSecret: process.env.SLACK_SIGNING_SECRET,
});

(async () => {
  // Start your app
  await app.start(process.env.PORT || 3000);

  app.logger.info('⚡️ Bolt app is running!');
})();
```

(excerpt) For a custom route, the handler of the [Slackbot MCP client example](../references/ai-agents/mcp-client.md) calls `isValidSlackRequest`, imported from `@slack/bolt`; the app setup and the MCP handling are omitted.

Adapted (not in the official docs): the signing secret is passed as is, not through a template string.

```javascript
const chunks = [];
for await (const chunk of req) {
  chunks.push(chunk);
}
const rawBody = Buffer.concat(chunks).toString();

if (
  !isValidSlackRequest({
    signingSecret: process.env.SLACK_SIGNING_SECRET,
    headers: /** @type {any} */ (req.headers),
    body: rawBody,
  })
) {
  res.writeHead(401, { "Content-Type": "application/json" });
  return res.end(
    JSON.stringify({
      jsonrpc: "2.0",
      error: { code: -32600, message: "Invalid request" },
      id: null,
    }),
  );
}
```

## Notes

- Corrected from the official docs: the source wraps the secret in a template string, so an unset variable becomes the known text `undefined` and forged signatures would pass. With the plain value, `isValidSlackRequest` returns `false` when the secret is missing.
- Compute the signature over the raw body, before any form or JSON parsing.
- The reference page of `isValidSlackRequest` does not describe its replay window or comparison method. The rules to meet are in [verifying requests](../references/auth/verifying-requests.md).
