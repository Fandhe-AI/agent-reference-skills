---
source: https://docs.cloud.google.com/apigee/docs/api-platform/security/encryption-keys
---

# Apigee encryption keys (CMEK)

Applies to **Apigee**, but not to **Apigee hybrid** (Apigee Edge is documented separately). During Apigee setup you create Cloud KMS encryption keys: a control plane key and an API consumer data key (when using data residency), a runtime database key, and a disk key per runtime instance. This page covers the key types, how to list or create keys on the command line, and how to grant the Apigee Service Agent access to them.

## Signature / Usage

### Key path pattern

```text
projects/PROJECT_ID/locations/KEY_LOCATION/keyRings/KEYRING_NAME/cryptoKeys/KEY_NAME
```

### List existing keys

Adapted (not in the official docs): `--project PROJECT_ID` is added, as on the other commands of the page.

```bash
gcloud kms keys list --keyring KEY_RING_NAME --location KEY_RING_LOCATION --project PROJECT_ID
```

### Create key rings

Control plane (with data residency, one key ring for the control plane and one for the consumer data region):

Adapted (not in the official docs): the Cloud KMS location placeholder is `CONTROL_PLANE_KEY_LOCATION` (`us` for the `us` control plane location, `europe` for `eu`) instead of `CONTROL_PLANE_LOCATION`.

```bash
gcloud kms keyrings create CONTROL_PLANE_KEY_RING_NAME \
--location CONTROL_PLANE_KEY_LOCATION \
--project PROJECT_ID
```

```bash
gcloud kms keyrings create CONSUMER_DATA_KEY_RING_NAME \
--location CONSUMER_DATA_REGION \
--project PROJECT_ID
```

Runtime database:

```bash
gcloud kms keyrings create RUNTIMEDB_KEY_RING_NAME \
  --location RUNTIMEDB_KEY_LOCATION \
  --project PROJECT_ID
```

Runtime disk:

```bash
gcloud kms keyrings create RUNTIMEDISK_KEY_RING_NAME \
  --location RUNTIMEDISK_KEY_LOCATION \
  --project PROJECT_ID
```

### Create keys

Adapted (not in the official docs): the Cloud KMS location placeholder is `CONTROL_PLANE_KEY_LOCATION` (`us` for the `us` control plane location, `europe` for `eu`) instead of `CONTROL_PLANE_LOCATION`.

```bash
gcloud kms keys create CONTROL_PLANE_KEY_NAME \
--keyring CONTROL_PLANE_KEY_RING_NAME \
--location CONTROL_PLANE_KEY_LOCATION \
--purpose "encryption" \
--project PROJECT_ID
```

```bash
gcloud kms keys create RUNTIMEDB_KEY_NAME \
  --keyring RUNTIMEDB_KEY_RING_NAME \
  --location RUNTIMEDB_KEY_LOCATION \
  --purpose "encryption" \
  --project PROJECT_ID
```

```bash
gcloud kms keys create RUNTIMEDISK_KEY_NAME \
  --keyring RUNTIMEDISK_KEY_RING_NAME \
  --location RUNTIMEDISK_KEY_LOCATION \
  --purpose "encryption" \
  --project PROJECT_ID
```

The consumer data key is created the same way with `CONSUMER_DATA_KEY_NAME`, `CONSUMER_DATA_KEY_RING_NAME` and `--location CONSUMER_DATA_REGION`.

### Grant the Apigee Service Agent access to a key

```bash
gcloud kms keys add-iam-policy-binding RUNTIMEDB_KEY_NAME \
  --location RUNTIMEDB_KEY_LOCATION \
  --keyring RUNTIMEDB_KEY_RING_NAME \
  --member serviceAccount:service-PROJECT_NUMBER@gcp-sa-apigee.iam.gserviceaccount.com \
  --role roles/cloudkms.cryptoKeyEncrypterDecrypter \
  --project PROJECT_ID
```

Repeat for the disk key (`RUNTIMEDISK_*`) and, with data residency, for the control plane and consumer data keys. Use the project number, not the project name, in the service account email; otherwise `gcloud` returns `INVALID_ARGUMENT: Role roles/cloudkms.cryptokms.cryptoKeyEncrypterDecrypter is not supported for this resource.`

### Get the key ID

