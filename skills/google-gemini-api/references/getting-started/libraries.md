---
source: https://aistudio.google.com/docs/libraries
---

# Gemini API libraries (Google GenAI SDK)

The official, production-ready Google GenAI SDK is recommended for building with the Gemini API in Python, JavaScript/TypeScript, Go, Java, and C#.

## Signature / Usage

Adapted (not in the official docs): the per-language install commands are combined into one block.

```bash
pip install google-genai
npm install @google/genai
go get google.golang.org/genai
dotnet add package Google.GenAI
```

Java (Maven), as printed on the page:

```xml
<dependencies>
  <dependency>
    <groupId>com.google.genai</groupId>
    <artifactId>google-genai</artifactId>
    <version>1.0.0</version>
  </dependency>
</dependencies>
```

## Options / Props

| Language | Library | GitHub Repository | Installation |
|----------|---------|-------------------|--------------|
| Python | `google-genai` | googleapis/python-genai | `pip install google-genai` |
| JavaScript | `@google/genai` | googleapis/js-genai | `npm install @google/genai` |
| Go | `google.golang.org/genai` | googleapis/go-genai | `go get google.golang.org/genai` |
| Java | `google-genai` | googleapis/java-genai | Maven dependency (above) |
| C# | `Google.GenAI` | googleapis/dotnet-genai | `dotnet add package Google.GenAI` |

Legacy libraries (deprecated as of November 30th, 2025):

| Language | Legacy library | Support status | Recommended library |
|----------|----------------|----------------|---------------------|
| Python | `google-generativeai` (https://github.com/google-gemini/deprecated-generative-ai-python) | Not actively maintained | `google-genai` |
| JavaScript/TypeScript | `@google/generativeai` as printed; the npm package is `@google/generative-ai` (https://github.com/google-gemini/generative-ai-js) | Not actively maintained | `@google/genai` |
| Go | `google.golang.org/generative-ai` as printed; the module is `github.com/google/generative-ai-go` (https://github.com/google/generative-ai-go) | Not actively maintained | `google.golang.org/genai` |
| Dart and Flutter | `google_generative_ai` (https://pub.dev/packages/google_generative_ai/install) | Not actively maintained | Genkit Dart or Firebase AI Logic |
| Swift | `generative-ai-swift` (https://github.com/google/generative-ai-swift) | Not actively maintained | Firebase AI Logic |
| Android | `generative-ai-android` (https://github.com/google-gemini/generative-ai-android) | Not actively maintained | Firebase AI Logic |

## Notes

- Source: https://aistudio.google.com/docs/libraries (fetched 2026-12-23; the whole page was compared).
- As of May 2025 the Google GenAI SDK reached General Availability across all supported platforms.
- The legacy libraries do not provide access to recent features such as Live API and Veo.
- For shell scripts, CI pipelines and local coding agents that do not need an SDK dependency, the page points to the Gemini API CLI (`gemini-api`).
- No legacy Google-provided Java SDK existed, so no migration is needed for Java.
- The Maven example `<version>1.0.0</version>` is verbatim from the page and is not the current version. SDK versions measured 2026-12-23: `google-genai` 3.12.0 (PyPI), `@google/genai` 3.12.0 (npm latest), `google.golang.org/genai` v1.85.0, `com.google.genai:google-genai` 2.12.0 (Maven Central), `Google.GenAI` 2.7.0 (NuGet). The Interactions API requires `google-genai` / `@google/genai` from 2.3.0 onwards (see interactions-overview).
- Migration (SDK 2.x to 3.x): Python `google-genai` 3.0.0 and JS `@google/genai` 3.0.0 (2026-11-05 / 2026-11-06) default the Gemini Developer API version to `v1` (was `v1beta`; see `references/migration/api-versions.md`), and `CodeExecutionResultStep.result` in the Interactions API is now a union (`CodeExecutionResultStepResult`; text-only JSON unchanged). Python also switches its default HTTP client to `httpx2` (`httpx` is no longer installed by default; restore with `pip install "google-genai[httpx]"` plus `GOOGLE_GENAI_HTTP_CLIENT=httpx`). JS requires Node.js >=22 (was 20). Source: https://github.com/googleapis/python-genai/releases/tag/v3.0.0 and https://github.com/googleapis/js-genai/releases/tag/v3.0.0 (fetched 2026-12-23).
- Later 3.x releases (Python / JS 3.1.0 to 3.3.0, 2026-11-10 to 2026-11-12) add the `xhigh` thinking level, the `gemini-4-carbon` / `gemini-4-hydrogen` / `gemini-omni-1.2-flash` model enums, and (3.2.0) the Decisions API `client.decisions.create`. Source: the GitHub release notes of `googleapis/python-genai` and `googleapis/js-genai` for `v3.1.0` to `v3.3.0` (fetched 2026-12-23).
- Python / JS 3.4.0 to 3.9.0 (2026-11-16 to 2026-12-09) add, per the GitHub release notes (https://github.com/googleapis/python-genai/releases and https://github.com/googleapis/js-genai/releases, fetched 2026-12-23): tool search / tool retrieval types (3.4.0, 3.6.0), experimental Live Interactions over WebSocket and WebRTC and self-hosted environments (3.5.0), `SystemInputStep` for mid-conversation system instructions, Agent Templates (`client.agents.templates`) and `agents.update` (3.7.0), `ImageConfig.background` / `ImageConfig.task` and a default retry for HTTP 529 (3.8.0; the notes say this feature will be ready after January 15, 2027), `cache_control` on `GenerateContentConfig` and request-level `cache_control` (mode = off) on Interactions (3.9.0).
- Python / JS 3.10.0 to 3.12.0 (2026-12-15 to 2026-12-18), per the same release notes: `MediaProcessing.AUTO` for video (3.10.0); `"auto"` video processing in the Interactions API and the public Live Interactions audio / transcript / standby / `input_mode` surface (3.11.0); removal of unused Live Interactions fields (3.11.1); model enum updates (3.12.0). Go has `MediaProcessing.AUTO` in v1.83.0 and Interactions `"auto"` in v1.84.0.
- The other SDKs made the same default change from `v1beta` to `v1`: Java 2.0.0 and .NET 2.0.0 (both 2026-11-06), and Go v1.78.0 (published 2026-11-18), which is a runtime breaking change in a minor release. Set `GOOGLE_GENAI_API_VERSION=v1beta` or the client option to restore it. Source: https://github.com/googleapis/java-genai/releases/tag/v2.0.0, https://github.com/googleapis/dotnet-genai/blob/main/CHANGELOG.md and https://github.com/googleapis/go-genai/releases/tag/v1.78.0 (fetched 2026-12-23).
- Java `com.google.genai:google-genai` 2.8.0 deprecates the positional constructors and overloads of the generated (GAOS) SDK in favor of request objects (https://github.com/googleapis/java-genai/releases/tag/v2.8.0, fetched 2026-12-23).
- Out of scope: Gemini CLI (a separate product, covered by the google-gemini-cli skill; its successor Google Antigravity is covered by the google-antigravity skill) and Firebase AI Logic (Android / Swift), which is distinct from the `android-*` and `apple-*` skills.

## Related

- [get-started](./get-started.md)
- [interactions-overview](./interactions-overview.md)
- [coding-agents](./coding-agents.md)
