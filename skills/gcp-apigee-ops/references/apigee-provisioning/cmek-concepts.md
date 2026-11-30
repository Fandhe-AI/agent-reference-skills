---
source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/cmek-concepts
---

# Customer-managed encryption keys (CMEK) with Apigee

By default Apigee encrypts customer content at rest (Google default encryption). With customer-managed encryption keys (CMEKs) in Cloud KMS you control the keys' protection level, location, rotation schedule, usage and access permissions, and cryptographic boundaries. CMEK doesn't necessarily provide more security than Google default encryption; it gives you control over more aspects of the key lifecycle. Keys can be software keys, in an HSM cluster, or external (Cloud EKM).

## Signature / Usage

### Create a key ring manually

Keys are created during provisioning; by default Google manages their creation, but you can create them yourself (see the Apigee encryption keys documentation). The source's data residency page creates a key ring with this command (taken from that page).

```bash
gcloud kms keyrings create DATA_KEY_RING \
      --location LOCATION \
      --project=PROJECT_ID
```

### Use Cloud KMS Autokey

Autokey creates the encryption keys for an organization or runtime instance when you request them, creates the Apigee service agent if it doesn't exist and grants it the required role on each key. Autokey is available only for organizations and runtime instances created with Terraform or the Apigee API.

1. Enable Cloud KMS Autokey for the project where you create the Apigee organization, or for a folder that contains the project.
2. Create a key handle for each key, using the resource type and location below.
3. Create the organization or runtime instance, specifying the `kmsKey` value of each key handle (`kms_key` in Terraform).

When using Autokey, skip creating key rings, creating keys and granting the service agent access in the manual procedure. Autokey creates Cloud HSM keys; to use software keys or Cloud EKM keys, create the keys manually.

## Options / Props

### Autokey key handles

| Key | Resource type | Key handle location |
|---|---|---|
| Runtime database encryption key | `apigee.googleapis.com/Organization` | A Cloud KMS location that supports Cloud HSM. With data residency, the location must be within the control plane location. |
| Control plane encryption key | `apigee.googleapis.com/Organization` | The `us` multi-region if the control plane location is the United States (US), or the `europe` multi-region if it is the European Union (EU). Used only for those control plane locations. |
| API consumer data encryption key | `apigee.googleapis.com/Organization` | The region in the `api_consumer_data_location` Terraform argument or the `apiConsumerDataLocation` API field. Used only with data residency. |
| Disk encryption key | `apigee.googleapis.com/Instance` | The same region as the runtime instance. |

### Where to pass the key

| Key | Terraform | Apigee API |
|---|---|---|
| Organization | `google_apigee_organization`: `runtime_database_encryption_key_name`, `control_plane_encryption_key_name`, `api_consumer_data_encryption_key_name` | `runtimeDatabaseEncryptionKeyName`, `controlPlaneEncryptionKeyName`, `apiConsumerDataEncryptionKeyName` |
| Runtime instance | `google_apigee_instance`: `disk_encryption_key_name` | `diskEncryptionKeyName` |

### Data residency control plane keys

| Details | Required keys |
|---|---|
| The control plane region is where the control plane runs; control plane data is proxy configuration and analytics storage. Other control plane data (for example analytics processing, portals) is in a sub-region of the control plane; all sub-region components are in the same region. | One key for control plane data. One key for control plane sub-region data. |

### Features disabled for CMEK-constrained projects

| Feature | Behavior |
|---|---|
| Apigee Shadow API Discovery | Not subject to CMEK organization policy and not CMEK-compliant. |
| Eval orgs creation | Blocked by the CreateOrganization API and the eval provisioning wizard. |
| Gemini Code Assist | Not available. |
| Global orgs creation | Blocked by the CreateOrganization API and the eval provisioning wizard. |
| Hybrid instance creation | Not available for enforcement. |
| Data Studio button | Disabled when CMEK is required. |
| Retroactive enforcement | Not available for existing resources; delete and recreate resources to make them compliant. |

### Troubleshooting CMEK-encrypted configstore data

