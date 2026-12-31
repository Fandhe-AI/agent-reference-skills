---
source: https://docs.slack.dev/tools/java-slack-sdk/guides/incoming-webhooks
---

# Incoming webhooks

Post messages by sending JSON to a per-installation webhook URL with `slack.send`.

## Signature / Usage

```java
import com.slack.api.Slack;
import com.slack.api.webhook.Payload;
import com.slack.api.webhook.WebhookResponse;

Slack slack = Slack.getInstance();

String webhookUrl = System.getenv("SLACK_WEBHOOK_URL");
Payload payload = Payload.builder().text("Hello, World!").build();

WebhookResponse response = slack.send(webhookUrl, payload);
System.out.println(response); // WebhookResponse(code=200, message=OK, body=ok)
```

Function form:

```java
import static com.slack.api.webhook.WebhookPayloads.*;

WebhookResponse response = slack.send(webhookUrl, payload(p -> p.text("Hello, World!")));
```

## Notes

- `slack.send` also accepts a raw JSON string.
- Invalid or retired URLs answer 404 with a plain-text error code such as `no_team`; connectivity problems throw `java.io.IOException`.
- Activate **Incoming Webhooks** and install the app; each installation gets a new URL.
- Treat the URL as a secret and keep it out of source code.

## Related

- [Composing messages](./composing-messages.md)
