---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/pseudonymization
---

# Pseudonymization (tokenization)

Pseudonymization replaces sensitive data values with cryptographically generated tokens (also called tokenization or surrogate replacement). Sensitive Data Protection supports three methods: deterministic encryption using AES-SIV, format preserving encryption (FPE-FFX), and cryptographic hashing (HMAC-SHA-256). Tokens are either one-way (irreversible) or two-way (reversible with the same cryptographic key).

## Signature / Usage

### Token format with a surrogate infoType (AES-SIV and FPE)

```text
SURROGATE_INFOTYPE(SURROGATE_VALUE_LENGTH):SURROGATE_VALUE
```

Example for `1-206-555-0123` with the optional surrogate infoType `NAM_PHONE_NUMB`: the token has the annotation (the surrogate infoType), the character length of the transformed value, and the surrogate (transformed) value. Without a surrogate annotation, the token equals the transformed value.

### Cryptographic hashing output for `1-206-555-0123`

```text
XlTCv8h0GwrCZK+sS0T3Z8txByqnLLkkF4+TviXfeZY=
```

### How tokenization works

1. Sensitive Data Protection selects data to tokenize: an infoType detector match, or entire columns of structured data via record transformations.
2. It encrypts each input value with a cryptographic key (Cloud KMS wrapped, transient, or raw).
3. AES-SIV and cryptographic hashing only: the encrypted value is encoded using base64. For hashing this is the token; for AES-SIV it is the surrogate value.
4. FPE and AES-SIV only: an optional surrogate annotation is prepended.
5. FPE and AES-SIV on structured data only: an optional context tweak from another field changes the scope of the token.
6. The original value is replaced with the de-identified value.

## Options / Props

### Methods compared

|   | **Deterministic encryption using AES-SIV** | **Format preserving encryption** | **Cryptographic hashing** |
|---|---|---|---|
| **Encryption type** | AES-SIV | FPE-FFX | HMAC-SHA-256 |
| **Supported input values** | At least 1 char long; no character set limitations. | At least 2 chars long; must be encoded as ASCII. | Must be a string or an integer value. |
| **Surrogate annotation** | Optional. | Optional. | N/A |
| **Context tweak** | Optional. | Optional. | N/A |
| **Character set and length preserved** | ✗ | ✓ | ✗ |
| **Reversible** | ✓ | ✓ | ✗ |
| **Referential integrity** | ✓ | ✓ | ✓ |

### FPE alphabets (`FfxCommonNativeAlphabet`)

