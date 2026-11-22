---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-use
---

# Use a context cache

Reference content stored in a context cache from a prompt by passing the cache's full resource name, using REST or the Python SDK. The cache must be created first.

## Signature / Usage

Use the cache's project, location and model (not in the official docs): set `GOOGLE_CLOUD_PROJECT` / `GOOGLE_CLOUD_LOCATION` (or `PROJECT_ID` / `LOCATION` in REST) to the project and location where the cache was created, and `MODEL_ID` in the SDK and REST examples below to the last segment of the cache's `model`, which is "The resource name for the model used to create the cache" (`projects/PROJECT_NUMBER/locations/LOCATION/publishers/PUBLISHER_NAME/models/MODEL_ID`). In the SDK, `model=` also takes the full resource name: google-genai 3.6.1 (`_transformers.py`, `t_model`) passes a name that starts with `projects/`, `models/` or `publishers/` through unchanged and turns a bare ID into `publishers/google/models/ID`.

### Python (Google Gen AI SDK)

Before you run this example (not in the official docs for this page): `genai.Client()` connects to Agent Platform only when the environment selects it. Set `GOOGLE_GENAI_USE_ENTERPRISE=True`, `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION`, as the official SDK setup does ("Set environment variables to use the Google Gen AI SDK with Vertex AI", https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/sdks/overview; sdks-overview.md in overview-setup-sdk), and set up Application Default Credentials, for example with `gcloud auth application-default login` in a local shell (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/gcp-auth). The google-genai 3.6.1 `Client` docstring says Agent Platform users can define "`GOOGLE_GENAI_USE_ENTERPRISE=true`, `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` environment variables"; the SDK also reads the older `GOOGLE_GENAI_USE_VERTEXAI`.

Adapted (not in the official docs): the source leaves `cache_name` undefined and only shows its format in a comment (`# E.g cache_name = 'projects/.../locations/.../cachedContents/1111111111111111111'`); the comment is replaced by an assignment with the resource-name placeholders of the REST example on this page, and the example-response comment lines after `print(response.text)` are left out. Also, the source's fixed `gemini-3.5-flash` is written `MODEL_ID` (see the line at the top of Signature / Usage).

```python
from google import genai
from google.genai.types import GenerateContentConfig, HttpOptions

client = genai.Client(http_options=HttpOptions(api_version="v1"))
# Use content cache to generate text response
cache_name = "projects/PROJECT_NUMBER/locations/LOCATION/cachedContents/CACHE_ID"
response = client.models.generate_content(
    model="MODEL_ID",
    contents="Summarize the pdfs",
    config=GenerateContentConfig(
        cached_content=cache_name,
    ),
)
print(response.text)
```

### REST

Host and path (not in the official docs): `LOCATION` appears both as the host's region prefix (`LOCATION-aiplatform.googleapis.com`) and in the path (`locations/LOCATION`). For `global`, drop the host prefix and keep `locations/global` in the path; the locations page says "When using the global endpoint, use `https://aiplatform.googleapis.com/v1/projects/${GOOGLE_CLOUD_PROJECT}/locations/global/publishers/google/models/${MODEL_ID}:generateContent` instead of a service endpoint prepended with `https://${GOOGLE_CLOUD_LOCATION}-aiplatform.googleapis.com`." (https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations). This applies to both `generateContent` URLs on this page.

Adapted (not in the official docs): the source's fixed `gemini-3.5-flash` is written `MODEL_ID` (see the line at the top of Signature / Usage).

```text
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent
```

Adapted (not in the official docs): the source request body has trailing commas after `"topP": 0.95` and after the `safetySettings` array, which is invalid JSON; they are removed.

```json
{
  "cachedContent": "projects/PROJECT_NUMBER/locations/LOCATION/cachedContents/CACHE_ID",
  "contents": [
      {"role":"user","parts":[{"text":"PROMPT_TEXT"}]}
  ],
  "generationConfig": {
      "maxOutputTokens": 8192,
      "temperature": 1,
      "topP": 0.95
  },
  "safetySettings": [
      {
          "category": "HARM_CATEGORY_HATE_SPEECH",
          "threshold": "BLOCK_MEDIUM_AND_ABOVE"
      },
      {
          "category": "HARM_CATEGORY_DANGEROUS_CONTENT",
          "threshold": "BLOCK_MEDIUM_AND_ABOVE"
      },
      {
          "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT",
          "threshold": "BLOCK_MEDIUM_AND_ABOVE"
      },
      {
          "category": "HARM_CATEGORY_HARASSMENT",
          "threshold": "BLOCK_MEDIUM_AND_ABOVE"
      }
  ]
}
```

Save the body as `request.json`, then:

Adapted (not in the official docs): added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell. Also, the source's fixed `gemini-3.5-flash` is written `MODEL_ID` (see the line at the top of Signature / Usage).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent" )
```

## Notes

- Context cache object properties: `name` (resource name `projects/PROJECT_NUMBER/locations/LOCATION/cachedContents/CACHE_ID`; use the full name in code); `model` (resource name of the model used to create the cache, `projects/PROJECT_NUMBER/locations/LOCATION/publishers/PUBLISHER_NAME/models/MODEL_ID`); `createTime`; `updateTime` (equals `createTime` until the cache is updated); `expireTime` (default 60 minutes after `createTime`).
- REST replacements: `PROJECT_ID` (your project ID); `LOCATION` (the region where the request to create the context cache was processed); `PROMPT_TEXT` (the text prompt to submit to the model).
- Adapted from the official docs: the Python example's `# E.g cache_name = 'projects/.../locations/.../cachedContents/1111111111111111111'` comment becomes `cache_name = "projects/PROJECT_NUMBER/locations/LOCATION/cachedContents/CACHE_ID"`, so `cache_name` is defined; use the `name` returned when the cache was created.
- If these are specified when you create a context cache, don't specify them again in the request: in the Gen AI SDK the `GenerateContentConfig` fields `system_instruction`, `tool_config` and `tools`, in REST `systemInstruction`, `toolConfig` and `tools`. Corrected from the official docs: the source names them "`GenerativeModel.system_instructions`", "`GenerativeModel.tool_config`" and "`GenerativeModel.tools`" (the older Vertex AI SDK class); google-genai 3.6.1 `GenerateContentConfig` has `system_instruction`, `tool_config` and `tools`.
- After a cache expires it is marked for deletion; don't assume it can be used or updated. Recreate it with an appropriate expiration time.
- The location in the request must be the region where the cache was created.
- Corrected from the official docs: the REST body ended `"topP": 0.95,` and `],` before the closing braces (trailing commas).
- The source also shows PowerShell, Go, Java and Node.js samples and an "Example curl command" block (omitted: invalid JSON trailing commas, and `${...}` variables inside single quotes are not expanded).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-use (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell.
- Adapted from the official docs: the source's Python and REST examples name `gemini-3.5-flash`; the examples use the placeholder `MODEL_ID`, the model of the cache.

## Related

- [context-cache-overview.md](./context-cache-overview.md)
- [context-cache-create.md](./context-cache-create.md)
