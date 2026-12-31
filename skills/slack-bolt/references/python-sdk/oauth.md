---
source:
  - https://docs.slack.dev/tools/python-slack-sdk/oauth
  - https://docs.slack.dev/tools/python-slack-sdk/installation
---

# OAuth and Sign in with Slack

`slack_sdk.oauth` builds the authorize URL, manages `state` and stores installations.

## Signature / Usage

Adapted (not in the official docs): removed the doubled quotes in the button's `alt` attribute.

```python
import os
import html
from slack_sdk.oauth import AuthorizeUrlGenerator
from slack_sdk.oauth.installation_store import FileInstallationStore, Installation
from slack_sdk.oauth.state_store import FileOAuthStateStore
from flask import Flask, request, make_response

app = Flask(__name__)

state_store = FileOAuthStateStore(expiration_seconds=300, base_dir="./data")
installation_store = FileInstallationStore(base_dir="./data")

authorize_url_generator = AuthorizeUrlGenerator(
    client_id=os.environ["SLACK_CLIENT_ID"],
    scopes=["app_mentions:read", "chat:write"],
    user_scopes=["search:read"],
)

@app.route("/slack/install", methods=["GET"])
def oauth_start():
    state = state_store.issue()
    url = authorize_url_generator.generate(state)
    return f'<a href="{html.escape(url)}">' \
           f'<img alt="Add to Slack" height="40" width="139" src="https://platform.slack-edge.com/img/add_to_slack.png" srcset="https://platform.slack-edge.com/img/add_to_slack.png 1x, https://platform.slack-edge.com/img/add_to_slack@2x.png 2x" /></a>'
```

### Callback: verify state, exchange the code, save

```python
from slack_sdk.web import WebClient
client_secret = os.environ["SLACK_CLIENT_SECRET"]

@app.route("/slack/oauth/callback", methods=["GET"])
def oauth_callback():
    if "code" in request.args:
        # Verify the state parameter
        if state_store.consume(request.args["state"]):
            client = WebClient()  # no prepared token needed for this
            oauth_response = client.oauth_v2_access(
                client_id=os.environ["SLACK_CLIENT_ID"],
                client_secret=client_secret,
                code=request.args["code"]
            )
            installed_enterprise = oauth_response.get("enterprise") or {}
            is_enterprise_install = oauth_response.get("is_enterprise_install")
            installed_team = oauth_response.get("team") or {}
            installer = oauth_response.get("authed_user") or {}
            bot_token = oauth_response.get("access_token")
            installation = Installation(
                app_id=oauth_response.get("app_id"),
                enterprise_id=installed_enterprise.get("id"),
                team_id=installed_team.get("id"),
                bot_token=bot_token,
                bot_user_id=oauth_response.get("bot_user_id"),
                bot_scopes=oauth_response.get("scope"),  # comma-separated string
                user_id=installer.get("id"),
                user_token=installer.get("access_token"),
                user_scopes=installer.get("scope"),  # comma-separated string
                is_enterprise_install=is_enterprise_install,
            )
            installation_store.save(installation)

            return "Thanks for installing this app!"
        else:
            return make_response(f"Try the installation again (the state value is already expired)", 400)

    error = request.args["error"] if "error" in request.args else ""
    return make_response(f"Something is wrong with the installation (error: {html.escape(error)})", 400)
```

### Look up the token per request

(excerpt: the body of a slash command handler, after signature verification; `request` comes from Flask and `installation_store` from the first block)

Adapted (not in the official docs): passes `is_enterprise_install` to `find_bot`.

```python
enterprise_id = request.form.get("enterprise_id")
team_id = request.form["team_id"]
is_enterprise_install = request.form.get("is_enterprise_install") == "true"
bot = installation_store.find_bot(
    enterprise_id=enterprise_id,
    team_id=team_id,
    is_enterprise_install=is_enterprise_install,
)
bot_token = bot.bot_token if bot else None
```

## Options / Props

| Component | Default implementation | Role |
| --- | --- | --- |
| `InstallationStore` | `FileInstallationStore` | Saves installations and finds them by ID |
| `OAuthStateStore` | `FileOAuthStateStore` | Issues and consumes `state` |
| `AuthorizeUrlGenerator` | itself | Builds the `https://slack.com/oauth/v2/authorize` URL |
| `OpenIDConnectAuthorizeUrlGenerator` | itself | Builds the OpenID Connect authorize URL |

| `Installation` field (also set in the source) | Origin |
| --- | --- |
| `enterprise_name` | `enterprise` in the response |
| `team_name` | `team` in the response |
| `bot_id`, `enterprise_url` | `auth_test` with the bot token (`url` only for org-wide installs) |
| `incoming_webhook_url`, `incoming_webhook_channel`, `incoming_webhook_channel_id`, `incoming_webhook_configuration_url` | `incoming_webhook` in the response |
| `token_type` | Response field of the same name |

| Sign in with Slack user scope | Requirement |
| --- | --- |
| `openid` | Required |
| `email` | Optional |
| `profile` | Optional |

## Notes

- Corrected from the official docs: the source snippet doubles the quotes of the button's `alt` attribute, which breaks the HTML.
- Corrected from the official docs: the source stores `is_enterprise_install` but omits it on lookup, so `FileInstallationStore` searches a per-team path and misses an org-wide installation ([file store](https://github.com/slackapi/python-slack-sdk/blob/main/slack_sdk/oauth/installation_store/file/__init__.py)); for such installs `team` is `null` in the OAuth response ([Installing with OAuth](https://docs.slack.dev/authentication/installing-with-oauth)).
- Bolt for Python treats the body value `"true"` as an org-wide install, and for Events API requests reads `authorizations[0].is_enterprise_install` instead ([internals.py](https://github.com/slackapi/bolt-python/blob/main/slack_bolt/request/internals.py)).
- A stale or unknown `state` must be rejected; the source answers with status 400, and also handles the `error` query parameter.
- The sample proves only that your server issued the `state`, not that the same browser started the flow. In production also store it in a `Secure`, `HttpOnly` cookie at `/slack/install` and compare the two in the callback, or let Bolt for Python run the flow.
- `FileInstallationStore` writes tokens to files under `./data`: add that directory to `.gitignore` and restrict access to it.
- A missing bot record can mean the app was uninstalled or is used in a shared channel.
- Verify request signatures with `SignatureVerifier.is_valid(body=..., timestamp=..., signature=...)` before handling events.
- The bot token from `oauth.v2.access` begins with `xoxb`.
- Sign in with Slack follows OpenID Connect and is much easier to implement with slack-sdk v3.9+; `OAuthStateStore` also manages `nonce`, and `WebClient` can call `openid.connect.token`. Examples: [Flask](https://github.com/slackapi/python-slack-sdk/blob/main/integration_tests/samples/openid_connect/flask_example.py), [Sanic](https://github.com/slackapi/python-slack-sdk/blob/main/integration_tests/samples/openid_connect/sanic_example.py).
- Bolt for Python (`slack-bolt`) implements most of this flow for you.
- Module reference: [https://docs.slack.dev/tools/python-slack-sdk/reference/oauth](https://docs.slack.dev/tools/python-slack-sdk/reference/oauth).

## Related

- [OAuth scopes](./oauth-scopes.md)
- [Installing with OAuth](https://docs.slack.dev/authentication/installing-with-oauth)
