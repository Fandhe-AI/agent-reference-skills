---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output
---

# Structured output (control generated output)

Define a response schema for a Gemini model's output (valid JSON, or an enum value); the source says the output "always adheres to a specific schema" and that you can extract data "without any post-processing". The schema is passed through the API; there is no console support. For `generateContent`, before parsing, check that the response has a candidate with `content` and that its `finishReason` is `STOP` (Notes).

## Signature / Usage

The Python examples select Agent Platform through these environment variables:

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

### Python: JSON response schema

```python
from google import genai
from google.genai.types import HttpOptions

response_schema = {
    "type": "ARRAY",
    "items": {
        "type": "OBJECT",
        "properties": {
            "recipe_name": {"type": "STRING"},
            "ingredients": {"type": "ARRAY", "items": {"type": "STRING"}},
        },
        "required": ["recipe_name", "ingredients"],
    },
}

prompt = """
    List a few popular cookie recipes.
"""

client = genai.Client(http_options=HttpOptions(api_version="v1"))
response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents=prompt,
    config={
        "response_mime_type": "application/json",
        "response_schema": response_schema,
    },
)

print(response.text)
# Example output:
# [
#     {
#         "ingredients": [
#             "2 1/4 cups all-purpose flour",
#             "1 teaspoon baking soda",
#             "1 teaspoon salt",
#             "1 cup (2 sticks) unsalted butter, softened",
#             "3/4 cup granulated sugar",
#             "3/4 cup packed brown sugar",
#             "1 teaspoon vanilla extract",
#             "2 large eggs",
#             "2 cups chocolate chips",
#         ],
#         "recipe_name": "Chocolate Chip Cookies",
#     }
# ]
```

### Python: nullable fields

```python
from google import genai
from google.genai.types import GenerateContentConfig, HttpOptions

response_schema = {
    "type": "OBJECT",
    "properties": {
        "forecast": {
            "type": "ARRAY",
            "items": {
                "type": "OBJECT",
                "properties": {
                    "Day": {"type": "STRING", "nullable": True},
                    "Forecast": {"type": "STRING", "nullable": True},
                    "Temperature": {"type": "INTEGER", "nullable": True},
                    "Humidity": {"type": "STRING", "nullable": True},
                    "Wind Speed": {"type": "INTEGER", "nullable": True},
                },
                "required": ["Day", "Temperature", "Forecast", "Wind Speed"],
            },
        }
    },
}

prompt = """
    The week ahead brings a mix of weather conditions.
    Sunday is expected to be sunny with a temperature of 77°F and a humidity level of 50%. Winds will be light at around 10 km/h.
    Monday will see partly cloudy skies with a slightly cooler temperature of 72°F and the winds will pick up slightly to around 15 km/h.
    Tuesday brings rain showers, with temperatures dropping to 64°F and humidity rising to 70%.
    Wednesday may see thunderstorms, with a temperature of 68°F.
    Thursday will be cloudy with a temperature of 66°F and moderate humidity at 60%.
    Friday returns to partly cloudy conditions, with a temperature of 73°F and the Winds will be light at 12 km/h.
    Finally, Saturday rounds off the week with sunny skies, a temperature of 80°F, and a humidity level of 40%. Winds will be gentle at 8 km/h.
"""

client = genai.Client(http_options=HttpOptions(api_version="v1"))
response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents=prompt,
    config=GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=response_schema,
    ),
)

print(response.text)
# Example output:
# {"forecast": [{"Day": "Sunday", "Forecast": "sunny", "Temperature": 77, "Wind Speed": 10, "Humidity": "50%"},
#   {"Day": "Monday", "Forecast": "partly cloudy", "Temperature": 72, "Wind Speed": 15},
#   {"Day": "Tuesday", "Forecast": "rain showers", "Temperature": 64, "Wind Speed": null, "Humidity": "70%"},
#   {"Day": "Wednesday", "Forecast": "thunderstorms", "Temperature": 68, "Wind Speed": null},
#   {"Day": "Thursday", "Forecast": "cloudy", "Temperature": 66, "Wind Speed": null, "Humidity": "60%"},
#   {"Day": "Friday", "Forecast": "partly cloudy", "Temperature": 73, "Wind Speed": 12},
#   {"Day": "Saturday", "Forecast": "sunny", "Temperature": 80, "Wind Speed": 8, "Humidity": "40%"}]}
```

### Python: enum output (`text/x.enum`)

```python
from google import genai
from google.genai.types import GenerateContentConfig, HttpOptions

client = genai.Client(http_options=HttpOptions(api_version="v1"))
response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="What type of instrument is an oboe?",
    config=GenerateContentConfig(
        response_mime_type="text/x.enum",
        response_schema={
            "type": "STRING",
            "enum": ["Percussion", "String", "Woodwind", "Brass", "Keyboard"],
        },
    ),
)

print(response.text)
# Example output:
# Woodwind
```

