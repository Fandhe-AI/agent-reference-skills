---
source:
  - https://docs.slack.dev/tools/bolt-python/concepts/adapters
  - https://docs.slack.dev/tools/bolt-python/concepts/custom-adapters
  - https://docs.slack.dev/tools/bolt-python/reference/adapter
  - https://docs.slack.dev/tools/bolt-python/reference/adapter/aiohttp
  - https://docs.slack.dev/tools/bolt-python/reference/adapter/asgi
  - https://docs.slack.dev/tools/bolt-python/reference/adapter/aws_lambda
  - https://docs.slack.dev/tools/bolt-python/reference/adapter/falcon
  - https://docs.slack.dev/tools/bolt-python/reference/adapter/tornado
  - https://docs.slack.dev/tools/bolt-python/reference/adapter/wsgi
  - https://docs.slack.dev/tools/bolt-python/reference/adapter/asgi/aiohttp
  - https://docs.slack.dev/tools/bolt-python/reference/adapter/bottle
  - https://docs.slack.dev/tools/bolt-python/reference/adapter/cherrypy
  - https://docs.slack.dev/tools/bolt-python/reference/adapter/django
  - https://docs.slack.dev/tools/bolt-python/reference/adapter/fastapi
  - https://docs.slack.dev/tools/bolt-python/reference/adapter/flask
  - https://docs.slack.dev/tools/bolt-python/reference/adapter/google_cloud_functions
  - https://docs.slack.dev/tools/bolt-python/reference/adapter/pyramid
  - https://docs.slack.dev/tools/bolt-python/reference/adapter/sanic
  - https://docs.slack.dev/tools/bolt-python/reference/adapter/starlette
---

# HTTP adapters

Adapters turn a web framework's request into a `BoltRequest`, call the app, and turn the `BoltResponse` back.

## Signature / Usage

Adapted (not in the official docs): `import os` is added.

```python
import os
from slack_bolt import App
app = App(
    signing_secret=os.environ.get("SLACK_SIGNING_SECRET"),
    token=os.environ.get("SLACK_BOT_TOKEN")
)

from flask import Flask, request
flask_app = Flask(__name__)

from slack_bolt.adapter.flask import SlackRequestHandler
handler = SlackRequestHandler(app)

@flask_app.route("/slack/events", methods=["POST"])
def slack_events():
    return handler.handle(request)
```

Writing your own:

```python
from flask import Request, Response, make_response

from slack_bolt.app import App
from slack_bolt.request import BoltRequest
from slack_bolt.response import BoltResponse

def to_bolt_request(req: Request) -> BoltRequest:
    return BoltRequest(
        body=req.get_data(as_text=True),
        query=req.query_string.decode("utf-8"),
        headers=req.headers,
    )

def to_flask_response(bolt_resp: BoltResponse) -> Response:
    resp: Response = make_response(bolt_resp.body, bolt_resp.status)
    for k, values in bolt_resp.headers.items():
        for v in values:
            resp.headers.add_header(k, v)
    return resp

class SlackRequestHandler:
    def __init__(self, app: App):
        self.app = app

    def handle(self, req: Request) -> Response:
        if req.method == "POST":
            bolt_resp: BoltResponse = self.app.dispatch(to_bolt_request(req))
            return to_flask_response(bolt_resp)

        return make_response("Not Found", 404)
```

## Options / Props

| `slack_bolt.adapter.` module | Main class | Note |
| --- | --- | --- |
| `flask`, `django`, `bottle`, `cherrypy`, `pyramid`, `google_cloud_functions` | `SlackRequestHandler(app)` | |
| `fastapi`, `starlette` | `SlackRequestHandler(app)` | Also an `async_handler` submodule |
| `sanic` | `AsyncSlackRequestHandler(app)` | For `AsyncApp` |
| `asgi` | `SlackRequestHandler(app, path="/slack/events")` | `AsyncSlackRequestHandler` for `AsyncApp` in `asgi.aiohttp` |
| `wsgi` | `SlackRequestHandler(app, path="/slack/events")` | |
| `aws_lambda` | `SlackRequestHandler(app)` | Also Chalice handler and `LambdaS3OAuthFlow` |
| `falcon` | `SlackAppResource(app)` | |
| `tornado` | `SlackEventsHandler`, `SlackOAuthHandler` | Tornado `RequestHandler` classes; has `async_handler` |
| `aiohttp` | functions `to_bolt_request`, `to_aiohttp_response` | |
| `socket_mode` | see [Socket Mode](./socket-mode.md) | |

| `BoltRequest` argument | Required | Description |
| --- | --- | --- |
| `body: str` | yes | Raw request body |
| `query` | no | Query string |
| `headers` | no | Request headers |
| `context` | no | `BoltContext` |

## Notes

- Corrected from the official docs: the Flask example calls `os.environ` without importing `os`.
- The default server is Python's built-in `HTTPServer`; fine for local work, not for production.
- A custom adapter needs a constructor storing the `App` and a handler (usually `handle()`) that builds the request and dispatches it.
- The Flask-style custom example leaves out OAuth.
- The AWS Lambda handler serves GET as OAuth install / callback when `oauth_flow` exists, and POST as dispatch.
- Full list and samples: the [`examples`](https://github.com/slackapi/bolt-python/tree/main/examples) folder.

## Related

- [Lazy listeners](./lazy-listeners.md)
- [OAuth and authorization](./oauth.md)
