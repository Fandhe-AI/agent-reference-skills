---
source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/cmek
---

# Customer-Managed Encryption Keys (CMEK)

By default CX Insights encrypts customer content at rest with Google default encryption. With CMEK you control the Cloud KMS keys that protect Insights data (protection level, location, rotation schedule, usage and access permissions, audit logs, key lifecycle). All Insights at-rest data in a supported location can be protected with CMEKs.

## Signature / Usage

### Prerequisites

1. Create an Insights service account for your project:

```bash
gcloud beta services identity create --service=contactcenterinsights.googleapis.com --project=PROJECT_ID
```

Not in the official docs: the CMEK page does not state when the `gcp-sa-ccai-cmek` agent in step 2 is created, or that the command above creates it. If the grant fails because the member does not exist, stop and resolve that before enabling CMEK, and do not treat the setup as partly done.

2. Grant the Cloud KMS CryptoKey Encrypter/Decrypter role (`roles/cloudkms.cryptoKeyEncrypterDecrypter`) on your key to both of these service agents (replace `PROJECT_NUMBER` with your project number):
   - CCAI CMEK service agent (validates keys and provisions CMEK databases): `service-PROJECT_NUMBER@gcp-sa-ccai-cmek.iam.gserviceaccount.com`
   - CX Insights service agent (encrypts and decrypts conversations and analysis data at runtime): `service-PROJECT_NUMBER@gcp-sa-contactcenterinsights.iam.gserviceaccount.com`

### Configure a key for an Insights location

Variables: `PROJECT_ID`, `LOCATION_ID` (the location where you enable CMEK), `KMS_KEY_NAME` (the KMS key used to encrypt or decrypt Insights data in that location; the location in the key name `projects/<project_id>/locations/<location_id>/keyRings/<key_ring>/cryptoKeys/<key_name>` must match the selected location, and access must be granted in prerequisite step 2). Use the InitializeEncryptionSpec API:

Not in the official docs: the `contactcenterinsights.googleapis.com` host serves the resource location `us-central1` (regionalization page: "For historical reasons, Customer Experience Insights uses the resource location ID `us-central1` for the global endpoint, instead of `global` which is used by newer APIs."). For another region, change both the host to `LOCATION_ID-contactcenterinsights.googleapis.com` and the `LOCATION_ID` in the path ("You need to change both the host of the URL and the resource location to use the regional instance."); see [regionalization.md](./regionalization.md). CMEK is not available on the global host (the source: "CMEK is available in all Insights locations except `global`."), so the REST examples on this page use the regional host `LOCATION_ID-contactcenterinsights.googleapis.com`.

Adapted (not in the official docs): the request body used unquoted keys (`{ encryption_spec: { kms_key: "KMS_KEY_NAME" } }`), which is not valid JSON; the keys are now quoted and written in the camelCase form of the `contactcenterinsights.v1` Discovery document (`InitializeEncryptionSpecRequest.encryptionSpec`, `EncryptionSpec.kmsKey`). The host is the regional `LOCATION_ID-contactcenterinsights.googleapis.com`, with the same `LOCATION_ID` as in the path, because CMEK is not available on the global host (see above). Also, the access token is read into `TOKEN` with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. Success needs curl exit 0, a 2xx status and a non-empty operation `name` in the response (needs `jq`, checked first); otherwise it prints the status and exits non-zero. Curl exit 5, 6 or 7 reports not sent; any other curl failure or 5xx (not 3xx/4xx), possibly accepted. `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers.

```bash
( set +x; set +a; command -v jq >/dev/null || { echo "jq is required; nothing sent" >&2; exit 1; }
unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || { echo "no access token; nothing sent" >&2; exit 1; }
R=$(curl -q --fail-with-body -sS -w '\n%{http_code}' -X POST \
    -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
    -H "Content-Type: application/json; charset=utf-8" \
    -d '{ "encryptionSpec": { "kmsKey": "KMS_KEY_NAME" } }' \
    "https://LOCATION_ID-contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/encryptionSpec:initialize") && rc=0 || rc=$?
S=${R##*$'\n'}; R=${R%$'\n'*}; printf '%s\n' "$R"
case "$rc:$S" in 0:2??) printf '%s' "$R" | jq -es 'length == 1 and (.[0].name | strings | length > 0)' >/dev/null 2>&1 ;; *) false ;; esac || { echo "no operation returned (HTTP $S)" >&2; case "$rc:$S" in [567]:*) echo "request not sent (curl exit $rc)" >&2 ;; *:[34]??) ;; *) echo "may have been accepted; check before retrying (a retry can duplicate work)" >&2 ;; esac; exit 1; } )
```

Response:

```json
{
  "name": "projects/PROJECT_ID/locations/LOCATION_ID/operations/OPERATION_ID"
}
```

Check the long-running operation result with the GetOperation API.

Adapted (not in the official docs): removed the space after the line-continuation backslash, which broke the `curl` command line. The host is the regional `LOCATION_ID-contactcenterinsights.googleapis.com`, with the same `LOCATION_ID` as in the path, because CMEK is not available on the global host (see above). Also, the access token is read into `TOKEN` with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. The body prints only on curl exit 0 and a 2xx (curl exits 0 on a 3xx). `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || exit 1
R=$(curl -q --fail-with-body -sS -w '\n%{http_code}' -X GET \
    -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
    "https://LOCATION_ID-contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/operations/OPERATION_ID") && rc=0 || rc=$?
