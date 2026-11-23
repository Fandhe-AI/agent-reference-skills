---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-your-search-api
---

# Grounding with your search API

Ground Gemini in any search service you own. During a generation request Gemini calls an external API endpoint you provide with a search query; your API returns snippets that Gemini uses as the source of truth. The source says this can be combined with other grounding sources like Google Search, up to 10 in a request, but don't rely on that combination (Notes).

## Signature / Usage

Caution: Gemini sends the search API key in the request URL (`?key=`), and request logs can record it, so treat the flow on this page as illustrative. The key is also in the `generateContent` request body as `apiKeyString`. Use a dummy `EXTERNAL_API_KEY`, and don't issue or send a real key until you have confirmed that it is not recorded in API Gateway or search backend URL logs, or in any logs or traces that capture generation request bodies (Notes).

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

```bash
pip install --upgrade google-genai
```

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=global
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

Adapted (not in the official docs): the API key is read from an environment variable instead of being a string literal in code.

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
    model="gemini-2.5-flash",  # Or another supported model
    contents="What can you tell me about product Y based on my API?", # Your query
    config=GenerateContentConfig(
        tools=[tool],
    ),
)

print(response.text)
```

### REST

```text
POST https://LOCATION-aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID:generateContent
```

For `LOCATION=global`: `POST https://aiplatform.googleapis.com/v1beta1/projects/PROJECT_ID/locations/global/publishers/google/models/MODEL_ID:generateContent`.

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

The command builds this body with `jq` and pipes it to `curl`; `EXTERNAL_API_KEY` must be exported in your shell (a dummy value; see the Caution above):

Adapted (not in the official docs): added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. The access token is read into `TOKEN` first with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell. The body is built with `jq -n` (the prompt from `prompt.txt`, the key from `env.EXTERNAL_API_KEY`, not an argument; the subshell then unsets `EXTERNAL_API_KEY`, so `gcloud` and `curl` do not inherit it) and sent on standard input with `--data-binary @-`, and a `case` check picks the host from `LOCATION` (`global`: `aiplatform.googleapis.com` with `locations/global`; any other value must be exactly letters, `-`, letters, digits, such as `us-central1`; Notes).

```bash
LOCATION="LOCATION"
( set +x; set +a; unset TOKEN API_HOST BODY
LOWER=abcdefghijklmnopqrstuvwxyz DIGIT=0123456789
case "${LOCATION}" in
  global) API_HOST="aiplatform.googleapis.com" ;;
  *[^$LOWER$DIGIT-]*|-*|*-*-*|*[$DIGIT]*-*|*-[$DIGIT]*|*[$DIGIT]*[$LOWER]*) ;;
  *-*[$DIGIT]) API_HOST="${LOCATION}-aiplatform.googleapis.com" ;;
esac
[ -n "${API_HOST:-}" ] || { echo "unsupported LOCATION" >&2; exit 1; }
[ -n "${EXTERNAL_API_KEY:-}" ] || { echo "EXTERNAL_API_KEY is not set" >&2; exit 1; }
BODY=$(jq -n --rawfile prompt prompt.txt --arg endpoint "EXTERNAL_API_ENDPOINT" '{
  contents: [{role: "user", parts: [{text: ($prompt | rtrimstr("\n"))}]}],
  tools: [{retrieval: {externalApi: {api_spec: "SIMPLE_SEARCH", endpoint: $endpoint,
    apiAuth: {apiKeyConfig: {apiKeyString: (env.EXTERNAL_API_KEY // error("EXTERNAL_API_KEY is not exported"))}}}}}]}') || exit 1
unset EXTERNAL_API_KEY
TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" | curl -q --fail-with-body -X POST \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
--data-binary @- \
"https://${API_HOST}/v1beta1/projects/PROJECT_ID/locations/${LOCATION}/publishers/google/models/MODEL_ID:generateContent" )
```

### Set up an endpoint: Cloud Run functions wrapper (`main.py`)

Adapted (not in the official docs): the function returns `400` unless the body is a JSON object whose `query` is a non-blank string of at most `MAX_QUERY_CHARS` characters, an invalid `Content-Length` (`400`) or a body over `MAX_BODY_BYTES` (`413`, with or without `Content-Length`) is refused before parsing, the `405` and these refusals are streamed so an unread body is not buffered, its log line no longer prints the query, and the first snippet no longer repeats the query (Notes).

