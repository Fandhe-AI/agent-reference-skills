---
source: https://docs.slack.dev/tools/java-slack-sdk/guides/bolt-basics
---

# Middleware

Middleware added with `app.use` wraps request handling as a chain, and several built-in ones are on by default.

## Signature / Usage

Adapted (not in the official docs): the middleware logs a non-200 status and returns the response unchanged.

```java
app.use((req, _resp, chain) -> {
  Response resp = chain.next(req);
  if (resp.getStatusCode() != 200) {
    req.getContext().getLogger().warn("Listener returned status {}", resp.getStatusCode());
  }
  return resp;
});
```

Toggle built-ins through `AppConfig`:

```java
AppConfig appConfig = new AppConfig();

appConfig.setIgnoringSelfEventsEnabled(false); // the default is true
appConfig.setSslCheckEnabled(false); // the default is true

App app = new App(appConfig);
```

## Options / Props

| Built-in middleware | Role |
| --- | --- |
| `RequestVerification` | Checks the request signature in HTTP mode |
| `SingleTeamAuthorization` / `MultiTeamsAuthorization` | Finds the OAuth token for the request |
| `IgnoringSelfEvents` | Drops events caused by the app's own bot user, preventing loops |
| `SSLCheck` | Answers `ssl_check=1` requests |

## Notes

- Built-ins run before custom middleware. If one stops the chain (for example `RequestVerification` rejecting a request), later middleware never runs.
- `setRequestVerificationEnabled(false)` should only be used when something else verifies signatures, such as a proxy in front of the app. Do not disable it for development convenience.
- Corrected from the official docs: the source's debug-mode sample turns error responses into 200 (guarded by `SLACK_APP_DEBUG_MODE=1`). Without that guard, failures are reported to Slack as success.

## Related

- [App basics](./app-basics.md)