S=${R##*$'\n'}; R=${R%$'\n'*}
case "$rc:$S" in 0:2??) printf '%s\n' "$R" ;; *) printf '%s\nrequest failed (HTTP %s)\n' "$R" "$S" >&2; exit 1 ;; esac )
```

Proceed only when `GetOperation` returns `"done": true` with no `error`, and the `GetEncryptionSpec` request below returns the intended key in `kmsKey`. The `contactcenterinsights.v1` Discovery document says of `done`: "If the value is `false`, it means the operation is still in progress. If `true`, the operation is completed, and either `error` or `response` is available." Not in the official docs: treat a response without `done`, like the one above, as still running and send the `GetOperation` request again (the official docs give no polling interval). Do not create Insights data until both checks pass; if the operation ends with `error` or `kmsKey` is not the intended key, stop and resolve that first.

### Check CMEK settings

Use the GetEncryptionSpec API to check the key configured for a location:

Adapted (not in the official docs): The host is the regional `LOCATION_ID-contactcenterinsights.googleapis.com`, with the same `LOCATION_ID` as in the path, because CMEK is not available on the global host (see above). The access token is read into `TOKEN` with gcloud logging off (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; the command runs in a subshell that starts with `set +x`, so a shell trace (`set -x`) does not print the token and `TOKEN` does not stay in your shell. `set +a; unset TOKEN;` comes next, so the new token is not exported to curl's environment even if the calling shell has `allexport` (`set -a`) on or has already exported `TOKEN`. The body prints only on curl exit 0 and a 2xx (curl exits 0 on a 3xx). `-q` (the first argument) makes curl skip `.curlrc`, so a `trace` or `trace-ascii` set there cannot record the credential headers.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true CLOUDSDK_CORE_LOG_HTTP=false gcloud auth print-access-token) && [ -n "$TOKEN" ] || exit 1
R=$(curl -q --fail-with-body -sS -w '\n%{http_code}' -X GET \
    -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
    "https://LOCATION_ID-contactcenterinsights.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION_ID/encryptionSpec") && rc=0 || rc=$?
S=${R##*$'\n'}; R=${R%$'\n'*}
case "$rc:$S" in 0:2??) printf '%s\n' "$R" ;; *) printf '%s\nrequest failed (HTTP %s)\n' "$R" "$S" >&2; exit 1 ;; esac )
```

### Revoke keys

The source warns: "If you have revoked the key for more than 30 days, the Insights data encrypted by that key will be lost." A key version can also protect other resources, including a BigQuery table from the [export page](./export.md), so disabling it affects all of them; identify every dependent first. To revoke through IAM, remove the role from both service agents. A role granted directly on the key can be removed for that key only, but access continues if either service agent also inherits the role. Removing an inherited grant at the key ring or project affects every key under it for that service agent, so first list those keys and their dependents, including other Insights locations. The source says: "To revoke CX Insights access to the key, you can disable the KMS key version or revoke the Cloud KMS CryptoKey Encrypter/Decrypter role (`roles/cloudkms.cryptoKeyEncrypterDecrypter`) from both service agents on the KMS key."

## Notes

