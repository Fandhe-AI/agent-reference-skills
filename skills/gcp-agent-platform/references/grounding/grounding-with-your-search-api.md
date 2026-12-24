---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-your-search-api
---

# Grounding with your search API

Ground Gemini in any search service you own. During a generation request Gemini calls an external API endpoint you provide with a search query; your API returns snippets that Gemini uses as the source of truth. The source says this can be combined with other grounding sources like Google Search, up to 10 in a request, but don't rely on that combination (Notes).

## Signature / Usage

Caution: Gemini sends the search API key in the request URL (`?key=`), and request logs can record it, so treat the flow on this page as illustrative. The key is also in the `generateContent` request body as `apiKeyString`. Don't issue a production key until, with a throwaway valid key in an isolated project set up the same way, you have confirmed that a request reached the search backend and that the key is not in API Gateway or Cloud Run logs or traces, or in any that capture generation request bodies, and have deleted that key (Notes).

### Search API contract

Gemini sends `POST` requests with this body:

```json
{
  "query": "the user's search query string"
}
```

Your API returns a JSON array; each object must contain `snippet` and `uri`. Return an empty array when no results are found.

```json
[
  {
    "snippet": "A text snippet containing the answer or relevant information.",
    "uri": "A URI/URL linking to the source of the information, or a relevant identifier."
  },
  {
    "snippet": "Another piece of information.",
    "uri": "https://example.com/another-source"
  }
]
```

### Python (Google Gen AI SDK)

Requires ADC (gcp-auth.md in overview-setup-sdk).

Adapted (not in the official docs): the version is pinned (Notes).

```bash
pip install google-genai==3.6.1
```

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

Adapted (not in the official docs): the API key is read from an environment variable instead of being a string literal in code; the model is `gemini-3.8-flash`, because `gemini-2.5-flash` is past its retirement date; the example stops if the prompt was blocked, the first candidate has no `content` or a `finish_reason` other than `STOP`, or `response.text` is empty, and stops as not grounded if `grounding_metadata` is missing or has no `grounding_chunks` or `grounding_supports`; only then does it print the answer and, if present, the source URIs, for diagnosis (Notes). `api_auth` is the source's field; Discovery marks it deprecated (Notes).

```python
import os

from google import genai
from google.genai.types import (
    GenerateContentConfig,
    ExternalApi,
    Retrieval,
    Tool,
    HttpOptions,
)

client = genai.Client(http_options=HttpOptions(api_version="v1"))

# Replace with your API details
EXTERNAL_API_ENDPOINT = "YOUR_EXTERNAL_API_ENDPOINT"  # e.g., https://YOUR_GATEWAY_HOSTNAME/v0/search
EXTERNAL_API_KEY = os.environ["EXTERNAL_API_KEY"]

tool = Tool(
    retrieval=Retrieval(
        external_api=ExternalApi(
            api_spec="SIMPLE_SEARCH",
            endpoint=EXTERNAL_API_ENDPOINT,
            api_auth={
                "apiKeyConfig": {
                    "apiKeyString": EXTERNAL_API_KEY
                }
            }
        )
    )
)

response = client.models.generate_content(
    model="gemini-3.8-flash",  # Or another supported model
    contents="What can you tell me about product Y based on my API?", # Your query
    config=GenerateContentConfig(
        tools=[tool],
    ),
)

if response.prompt_feedback and response.prompt_feedback.block_reason:
    raise SystemExit(f"prompt blocked: {response.prompt_feedback.block_reason}")
candidate = response.candidates[0] if response.candidates else None
if not candidate or not candidate.content or candidate.finish_reason != "STOP":
    raise SystemExit(f"no complete answer: {candidate.finish_reason if candidate else None}")
if not response.text:
    raise SystemExit("no answer text")
metadata = candidate.grounding_metadata
if not metadata or not metadata.grounding_chunks or not metadata.grounding_supports:
    raise SystemExit("not grounded: no grounding chunks or grounding supports in the response")
print(response.text)
uris = [chunk.retrieved_context.uri for chunk in metadata.grounding_chunks if chunk.retrieved_context and chunk.retrieved_context.uri]
for uri in uris:
    print(uri)
if not uris:
    print("no source URIs in the response")
```

