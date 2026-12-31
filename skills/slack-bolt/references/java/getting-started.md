---
source: https://docs.slack.dev/tools/java-slack-sdk/guides/getting-started-with-bolt
---

# Getting started with Bolt for Java

Bolt for Java is a JVM framework for Slack apps that runs over either Socket Mode or HTTP.

## Signature / Usage

Socket Mode dependencies (Gradle):

```groovy
dependencies {
  implementation("com.slack.api:bolt-socket-mode:1.61.0")
  implementation("javax.websocket:javax.websocket-api:1.1")
  implementation("org.glassfish.tyrus.bundles:tyrus-standalone-client:1.20")
  implementation("org.slf4j:slf4j-simple:1.7.36")
}
```

Socket Mode app:

```java
package hello;

import com.slack.api.bolt.App;
import com.slack.api.bolt.socket_mode.SocketModeApp;

public class MyApp {
  public static void main(String[] args) throws Exception {
    App app = new App();

    app.command("/hello", (req, ctx) -> {
      return ctx.ack(":wave: Hello!");
    });

    new SocketModeApp(app).start();
  }
}
```

HTTP app on Jetty (dependency `com.slack.api:bolt-jetty`):

```java
package hello;

import com.slack.api.bolt.App;
import com.slack.api.bolt.jetty.SlackAppServer;

public class MyApp {
  public static void main(String[] args) throws Exception {
    App app = new App();

    app.command("/hello", (req, ctx) -> {
      return ctx.ack(":wave: Hello!");
    });

    SlackAppServer server = new SlackAppServer(app);
    server.start(); // http://localhost:3000/slack/events
  }
}
```

Run with `gradle run`, or with Maven:

```bash
mvn compile exec:java -Dexec.mainClass="hello.MyApp"
```

## Options / Props

Environment variables read by the default `App()` constructor:

| Variable | Required | Meaning |
| --- | --- | --- |
| `SLACK_BOT_TOKEN` | Single-workspace apps | Bot token (`xoxb-`); leave unset for multi-workspace installs |
| `SLACK_SIGNING_SECRET` | HTTP mode | Used to verify incoming requests |
| `SLACK_APP_TOKEN` | Socket Mode | App-level token read by `SocketModeApp` |
| `SLACK_API_URL` | No | Web API prefix, default `https://slack.com/api/`; trailing slash is added; an explicit `.slack(...)` on `AppConfig` takes precedence |

## Notes

- Pick artifacts by runtime: `bolt` is framework-agnostic, `bolt-servlet` is needed on Servlet stacks (Spring Boot, Quarkus Undertow), `bolt-jetty` / `bolt-jakarta-jetty` run a standalone server.
- For Jakarta Jetty, import `com.slack.api.bolt.jakarta_jetty.SlackAppServer`.
- To use `Java-WebSocket` 1.6.0 (`org.java-websocket`) rather than Tyrus, swap the artifact and select `SocketModeClient.Backend.JavaWebSocket`.
- Compiler source/target must be 1.8 or higher.
- HTTP server port defaults to 3000; other `SlackAppServer` constructors change it. Slack's request URL is `https://{your domain here}/slack/events`.
- Socket Mode setup: enable Socket Mode, create an app-level token with `connections:write`, install the app.
- The source checklists ask for the `commands` scope (Socket Mode) but only `app_mentions:read` (HTTP), although both samples register `/hello`.
- Debug logging: set `org.slf4j.simpleLogger.log.com.slack.api` (the sample Gradle build passes `-DslackLogLevel=debug`).

## Related

- [App basics](./app-basics.md)
- [Socket Mode](./socket-mode.md)
- [Web frameworks](./web-frameworks.md)
- [Modules and setup](./sdk-modules-and-setup.md)
