---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/payment-cryptography/service/2021-09-14/payment-cryptography-2021-09-14.json
---

# Payment Cryptography Control Plane data types (payment-cryptography)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `payment-cryptography`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/payment-cryptography/service/2021-09-14/payment-cryptography-2021-09-14.json#L3952-L3962 (shape `MpaOperation`, lines 3952-3962 of the model file, verbatim):

```json
    "com.amazonaws.paymentcryptography#MpaOperation": {
      "type": "enum",
      "members": {
        "IMPORT_ROOT_PUBLIC_KEY_CERTIFICATE": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "IMPORT_ROOT_PUBLIC_KEY_CERTIFICATE"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action.<br>This exception is thrown when the caller lacks the necessary IAM permissions to perform the requested operation. Verify that your IAM policy includes the required permissions for the specific Amazon Web Services Payment Cryptography action you're attempting.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Alias

- Kind: structure
- Contains information about an alias.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AliasName` | string | yes | length 7..256; pattern `^alias/[a-zA-Z0-9/_-]+$` | A friendly name that you can use to refer to a key. The value must begin with `alias/`.<br>Important:<br>Do not include confidential or sensitive information in this field. This field may be displayed in plaintext in CloudTrail logs and other output. |
| `KeyArn` | string | no | length 70..150; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:key/[0-9a-zA-Z]{16,64}$` | The `KeyARN` of the key associated with the alias. |

### As2805KeyVariant

- Kind: enum

| Value | Description |
|---|---|
| `TERMINAL_MAJOR_KEY_VARIANT_00` |  |
| `PIN_ENCRYPTION_KEY_VARIANT_28` |  |
| `MESSAGE_AUTHENTICATION_KEY_VARIANT_24` |  |
| `DATA_ENCRYPTION_KEY_VARIANT_22` |  |

### AssociationState

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `UPDATE_PENDING` |  |
| `DELETE_PENDING` |  |

### CertificateSubjectType

- Kind: structure
- The metadata used to create the certificate signing request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CommonName` | string | yes | length 1..64; pattern `^[^\[;\]<>\u0080-\uFFFF]+$` | The name you provide to create the certificate signing request. |
| `OrganizationUnit` | string | no | length 1..64; pattern `^[^\[;\]<>\u0080-\uFFFF]+$` | The organization unit you provide to create the certificate signing request. |
| `Organization` | string | no | length 1..64; pattern `^[^\[;\]<>\u0080-\uFFFF]+$` | The organization you provide to create the certificate signing request. |
| `City` | string | no | length 1..128; pattern `^[^\[;\]<>\u0080-\uFFFF]+$` | The city you provide to create the certificate signing request. |
| `Country` | string | no | length 2..2; pattern `^[A-Za-z]+$` | The country you provide to create the certificate signing request. |
| `StateOrProvince` | string | no | length 1..128; pattern `^[^\[;\]<>\u0080-\uFFFF]+$` | The state or province you provide to create the certificate signing request. |
| `EmailAddress` | string | no | length 1..128; pattern `` ^[a-zA-Z0-9.!#$%&'*+/=?^_`{\|}~-]+@[a-zA-Z0-9-]+(?:\.[a-zA-Z0-9-]+)*$ `` | The email address you provide to create the certificate signing request. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- This request can cause an inconsistent state for the resource.<br>The requested operation conflicts with the current state of the resource. For example, attempting to delete a key that is currently being used, or trying to create a resource that already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### DeriveKeyUsage

- Kind: enum

| Value | Description |
|---|---|
| `TR31_B0_BASE_DERIVATION_KEY` |  |
| `TR31_C0_CARD_VERIFICATION_KEY` |  |
| `TR31_D0_SYMMETRIC_DATA_ENCRYPTION_KEY` |  |
| `TR31_E0_EMV_MKEY_APP_CRYPTOGRAMS` |  |
| `TR31_E1_EMV_MKEY_CONFIDENTIALITY` |  |
| `TR31_E2_EMV_MKEY_INTEGRITY` |  |
| `TR31_E4_EMV_MKEY_DYNAMIC_NUMBERS` |  |
| `TR31_E5_EMV_MKEY_CARD_PERSONALIZATION` |  |
| `TR31_E6_EMV_MKEY_OTHER` |  |
| `TR31_K0_KEY_ENCRYPTION_KEY` |  |
| `TR31_K1_KEY_BLOCK_PROTECTION_KEY` |  |
| `TR31_M3_ISO_9797_3_MAC_KEY` |  |
| `TR31_M1_ISO_9797_1_MAC_KEY` |  |
| `TR31_M6_ISO_9797_5_CMAC_KEY` |  |
| `TR31_M7_HMAC_KEY` |  |
| `TR31_P0_PIN_ENCRYPTION_KEY` |  |
| `TR31_P1_PIN_GENERATION_KEY` |  |
| `TR31_V1_IBM3624_PIN_VERIFICATION_KEY` |  |
| `TR31_V2_VISA_PIN_VERIFICATION_KEY` |  |

### DiffieHellmanDerivationData

- Kind: union
- The shared information used when deriving a key using ECDH.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SharedInformation` | string | no | length 2..2048; pattern `^(?:[0-9a-fA-F][0-9a-fA-F])+$` | A string containing information that binds the ECDH derived key to the two parties involved or to the context of the key.<br>It may include details like identities of the two parties deriving the key, context of the operation, session IDs, and optionally a nonce. It must not contain zero bytes. It is not recommended to reuse shared information for multiple ECDH key derivations, as it could result in derived key material being the same across different derivations. |

### ExportAs2805KeyCryptogram

- Kind: structure
- Parameter information for key material export using AS2805 key cryptogram format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WrappingKeyIdentifier` | string | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` |  |
| `As2805KeyVariant` | [As2805KeyVariant](shapes-1.md#as2805keyvariant) | yes |  | The cryptographic usage of the key under export. |

### ExportAttributes

- Kind: structure
- The attributes for IPEK generation during export.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExportDukptInitialKey` | [ExportDukptInitialKey](shapes-1.md#exportdukptinitialkey) | no |  | Parameter information for IPEK export. |
| `KeyCheckValueAlgorithm` | [KeyCheckValueAlgorithm](shapes-1.md#keycheckvaluealgorithm) | no |  | The algorithm that Amazon Web Services Payment Cryptography uses to calculate the key check value (KCV). It is used to validate the key integrity. Specify KCV for IPEK export only.<br>For TDES keys, the KCV is computed by encrypting 8 bytes, each with value of zero, with the key to be checked and retaining the 3 highest order bytes of the encrypted result. For AES keys, the KCV is computed using a CMAC algorithm where the input data is 16 bytes of zero and retaining the 3 highest order bytes of the encrypted result. For HMAC keys, the KCV is computed using the hash selected at key creation on a zero-length message, taking the leftmost 3 bytes. |

### ExportDiffieHellmanTr31KeyBlock

- Kind: structure
- Key derivation parameter information for key material export using asymmetric ECDH key exchange method.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrivateKeyIdentifier` | string | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `keyARN` of the asymmetric ECC key created within Amazon Web Services Payment Cryptography. |
| `CertificateAuthorityPublicKeyIdentifier` | string | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `keyARN` of the CA that signed the `PublicKeyCertificate` for the client's receiving ECC key pair. |
| `PublicKeyCertificate` | string | yes | length 1..32768; pattern `^[^\[;\]<>]+$` | The public key certificate of the client's receiving ECC key pair, in PEM format (base64 encoded), to use for ECDH key derivation. |
| `DeriveKeyAlgorithm` | [SymmetricKeyAlgorithm](shapes-1.md#symmetrickeyalgorithm) | yes |  | The key algorithm of the shared derived ECDH key. |
| `KeyDerivationFunction` | [KeyDerivationFunction](shapes-1.md#keyderivationfunction) | yes |  | The key derivation function to use when deriving a key using ECDH. |
| `KeyDerivationHashAlgorithm` | [KeyDerivationHashAlgorithm](shapes-1.md#keyderivationhashalgorithm) | yes |  | The hash type to use when deriving a key using ECDH. |
| `DerivationData` | [DiffieHellmanDerivationData](shapes-1.md#diffiehellmanderivationdata) | yes |  | The shared information used when deriving a key using ECDH. |
| `KeyBlockHeaders` | [KeyBlockHeaders](shapes-1.md#keyblockheaders) | no |  |  |

### ExportDukptInitialKey

- Kind: structure
- Parameter information for IPEK generation during export.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeySerialNumber` | string | yes | length 20..24; pattern `^[0-9A-F]{20}$\|^[0-9A-F]{24}$` | The KSN for IPEK generation using DUKPT.<br>KSN must be padded before sending to Amazon Web Services Payment Cryptography. KSN hex length should be 20 for a TDES_2KEY key or 24 for an AES key. |

### ExportKeyCryptogram

- Kind: structure
- Parameter information for key material export using asymmetric RSA wrap and unwrap key exchange method.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateAuthorityPublicKeyIdentifier` | string | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `KeyARN` of the certificate chain that signs the wrapping key certificate during RSA wrap and unwrap key export. |
| `WrappingKeyCertificate` | string | yes | length 1..32768; pattern `^[^\[;\]<>]+$` | The wrapping key certificate in PEM format (base64 encoded). Amazon Web Services Payment Cryptography uses this certificate to wrap the key under export. |
| `WrappingSpec` | [WrappingKeySpec](shapes-1.md#wrappingkeyspec) | no |  | The wrapping spec for the key under export. |

### ExportKeyMaterial

- Kind: union
- Parameter information for key material export from Amazon Web Services Payment Cryptography using TR-31 or TR-34 or RSA wrap and unwrap key exchange method.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Tr31KeyBlock` | [ExportTr31KeyBlock](shapes-1.md#exporttr31keyblock) | no |  | Parameter information for key material export using symmetric TR-31 key exchange method. |
| `Tr34KeyBlock` | [ExportTr34KeyBlock](shapes-1.md#exporttr34keyblock) | no |  | Parameter information for key material export using the asymmetric TR-34 key exchange method. |
| `KeyCryptogram` | [ExportKeyCryptogram](shapes-1.md#exportkeycryptogram) | no |  | Parameter information for key material export using asymmetric RSA wrap and unwrap key exchange method |
| `DiffieHellmanTr31KeyBlock` | [ExportDiffieHellmanTr31KeyBlock](shapes-1.md#exportdiffiehellmantr31keyblock) | no |  | Key derivation parameter information for key material export using asymmetric ECDH key exchange method. |
| `As2805KeyCryptogram` | [ExportAs2805KeyCryptogram](shapes-1.md#exportas2805keycryptogram) | no |  | Parameter information for key material export using AS2805 key cryptogram format. |

### ExportTr31KeyBlock

- Kind: structure
- Parameter information for key material export using symmetric TR-31 key exchange method.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WrappingKeyIdentifier` | string | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `KeyARN` of the the wrapping key. This key encrypts or wraps the key under export for TR-31 key block generation. |
| `KeyBlockHeaders` | [KeyBlockHeaders](shapes-1.md#keyblockheaders) | no |  | Optional metadata for export associated with the key material. This data is signed but transmitted in clear text. |

### ExportTr34KeyBlock

- Kind: structure
- Parameter information for key material export using the asymmetric TR-34 key exchange method.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateAuthorityPublicKeyIdentifier` | string | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `KeyARN` of the certificate chain that signs the wrapping key certificate during TR-34 key export. |
| `WrappingKeyCertificate` | string | yes | length 1..32768; pattern `^[^\[;\]<>]+$` | The `KeyARN` of the wrapping key certificate. Amazon Web Services Payment Cryptography uses this certificate to wrap the key under export. |
| `ExportToken` | string | no | pattern `^(export-token-[0-9a-zA-Z]{16,64})?$`; model default `""` | The export token to initiate key export from Amazon Web Services Payment Cryptography. It also contains the signing key certificate that will sign the wrapped key during TR-34 key block generation. Call [GetParametersForExport](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_GetParametersForExport.html) to receive an export token. It expires after 30 days. You can use the same export token to export multiple keys from the same service account. |
| `SigningKeyIdentifier` | string | no | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | Key Identifier used for signing the export key |
| `SigningKeyCertificate` | string | no | length 1..32768; pattern `^[^\[;\]<>]+$` | The certificate used to sign the TR-34 key block. |
| `KeyBlockFormat` | [Tr34KeyBlockFormat](shapes-1.md#tr34keyblockformat) | yes |  | The format of key block that Amazon Web Services Payment Cryptography will use during key export. |
| `RandomNonce` | string | no | length 16..32; pattern `^(?:[0-9a-fA-F][0-9a-fA-F])+$` | A random number value that is unique to the TR-34 key block generated using 2 pass. The operation will fail, if a random nonce value is not provided for a TR-34 key block generated using 2 pass. |
| `KeyBlockHeaders` | [KeyBlockHeaders](shapes-1.md#keyblockheaders) | no |  | Optional metadata for export associated with the key material. This data is signed but transmitted in clear text. |

### ImportAs2805KeyCryptogram

- Kind: structure
- Parameter information for key material import using AS2805 key cryptogram format.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `As2805KeyVariant` | [As2805KeyVariant](shapes-1.md#as2805keyvariant) | yes |  | The cryptographic usage of the key under import. |
| `KeyModesOfUse` | [KeyModesOfUse](shapes-1.md#keymodesofuse) | yes |  |  |
| `KeyAlgorithm` | [KeyAlgorithm](shapes-1.md#keyalgorithm) | yes |  | The key algorithm of the key under import. |
| `Exportable` | boolean | yes |  | Specified whether the key is exportable. This data is immutable after the key is imported. |
| `WrappingKeyIdentifier` | string | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` |  |
| `WrappedKeyCryptogram` | string | yes | length 16..4096; pattern `^[0-9A-F]+$`; sensitive | The wrapped key cryptogram under import. |

### ImportDiffieHellmanTr31KeyBlock

- Kind: structure
- Key derivation parameter information for key material import using asymmetric ECDH key exchange method.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrivateKeyIdentifier` | string | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `keyARN` of the asymmetric ECC key created within Amazon Web Services Payment Cryptography. |
| `CertificateAuthorityPublicKeyIdentifier` | string | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `keyARN` of the CA that signed the `PublicKeyCertificate` for the client's receiving ECC key pair. |
| `PublicKeyCertificate` | string | yes | length 1..32768; pattern `^[^\[;\]<>]+$` | The public key certificate of the client's receiving ECC key pair, in PEM format (base64 encoded), to use for ECDH key derivation. |
| `DeriveKeyAlgorithm` | [SymmetricKeyAlgorithm](shapes-1.md#symmetrickeyalgorithm) | yes |  | The key algorithm of the shared derived ECDH key. |
| `KeyDerivationFunction` | [KeyDerivationFunction](shapes-1.md#keyderivationfunction) | yes |  | The key derivation function to use when deriving a key using ECDH. |
| `KeyDerivationHashAlgorithm` | [KeyDerivationHashAlgorithm](shapes-1.md#keyderivationhashalgorithm) | yes |  | The hash type to use when deriving a key using ECDH. |
| `DerivationData` | [DiffieHellmanDerivationData](shapes-1.md#diffiehellmanderivationdata) | yes |  | The shared information used when deriving a key using ECDH. |
| `WrappedKeyBlock` | string | yes | length 56..9984; pattern `^[0-9a-zA-Z]+$`; sensitive | The ECDH wrapped key block to import. |

### ImportKeyCryptogram

- Kind: structure
- Parameter information for key material import using asymmetric RSA wrap and unwrap key exchange method.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyAttributes` | [KeyAttributes](shapes-1.md#keyattributes) | yes |  |  |
| `Exportable` | boolean | yes |  | Specifies whether the key is exportable from the service. |
| `WrappedKeyCryptogram` | string | yes | length 16..4096; pattern `^[0-9A-F]+$`; sensitive | The RSA wrapped key cryptogram under import. |
| `ImportToken` | string | yes | pattern `^(import-token-[0-9a-zA-Z]{16,64})?$` | The import token that initiates key import using the asymmetric RSA wrap and unwrap key exchange method into AWS Payment Cryptography. It expires after 30 days. You can use the same import token to import multiple keys to the same service account. |
| `WrappingSpec` | [WrappingKeySpec](shapes-1.md#wrappingkeyspec) | no |  | The wrapping spec for the wrapped key cryptogram. |

### ImportKeyMaterial

- Kind: union
- Parameter information for key material import into Amazon Web Services Payment Cryptography using TR-31 or TR-34 or RSA wrap and unwrap key exchange method.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RootCertificatePublicKey` | [RootCertificatePublicKey](shapes-1.md#rootcertificatepublickey) | no |  | Parameter information for root public key certificate import. |
| `TrustedCertificatePublicKey` | [TrustedCertificatePublicKey](shapes-1.md#trustedcertificatepublickey) | no |  | Parameter information for trusted public key certificate import. |
| `Tr31KeyBlock` | [ImportTr31KeyBlock](shapes-1.md#importtr31keyblock) | no |  | Parameter information for key material import using symmetric TR-31 key exchange method. |
| `Tr34KeyBlock` | [ImportTr34KeyBlock](shapes-1.md#importtr34keyblock) | no |  | Parameter information for key material import using the asymmetric TR-34 key exchange method. |
| `KeyCryptogram` | [ImportKeyCryptogram](shapes-1.md#importkeycryptogram) | no |  | Parameter information for key material import using asymmetric RSA wrap and unwrap key exchange method. |
| `DiffieHellmanTr31KeyBlock` | [ImportDiffieHellmanTr31KeyBlock](shapes-1.md#importdiffiehellmantr31keyblock) | no |  | Key derivation parameter information for key material import using asymmetric ECDH key exchange method. |
| `As2805KeyCryptogram` | [ImportAs2805KeyCryptogram](shapes-1.md#importas2805keycryptogram) | no |  | Parameter information for key material import using AS2805 key cryptogram format. |

### ImportTr31KeyBlock

- Kind: structure
- Parameter information for key material import using symmetric TR-31 key exchange method.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WrappingKeyIdentifier` | string | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `KeyARN` of the key that will decrypt or unwrap a TR-31 key block during import. |
| `WrappedKeyBlock` | string | yes | length 56..9984; pattern `^[0-9a-zA-Z]+$`; sensitive | The TR-31 wrapped key block to import. |

### ImportTr34KeyBlock

- Kind: structure
- Parameter information for key material import using the asymmetric TR-34 key exchange method.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateAuthorityPublicKeyIdentifier` | string | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `KeyARN` of the certificate chain that signs the signing key certificate during TR-34 key import. |
| `SigningKeyCertificate` | string | yes | length 1..32768; pattern `^[^\[;\]<>]+$` | The public key component in PEM certificate format of the private key that signs the KDH TR-34 WrappedKeyBlock. |
| `ImportToken` | string | no | pattern `^(import-token-[0-9a-zA-Z]{16,64})?$`; model default `""` | The import token that initiates key import using the asymmetric TR-34 key exchange method into Amazon Web Services Payment Cryptography. It expires after 30 days. You can use the same import token to import multiple keys to the same service account. |
| `WrappingKeyIdentifier` | string | no | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | Key Identifier used for unwrapping the import key |
| `WrappingKeyCertificate` | string | no | length 1..32768; pattern `^[^\[;\]<>]+$` | The certificate used to wrap the TR-34 key block. |
| `WrappedKeyBlock` | string | yes | length 2..9984; pattern `^[0-9A-F]+$`; sensitive | The TR-34 wrapped key block to import. |
| `KeyBlockFormat` | [Tr34KeyBlockFormat](shapes-1.md#tr34keyblockformat) | yes |  | The key block format to use during key import. The only value allowed is `X9_TR34_2012`. |
| `RandomNonce` | string | no | length 16..32; pattern `^(?:[0-9a-fA-F][0-9a-fA-F])+$` | A random number value that is unique to the TR-34 key block generated using 2 pass. The operation will fail, if a random nonce value is not provided for a TR-34 key block generated using 2 pass. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The request processing has failed because of an unknown error, exception, or failure.<br>This indicates a server-side error within the Amazon Web Services Payment Cryptography service. If this error persists, contact support for assistance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Key

- Kind: structure
- Metadata about an Amazon Web Services Payment Cryptography key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyArn` | string | yes | length 70..150; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:key/[0-9a-zA-Z]{16,64}$` | The Amazon Resource Name (ARN) of the key. |
| `KeyAttributes` | [KeyAttributes](shapes-1.md#keyattributes) | yes |  | The role of the key, the algorithm it supports, and the cryptographic operations allowed with the key. This data is immutable after the key is created. |
| `KeyCheckValue` | string | yes | length 4..16; pattern `^[0-9a-fA-F]+$` | The key check value (KCV) is used to check if all parties holding a given key have the same key or to detect that a key has changed. |
| `KeyCheckValueAlgorithm` | [KeyCheckValueAlgorithm](shapes-1.md#keycheckvaluealgorithm) | yes |  | The algorithm that Amazon Web Services Payment Cryptography uses to calculate the key check value (KCV). It is used to validate the key integrity.<br>For TDES keys, the KCV is computed by encrypting 8 bytes, each with value of zero, with the key to be checked and retaining the 3 highest order bytes of the encrypted result. For AES keys, the KCV is computed using a CMAC algorithm where the input data is 16 bytes of zero and retaining the 3 highest order bytes of the encrypted result. For HMAC keys, the KCV is computed using the hash selected at key creation on a zero-length message, taking the leftmost 3 bytes. |
| `Enabled` | boolean | yes |  | Specifies whether the key is enabled. |
| `Exportable` | boolean | yes |  | Specifies whether the key is exportable. This data is immutable after the key is created. |
| `KeyState` | [KeyState](shapes-1.md#keystate) | yes |  | The state of key that is being created or deleted. |
| `KeyOrigin` | [KeyOrigin](shapes-1.md#keyorigin) | yes |  | The source of the key material. For keys created within Amazon Web Services Payment Cryptography, the value is `AWS_PAYMENT_CRYPTOGRAPHY`. For keys imported into Amazon Web Services Payment Cryptography, the value is `EXTERNAL`. |
| `CreateTimestamp` | timestamp | yes |  | The date and time when the key was created. |
| `UsageStartTimestamp` | timestamp | no |  | The date and time after which Amazon Web Services Payment Cryptography will start using the key material for cryptographic operations. |
| `UsageStopTimestamp` | timestamp | no |  | The date and time after which Amazon Web Services Payment Cryptography will stop using the key material for cryptographic operations. |
| `DeletePendingTimestamp` | timestamp | no |  | The date and time after which Amazon Web Services Payment Cryptography will delete the key. This value is present only when `KeyState` is `DELETE_PENDING` and the key is scheduled for deletion. |
| `DeleteTimestamp` | timestamp | no |  | The date and time after which Amazon Web Services Payment Cryptography will delete the key. This value is present only when when the `KeyState` is `DELETE_COMPLETE` and the Amazon Web Services Payment Cryptography key is deleted. |
| `DeriveKeyUsage` | [DeriveKeyUsage](shapes-1.md#derivekeyusage) | no |  | The cryptographic usage of an ECDH derived key as deﬁned in section A.5.2 of the TR-31 spec. |
| `MultiRegionKeyType` | [MultiRegionKeyType](shapes-1.md#multiregionkeytype) | no |  | Indicates whether this key is a Multi-Region key and its role in the Multi-Region key hierarchy.<br>Multi-Region replication keys allow the same key material to be used across multiple Amazon Web Services Regions. This field specifies whether the key is a Primary Region key (PRK) (which can be replicated to other Amazon Web Services Regions) or a Replica Region key (RRK) (which is a copy of a PRK in another Region). For more information, see [Multi-Region key replication](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/keys-multi-region-replication.html). |
| `PrimaryRegion` | string | no | pattern `^[a-z]{2}-[a-z]{1,16}-[0-9]+$` |  |
| `ReplicationStatus` | map<string, [ReplicationStatusType](shapes-1.md#replicationstatustype)> | no |  | Information about the replication status of the key across different Amazon Web Services Regions.<br>This field provides details about the current state of key replication, including any status messages or operational information. It helps track the progress and health of key replication operations. |
| `UsingDefaultReplicationRegions` | boolean | no |  | Indicates whether this key is using the account's default replication regions configuration for [Multi-Region key replication](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/keys-multi-region-replication.html).<br>When set to `true`, the key automatically replicates to the regions specified in the account's default replication settings. When set to `false`, the key has a custom replication configuration that overrides the account defaults. |
| `MpaStatus` | [MpaStatus](shapes-1.md#mpastatus) | no |  | The Multi-Party Approval (MPA) status for the key, if applicable. |

### KeyAlgorithm

- Kind: enum

| Value | Description |
|---|---|
| `TDES_2KEY` |  |
| `TDES_3KEY` |  |
| `AES_128` |  |
| `AES_192` |  |
| `AES_256` |  |
| `HMAC_SHA256` |  |
| `HMAC_SHA384` |  |
| `HMAC_SHA512` |  |
| `HMAC_SHA224` |  |
| `RSA_2048` |  |
| `RSA_3072` |  |
| `RSA_4096` |  |
| `ECC_NIST_P256` |  |
| `ECC_NIST_P384` |  |
| `ECC_NIST_P521` |  |

### KeyAttributes

- Kind: structure
- The role of the key, the algorithm it supports, and the cryptographic operations allowed with the key. This data is immutable after the key is created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyUsage` | [KeyUsage](shapes-1.md#keyusage) | yes |  | The cryptographic usage of an Amazon Web Services Payment Cryptography key as deﬁned in section A.5.2 of the TR-31 spec. |
| `KeyClass` | [KeyClass](shapes-1.md#keyclass) | yes |  | The type of Amazon Web Services Payment Cryptography key to create, which determines the classiﬁcation of the cryptographic method and whether Amazon Web Services Payment Cryptography key contains a symmetric key or an asymmetric key pair. |
| `KeyAlgorithm` | [KeyAlgorithm](shapes-1.md#keyalgorithm) | yes |  | The key algorithm to be use during creation of an Amazon Web Services Payment Cryptography key.<br>For symmetric keys, Amazon Web Services Payment Cryptography supports `AES` and `TDES` algorithms. For asymmetric keys, Amazon Web Services Payment Cryptography supports `RSA` and `ECC_NIST` algorithms. |
| `KeyModesOfUse` | [KeyModesOfUse](shapes-1.md#keymodesofuse) | yes |  | The list of cryptographic operations that you can perform using the key. |

### KeyBlockHeaders

- Kind: structure
- Optional metadata for export associated with the key material. This data is signed but transmitted in clear text.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyModesOfUse` | [KeyModesOfUse](shapes-1.md#keymodesofuse) | no |  |  |
| `KeyExportability` | [KeyExportability](shapes-1.md#keyexportability) | no |  | Specifies subsequent exportability of the key within the key block after it is received by the receiving party. It can be used to further restrict exportability of the key after export from Amazon Web Services Payment Cryptography.<br>When set to `EXPORTABLE`, the key can be subsequently exported by the receiver under a KEK using TR-31 or TR-34 key block export only. When set to `NON_EXPORTABLE`, the key cannot be subsequently exported by the receiver. When set to `SENSITIVE`, the key can be exported by the receiver under a KEK using TR-31, TR-34, RSA wrap and unwrap cryptogram or using a symmetric cryptogram key export method. For further information refer to [ANSI X9.143-2022](https://webstore.ansi.org/standards/ascx9/ansix91432022). |
| `KeyVersion` | string | no | length 2..2; pattern `^[0-9A-Z]{2}+$` | Parameter used to indicate the version of the key carried in the key block or indicate the value carried in the key block is a component of a key. |
| `OptionalBlocks` | map<string, string> | no |  | Parameter used to indicate the type of optional data in key block headers. Refer to [ANSI X9.143-2022](https://webstore.ansi.org/standards/ascx9/ansix91432022) for information on allowed data type for optional blocks.<br>Optional block character limit is 112 characters. For each optional block, 2 characters are reserved for optional block ID and 2 characters reserved for optional block length. More than one optional blocks can be included as long as the combined length does not increase 112 characters. |

### KeyCheckValueAlgorithm

- Kind: enum

| Value | Description |
|---|---|
| `CMAC` |  |
| `ANSI_X9_24` |  |
| `HMAC` |  |
| `SHA_1` |  |

### KeyClass

- Kind: enum

| Value | Description |
|---|---|
| `SYMMETRIC_KEY` |  |
| `ASYMMETRIC_KEY_PAIR` |  |
| `PRIVATE_KEY` |  |
| `PUBLIC_KEY` |  |

### KeyDerivationFunction

- Kind: enum

| Value | Description |
|---|---|
| `NIST_SP800` |  |
| `ANSI_X963` |  |

### KeyDerivationHashAlgorithm

- Kind: enum

| Value | Description |
|---|---|
| `SHA_256` |  |
| `SHA_384` |  |
| `SHA_512` |  |

### KeyExportability

- Kind: enum

| Value | Description |
|---|---|
| `EXPORTABLE` |  |
| `NON_EXPORTABLE` |  |
| `SENSITIVE` |  |

### KeyMaterialType

- Kind: enum

| Value | Description |
|---|---|
| `TR34_KEY_BLOCK` |  |
| `TR31_KEY_BLOCK` |  |
| `ROOT_PUBLIC_KEY_CERTIFICATE` |  |
| `TRUSTED_PUBLIC_KEY_CERTIFICATE` |  |
| `KEY_CRYPTOGRAM` |  |

### KeyModesOfUse

- Kind: structure
- The list of cryptographic operations that you can perform using the key. The modes of use are deﬁned in section A.5.3 of the TR-31 spec.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Encrypt` | primitiveboolean | no | model default `false` | Speciﬁes whether an Amazon Web Services Payment Cryptography key can be used to encrypt data. |
| `Decrypt` | primitiveboolean | no | model default `false` | Speciﬁes whether an Amazon Web Services Payment Cryptography key can be used to decrypt data. |
| `Wrap` | primitiveboolean | no | model default `false` | Speciﬁes whether an Amazon Web Services Payment Cryptography key can be used to wrap other keys. |
| `Unwrap` | primitiveboolean | no | model default `false` | Speciﬁes whether an Amazon Web Services Payment Cryptography key can be used to unwrap other keys. |
| `Generate` | primitiveboolean | no | model default `false` | Speciﬁes whether an Amazon Web Services Payment Cryptography key can be used to generate and verify other card and PIN verification keys. |
| `Sign` | primitiveboolean | no | model default `false` | Speciﬁes whether an Amazon Web Services Payment Cryptography key can be used for signing. |
| `Verify` | primitiveboolean | no | model default `false` | Speciﬁes whether an Amazon Web Services Payment Cryptography key can be used to verify signatures. |
| `DeriveKey` | primitiveboolean | no | model default `false` | Speciﬁes whether an Amazon Web Services Payment Cryptography key can be used to derive new keys. |
| `NoRestrictions` | primitiveboolean | no | model default `false` | Speciﬁes whether an Amazon Web Services Payment Cryptography key has no special restrictions other than the restrictions implied by `KeyUsage`. |

### KeyOrigin

- Kind: enum
- Defines the source of a key

| Value | Description |
|---|---|
| `EXTERNAL` |  |
| `AWS_PAYMENT_CRYPTOGRAPHY` |  |

### KeyReplicationState

- Kind: enum
- Defines the replication state of a key

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `DELETE_IN_PROGRESS` |  |
| `FAILED` |  |
| `SYNCHRONIZED` |  |

### KeyState

- Kind: enum
- Defines the state of a key

| Value | Description |
|---|---|
| `CREATE_IN_PROGRESS` |  |
| `CREATE_COMPLETE` |  |
| `DELETE_PENDING` |  |
| `DELETE_COMPLETE` |  |

### KeySummary

- Kind: structure
- Metadata about an Amazon Web Services Payment Cryptography key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyArn` | string | yes | length 70..150; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:key/[0-9a-zA-Z]{16,64}$` | The Amazon Resource Name (ARN) of the key. |
| `KeyState` | [KeyState](shapes-1.md#keystate) | yes |  | The state of an Amazon Web Services Payment Cryptography that is being created or deleted. |
| `KeyAttributes` | [KeyAttributes](shapes-1.md#keyattributes) | yes |  | The role of the key, the algorithm it supports, and the cryptographic operations allowed with the key. This data is immutable after the key is created. |
| `KeyCheckValue` | string | yes | length 4..16; pattern `^[0-9a-fA-F]+$` | The key check value (KCV) is used to check if all parties holding a given key have the same key or to detect that a key has changed. |
| `Exportable` | boolean | yes |  | Specifies whether the key is exportable. This data is immutable after the key is created. |
| `Enabled` | boolean | yes |  | Specifies whether the key is enabled. |
| `MultiRegionKeyType` | [MultiRegionKeyType](shapes-1.md#multiregionkeytype) | no |  | Indicates whether this key is a Multi-Region key and its role in the Multi-Region key hierarchy.<br>Multi-Region replication keys allow the same key material to be used across multiple Amazon Web Services Regions. This field specifies whether the key is a Primary Region key (PRK) (which can be replicated to other Amazon Web Services Regions) or a Replica Region key (RRK) (which is a copy of a PRK in another Region). For more information, see [Multi-Region key replication](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/keys-multi-region-replication.html). |
| `PrimaryRegion` | string | no | pattern `^[a-z]{2}-[a-z]{1,16}-[0-9]+$` |  |

### KeyUsage

- Kind: enum

| Value | Description |
|---|---|
| `TR31_B0_BASE_DERIVATION_KEY` |  |
| `TR31_C0_CARD_VERIFICATION_KEY` |  |
| `TR31_D0_SYMMETRIC_DATA_ENCRYPTION_KEY` |  |
| `TR31_D1_ASYMMETRIC_KEY_FOR_DATA_ENCRYPTION` |  |
| `TR31_E0_EMV_MKEY_APP_CRYPTOGRAMS` |  |
| `TR31_E1_EMV_MKEY_CONFIDENTIALITY` |  |
| `TR31_E2_EMV_MKEY_INTEGRITY` |  |
| `TR31_E4_EMV_MKEY_DYNAMIC_NUMBERS` |  |
| `TR31_E5_EMV_MKEY_CARD_PERSONALIZATION` |  |
| `TR31_E6_EMV_MKEY_OTHER` |  |
| `TR31_K0_KEY_ENCRYPTION_KEY` |  |
| `TR31_K1_KEY_BLOCK_PROTECTION_KEY` |  |
| `TR31_K3_ASYMMETRIC_KEY_FOR_KEY_AGREEMENT` |  |
| `TR31_M0_ISO_16609_MAC_KEY` |  |
| `TR31_M3_ISO_9797_3_MAC_KEY` |  |
| `TR31_M1_ISO_9797_1_MAC_KEY` |  |
| `TR31_M6_ISO_9797_5_CMAC_KEY` |  |
| `TR31_M7_HMAC_KEY` |  |
| `TR31_P0_PIN_ENCRYPTION_KEY` |  |
| `TR31_P1_PIN_GENERATION_KEY` |  |
| `TR31_S0_ASYMMETRIC_KEY_FOR_DIGITAL_SIGNATURE` |  |
| `TR31_V1_IBM3624_PIN_VERIFICATION_KEY` |  |
| `TR31_V2_VISA_PIN_VERIFICATION_KEY` |  |
| `TR31_K2_TR34_ASYMMETRIC_KEY` |  |
| `TR31_11_ZKA_MASTER_KEY` |  |

### MpaOperation

- Kind: enum

| Value | Description |
|---|---|
| `IMPORT_ROOT_PUBLIC_KEY_CERTIFICATE` |  |

### MpaStatus

- Kind: structure
- The status of an MPA session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MpaSessionArn` | string | yes | length 20..2048; pattern `^arn:aws(-[^:]+)?:mpa:[a-z0-9-]{1,20}:[0-9]{12}:session/[a-zA-Z0-9._-]+/[a-zA-Z0-9_-]+$` | The ARN of the MPA session. |
| `Status` | [SessionStatus](shapes-1.md#sessionstatus) | yes |  | The current status of the MPA session. |
| `InitiationDate` | timestamp | yes |  | The date and time when the MPA session was initiated. |
| `StatusMessage` | string | no | length ..1000 | The message providing additional information about the MPA session status. |

### MpaTeamAssociation

- Kind: structure
- The details of an MPA team association with a protected operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [MpaOperation](shapes-1.md#mpaoperation) | yes |  | The protected operation associated with the MPA team. |
| `MpaTeamArn` | string | yes | length 20..2048; pattern `^arn:aws(-[^:]+)?:mpa:[a-z0-9-]{1,20}:[0-9]{12}:approval-team/[a-zA-Z0-9._-]+$` | The ARN of the MPA team. |
| `AssociationState` | [AssociationState](shapes-1.md#associationstate) | yes |  | The state of the MPA team association. |
| `MpaStatus` | [MpaStatus](shapes-1.md#mpastatus) | no |  | The MPA session status for the association, if applicable. |

### MultiRegionKeyType

- Kind: enum
- Defines the replication type of a key

| Value | Description |
|---|---|
| `PRIMARY` |  |
| `REPLICA` |  |

### PublicPolicyException

- Kind: structure (error, client, HTTP 400)
- The resource-based policy would grant public access to the key.<br>Modify the policy to restrict access to specific principals and resubmit the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ReplicationStatusType

- Kind: structure
- Represents the replication status information for a key in a replication region for [Multi-Region key replication](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/keys-multi-region-replication.html).<br>This structure contains details about the current state of key replication, including any status messages and operational information about the replication process.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [KeyReplicationState](shapes-1.md#keyreplicationstate) | yes |  | The current status of key replication in this Amazon Web Services Region.<br>This field indicates whether the key replication is in progress, completed successfully, or has encountered an error. Possible values include states such as `SYNCRHONIZED`, `IN_PROGRESS`, `DELETE_IN_PROGRESS`, or `FAILED`. This provides visibility into the replication process for monitoring and troubleshooting purposes. |
| `StatusMessage` | string | no |  | A message that provides additional information about the current replication status of the key.<br>This field contains details about any issues or progress updates related to key replication operations. It may include information about replication failures, synchronization status, or other operational details. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The request was denied due to resource not found.<br>The specified key, alias, or other resource does not exist in your account or region. Verify that the resource identifier is correct and that the resource exists in the expected region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | no |  | The identifier of the resource that was not found.<br>This field contains the specific resource identifier (such as a key ARN or alias name) that could not be located. |

### RootCertificatePublicKey

- Kind: structure
- Parameter information for root public key certificate import.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyAttributes` | [KeyAttributes](shapes-1.md#keyattributes) | yes |  | The role of the key, the algorithm it supports, and the cryptographic operations allowed with the key. This data is immutable after the root public key is imported. |
| `PublicKeyCertificate` | string | yes | length 1..32768; pattern `^[^\[;\]<>]+$` | Parameter information for root public key certificate import. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- This request would cause a service quota to be exceeded.<br>You have reached the maximum number of keys, aliases, or other resources allowed in your account. Review your current usage and consider deleting unused resources or requesting a quota increase.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ServiceUnavailableException

- Kind: structure (error, server, HTTP 503)
- The service cannot complete the request.<br>The Amazon Web Services Payment Cryptography service is temporarily unavailable. This is typically a temporary condition - retry your request after a brief delay.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### SessionStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `APPROVED` |  |
| `FAILED` |  |
| `CANCELLED` |  |

### SigningAlgorithmType

- Kind: enum
- Defines the Algorithm used to generate the certificate signing request

| Value | Description |
|---|---|
| `SHA224` |  |
| `SHA256` |  |
| `SHA384` |  |
| `SHA512` |  |

### SymmetricKeyAlgorithm

- Kind: enum

| Value | Description |
|---|---|
| `TDES_2KEY` |  |
| `TDES_3KEY` |  |
| `AES_128` |  |
| `AES_192` |  |
| `AES_256` |  |
| `HMAC_SHA256` |  |
| `HMAC_SHA384` |  |
| `HMAC_SHA512` |  |
| `HMAC_SHA224` |  |

### Tag

- Kind: structure
- A structure that contains information about a tag.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128 | The key of the tag. |
| `Value` | string | yes | length 1..256 | The value of the tag. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.<br>You have exceeded the rate limits for Amazon Web Services Payment Cryptography API calls. Implement exponential backoff and retry logic in your application to handle throttling gracefully.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Tr34KeyBlockFormat

- Kind: enum

| Value | Description |
|---|---|
| `X9_TR34_2012` |  |

### TrustedCertificatePublicKey

- Kind: structure
- Parameter information for trusted public key certificate import.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyAttributes` | [KeyAttributes](shapes-1.md#keyattributes) | yes |  | The role of the key, the algorithm it supports, and the cryptographic operations allowed with the key. This data is immutable after a trusted public key is imported. |
| `PublicKeyCertificate` | string | yes | length 1..32768; pattern `^[^\[;\]<>]+$` | Parameter information for trusted public key certificate import. |
| `CertificateAuthorityPublicKeyIdentifier` | string | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `KeyARN` of the root public key certificate or certificate chain that signs the trusted public key certificate import. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request was denied due to an invalid request error.<br>One or more parameters in your request are invalid. Check the parameter values, formats, and constraints specified in the API documentation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### WrappedKey

- Kind: structure
- Parameter information for generating a WrappedKeyBlock for key exchange.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WrappingKeyArn` | string | yes | length 70..150; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:key/[0-9a-zA-Z]{16,64}$` | The `KeyARN` of the wrapped key. |
| `WrappedKeyMaterialFormat` | [WrappedKeyMaterialFormat](shapes-1.md#wrappedkeymaterialformat) | yes |  | The key block format of a wrapped key. |
| `KeyMaterial` | string | yes | length 32..16384; sensitive | Parameter information for generating a wrapped key using TR-31 or TR-34 skey exchange method. |
| `KeyCheckValue` | string | no | length 4..16; pattern `^[0-9a-fA-F]+$` | The key check value (KCV) is used to check if all parties holding a given key have the same key or to detect that a key has changed. |
| `KeyCheckValueAlgorithm` | [KeyCheckValueAlgorithm](shapes-1.md#keycheckvaluealgorithm) | no |  | The algorithm that Amazon Web Services Payment Cryptography uses to calculate the key check value (KCV). It is used to validate the key integrity.<br>For TDES keys, the KCV is computed by encrypting 8 bytes, each with value of zero, with the key to be checked and retaining the 3 highest order bytes of the encrypted result. For AES keys, the KCV is computed using a CMAC algorithm where the input data is 16 bytes of zero and retaining the 3 highest order bytes of the encrypted result. For HMAC keys, the KCV is computed using the hash selected at key creation on a zero-length message, taking the leftmost 3 bytes. |

### WrappedKeyMaterialFormat

- Kind: enum

| Value | Description |
|---|---|
| `KEY_CRYPTOGRAM` |  |
| `TR31_KEY_BLOCK` |  |
| `TR34_KEY_BLOCK` |  |

### WrappingKeySpec

- Kind: enum

| Value | Description |
|---|---|
| `RSA_OAEP_SHA_256` |  |
| `RSA_OAEP_SHA_512` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/payment-cryptography/service/2021-09-14/payment-cryptography-2021-09-14.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
