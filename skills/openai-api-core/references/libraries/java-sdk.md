# Java SDK

OpenAI API helper for Java, currently in beta. Distributed as the `com.openai:openai-java` Maven artifact.

## Signature / Usage

```xml
<dependency>
  <groupId>com.openai</groupId>
  <artifactId>openai-java</artifactId>
  <version>5.12.1</version>
</dependency>
```

```java
import com.openai.client.OpenAIClient;
import com.openai.client.okhttp.OpenAIOkHttpClient;
import com.openai.models.responses.Response;
import com.openai.models.responses.ResponseCreateParams;

public class Main {
  public static void main(String[] args) {
    OpenAIClient client = OpenAIOkHttpClient.fromEnv();

    ResponseCreateParams params =
        ResponseCreateParams.builder().input("Say this is a test").model("gpt-6.3-astra").build();

    Response response = client.responses().create(params);
    response.output().stream()
        .flatMap(item -> item.message().stream())
        .flatMap(message -> message.content().stream())
        .flatMap(content -> content.outputText().stream())
        .forEach(outputText -> System.out.println(outputText.text()));
  }
}
```

## Notes

- `OpenAIOkHttpClient.fromEnv()` reads `OPENAI_API_KEY` from the environment; the underlying HTTP client is OkHttp.
- Output text requires unwrapping message content items via streams (no direct `output_text` shortcut as in Python/JS).
- Migration (v4 -> v5, changelog 2026-12-06): v5 updates runtime dependencies, adds a standalone Responses API package (`com.openai:openai-java-responses`; align versions of several artifacts with `com.openai:openai-java-bom`), and removes the retired Assistants, Threads, Evals and Videos clients. Model property access methods such as `response.id()` now return `Optional` (use `response.idOrThrow()` when a value is required; comparing an `Optional<String>` with a string still compiles but returns false). Java 8 or later; Kotlin needs a compiler 2.3.0 or later. Source: https://developers.openai.com/api/docs/guides/java-sdk-migration (retrieved 2026-12-10).
- Source: [github.com/openai/openai-java](https://github.com/openai/openai-java); version 5.12.1 (checked 2026-12-23) from https://developers.openai.com/api/docs/libraries and Maven Central `maven-metadata.xml` `<release>` (retrieved 2026-12-23).

## Related

- [.NET SDK](./dotnet-sdk.md)
- [Go SDK](./go-sdk.md)
