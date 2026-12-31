---
source: https://docs.slack.dev/tools/java-slack-sdk/guides/supported-web-frameworks
---

# Supported web frameworks

Bolt for Java runs on any Servlet container through `SlackAppServlet`, and on non-Servlet stacks through adapter modules.

## Signature / Usage

Spring Boot 3 (`com.slack.api:bolt-jakarta-servlet`):

```java
@Configuration
public class SlackApp {
  @Bean
  public App initSlackApp() {
    App app = new App();
    app.command("/hello", (req, ctx) -> {
      return ctx.ack("What's up?");
    });
    return app;
  }
}
```

```java
import com.slack.api.bolt.jakarta_servlet.SlackAppServlet;
import jakarta.servlet.annotation.WebServlet;

@WebServlet("/slack/events")
public class SlackAppController extends SlackAppServlet {
  public SlackAppController(App app) {
    super(app);
  }
}
```

```java
@SpringBootApplication
@ServletComponentScan
public class Application {
  public static void main(String[] args) {
    SpringApplication.run(Application.class, args);
  }
}
```

Micronaut factory:

```java
@Factory
public class AppFactory {

  @Singleton
  public AppConfig createAppConfig() {
    return new AppConfig(); // loads the env variables
  }

  @Singleton
  public App createApp(AppConfig config) {
    App app = new App(config);
    app.command("/hello", (req, ctx) -> {
      return ctx.ack("What's up?");
    });
    return app;
  }
}
```

Helidon SE:

```java
  public static SlackAppServer startServer() {
    SlackAppServer server = new SlackAppServer(apiApp(), oauthApp());
    server.start();
    return server;
  }
```

## Options / Props

| Framework | Dependency | Port / path setting |
| --- | --- | --- |
| Spring Boot 3 | `bolt-jakarta-servlet` | `server.port` in `application.yml` (default 8080) |
| Spring Boot 2 | `bolt-servlet`, `okhttp` 4.10.0 | same; use `javax.servlet` imports |
| Micronaut 4.x (Java 17+) | `bolt-micronaut` (not `bolt-jetty`) | `micronaut.server.port` |
| Quarkus Undertow | `bolt-servlet`, `quarkus-undertow` | `quarkus.http.port` (default 8080) |
| Helidon SE | `bolt-helidon` plus an SLF4J backend | `server.port`, `bolt.apiPath` |

## Notes

- Corrected from the official docs: the guide says Micronaut 3.x, while `bolt-micronaut` 1.61.0 is built against Micronaut 4 and Java 17 ([pom.xml](https://github.com/slackapi/java-slack-sdk/blob/v1.61.0/bolt-micronaut/pom.xml)).
- Spring Boot 2.2 or later works. Extensions such as Spring Security can interfere; consider keeping the Bolt app separate and minimal.
- If the app has its own `ServletContextListener`, keep the Slack servlet in a dedicated package and pass that package to `@ServletComponentScan`.
- Quarkus picks up `@WebServlet` classes such as a `SlackAppServlet` subclass; run it with `./mvnw quarkus:dev` or `./gradlew quarkusDev`.
- The source's Helidon sample calls `oauthApp()` but never defines it (excerpt above keeps that call).

## Related

- [Getting started](./getting-started.md)
- [App distribution](./app-distribution.md)
