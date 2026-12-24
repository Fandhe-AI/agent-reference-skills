---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output
---

# Structured output (control generated output)

Define a response schema for a Gemini model's output (valid JSON, or an enum value); the source says the output "always adheres to a specific schema" and that you can extract data "without any post-processing". The schema is passed through the API; there is no console support. Before parsing, check that the response has a candidate with `content` and that its `finishReason` is `STOP` (Notes).

## Signature / Usage

The Python examples need ADC (gcp-auth.md in overview-setup-sdk) and these environment variables:

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

### Python: JSON response schema

Caution (not in the official docs): the Python examples print `response.text` unchecked (with or without a schema); first check `prompt_feedback.block_reason`, then a candidate with `content` and `finish_reason` `STOP`; parse JSON, but match `text/x.enum` text to allowed values.

Adapted (not in the official docs): the example output has no trailing commas, so it is valid JSON (Notes).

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
#             "2 cups chocolate chips"
#         ],
#         "recipe_name": "Chocolate Chip Cookies"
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

Replace `LOCATION`, `PROJECT_ID`, `MODEL_ID` and `GENERATE_RESPONSE_METHOD` (`streamGenerateContent` or `generateContent`; Notes).

Adapted (not in the official docs): the host is written `API_HOST` (the `global`, `us`, `eu` or regional host) instead of the source's `LOCATION-aiplatform.googleapis.com` (Notes).

```text
POST https://API_HOST/v1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:GENERATE_RESPONSE_METHOD
```