### REST: GenerateContent API

Adapted (not in the official docs): the host is written `API_HOST` (`aiplatform.googleapis.com` for `global`, `aiplatform.us.rep.googleapis.com` or `aiplatform.eu.rep.googleapis.com` for `us` or `eu`, `LOCATION-aiplatform.googleapis.com` for a region) instead of the source's `LOCATION-aiplatform.googleapis.com` (Notes).

```text
POST https://API_HOST/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:GENERATE_RESPONSE_METHOD
```

Adapted (not in the official docs): `contents` and `parts` are arrays (Notes).

```json
{
  "contents": [{
    "role": "user",
    "parts": [{
      "text": "List a few popular cookie recipes."
    }]
  }],
  "generation_config": {
    "maxOutputTokens": 2048,
    "responseMimeType": "application/json",
    "responseSchema": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "recipe_name": {
            "type": "string",
            "description": "The name of the cookie recipe."
          }
        },
        "required": ["recipe_name"]
      }
    }
  }
}
```

Save the body as `generate-content-request.json`, then:

Adapted (not in the official docs): added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. Added `--no-buffer`, so with `streamGenerateContent` `curl` writes events as they arrive. The access token is read into `TOKEN` first with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell. A `case` check picks the host from `LOCATION` (`global`: `aiplatform.googleapis.com` with `locations/global`; exactly `us` or `eu`: `aiplatform.us.rep.googleapis.com` or `aiplatform.eu.rep.googleapis.com`; any other value must be exactly letters, `-`, letters, digits, such as `us-central1`).

```bash
LOCATION="LOCATION"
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
     --no-buffer \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @generate-content-request.json \
     "https://${API_HOST}/v1/projects/PROJECT_ID/locations/${LOCATION}/publishers/google/models/MODEL_ID:GENERATE_RESPONSE_METHOD" )
```

### REST: Interactions API

```text
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions
```

```json
{
  "model": "MODEL_ID",
  "input": [
    {
      "type": "user_input",
      "content": [
        {
          "type": "text",
          "text": "List a few popular cookie recipes."
        }
      ]
    }
  ],
  "generation_config": {
    "max_output_tokens": 2048
  },
  "response_format": {
    "type": "text",
    "mime_type": "application/json",
    "schema": {
      "type": "array",
      "items": {
        "type": "object",
        "properties": {
          "recipe_name": {
            "type": "string",
            "description": "The name of the cookie recipe."
          }
        },
        "required": ["recipe_name"]
      }
    }
  }
}
```

Save the body as `interactions-request.json`, then:

