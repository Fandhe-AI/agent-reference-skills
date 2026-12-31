---
source: https://docs.slack.dev/tools/java-slack-sdk/guides/app-distribution
---

# App distribution (OAuth)

`asOAuthApp(true)` turns on Bolt's OAuth install flow so other workspaces can install the app.

## Signature / Usage

```java
App apiApp = new App();
apiApp.command("/hi", (req, ctx) -> {
  return ctx.ack("Hi there!");
});

App oauthApp = new App().asOAuthApp(true);

Map<String, App> apps = new HashMap<>();
apps.put("/slack/events", apiApp); // POST /slack/events (incoming API requests from the Slack Platform)
apps.put("/slack/oauth", oauthApp); // GET  /slack/oauth/start, /slack/oauth/callback (user access)
SlackAppServer server = new SlackAppServer(apps);

server.start(); // http://localhost:3000
```

Amazon S3 storage for installations and `state`:

```java
InstallationService installationService = new AmazonS3InstallationService(awsS3BucketName);
installationService.setHistoricalDataEnabled(true);

apiApp.service(installationService);
oauthApp.service(installationService);

OAuthStateService stateService = new AmazonS3OAuthStateService(awsS3BucketName);
oauthApp.service(stateService);
```

Spring Boot servlets for install and redirect:

```java
@WebServlet("/slack/install")
public class SlackOAuthInstallController extends SlackOAuthAppServlet {
  public SlackOAuthInstallController(App app) { super(app); }
}
@WebServlet("/slack/oauth_redirect")
public class SlackOAuthRedirectController extends SlackOAuthAppServlet {
  public SlackOAuthRedirectController(App app) { super(app); }
}
```

Remove stored data when the app is revoked or uninstalled:

```java
app.service(installationService);
app.enableTokenRevocationHandlers();
```

Serve your own completion page:

```java
oauthApp.endpoint("GET", "/slack/oauth/completion", (req, ctx) -> {
  return Response.builder()
    .statusCode(200)
    .contentType("text/html")
    .body(renderCompletionPageHtml(req.getQueryString()))
    .build();
});
```

## Options / Props

| Variable | Meaning |
| --- | --- |
| `SLACK_SIGNING_SECRET` | Request verification secret |
| `SLACK_CLIENT_ID` | OAuth client ID |
| `SLACK_CLIENT_SECRET` | OAuth client secret |
| `SLACK_REDIRECT_URI` | Redirect URL registered in **OAuth & Permissions** |
| `SLACK_SCOPES` | Comma-separated bot scopes (`scope`) |
| `SLACK_USER_SCOPES` | Comma-separated `user_scope` values (v2 only) |
| `SLACK_INSTALL_PATH` | Flow start path; suggested `/slack/oauth/start` |
| `SLACK_REDIRECT_URI_PATH` | Callback path matching the redirect URI; suggested `/slack/oauth/callback` |
| `SLACK_OAUTH_COMPLETION_URL` | Full public URL after success |
| `SLACK_OAUTH_CANCELLATION_URL` | Full public URL after cancel or error |

| OAuth flow | Authorization URL | Token method |
| --- | --- | --- |
| V2, granular permissions (default) | `https://slack.com/oauth/v2/authorize` | `oauth.v2.access` |
| Classic, legacy: no new classic apps (`setClassicAppPermissionsEnabled(true)`) | `https://slack.com/oauth/authorize` | `oauth.access` |

## Notes

- The mounted root `/slack/oauth` in the sample is prepended to the path variables.
- Enable distribution under **Manage Distribution**. Bolt 1.4.0+ supports org-wide installs (enable under **Org Level Apps**).
- The flow must generate and verify `state`, redirect to `authorize` with `client_id`, `scope`, `user_scope` and `state`, then exchange the code and store tokens.
- Default storage is the local file system. S3 is built in; JDBC is marked "coming soon". Otherwise implement `InstallationService` and `OAuthStateService`. Mind the S3 bucket's security policy.
- Token rotation needs a compatible `InstallationService` (see the v1.9.0 release notes).
- The built-in revocation handlers (`tokens_revoked`, `app_uninstalled`) require `deleteBot`, `deleteInstaller` and `deleteAll(enterpriseId, teamId)` on a custom service; they can also be registered with `app.defaultTokensRevokedEventHandler()` and `app.defaultAppUninstalledEventHandler()`.
- `InstallationService` hides the response differences between classic and V2 flows.
- Bolt renders no web pages; use a template engine. The query string in the completion sample is user input: escape it before putting it into HTML.
- Spring Boot 2.2 or later.

## Related

- [Sign in with Slack](./sign-in-with-slack.md)
- [Web frameworks](./web-frameworks.md)
- [Socket Mode](./socket-mode.md)
