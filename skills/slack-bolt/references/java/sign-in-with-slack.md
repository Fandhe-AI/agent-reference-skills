---
source: https://docs.slack.dev/tools/java-slack-sdk/guides/sign-in-with-slack
---

# Sign in with Slack (OpenID Connect)

Bolt 1.10+ runs the OpenID Connect login flow through `asOpenIDConnectApp(true)`.

## Signature / Usage

```yaml
oauth_config:
  redirect_urls:
    - https://example.com/replace-this-with-your-own-redirect-uri
  scopes:
    user:
      - openid   # required
      - email    # optional
      - profile  # optional
```

> **Warning**: `JWT.decode` only decodes. Before you log anyone in, validate the `id_token` with an OIDC library: signature (against Slack's JWKS), `iss`, `aud`, `exp` and the `nonce` you sent.

```java
App app = new App().asOpenIDConnectApp(true);

app.openIDConnectSuccess((req, resp, token) -> {
  var logger = req.getContext().getLogger();

  DecodedJWT decoded = JWT.decode(token.getIdToken());
  Map<String, Claim> claims = decoded.getClaims();

  var teamId = claims.get("https://slack.com/team_id").asString();

  var client = Slack.getInstance().methods();
  try {
    var userInfo = client.openIDConnectUserInfo(r -> r.token(token.getAccessToken()));

  } catch (Exception e) {
    throw new RuntimeException(e);
  }

  var html = app.config().getOAuthRedirectUriPageRenderer().renderSuccessPage(
    null, req.getContext().getOauthCompletionUrl());
  resp.setBody(html);
  resp.setContentType("text/html; charset=utf-8");
  return resp;
});

Map<String, App> apps = new HashMap<>();
apps.put("/slack/", app);
SlackAppServer server = new SlackAppServer(apps);
server.start();
```

With token rotation, refresh first:

```java
      var refreshedToken = client.openIDConnectToken(r -> r
          .clientId(config.getClientId())
          .clientSecret(config.getClientSecret())
          .grantType("refresh_token")
          .refreshToken(token.getRefreshToken())
      );
```

## Options / Props

| Variable | Meaning |
| --- | --- |
| `SLACK_CLIENT_ID` | Client ID |
| `SLACK_CLIENT_SECRET` | Client secret |
| `SLACK_REDIRECT_URI` | Redirect URL registered in the app |
| `SLACK_USER_SCOPES` | Comma-separated: `openid`, `email`, `profile`; sent to `https://slack.com/openid/connect/authorize` |
| `SLACK_INSTALL_PATH` | Flow start path (`client_id`, `scope`, `state`, optional `nonce`) |
| `SLACK_REDIRECT_URI_PATH` | Callback path matching the redirect URI |

## Notes

- With the sample's mount path `/slack/` and default path values, the flow starts at `/slack/start` and the callback is `/slack/callback`; `SLACK_REDIRECT_URI` and the registered redirect URL must point to that callback path. Path variables are appended to the mount path, so do not repeat `/slack` in them.
- The sample decodes the `id_token` with the external `com.auth0:java-jwt` library. It performs none of the validation described in the warning above, so do not use its claims for login as is.
- Store the `openid.connect.token` response yourself (the source leaves a TODO).
- With rotation, the source builds a client via `Slack.getInstance().methods(refreshedToken.getAccessToken(), teamId)`; its excerpt never declares `config`.

## Related

- [App distribution](./app-distribution.md)
