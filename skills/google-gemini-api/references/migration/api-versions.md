---
source: https://aistudio.google.com/api-reference/api-versions
---

# API versions explained (v1 / v1beta)

Overview of the differences between the `v1` and `v1beta` versions of the Gemini API, a feature availability table, and how to select the version in an SDK.

## Signature / Usage

The latest SDKs default to `v1`; set `v1beta` explicitly to use `v1beta`-only features (the `GOOGLE_GENAI_API_VERSION` environment variable also works, and a version set in code takes precedence):

```python
from google import genai

client = genai.Client(http_options={"api_version": "v1beta"})

interaction = client.interactions.create(
    model="gemini-helium",
    input="Explain how AI works",
)

print(interaction.output_text)
```

```javascript
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({
  httpOptions: { apiVersion: "v1beta" },
});

async function main() {
  const interaction = await ai.interactions.create({
    model: "gemini-helium",
    input: "Explain how AI works",
  });
  console.log(interaction.output_text);
}

await main();
```

```bash
curl -X POST "https://generativelanguage.googleapis.com/v1beta/interactions" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-helium",
    "input": "Explain how AI works"
  }'
```

```java
import com.google.genai.Client;
import com.google.genai.gaos.models.interactions.CreateModelInteraction;
import com.google.genai.gaos.models.interactions.InteractionsInput;
import com.google.genai.gaos.models.interactions.Model;
import com.google.genai.gaos.models.operations.CreateInteractionRequestBody;
import com.google.genai.types.HttpOptions;

Client client = Client.builder()
    .httpOptions(HttpOptions.builder().apiVersion("v1beta").build())
    .build();

CreateModelInteraction req = CreateModelInteraction.builder()
    .model(Model.of("gemini-3.6-flash"))
    .input(InteractionsInput.of("Explain how AI works"))
    .build();
var interaction = client.interactions.create(CreateInteractionRequestBody.of(req)).interaction().get();
System.out.println(interaction.outputText().orElse(""));
```

```go
package main

import (
    "context"
    "fmt"
    "log"

    "google.golang.org/genai"
    "google.golang.org/genai/interactions/models/interactions"
    "google.golang.org/genai/interactions/models/operations"
)

func main() {
    ctx := context.Background()
    client, err := genai.NewClient(ctx, &genai.ClientConfig{
        HTTPOptions: genai.HTTPOptions{
            APIVersion: "v1beta",
        },
    })
    if err != nil {
        log.Fatal(err)
    }

    res, err := client.Interactions.Create(ctx, operations.CreateInteractionRequest{
        Body: operations.NewCreateInteractionRequestBody(interactions.CreateModelInteraction{
            Model: interactions.Model("gemini-3.6-flash"),
            Input: interactions.NewInteractionsInput("Explain how AI works"),
        }),
    })
    if err != nil {
        log.Fatal(err)
    }
    if res.Interaction.OutputText != nil {
        fmt.Println(*res.Interaction.OutputText)
    }
}
```

```csharp
using Google.GenAI;
using Google.GenAI.Interactions.Models.Interactions;

var client = new Client(httpOptions: new Google.GenAI.Types.HttpOptions { ApiVersion = "v1beta" });

var response = await client.Interactions.CreateAsync(new CreateModelInteraction
{
    Model = "gemini-helium",
    Input = InteractionsInput.CreateStr("Explain how AI works"),
});

Console.WriteLine(response.Interaction?.OutputText);
```

Environment variable form (from the SDK release notes; `beta` instead of `v1beta` restores the previous per-platform beta default):

```bash
export GOOGLE_GENAI_API_VERSION=v1beta
```

## Options / Props

- `v1`: stable version. Features are fully supported over the lifetime of the major version; breaking changes produce a new major version and the existing one is deprecated after a reasonable period. Non-breaking changes may be introduced without changing the major version. The Interactions API and its core features are generally available in `v1`.
- `v1beta`: early features actively being developed; may change before promotion to stable.

Capability support (Yes = supported; blank = not marked as supported on the page):

