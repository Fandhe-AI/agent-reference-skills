---
source: https://docs.slack.dev/tools/java-slack-sdk/guides/getting-started-with-bolt
---

# Slash command with Bolt for Java

A minimal Socket Mode app that answers the `/hello` slash command.

`build.gradle`:

Adapted (not in the official docs): `mainClassName` is replaced with `mainClass`.

```groovy
plugins {
  id("application")
}
repositories {
  mavenCentral()
}
dependencies {
  implementation("com.slack.api:bolt-socket-mode:1.61.0")
  implementation("javax.websocket:javax.websocket-api:1.1")
  implementation("org.glassfish.tyrus.bundles:tyrus-standalone-client:1.20")
  implementation("org.slf4j:slf4j-simple:1.7.36")
}
application {
  mainClass = "hello.MyApp"
}
run {
  // gradle run -DslackLogLevel=debug
  systemProperty "org.slf4j.simpleLogger.log.com.slack.api", System.getProperty("slackLogLevel")
}
```

`src/main/java/hello/MyApp.java`:

```java
package hello;

import com.slack.api.bolt.App;
import com.slack.api.bolt.socket_mode.SocketModeApp;

public class MyApp {
  public static void main(String[] args) throws Exception {
    // App expects an env variable: SLACK_BOT_TOKEN
    App app = new App();

    app.command("/hello", (req, ctx) -> {
      return ctx.ack(":wave: Hello!");
    });

    // SocketModeApp expects an env variable: SLACK_APP_TOKEN
    new SocketModeApp(app).start();
  }
}
```

Set the two environment variables, then run (excerpt: the token exports and the Maven command are omitted):

```bash
gradle run
```

## Notes

- Requires JDK 8 or later.
- In the app settings, enable Socket Mode, create the `/hello` command, add the `commands` bot scope and create an app-level token with `connections:write`.
- `SLACK_BOT_TOKEN` is an `xoxb-` token; `SLACK_APP_TOKEN` is the app-level token.
- Corrected from the official docs: the getting-started guide sets `mainClassName`, which Gradle removed from `JavaApplication` in 8.0 ([upgrade guide](https://docs.gradle.org/current/userguide/upgrading_version_7.html)).
