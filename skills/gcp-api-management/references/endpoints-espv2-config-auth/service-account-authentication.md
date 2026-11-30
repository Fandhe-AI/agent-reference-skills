---
source: https://docs.cloud.google.com/endpoints/docs/openapi/service-account-authentication
---

# Authentication Between Services (Service Accounts)

Service-to-service authentication for Cloud Endpoints: the calling service signs a JWT with a service account's private key and sends it to your API, and the proxy validates the claims against your OpenAPI document before forwarding the request. The source page says "ESP"; the same OpenAPI settings are validated by ESPv2, and the `X-Endpoint-API-UserInfo` format differs between ESP and ESPv2 (see Notes).

## Signature / Usage

### Create a service account and key

The calling service uses the service account's private key to sign the JWT. One service account can represent all callers, or you can create a service account and key per calling service. The commands also assign the Service Account Token Creator role, here on the service account itself (see Notes). Optionally, `gcloud auth login`, `gcloud projects list` and `gcloud iam service-accounts list` select the account and project and show the service account email.

```bash
gcloud config set project PROJECT_ID
```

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

### OpenAPI 2.0 configuration

Add the service account as an issuer. Each security definition must have a different `x-google-issuer`.

```yaml
securityDefinitions:
    DEFINITION_NAME:
      authorizationUrl: ""
      flow: "implicit"
      type: "oauth2"
      x-google-issuer: "SA_EMAIL_ADDRESS"
      x-google-jwks_uri: "https://www.googleapis.com/robot/v1/metadata/x509/SA_EMAIL_ADDRESS"
```

Add a `security` section at the top level (whole API) or at the method level (method-level settings override API-level settings). With several definitions, list them all:

```yaml
security:
  - service-1: []
  - service-2: []
```

### OpenAPI 3.x configuration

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
        audiences:
          - 848149964201.apps.googleusercontent.com
          - 841077041629.apps.googleusercontent.com
        jwtLocations:
          - header: Authorization
            valuePrefix: "Bearer "
security:
  - SCHEME_NAME: []
```

### Make an authenticated request (Python)

The calling service creates a JWT, signs it with the private key file, and sends it in the `Authorization: Bearer` header. `audience` is one of your `x-google-audiences` values (OpenAPI 2.0) or `audiences` values (OpenAPI 3.x), otherwise `https://SERVICE_NAME`.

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

```python
def make_jwt_request(signed_jwt, url="https://your-endpoint.com"):
    """Makes an authorized request to the endpoint"""
    headers = {
        "Authorization": "Bearer {}".format(signed_jwt.decode("utf-8")),
        "content-type": "application/json",
    }
    response = requests.get(url, headers=headers)
    print(response.status_code, response.content)
    response.raise_for_status()
```

For security reasons put the token in the `Authorization: Bearer` header:

Adapted (not in the official docs): `https://` is added before `${ENDPOINTS_HOST}`.

```bash
curl --request POST \
  --header "Authorization: Bearer ${TOKEN}" \
  "https://${ENDPOINTS_HOST}/echo"
```

## Options / Props

### What the proxy verifies before forwarding

| Check | OpenAPI 2.0 field | OpenAPI 3.x field |
|---|---|---|
| JWT signature, using the public key at the URI | `x-google-jwks_uri` | `jwksUri` |
| `"iss"` (issuer) claim matches | `x-google-issuer` | `issuer` |
| `"aud"` (audience) claim contains your service name or matches a listed value | `x-google-audiences` (optional) | `audiences` (optional) |
| Token isn't expired, via `"exp"` | n/a | n/a |

### Function parameters (sample code)

| Parameter | Description |
|---|---|
| `saKeyfile` / `sa_keyfile` | Full path to the service account's private key file. |
| `saEmail` / `sa_email` | The service account's email address. |
| `audience` | One of the `x-google-audiences` values; otherwise `https://SERVICE_NAME`, where `SERVICE_NAME` is your Endpoints service name. |
| `expiryLength` / `expiry_length` | JWT expiration time, in seconds. |

## Notes

- Without `x-google-audiences` / `audiences`, ESP requires the `"aud"` claim to be `https://SERVICE_NAME`, where `SERVICE_NAME` is the service name configured in the `host` field of your OpenAPI document.
- ESP does not check Cloud Identity (IAM) permissions that you have granted on the service account.
- Service account keys are a security risk if not managed correctly. The source recommends choosing a more secure alternative to service account keys whenever possible; if you must use a key, you are responsible for the security of the private key (Best practices for managing service account keys). Key creation may be disabled for your organization. Keys acquired from an external source must be validated before use.
- Adapted from the official docs: the source grants `roles/iam.serviceAccountTokenCreator` on the whole project (`gcloud projects add-iam-policy-binding PROJECT_ID --member serviceAccount:SA_EMAIL_ADDRESS --role roles/iam.serviceAccountTokenCreator`). A project-level grant lets the principal impersonate every service account in the project; the IAM role page lists "Service Account" as the "Lowest-level resources where you can grant this role" (https://docs.cloud.google.com/iam/docs/roles-permissions/iam, retrieved 2026-11-14), so the binding is placed on the service account itself. The sample code signs the JWT locally with the private key file (`google.auth.crypt.RSASigner.from_service_account_file`), which does not use this role.
- ESP usually forwards all headers it receives, but overrides the original `Authorization` header when the backend address is specified by `x-google-backend` in the OpenAPI specification or `BackendRule` in the gRPC service configuration. ESP sends the authentication result in the `X-Endpoint-API-UserInfo` header (base64url-encoded JSON); use it instead of the original `Authorization` header. ESPv2: the JSON object is exactly the original JWT payload. ESP: different field names, with the original payload under `claims` (see the migration page).
- Service accounts for authentication between services are one of the Endpoints authentication methods: API keys (identify a project for quota, billing and monitoring; less secure; don't use alone when calls contain user data), Firebase Authentication (JWT signed by Firebase; `iss` must match `x-google-issuer`; recommended for user data from mobile and web apps), Auth0 (consumer and enterprise web and mobile apps), Google ID token (`iss` is `https://accounts.google.com`; recommended when all users have Google Accounts), service accounts (JWTs well suited for microservices), and custom authentication for any platform conforming to JWT RFC 7519. See the API key, Google ID token and custom pages of this category. (Merged from the source "Authentication methods" overview; the Firebase and Auth0 pages are outside this category.)
- Omitted: the Console click-path for creating the service account and key; the Java and Go versions of `generateJwt` / `makeJwtRequest`; the `gcloud auth login` / `gcloud projects list` / `gcloud iam service-accounts list` commands (named above); the second OpenAPI 2.0 / 3.x example with two service accounts (`service-1`, `service-2`).
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/service-account-authentication (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/authentication-method (retrieved 2026-11-30; CC BY 4.0, merged: authentication methods overview)
- Distance: service accounts, keys and IAM in general are covered by `gcp-foundation`.
- Adapted from the official docs: the request that sends the token uses `https://${ENDPOINTS_HOST}` (the Python example above also uses an `https://` URL). `ENDPOINTS_HOST` is the API host name without a scheme, so the URL is written with `https://`; with a bare host name curl uses plain HTTP and the credential would be sent unencrypted.

## Related

- [authenticating-users-google-id.md](./authenticating-users-google-id.md)
- [authenticating-users-custom.md](./authenticating-users-custom.md)
- [restricting-api-access-with-api-keys.md](./restricting-api-access-with-api-keys.md)
- [migrate-to-esp-v2.md](./migrate-to-esp-v2.md)