| Feature | v1 | v1beta |
|---------|----|--------|
| Interactions API | Yes | Yes |
| Function Calling | Yes | Yes |
| Media Processing Options (documents, audio, video) | Yes | Yes |
| Structured Output | Yes | Yes |
| Thinking / Reasoning | Yes | Yes |
| System Instructions | Yes | Yes |
| Audio Output (Speech Config) | | Yes |
| Audio Transcription (Transcription Config) | | Yes |
| Music Generation (Lyria) | | Yes |
| Interactive World Generation (Genie 4), Interactions API only | | Yes |
| Service Tier (Priority / Flex) | Yes | Yes |
| Code Execution Tool | Yes | Yes |
| Google Search Grounding | Yes | Yes |
| Google Maps Grounding | Yes | Yes |
| URL Context Tool | Yes | Yes |
| File Search Tool | Yes | Yes |
| Computer Use Tool | Yes | Yes |
| MCP Servers Tool | Yes | Yes |
| Live API (WebSockets) | | Yes |
| Ephemeral Tokens (Live API) | | Yes |
| Models API | Yes | Yes |
| Files Service Route | Yes | Yes |
| File Search Stores Route | Yes | Yes |
| Agents API | | Yes |
| Decisions API | | Yes |
| Webhooks API | Yes | Yes |
| Explicit Context Caching | | Yes |

## Notes

- Source: https://aistudio.google.com/api-reference/api-versions (fetched 2026-12-23; the whole page was compared).
- The latest SDKs default to `v1`; earlier releases defaulted to `v1beta`. If you upgrade and use a `v1beta`-only feature in the table above (such as the Live API, explicit context caching, or managed agents), those calls fail until you set the API version to `v1beta`.
- First SDK release that defaults the Gemini Developer API to `v1` (release notes and changelog, fetched 2026-12-23):

  | SDK | Version | Source |
  |---|---|---|
  | Python `google-genai` | 3.0.0 | https://github.com/googleapis/python-genai/releases/tag/v3.0.0 |
  | JavaScript `@google/genai` | 3.0.0 | https://github.com/googleapis/js-genai/releases/tag/v3.0.0 |
  | Java `com.google.genai:google-genai` | 2.0.0 | https://github.com/googleapis/java-genai/releases/tag/v2.0.0 |
  | .NET `Google.GenAI` | 2.0.0 | https://github.com/googleapis/dotnet-genai/blob/main/CHANGELOG.md |
  | Go `google.golang.org/genai` | v1.78.0 (a runtime breaking change shipped in a minor release, so the module path does not change) | https://github.com/googleapis/go-genai/releases/tag/v1.78.0 |

- Per the same release notes, Gemini Enterprise (Vertex AI) clients are unaffected and keep defaulting to `v1beta1`. The aliases `gemini-flash-latest`, `gemini-flash-lite-latest` and `gemini-pro-latest` and some `-preview` models exist only on `v1beta`; the Go notes add models that depend on `v1beta`-only features, such as TTS models. Use a specific stable model version or switch back to `v1beta`.
- The Go v1.78.0 notes list `client.Webhooks` as `v1beta` only, while the API versions page fetched 2026-12-23 marks the Webhooks API as supported in both versions.
- The Gemini API CLI (`gemini-api`) defaults to `v1beta`, unlike the SDKs; override it with `--api-version` or `GEMINI_API_VERSION`.
- Core API capabilities and tools apply to both the Interactions API and `generateContent` unless specified otherwise. Most models are supported in both versions, but models that depend on `v1beta`-only features may not be available on `v1`; check the model cards. The table tracks endpoint routes and schema parameters, not models.
- Many pages and REST samples in this skill use `v1beta` endpoints explicitly; that is unaffected by the SDK default change.
- The Interactions API breaking changes of May 2026 are described for `v1beta`; see `interactions-breaking-changes-may-2026.md`.
- The Java and Go samples on the source page use model `gemini-3.6-flash`; the others use `gemini-helium`.

## Related

- [interactions-breaking-changes-may-2026.md](./interactions-breaking-changes-may-2026.md)
- [migrate-to-interactions.md](./migrate-to-interactions.md)