### REST

```text
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent
```

The host depends on `LOCATION`; the URL above is the region form:

- A region such as `us-central1`: `https://LOCATION-aiplatform.googleapis.com`
- `us` or `eu`: `https://aiplatform.us.rep.googleapis.com` or `https://aiplatform.eu.rep.googleapis.com`
- `global`: `https://aiplatform.googleapis.com` (with `locations/global` in the path)

```json
{
  "contents": [{
      "role": "user",
      "parts": [{
          "text": "PROMPT"
      }]
  }],
  "tools": [{
      "retrieval": {
        "externalApi": {
          "api_spec": "SIMPLE_SEARCH",
          "endpoint": "EXTERNAL_API_ENDPOINT",
          "apiAuth": {
            "apiKeyConfig": {
              "apiKeyString": "EXTERNAL_API_KEY"
            }
          }
        }
      }
  }]
}
```

The source sends this body with the access token as in [grounding-with-google-search.md](./grounding-with-google-search.md) (there with API version `v1`). This page shows no command for it, because the body carries the search API key: don't put the key in a command argument, a file you keep or a log (not in the official docs).

### Set up an endpoint: Cloud Run functions wrapper (`main.py`)

Adapted (not in the official docs): a request other than `POST` gets `405` with `Allow: POST` as a streamed response, so its body is not read (Notes); the function returns `400` unless the body is a JSON object whose `query` is a non-blank string of at most `MAX_QUERY_CHARS` characters, a body over `MAX_BODY_BYTES` gets a streamed `413` (Notes), its log line no longer prints the query, and the first snippet no longer repeats the query; the body is decoded as strict UTF-8 and parsed with `json.loads`, so a body that isn't UTF-8 (UTF-16 or UTF-32 included; a UTF-8 BOM is also rejected), isn't valid JSON, contains `NaN`, `Infinity` or a number that overflows to infinity (such as `1e999`), or is nested too deeply (`RecursionError`) also gets the fixed `400`, as does a `query` that isn't valid UTF-8 (a lone surrogate such as `\ud800`, which `json.loads` accepts) (Notes).

```python
import json
import math

import functions_framework
from flask import Response, jsonify
from werkzeug.exceptions import RequestEntityTooLarge

# Set to your search backend's documented maximum query length.
MAX_QUERY_CHARS = 1000
# Placeholder: the largest request body you expect.
MAX_BODY_BYTES = 16384


def reject_constant(name):
    raise ValueError(name)


def finite_float(s):
    v = float(s)
    if not math.isfinite(v):
        raise ValueError(s)
    return v


@functions_framework.http
def custom_search_wrapper(request):
    """
    HTTP Cloud Function to provide a minimal, fixed response for Gemini grounding.
    """
    request.max_content_length = MAX_BODY_BYTES + 1
    if request.method != 'POST':
        # Streamed, so that Functions Framework doesn't read the body afterwards.
        message = 'Only POST requests are accepted'
        return Response(iter([message]), 405, {'Allow': 'POST', 'Content-Length': str(len(message))})
    try:
        body = request.get_data()
    except RequestEntityTooLarge:
        body = None
    if body is None or len(body) > MAX_BODY_BYTES:
        message = 'Request body too large'
        return Response(iter([message]), 413, {'Content-Length': str(len(message))})

    try:
        request_json = (json.loads(body.decode('utf-8'), parse_constant=reject_constant,
                                   parse_float=finite_float)
                        if request.is_json else None)
    except (ValueError, RecursionError):
        request_json = None

    if (not isinstance(request_json, dict) or not isinstance(request_json.get('query'), str)
            or not request_json['query'].strip() or len(request_json['query']) > MAX_QUERY_CHARS):
        return jsonify({"error": "Invalid request. JSON body with 'query' field is required."}), 400
    try:
        request_json['query'].encode('utf-8')
    except UnicodeEncodeError:
        return jsonify({"error": "Invalid request. JSON body with 'query' field is required."}), 400

    user_query = request_json['query']
    print("Received a query. Responding with fixed data.")

    # --- FIXED RESPONSE ---
    # This is a hardcoded response. In a real scenario, you would
    # use the 'user_query' to fetch relevant data.
    fixed_results = [
        {
            "snippet": "This is a fixed snippet from your custom Search API.",
            "uri": "https://example.com/docs/fixed-test-data"
        },
        {
            "snippet": "Another piece of fixed information to demonstrate the list format.",
            "uri": "https://example.com/another-fixed-source"
        }
    ]
    # --- END OF FIXED RESPONSE ---

    return jsonify(fixed_results)
```

