---
source: https://docs.cloud.google.com/api-gateway/docs/authenticate-service-account
---

# Authentication between services (service accounts) in API Gateway

A calling service uses a service account's private key to sign a JSON Web Token (JWT) and sends the signed JWT in the request to your API. API Gateway validates that the claims in the JWT match the configuration in your API config before forwarding the request. API Gateway doesn't check for Cloud Identity permissions that you have granted on the service account.

## Signature / Usage

Steps: create a service account and key for the calling service; add authentication support in the API config; add code to the calling service that creates and signs a JWT with the service account's private key and sends it in a request to the API.

### Create a service account with a key (gcloud)

```bash
gcloud iam service-accounts create SA_NAME \
  --display-name "SA_DISPLAY_NAME"
```

Adapted (not in the official docs): the Service Account Token Creator role is granted on the service account itself instead of on the whole project, so the binding does not let the principal impersonate every service account in the project.

```bash
gcloud iam service-accounts add-iam-policy-binding SA_EMAIL_ADDRESS \
  --member serviceAccount:SA_EMAIL_ADDRESS \
  --role roles/iam.serviceAccountTokenCreator
```

```bash
gcloud iam service-accounts keys create FILE_NAME.json \
  --iam-account SA_EMAIL_ADDRESS
```

### Add the service account as an issuer (OpenAPI 2.0)

```yaml
securityDefinitions:
    DEFINITION_NAME:
      authorizationUrl: ""
      flow: "implicit"
      type: "oauth2"
      x-google-issuer: "SA_EMAIL_ADDRESS"
      x-google-jwks_uri: "https://www.googleapis.com/robot/v1/metadata/x509/SA_EMAIL_ADDRESS"
```

Multiple calling services, one definition each (each definition must have a different `x-google-issuer`):

```yaml
securityDefinitions:
    service-1:
      authorizationUrl: ""
      flow: "implicit"
      type: "oauth2"
      x-google-issuer: "service-1@example-project-12345.iam.gserviceaccount.com"
      x-google-jwks_uri: "https://www.googleapis.com/robot/v1/metadata/x509/service-1@example-project-12345.iam.gserviceaccount.com"
    service-2:
      authorizationUrl: ""
      flow: "implicit"
      type: "oauth2"
      x-google-issuer: "service-2@example-project-12345.iam.gserviceaccount.com"
      x-google-jwks_uri: "https://www.googleapis.com/robot/v1/metadata/x509/service-2@example-project-12345.iam.gserviceaccount.com"
```

```yaml
security:
  - DEFINITION_NAME: []
```

### Add the service account as an issuer (OpenAPI 3.x)

```yaml
components:
  securitySchemes:
    SCHEME_NAME:
      type: oauth2
      flows:
       implicit:
         authorizationUrl: ""
         scopes: {}
      x-google-auth:
        issuer: SA_EMAIL_ADDRESS
        jwksUri: https://www.googleapis.com/robot/v1/metadata/x509/SA_EMAIL_ADDRESS
security:
  - SCHEME_NAME: []
```

Several calling services: define one scheme per service account (each with a different `issuer`) and list them all under `security`:

```yaml
security:
  - service-1: []
  - service-2: []
```

### Create the signed JWT (Python) and send it

```python
def generate_jwt(
    sa_keyfile,
    sa_email="account@project-id.iam.gserviceaccount.com",
    audience="your-service-name",
    expiry_length=3600,
):
    """Generates a signed JSON Web Token using a Google API Service Account."""

    now = int(time.time())

    # build payload
    payload = {
        "iat": now,
        # expires after 'expiry_length' seconds.
        "exp": now + expiry_length,
        # iss must match 'issuer' in the security configuration in your
        # swagger spec (e.g. service account email). It can be any string.
        "iss": sa_email,
        # aud must be either your Endpoints service name, or match the value
        # specified as the 'x-google-audience' in the OpenAPI document.
        "aud": audience,
        # sub and email should match the service account's email address
        "sub": sa_email,
        "email": sa_email,
    }

    # sign with keyfile
    signer = google.auth.crypt.RSASigner.from_service_account_file(sa_keyfile)
    jwt = google.auth.jwt.encode(signer, payload)

    return jwt
```

```bash
curl --request POST \
  --header "Authorization: Bearer TOKEN" \
  "GATEWAY_URL/hello"
```

## Options / Props

### Configuration field names by OpenAPI version

