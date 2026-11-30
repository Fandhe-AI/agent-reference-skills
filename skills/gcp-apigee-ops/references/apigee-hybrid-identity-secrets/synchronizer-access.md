---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/synchronizer-access
---

# Enable Synchronizer access

The Synchronizer in Apigee hybrid v1.17 polls the management plane and downloads runtime contracts (API proxies, API products, caches, virtual hosts), storing environment configuration in Cassandra by default. This page shows how to authorize it with the `setSyncAuthorization` API. It applies to **Apigee hybrid** v1.17 only.

## Signature / Usage

### Get an access token

Use the key of the "apigee-org-admin" service account (Apigee Org Admin role):

Adapted (not in the official docs): the token is stored in `TOKEN` by command substitution instead of being printed and pasted into an `export` line.

```bash
export GOOGLE_APPLICATION_CREDENTIALS=your_sa_credentials_file.json
export TOKEN="$(gcloud auth application-default print-access-token)"
```

### Read the current authorization first

`setSyncAuthorization` replaces the whole `identities` list. Run the `getSyncAuthorization` call under "Verify" below first. If it returns identities, put them in the `identities` array together with the new service account and add the returned `etag` to the request body, for example `{"identities":["serviceAccount:EXISTING_SERVICE_ACCOUNT","serviceAccount:SYNCHRONIZER_MANAGER_SERVICE_ACCOUNT_NAME"],"etag":"ETAG"}`; the bodies below are for an organization with no authorized identities yet.

### Set sync authorization (no data residency)

```bash
curl -X POST -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type:application/json" \
  "https://apigee.googleapis.com/v1/organizations/YOUR_ORG_NAME:setSyncAuthorization" \
   -d '{"identities":["serviceAccount:SYNCHRONIZER_MANAGER_SERVICE_ACCOUNT_NAME"]}'
```

### Set sync authorization (data residency)

```bash
curl -X POST -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type:application/json" \
  "https://CONTROL_PLANE_LOCATION-apigee.googleapis.com/v1/organizations/YOUR_ORG_NAME:setSyncAuthorization" \
   -d '{"identities":["serviceAccount:SYNCHRONIZER_MANAGER_SERVICE_ACCOUNT_NAME"]}'
```

### Verify

Use the same endpoint as the `setSyncAuthorization` call. No data residency:

```bash
curl -X POST -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type:application/json" \
  "https://apigee.googleapis.com/v1/organizations/your_org_name:getSyncAuthorization" \
   -d ''
```

Data residency:

```bash
curl -X POST -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type:application/json" \
  "https://CONTROL_PLANE_LOCATION-apigee.googleapis.com/v1/organizations/your_org_name:getSyncAuthorization" \
   -d ''
```

Output:

```text
{
   "identities":[
      "serviceAccount:my-synchronizer-manager-service_account@my_project_id.iam.gserviceaccount.com"
   ],
   "etag":"BwWJgyS8I4w="
}
```

## Options / Props

| Placeholder | Description |
|---|---|
| `YOUR_ORG_NAME` | The name of the hybrid organization. |
| `SYNCHRONIZER_MANAGER_SERVICE_ACCOUNT_NAME` | A service account with the **Apigee Synchronizer Manager** role, formed like an email address, for example `my-synchronizer-manager-service_account@my_project_id.iam.gserviceaccount.com`. |
| `CONTROL_PLANE_LOCATION` | Control plane data location when the hybrid installation uses data residency (where core content such as proxy bundles is stored). |

## Notes

- Applies to Apigee hybrid v1.17 only (the Apigee API reference says the method is available to Apigee hybrid only). Enable the Apigee API first (see the Enable APIs page).
- Credential handling: the OAuth token is generated from a write-enabled Apigee Org Admin service account key JSON file; treat both the key file and `$TOKEN` as secrets and do not paste them into shared logs.
- Adapted from the official docs: the source prints the token with `gcloud auth application-default print-access-token` and then has you copy it into `export TOKEN=ya29....Ts13inj3LrqMJlztwygtM`; the token is captured directly into `TOKEN` instead, so it is not printed to the terminal or captured in logs.
- The service account added must have the **Apigee Synchronizer Manager** role.
- Overwrite risk (Discovery document, `apigee` v1): `getSyncAuthorization` returns an ETag; "If you don't pass the ETag in the call to `setSyncAuthorization`, then the existing authorization is overwritten indiscriminately." The source's request body passes `identities` only, so it replaces the existing list; read the current ETag first when other service accounts are authorized.
- If you use Terraform, the source suggests the `google_apigee_sync_authorization` resource instead of calling the API.
- Left out: the source's two filled-in `curl` examples (same requests with sample names). The `getSyncAuthorization` calls (with and without data residency) and their `-d ''` request body are as in the source.
- Distance: the REST reference for `apigee` v1 organizations methods is machine generated in the `gcp-apigee` skill; `gcp-foundation` covers service account roles and keys in general.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/synchronizer-access (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [mart-service-account.md](./mart-service-account.md)
- [storing-sa-keys-in-k8s-secrets.md](./storing-sa-keys-in-k8s-secrets.md)
