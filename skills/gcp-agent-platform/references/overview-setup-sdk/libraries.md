---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/libraries
---

# Google GenAI libraries

Download and install the Google Gen AI libraries for the Gemini API on Agent Platform. The new `google-genai` family replaces the earlier Agent Platform / Vertex AI generative libraries, which the source lists as deprecated in May 2026 (sources differ, see Notes); users are encouraged to start with the new library and migrate from previous libraries. The source states that Gemini Enterprise Agent Platform libraries are only supported on Gemini Enterprise Agent Platform.

## Signature / Usage

### Python

```bash
pip install google-genai
```

### Go

```bash
go get google.golang.org/genai
```

### JavaScript / TypeScript

```bash
npm install @google/genai
```

### .NET

```bash
dotnet add package Google.GenAI
```

### Java (Maven)

```xml
<dependencies>
  <dependency>
    <groupId>com.google.genai</groupId>
    <artifactId>google-genai</artifactId>
    <version>0.8.0</version>
  </dependency>
</dependencies>
```

## Options / Props

| Language | Gemini Enterprise Agent Platform library | New library (Recommended) |
|---|---|---|
| **Python** | `google-cloud-aiplatform` GenerativeModel Module Deprecated (date: see Notes) | `google-genai` |
| **Go** | `cloud.google.com/vertexai` Deprecated in May 2026 | `google.golang.org/genai` |
| **JavaScript and TypeScript** | `@google-cloud/vertexai` Deprecated in May 2026 | `@google/genai` Available in Preview |
| **Java** | `google-cloud-vertexai` Deprecated in May 2026 | `java-genai` Available in Preview |
| **.NET** | `Google.Cloud.AIPlatform.V1` Deprecated in May 2026 | `Google.GenAI` Available in Preview |

## Notes

- The Maven snippet shows version `0.8.0`, while the SDK overview page shows version `1.4.1` for the same artifact (both copied as written).
- Preview (JavaScript / TypeScript, Java, .NET libraries): the source says the library "may not be feature complete" and "we may need to introduce breaking changes", but recommends starting with the new SDK instead of the deprecated one.
- Source inconsistency: this page's source lists `google-cloud-aiplatform` "GenerativeModel Module Deprecated in May 2026"; the deprecations page lists "Generative AI module in the Vertex AI SDK" with deprecated date June 24, 2025 and shutdown date June 24, 2026 (https://docs.cloud.google.com/vertex-ai/generative-ai/docs/deprecations, retrieved 2026-11-24). That row names no language, so its reach to the other rows is unconfirmed. Use the Google Gen AI SDK instead.
- These libraries are used here against the Agent Platform endpoint (ADC or Agent Platform API keys); the same Gen AI SDK against the Gemini Developer API with Google AI Studio keys is the `google-gemini-api` skill.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/libraries (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [sdks-overview.md](./sdks-overview.md)
- [overview.md](./overview.md)
