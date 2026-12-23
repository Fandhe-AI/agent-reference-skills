---
source: https://docs.cloud.google.com/apigee/docs/apihub/provision-cli
---

# Provision API hub from the command line

Provision an API hub instance with gcloud and `curl`: enable APIs, create the service identity, grant roles, optionally configure CMEK, register the host project and create the instance. Applies to **Apigee** and **Apigee hybrid**.

## Signature / Usage

### Step 1: Enable APIs

```bash
gcloud services enable apihub.googleapis.com \
    cloudkms.googleapis.com --project=YOUR_PROJECT_ID
```

### Step 2: Create the service identity

```bash
gcloud beta services identity create --service=apihub.googleapis.com \
  --project=YOUR_PROJECT_ID
```

Expected output:

```text
Service identity created: service-1234567890@gcp-sa-apihub.iam.gserviceaccount.com
```

### Step 3: Grant roles to the service account

```bash
gcloud projects add-iam-policy-binding YOUR_PROJECT_ID \
  --member=serviceAccount:SERVICE_ACCOUNT \
  --role="roles/apihub.admin"
```

```bash
gcloud projects add-iam-policy-binding YOUR_PROJECT_ID \
  --member=serviceAccount:SERVICE_ACCOUNT \
  --role="roles/apihub.runtimeProjectServiceAgent"
```

### Step 4: Configure encryption (CMEK only)

```bash
gcloud kms keyrings create KEY_RING_NAME \
  --location KEY_RING_LOCATION --project YOUR_PROJECT_ID
```

```bash
gcloud kms keys create KEY_NAME \
  --keyring KEY_RING_NAME \
  --location KEY_LOCATION \
  --purpose "encryption" \
  --project YOUR_PROJECT_ID
```

```bash
gcloud kms keys list \
  --location=KEY_LOCATION \
  --keyring=KEY_RING_NAME \
  --project=YOUR_PROJECT_ID
```

Key ID syntax:

```text
projects/YOUR_PROJECT_ID/locations/KEY_LOCATION/keyRings/KEY_RING_NAME/cryptoKeys/KEY_NAME
```

```bash
gcloud kms keys add-iam-policy-binding KEY_NAME \
  --location KEY_LOCATION \
  --keyring KEY_RING_NAME \
  --member serviceAccount:SERVICE_ACCOUNT \
  --role roles/cloudkms.cryptoKeyEncrypterDecrypter \
  --project YOUR_PROJECT_ID
```

### Step 4 alternative: CMEK with Cloud KMS Autokey

Cloud KMS Autokey can create the key ring and key, and grants `roles/cloudkms.cryptoKeyEncrypterDecrypter` on the key to the API hub service identity from Step 2, so you skip the manual CMEK steps above. First enable Cloud KMS Autokey for the folder or project where you provision API hub, then request a key handle:

```bash
gcloud kms key-handles create \
  --location=KEY_HANDLE_LOCATION \
  --resource-type=apihub.googleapis.com/ApiHubInstance \
  --generate-key-handle-id \
  --project=YOUR_PROJECT_ID
```

Use the same location for `KEY_HANDLE_LOCATION` as for the API hub instance. The output ends with `The corresponding CryptoKey is: projects/KEY_PROJECT_ID/locations/KEY_HANDLE_LOCATION/keyRings/autokey/cryptoKeys/AUTOKEY_KEY_NAME`; use that key ID as `KEY_NAME` in Step 5.

### Step 5: Register the host project and create the instance

Adapted (not in the official docs): quoted the URL that contains `?`, because zsh treats an unquoted `?` as a glob pattern.

```bash
curl -X POST -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" -d '{
  "gcpProject": "projects/YOUR_PROJECT_ID"
  }' 'https://apihub.googleapis.com/v1/projects/YOUR_PROJECT_ID/locations/PROJECT_LOCATION/hostProjectRegistrations?host_project_registration_id=HOST_ID'
```

With CMEK:

Adapted (not in the official docs): quoted the URL that contains `?`, because zsh treats an unquoted `?` as a glob pattern.

```bash
curl -X POST -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" -H "X-Google-GFE-Can-Retry: yes" -d '{
  "config":{
    "cmekKeyName":"KEY_NAME",
    "vertexLocation":"VERTEX_LOCATION",
    "disableSearch":false,
    "encryptionType":"CMEK"
    }
  }' 'https://apihub.googleapis.com/v1/projects/YOUR_PROJECT_ID/locations/PROJECT_LOCATION/apiHubInstances?api_hub_instance_id=INSTANCE_ID'
```

With GMEK:

Adapted (not in the official docs): quoted the URL that contains `?`, because zsh treats an unquoted `?` as a glob pattern.

```bash
curl -X POST -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" -H "X-Google-GFE-Can-Retry: yes" -d '{
  "config":{
    "vertexLocation":"VERTEX_LOCATION",
    "disableSearch":false,
    "encryptionType":"GMEK"
    }
  }' 'https://apihub.googleapis.com/v1/projects/YOUR_PROJECT_ID/locations/PROJECT_LOCATION/apiHubInstances?api_hub_instance_id=INSTANCE_ID'
```

### Step 5 (optional): Create a runtime project attachment

```bash
curl -X POST -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  -H "Content-Type: application/json" -H "X-Google-GFE-Can-Retry: yes" \
  -d '{
    "runtimeProject": "projects/YOUR_PROJECT_ID"
  }' \
  "https://apihub.googleapis.com/v1/projects/YOUR_PROJECT_ID/locations/PROJECT_LOCATION/runtimeProjectAttachments?runtimeProjectAttachmentId=YOUR_PROJECT_ID"
```