| Error message / symptom | Cause | Steps to take |
|---|---|---|
| `Constraint constraints/gcp.restrictNonCmekServices violated for projects/my-project attempting to create or enable trial org. CMEK is not supported for trial orgs. To use trial orgs, adjust the gcp.restrictNonCmekServices constraint for this project.` | Provisioning a trial org where an organization policy constraint exists. | CMEK is not supported for trial/eval orgs; update `constraints/gcp.restrictNonCmekServices` to remove Apigee from the denied services list. |
| `Constraint constraints/gcp.restrictCmekCryptoKeyProjects violated for projects/my-project attempting to use projects/my-project/locations/my-location/keyRings/kr-1/cryptoKeys/ck-1 key. Use a key from a project that is allowed by the gcp.restrictCmekCryptoKeyProjects constraint.` | The KMS CryptoKey is not allowlisted. | Provide a CMEK from an allowed project, or update `constraints/gcp.restrictCmekCryptoKeyProjects` to allow the project. |
| `Apigee does not have permission to access key "..."` | Apigee's access was revoked, for example by removing `roles/cloudkms.cryptoKeyEncrypterDecrypter`. | Check the roles on the KMS key and ensure the Apigee service agent has the necessary permissions. |
| `Unable to encrypt/decrypt data. Cloud KMS Error: "..." is not enabled, current state is: DESTROYED.` | The key version was disabled or deleted. | Re-enable the key version if possible; if destroyed, data is unrecoverable (by design). |
| `No new Analytics data for US/EU users` | Possibly a revoked, disabled or deleted single region key. | Re-enable or restore single region key access. |
| `Control plane key "..." in region "..." is not valid for this control plane instance. Supported region(s) are "...".` | A single region control plane key in an unsupported region. | Provide a key in a supported region or use a different control plane instance. |
| `Multi-region control plane key is not valid for this control plane instance. Specify only the "apiConsumerDataEncryptionKeyName" field.` | A multi-region key for a control plane that exists only in a single region. | Omit the multi-regional key field or use a multi-regional control plane instance. |
| `Multi-region control plane key is not valid for this control plane instance. Specify a multi-region key with region "..."` | A multi-region key given to the wrong multi-regional control plane (for example a "us" key to the "eu" instance). | Use a multi-regional key in the correct multi-region or a different instance. |

## Notes

- Key rotation: data previously stored in Apigee is not automatically re-encrypted with the new key version and stays accessible while the old version is not disabled or destroyed. Apigee does not currently support re-encryption upon key rotation; only a limited amount of new data (for example a new proxy revision) uses the new primary key version. To completely get rid of the previous key version, recreate the `apigee` org (control plane keys) or the runtime instances (runtime keys).
- Key deletion and disablement: when a key version is disabled, data encrypted with it is not accessible and can be restored by re-enabling the key. Deleting or disabling a key, even only previous versions, makes your `apigee` org malfunction; some APIs stop immediately and others only when a system action such as a persistent disk remount is triggered. "When a key version is destroyed, any Apigee data encrypted with that key version will become unreadable and unrecoverable. **This is a permanent and irreversible operation**."
- Key restoration: restore an accidentally deleted or disabled key as soon as possible; after restoration your `apigee` org is not guaranteed to recover and you may experience data loss. Contact Google Cloud Customer Care for the next step.
- Revoking the Apigee service agent's access to the key makes Apigee unable to access control plane data and the dependent API operations fail; re-granting restores them. The control plane and runtime are encrypted with separate keys, so you must revoke both sets of keys to remove access to your data completely.
- Cloud EKM applies only to organizations configured to use CMEK with Cloud EKM when the organization was created; you cannot enable it for existing organizations or convert existing keys. Create a new organization with CMEK and Cloud EKM, then migrate your resources. See EKM health monitoring in the Apigee documentation.
- Key usage tracking (`apigee.googleapis.com/Organization` for the control plane, API consumer data and runtime database keys; `apigee.googleapis.com/Instance` for the disk key) is informational only and can be delayed; don't disable or destroy a key version based on it alone.
- You can add encryption keys only at organization creation; once a CMEK is assigned you cannot change to a different CMEK.
- Autokey is compatible with Apigee only when you create organizations and runtime instances by using Terraform or the Apigee API.
- Revoke encryption key: revoking the runtime CMEK makes the runtime instance malfunction and unable to access gateway data; revoking the control plane CMEK makes Apigee unable to perform analytics work or deploy new proxies.
- Using CMEK keys can generate usage against some Cloud KMS quotas (see the Cloud KMS quotas page).
- Organization policy constraints can require CMEK always, or allow CMEK only from allowlisted projects; Apigee enforces them for the Cloud console, CLI and APIs. Destroying keys is irreversible: try the flows in a disposable project first.
- Risks named by the source: key compromise, denial of service, loss of key; mitigations: strong access control and key management policies, and monitoring KMS logs.
- Cloud KMS, Autokey, Cloud EKM and organization policy are covered by `gcp-security` and `gcp-foundation`.
- Snippet taken from https://docs.cloud.google.com/apigee/docs/api-platform/get-started/drz-provision (the key ring command). Flags checked against the gcloud 593.0.0 help for `gcloud kms keyrings create`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/cmek-concepts (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [cmek-best-practices.md](./cmek-best-practices.md)
- [configure-hosting.md](./configure-hosting.md)
- [drz-concepts.md](./drz-concepts.md)
- [drz-provision.md](./drz-provision.md)
