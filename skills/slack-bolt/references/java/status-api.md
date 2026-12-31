---
source: https://docs.slack.dev/tools/java-slack-sdk/guides/status-api
---

# Status API

Read Slack's current incidents and history through `slack.status()`.

## Signature / Usage

```java
import com.slack.api.Slack;
import com.slack.api.status.v2.model.CurrentStatus;

Slack slack = Slack.getInstance();
CurrentStatus status = slack.status().current();
```

```java
List<SlackIssue> events = slack.status().history();
```

Response shape:

```java
class CurrentStatus {
  String status;
  String dateCreated;
  String dateUpdated;
  List<SlackIssue> activeIncidents;
}

class SlackIssue {
  Integer id;
  String dateCreated;
  String dateUpdated;
  String title;
  String type;
  String status;
  String url;
  List<String> services;
  List<Note> notes;
}

class Note {
  String dateCreated;
  String body;
}
```

## Related

- [Client configuration and rate limits](./client-configuration.md)
