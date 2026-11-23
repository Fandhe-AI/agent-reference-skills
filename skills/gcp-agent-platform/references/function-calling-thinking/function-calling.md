---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/function-calling
---

# Function Calling API Reference

With the Function Calling API you provide custom functions to a Gemini model. The model doesn't directly invoke these functions; it generates structured data output that specifies the function name and suggested arguments. Your application then calls the external API or information system (databases, CRM systems, document repositories) and can pass the result back to the model to improve response quality. A request supports at most 128 function declarations.

## Signature / Usage

### Send a function declaration (REST, `v1`)

In both REST examples, set `LOCATION` to `global`, `us`, `eu` or a region ID from the official locations list, for example `us-central1`. Any other value stops before the access token is fetched (not in the official docs).

Adapted (not in the official docs): the request URL is double-quoted, so the expanded `LOCATION`, `PROJECT_ID` and `MODEL_ID` stay one argument. Also added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. The access token is read into `TOKEN` first with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell. A `case` check picks the host from `LOCATION` (`global`: `aiplatform.googleapis.com` with `locations/global`; exactly `us` or `eu`: `aiplatform.us.rep.googleapis.com` or `aiplatform.eu.rep.googleapis.com`; any other value must be exactly letters, `-`, letters, digits, such as `us-central1`).

```bash
PROJECT_ID=myproject
LOCATION=us-central1
MODEL_ID=gemini-3.5-flash

( set +x; set +a; unset TOKEN API_HOST
LOWER=abcdefghijklmnopqrstuvwxyz DIGIT=0123456789
case "${LOCATION}" in
  global) API_HOST="aiplatform.googleapis.com" ;;
  us) API_HOST="aiplatform.us.rep.googleapis.com" ;;
  eu) API_HOST="aiplatform.eu.rep.googleapis.com" ;;
  *[^$LOWER$DIGIT-]*|-*|*-*-*|*[$DIGIT]*-*|*-[$DIGIT]*|*[$DIGIT]*[$LOWER]*) ;;
  *-*[$DIGIT]) API_HOST="${LOCATION}-aiplatform.googleapis.com" ;;
esac
[ -n "${API_HOST:-}" ] || { echo "unsupported LOCATION" >&2; exit 1; }
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H "Content-Type: application/json" \
  "https://${API_HOST}/v1/projects/${PROJECT_ID}/locations/${LOCATION}/publishers/google/models/${MODEL_ID}:generateContent" \
  -d '{
    "contents": [{
      "role": "user",
      "parts": [{
        "text": "What is the weather in Boston?"
      }]
    }],
    "tools": [{
      "functionDeclarations": [
        {
          "name": "get_current_weather",
          "description": "Get the current weather in a given location",
          "parameters": {
            "type": "object",
            "properties": {
              "location": {
                "type": "string",
                "description": "The city and state, for example San Francisco, CA or a zip code such as 95616"
              }
            },
            "required": [
              "location"
            ]
          }
        }
      ]
    }]
  }' )
```

With `LOCATION=global`, the example uses the source's `global` URL form, `https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/MODEL_ID:generateContent`.

### Send a function declaration (Google Gen AI SDK for Python)

Before you run this example (not in the official docs for this page): `genai.Client()` connects to Agent Platform only when the environment selects it. Set `GOOGLE_GENAI_USE_ENTERPRISE=True`, `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION`, as the official SDK setup does ("Set environment variables to use the Google Gen AI SDK with Vertex AI", https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/sdks/overview), and set up Application Default Credentials, for example with `gcloud auth application-default login` in a local shell (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/gcp-auth). The google-genai 3.6.1 `Client` docstring says Agent Platform users can define "`GOOGLE_GENAI_USE_ENTERPRISE=true`, `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` environment variables"; the SDK also reads the older `GOOGLE_GENAI_USE_VERTEXAI`.

```python
from google import genai
from google.genai.types import GenerateContentConfig, HttpOptions

def get_current_weather(location: str) -> str:
    """Example method. Returns the current weather.

    Args:
        location: The city and state, e.g. San Francisco, CA
    """
    weather_map: dict[str, str] = {
        "Boston, MA": "snowing",
        "San Francisco, CA": "foggy",
        "Seattle, WA": "raining",
        "Austin, TX": "hot",
        "Chicago, IL": "windy",
    }
    return weather_map.get(location, "unknown")

client = genai.Client(http_options=HttpOptions(api_version="v1"))
model_id = "gemini-3.8-flash"

response = client.models.generate_content(
    model=model_id,
    contents="What is the weather like in Boston?",
    config=GenerateContentConfig(
        tools=[get_current_weather],
    ),
)

print(response.text)
```

