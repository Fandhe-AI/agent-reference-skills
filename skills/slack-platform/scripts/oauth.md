---
source:
  - https://docs.slack.dev/authentication/installing-with-oauth
  - https://docs.slack.dev/authentication/using-token-rotation
  - https://docs.slack.dev/reference/methods/oauth.v2.access
  - https://docs.slack.dev/reference/methods/oauth.v2.exchange
  - https://docs.slack.dev/reference/methods/auth.revoke
  - https://docs.slack.dev/tools/slack-cli/reference/commands/slack_api
---

# oauth

OAuth code exchange, token rotation and revocation. Responses contain tokens, so keep them out of logs, and check `ok` in each one.

## Exchange a code with oauth.v2.access

Adapted (not in the official docs): the sample values are replaced with environment variables, and `code` is sent with `--form-string` instead of `-F`.

```sh
curl --form-string code="$SLACK_OAUTH_CODE" -F client_id="$SLACK_CLIENT_ID" -F client_secret="$SLACK_CLIENT_SECRET" https://slack.com/api/oauth.v2.access
```

The code expires 10 minutes after the user approves the install. If `redirect_uri` was sent in the authorize step, send the same value here. If you sent `state`, check that the callback returns the same value. The method page recommends passing the client credentials with HTTP Basic authentication rather than as parameters. Command arguments, including these expanded variables, can be seen in the process list by other users of the machine.

## Exchange a long-lived token with oauth.v2.exchange

> **Warning**: token rotation may not be turned off once turned on, and the same access token cannot be exchanged more than once. The original token is expired after the first refresh.

Adapted (not in the official docs): the sample credentials and token are replaced with placeholders, the `Host` header line gets its colon, and the form fields are joined with `&`.

```http
POST /api/oauth.v2.exchange
Host: slack.com
Content-Type: application/x-www-form-urlencoded

client_id=YOUR_CLIENT_ID&client_secret=YOUR_CLIENT_SECRET&token=xoxb-your-token
```

The app must have token rotation enabled. Do not call `auth.revoke` on the original token, which would force the user through the installation again.

## Refresh a rotating token with oauth.v2.access

> **Warning**: a refresh token is meant to be used once and is revoked after a short grace period. Save the new `refresh_token` from every response.

The official curl sample is given for app-level tokens.

Adapted (not in the official docs): the placeholders are replaced with environment variables.

```sh
curl -X POST https://slack.com/api/oauth.v2.access \
  -d client_id="$SLACK_CLIENT_ID" \
  -d client_secret="$SLACK_CLIENT_SECRET" \
  -d grant_type=refresh_token \
  -d refresh_token="$SLACK_REFRESH_TOKEN"
```

Access tokens expire after 43200 seconds (12 hours). Repeated refreshes within that period are limited to 2 active tokens; the oldest additional one is revoked.

## Revoke a token with auth.revoke

> **Warning**: this revokes whichever token the CLI resolves (`--token`, `--app`, `SLACK_BOT_TOKEN`, `SLACK_USER_TOKEN` or a selected app). Without token rotation it usually revokes the installation's authorization, so the app has to be installed again. Revoking a bot token also deactivates the bot user and removes its channel memberships.

```sh
slack api auth.revoke
```

No scope is needed. To try it without revoking, pass the `test` argument as `1`. The `revoked` field of the response reports whether the token was revoked.

## Notes

- Corrected from the official docs: the source request writes the header line as `HOST slack.com`, without a colon, and puts each form field on its own line. A form body is one string of URL-encoded `name=value` pairs joined with `&`.
- `--form-string` keeps a callback value that starts with `@` or `<` from being read as a local file, which `-F` would do.
