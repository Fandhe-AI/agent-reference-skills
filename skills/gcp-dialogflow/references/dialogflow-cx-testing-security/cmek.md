---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/cmek
---

# Customer-managed encryption keys (CMEK)

By default Dialogflow CX encrypts customer content at rest with Google default encryption. With CMEK in Cloud KMS you control the key encryption keys (KEKs): protection level, location, rotation schedule, usage and access permissions. All Dialogflow CX agent data at rest can be protected with CMEKs.

## Signature / Usage

### Set up with the CLI

Create the CCAI CMEK service account for the project (it is not returned in the create response and is not visible in project IAM):

```bash
gcloud beta services identity create --service=dialogflow.googleapis.com --project=PROJECT_ID
```

The service account has this format:

```text
service-PROJECT_NUMBER@gcp-sa-ccai-cmek.iam.gserviceaccount.com
```

Grant it the Cloud KMS CryptoKey Encrypter/Decrypter role on your key:

```bash
gcloud kms keys add-iam-policy-binding KMS_KEY_ID \
--project=PROJECT_ID \
--location=LOCATION_ID \
--keyring=KMS_KEY_RING \
--member=serviceAccount:service-PROJECT_NUMBER@gcp-sa-ccai-cmek.iam.gserviceaccount.com \
--role=roles/cloudkms.cryptoKeyEncrypterDecrypter
```

### Configure and check the key with the API

Call `InitializeEncryptionSpec` to configure a key for a location, with these variables:

- `PROJECT_ID`: the Google Cloud project ID.
- `LOCATION_ID`: the location you select to enable CMEK in Dialogflow CX.
- `KMS_KEY_RING`: the key ring within which your KMS key was created. The location in the key ring, such as `projects/PROJECT_ID/locations/LOCATION_ID/keyRings/KMS_KEY_RING`, must match the location where you're enabling CMEK.
- `KMS_KEY_ID`: the name of your KMS key that is used to encrypt and decrypt Dialogflow CX data in the selected location.

Adapted (not in the official docs): the request body is valid JSON with double-quoted keys and strings, wrapped in shell single quotes.

```bash
curl -X POST \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   -H "Content-Type: application/json; charset=utf-8" \
   -d '{"encryption_spec": {"kms_key": "projects/PROJECT_ID/locations/LOCATION_ID/keyRings/KMS_KEY_RING/cryptoKeys/KMS_KEY_ID"}}' \
   "https://LOCATION_ID-dialogflow.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION_ID/encryptionSpec:initialize"
```

Response:

```json
{
  "name": "projects/PROJECT_ID/locations/LOCATION_ID/operations/OPERATION_ID"
}
```

Get the long-running operation (LRO) result with `GetOperation`:

```bash
curl -X GET \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   "https://LOCATION_ID-dialogflow.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION_ID/operations/OPERATION_ID"
```

Retrieve the key configured for a location with `GetEncryptionSpec`:

```bash
curl -X GET \
   -H "Authorization: Bearer $(gcloud auth print-access-token)" \
   "https://LOCATION_ID-dialogflow.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION_ID/encryptionSpec"
```

### Console flow

Create the key in Cloud KMS in the same location as the agent (requests fail if locations differ); in the Conversational Agents console **Settings** > **Security** > **Manage Security Settings** (CCAI console) > **CMEK** tab > **Check or create service account**; grant that account **Cloud KMS CryptoKey Encrypter/Decrypter** (`roles/cloudkms.cryptoKeyEncrypterDecrypter`) on the key; paste the key resource name into the **Key** field for the location and **Save**. This initiates an LRO to enable CMEK for the location, which takes 2-3 minutes.

## Notes

- Corrected from the official docs: the original `-d "{ encryption_spec: { kms_key: 'projects/PROJECT_ID/locations/LOCATION_ID/keyRings/KMS_KEY_RING/cryptoKeys/KMS_KEY_ID' } }"` used unquoted keys and a single-quoted string, which is not valid JSON. The fields `encryptionSpec.kmsKey` exist in the `InitializeEncryptionSpecRequest` of the Dialogflow `v2` Discovery document.
- The source writes the CX encryption-spec URLs with API version `v2` and host `https://LOCATION_ID-dialogflow.googleapis.com`; copied as written.
- You cannot change encryption key settings for a location once specified. To change a location, create a new project with the selected location and import existing agents.
- Limitations: key rotation is supported, but data re-encryption isn't (re-encrypting previously encrypted data with a new key version isn't supported); the `global` region is not supported; one key should be used per project location; to restore an agent with CMEK enabled, you must choose the Cloud Storage option; existing resources in non-CMEK integrated projects can't be CMEK integrated retroactively (export and restore them in a new project); Vertex AI Agent Builder has some Cloud Key Management Service limitations.
- Revoking access (disable the key version or remove the service account's role) makes encrypted data inaccessible and the service non-operational until reinstated. Caution from the source: if the key is revoked for more than 30 days, the Dialogflow CX data encrypted by that key is lost. Try revocation in a disposable project first.
- Distance line: Cloud KMS / CMEK in general belongs to `gcp-security`.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/cmek (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [security-settings.md](./security-settings.md)
- [export-bq.md](./export-bq.md)
