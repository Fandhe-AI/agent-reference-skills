---
source: https://docs.cloud.google.com/vision/product-search/docs/auth
---

# Authenticating to the Vision API

A service account is the preferred way to authenticate to the Vision API, either as a bearer token for direct HTTP calls or through Application Default Credentials (ADC) for client libraries. An API key is also supported.

## Signature / Usage

### Bearer tokens (service account)

Create a service account (select JSON as the key type; the key is downloaded to your browser's default location), then install the gcloud CLI. Authenticate to the service account, replacing `KEY_FILE` with the path to the key file:

```bash
gcloud auth activate-service-account --key-file KEY_FILE
```

Obtain an authorization token using the service account (the command returns an access token value):

```bash
gcloud auth print-access-token
```

When calling the API, pass the token in an `Authorization` header:

Adapted (not in the official docs): the source's command takes the token from `gcloud auth application-default print-access-token` (Application Default Credentials), which `gcloud auth activate-service-account` does not set up; it is changed to `gcloud auth print-access-token`, the token of the service account activated above.

```bash
curl -s -H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json" \
"https://vision.googleapis.com/v1/images:annotate" -d @request.json
```

### Application default credentials

Client libraries use ADC, which looks for credentials in the `GOOGLE_APPLICATION_CREDENTIALS` environment variable. Unless you want ADC to use other credentials (for example, user credentials), the source recommends pointing it at your service account key file. Replace `PATH_TO_KEY_FILE` with the path to your JSON service account file; `GOOGLE_APPLICATION_CREDENTIALS` is written out as-is (it is not a placeholder):

```bash
export GOOGLE_APPLICATION_CREDENTIALS=PATH_TO_KEY_FILE
```

### API key

Create an API key for your Google Cloud console project and pass it as the value of a `key` parameter in any Vision API request:

```text
POST https://vision.googleapis.com/v1/images:annotate?key=YOUR_API_KEY
```

## Notes

- Corrected from the official docs: step 4's example is written `curl -s -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \`, although steps 2 and 3 activate the service account with `gcloud auth activate-service-account` and obtain the token with `gcloud auth print-access-token`. The gcloud CLI 593.0.0 help says `activate-service-account` imports these credentials from a key file "and activate them for use in `gcloud`", and that `gcloud auth application-default print-access-token` prints a token for the current Application Default Credential, which "can be specified either by using `gcloud auth application-default login`, `gcloud auth login --cred-file=/path/to/cred/file --update-adc`, or by setting the `GOOGLE_APPLICATION_CREDENTIALS` environment variable". The source's command therefore fails when ADC is not set up, and runs as a different identity when ADC holds other credentials; the example uses `gcloud auth print-access-token` ("If not specified, the current active account will be used.") instead.
- An API key in a URL query is shown only as the source writes it; restrict the key and read the source's link "Best practices for securely using API keys" (https://support.google.com/cloud/answer/6310037) to prevent unauthorized use.
- General IAM, service accounts and ADC are covered by the `gcp-foundation` skill.
- Source: https://docs.cloud.google.com/vision/product-search/docs/auth (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [csv-format.md](./csv-format.md)
- [searching.md](./searching.md)