`requirements.txt`:

Adapted (not in the official docs): the versions are pinned (Notes).

```text
functions-framework==3.10.2
Flask==3.1.3
```

Not in the official docs: this page shows no deployment commands. The source deploys the function with `--allow-unauthenticated` ("because API Gateway handles authentication"), which lets any caller skip the gateway's API key by calling the trigger URL. Deploy it as a new function with `--no-allow-unauthenticated` instead, let only the service account that the gateway uses invoke that one service, and confirm that a request without credentials is refused before you continue.

### Secure with API Gateway and an API key

`openapi-spec.yaml` (replace `YOUR_CLOUD_FUNCTION_TRIGGER_URL` with the trigger URL, format `https://....run.app`):

Adapted (not in the official docs): `required`, `minLength`, `maxLength` (`MAX_QUERY_CHARS`) and the `413` response are added to match `main.py` and the contract above; `main.py` also refuses a blank `query` (`400`).

```yaml
swagger: '2.0'
info:
  title: Custom Search API for Gemini Grounding
  description: Wraps an internal search function, secured by API Key for Gemini.
  version: 1.0.0
schemes:
  - https
produces:
  - application/json
consumes:
  - application/json
paths:
  /v0/search: # TODO: This will be part of API endpoint URL change if necessary
    post:
      summary: Custom search endpoint for Gemini
      operationId: customSearchForGemini # TODO: Change if needed
      x-google-backend:
        address: YOUR_CLOUD_FUNCTION_TRIGGER_URL # TODO: Replace with your Cloud Function trigger URL
      parameters:
        - name: body
          in: body
          required: true
          schema:
            type: object
            required: [query]
            properties:
              query:
                type: string
                minLength: 1
                maxLength: 1000
      security:
        - api_key_query: []
      responses:
        '200':
          description: Search results
          schema:
            type: array
            items:
              type: object
              required: [snippet, uri]
              properties:
                snippet:
                  type: string
                uri:
                  type: string
        '400':
          description: Invalid request
        '413':
          description: Request body too large
        '401':
          description: Unauthorized (Missing or invalid API key)
        '500':
          description: Internal server error
securityDefinitions:
  api_key_query:
    type: apiKey
    name: key # Gemini will send its API key using this query parameter name
    in: query
```

The source then creates, with gcloud, an API, an API config from this file, and a gateway in the function's region, and in the Console an API key restricted to the gateway's managed service. With the private function above, the API config also needs `--backend-auth-service-account` (the gateway signs its calls to the backend as that service account). Those commands are not shown here; they are on the source page (without `--backend-auth-service-account`).

The source gives the gateway hostname as `https://custom-search-gateway-UNIQUE_ID.nw.gateway.dev` and the full endpoint as that plus `/v0/search`; read the real hostname from the gateway's `defaultHostname` (Notes). Gemini adds `?key=` and the key to that endpoint.

## Options / Props

### `externalApi` tool fields

| Name | Type | Default | Description |
|---|---|---|---|
| `api_spec` | string | — | `"SIMPLE_SEARCH"` tells Gemini to use the predefined input and output schema. |
| `endpoint` | string | — | The full URL to your API Gateway endpoint, such as `https://YOUR_GATEWAY_HOSTNAME/v0/search`. |
| `apiAuth.apiKeyConfig.apiKeyString` | string | — | (`apiAuth` is deprecated in Discovery, Notes) The API key Gemini uses to authenticate with your API, appended as `?key=<YOUR_API_KEY>` to the endpoint URL. |

## Notes

