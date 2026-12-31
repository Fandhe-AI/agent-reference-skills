---
source: https://docs.slack.dev/tools/python-slack-sdk/web
---

# Web client: modals

Open modals with `views_open`, change them with `views_update` or a `response_action` reply.

## Signature / Usage

(excerpt: `client` is a `WebClient` and `payload` the parsed interaction payload, both set up by your request handler)

```python
api_response = client.views_open(
    trigger_id=payload["trigger_id"],
    view={
        "type": "modal",
        "callback_id": "modal-id",
        "title": {
            "type": "plain_text",
            "text": "Awesome Modal"
        },
        "submit": {
            "type": "plain_text",
            "text": "Submit"
        },
        "blocks": [
            {
                "type": "input",
                "block_id": "b-id",
                "label": {
                    "type": "plain_text",
                    "text": "Input label",
                },
                "element": {
                    "action_id": "a-id",
                    "type": "plain_text_input",
                }
            }
        ]
    }
)
```

### Verify the request and read a submission

(excerpt: the global shortcut branch that calls `views_open` is left out)

Adapted (not in the official docs): added the `os` and `json` imports.

```python
import os
import json
from slack_sdk.signature import SignatureVerifier
from flask import Flask, request, make_response, jsonify

app = Flask(__name__)
signature_verifier = SignatureVerifier(os.environ["SLACK_SIGNING_SECRET"])

@app.route("/slack/events", methods=["POST"])
def slack_app():
    if not signature_verifier.is_valid_request(request.get_data(), request.headers):
        return make_response("invalid request", 403)

    if "payload" in request.form:
        payload = json.loads(request.form["payload"])
        if (
            payload["type"] == "view_submission"
            and payload["view"]["callback_id"] == "modal-id"
        ):
            # Handle a data submission request from the modal
            submitted_data = payload["view"]["state"]["values"]
            # Close this modal with an empty response body
            return make_response("", 200)

    return make_response("", 404)
```

### Update the view on submission

(excerpt: replaces the empty `view_submission` reply in the handler above, where `make_response` and `jsonify` are imported)

```python
return make_response(
    jsonify(
        {
            "response_action": "update",
            "view": {
                "type": "modal",
                "title": {"type": "plain_text", "text": "Accepted"},
                "close": {"type": "plain_text", "text": "Close"},
                "blocks": [
                    {
                        "type": "section",
                        "text": {
                            "type": "plain_text",
                            "text": "Thanks for submitting the data!",
                        },
                    }
                ],
            },
        }
    ),
    200,
)
```

## Options / Props

| Name | Description |
| --- | --- |
| `trigger_id` | Taken from the incoming payload; required by `views_open` |
| `view_id`, `hash` | Passed to `views_update`, from `payload["view"]["id"]` and `payload["view"]["hash"]` |
| `private_metadata` | String of your own data stored on the view |
| `response_action` | `update`, `push` or `errors` in the reply to `view_submission` |

## Notes

- Modals use message blocks plus the `input` block.
- Use `views.update` when handling `block_actions`; use [`views.push`](https://docs.slack.dev/reference/methods/views.push) to stack a new view.
- To open the modal from a global shortcut, add a branch for `payload["type"] == "shortcut"` that calls `views_open`; the source uses the callback ID `open-modal-shortcut` and needs Interactivity enabled with a public Request URL. The handler above answers that request with 404.
- Corrected from the official docs: the request handler example uses `os` and `json` without importing them.
- Guide: [Modals](https://docs.slack.dev/surfaces/modals).
- Class reference: [https://docs.slack.dev/tools/python-slack-sdk/reference/web](https://docs.slack.dev/tools/python-slack-sdk/reference/web).

## Related

- [OAuth](./oauth.md)
- [Socket Mode](./socket-mode.md)