### Force a specific function with `FunctionCallingConfig` (REST, `v1beta1`)

Set the function calling `mode` to `ANY` and list the names in `allowed_function_names` (`allowedFunctionNames` in REST). If `allowed_function_names` is empty, any of the provided functions can be returned.

Adapted (not in the official docs): removed the trailing comma after the `properties` object of `get_store_location`, which made the JSON body invalid, and double-quoted the request URL, so the expanded `LOCATION`, `PROJECT_ID` and `MODEL_ID` stay one argument. Also added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero. The access token is read into `TOKEN` first with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell. A `case` check picks the host from `LOCATION` (`global`: `aiplatform.googleapis.com` with `locations/global`; exactly `us` or `eu`: `aiplatform.us.rep.googleapis.com` or `aiplatform.eu.rep.googleapis.com`; any other value must be exactly letters, `-`, letters, digits, such as `us-central1`).

```bash
PROJECT_ID=myproject
LOCATION=us-central1
MODEL_ID=gemini-3.5-flash

( set +x; set +a; unset TOKEN API_HOST
LOWER=abcdefghijklmnopqrstuvwxyz DIGIT=0123456789
case "${LOCATION}" in
  global) API_HOST="aiplatform.googleapis.com" ;;
  us) API_HOST="aiplatform.us.rep.googleapis.com" ;;
  eu) API_HOST="aiplatform.eu.rep.googleapis.com" ;;
  *[^$LOWER$DIGIT-]*|-*|*-*-*|*[$DIGIT]*-*|*-[$DIGIT]*|*[$DIGIT]*[$LOWER]*) ;;
  *-*[$DIGIT]) API_HOST="${LOCATION}-aiplatform.googleapis.com" ;;
esac
[ -n "${API_HOST:-}" ] || { echo "unsupported LOCATION" >&2; exit 1; }
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H "Content-Type: application/json" \
  "https://${API_HOST}/v1beta1/projects/${PROJECT_ID}/locations/${LOCATION}/publishers/google/models/${MODEL_ID}:generateContent" \
  -d '{
    "contents": [{
      "role": "user",
      "parts": [{
        "text": "Do you have the White Pixel 8 Pro 128GB in stock in the US?"
      }]
    }],
    "tools": [{
      "functionDeclarations": [
        {
          "name": "get_product_sku",
          "description": "Get the available inventory for a Google products, for example: Pixel phones, Pixel Watches, Google Home etc",
          "parameters": {
            "type": "object",
            "properties": {
              "product_name": {"type": "string", "description": "Product name"}
            }
          }
        },
        {
          "name": "get_store_location",
          "description": "Get the location of the closest store",
          "parameters": {
            "type": "object",
            "properties": {
              "location": {"type": "string", "description": "Location"}
            }
          }
        }
      ]
    }],
    "toolConfig": {
        "functionCallingConfig": {
            "mode":"ANY",
            "allowedFunctionNames": ["get_product_sku"]
      }
    },
    "generationConfig": {
      "temperature": 0.95,
      "topP": 1.0,
      "maxOutputTokens": 8192
    }
  }' )
```

### OpenAI-compatible endpoint (REST, `v1beta1`)

Function calling can also be called through the OpenAI library or REST (see "Call Agent Platform models by using the OpenAI library" in the Agent Platform docs).

```text
POST https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/endpoints/openapi/chat/completions
```

Adapted (not in the official docs): `"type": "OBJECT"` in `parameters` is written `"type": "object"`, the JSON Schema type name (Notes).

```json
{
  "model": "google/MODEL_ID",
  "messages": [
    {
      "role": "user",
      "content": "What is the weather in Boston?"
    }
  ],
  "tools": [
    {
      "type": "function",
      "function": {
        "name": "get_current_weather",
        "description": "Get the current weather in a given location",
        "parameters": {
          "type": "object",
          "properties": {
            "location": {
              "type": "string",
              "description": "The city and state, e.g. San Francisco, CA or a zip code e.g. 95616"
            }
           },
          "required": ["location"]
        }
      }
    }
  ]
}
```

## Options / Props

### `FunctionDeclaration`