- Adapted from the official docs: the gcloud logging settings are our addition, not from the official docs. Measured only on gcloud 593.0.0: with `log_http=false`, `gcloud auth print-access-token` and its `application-default` form wrote the token to the gcloud log file; with `CLOUDSDK_CORE_DISABLE_FILE_LOGGING=true`, no log file was written.
- Adapted from the official docs: `encryptionSpec.initialize` returns `GoogleLongrunningOperation` (Discovery), so the example reports success only for curl exit 0, a 2xx status and a non-empty `name` (needs `jq`); curl exit 5, 6 or 7 reports not sent, other curl failures or 5xx (not 3xx/4xx) possibly accepted. The read examples need exit 0 and a 2xx.
- Not in the official docs: the CMEK page does not state when the `gcp-sa-ccai-cmek` agent is created. The IAM service agents page, which the CMEK page does not link, lists this email as a service agent for `contactcenterinsights.googleapis.com` and says "Google Cloud creates the service agent at some point after you activate and use the API" and "Both the creation time and the email address format for service agents are subject to change." The IAM create-service-agents page says "If a service agent hasn't been created yet, then you can't grant roles to the service agent."
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). The subshell with `set +x` keeps the token out of `set -x` / `bash -x` traces. `set +a` turns off allexport (GNU bash 5.3 manual, `set -a`: "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands."; zsh 5.9 `zshoptions`, `ALL_EXPORT (-a, ksh: -a)`: "All parameters subsequently defined are automatically exported."), and `unset TOKEN` (bash: "For each name, remove the corresponding variable or function.") drops a `TOKEN` inherited by the subshell together with its export attribute, so the token assigned next is not in curl's environment. `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. `-q` is placed first (`man curl` 8.7.1, `-q, --disable`: "If used as the first parameter on the command line, the curlrc config file is not read or used."), because a `trace` / `trace-ascii` in `.curlrc` ("Enables a full trace dump of all incoming and outgoing data") would write the `Authorization` header to a file.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/cmek (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Not in the official docs: the CMEK page does not compare the two ways to revoke. Cloud KMS on disabling: "During the time that a key is disabled, data that was encrypted with the key can't be accessed." and "Before disabling a key version, we recommend that you check whether the key is still in use." Its IAM page on the role: "To remove a principal's access to a Cloud KMS key:"; roles can be granted on "A key directly", "A key ring, inherited by all keys in that key ring" and "A Google Cloud project, inherited by all keys in the project".
- Source: https://docs.cloud.google.com/kms/docs/enable-disable (retrieved 2026-11-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/kms/docs/iam (retrieved 2026-11-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/iam/docs/service-agents (retrieved 2026-11-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/iam/docs/create-service-agents (retrieved 2026-11-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://contactcenterinsights.googleapis.com/$discovery/rest?version=v1 (Discovery document `contactcenterinsights.v1`, revision 20261104)
- Supported locations: CMEK is available in all Insights locations except `global`, the global configuration, whose resource location ID is `us-central1` on the global host (regionalization page: "For historical reasons, Customer Experience Insights uses the resource location ID `us-central1` for the global endpoint, instead of `global` which is used by newer APIs."); the CMEK examples need a regional host and location. Create the key in the location you use for your Insights data, otherwise requests fail.
- Not in the official docs: configure CMEK first in a new, empty project. Do not delete production apps or conversations to enable CMEK: the source also warns "If you already have CX Insights data for a Google Cloud project, then you cannot configure a customer-managed key for that project.", and it does not define the conditions under which deletion makes a project eligible or how to preserve the data. The source says: "You must enable CMEK for your project before you add Customer Experience Agent Studio conversations. To enable CMEK for a project with existing conversations, you must delete both the CX Agent Studio apps and the conversations. CX Insights retains deleted conversations for 7 days, before you can enable CMEK on your existing project."
- Irreversible: "You cannot change encryption key settings for a location after that location has been enabled for CMEK. If you already have CX Insights data for a Google Cloud project, then you cannot configure a customer-managed key for that project." Configure the key before creating the project's first Insights data.
- Source inconsistency: Enable CMEK says to set the key "Before you create any Insights data in a specific location"; the warning above is project-wide, and the page follows it.
- Limitations: for features that send data to customer-owned instances of another Google Cloud product, configure CMEK in that product. Upload audio with transcription: enable CMEK in Cloud Speech-to-Text. Export conversation to BigQuery: enable CMEK on the BigQuery table.
- Adapted from the official docs: the source sends the CMEK requests to the global `contactcenterinsights.googleapis.com` host; the page uses the regional `LOCATION_ID-contactcenterinsights.googleapis.com`, because CMEK is not available on the global host.
- Corrected from the official docs: the second command had a trailing space after the final `\` (`\ `) and the initialize body was written as `{ encryption_spec: { kms_key: "KMS_KEY_NAME" } }`.
- The source shows the commands as indented blocks without a language tag.

## Related

- [regionalization.md](./regionalization.md)
- [export.md](./export.md)
