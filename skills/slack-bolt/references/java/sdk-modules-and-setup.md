---
source:
  - https://docs.slack.dev/tools/java-slack-sdk
  - https://docs.slack.dev/tools/java-slack-sdk/guides/web-api-client-setup
  - https://docs.slack.dev/tools/java-slack-sdk/reference
---

# Java Slack SDK modules and setup

The Java Slack SDK ships the Bolt framework and lower-level API clients for any JVM language (Java, Kotlin, Groovy, Scala).

## Signature / Usage

API client only, with Maven:

```xml
<dependency>
  <groupId>com.slack.api</groupId>
  <artifactId>slack-api-client</artifactId>
  <version>1.61.0</version>
</dependency>
```

With Gradle:

```groovy
dependencies {
  implementation("com.slack.api:slack-api-client:1.61.0")
}
```

Smoke test:

```java
import com.slack.api.Slack;
import com.slack.api.methods.response.api.ApiTestResponse;

public class Example {
  public static void main(String[] args) throws Exception {
    Slack slack = Slack.getInstance();
    ApiTestResponse response = slack.methods().apiTest(r -> r.foo("bar"));
    System.out.println(response);
  }
}
```

```bash
mvn compile exec:java \
  -Dexec.cleanupDaemonThreads=false \
  -Dexec.mainClass="Example"
```

Build the latest revision from source (artifacts land in `$HOME/.m2/repository`; Gradle then needs `mavenLocal()`):

```bash
git clone git@github.com:slackapi/java-slack-sdk.git
cd java-slack-sdk
mvn install -Dmaven.test.skip=true
```

## Options / Props

Bolt and its extensions (`com.slack.api` group). All modules are released together under one version, `1.61.0` at the time of the source.

| artifactId | Purpose |
| --- | --- |
| `bolt` | Core framework |
| `bolt-socket-mode` | Socket Mode runner |
| `bolt-jakarta-socket-mode` | Socket Mode runner, Jakarta EE |
| `bolt-servlet` | Java EE Servlet environments |
| `bolt-jetty` | Jetty 9.x server (Java EE) |
| `bolt-jakarta-servlet` | Jakarta EE Servlet environments |
| `bolt-jakarta-jetty` | Jakarta EE Jetty server |
| `bolt-aws-lambda` | AWS API Gateway with Lambda |
| `bolt-google-cloud-functions` | Google Cloud Functions |
| `bolt-micronaut` | Micronaut adapter |
| `bolt-helidon` | Helidon SE adapter |
| `bolt-http4k` | http4k adapter |
| `bolt-ktor` | Ktor adapter |

Foundation modules:

| artifactId | Purpose |
| --- | --- |
| `slack-api-model` | Core object classes (conversations, messages, users, blocks, surfaces); every other module depends on it |
| `slack-api-model-kotlin-extension` | Block Kit Kotlin DSL |
| `slack-api-client` | Web API, Socket Mode, RTM, SCIM, Audit Logs and Status API clients |
| `slack-api-client-kotlin-extension` | Kotlin DSL on the Java request builders |
| `slack-jakarta-socket-mode-client` | Jakarta EE Socket Mode client |
| `slack-app-backend` | Low-level server-side handlers and data classes underneath Bolt |

## Notes

- Requires OpenJDK 8 or a later LTS release.
- Kotlin projects add `kotlin-bom` and `kotlin-stdlib-jdk8`; source files end in `.kt` and the main class name set in Gradle takes a `Kt` suffix.
- Release notes: https://github.com/SlackAPI/java-slack-sdk/releases

## Related

- [Getting started with Bolt](./getting-started.md)
- [Web API basics](./web-api-basics.md)
