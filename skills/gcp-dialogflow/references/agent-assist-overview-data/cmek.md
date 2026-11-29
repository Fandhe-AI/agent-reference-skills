---
source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/cmek
---

# Agent Assist customer-managed encryption keys (CMEK)

By default Agent Assist encrypts customer content at rest (Google default encryption). With CMEK in Cloud KMS you control the symmetric key encryption keys (KEKs) that protect your data, including their protection level, location, rotation schedule, usage and access permissions, and cryptographic boundaries, and you can view audit logs and control key lifecycles.

## Signature / Usage

### Prerequisites

Create the CCAI CMEK service account for your project (it is not returned in the create response, but has the format `service-PROJECT_NUMBER@gcp-sa-ccai-cmek.iam.gserviceaccount.com`):

```bash
gcloud beta services identity create --service=dialogflow.googleapis.com --project=PROJECT_ID
```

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

### Configure a key for an Agent Assist location

Use the InitializeEncryptionSpec API before creating any Agent Assist data in that location.

Adapted (not in the official docs): the `-d` body was not valid JSON (unquoted keys, single-quoted strings), so it is rewritten as a single-quoted JSON body with the same `encryption_spec` / `kms_key` fields.

```bash
curl -X POST \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "Content-Type: application/json; charset=utf-8" \
    -d '{ "encryption_spec": { "kms_key": "projects/PROJECT_ID/locations/LOCATION_ID/keyRings/KMS_KEY_RING/cryptoKeys/KMS_KEY_ID" } }' \
    "https://LOCATION_ID-dialogflow.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION_ID/encryptionSpec:initialize"
```

Expected response (a long-running operation):

```json
{
  "name": "projects/PROJECT_ID/locations/LOCATION_ID/operations/OPERATION_ID"
}
```

Check the long-running operation result with GetOperation:

```bash
curl -X GET \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
"https://LOCATION_ID-dialogflow.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION_ID/operations/OPERATION_ID"
```

### Check CMEK settings

```bash
curl -X GET \
  -H "Authorization: Bearer $(gcloud auth print-access-token)" \
  "https://LOCATION_ID-dialogflow.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION_ID/encryptionSpec"
```

## Notes

- Corrected from the official docs: the source request body was `-d "{ encryption_spec: { kms_key: 'projects/PROJECT_ID/locations/LOCATION_ID/keyRings/KMS_KEY_RING/cryptoKeys/KMS_KEY_ID' } }"`, which is not valid JSON.
- Variables for the InitializeEncryptionSpec request: `PROJECT_ID` (your Google Cloud project ID); `LOCATION_ID` (the location you chose to enable CMEK in Agent Assist); `KMS_KEY_RING` (the key ring your KMS key was created in; the location in the key ring, like `projects/PROJECT_ID/locations/LOCATION_ID/keyRings/KMS_KEY_RING`, must match the location where you're enabling CMEK); `KMS_KEY_ID` (the name of your KMS key that will be used to encrypt and decrypt Agent Assist data in the selected location).
- The service-account address above is shown in a `bash` fence in the source; it is an address, not a command.
- Only conversation data at rest in a supported location can be protected with CMEKs. CMEK is available in all Agent Assist locations and for all Agent Assist features in supported locations, including generative AI features. It is not available for features that are disabled in Agent Assist locations and for smart reply.
- When creating or choosing a key, select the location you use for your Agent Assist data, otherwise requests will fail.
- Warning (irreversible): you cannot change encryption key settings for a location once it has been specified. If you already have Agent Assist data for a project in a location, you won't be able to add a CMEK key for that location. Try the setup in a disposable project first.
- Revoke access by disabling the KMS key version or removing the service account's Cloud KMS CryptoKey Encrypter/Decrypter role. The encrypted data then becomes inaccessible and the service is not operational until permissions are reinstated. Warning: if you have revoked the key for more than 30 days, the Agent Assist data encrypted by that key will be lost.
- Distance: Cloud KMS key creation and CMEK in general are covered by `gcp-security`; service accounts and IAM by `gcp-foundation`.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/cmek (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [regionalization.md](./regionalization.md)
- [data-redaction-retention.md](./data-redaction-retention.md)