```python
import functions_framework
import json
from flask import Response, jsonify

# Set to your search backend's documented maximum query length.
MAX_QUERY_CHARS = 1000
# Placeholder: the largest request body you expect.
MAX_BODY_BYTES = 16384

def early_response(message, status):
    return Response(iter([message.encode()]), status=status)

@functions_framework.http
def custom_search_wrapper(request):
    """
    HTTP Cloud Function to provide a minimal, fixed response for Gemini grounding.
    """
    if request.method != 'POST':
        return early_response('Only POST requests are accepted', 405)

    declared_length = request.headers.get('Content-Length')
    if declared_length is not None:
        if not (declared_length.isascii() and declared_length.isdigit()):
            return early_response('Invalid Content-Length', 400)
        if len(declared_length) > 10 or int(declared_length) > MAX_BODY_BYTES:
            return early_response('Request body too large', 413)

    body = b''
    while len(body) <= MAX_BODY_BYTES:
        chunk = request.stream.read(MAX_BODY_BYTES + 1 - len(body))
        if not chunk:
            break
        body += chunk
    if len(body) > MAX_BODY_BYTES:
        return early_response('Request body too large', 413)

    try:
        request_json = json.loads(body) if request.is_json else None
    except (ValueError, RecursionError):
        request_json = None

    if (not isinstance(request_json, dict) or not isinstance(request_json.get('query'), str)
            or not request_json['query'].strip() or len(request_json['query']) > MAX_QUERY_CHARS):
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

```text
functions-framework>=3.0.0
Flask>=2.0.0
```

From the directory containing `main.py` and `requirements.txt`, with the shell variable `GATEWAY_SA_EMAIL` set to a service account that you create for the gateway backend:

Adapted (not in the official docs): each run deploys a new function, `custom-search-wrapper-` plus a random suffix (the Python entry point stays `custom_search_wrapper`), with `--no-allow-unauthenticated`; only `GATEWAY_SA_EMAIL` gets the invoker role, and the commands name `--project=YOUR_PROJECT_ID`, as the API Gateway commands do. It stops unless an unauthenticated request gets 401 or 403 and the `roles/run.invoker` holders on the project and its ancestors can be read; it then lists them, prints the URL and sets `BACKEND_URL`. Continue only if every listed principal may call the backend without the API key (Notes).

```bash
unset BACKEND_URL FUNCTION_NAME
if SUFFIX=$(openssl rand -hex 4) && [ ${#SUFFIX} -eq 8 ] && FUNCTION_NAME=custom-search-wrapper-$SUFFIX &&
  gcloud functions deploy "$FUNCTION_NAME" \
    --runtime python311 \
    --trigger-http \
    --entry-point custom_search_wrapper \
    --region YOUR_REGION \
    --no-allow-unauthenticated \
    --gen2 \
    --project=YOUR_PROJECT_ID --format=none &&
  gcloud functions add-invoker-policy-binding "$FUNCTION_NAME" \
    --region=YOUR_REGION \
    --member=serviceAccount:"${GATEWAY_SA_EMAIL}" \
    --project=YOUR_PROJECT_ID &&
  URL=$(gcloud functions describe "$FUNCTION_NAME" --region=YOUR_REGION \
    --project=YOUR_PROJECT_ID --format='value(serviceConfig.uri)') &&
  case "$URL" in https://*.run.app) ;; *) false ;; esac &&
  CODE=$(curl -q -sS --proto '=https' --max-time 20 -o /dev/null -w '%{http_code}' "$URL") &&
  case "$CODE" in 401|403) ;; *) false ;; esac &&
  gcloud projects get-ancestors-iam-policy YOUR_PROJECT_ID \
    --flatten='policy.bindings[],policy.bindings.members[]' \
    --filter='policy.bindings.role=roles/run.invoker' \
    --format='table(type,id,policy.bindings.members)'; then
  BACKEND_URL=$URL; echo "$URL"
  echo "Continue only if each listed principal may bypass the API key" >&2
else
  echo "Backend not confirmed private: ${FUNCTION_NAME:-not deployed}" >&2; false
