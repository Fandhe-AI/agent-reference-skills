---
source: https://docs.slack.dev/tools/java-slack-sdk/guides/socket-mode
---

# Socket Mode

Socket Mode delivers payloads over a WebSocket the app opens to Slack, so no public request URL is needed.

## Signature / Usage

```java
import com.slack.api.bolt.socket_mode.SocketModeApp;

String appToken = System.getenv("SLACK_APP_TOKEN");

SocketModeApp socketModeApp = new SocketModeApp(appToken, app);

socketModeApp.start();
```

Select another WebSocket backend:

```java
SocketModeApp socketModeApp = new SocketModeApp(
  appToken,
  SocketModeClient.Backend.JavaWebSocket,
  app
);
socketModeApp.start();
```

Low-level client without Bolt:

Adapted (not in the official docs): added a sleep so that leaving the `try` block does not close the client right after connecting.

```java
try (SocketModeClient client = Slack.getInstance().socketMode(appLevelToken)) {
  client.addEventsApiEnvelopeListener((EventsApiEnvelope envelope) -> {
    SocketModeResponse ack = AckResponse.builder().envelopeId(envelope.getEnvelopeId()).build();
    client.sendSocketModeResponse(ack);
  });

  client.connect(); // Start receiving messages from the Socket Mode server
  Thread.sleep(Long.MAX_VALUE);
}
```

## Options / Props

| Setup | Modules and libraries |
| --- | --- |
| Java EE (default) | `bolt-socket-mode`, `javax.websocket-api` 1.1, `tyrus-standalone-client` 1.20 |
| Jakarta EE | `bolt-jakarta-socket-mode`, `jakarta.websocket-client-api` 2.2.0, `tyrus-standalone-client` 2.2.0 |
| Java-WebSocket backend | add `org.java-websocket:Java-WebSocket` |

## Notes

- Corrected from the official docs: the Socket Mode guide says `InstallationStore`, the Node and Python name; the Java interface is `InstallationService`.
- Available since version 1.5.
- App settings: create an app-level token (`xapp-`) with `connections:write`, enable Socket Mode, configure features without request URLs, install for bot (`xoxb-`) and user (`xoxp-`) tokens.
- The app-level token is different from the bot token.
- `start()` blocks the current thread; `startAsync()` does not.
- Jakarta variant imports `com.slack.api.bolt.jakarta_socket_mode.SocketModeApp`.
- Listeners are registered exactly as in HTTP mode.
- A distributed app can run `startAsync()` alongside a `SlackAppServer` serving OAuth (no signing secret needed for the Socket Mode app). If split into two processes, both must share the same `InstallationService` storage.
- Raw client envelopes must be acknowledged within 3 seconds. It also offers `addWebSocketMessageListener`, `addWebSocketErrorListener`, `disconnect()` and `connectToNewEndpoint()`.
- Corrected from the official docs: the source block goes on to disconnect and then closes the client, so it is not a running app as written.

## Related

- [Getting started](./getting-started.md)
- [App distribution](./app-distribution.md)
