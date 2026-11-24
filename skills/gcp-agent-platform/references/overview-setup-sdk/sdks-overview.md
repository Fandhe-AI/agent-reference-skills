---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/sdks/overview
---

# Google Gen AI SDK overview

The Google Gen AI SDK provides a unified interface to Gemini models through both the Gemini Developer API and the Gemini API on Agent Platform. With a few exceptions, code that runs on one platform runs on both, so you can prototype on the Gemini Developer API and migrate to Agent Platform without rewriting code.

## Signature / Usage

### Python: install and configure

```bash
pip install --upgrade google-genai
```

Set environment variables to use the Google Gen AI SDK with Agent Platform:

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

### Python: quickstart with all Google Cloud capabilities

Set up ADC first (`gcloud auth application-default login`, [gcp-auth.md](./gcp-auth.md)) (not in the official docs).

```python
from google import genai
from google.genai.types import HttpOptions

client = genai.Client(http_options=HttpOptions(api_version="v1"))
response = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="How does AI work?",
)
print(response.text)
```

### Python: quickstart in express mode

Adapted (not in the official docs): the API key comes from the `GOOGLE_API_KEY` environment variable, not a string literal; the model is `gemini-2.5-flash`, listed in the table in [express-mode-overview.md](./express-mode-overview.md), instead of the source's `gemini-3.5-flash` (Notes); the example-response comment lines after `print(response.text)` are left out.

```python
import os

from google import genai

API_KEY = os.environ["GOOGLE_API_KEY"]

client = genai.Client(vertexai=True, api_key=API_KEY)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Explain bubble sort to me.",
)

print(response.text)
```

### Node.js: install and quickstart

```bash
npm install @google/genai
```

Adapted (not in the official docs): `MODEL_FLASH_LITE` is defined here, not imported from `./constants.js` (Notes). The SDK reads the API key from the environment (Notes). The destination comes from `GOOGLE_GENAI_USE_ENTERPRISE`, else `GOOGLE_GENAI_USE_VERTEXAI`; if neither is set or a value isn't `true` or `false`, the script stops before creating a client (Notes).

```javascript
import {GoogleGenAI} from '@google/genai';

const MODEL_FLASH_LITE = 'gemini-2.5-flash-lite';

const GOOGLE_CLOUD_PROJECT = process.env.GOOGLE_CLOUD_PROJECT;
const GOOGLE_CLOUD_LOCATION = process.env.GOOGLE_CLOUD_LOCATION;

function parseBooleanEnv(name) {
  const value = process.env[name]?.trim().toLowerCase();
  if (value === undefined) return undefined;
  if (value === 'true') return true;
  if (value === 'false') return false;
  throw new Error(`${name} must be true or false`);
}

async function generateContentFromMLDev() {
  const ai = new GoogleGenAI({vertexai: false});
  const response = await ai.models.generateContent({
    model: MODEL_FLASH_LITE,
    contents: 'why is the sky blue?',
  });
  console.debug(response.text);
}

async function generateContentFromVertexAI() {
  const ai = new GoogleGenAI({
    vertexai: true,
    project: GOOGLE_CLOUD_PROJECT,
    location: GOOGLE_CLOUD_LOCATION,
  });
  const response = await ai.models.generateContent({
    model: MODEL_FLASH_LITE,
    contents: 'why is the sky blue?',
  });
  console.debug(response.text);
}

async function main() {
  const useAgentPlatform =
    parseBooleanEnv('GOOGLE_GENAI_USE_ENTERPRISE') ??
    parseBooleanEnv('GOOGLE_GENAI_USE_VERTEXAI');
  if (useAgentPlatform === undefined) {
    throw new Error('Set GOOGLE_GENAI_USE_ENTERPRISE to true or false');
  }
  if (useAgentPlatform) {
    await generateContentFromVertexAI();
  } else {
    await generateContentFromMLDev();
  }
}

main();
```

## Notes

