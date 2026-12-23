---
source: https://docs.cloud.google.com/generative-ai-app-builder/docs/cmek
---

# Customer-managed encryption keys (CMEK) for Agent Search

By default Agent Search encrypts customer content at rest with Google default encryption. With customer-managed encryption keys (CMEKs) in Cloud KMS you control the protection level, location, rotation schedule, usage and access permissions of the key. You register a multi-region key through the `CmekConfig` resource of the Discovery Engine API, wait until it is ready, and only then create apps and data connectors that it protects.

## Signature / Usage

### Register a key (REST, requires `roles/discoveryengine.admin`)

Adapted (not in the official docs): the query parameter is `setDefault`, the name that `cmekConfigs.patch` has in the `discoveryengine` `v1` Discovery document (a boolean query parameter: "Set the following CmekConfig as the default to be used for child resources if one is not specified."); the source writes `set_default`. The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X PATCH \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
-d '{"kmsKey":"projects/KMS_PROJECT_ID/locations/KMS_LOCATION/keyRings/KEY_RING/cryptoKeys/KEY_NAME"}' \
"https://LOCATION-discoveryengine.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/cmekConfigs/CMEK_CONFIG_ID?setDefault=SET_DEFAULT" )
```

The call returns a long-running operation. `SET_DEFAULT` is required to automatically apply the CmekConfig on subsequent resources.

### View registered keys

Adapted (not in the official docs): The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X GET \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
"https://LOCATION-discoveryengine.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/cmekConfigs/CMEK_CONFIG_ID" )
```

Adapted (not in the official docs): The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X GET \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
"https://LOCATION-discoveryengine.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/cmekConfigs" )
```

Check two things in the output: the key is usable when `state` is `ACTIVE` ("The CmekConfig can be used with DataStores.", `CmekConfig.state` in the `discoveryengine` `v1` Discovery document); and only if the key should be applied automatically to new apps and data connectors, check that `isDefault` is `true` (see Notes).

### Unregister a key

Adapted (not in the official docs): The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X DELETE \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
"https://LOCATION-discoveryengine.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/cmekConfigs/CMEK_CONFIG_ID" )
```

### Verify that an app (Engine) or data store is protected

The requests below fetch the app (`Engine`) and the data store; for a data connector, check the data store associated with it (the source: "`DATA_STORE_ID`: the ID of the data store associated with your app or data connector.").

Adapted (not in the official docs): The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X GET \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
-H "x-goog-user-project: PROJECT_ID" \
"https://LOCATION-discoveryengine.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/default_collection/dataStores/DATA_STORE_ID" )
```

Adapted (not in the official docs): The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs.

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X GET \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
-H "x-goog-user-project: PROJECT_ID" \
"https://LOCATION-discoveryengine.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/collections/default_collection/engines/ENGINE_ID" )
```

If the `cmekConfig` field is in the output and `kmsKey` shows the registered key, the fetched app or data store is bound to that key; this GET doesn't show whether the key is usable. For that, check in [View registered keys](#view-registered-keys) that the registered CmekConfig's `state` is `ACTIVE` (`CmekConfig.state` in the `discoveryengine` `v1` Discovery document: `ACTIVE` "The CmekConfig can be used with DataStores."; other values include `KEY_ISSUE` "The CmekConfig is unavailable, most likely due to the KMS Key being revoked." and `UNUSABLE`). Example data store response:

```json
{
 "name": "projects/969795412903/locations/us/collections/default_collection/dataStores/my-data-store-1",
 "displayName": "my-data-store-1",
 "industryVertical": "GENERIC",
 "createTime": "2023-09-05T21:20:21.520552Z",
 "solutionTypes": [
   "SOLUTION_TYPE_SEARCH"
 ],
 "defaultSchemaId": "default_schema",
 "cmekConfig": {
   "name": "projects/969795412903/locations/us/collections/default_collection/dataStores/my-data-store-1/cmekConfigs/default_cmek_config",
   "kmsKey": "projects/my-ai-app-project-123/locations/us/keyRings/my-key-ring/cryptoKeys/my-key"
 }
}
```

## Options / Props

### Placeholders in the register call