| Alphabet/character set name | Radix | Character list |
|---|---|---|
| `NUMERIC` | `10` | `0123456789` |
| `HEXADECIMAL` | `16` | `0123456789ABCDEF` |
| `UPPER_CASE_ALPHA_NUMERIC` | `36` | `0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ` |
| `ALPHA_NUMERIC` | `62` | `0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz` |
| - | `95` | ``0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz~`!@#$%^&*()_-+={[}]\|\:;"'<,>.?/`` |

## Notes

- FPE alphabet: specify one of the four enumerated values above, a radix value (the minimum radix `2` results in an alphabet of just `0` and `1`; the maximum radix `95` includes all numeric, upper-case alpha, lower-case alpha and symbol characters), or the exact characters to use (for example `1234567890-*` gives a surrogate value made of numbers, hyphens and asterisks).
- Cryptographic keys: a Cloud KMS wrapped cryptographic key (a 128-, 192-, or 256-bit data key that you provide, wrapped (encrypted) with a key encryption key stored in Cloud KMS) is the most secure type and, for maximum security, the preferred method. Cloud KMS keeps the key encryption key, not the wrapped key: the wrapped key is the `ciphertext` that the Cloud KMS `encrypt` method returns to you ([create-wrapped-key.md](./create-wrapped-key.md)). Store that `ciphertext` and the resource name of the Cloud KMS key, and send them in every de-identify and re-identify request (in the request itself or in the template it references) as `kmsWrapped.wrappedKey` and `kmsWrapped.cryptoKeyName` (both "Required." in `GooglePrivacyDlpV2KmsWrappedCryptoKey`). A transient cryptographic key is generated at de-identification time and then discarded; it only keeps integrity per API request, so do not use it if you need integrity across more than one API request or plan to re-identify. An unwrapped cryptographic key is a raw base64-encoded 128-, 192-, or 256-bit key inside the de-identification request; because of the risk of accidentally leaking the key it is not recommended; it can be useful for testing, but for production workloads a Cloud KMS wrapped cryptographic key is recommended. Options: `CryptoKey` (https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/organizations.deidentifyTemplates#cryptokey).
- Corrected from the official docs: the source says of Cloud KMS wrapped keys "These kinds of keys are stored in Cloud KMS for later re-identification." Cloud KMS stores the key encryption key, not the wrapped key. `GooglePrivacyDlpV2CryptoKey` in the DLP v2 Discovery document (`dlp.v2.json`) describes the data encryption key "as opposed to a key encryption key (KEK) stored by Cloud Key Management Service (Cloud KMS)". The Cloud KMS `encrypt` method returns the wrapped key as `ciphertext` in `EncryptResponse` (`cloudkms.v1.json`), and the Create a wrapped key page says "Note the value of `ciphertext` in the response. That is your wrapped key." `GooglePrivacyDlpV2KmsWrappedCryptoKey` requires `wrappedKey` ("Required. The wrapped data crypto key.") and `cryptoKeyName` in each request. The Cloud KMS envelope encryption page says "use a KEK to wrap the DEK, and then store the encrypted data and the wrapped DEK. The KEK never leaves Cloud KMS." (https://docs.cloud.google.com/kms/docs/envelope-encryption, retrieved 2026-11-29).
- The character list in the radix `95` row (as in the source, and as the allowed characters of `customAlphabet` in `GooglePrivacyDlpV2CryptoReplaceFfxFpeConfig`) has 94 characters; of the 95 printable US-ASCII characters (0x20 to 0x7E), the space is the one it does not contain. The DLP v2 Discovery document gives the range of both `customAlphabet` (number of characters) and `radix` as [2, 95].
- Context tweaks in the DLP API are named `context`: see `CryptoReplaceFfxFpeConfig` (format preserving encryption), `CryptoDeterministicConfig` (deterministic encryption using AES-SIV) and `DateShiftConfig` (date shifting). A context tweak changes the scope in which the same input gets the same output; it does not make outputs unique across different context values.
- Corrected from the official docs: the source says "You can specify any column as a context tweak, but to guarantee that each de-identified value is unique, specify a column for which every value is unique." A unique context column only means that each row is transformed with a different tweak; values transformed with different tweaks can still collide, because the output keeps the format and size of the input (for example, a two-digit input with the `NUMERIC` alphabet has only 100 possible outputs, so 101 rows can't all get different values). Don't use the de-identified values as a primary key or join key on the assumption that they are unique.
- Context tweak example in the source (FPE-FFX of `patient_id`, no surrogate annotations): by default both instances of patient ID "43789" are de-identified to "47222", so referential integrity spans the entire dataset; with `icd10_codes` as the context tweak, the same patient is consistent within the same `icd10_codes` value only (rows with identical `patient_id` and `icd10_codes` both become 29460); with `record_id` as the context tweak, each de-identified `patient_id` in the source's example table is different ("each de-identified `patient_id` value in the table is now unique") and referential integrity between `patient_id` and `icd10_codes` values is severed.
- Common use cases listed in the source: preserve referential integrity across analytical datasets (consistent tokens so tables can be joined and aggregated in BigQuery); reduce compliance and audit scope (format-preserving tokens for credit card numbers and PII to narrow PCI DSS or HIPAA boundaries); safeguard test and development environments (replicate production databases with tokenized fields); enable secure reversibility for authorized workflows (two-way encryption such as AES-SIV or FPE with keys protected by Cloud Key Management Service so only authenticated and privileged backend services can de-tokenize); enforce irreversible data masking with one-way HMAC-SHA-256 digests.
- A surrogate annotation is required to re-identify unstructured data that was de-identified using FPE or AES-SIV; it is optional for a column of structured data with a `RecordTransformation`. A context tweak used at de-identification is also required to reverse it.
- Re-identification of two-way tokens needs the original cryptographic key, the entire output value including surrogate annotation, and any context tweak.
- FPE: ensure both the original values and the alphabet size (radix) are long enough to prevent reverse engineering. Where the number of possible strings is small, increase the radix or use a context tweak. FPE provides fewer security guarantees than other deterministic encryption such as AES-SIV because it lacks authentication and an initialization vector; AES-SIV is recommended for tokenization unless length and character set preservation are strict requirements (for example, backward compatibility with a legacy data system).
- Cryptographic hashing creates a one-way token that can't be reversed. The input value is hashed using HMAC-SHA-256 with a cryptographic key and then encoded using base64, so the de-identified value is always a uniform length: the base64 encoding of a 32-byte HMAC-SHA-256 output (44 characters with padding, as in the example output above). The output length does not depend on the key size; the key must be either 32 or 64 bytes (`GooglePrivacyDlpV2CryptoHashConfig` in the DLP v2 Discovery document `dlp.v2.json`).
- Corrected from the official docs: the source says "The de-identified value is always a uniform length, depending on the size of the key." HMAC outputs the result of the hash function H (RFC 2104, section 2: "L the byte-length of hash outputs"; https://www.rfc-editor.org/rfc/rfc2104.txt, retrieved 2026-11-29), and the SHA-256 output is 32 bytes (RFC 4634 defines `SHA256HashSize = 32`; https://www.rfc-editor.org/rfc/rfc4634.txt, retrieved 2026-11-29), whatever the key length. Both official example outputs, `XlTCv8h0GwrCZK+sS0T3Z8txByqnLLkkF4+TviXfeZY=` on this page and `L7k0BHmF1ha5U3NfGykjro4xWi1MPVQPjhMAZbSV9mM=` in `GooglePrivacyDlpV2CryptoHashConfig`, are 44 base64 characters that decode to 32 bytes.
- Using Cloud KMS for cryptographic operations incurs charges; Cloud HSM or Cloud EKM keys consume Cloud KMS quota on the project that contains the key, while a software Cloud KMS key used with Sensitive Data Protection has no quota values.
- The context tweak table example is used only to illustrate how tweaks work and is not a best practice for using Sensitive Data Protection.
- Distance: Cloud KMS, CMEK and key management are covered by `gcp-security`.
- Name: Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP); the API stays `dlp.googleapis.com`.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/pseudonymization (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-wrapped-key.md](./create-wrapped-key.md)
- [concepts-date-shifting.md](./concepts-date-shifting.md)
- [concepts-bucketing.md](./concepts-bucketing.md)