| Purpose | OpenAPI 2.0 | OpenAPI 3.x |
|---|---|---|
| Definition section | `securityDefinitions` | `components.securitySchemes` |
| Issuer | `x-google-issuer` | `x-google-auth.issuer` |
| Public key URI | `x-google-jwks_uri` | `x-google-auth.jwksUri` |
| Allowed audiences (optional) | `x-google-audiences` | `x-google-auth.audiences` (the source says "add `audiences` to the `securitySchemes` section") |
| Default audience when none is set | `https://SERVICE_NAME`, where `SERVICE_NAME` is configured in the `host` field of the OpenAPI document | `https://SERVICE_NAME`, where `SERVICE_NAME` is configured in the `servers.url` field of the OpenAPI document |
| Flow / type | `flow: "implicit"`, `type: "oauth2"`, `authorizationUrl: ""` | `type: oauth2`, `flows.implicit.authorizationUrl: ""`, `scopes: {}` |

### What API Gateway verifies before forwarding

| Check | OpenAPI 2.0 field | OpenAPI 3.x field |
|---|---|---|
| Signature of the JWT, using the public key at the URI | `x-google-jwks_uri` | `jwksUri` |
| `"iss"` (issuer) claim matches | `x-google-issuer` | `issuer` |
| `"aud"` (audience) claim contains your API Gateway service name or matches one of the configured values | `x-google-audiences` | `audiences` |
| Token is not expired, using the `"exp"` claim | n/a | n/a |

### Parameters of the sample `generate_jwt` function

| Name | Description |
|---|---|
| `sa_keyfile` | The full path to the service account's private key file. |
| `sa_email` | The service account's email address. |
| `audience` | If you added `x-google-audiences` to your API config, one of the values you specified. Otherwise `https://SERVICE_NAME`, where `SERVICE_NAME` is your API Gateway service name. |
| `expiry_length` | The JWT expiration time, in seconds. |

## Notes

- Security rules in the source: add a `security` section at the top level of the file to apply to the entire API, or at the method level for a specific method; method-level settings override API-level settings. You can define multiple definitions, but each must have a different issuer.
- Service account keys are a security risk if not managed correctly. The source says to choose a more secure alternative to service account keys whenever possible; if you must use a key you are responsible for its security (Best practices for managing service account keys). Service account key creation might be disabled for your organization (secure-by-default organization resources). A key acquired from an external source must be validated before use.
- Adapted from the official docs: the source grants `roles/iam.serviceAccountTokenCreator` on the whole project (`gcloud projects add-iam-policy-binding PROJECT_ID --member serviceAccount:SA_EMAIL_ADDRESS --role roles/iam.serviceAccountTokenCreator`). A project-level grant lets the principal impersonate every service account in the project; the IAM role page lists "Service Account" as the "Lowest-level resources where you can grant this role" (https://docs.cloud.google.com/iam/docs/roles-permissions/iam, retrieved 2026-11-14), so the binding is placed on the service account itself. The sample code signs the JWT locally with the private key file (`google.auth.crypt.RSASigner.from_service_account_file`), which does not use this role.
- Source inconsistency: the sample `generate_jwt` comments say `x-google-audience` (singular); the configuration field is `x-google-audiences`.
- Authorization header: API Gateway usually forwards all headers, but it overrides the original `Authorization` header when the backend address is specified by `x-google-backend` in the API config. API Gateway sends the authentication result in `X-Apigateway-Api-Userinfo` to the backend API (`base64url` encoded, contains the JWT payload); the source recommends using it instead of the original `Authorization` header.
- The source recommends putting the token in the `Authorization: Bearer` header. Its curl sample is tagged `yaml` in the source; it is shown as `bash` here.
- The source also shows the Console steps for creating the service account and key, the gcloud steps `gcloud auth login`, `gcloud projects list`, `gcloud config set project PROJECT_ID` and `gcloud iam service-accounts list`, the OpenAPI 3.x multi-service example (a second scheme with `jwtLocations` of `header: Authorization` and `valuePrefix: "Bearer "`), and the Python `make_jwt_request(signed_jwt, url="https://your-endpoint.com")` function (sends `Authorization: Bearer` plus `content-type: application/json` with `requests.get`), and the Java and Go versions of `generateJwt` / `makeJwtRequest`; they are omitted. Other languages: see jwt.io for libraries.
- The sample Python code uses `time`, `google.auth.crypt`, `google.auth.jwt` and `requests`; the source does not show the imports.
- Prerequisites in the source: a Google Cloud project, an OpenAPI document describing your API, and an API config.
- Distance line: service accounts, keys and the Token Creator role are covered in general by `gcp-foundation`.
- Source: https://docs.cloud.google.com/api-gateway/docs/authenticate-service-account (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [authentication-method.md](./authentication-method.md)
- [authenticating-users-jwt.md](./authenticating-users-jwt.md)
- [authenticate-api-keys.md](./authenticate-api-keys.md)