## Options / Props

### Required roles on the project

| Role |
|---|
| `roles/serviceusage.serviceUsageAdmin` |
| `roles/serviceusage.serviceUsageViewer` |
| `roles/cloudkms.admin` |
| `roles/apihub.provisioningAdmin` |
| `roles/resourcemanager.projectIamAdmin` |

### Instance and request parameters

| Name | Required | Description |
|---|---|---|
| `KEY_NAME` (instance body) | CMEK only | Fully qualified name of the CMEK key, for example `projects/YOUR_PROJECT_ID/locations/KEY_LOCATION/keyRings/KEY_RING_NAME/cryptoKeys/KEY_NAME`. |
| `disableSearch` | Optional | `false` (default) enables Semantic search; `true` disables it. |
| `VERTEX_LOCATION` | Optional | Multi-region location for Vertex AI-based search data (Semantic Search): `us` or `eu`. If you don't specify one, omit the parameter and set `disableSearch` to `true`. |
| `encryptionType` | CMEK: required | Must be `CMEK`; for GMEK it must be `GMEK`, which is the default if omitted. |
| `INSTANCE_ID` | Yes | 4-40 characters; valid characters `/[a-z][A-Z][0-9]-_/`. |
| `PROJECT_LOCATION` | Yes | Same location used for the CMEK key ring and key and for the host project registration. |

## Notes

- Snippet commands are copied from the source; the source also shows the Console steps for checking and granting roles.
- Only one API hub instance can be provisioned per host project. If Apigee is not yet provisioned in the project, API hub provisioning also creates an Apigee organization. Enabling the API hub API also enables the Apigee API (`apigee.googleapis.com`); API hub remains a free service with no pricing or billing implication from that auto-enablement.
- The project must not have the `Google Cloud Platform - Resource Location Restriction` organization policy constraint. API hub uses Cloud Scheduler; in locations where it is unavailable API hub is provisioned in a fallback location (see https://docs.cloud.google.com/apigee/docs/apihub/locations), and provisioning fails if the policy prevents the fallback location. Optionally configure VPC Service Controls first (see `vpc-service-control.md`).
- Caution (source): after deprovisioning you must wait 7 days before provisioning a new instance in the same project, because the associated Apigee organization (if any) is soft-deleted for 7 days.
- Irreversible: if a CMEK key is disabled or unavailable for more than 7 days, all data in the API hub instance is permanently deleted and the instance becomes unrecoverable.
- Permissive: step 3 grants `roles/apihub.admin` (full access to all API hub resources) and `roles/apihub.runtimeProjectServiceAgent` to the API hub service identity; step 4 grants `roles/cloudkms.cryptoKeyEncrypterDecrypter` on the key to that identity. Try the steps in a disposable project first.
- If `kms keys add-iam-policy-binding` returns `INVALID_ARGUMENT: Role ... is not supported for this resource.`, the source says to use the project number, not the project name, in the service account email. The source's example error text spells the role `roles/cloudkms.cryptokms.cryptoKeyEncrypterDecrypter`; it is not reproduced here.
- CMEK encrypts regional API hub storage, but the Agent Search data store used by Semantic search is not encrypted with your CMEK key; it uses Google-owned and Google-managed encryption keys (GMEK), even when `encryptionType` is `CMEK`. To encrypt all stored API hub data exclusively with your CMEK, set `disableSearch` to `true` and omit `vertexLocation` (the CMEK request above has `"disableSearch":false`).
- Source inconsistency: the host project registration uses `"gcpProject": "projects/YOUR_PROJECT_ID"` and the attachment uses `"runtimeProject": "projects/YOUR_PROJECT_ID"`, while the manage-project-associations source page sends a bare `RUNTIME_PROJECT_ID` (corrected to `projects/RUNTIME_PROJECT_ID` in `manage-project-associations.md`); Discovery says the field accepts `projects/abc` with a project ID or number.
- `gcloud beta services identity create` is a `beta` command in the source. Flags checked against the gcloud 593.0.0 help for `gcloud services enable`, `gcloud beta services identity create`, `gcloud projects add-iam-policy-binding`, `gcloud kms keyrings create`, `gcloud kms keys create`, `gcloud kms keys list` and `gcloud kms keys add-iam-policy-binding`. The `gcloud services` and `gcloud kms` commands belong to `gcp-foundation` and `gcp-security`.
- Source: https://docs.cloud.google.com/apigee/docs/apihub/provision-cli (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- The source writes the query parameters as `host_project_registration_id` and `api_hub_instance_id`; the Discovery document names them `hostProjectRegistrationId` and `apiHubInstanceId`.
- ID characters: the Discovery document's `apiHubInstanceId` parameter (`projects.locations.apiHubInstances.create`) says "This value should be 4-40 characters, and valid characters are `/a-z[0-9]-_/`."; the brackets around `A-Z` were lost in the Discovery document: the proto comment for `api_hub_instance_id` (googleapis commit 97f6460, `google/cloud/apihub/v1/provisioning_service.proto`) says "This value should be 4-40 characters, and valid characters are `/[a-z][A-Z][0-9]-_/`.", so uppercase letters are allowed.
- Adapted from the official docs: the URLs that contain `?` are quoted; the source leaves them unquoted, and zsh (the macOS default shell) treats an unquoted `?` as a glob pattern and stops with `no matches found`.

## Related

- [provision-terraform.md](./provision-terraform.md)
- [deprovision.md](./deprovision.md)
- [iam-roles.md](./iam-roles.md)
- [vpc-service-control.md](./vpc-service-control.md)
