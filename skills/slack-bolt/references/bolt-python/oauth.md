---
source:
  - https://docs.slack.dev/tools/bolt-python/concepts/authorization
  - https://docs.slack.dev/tools/bolt-python/concepts/authenticating-oauth
  - https://docs.slack.dev/tools/bolt-python/concepts/token-rotation
  - https://docs.slack.dev/tools/bolt-python/reference/oauth
  - https://docs.slack.dev/tools/bolt-python/reference/authorization
---

# OAuth and authorization

Multi-workspace apps either use built-in OAuth (`oauth_settings`) or supply an `authorize` function.

## Signature / Usage

```python
import os
from slack_bolt import App
from slack_bolt.oauth.oauth_settings import OAuthSettings
from slack_sdk.oauth.installation_store import FileInstallationStore
from slack_sdk.oauth.state_store import FileOAuthStateStore

oauth_settings = OAuthSettings(
    client_id=os.environ["SLACK_CLIENT_ID"],
    client_secret=os.environ["SLACK_CLIENT_SECRET"],
    scopes=["channels:read", "groups:read", "chat:write"],
    installation_store=FileInstallationStore(base_dir="./data/installations"),
    state_store=FileOAuthStateStore(expiration_seconds=600, base_dir="./data/states")
)

app = App(
    signing_secret=os.environ["SLACK_SIGNING_SECRET"],
    oauth_settings=oauth_settings
)
```

Custom result pages:

```python
from slack_bolt.oauth.callback_options import CallbackOptions, SuccessArgs, FailureArgs
from slack_bolt.response import BoltResponse

def success(args: SuccessArgs) -> BoltResponse:
    assert args.request is not None
    return BoltResponse(
        status=200,  # you can redirect users too
        body="Your own response to end-users here"
    )

def failure(args: FailureArgs) -> BoltResponse:
    assert args.request is not None
    assert args.reason is not None
    return BoltResponse(
        status=args.suggested_status_code,
        body="Your own response to end-users here"
    )

callback_options = CallbackOptions(success=success, failure=failure)
```

Your own `authorize`:

```python
import os
from slack_bolt import App
from slack_bolt.authorization import AuthorizeResult

def authorize(enterprise_id, team_id, logger):
    for team in installations:
        is_valid_enterprise = "enterprise_id" not in team or enterprise_id == team["enterprise_id"]
        if is_valid_enterprise and team["team_id"] == team_id:
          return AuthorizeResult(
              enterprise_id=enterprise_id,
              team_id=team_id,
              bot_token=team["bot_token"],
              bot_id=team["bot_id"],
              bot_user_id=team["bot_user_id"]
          )

    logger.error("No authorization information was found")

app = App(
    signing_secret=os.environ["SLACK_SIGNING_SECRET"],
    authorize=authorize
)
```

## Options / Props

| `OAuthSettings` override | Purpose |
| --- | --- |
| `install_path` | "Add to Slack" page (default `/slack/install`) |
| `redirect_uri_path` | Callback route (example value `/slack/oauth_redirect`) |
| `redirect_uri` | Redirect URL |
| `callback_options` | Success and failure responses |
| `state_store` | Replaces `FileOAuthStateStore` |
| `installation_store` | Replaces `FileInstallationStore` |
| `authorize_url_generator` | Custom install URL, e.g. to request user tokens later |

| `AuthorizeResult` field | Meaning |
| --- | --- |
| `bot_token` / `user_token` | `xoxb-` / `xoxp-`; at least one required |
| `bot_id`, `bot_user_id` | Needed with a bot token |
| `enterprise_id`, `team_id` | From the incoming request |
| `user_id` | With a user token |

| `handle_callback` failure `reason` | Status |
| --- | --- |
| value of `error` query parameter | 200 |
| `invalid_browser` | 400 |
| `invalid_state` | 401 |
| `missing_code` | 401 |
| `invalid_code` | 401 |
| `storage_error` | 500 |

## Notes

- `OAuthFlow.sqlite3(database, ...)` builds a flow backed by SQLite; it reads `SLACK_CLIENT_ID`, `SLACK_CLIENT_SECRET`, `SLACK_SCOPES`, `SLACK_USER_SCOPES`, `SLACK_REDIRECT_URI` when arguments are omitted, with `state_expiration_seconds=600` and `token_rotation_expiration_minutes=120`.
- The file-based stores in the first example write tokens and state under `./data`; keep that directory out of version control.
- Add the redirect URL (`slack/oauth_redirect`) under **OAuth and Permissions** in app settings.
- Org-wide installation is supported from `1.1.0+`; enable it under **Org Level Apps**.
- A failed lookup for an unknown team should return `None`, not raise: the payload is then dropped quietly. `user_facing_authorize_error_message` only changes the ephemeral text shown to the user, not logging.
- `AuthorizeResult.from_auth_test_response` derives bot IDs from an `auth.test` result, which the caller passes as `auth_test_response` along with `bot_token`.
- Token rotation (from v1.7.0) is handled automatically when built-in OAuth is used: access tokens expire and a refresh token renews them.
- `installations` in the `authorize` example is your own list of per-workspace dicts (`enterprise_id`, `team_id`, `bot_token`, `bot_id`, `bot_user_id`); keep real tokens in a secure database, not in code.
- Custom adapters can use the [Python Slack SDK OAuth library](https://docs.slack.dev/tools/python-slack-sdk/oauth).

## Related

- [App class](./app-class.md)
- [Adapters](./adapters.md)
