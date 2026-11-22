---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-create
---

# Create a context cache

Create a context cache before using it. The cache holds a large amount of data (text, audio, video or any MIME type supported by Gemini multimodal models) reusable across requests, and is stored in the region where you make the create request. Content is given as a blob, text, or a Cloud Storage file URI.

## Signature / Usage

### Python (Google Gen AI SDK)

```bash
# Replace the `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` values
# with appropriate values for your project.
export GOOGLE_CLOUD_PROJECT=GOOGLE_CLOUD_PROJECT
export GOOGLE_CLOUD_LOCATION=us-central1
export GOOGLE_GENAI_USE_ENTERPRISE=True
```

Adapted (not in the official docs): The commented `kms_key_name` line ends with a comma, so un-commenting it does not cause a `SyntaxError` before `display_name` (Notes).

```python
from google import genai
from google.genai.types import Content, CreateCachedContentConfig, HttpOptions, Part

client = genai.Client(http_options=HttpOptions(api_version="v1"))

system_instruction = """
You are an expert researcher. You always stick to the facts in the sources provided, and never make up new facts.
Now look at these research papers, and answer the following questions.
"""

contents = [
    Content(
        role="user",
        parts=[
            Part.from_uri(
                file_uri="gs://cloud-samples-data/generative-ai/pdf/2312.11805v3.pdf",
                mime_type="application/pdf",
            ),
            Part.from_uri(
                file_uri="gs://cloud-samples-data/generative-ai/pdf/2403.05530.pdf",
                mime_type="application/pdf",
            ),
        ],
    )
]

content_cache = client.caches.create(
    model="gemini-3.5-flash",
    config=CreateCachedContentConfig(
        contents=contents,
        system_instruction=system_instruction,
        # (Optional) For enhanced security, the content cache can be encrypted using a Cloud KMS key
        # kms_key_name = "projects/.../locations/.../keyRings/.../cryptoKeys/...",
        display_name="example-cache",
        ttl="86400s",
    ),
)

print(content_cache.name)
print(content_cache.usage_metadata)
```

### REST

Request URL and body: `POST` to the `cachedContents` collection of the project and location (`projects/PROJECT_ID/locations/LOCATION/cachedContents`); the model goes in the body's `model` field:

Host and path (not in the official docs): `LOCATION` appears both as the host's region prefix (`LOCATION-aiplatform.googleapis.com`) and in the path (`locations/LOCATION`). For `global`, drop the host prefix and keep `locations/global` in the path; the locations page says "When using the global endpoint, use `https://aiplatform.googleapis.com/v1/projects/${GOOGLE_CLOUD_PROJECT}/locations/global/publishers/google/models/${MODEL_ID}:generateContent` instead of a service endpoint prepended with `https://${GOOGLE_CLOUD_LOCATION}-aiplatform.googleapis.com`." (https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/locations). This applies to the non-CMEK `cachedContents` URL; the CMEK example needs a regional endpoint (see that section).

```text
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/cachedContents
```

```json
{
  "model": "projects/PROJECT_ID/locations/LOCATION/publishers/google/models/MODEL_ID",
  "displayName": "CACHE_DISPLAY_NAME",
  "contents": [{
    "role": "user",
      "parts": [{
        "fileData": {
          "mimeType": "MIME_TYPE",
          "fileUri": "CONTENT_TO_CACHE_URI"
        }
      }]
  },
  {
    "role": "model",
      "parts": [{
        "text": "This is sample text to demonstrate explicit caching."
      }]
  }]
}
```

Save the body as `request.json`, then:

Adapted (not in the official docs): added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero instead of looking like success. The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
     -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/cachedContents" )