| Parameters ||
|---|---|
| `name` | `string` The name of the function to call. Must start with a letter or an underscore. Must be a-z, A-Z, 0-9, or contains underscores, dots, or dashes, with a maximum length of 64. |
| `description` | Optional: `string` The description and purpose of the function. The model uses this to decide how and whether to call the function. For the best results, we recommend that you include a description. |
| `parameters` | Optional: `Schema` Describes the parameters of the function in the OpenAPI JSON Schema Object format: [OpenAPI 3.0 specification](https://spec.openapis.org/oas/v3.0.3). |
| `response` | Optional: `Schema` Describes the output from the function in the OpenAPI JSON Schema Object format: [OpenAPI 3.0 specification](https://spec.openapis.org/oas/v3.0.3). |

### `Schema`

| Parameters ||
|---|---|
| type | `string` Enum. The type of the data. Must be one of: - `STRING` - `INTEGER` - `BOOLEAN` - `NUMBER` - `ARRAY` - `OBJECT` |
| `description` | Optional: `string` Description of the data. |
| `enum` | Optional: `string[]` Possible values of the element of primitive type with enum format. |
| `items` | Optional: `Schema` Schema of the elements of `Type.ARRAY` |
| `properties` | Optional: `map<string, Schema>` Schema of the properties of `Type.OBJECT` |
| `required` | Optional: `string[]` Required properties of `Type.OBJECT`. |
| `nullable` | Optional: `bool` Indicates if the value may be `null`. |

### `FunctionCallingConfig`

| Parameters ||
|---|---|
| `mode` | Optional: `enum` (one value, for example `"ANY"`; corrected, Notes) - `AUTO`: Default model behavior. The model can make predictions in either a function call form or a natural language response form. The model decides which form to use based on the context. - `NONE`: The model doesn't make any predictions in the form of function calls. - `ANY`: The model is constrained to always predict a function call. If `allowed_function_names` is not provided, the model picks from all of the available function declarations. If `allowed_function_names` is provided, the model picks from the set of allowed functions. |
| `allowed_function_names` | Optional: `string[]` Function names to call. Only set when the `mode` is `ANY`. Function names should match `[FunctionDeclaration.name]`. With mode set to `ANY`, the model will predict a function call from the set of function names provided. |
| `stream_function_call_arguments` | Optional: `boolean` If `true`, function call arguments are streamed back incrementally in chunks. Default is `false`. |

### `functionCall`

| Parameters ||
|---|---|
| `name` | `string` The name of the function to call. |
| `args` | `Struct` The function parameters and values in JSON object format. |
| `id` | Optional: `string` The unique ID of the function call. Supported in the `v1beta1` API for Gemini 3 and later models. If populated, execute the `functionCall` and return the response with the matching `id`. |

### `Part` (thought signature)

| Parameters ||
|---|---|
| `thoughtSignature` | Optional: `string` (`format: byte`) "An opaque signature for the thought so it can be reused in subsequent requests." It is a field of the `Part` that holds the `functionCall`, at the same level as `functionCall`, not inside it (Discovery `aiplatform.v1`, `Part.thoughtSignature`). When you build the history yourself, send back the whole original `Part` with its `thoughtSignature` (Notes). |

### `functionResponse`

| Parameters ||
|---|---|
| `name` | `string` The name of the function to call. |
| `response` | `Struct` The function response in JSON object format. |
| `id` | Optional: `string` The ID of the function call that this response is for. Supported in the `v1beta1` API for Gemini 3 and later models. Populate this field to match the corresponding `functionCall.id`. |
| `parts` | Optional: `FunctionResponsePart[]` Optional multimodal parts of the function response. Can be used to return images, audio, or video along with structured JSON response. |

### `FunctionResponsePart`

| Parameters ||
|---|---|
| `inline_data` | Optional: `FunctionResponseBlob` Inline data of the function response part. |
| `file_data` | Optional: `FunctionResponseFileData` URI based data of the function response part. |

### `FunctionResponseBlob`

| Parameters ||
|---|---|
| `mime_type` | `string` The IANA MIME type of the inline data. |
| `data` | `bytes` The raw binary data. |
| `display_name` | Optional: `string` The display name of the inline data. |

### `FunctionResponseFileData`

| Parameters ||
|---|---|
| `mime_type` | `string` The IANA MIME type of the file data. |
| `file_uri` | `string` The URI of the file data. |
| `display_name` | Optional: `string` The display name of the file data. |

## Notes

- `FunctionDeclaration`: Defines a function the model can generate JSON inputs for, based on OpenAPI 3.0.
- Supported models: Gemini Robotics ER 2 (preview), Gemini 4 Hydrogen, Gemini 4 Carbon for cyber, Gemini 4 Carbon, Gemini 4 Argon Cyber Permissive, Gemini 4 Argon, Gemini 3.8 Live, Gemini 3.8 Flash Cyber, Gemini 3.8 Flash, Gemini 3.7 Flash, Gemini 3.6 Flash, Gemini 3.5 Flash-Lite, Gemini 3.5 Flash, Gemini 3.1 Pro (preview), Gemini 3.1 Flash-Lite, Gemini 3 Flash (preview), Gemini 2.5 Pro, Gemini 2.5 Flash-Lite, Gemini 2.5 Flash with Gemini Live API native audio, Gemini 2.5 Flash.
- Limitation: the maximum number of function declarations in a request is 128.
- The model only proposes a function name and arguments. Your application executes the function; treat model-chosen arguments as untrusted input and validate them before calling databases, APIs or URLs. The Python SDK example passes a plain Python function in `tools`; the source page does not say what the SDK does with it. In google-genai 3.6.1 a Python callable in `tools` enables automatic function calling, where the SDK runs the function locally and sends the result back (`google/genai/_extra_utils.py`, see `should_disable_afc`), unless it is turned off with `automatic_function_calling`.
- Corrected from the official docs: the original `get_store_location` declaration had `"properties": {...},` followed by `}` (trailing comma, invalid JSON).
- The first curl example uses `functionDeclarations` (camelCase); the REST request body template in the source uses `function_declarations`. The `v1` examples shown here use camelCase.
- The source shows the `global` location in the host as `aiplatform.googleapis.com`; regional hosts use `LOCATION-aiplatform.googleapis.com`. The locations page lists `aiplatform.us.rep.googleapis.com` for `us` and `aiplatform.eu.rep.googleapis.com` for `eu` (https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations, retrieved 2026-11-24); its example uses them with `/v1/`, and the retrieved docs do not show them with `v1beta1`, the version of the second REST example.
- `id` / `functionResponse.id` matching is documented for the `v1beta1` API with Gemini 3 and later models.
- The Gen AI SDK examples use the Agent Platform endpoint with ADC; the Gemini Developer API with API keys is covered by the `google-gemini-api` skill.
- The source also shows PowerShell, Node.js, Java, Go and an OpenAI-library Python example (which uses model `google/gemini-2.0-flash-001`), plus a syntax template containing `...` elisions; these were left out.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/models/function-calling (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs. Measured on gcloud 593.0.0 only: `log_http=false` still logged the token.
- Corrected from the official docs: the source's `Schema` table gives `items` as "Optional: `Schema[]`" and `properties` as "Optional: `Schema`". In the Discovery document (`aiplatform.v1`), `Schema.items` is a single `Schema` ("If type is `ARRAY`, `items` specifies the schema of elements in the array.") and `Schema.properties` is an object whose values are `Schema` ("a map of property names to schema definitions for each property of the object"); the table uses `Schema` and `map<string, Schema>`.
- Corrected from the official docs: the source lists `thought_signature` in the `functionCall` table ("An opaque token that encapsulates the model's internal reasoning state. If present, it must be included in the next turn of the conversation to maintain context for multi-step tool use."). In the Discovery document (`aiplatform.v1`), `FunctionCall` has `args`, `id`, `name`, `partialArgs` and `willContinue` only, and `thoughtSignature` is a field of `Part`; the thought signatures page shows `"thoughtSignature": "<SIGNATURE_A>"` next to `"functionCall"` in the same element of `parts` (its Turn 1, Step 1 model response) and says "The simplest way to handle thought signatures is to include all `Part`s from all previous messages in the conversation history when sending a new request, exactly as they were returned by the model." and "If a required thought signature is not returned when using Gemini 3 models, the model will return a `400` error." (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/thinking/thought-signatures)
- Adapted from the official docs: the source's two `curl` commands pass the `https://${LOCATION}-aiplatform.googleapis.com/...` URL unquoted; the examples double-quote it, so the expanded variables are not split into several arguments or expanded as patterns.
- Corrected from the official docs: the source's OpenAI-compatible REST body gives `parameters` as `"type": "OBJECT"`. The same source page's Python (OpenAI) sample passes `"type": "object"` in `parameters`, and the OpenAI library overview says the OpenAI `parameters` field "is described as a JSON Schema object" (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/migrate/openai/overview); the example uses `object`, the JSON Schema type name.
- Corrected from the official docs: the source gives `mode` as `enum/string[]`; in the Discovery document (`aiplatform.v1`), `FunctionCallingConfig.mode` is a single `string` enum and `allowedFunctionNames` is an array of `string`.
- Adapted from the official docs: the source expands `LOCATION` directly into the host of a request that carries a Bearer token. The examples choose the host with a `case` check inside the subshell, before the token is fetched, and stop on any other value. The character sets are spelled out (no locale ranges); `[^...]` replaces `[!...]`, which interactive zsh history-expands.

## Related

- [thinking.md](./thinking.md)
