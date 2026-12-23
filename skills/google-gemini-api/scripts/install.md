---
source: https://aistudio.google.com/docs/libraries
---

# Install the Google GenAI SDK

Install commands for the official Google GenAI SDK in Python, JavaScript, Go, Java, and C#.

## Python

Adapted (not in the official docs): the page gives this command inline, not as a code block.

```sh
pip install google-genai
```

PyPI package `google-genai`. Repository: `googleapis/python-genai`.

## JavaScript

Adapted (not in the official docs): the page gives this command inline, not as a code block.

```sh
npm install @google/genai
```

npm package `@google/genai`. Repository: `googleapis/js-genai`.

## Go

Adapted (not in the official docs): the page gives this command inline, not as a code block.

```sh
go get google.golang.org/genai
```

Go module `google.golang.org/genai`. Repository: `googleapis/go-genai`.

## Java (Maven)

```xml
<dependencies>
  <dependency>
    <groupId>com.google.genai</groupId>
    <artifactId>google-genai</artifactId>
    <version>1.0.0</version>
  </dependency>
</dependencies>
```

Add to the `pom.xml` dependencies. The `<version>1.0.0</version>` is copied as written in the official page. Repository: `googleapis/java-genai`.

## C# (.NET)

Adapted (not in the official docs): the page gives this command inline, not as a code block.

```sh
dotnet add package Google.GenAI
```

NuGet package `Google.GenAI`. Repository: `googleapis/dotnet-genai`.

## Notes

- Source: https://aistudio.google.com/docs/libraries (fetched 2026-12-23).
- The Python, JavaScript, Go and C# commands are Adapted: same text as the page, moved from inline code into code blocks.
- Versions measured on 2026-12-23 (registry lookups, not from the docs page): `google-genai` 3.12.0 (PyPI), `@google/genai` 3.12.0 (npm `latest`), `google.golang.org/genai` v1.85.0, `com.google.genai:google-genai` 2.12.0 (Maven Central), `Google.GenAI` 2.7.0 (NuGet).
- Python and JavaScript 3.0.0, Java 2.0.0, .NET 2.0.0 and Go v1.78.0 changed the default Gemini Developer API version from `v1beta` to `v1`; features that exist only on `v1beta` (for example the Live API) need the version set explicitly.
- `@google/genai` 3.x requires Node.js >=22; on Node.js 20 pin `@google/genai@^2` (per the JS 3.0.0 release notes, https://github.com/googleapis/js-genai/releases/tag/v3.0.0, fetched 2026-12-23). Python `google-genai` 3.x installs `httpx2` instead of `httpx` by default. The Maven `1.0.0` above is the docs example, not the current version.
- The legacy libraries (for example `google-generativeai`, `@google/generative-ai`) were deprecated as of November 30th, 2025; do not install them for new projects. See `references/migration/migrate-genai-sdk.md`.
- Install commands modify the current Python / Node / Go / .NET environment. Run them inside a virtual environment or project directory.