| Name | Description |
|------|-------------|
| `KMS_PROJECT_ID` | ID of the project that contains the key. The project number won't work. |
| `KMS_LOCATION` | Multi-region of the key: `us` or `europe`. |
| `KEY_RING` / `KEY_NAME` | Key ring and key names. |
| `PROJECT_ID` | ID of the project that contains the app or data connector, where the CmekConfig is registered (request URL); the data store and app requests also send it as the `x-goog-user-project` quota project. |
| `LOCATION` | Multi-region of the app or data connector: `us` or `eu`; in the request, the host prefix and the location of the CmekConfig (`locations/LOCATION/cmekConfigs`). |
| `CMEK_CONFIG_ID` | Unique ID for the CmekConfig resource, for example `default_cmek_config` (the ID used when you register through the console). |
| `SET_DEFAULT` | `true` to use the key as the default for subsequent apps and data connectors in the multi-region. |

### Single-region keys for third-party connectors

| Multi-region | Single-region 1 | Single-region 2 | Single-region 3 |
|---|---|---|---|
| `eu` | `europe-west1` | `europe-west4` | `europe-north1` |
| `us` | `us-east1` | `us-central1` | `us-west1` |

### Limitations

| Limitation | Detail |
|---|---|
| Key change | Keys already applied to an app or data connector can't be changed; key versions can be rotated. |
| Location | Only US or EU multi-region apps and data stores (not `global`). Apps or data stores in US or EU regions require data encryption. |
| Quota | More than one key per project needs a CMEK configuration quota increase through your Google account team. |
| EKM / HSM | At least 1,000 QPM of encrypt/decrypt quota headroom; EKM keys must be reachable for more than 90% of any time window longer than 30 seconds; after more than 12 hours of billing issues, out-of-quota or unreachability the service turns down the CmekConfig. |
| Ordering | Apps or data connectors created before a key is registered can't be protected by it. |
| Tuning | You can't tune search models for apps and data connectors protected by keys. |
| Connectors | If one data connector of an app uses a CMEK configuration, all other data connectors of the app must use the same one. |
| Edition | Enterprise edition is required. |
| First-party connectors | Not CMEK-compliant except "import-once" and "periodic" apps and data connectors for BigQuery and Cloud Storage. |
| Healthcare / third-party | Healthcare search apps and data connectors, and third-party connectors, are CMEK-compliant. |
| RAG APIs | Keys don't apply to check grounding, grounded generation and ranking (no content at rest). |
| Asset Inventory | CMEK protection is not integrated with Cloud Asset Inventory search. |

## Notes