fi
```

### Secure with API Gateway and an API key

`openapi-spec.yaml` (replace `YOUR_CLOUD_FUNCTION_TRIGGER_URL` with the URL the deploy step printed, format `https://....run.app`):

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
            properties:
              query:
                type: string
      security:
        - api_key_query: []
      responses:
        '200':
          description: Search results
          schema:
            type: array
            items:
              type: object
              properties:
                snippet:
                  type: string
                uri:
                  type: string
        '400':
          description: Invalid request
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

The principal that runs `api-configs create` needs `iam.serviceAccounts.actAs` on `GATEWAY_SA_EMAIL`: "the user creating or updating an API config or gateway requires the `iam.serviceAccounts.actAs` permission on the service account object", included in Service Account User; grant it on that service account only with `gcloud iam service-accounts add-iam-policy-binding "${GATEWAY_SA_EMAIL}" --member=user:USER_EMAIL --role=roles/iam.serviceAccountUser --project=YOUR_PROJECT_ID` (quote and role from https://docs.cloud.google.com/api-gateway/docs/configure-dev-env; `--project` added).

Adapted (not in the official docs): the API config is created with `--backend-auth-service-account=GATEWAY_SA_EMAIL`, so the gateway calls the function as that service account, and it enables the services API Gateway needs. New resources only: a failed step, an existing API or config, or a `BACKEND_URL` that is not the spec's only `address` stops it (Notes).

```bash
unset GATEWAY_READY
[ -n "${BACKEND_URL:-}" ] && [ -n "${GATEWAY_SA_EMAIL:-}" ] &&
awk -v u="$BACKEND_URL" '$1=="address:"{n++;m+=$2==u} END{exit n*m==1?0:1}' openapi-spec.yaml &&
gcloud services enable apigateway.googleapis.com servicemanagement.googleapis.com \
  servicecontrol.googleapis.com --project=YOUR_PROJECT_ID &&
gcloud api-gateway apis create custom-search-gemini-api --project=YOUR_PROJECT_ID &&
gcloud api-gateway api-configs create v1 \
  --api=custom-search-gemini-api \
  --openapi-spec=openapi-spec.yaml \
  --backend-auth-service-account="${GATEWAY_SA_EMAIL}" \
  --project=YOUR_PROJECT_ID \
  --display-name="Version 1" &&
gcloud api-gateway gateways create custom-search-gateway \
  --api=custom-search-gemini-api \
  --api-config=v1 \
  --location=YOUR_REGION \
  --project=YOUR_PROJECT_ID &&
GATEWAY_READY=1 ||
{ echo "Gateway not created" >&2; false; }
```

Enable the API Keys API and the API's managed service, then create a key restricted to that service, in the project where you create the key. This issues a real key, so skip it and keep a dummy `EXTERNAL_API_KEY` unless you have done the logging check in the Caution above:

Adapted (not in the official docs): this needs `GATEWAY_READY` from the gateway step's shell. These commands follow the API Gateway API key steps; this page gives them only as Console steps. `apikeys.googleapis.com` is enabled first because `gcloud services api-keys` calls it. The key is created with `--key-id` and `--no-user-output-enabled`, so its `keyString` is not printed, and `get-key-string` reads it into `EXTERNAL_API_KEY` (unset first, exported only on success) used above, with gcloud file and HTTP logging off (Notes).

```bash
set +x
unset EXTERNAL_API_KEY
if [ -n "${GATEWAY_READY:-}" ] && MANAGED_SERVICE=$(gcloud api-gateway apis describe custom-search-gemini-api \
    --project=YOUR_PROJECT_ID --format='value(managedService)') &&
  gcloud services enable apikeys.googleapis.com "$MANAGED_SERVICE" --project=YOUR_PROJECT_ID &&
  CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud services api-keys create \
    --key-id=custom-search-gemini-key \
    --display-name="Gemini grounding search" \
    --api-target=service="$MANAGED_SERVICE" \
    --project=YOUR_PROJECT_ID --no-user-output-enabled &&
  EXTERNAL_API_KEY=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false \
    gcloud services api-keys get-key-string custom-search-gemini-key \
    --project=YOUR_PROJECT_ID --format='value(keyString)') &&
  [ -n "$EXTERNAL_API_KEY" ]; then
  export EXTERNAL_API_KEY
else
  echo "API key setup failed" >&2; false
fi
```

The gateway hostname has the form `https://custom-search-gateway-UNIQUE_ID.nw.gateway.dev`; the full endpoint is `https://custom-search-gateway-UNIQUE_ID.nw.gateway.dev/v0/search`, and a call with the key is `.../v0/search?key=YOUR_GENERATED_API_KEY`. Read the real hostname from the gateway:

Adapted (not in the official docs): the hostname is read from the gateway's `defaultHostname` instead of assuming `nw` (Notes).

```bash
GATEWAY_HOST=$(gcloud api-gateway gateways describe custom-search-gateway \
  --location=YOUR_REGION --project=YOUR_PROJECT_ID \
  --format='value(defaultHostname)') && [ -n "$GATEWAY_HOST" ] &&
echo "https://${GATEWAY_HOST}/v0/search"
```

## Options / Props

### `externalApi` tool fields

| Name | Type | Default | Description |
|---|---|---|---|
| `api_spec` | — | — | `"SIMPLE_SEARCH"` tells Gemini to use the predefined input and output schema. |
| `endpoint` | — | — | The full URL to your API Gateway endpoint, such as `https://YOUR_GATEWAY_HOSTNAME/v0/search`. |
| `apiAuth.apiKeyConfig.apiKeyString` | — | — | The API key Gemini uses to authenticate with your API, appended as `?key=<YOUR_API_KEY>` to the endpoint URL. |

## Notes

- Search API requirements: `POST` with a JSON body `{"query": ...}`; the response is a JSON array of objects, each with `snippet` and `uri`, or an empty array when no results are found; authentication is an API key sent as a query parameter named `key`.
- Source conflict: this page says "You can combine grounding using your search API with other grounding sources like Google Search" and "up to 10 grounding sources", but the Google Search grounding page says "Multiple tools are supported only when they are all search tools" and names the RAG Engine `retrieval` tool as non-search. Neither says whether `retrieval.externalApi` counts as a search tool or shows the combination, so don't rely on sending it with `googleSearch`.
- Supported models: Gemini Robotics ER 2 (preview), Gemini Nano Banana 2.1, Gemini 4 Hydrogen, Gemini 4 Carbon for cyber, Gemini 4 Carbon, Gemini 4 Argon Cyber Permissive, Gemini 4 Argon, Gemini 3.8 Live, Gemini 3.8 Flash Cyber, Gemini 3.8 Flash, Gemini 3.7 Flash, Gemini 3.6 Flash, Gemini 3.5 Flash-Lite, Gemini 3.5 Flash, Gemini 3.1 Pro (preview), Gemini 3.1 Flash-Lite, Gemini 3.1 Flash Image, Gemini 3 Pro Image, Gemini 3 Flash (preview), Gemini 2.5 Pro, Gemini 2.5 Flash-Lite, Gemini 2.5 Flash with Gemini Live API native audio, Gemini 2.5 Flash.
- Before you begin: enable the Agent Platform API (`aiplatform.googleapis.com`) in the project; install and initialize the Google Cloud CLI to follow the endpoint setup.
- Adapted from the official docs: the source Python example has `EXTERNAL_API_KEY = "YOUR_EXTERNAL_API_KEY"` as a string literal; the key is read from the `EXTERNAL_API_KEY` environment variable instead. The same applies to the key in the REST body: do not commit a real key.
- Corrected from the official docs: the source labels the dependency file `requirements.py` but the deployment step refers to `requirements.txt`; the contents are pip requirements.
- Adapted from the official docs: the source deploys the function as `custom_search_wrapper`; here it is `custom-search-wrapper-` plus `openssl rand -hex 4`, with `--entry-point custom_search_wrapper` naming the Python function. `--gen2` / `--runtime` are current (not deprecated) flags in gcloud 593.0.0. The deploy and invoker commands get `--project=YOUR_PROJECT_ID`, which the source sets only on the API Gateway commands.
- Adapted from the official docs: in gcloud 593.0.0 `services api-keys create` prints the finished operation, including the response's `keyString`, to stderr ("Operation [...] complete. Result: ...") and returns it for display on stdout, and gcloud also writes console output to its log files; `--format` does not affect the stderr line. The example sets `--key-id` (`[a-z]([a-z0-9-]{0,61}[a-z0-9])?`, unique in the project) so the key name is known, uses `--no-user-output-enabled` (errors still print), reads the key with `get-key-string --format='value(keyString)'` into `EXTERNAL_API_KEY`, and sets `CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true` (`core/disable_file_logging`: "If True, gcloud will not store logs to a file") and `CLOUDSDK_CORE_LOG_HTTP=false` (`core/log_http`: "If True, log HTTP requests and responses to the logs.", so an inherited setting could log the key) on both commands. The commands run as the condition of `if`, so a failure prints a message and the statement returns non-zero (`false`) without `exit`, which would close an interactive shell.
- Adapted from the official docs: the source says "After deployment, the hostname (gateway URL) has the following format: `https://custom-search-gateway-UNIQUE_ID.nw.gateway.dev`"; the API Gateway `Gateway.defaultHostname` is "The default API Gateway host name of the form `{gateway_id}-{hash}.{region_code}.gateway.dev`" (`apigateway` v1), so `nw` is one region code. The example reads it with `gcloud api-gateway gateways describe --format='value(defaultHostname)'` (gcloud 593.0.0).
- Adapted from the official docs: the source REST body has `"text": "PROMPT"` in `request.json`; the example reads the prompt from `prompt.txt` with `jq -n --rawfile` (jq 1.6 or later; one final newline is dropped), so the prompt is neither shell code nor a process argument, and quotes or newlines in it cannot break the JSON.
- The source's `main.py` returns a hardcoded list; replace the logic with calls to your real search system, returning excerpts of the retrieved documents, each with that document's URI. Considerations from the source: snippet text should be concise yet informative; keep latency low because it adds to Gemini's response time; implement robust error handling because frequent errors or timeouts hurt grounded responses. Caution (not in the official docs): the gateway API key only shows that the caller holds the key, not that it is Gemini or that the end user may see the results, and the backend runs as the gateway service account; before serving private data, add caller authentication and per-user or per-document authorization.
- Adapted from the official docs: the source deploys with `--allow-unauthenticated` ("If set, makes this a public function. This will allow all callers, without checking authentication.", gcloud 593.0.0 `functions deploy`), which lets callers skip the gateway's API key check through the function's trigger URL. The examples use `--no-allow-unauthenticated`, grant only `GATEWAY_SA_EMAIL` with `gcloud functions add-invoker-policy-binding` (for 2nd gen it "adds the Cloud Run Invoker binding to the IAM policy of the specified function's underlying Cloud Run service"), and pass that account as `--backend-auth-service-account` ("Service account which will be used to sign tokens for backends with authentication configured."). In gcloud 593.0.0 `--no-allow-unauthenticated` only changes the `allUsers` binding, so an existing service keeps other invokers such as `allAuthenticatedUsers` and a disabled Cloud Run Invoker IAM check (https://docs.cloud.google.com/run/docs/securing/managing-access, fetched 2026-11-23), and `functions deploy` creates or updates with no create-only flag, so each run uses a random name (a collision is unlikely, not impossible). A rerun creates another function; delete a failed one with `gcloud functions delete "$FUNCTION_NAME" --region=YOUR_REGION --project=YOUR_PROJECT_ID`. The list shows only `roles/run.invoker`: custom roles and other roles with `run.routes.invoke`, including `roles/owner` and `roles/editor` (https://docs.cloud.google.com/iam/docs/roles-permissions/run, fetched 2026-11-23), are not covered, so it does not show that the backend is reachable only through the gateway. `--format=none` hides the URL until the anonymous request is refused; your handler must not return 401 or 403 to it.
- API key restriction (Console steps summarized): enable the API Gateway API, create an API key, restrict it to your API Gateway managed service (the commands above do this with gcloud: the API Gateway API key page says to run `gcloud services enable MANAGED_SERVICE_NAME`, the name being "listed with the `gcloud api-gateway apis describe` command", and `--api-target=service=SERVICE` restricts the key) (named after your API, such as `Custom Search API for Gemini Grounding API`); `apigateway.googleapis.com` is needed only if you manage the gateway with that key, and a separate key or service account is usually used for management. The key travels as a URL query parameter.
- The Discovery document for `aiplatform` v1 marks `apiAuth` as deprecated in favor of `authConfig` on `ExternalApi`; the source examples use `apiAuth`, copied as written. The source REST body writes `api_spec` in snake case (the Discovery field name is `apiSpec`).
- The source REST uses API version `v1beta1`; the Python example sets `api_version="v1"`.
- The source also shows PowerShell and response examples (with `"..."` placeholders); they are omitted.
- Distance line: the Gen AI SDK here targets the Agent Platform endpoint with ADC; Gemini Developer API keys are the `google-gemini-api` skill.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-your-search-api (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell. Logging settings are not from the docs. Measured on gcloud 593.0.0 only: `log_http=false` still logged the token.
- Adapted from the official docs: the source's wrapper checks only `not request_json or 'query' not in request_json`, so a non-object body or a non-string `query` reaches the string concatenation and fails with `500`; it also prints the query (`print(f"Received query: '{user_query}'. ...")`), which can put user prompt text in the logs. The example's input contract: a JSON object whose `query` is a string that is not empty after `.strip()` and has at most `MAX_QUERY_CHARS` characters, otherwise `400`; `1000` and `MAX_BODY_BYTES` (`16384`) are placeholders, not documented limits; a present `Content-Length` is checked first, then at most `MAX_BODY_BYTES + 1` bytes are read from `request.stream`, so a chunked body without `Content-Length` is limited by the bytes actually read. Werkzeug 3.1.9 returns an empty stream when there is no `Content-Length` unless the WSGI server sets `wsgi.input_terminated`; gunicorn (the Functions Framework production server) and the Werkzeug development server set it for chunked requests. Every response returned before the body is fully read (`405`, `400` for an invalid `Content-Length`, `413`) is streamed, because Functions Framework 3.10.2 reads the rest of the body with `get_data()` after any non-streamed response (`read_request`), which would buffer it. The server can therefore close the connection while the client is still sending, so a client may get a send error before it reads the status. Its first snippet is `"... The original query was: " + user_query`, which would return the query to Gemini as grounding text for a fixed URI; the snippet is fixed here.
- Adapted from the official docs: the source saves the body, with the API key in it, as `request.json` and sends it with `-d @request.json` to `https://LOCATION-aiplatform.googleapis.com/...`. The example keeps the key out of files, arguments and `set -x` output: jq reads it from the environment (`env.EXTERNAL_API_KEY`, and stops with an error if the variable is set but not exported), the JSON goes to curl on standard input, and the host is `aiplatform.googleapis.com` for `global` (the path keeps `locations/global`) or `LOCATION-aiplatform.googleapis.com` for a region, as on new-job-from-bigquery.md. Any other value stops: a region must be exactly lowercase letters, `-`, lowercase letters, digits. The character sets are spelled out (no locale ranges); `[^...]` replaces `[!...]`, which interactive zsh history-expands.
- Key in logs (not in the official docs): Gemini sends the key as the `key` query parameter, and your request to Gemini carries it in the body as `apiKeyString`, so the check in the Caution covers both. Cloud Run "Request logs record incoming requests", and a log entry's `httpRequest.requestUrl` is "the host name, the path and the query portion of the URL that was requested" (https://docs.cloud.google.com/logging/docs/reference/v2/rest/v2/LogEntry); the official docs don't say whether API Gateway passes the query on to the backend. The API Gateway monitoring and API key pages and the Cloud Run logging page (https://docs.cloud.google.com/api-gateway/docs/monitoring, https://docs.cloud.google.com/run/docs/logging) give no setting that keeps the query out of request logs; Cloud Run's pointer to Cloud Logging exclusions is about log resource usage. The REST schema's `authConfig.apiKeyConfig.httpElementLocation` lists `HTTP_IN_HEADER`, but this feature's page documents only the query form, so the examples don't use it.
- Adapted from the official docs: after checking `BACKEND_URL` against the spec, the gateway steps are chained (no step comments: interactive zsh runs `#`), and the key step needs `GATEWAY_READY`. The chain enables `apigateway.googleapis.com`, `servicemanagement.googleapis.com` and `servicecontrol.googleapis.com`, which the API Gateway setup page enables with `gcloud services enable` before creating gateway resources (https://docs.cloud.google.com/api-gateway/docs/configure-dev-env); the later `gcloud services enable apikeys.googleapis.com "$MANAGED_SERVICE"` enables the API Keys API, a prerequisite on the API Keys setup page (https://docs.cloud.google.com/api-keys/docs/get-started-api-keys), and the managed service of this API.

## Related

- [overview.md](./overview.md)
- [grounding-with-google-search.md](./grounding-with-google-search.md)
