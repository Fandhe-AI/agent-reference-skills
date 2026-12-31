---
source: https://docs.slack.dev/tools/java-slack-sdk/guides/rtm
---

# Real Time Messaging (RTM, deprecated)

A deprecated WebSocket API that modern scoped apps cannot use.

## Signature / Usage

```java
RTMEventsDispatcher dispatcher = RTMEventsDispatcherFactory.getInstance();

RTMEventHandler<UserTypingEvent> userTyping = new RTMEventHandler<UserTypingEvent>() {
  @Override
  public void handle(UserTypingEvent event) {
  }
};
dispatcher.register(userTyping);

String botToken = System.getenv("SLACK_BOT_TOKEN");
Slack slack = Slack.getInstance();

RTMClient rtm = slack.rtmConnect(botToken);
rtm.connect();

rtm.addMessageHandler(dispatcher.toMessageHandler());

String channelId = "C1234567";
String message = Message.builder().id(1234567L).channel(channelId).text(":wave: Hi there!").build().toJSONString();
rtm.sendMessage(message);

rtm.disconnect();
```

## Options / Props

| Dependency | Version |
| --- | --- |
| `slack-api-client` | 1.61.0 |
| `javax.websocket-api` | 1.1 |
| `tyrus-standalone-client` (1.x) | 1.20 |

## Notes

- New classic apps cannot be created. Slack [paused the classic app discontinuation](https://docs.slack.dev/changelog/2025/12/08/classic-apps-deprecation-paused) in December 2025 but recommends migrating.
- Prefer the Events API and Web API. RTM needs a legacy scoped app (for example behind a restrictive firewall). Do not update the scopes of an existing RTM app: that converts it and RTM stops working.
- `PresenceQuery` and `PresenceSub` build presence messages; `deregister` removes a handler.
- `reconnect()` is expensive; calling it often gets rate limited.

## Related

- [Events API](./events-api.md)