```

Response:

```json
{
  "name": "projects/PROJECT_NUMBER/locations/us-central1/cachedContents/CACHE_ID",
  "model": "projects/PROJECT_ID/locations/us-central1/publishers/google/models/gemini-3.5-flash",
  "createTime": "2024-06-04T01:11:50.808236Z",
  "updateTime": "2024-06-04T01:11:50.808236Z",
  "expireTime": "2024-06-04T02:11:50.794542Z"
}
```

### Create a context cache with CMEK

Use a regional `LOCATION` here: "CMEK isn't supported when using the global endpoint." Use a Cloud KMS key in that same region (not in the official docs for caches; the Agent Platform CMEK page says "When you create your key ring, specify a region that supports Agent Platform operations as the key ring's location." and "You must not specify a dual-regional, multi-regional, or global location for your key ring.", https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/cmek).

Create a CMEK and make sure the Agent Platform per-product, per-project service account (P4SA) has the Cloud Key Management Service CryptoKey Encrypter/Decrypter permissions on the key (the Cloud KMS CryptoKey Encrypter/Decrypter role is `roles/cloudkms.cryptoKeyEncrypterDecrypter`). After that you can create the cache and call `List`, `Update`, `Delete`, `Get` on `CachedContent` without repeatedly specifying a Cloud KMS key.

Adapted (not in the official docs): the source body uses `CONTENT_TO_CACHE_URI` while its replacement list defines `CACHED_CONTENT_URI`; the placeholder is made consistent.

```json
{
  "model": "projects/PROJECT_ID/locations/LOCATION/publishers/google/models/gemini-3.5-flash",
  "displayName": "CACHE_DISPLAY_NAME",
  "contents": [{
    "role": "user",
      "parts": [{
        "fileData": {
          "mimeType": "MIME_TYPE",
          "fileUri": "CACHED_CONTENT_URI"
        }
      }]}],
    "encryptionSpec": {
      "kmsKeyName": "KMS_KEY_NAME"
    }
}
```

## Notes

- REST replacements: `PROJECT_ID` (your project ID); `LOCATION` (the region to process the request and where the cached content is stored); `MODEL_ID` (the model to use for caching); `CACHE_DISPLAY_NAME` (a display name to identify each context cache); `MIME_TYPE` (the MIME type of the content to cache); `CONTENT_TO_CACHE_URI` (the Cloud Storage URI of the content to cache; the CMEK replacement list calls it `CACHED_CONTENT_URI`); `KMS_KEY_NAME` (the Cloud KMS key name, CMEK request only).
- If the content to cache is greater than 10 MB, specify it with the URI of a file in a Cloud Storage bucket.
- Default expiration is 60 minutes after creation; set `ttl` or `expire_time` to change it. After expiry the cache is no longer available and must be recreated.
- Location support: the global endpoint is supported. CMEK isn't supported when using the global endpoint.
- Context caching supports CMEKs and Access Transparency.
- Corrected from the official docs: the CMEK REST body used `"fileUri": "CONTENT_TO_CACHE_URI"` although the replacement list names `CACHED_CONTENT_URI`.
- The source also shows PowerShell, Go, Java and Node.js samples, a CMEK Python / Go sample, and "Example curl command" blocks (omitted because their JSON bodies sit inside single quotes, so `${...}` variables are not expanded, and the CMEK variant uses mismatched placeholders `{PROJECT_ID}}` and snake_case keys).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/context-cache/context-cache-create (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell.
- Adapted from the official docs: the source's commented `# kms_key_name = "projects/.../locations/.../keyRings/.../cryptoKeys/..."` line has no trailing comma; it is added so the argument can be un-commented as is.
- Corrected from the official docs: the source says to "send a POST request to the publisher model endpoint", but its URL is `https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/cachedContents`. In the Discovery document (`aiplatform.v1`), `cachedContents.create` is `POST v1/{+parent}/cachedContents` with `parent` "The parent resource where the cached content will be created", and `CachedContent.model` is "The name of the `Model` to use for cached content" ("in form of projects/{PROJECT}/locations/{LOCATION}/publishers/google/models/{MODEL}").

## Related

- [context-cache-overview.md](./context-cache-overview.md)
- [context-cache-use.md](./context-cache-use.md)