Adapted (not in the official docs): added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. The access token is read into `TOKEN` first with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @interactions-request.json \
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions" )
```

## Options / Props

### Schema field constraints

| Name | Type | Default | Description |
|---|---|---|---|
| `enum` | — | — | Only non-empty `string` elements; an empty string `""` returns `400 INVALID_ARGUMENT`, `cannot be empty`. |
| `format` | — | — | Supports `date`, `date-time`, `duration`, and `time`, as described in the OpenAPI Initiative Registry (https://spec.openapis.org/registry/format/). |
| `properties` | — | — | Keys must be non-empty strings; an empty key returns `400 INVALID_ARGUMENT`, `key cannot be empty`. |
| `propertyOrdering` | — | — | `responseSchema` field on Agent Platform, not a standard OpenAPI field (Notes); its entries must be unique and valid keys of `properties`. |

## Notes

- Adapted from the official docs: the official example passes a single object for `contents` and `parts`; the Discovery document (`aiplatform.v1`) defines both as arrays (`GenerateContentRequest.contents`, `Content.parts`).
- GenerateContent REST placeholders: `GENERATE_RESPONSE_METHOD` is `streamGenerateContent` (streamed as it's generated, to reduce perceived latency) or `generateContent` (returned after it's fully generated); `LOCATION` is the region to process the request; `PROJECT_ID` is your project ID; `MODEL_ID` is the model ID of the multimodal model to use; `role` is `user` in this example (Notes); `TEXT` is the text instructions in the prompt; `RESPONSE_MIME_TYPE` is the format type of the generated candidate text (see `responseMimeType` in the `generateContent` reference); `RESPONSE_SCHEMA` is the schema the model follows (use `description` to describe the schema's purpose and its properties).
- Supported schema fields (an unsupported field is ignored and the request is still handled): `anyOf`, `enum`, `format`, `items`, `maximum`, `maxItems`, `minimum`, `minItems`, `nullable`, `properties`, `description`, `propertyOrdering`, `required`; the constraints are in Options / Props. The source list does not name `type`, but the page's own schemas set `type` (`ARRAY`, `OBJECT`, `STRING`) and the Discovery `Schema` has `type` ("Optional. Data type of the schema field.", aiplatform v1).
- Supported Gemini models: Gemini Robotics ER 2 (preview), Gemini 4 Hydrogen, Gemini 4 Carbon for cyber, Gemini 4 Carbon, Gemini 4 Argon Cyber Permissive, Gemini 4 Argon, Gemini 3.8 Flash Cyber, Gemini 3.8 Flash, Gemini 3.7 Flash, Gemini 3.6 Flash, Gemini 3.5 Flash-Lite, Gemini 3.5 Flash, Gemini 3.1 Pro (preview), Gemini 3.1 Flash-Lite, Gemini 3 Flash (preview), Gemini 2.5 Pro, Gemini 2.5 Flash-Lite, Gemini 2.5 Flash.
- Supported open models: DeepSeek-V4.1-Flash, Gemma 4 26B A4B IT, GLM 5.2, Llama 4 Maverick, Llama 4 Scout, OpenAI gpt-oss 120B; for open models follow the separate guide (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/capabilities/structured-output).
- Caution (source): `response_mime_type` set to `application/json` without a `response_schema` acts only as a strong hint and does not ensure 100% valid JSON. To ensure valid JSON, include both `response_schema` and `response_mime_type: "application/json"`; if a schema cannot be predefined, use a client-side JSON validator with a retry mechanism. Not in the source: with a schema too, run the introduction's checks and handle parse errors.
- Using structured output on tuned Gemini models can decrease model quality.
- The response schema size counts toward the input token limit. Only certain output formats are supported, such as `application/json` or `text/x.enum`.
- A complex schema can produce `InvalidArgument: 400`. Complexity comes from long property names, long array length limits, enums with many values, objects with many optional properties, or a combination. Fixes: shorten property or enum names, flatten nested arrays, reduce properties with constraints (min/max), reduce properties with complex formats such as `date-time`, reduce optional properties, reduce enum values.
- Ordering: the model produces output in the same order as the keys in the schema, but does not strictly follow the `properties` order unless `propertyOrdering` is used; listed properties are generated first, then the rest. With the Python SDK the default ordering follows the schema definition; otherwise properties are generated alphabetically with required ones first. Descriptions, schemas or examples in the prompt must use the same property ordering as the `responseSchema`.
- Put the schema in the `responseSchema` field only; do not duplicate it in the prompt (this can lower quality). Fields are optional by default; set them required to force a value. Iterate on schema `description` values first.
- The source also shows Go, Node.js, Java, PowerShell and sample responses. Note the source's Node.js nullable example uses `WindSpeed` while its sample output shows `"Wind Speed"`; the Python example is kept here.
- The REST bodies use `generation_config` (snake_case) with camelCase inside for GenerateContent, and snake_case fields for the Interactions API, as written in the source. Use the `global` host `aiplatform.googleapis.com` when the location is `global`.
- Adapted from the official docs: added `--no-buffer` for `streamGenerateContent` (`man curl` 8.7.1: "Disables the buffering of the output stream.").
- Source inconsistency: the source's `ROLE` entry says "Specifying a role is required even in singleturn use cases." and lists `USER`; `Content.role` in the Discovery document (`aiplatform.v1`, revision 20261114) says "Must be either 'user' or 'model'. If not set, the service will default to 'user'." The example sends `user`.
- `Candidate.finishReason` (Discovery document `aiplatform.v1`, revision 20261114): `STOP` is "The model reached a natural stopping point or a configured stop sequence." Because it covers stop sequences, still handle a JSON parse error.
- Source inconsistency: the footnote says `propertyOrdering` is "specifically for structured output and not part of the Agent Platform schema"; `Schema.propertyOrdering` in the Discovery document (`aiplatform.v1`, revision 20261114) says "This is not a standard field in OpenAPI specification".
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later: `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs. Measured on gcloud 593.0.0 only: `log_http=false` still logged the token.
- Adapted from the official docs: the source's curl host `LOCATION-aiplatform.googleapis.com` would be `global-aiplatform.googleapis.com` for `global`; the example uses `aiplatform.googleapis.com` there (the path keeps `locations/global`), uses the locations page's hosts for exactly `us` and `eu` (`aiplatform.us.rep.googleapis.com`, `aiplatform.eu.rep.googleapis.com`, https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations, retrieved 2026-11-24), and otherwise stops unless the value is exactly lowercase letters, `-`, lowercase letters, digits. The character sets are spelled out (no locale ranges); `[^...]` replaces `[!...]`, which interactive zsh history-expands. The request-line fence writes that host as `API_HOST`.
- Adapted from the official docs: both source commands read `-d @request.json`; the examples use `generate-content-request.json` and `interactions-request.json`, so one API's body is not sent to the other.

## Related

- [send-chat-prompts-gemini.md](./send-chat-prompts-gemini.md)
- [system-instruction-introduction.md](./system-instruction-introduction.md)