```bash
gcloud kms keys list \
--location=RUNTIMEDB_KEY_LOCATION \
--keyring=RUNTIMEDB_KEY_RING_NAME \
--project=PROJECT_ID
```

```text
projects/PROJECT_ID/locations/RUNTIMEDB_KEY_LOCATION/keyRings/RUNTIMEDB_KEY_RING_NAME/cryptoKeys/RUNTIMEDB_KEY_NAME
```

## Options / Props

### Key types

| Key type | Used for | Location rule |
|---|---|---|
| Control plane encryption key | With data residency: encrypts Analytics data stored in BigQuery inside the tenant project; encrypts API proxies, target servers, truststores and keystores, analytic data and anything shared across runtimes | Should match the control plane location |
| API consumer data encryption key | With data residency: a single-region key for services available only in one region (for example Dataflow and Cloud SQL) | Within the control plane location |
| Runtime database encryption key | Encrypts application data such as cache and client secrets stored in the database. One key per organization, shared by all instances and regions | Any Cloud KMS location that supports Cloud HSM and Cloud EKM; multi-regional (`us`, `europe`) or dual-regional (`eur5`, `nam4`) recommended; within the control plane location when using data residency |
| Disk encryption key | Encrypts runtime instance data before it is written to disk: KMS, KVMs, quota definitions, buckets and counters, all cached data (including API products, developers, developer apps, OAuth tokens and API keys) | Same region as the runtime instance; one key per instance/region combination |

### Key requirements

| Requirement | Value |
|---|---|
| Key ring | All keys must be in a key ring; the key ring name must be unique to your organization |
| Purpose | `encryption` on the command line; Symmetric encrypt/decrypt in the Console |
| Location | Cannot be changed once set |
| Control plane key location (`CONTROL_PLANE_KEY_LOCATION`) | Cloud KMS multi-region `us` for the `us` control plane location, `europe` for `eu` |

## Notes

- Adapted from the official docs: the source's `gcloud kms keys list` has no `--project`, while the page's other commands pass `--project PROJECT_ID`; it is added so the listing reads the same project.
- Warning from the source: choose each key's location carefully. Once set, the key and its location cannot be changed.
- The EKM monitoring feature is available only for organizations configured to use CMEK with EKM when the organization was created; it cannot be enabled for existing organizations.
- The disk key ring must be in the same location as the instance; each instance and key ring should have its own location. If you add regions, key ring names cannot repeat existing names.
- Blocks left out: the key ring / key verification commands (`gcloud kms keyrings list`, `describe`, `get-iam-policy`, `keys describe`) whose `--location` value is empty in the source, the repeated disk and consumer data variants of the grant and list commands, and the sample `gcloud` output. The source also shows the Console steps.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/security/encryption-keys (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- With data residency, the API consumer data encryption key is used with any control plane location, but the control plane encryption key only when the control plane location is `us` or `eu`: the cmek-concepts page (https://docs.cloud.google.com/apigee/docs/api-platform/get-started/cmek-concepts, retrieved 2026-11-30) says of the control plane key "Apigee uses this key only for those control plane locations" (the `us` and `europe` multi-regions), and the Apigee v1 Discovery document says `controlPlaneEncryptionKeyName` is "Only used for the data residency region \"US\" or \"EU\"." See install-cli-organization.md in the `apigee-provisioning-cli` category.
- Corrected from the official docs: the source's control plane key ring and key commands pass `CONTROL_PLANE_LOCATION`, which it describes as "the physical location at which Apigee control plane data will be stored", as the Cloud KMS `--location`. The cmek-concepts page (https://docs.cloud.google.com/apigee/docs/api-platform/get-started/cmek-concepts, retrieved 2026-11-30) gives the key location as "The `us` multi-region if the control plane location is the United States (US), or the `europe` multi-region if the control plane location is the European Union (EU)", so the KMS commands use `CONTROL_PLANE_KEY_LOCATION`.
- Cloud KMS, CMEK and Cloud EKM in general are owned by `gcp-security`.
- The error text `INVALID_ARGUMENT: Role roles/cloudkms.cryptokms.cryptoKeyEncrypterDecrypter is not supported for this resource.` is quoted as the source writes it; the role granted is `roles/cloudkms.cryptoKeyEncrypterDecrypter`.

## Related

- [vpc-sc.md](./vpc-sc.md)
