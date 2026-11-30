---
source: https://docs.cloud.google.com/api-gateway/docs/authenticate-api-keys
---

# Use API Keys with API Gateway

An API key is a string that identifies a Google Cloud project for quota, billing, and monitoring purposes. If you specify an API key requirement in your API config, API Gateway uses the key to look up the associated Google Cloud project and rejects requests unless the key was generated in your Google Cloud project or in other Google Cloud projects in which your API has been enabled.

## Signature / Usage

### Enable API key support for the managed service

Adapted (not in the official docs): `--project=PROJECT_ID` is added so the command runs in the same project as the other commands of this procedure.

```bash
gcloud services enable MANAGED_SERVICE_NAME --project=PROJECT_ID
```

`MANAGED_SERVICE_NAME` is the name of the managed service created when you deployed the API; it is the Managed Service property listed by `gcloud api-gateway apis describe`. For example:

Adapted (not in the official docs): `--project=my-project` is added so the command runs in the same project as the other commands of this procedure.

```bash
gcloud services enable my-api-123abc456def1.apigateway.my-project.cloud.goog --project=my-project
```

### Require an API key in the OpenAPI document (OpenAPI 2.0)

```yaml
# openapi2-functions.yaml
swagger: '2.0'
info:
  title: API_ID optional-string
  description: Sample API on API Gateway with a Google Cloud Functions backend
  version: 1.0.0
schemes:
  - https
produces:
  - application/json
paths:
  /hello:
    get:
      summary: Greet a user
      operationId: hello
      x-google-backend:
        address: https://GCP_REGION-PROJECT_ID.cloudfunctions.net/helloGET
      security:
      - api_key: []
      responses:
        '200':
          description: A successful response
          schema:
            type: string
securityDefinitions:
  # This section configures basic authentication with an API key.
  api_key:
    type: "apiKey"
    name: "key"
    in: "query"
```

### Require an API key in the OpenAPI document (OpenAPI 3.x)

Adapted (not in the official docs): `pathTranslation` changed from `APPEND_PATH_TO_ADDRESS` to `CONSTANT_ADDRESS`, because `address` is the full URL of the `helloGET` function and appending the request path would send `/hello` to `/helloGET/hello`.

```yaml
# openapi-functions.yaml
openapi: 3.0.4
info:
  title: API_ID optional-string
  description: Sample API on API Gateway with a Google Cloud Functions backend
  version: 1.0.0
# Define reusable components in x-google-api-management
x-google-api-management:
  backends:
    functions_backend:
      address: https://GATEWAY_LOCATION-PROJECT_ID.cloudfunctions.net/helloGET
      pathTranslation: CONSTANT_ADDRESS
      protocol: "http/1.1"
# Apply the backend configuration by referencing it by name. Set at the root so this applies to all operations unless overridden.
x-google-backend: functions_backend
components:
# This section configures basic authentication with an API key.
  securitySchemes:
    google_api_key:
      type: apiKey
      name: x-api-key
      in: header
security:
  - google_api_key: []
paths:
  /hello:
    get:
      summary: Greet a user
      operationId: hello
      responses:
        '200':
          description: A successful response
          content:
            application/json:
              schema:
                type: string
```

### Create the API config and update the gateway

```bash
gcloud api-gateway api-configs create NEW_CONFIG_ID \
--api=API_ID --openapi-spec=NEW_API_DEFINITION \
--project=PROJECT_ID --backend-auth-service-account=SERVICE_ACCOUNT_EMAIL
```

```bash
gcloud api-gateway gateways update GATEWAY_ID \
  --api=API_ID --api-config=NEW_CONFIG_ID \
  --location=GATEWAY_LOCATION --project=PROJECT_ID
```

For example:

```bash
gcloud api-gateway api-configs create my-config-key \
  --api=my-api --openapi-spec=openapi-functions.yaml \
  --project=my-project --backend-auth-service-account=0000000000000compute@developer.gserviceaccount.com
```

### Call the API with a key

With the OpenAPI 2.0 document (key in the `key` query parameter):

```text
https://GATEWAY_URL/hello?key=API_KEY
```

With the OpenAPI 3.x document (key in the `x-api-key` header):

Adapted (not in the official docs): the OpenAPI 3.x document above reads the key from the `x-api-key` header (`name: x-api-key`, `in: header`), so this request sends the key in that header; the source shows only the `?key=API_KEY` form.

