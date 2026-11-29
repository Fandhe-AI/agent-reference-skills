---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/create-wrapped-key
---

# Create a Cloud KMS wrapped key

Use Cloud KMS to create a wrapped key for `deidentify` and `reidentify` requests to the Cloud Data Loss Prevention API of Sensitive Data Protection. Using a cryptographic key to de-identify and re-identify content is called pseudonymization (or tokenization). The steps take 5 to 10 minutes excluding the Before you begin steps.

## Signature / Usage

### Required roles

To create a wrapped AES key, the source asks your administrator to grant you Cloud KMS Admin (`roles/cloudkms.admin`) and Cloud KMS CryptoKey Encrypter (`roles/cloudkms.cryptoKeyEncrypter`) on the project; custom roles or other predefined roles might also give the required permissions.

### Create a key ring and a key

The key must be stored in `global` or in the same region that you use for your Sensitive Data Protection requests, otherwise the requests fail. This procedure uses `global`; to use a region such as `us-west1`, replace `global`.

```bash
gcloud kms keyrings create "dlp-keyring" \
    --location "global"
```

```bash
gcloud kms keys create "dlp-key" \
    --location "global" \
    --keyring "dlp-keyring" \
    --purpose "encryption"
```

```bash
gcloud kms keys list \
    --location "global" \
    --keyring "dlp-keyring"
```

The `NAME` value in the output is the full resource name of the Cloud KMS key, which the de-identify and re-identify requests require.

### Create a base64-encoded AES key

Create a 128-, 192-, or 256-bit AES key. This command creates a 256-bit key in the current directory (`aes_key.bin`):

```bash
openssl rand -out "./aes_key.bin" 32
```

Encode the AES key as a base64 string:

```bash
base64 -i ./aes_key.bin
```

### Wrap the AES key using the Cloud KMS key

Send this request to the Cloud KMS API `projects.locations.keyRings.cryptoKeys.encrypt` method (https://docs.cloud.google.com/kms/docs/reference/rest/v1/projects.locations.keyRings.cryptoKeys/encrypt). Replace `PROJECT_ID` with your project ID and `BASE64_ENCODED_AES_KEY` with the base64 string from the previous step.

```bash
curl "https://cloudkms.googleapis.com/v1/projects/PROJECT_ID/locations/global/keyRings/dlp-keyring/cryptoKeys/dlp-key:encrypt" \
    --request "POST" \
    --header "Authorization:Bearer $(gcloud auth application-default print-access-token)" \
    --header "content-type: application/json" \
    --data "{\"plaintext\": \"BASE64_ENCODED_AES_KEY\"}"
```

The response is similar to the following. The value of `ciphertext` is your wrapped key. Cloud KMS keeps the key encryption key (`dlp-key`), not this value: store the `ciphertext` together with the key's resource name (the `NAME` value above), because each de-identify and re-identify request sends them as `kmsWrapped.wrappedKey` and `kmsWrapped.cryptoKeyName` (in the request itself or in the template it references).

Adapted (not in the official docs): the HTML markup `<var>PROJECT_ID</var>` in `name` is replaced with the plain placeholder `PROJECT_ID`.

```json
{
  "name": "projects/PROJECT_ID/locations/global/keyRings/dlp-keyring/cryptoKeys/dlp-key/cryptoKeyVersions/1",
  "ciphertext": "CiQAYuuIGo5DVaqdE0YLioWxEhC8LbTmq7Uy2G3qOJlZB7WXBw0SSQAjdwP8ZusZJ3Kr8GD9W0vaFPMDksmHEo6nTDaW/j5sSYpHa1ym2JHk+lUgkC3Zw5bXhfCNOkpXUdHGZKou1893O8BDby/82HY=",
  "ciphertextCrc32c": "901327763",
  "protectionLevel": "SOFTWARE"
}
```

## Notes

- The source's `gcloud kms keys list` output for this key shows `NAME: projects/PROJECT_ID/locations/global/keyRings/dlp-keyring/cryptoKeys/dlp-key` (written with `<var>` markup in the source), `PURPOSE: ENCRYPT_DECRYPT`, `ALGORITHM: GOOGLE_SYMMETRIC_ENCRYPTION`, `PROTECTION_LEVEL: SOFTWARE`, `LABELS:` (empty), `PRIMARY_ID: 1` and `PRIMARY_STATE: ENABLED`; the output block itself is left out here.
- Corrected from the official docs: the JSON response in the source writes `"name": "projects/<var>PROJECT_ID</var>/locations/global/keyRings/dlp-keyring/cryptoKeys/dlp-key/cryptoKeyVersions/1",`; the `<var>` markup is HTML from the rendered page, and the source states "In this output, `PROJECT_ID` is the ID of your project.", so the plain placeholder `PROJECT_ID` is used.
- What Cloud KMS Admin (`roles/cloudkms.admin`) opens: per the IAM role reference (https://docs.cloud.google.com/iam/docs/roles-permissions/cloudkms#cloudkms.admin), it gives access to Cloud KMS resources other than restricted resource types and cryptographic operations, and its permissions include `cloudkms.cryptoKeyVersions.destroy`, `cloudkms.keyRings.delete` and `cloudkms.cryptoKeys.setIamPolicy`.
- Cloud KMS operations incur charges (https://cloud.google.com/kms/pricing). A Cloud HSM or Cloud EKM key consumes Cloud KMS quota on the project that contains the key; a software Cloud KMS key used with Sensitive Data Protection has no quota values.
- The `openssl` and `base64` commands are one way to create and encode the AES key; the source notes there are many other ways.
- Source warning: don't use the example base64 key shown in the source to protect actual sensitive workloads; because it is shared, it is not safe. The example output is omitted here.
- `wrappedKey` ("Required. The wrapped data crypto key.") and `cryptoKeyName` ("Required. The resource name of the KMS CryptoKey to use for unwrapping.") are both required in `GooglePrivacyDlpV2KmsWrappedCryptoKey` (DLP v2 Discovery document `dlp.v2.json`). The Cloud KMS envelope encryption page has you "store the encrypted data and the wrapped DEK" and says "The KEK never leaves Cloud KMS." (https://docs.cloud.google.com/kms/docs/envelope-encryption, retrieved 2026-11-29).
- The local `aes_key.bin` and its base64 string are an unwrapped (raw) key; for production workloads, use the Cloud KMS wrapped key (the `ciphertext`) instead of an unwrapped key.
- The source's end-to-end example of wrapping, tokenizing and re-identifying is https://docs.cloud.google.com/sensitive-data-protection/docs/inspect-sensitive-text-de-identify.
- Distance: Cloud KMS in general (key rings, HSM, EKM, CMEK) is covered by `gcp-security`.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/create-wrapped-key (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [pseudonymization.md](./pseudonymization.md)
- [concepts-date-shifting.md](./concepts-date-shifting.md)
