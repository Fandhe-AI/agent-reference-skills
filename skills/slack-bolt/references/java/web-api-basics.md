---
source:
  - https://docs.slack.dev/tools/java-slack-sdk/guides/web-api-basics
  - https://docs.slack.dev/tools/java-slack-sdk/guides/web-api-for-admins
---

# Web API basics

`com.slack.api.Slack` is the entry point for every API client in `slack-api-client`.

## Signature / Usage

```java
import com.slack.api.Slack;
import com.slack.api.methods.response.chat.ChatPostMessageResponse;

Slack slack = Slack.getInstance();
String token = System.getenv("SLACK_TOKEN");

ChatPostMessageResponse response = slack.methods(token).chatPostMessage(req -> req
  .channel("#random")
  .text(":wave: Hi from a bot written in Java!"));
```

Handle all three failure paths:

```java
try {
  ChatPostMessageResponse response = slack.methods(token).chatPostMessage(req -> req
    .channel("C1234567")
    .text("Write one, post anywhere"));
  if (response.isOk()) {
    Message postedMessage = response.getMessage();
  } else {
    String errorCode = response.getError(); // e.g., "invalid_auth", "channel_not_found"
  }
} catch (SlackApiException requestFailure) {
  // Slack API responded with unsuccessful status code (= not 20x)
} catch (IOException connectivityIssue) {
  // Throwing this exception indicates your app or Slack servers had a connectivity issue.
}
```

Call a method the SDK does not wrap:

```java
AwesomeMethodResponse response = slack.methods().postFormWithTokenAndParseResponse(
  req -> req.add("user", "U1234567"), // build a request body
  "awesome.method", // the name of the API method
  System.getenv("SLACK_TOKEN"), // a bot token or user token
  AwesomeMethodResponse.class // the response class to bind the response body
);
```

Org admin (`admin.*`) methods work the same way with an org admin token:

```java
String orgAdminToken = System.getenv("SLACK_ORG_ADMIN_TOKEN");
Slack slack = Slack.getInstance();

AdminUsersSessionResetResponse response = slack.methods(orgAdminToken).adminUsersSessionReset(r -> r
  .userId(userId)
);
```

## Options / Props

| Factory method | Client | Target |
| --- | --- | --- |
| `methods(String)` | `MethodsClient` | Web API |
| `methodsAsync(String)` | `AsyncMethodsClient` | Web API, async with rate limit handling |
| `socketMode(String)` | `SocketModeClient` | Socket Mode |
| `rtm(String)` | `RTMClient` | RTM API |
| `scim(String)` | `SCIMClient` | SCIM API |
| `audit(String)` | `AuditClient` | Audit Logs API |
| `status()` | `StatusClient` | Slack Status API |

| Exception | Raised when | Carries |
| --- | --- | --- |
| `java.io.IOException` | Cancellation, connectivity problem or timeout | Message and cause |
| `com.slack.api.methods.SlackApiException` | Non-20x HTTP status | HTTP response, raw body, `SlackApiErrorResponse` |

## Notes

- Keep tokens (`xoxb-` bot, `xoxp-` user) in environment variables or another secure store, never in source.
- A 20x response can still have `ok: false` with an `error` code; check `isOk()`.
- A channel ID is preferable to a channel name. Reuse the `MethodsClient` if object creation matters.
- Requests can be built with `ChatPostMessageRequest.builder()` or a lambda.
- `admin.*` methods are only for Enterprise Grid organization admins and need admin scopes. Examples include `adminConversationsSetTeams` and `adminAppsApprovedList`.
- A custom response class implements `SlackApiTextResponse` with getters and setters.
- `adminUsersSessionReset` signs a real user out; confirm the target ID first.

## Related

- [Client configuration and rate limits](./client-configuration.md)
- [Composing messages](./composing-messages.md)
- [Modules and setup](./sdk-modules-and-setup.md)
