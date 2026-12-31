---
source:
  - https://docs.slack.dev/reference/events/url_verification
  - https://docs.slack.dev/apis/events-api
  - https://docs.slack.dev/authentication/verifying-requests-from-slack
  - https://docs.slack.dev/tools/python-slack-sdk/web
---

# Receive Events API requests over HTTP

The pieces of an HTTP Request URL: the verification request, the challenge response, the signature check and an event payload.

The request sent when you configure the Request URL, from <https://docs.slack.dev/reference/events/url_verification>:

Adapted (not in the official docs): the verification token is replaced with a placeholder.

```json
{
    "token": "your-verification-token",
    "challenge": "3eZbrw1aBm2rZgRNFdxV2595E9CY3gmdALWMmHkvFXO7tYXAYM8P",
    "type": "url_verification"
}
```

Answer with the `challenge` value, as plain text or as JSON (same page):

```http
HTTP 200 OK
Content-type: text/plain
3eZbrw1aBm2rZgRNFdxV2595E9CY3gmdALWMmHkvFXO7tYXAYM8P
```

```http
HTTP 200 OK
Content-type: application/json
{"challenge":"3eZbrw1aBm2rZgRNFdxV2595E9CY3gmdALWMmHkvFXO7tYXAYM8P"}
```

Signature check with the Python SDK in Flask (excerpt), from <https://docs.slack.dev/tools/python-slack-sdk/web>:

Adapted (not in the official docs): `import os` is added, and the omitted rest of the handler is replaced with a challenge response and an HTTP 200 acknowledgement.

```python
import os
from slack_sdk.signature import SignatureVerifier
signature_verifier = SignatureVerifier(os.environ["SLACK_SIGNING_SECRET"])

from flask import Flask, request, make_response, jsonify
app = Flask(__name__)

@app.route("/slack/events", methods=["POST"])
def slack_app():
    if not signature_verifier.is_valid_request(request.get_data(), request.headers):
        return make_response("invalid request", 403)

    payload = request.get_json()
    if payload["type"] == "url_verification":
        return make_response(jsonify(challenge=payload["challenge"]), 200)
    return make_response("", 200)
```

A dispatched `reaction_added` event, from <https://docs.slack.dev/apis/events-api>:

Adapted (not in the official docs): the verification token is replaced with a placeholder.

```json
{
    "token": "your-verification-token",
    "team_id": "T123ABC456",
    "api_app_id": "A123ABC456",
    "event": {
        "type": "reaction_added",
        "user": "U123ABC456",
        "item": {
            "type": "message",
            "channel": "C123ABC456",
            "ts": "1464196127.000002",
            "channel_type": "channel"
        },
        "reaction": "slightly_smiling_face",
        "item_user": "U222222222",
        "event_ts": "1465244570.336841"
    },
    "type": "event_callback",
    "authorizations": [
        {
            "enterprise_id": "E123ABC456",
            "team_id": "T123ABC456",
            "user_id": "U123ABC456",
            "is_bot": false
        }
    ],
    "event_id": "Ev123ABC456",
    "event_context": "EC123ABC456",
    "event_time": 1234567890
}
```

## Notes

- Verify the signature first, then branch on `type`: `url_verification` gets the challenge response, `event_callback` gets an HTTP 2xx.
- Use the raw request body, before it is deserialized. The request timestamp should be within five minutes of local time.
- Respond within three seconds and process events separately (queue). A failed delivery is retried three times, with `x-slack-retry-num` and `x-slack-retry-reason` headers.
- Ignore the deprecated `token` field and rely on the signing secret.
- Corrected from the official docs: the excerpt lacks `import os`, and cut off after the signature check it returns nothing for a valid request; the challenge response follows the `url_verification` event page.