- Search API requirements: `POST` with a JSON body `{"query": ...}`; the response is a JSON array of objects, each with `snippet` and `uri`, or an empty array when no results are found; authentication is an API key sent as a query parameter named `key`.
- Source conflict: this page says "You can combine grounding using your search API with other grounding sources like Google Search" and "up to 10 grounding sources", but the Google Search grounding page says "Multiple tools are supported only when they are all search tools" and names the RAG Engine `retrieval` tool as non-search. Neither says whether `retrieval.externalApi` counts as a search tool or shows the combination, so don't rely on sending it with `googleSearch`.
- Supported models: Gemini Robotics ER 2 Streaming (preview), Gemini Robotics ER 2 (preview), Gemini 4 Neon for cyber, Gemini 4 Neon, Gemini Nano Banana 3, Gemini Nano Banana 2.1, Gemini 4 Hydrogen, Gemini Helium for cyber, Gemini Helium, Gemini 4 Carbon for cyber, Gemini 4 Carbon, Gemini 4 Argon Cyber Permissive, Gemini 4 Argon, Gemini 3.8 Live, Gemini 3.8 Flash Cyber, Gemini 3.8 Flash, Gemini 3.7 Flash, Gemini 3.6 Flash, Gemini 3.5 Flash-Lite, Gemini 3.5 Flash, Gemini 3.1 Pro (preview), Gemini 3.1 Flash-Lite, Gemini 3.1 Flash Image (Nano Banana 2), Gemini 3 Pro Image (Nano Banana Pro), Gemini 3 Flash (preview), Gemini 2.5 Flash with Gemini Live API native audio (list retrieved 2026-12-24).
- Corrected from the official docs: the source's supported models list also has models whose retirement date on the model versions page has passed (as of 2026-12-24; date; replacement listed there), removed here: Gemini 2.5 Pro (October 20, 2026; `gemini-3.8-flash` or `gemini-3.5-flash`), Gemini 2.5 Flash (October 20, 2026; `gemini-3.8-flash` or `gemini-3.5-flash-lite`) and Gemini 2.5 Flash-Lite (October 20, 2026; `gemini-3.8-flash`, `gemini-3.5-flash-lite` or Gemma 4). Retiring later: Gemini 3.6 Flash and Gemini 3.7 Flash on January 28, 2027 (`gemini-4-hydrogen`) and `gemini-live-2.5-flash-native-audio` on March 31, 2027 (`gemini-3.8-live`) (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions, retrieved 2026-12-24).
- Corrected from the official docs: the source's Python example uses `gemini-2.5-flash`; the example uses its replacement `gemini-3.8-flash`.
- Before you begin: enable the Agent Platform API (`aiplatform.googleapis.com`) in the project; install and initialize the Google Cloud CLI to follow the endpoint setup.
- Adapted from the official docs: the source Python example has `EXTERNAL_API_KEY = "YOUR_EXTERNAL_API_KEY"` as a string literal; the key is read from the `EXTERNAL_API_KEY` environment variable instead. The same applies to the key in the REST body: do not commit a real key.
- Corrected from the official docs: the source labels the dependency file `requirements.py` but the deployment step refers to `requirements.txt`; the contents are pip requirements. It writes `functions-framework>=3.0.0` and `Flask>=2.0.0`; the example pins the versions on PyPI on 2026-11-25.
- The source's hostname has `nw` as its region code; `defaultHostname` is "The default API Gateway host name of the form `{gateway_id}-{hash}.{region_code}.gateway.dev`." (`Gateway` in the gcloud 593.0.0 `apigateway` v1 client).
- The source's `main.py` returns a hardcoded list; replace the logic with calls to your real search system, returning excerpts of the retrieved documents, each with that document's URI. Considerations from the source: snippet text should be concise yet informative; keep latency low because it adds to Gemini's response time; implement robust error handling because frequent errors or timeouts hurt grounded responses. Caution (not in the official docs): the gateway API key only shows that the caller holds the key, not that it is Gemini or that the end user may see the results, and the gateway calls the backend as its own service account, not as the end user; before serving private data, add caller authentication and per-user or per-document authorization.
- `--allow-unauthenticated`: "If set, makes this a public function. This will allow all callers, without checking authentication." (gcloud 593.0.0 `functions deploy`). `--backend-auth-service-account`: "Service account which will be used to sign tokens for backends with authentication configured." (gcloud 593.0.0 `api-gateway api-configs create`).
- API key: get the API's `managedService` (`gcloud api-gateway apis describe`), enable that service in the key's project (`gcloud services enable`) (https://docs.cloud.google.com/api-gateway/docs/authenticate-api-keys, retrieved 2026-11-25), then restrict the key to it (the source's Console steps list it under your API's name, such as `Custom Search API for Gemini Grounding API`); `apigateway.googleapis.com` is needed only if you manage the gateway with that key, and a separate key or service account is usually used for management.
- The Discovery document for `aiplatform` v1 marks `apiAuth` as deprecated in favor of `authConfig` on `ExternalApi`; the source examples use `apiAuth`, copied as written. It also has `apiKeySecretVersion` ("The SecretManager secret version resource name storing API key.") next to `apiKeyString`; this feature's page documents only `apiKeyString`, so the examples don't use it. The source REST body writes `api_spec` in snake case (the Discovery field name is `apiSpec`).
- Adapted from the official docs: the source shows only the region host and says to exclude the location for `global`; the `us` / `eu` hosts are from https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations (retrieved 2026-11-24).
- The source REST uses API version `v1beta1`; the Python example sets `api_version="v1"`.
- The source also shows PowerShell and response examples (with `"..."` placeholders); they are omitted.
- Distance line: the Gen AI SDK here targets the Agent Platform endpoint with ADC; Gemini Developer API keys are the `google-gemini-api` skill.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-your-search-api (retrieved 2026-11-21; supported models rechecked 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's wrapper checks only `not request_json or 'query' not in request_json`, so a non-object body or a non-string `query` reaches the string concatenation and fails; it also prints the query, which can put user prompt text in the logs, and returns it in the first snippet, as grounding text for a fixed URI. `1000` and `16384` are placeholders, not documented limits. Not in the official docs: Flask 3.1.3 `request.max_content_length` makes `request.get_data()` refuse a longer `Content-Length` with `413` before reading and, without `Content-Length` (chunked), stop reading at the limit (Werkzeug 3.1.9 `LimitedStream`), so the limit is one byte higher and the length check catches both (measured with Functions Framework 3.10.2 and gunicorn 27.0.1).
- Key in logs (not in the official docs): Gemini sends the key as the `key` query parameter, and your request to Gemini carries it in the body as `apiKeyString`, so the check in the Caution covers both. Cloud Run "Request logs record incoming requests" (https://docs.cloud.google.com/run/docs/logging), and a log entry's `httpRequest.requestUrl` is "the host name, the path and the query portion of the URL that was requested" (https://docs.cloud.google.com/logging/docs/reference/v2/rest/v2/LogEntry); the official docs don't say whether API Gateway passes the query on to the backend.
- Adapted from the official docs: the source prints `response.text` directly. google-genai 3.6.1 types `prompt_feedback`, `candidates`, `content`, `finish_reason`, `grounding_metadata` and `grounding_chunks` as optional and `response.text` is `None` without text parts, so the example checks them first; `FinishReason` is a string enum. The Discovery document describes `groundingChunks` for Google Search, Vertex AI Search and Google Maps; the source's response example for this tool has `groundingChunks[].retrievedContext`.
- Adapted from the official docs: the source runs `pip install --upgrade google-genai`; the example pins 3.6.1, the version checked for this page.
- Not in the official docs: Functions Framework 3.10.2 registers `read_request` as an `after_request` hook (`functions_framework/__init__.py`), which calls `flask.request.get_data()` for every response that isn't streamed. A plain `405` would therefore read the whole body of a non-`POST` request (measured: a chunked request body that never ends was read without limit), and with `max_content_length` set, a `Content-Length` over the limit made that hook raise and the request return `500`. The `405` is therefore a streamed response; `max_content_length` is set first and bounds the `POST` path, and the `413` (including Werkzeug's `RequestEntityTooLarge`, raised for a `Content-Length` over the limit) is also a streamed response, so the hook doesn't read the body again.

## Related

- [overview.md](./overview.md)
- [grounding-with-google-search.md](./grounding-with-google-search.md)