- Source inconsistency: this official sample calls `gemini-3.5-flash`, which is not in the model table of the official express mode page ("Only the models listed in the preceding table are supported in express mode."). Adapted from the official docs: the example here uses `gemini-2.5-flash`, which that table lists.
- The Gen AI SDK here targets the Agent Platform endpoint with Application Default Credentials (or an express mode API key); Gemini Developer API keys from Google AI Studio are covered by the `google-gemini-api` skill.
- The source's Python and Go quickstarts pin `api_version="v1"` / `APIVersion: "v1"`.
- The environment variable block sets `GOOGLE_GENAI_USE_ENTERPRISE=True`; the source's Node.js sample reads only `GOOGLE_GENAI_USE_VERTEXAI`, and its Java sample comments refer to `GOOGLE_GENAI_USE_VERTEXAI`. Both variables exist in google-genai 3.6.1 (`google/genai/_api_client.py` reads both and, if they conflict, uses `GOOGLE_GENAI_USE_ENTERPRISE`); likewise `vertexai=True` in the express mode example is documented in `client.py` as the "Legacy flag for `enterprise`".
- Adapted from the official docs: the source imports `MODEL_FLASH_LITE` from `./constants.js`, which the page does not provide; `gemini-2.5-flash-lite` is that constant's value in `sdk-samples/constants.ts` at tag `v3.6.1` (https://github.com/googleapis/js-genai/blob/v3.6.1/sdk-samples/constants.ts).
- Corrected from the official docs: the source's `if (GOOGLE_GENAI_USE_VERTEXAI)` ignores `GOOGLE_GENAI_USE_ENTERPRISE` and treats the string `false` as true. `@google/genai` 3.6.1 (`dist/node/index.mjs`, `resolveCloudFlag`, `getEnv`, `stringToBoolean`) reads both variables, trims them, lets `GOOGLE_GENAI_USE_ENTERPRISE` win, and treats only a case-insensitive `true` as true. Unlike the SDK, which falls back to the Gemini Developer API when neither is set, the example stops, so a prompt is not sent there by accident; an explicit `false` still selects it.
- `GOOGLE_API_KEY` is the variable google-genai 3.6.1 reads for an API key (`_api_client.py` prefers it over `GEMINI_API_KEY`).
- SDK packages listed by the source: Python `google-genai` on PyPI (GitHub `python-genai`); Go `google.golang.org/genai` on go.dev (GitHub `go-genai`); Node.js (TypeScript / JavaScript) `@google/genai` on npm (GitHub `js-genai`); Java `com.google.genai:google-genai` on Maven Central (GitHub `java-genai`; the source's Maven snippet pins version `1.4.1`); C# (.NET) `Google.GenAI` on NuGet (GitHub `dotnet-genai`).
- Adapted from the official docs: the source writes `API_KEY = "YOUR_API_KEY"` with `# TODO(developer): Update below line`; the literal key is replaced by an environment variable.
- Java: some services exist only in one API backend; the SDK throws `UnsupportedOperationException` if you use a service that is not available in the selected backend (from the source's Java sample comments).
- The source also shows Go, Java, and C# quickstarts and Maven / `go get` / `dotnet add package` installs (see the libraries page for install commands); they are omitted here.
- The "Intro to the Google Gen AI SDK" notebook is linked from the source (Colab, Colab Enterprise, Workbench, GitHub).
- Adapted from the official docs: the source passes `process.env.GEMINI_API_KEY || process.env.GOOGLE_API_KEY`, the reverse of `@google/genai` 3.6.1, whose `getApiKeyFromEnv` (`dist/node/index.mjs`) uses `GOOGLE_API_KEY` when both are set. The example omits `apiKey`.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/sdks/overview (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [libraries.md](./libraries.md)
- [migrate-google-ai.md](./migrate-google-ai.md)
- [express-mode-overview.md](./express-mode-overview.md)
- [gcp-auth.md](./gcp-auth.md)