Adapted (not in the official docs): `contents` and `parts` are arrays, and `type` values are uppercase (Notes).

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
      "type": "ARRAY",
      "items": {
        "type": "OBJECT",
        "properties": {
          "recipe_name": {
            "type": "STRING",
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

Caution (not in the official docs): for testing; chunks print before the final `finishReason` (for users, see process-blocked-responses.md in safety-responsible-ai); to parse, join each candidate's text parts in order, once its final `finishReason` is `STOP`.

Adapted (not in the official docs): added `--fail-with-body` (HTTP errors exit non-zero). Added `--no-buffer` and `--globoff` (Notes). The token is read with gcloud logging off (nothing is sent if that fails or is empty) and kept out of curl's arguments, trace and environment (Notes). A `case` check picks the host from `LOCATION` (`global`, `us`, `eu` or a region such as `us-central1`) and stops on other values (Notes).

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
curl -q --globoff --fail-with-body -X POST \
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

Replace `PROJECT_ID` and `MODEL_ID`, save the body as `interactions-request.json`, then:

Adapted (not in the official docs): `--fail-with-body` and the token handling are as in the GenerateContent example above.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @interactions-request.json \
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/interactions" )
```

### Classification and scoring without generated text: Decisions API (Preview)

For routing, gating, and rubric scoring, `gemini-decision-2` answers 1 to 1,000 typed questions about one shared input and returns calibrated probabilities with zero output tokens. Needs `google-genai` 3.2.0 or later. Snippet taken from https://docs.cloud.google.com/gemini/platform/models/capabilities/decisions/developer-guide:

```python
from google import genai

client = genai.Client(
    enterprise=True,
    project="PROJECT_ID",
    location="global",
    http_options={
        "headers": {
            "X-Goog-User-Project": "PROJECT_ID",
        },
    },
)
response = client.decisions.create(
    model="gemini-decision-2",
    input="Order 8821: Left earcup audio cuts out. Send a replacement.",
    questions={
        "is_hardware_defect": {
            "type": "noul",
            "instructions": (
                "Does the message report a physical hardware defect?"
            ),
        },
        "routing_queue": {
            "type": "choice",
            "instructions": "Select the support queue for this request.",
            "criteria": {
                "billing_inquiry": "Charges, invoices, or payment disputes",
                "human_escalation": "Complaints requiring a specialist",
                "replacement_shipment": "Defective hardware for replacement",
            },
        },
        "churn_risk": {
            "type": "score",
            "instructions": "Rate customer churn risk if unresolved.",
            "criteria": [
                "No frustration",
                "Mild dissatisfaction",
                "Threatens to cancel",
            ],
        },
    },
)
print(response.model_dump_json(indent=2))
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

- Adapted from the official docs: the source's example output has trailing commas.
- Adapted from the official docs: the official example passes a single object for `contents` and `parts`; the Discovery document (`aiplatform.v1`) defines both as arrays (`GenerateContentRequest.contents`, `Content.parts`).
- GenerateContent REST placeholders: `GENERATE_RESPONSE_METHOD` is `streamGenerateContent` (streamed as it's generated, to reduce perceived latency) or `generateContent` (returned after it's fully generated); `LOCATION` is the region to process the request (endpoint location; check processing per model); `PROJECT_ID` is your project ID; `MODEL_ID` is the model ID of the multimodal model to use; `role` is `user` here; `TEXT` is the text instructions in the prompt; `RESPONSE_MIME_TYPE` is the format type of the generated candidate text (see `responseMimeType` in the `generateContent` reference); `RESPONSE_SCHEMA` is the schema the model follows (use `description` to describe the schema's purpose and its properties).
- Supported schema fields (an unsupported field is ignored and the request is still handled): `anyOf`, `enum`, `format`, `items`, `maximum`, `maxItems`, `minimum`, `minItems`, `nullable`, `properties`, `description`, `propertyOrdering`, `required`; the constraints are in Options / Props. The source list does not name `type`, but the page's own schemas set `type` (`ARRAY`, `OBJECT`, `STRING`) and the Discovery `Schema` has `type` ("Optional. Data type of the schema field.", aiplatform v1).
- Supported Gemini models (list retrieved 2026-12-24): Gemini Robotics ER 2 Streaming (preview), Gemini Robotics ER 2 (preview), Gemini 4 Neon for cyber, Gemini 4 Neon, Gemini 4 Hydrogen, Gemini Helium for cyber, Gemini Helium, Gemini 4 Carbon for cyber, Gemini 4 Carbon, Gemini 4 Argon Cyber Permissive, Gemini 4 Argon, Gemini 3.8 Flash Cyber, Gemini 3.8 Flash, Gemini 3.7 Flash, Gemini 3.6 Flash, Gemini 3.5 Flash-Lite, Gemini 3.5 Flash, Gemini 3.1 Pro (preview), Gemini 3.1 Flash-Lite, Gemini 3 Flash (preview), Gemini 2.5 Pro, Gemini 2.5 Flash-Lite, Gemini 2.5 Flash.
- Supported open models: DeepSeek-V4.1-Flash, DeepSeek-V4.1-Flash-1017, Gemma 4 26B A4B IT, GLM 5.2, Llama 4 Maverick, Llama 4 Scout, OpenAI gpt-oss 120B; for open models follow the separate guide (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/maas/capabilities/structured-output).
- Caution (source): `response_mime_type` set to `application/json` without a `response_schema` acts only as a strong hint and does not ensure 100% valid JSON. To ensure valid JSON, include both `response_schema` and `response_mime_type: "application/json"`; if a schema cannot be predefined, use a client-side JSON validator with a retry mechanism.
- Using structured output on tuned Gemini models can decrease model quality.
- The response schema size counts toward the input token limit. Only certain output formats are supported, such as `application/json` or `text/x.enum`.
- A complex schema can produce `InvalidArgument: 400`. Complexity comes from long property names, long array length limits, enums with many values, objects with many optional properties, or a combination. Fixes: shorten property or enum names, flatten nested arrays, reduce properties with constraints (min/max), reduce properties with complex formats such as `date-time`, reduce optional properties, reduce enum values.
- Ordering: the model produces output in the same order as the keys in the schema, but does not strictly follow the `properties` order unless `propertyOrdering` is used; listed properties are generated first, then the rest. With the Python SDK the default ordering follows the schema definition; otherwise properties are generated alphabetically with required ones first. Descriptions, schemas or examples in the prompt must use the same property ordering as the `responseSchema`.
- Put the schema in the `responseSchema` field only; do not duplicate it in the prompt (this can lower quality). Fields are optional by default; set them required to force a value. Iterate on schema `description` values first.
- The source's Node.js nullable example uses `WindSpeed` while its sample output shows `"Wind Speed"`.
- The REST bodies use `generation_config` (snake_case) with camelCase inside for GenerateContent, and snake_case fields for the Interactions API (source).
- Adapted from the official docs: added `--no-buffer` for `streamGenerateContent` (`man curl` 8.7.1: "Disables the buffering of the output stream.").
- Source inconsistency: the source's `ROLE` entry says "Specifying a role is required even in singleturn use cases." and lists `USER`; `Content.role` in the Discovery document (`aiplatform.v1`, revision 20261114) says "Must be either 'user' or 'model'. If not set, the service will default to 'user'." The example sends `user`.
- `Candidate.finishReason` (same Discovery document): `STOP` is "The model reached a natural stopping point or a configured stop sequence."
- Source inconsistency: the footnote says `propertyOrdering` is "specifically for structured output and not part of the Agent Platform schema"; `Schema.propertyOrdering` in the Discovery document (`aiplatform.v1`, revision 20261114) says "This is not a standard field in OpenAPI specification".
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/capabilities/control-generated-output (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body` or `--globoff`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples pass `TOKEN` as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style"; `printf` is a shell builtin, `<(...)` needs bash or zsh). `--fail-with-body` needs curl 7.76.0 or later (same manual: "Added in 7.76.0."). `-q` comes first (`-q, --disable`: "If used as the first parameter on the command line, the curlrc config file is not read or used."), so a `.curlrc` `trace` line cannot log the headers. The subshell starts with `set +x` (no token tracing), `set +a` (an inherited `set -a` would export `TOKEN` to `curl`) and `unset` (drops an inherited `export TOKEN`). On gcloud 593.0.0, `log_http=false` still logged the token.
- Adapted from the official docs: the source's curl host `LOCATION-aiplatform.googleapis.com` would be `global-aiplatform.googleapis.com` for `global`; the example uses `aiplatform.googleapis.com` there, uses the locations page's hosts for exactly `us` and `eu` (https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations, retrieved 2026-11-24), and otherwise stops unless the value is exactly lowercase letters, `-`, lowercase letters, digits. The character sets are spelled out (no locale ranges); `[^...]` replaces `[!...]`, which interactive zsh history-expands.
- Adapted from the official docs: both source commands read `-d @request.json`; the examples use `generate-content-request.json` and `interactions-request.json`, so one API's body is not sent to the other.
- Adapted from the official docs: the source's REST `responseSchema` uses lowercase types (`array`, `object`, `string`); its Python samples and the Discovery `Schema.type` enum (`aiplatform.v1`) are uppercase, which the REST example here sends.
- Decisions API question types: `noul` (yes or no; returns the probability of yes), `choice` (2 to 255 options), and `score` (2 to 255 ordered levels). `gemini-decision-2` works only on the `decisions` endpoint (`v1` and `v1beta1`; `global`, `us`, `eu`), and only input tokens are billed.
- Decisions API data handling (Preview): no data residency commitment on any endpoint. Customer prompts aren't logged, but tokens derived from image and audio inputs are cached in memory for up to 24 hours, and `disableCache` doesn't turn this off. On the `eu` and `global` endpoints, processed copies of image, audio, video and PDF inputs from before December 16, 2026 can also be cached on disk for up to 28 days. For zero data retention, don't use it with multimodal inputs. Callers need `aiplatform.endpoints.predict`, plus `storage.objects.get` for `gs://` inputs. With user credentials and the `X-Goog-User-Project` header, they also need `serviceusage.services.use`; omit the header with a service account unless you intentionally bill quota to a different project.
- Source: https://docs.cloud.google.com/gemini/platform/models/capabilities/decisions and https://docs.cloud.google.com/gemini/platform/models/capabilities/decisions/developer-guide (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0; Decisions API)

## Related

- [send-chat-prompts-gemini.md](./send-chat-prompts-gemini.md)
- [system-instruction-introduction.md](./system-instruction-introduction.md)