```bash
curl -H 'x-api-key: API_KEY' https://GATEWAY_URL/hello
```

## Options / Props

| Item | OpenAPI 2.0 | OpenAPI 3.x |
|---|---|---|
| Definition section | `securityDefinitions` | `components.securitySchemes` |
| Sample definition name | `api_key` | `google_api_key` |
| Sample key location | `name: "key"`, `in: "query"` | `name: x-api-key`, `in: header` |
| `security` entry in the sample | `security:` with `- api_key: []` on the `get` operation of `/hello` | `security:` at the root with `- google_api_key: []` |
| Backend declaration in sample | `x-google-backend` with `address` on the operation | `x-google-api-management.backends.<name>` with `address`, `pathTranslation: CONSTANT_ADDRESS` (see Notes), `protocol: "http/1.1"`, referenced by `x-google-backend: functions_backend` |

| Restriction type | Meaning |
|---|---|
| API restrictions | Specify which APIs can be called using the API key. All API keys used by production applications should have API restrictions. |
| Application restrictions | Specify which websites, IP addresses, or apps can use an API key. |

## Notes

- Security: unlike credentials that use short-lived tokens or signed requests, API keys are included as part of the API request. They are susceptible to man-in-the-middle attacks and are less secure than other authentication credentials. The source says you can use API keys in addition to one of the other supported forms of authentication, but does not recommend using only API keys when API calls contain sensitive data.
- By default, API keys are unrestricted, which makes them vulnerable to unauthorized use. Add application restrictions and API restrictions whenever possible. If you use HTTP referrers (websites) as an application restriction, you must include a scheme: `https://example.com/*` is valid, `example.com/*` is not.
- Source inconsistency: the OpenAPI 3.x sample defines the key as header `x-api-key`, but the sentence after it says the `securitySchemes` section requires "an API key passed as a query parameter named `key`". The sample block is kept verbatim, and a header form of the call is added for the 3.x document.
- Source inconsistency: the OpenAPI 2.0 sample's `info.title` is `API_ID optional-string`; the restriction procedure selects the API by the API title in the API config (for example `My Example Config`).
- There may be a delay of up to 30 minutes or more between creating your API and the time it appears in the Library (Console path to enable the service).
- A restriction should take effect momentarily after you save it in the Credentials page.
- The source also shows the Console steps (create an API key, enable the managed service, add API restrictions); they are omitted here.
- The source also shows an `openapi.yaml` sample (OpenAPI 2.0 `swagger: '2.0'` and OpenAPI 3.x `openapi: 3.0.4`, each with `info.title: My Example Config` and a trailing `...`) to show where the API title for the API restriction comes from, and an example `gcloud api-gateway gateways update my-gateway --api=my-api --api-config=my-config-key --location=us-central1 --project=my-project`; they are omitted.
- Distance line: API key creation and restriction in general belong to `gcp-foundation`; the source links to Create an API key in the general authentication documentation.
- Source: https://docs.cloud.google.com/api-gateway/docs/authenticate-api-keys (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: `pathTranslation: APPEND_PATH_TO_ADDRESS` in the OpenAPI 3.x example. With `APPEND_PATH_TO_ADDRESS` "the target backend request path is computed by appending the original request path to the `address` URL", while with `CONSTANT_ADDRESS` "the target request path is constant, as defined by the `address` URL" (https://docs.cloud.google.com/api-gateway/docs/oasv2-extensions#understand_path_translation, retrieved 2026-11-30); the `address` already ends in the function name `helloGET`, as in the OpenAPI 2.0 example, whose operation-level `x-google-backend` defaults to `CONSTANT_ADDRESS`.
- Adapted from the official docs: the source passes `--project=PROJECT_ID` to `gcloud api-gateway api-configs create` and `gateways update` but not to `gcloud services enable`; `--project` applies only to the command it is given on and does not change the gcloud default project, so a command without it runs in whatever project is the default. The page adds `--project` to the `gcloud services enable` commands (`--project` is a gcloud-wide flag; checked with gcloud 593.0.0).

## Related

- [authentication-method.md](./authentication-method.md)
- [authenticate-service-account.md](./authenticate-service-account.md)
- [authenticating-users-jwt.md](./authenticating-users-jwt.md)