- Third-party connectors that use your own keys need three supplemental single-region keys in addition to the multi-region key (see the single-region keys table).
- Prerequisites: a multi-region symmetric Cloud KMS key with rotation period **Never (Manual rotation)** and location multi-region `europe` or `us`; `roles/cloudkms.cryptoKeyEncrypterDecrypter` on the key for the Discovery Engine service agent (`service-PROJECT_NUMBER@gcp-sa-discoveryengine.iam.gserviceaccount.com`) and for the Cloud Storage service agent (otherwise data import for CMEK-protected data stores fails); Enterprise edition features turned on. Do not create apps or data connectors until the key is registered and ready.
- Registration typically takes a few minutes. Track the operation with the returned `name` through the long-running operations methods.
- Corrected from the official docs: the source's register command sends `?set_default=SET_DEFAULT`; `discoveryengine.projects.locations.cmekConfigs.patch` names the boolean query parameter `setDefault` in the `discoveryengine` `v1` Discovery document, so the command sends `?setDefault=SET_DEFAULT`.
- Registering a key makes Agent Search call Cloud KMS periodically, even with no apps or connectors using it; the cost comes from running the instance, not from data volume. Disabling the Discovery Engine API doesn't delete the CmekConfig or your data, and CMEK usage keeps being billed. To stop the CMEK billing, first confirm that no Agent Search resources are protected by the key ("A CmekConfig resource can only be deleted if no Agent Search resources are being protected by that CmekConfig resource."), then unregister it with `DeleteCmekConfig`. The source's full list is "To completely shut off all Cloud KMS usage, you must unregister your Cloud KMS key, disable the key, or revoke the roles on the key."; disabling or revoking a key that is still in use is not a billing step, see the next warning.
- Registering through the console cannot be undone from the console; call `DeleteCmekConfig` to unregister. Deleting a CmekConfig is a long-running operation that can take up to a couple of days, and it only succeeds when no Agent Search resources are protected by it. This is destructive: try it in a disposable project first.
- Session data (for example from search with follow-ups) is CMEK-protected when the app and data connectors are.
- Rotation: make a new key version primary and Agent Search re-encrypts automatically. Check `kmsKeyVersion`, `state` (`ACTIVE`) and `lastRotationTimestampMicros` in the CmekConfig. Keep the previous version enabled for at least 30 days after `kmsKeyVersion` shows the new version; Agent Search doesn't report when re-encryption completes, and disabling or destroying the old version early makes data still encrypted under it inaccessible. Do not rotate keys on apps or data connectors associated with recommendations or any app that needs analytics, and don't rotate the single-region keys used for third-party connectors.
- Warning, disabled or revoked key: "If a key is disabled or permissions for the key are revoked, the app or data connector stops ingesting data and stops serving data within 15 minutes. You may re-enable your key within 30 days to resume operations before the CMEK config expires and any associated data is permanently deleted."; resuming can take up to 24 hours. Avoid toggling a key repeatedly (it can cause days of downtime).
- Troubleshooting: `KMS key projects/[...] not found for location: [...] and project number: [...]` can mean the key isn't registered for Agent Search in that location.
- The source says: "To ensure that your Agent Search resources are always protected by CMEK, configure a CMEK organization policy." Terraform: `google_discovery_engine_cmek_config`.
- The source also shows Console steps and example command output blocks (omitted).
- The source lists the Discovery Engine Admin role (`roles/discoveryengine.admin`) as a prerequisite for registering a key. It is a broad administrative role over Discovery Engine resources in the project; grant it only to the administrators who manage keys.
- Deprecated: "Agent Search for healthcare is deprecated and won't be available after May 15, 2027." (https://docs.cloud.google.com/generative-ai-app-builder/docs/prepare-data, retrieved 2026-11-21). The healthcare row in the limitations table is kept as the source writes it.
- The Grounded Generation API is deprecated ("Google isn't accepting new requests for the Grounded Generation API"; https://docs.cloud.google.com/generative-ai-app-builder/docs/grounded-gen, retrieved 2026-11-21); it appears in the RAG APIs row because the source lists it.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. The command runs in a subshell that starts with `set +x`, so `set -x` tracing does not print the token, and `TOKEN` does not stay in the calling shell. `unset` at its start also drops an `export` of the variables it sets in the calling shell, so their values are not put in the environment of `curl` and the other commands.
- Adapted from the official docs: `PROJECT_ID` is defined in the register and delete steps of the source as "the ID of your project that contains the app or data connector" and in the view and list steps as "the ID of your project that contains the data"; the table uses the first wording.
- The source's readiness check: "The CmekConfig is ready for use if all of the following values are in the output: `"state": "ACTIVE"` `"isDefault": true` If `"isDefault": true`, then the key is automatically applied to protect new apps and data connectors." The page checks `state` for usability and `isDefault` only for automatic protection of new resources.
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1 (revision 20261106; retrieved 2026-11-14)
- Source: https://docs.cloud.google.com/generative-ai-app-builder/docs/cmek (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/generative-ai-app-builder/docs/cmek (retrieved 2026-12-23; only the sentences on disabling the Discovery Engine API, revoking the roles on the key and the CMEK organization policy)
- Adapted from the official docs: every `curl` call starts with `-q`, because the curl manual says for `-q, --disable` "If used as the first parameter on the command line, the curlrc config file is not read or used." (`man curl`, curl 8.7.1); without it, a `trace` or `trace-ascii` line in `.curlrc` writes the request headers, including the token or API key, to a file (checked with curl 8.7.1 against a local 127.0.0.1 server).
- Adapted from the official docs: the subshell starts with `set +a` because it inherits `set -a` from the calling shell. With it on, in bash "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands." (`man bash`, GNU bash 5.3.9), and in zsh "All parameters subsequently defined are automatically exported." (`ALL_EXPORT`, `man zshoptions`, zsh 5.9), so `TOKEN`, `API_KEY` or `BODY` would reach the environment of `curl` and `jq`.

## Related

- [compliance-security-controls.md](./compliance-security-controls.md)
- [data-source-access-control.md](./data-source-access-control.md)
