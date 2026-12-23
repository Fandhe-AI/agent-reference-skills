---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/payment-cryptography-data/service/2022-02-03/payment-cryptography-data-2022-02-03.json
---

# Payment Cryptography Data Plane operations (payment-cryptography-data)

## Signature / Usage

Operations of `payment-cryptography-data` (sdkId `Payment Cryptography Data`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `DecryptData`, built from the `smithy.api#http` trait; no values or body.

```http
POST /keys/{KeyIdentifier}/decrypt HTTP/1.1
```

## Options / Props

### `DecryptData`

- Decrypts ciphertext data to plaintext using a symmetric (TDES, AES), asymmetric (RSA), or derived (DUKPT, EMV, or DK (ZKA)) encryption key scheme. For more information, see [Decrypt data](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/decrypt-data.html) in the Amazon Web Services Payment Cryptography User Guide.<br>You can use an decryption key generated within Amazon Web Services Payment Cryptography, or you can import your own decryption key by calling [ImportKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_ImportKey.html). For this operation, the key must have `KeyModesOfUse` set to `Decrypt`. In asymmetric decryption, Amazon Web Services Payment Cryptography decrypts the ciphertext using the private component of the asymmetric encryption key pair. For data encryption outside of Amazon Web Services Payment Cryptography, you can export the public component of the asymmetric key pair by calling [GetPublicCertificate](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_GetPublicKeyCertificate.html).<br>This operation also supports dynamic keys, allowing you to pass a dynamic decryption key as a TR-31 WrappedKeyBlock. This can be used when key material is frequently rotated, such as during every card transaction, and there is need to avoid importing short-lived keys into Amazon Web Services Payment Cryptography. To decrypt using dynamic keys, the `keyARN` is the Key Encryption Key (KEK) of the TR-31 wrapped decryption key material. The incoming wrapped key shall have a key purpose of D0 with a mode of use of B or D. For more information, see [Using Dynamic Keys](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/use-cases-acquirers-dynamickeys.html) in the Amazon Web Services Payment Cryptography User Guide.<br>For symmetric and DUKPT decryption, Amazon Web Services Payment Cryptography supports `TDES` and `AES` algorithms. For EMV decryption, Amazon Web Services Payment Cryptography supports `TDES` algorithms. For asymmetric decryption, Amazon Web Services Payment Cryptography supports `RSA`.<br>To decrypt using DK (ZKA) session key derivation, you must already have a DK (ZKA) key in your account with `KeyUsage` set to `TR31_11_ZKA_MASTER_KEY`, `KeyAlgorithm` set to `TDES_2KEY`, and `KeyModesOfUse` set to `DeriveKey`.<br>When you use TDES or TDES DUKPT, the ciphertext data length must be a multiple of 8 bytes. For AES or AES DUKPT, the ciphertext data length must be a multiple of 16 bytes. For RSA, it sould be equal to the key size unless padding is enabled.<br>For information about valid keys for this operation, see [Understanding key attributes](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/keys-validattributes.html) and [Key types for specific data operations](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/crypto-ops-validkeys-ops.html) in the Amazon Web Services Payment Cryptography User Guide.<br>Cross-account use: This operation supports cross-account use when the key has a resource-based policy that grants access. For more information, see [Resource-based policies](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/security_iam_resource-based-policies.html).<br>Related operations:<br>- EncryptData<br>- [GetPublicCertificate](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_GetPublicKeyCertificate.html)<br>- [ImportKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_ImportKey.html)
- HTTP: `POST /keys/{KeyIdentifier}/decrypt` (success 200)
- CLI: `aws payment-cryptography-data decrypt-data`
- boto3: `decrypt_data` (client `payment-cryptography-data`)
- IAM actions: `payment-cryptography:DecryptData`

Request (`DecryptDataInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `KeyIdentifier` | string | uri | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `keyARN` of the encryption key that Amazon Web Services Payment Cryptography uses for ciphertext decryption.<br>When a WrappedKeyBlock is provided, this value will be the identifier to the key wrapping key. Otherwise, it is the key identifier used to perform the operation. |
| `CipherText` | string | body | yes | length 2..4224; pattern `^(?:[0-9a-fA-F][0-9a-fA-F])+$`; sensitive | The ciphertext to decrypt. |
| `DecryptionAttributes` | [EncryptionDecryptionAttributes](shapes-1.md#encryptiondecryptionattributes) | body | yes |  | The encryption key type and attributes for ciphertext decryption. |
| `WrappedKey` | [WrappedKey](shapes-1.md#wrappedkey) | body | no |  | The WrappedKeyBlock containing the encryption key for ciphertext decryption. |

Response (`DecryptDataOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `KeyArn` | string | body | length 70..150; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:key/[0-9a-zA-Z]{16,64}$` | The `keyARN` of the encryption key that Amazon Web Services Payment Cryptography uses for ciphertext decryption. |
| `KeyCheckValue` | string | body | length 4..16; pattern `^[0-9a-fA-F]+$` | The key check value (KCV) of the encryption key. The KCV is used to check if all parties holding a given key have the same key or to detect that a key has changed.<br>Amazon Web Services Payment Cryptography computes the KCV according to the CMAC specification. |
| `PlainText` | string | body | length 2..4224; pattern `^(?:[0-9a-fA-F][0-9a-fA-F])+$`; sensitive | The decrypted plaintext data in hexBinary format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `EncryptData`

- Encrypts plaintext data to ciphertext using a symmetric (TDES, AES), asymmetric (RSA), or derived (DUKPT, EMV, or DK (ZKA)) encryption key scheme. For more information, see [Encrypt data](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/encrypt-data.html) in the Amazon Web Services Payment Cryptography User Guide.<br>You can generate an encryption key within Amazon Web Services Payment Cryptography by calling [CreateKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_CreateKey.html). You can import your own encryption key by calling [ImportKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_ImportKey.html).<br>For this operation, the key must have `KeyModesOfUse` set to `Encrypt`. In asymmetric encryption, plaintext is encrypted using public component. You can import the public component of an asymmetric key pair created outside Amazon Web Services Payment Cryptography by calling [ImportKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_ImportKey.html).<br>This operation also supports dynamic keys, allowing you to pass a dynamic encryption key as a TR-31 WrappedKeyBlock. This can be used when key material is frequently rotated, such as during every card transaction, and there is need to avoid importing short-lived keys into Amazon Web Services Payment Cryptography. To encrypt using dynamic keys, the `keyARN` is the Key Encryption Key (KEK) of the TR-31 wrapped encryption key material. The incoming wrapped key shall have a key purpose of D0 with a mode of use of B or D. For more information, see [Using Dynamic Keys](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/use-cases-acquirers-dynamickeys.html) in the Amazon Web Services Payment Cryptography User Guide.<br>For symmetric and DUKPT encryption, Amazon Web Services Payment Cryptography supports `TDES` and `AES` algorithms. For EMV encryption, Amazon Web Services Payment Cryptography supports `TDES` algorithms.For asymmetric encryption, Amazon Web Services Payment Cryptography supports `RSA`.<br>When you use TDES or TDES DUKPT, the plaintext data length must be a multiple of 8 bytes. For AES or AES DUKPT, the plaintext data length must be a multiple of 16 bytes. For RSA, it sould be equal to the key size unless padding is enabled.<br>To encrypt using DUKPT, you must already have a BDK (Base Derivation Key) key in your account with `KeyModesOfUse` set to `DeriveKey`, or you can generate a new DUKPT key by calling [CreateKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_CreateKey.html). To encrypt using EMV, you must already have an IMK (Issuer Master Key) key in your account with `KeyModesOfUse` set to `DeriveKey`.<br>To encrypt using DK (ZKA) session key derivation, you must already have a DK (ZKA) key in your account with `KeyUsage` set to `TR31_11_ZKA_MASTER_KEY`, `KeyAlgorithm` set to `TDES_2KEY`, and `KeyModesOfUse` set to `DeriveKey`.<br>For information about valid keys for this operation, see [Understanding key attributes](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/keys-validattributes.html) and [Key types for specific data operations](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/crypto-ops-validkeys-ops.html) in the Amazon Web Services Payment Cryptography User Guide.<br>Cross-account use: This operation supports cross-account use when the key has a resource-based policy that grants access. For more information, see [Resource-based policies](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/security_iam_resource-based-policies.html).<br>Related operations:<br>- DecryptData<br>- [GetPublicCertificate](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_GetPublicKeyCertificate.html)<br>- [ImportKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_ImportKey.html)<br>- ReEncryptData
- HTTP: `POST /keys/{KeyIdentifier}/encrypt` (success 200)
- CLI: `aws payment-cryptography-data encrypt-data`
- boto3: `encrypt_data` (client `payment-cryptography-data`)
- IAM actions: `payment-cryptography:EncryptData`

Request (`EncryptDataInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `KeyIdentifier` | string | uri | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `keyARN` of the encryption key that Amazon Web Services Payment Cryptography uses for plaintext encryption.<br>When a WrappedKeyBlock is provided, this value will be the identifier to the key wrapping key. Otherwise, it is the key identifier used to perform the operation. |
| `PlainText` | string | body | yes | length 2..4096; pattern `^(?:[0-9a-fA-F][0-9a-fA-F])+$`; sensitive | The plaintext to be encrypted.<br>Note:<br>For encryption using asymmetric keys, plaintext data length is constrained by encryption key strength that you define in `KeyAlgorithm` and padding type that you define in `AsymmetricEncryptionAttributes`. For more information, see [Encrypt data](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/encrypt-data.html) in the Amazon Web Services Payment Cryptography User Guide. |
| `EncryptionAttributes` | [EncryptionDecryptionAttributes](shapes-1.md#encryptiondecryptionattributes) | body | yes |  | The encryption key type and attributes for plaintext encryption. |
| `WrappedKey` | [WrappedKey](shapes-1.md#wrappedkey) | body | no |  | The WrappedKeyBlock containing the encryption key for plaintext encryption. |

Response (`EncryptDataOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `KeyArn` | string | body | length 70..150; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:key/[0-9a-zA-Z]{16,64}$` | The `keyARN` of the encryption key that Amazon Web Services Payment Cryptography uses for plaintext encryption. |
| `KeyCheckValue` | string | body | length 4..16; pattern `^[0-9a-fA-F]+$` | The key check value (KCV) of the encryption key. The KCV is used to check if all parties holding a given key have the same key or to detect that a key has changed.<br>Amazon Web Services Payment Cryptography computes the KCV according to the CMAC specification. |
| `CipherText` | string | body | length 2..4224; pattern `^(?:[0-9a-fA-F][0-9a-fA-F])+$`; sensitive | The encrypted ciphertext. |
| `RandomValue` | string | body | length 32..32; pattern `^[0-9a-fA-F]{32}$`; sensitive | This is the random value used to derive the data session key. Amazon Web Services Payment Cryptography returns it only when `EncryptionAttributes` is `ZkaEncrypt`. If you provided a `RandomValue` in the request, this is the same value. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GenerateAs2805KekValidation`

- Generates a `KekValidationRequest` or a `KekValidationResponse` for node-to-node initialization between payment processing nodes using [Australian Standard 2805 (AS2805)](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/as2805.html).<br>During node-to-node initialization, both communicating nodes must validate that they possess the correct Key Encrypting Keys (KEKs) before proceeding with session key exchange. In AS2805, the sending KEK (KEKs) of one node corresponds to the receiving KEK (KEKr) of its partner node. Each node uses its KEK to encrypt and decrypt session keys exchanged between the nodes. A KEK can be created or imported into Amazon Web Services Payment Cryptography using either the [CreateKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_CreateKey.html) or [ImportKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_ImportKey.html) operations.<br>To use `GenerateAs2805KekValidation` to generate a KEK validation request, set `KekValidationType` to `KekValidationRequest`. This operation returns both `RandomKeySend` (KRs) and `RandomKeyReceive` (KRr) as response values. The partnering node receives the KRs, uses its KEKr to decrypt it, and generates a KRr which is an inverted value of KRs. The node receiving the KRr validates it against its own KRr generated during KEK validation request outside of Amazon Web Services Payment Cryptography.<br>You can also use this operation to generate a KEK validation response, by setting `KekValidationType` to `KekValidationResponse` and providing the incoming KRs. This operation then calculates a KRr. To learn more about more about node-to-node initialization, see [Validation of KEK](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/as2805.kekvalidation.html) in the Amazon Web Services Payment Cryptography User Guide.<br>For information about valid keys for this operation, see [Understanding key attributes](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/keys-validattributes.html) and [Key types for specific data operations](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/crypto-ops-validkeys-ops.html) in the Amazon Web Services Payment Cryptography User Guide.<br>Cross-account use: This operation supports cross-account use when the key has a resource-based policy that grants access. For more information, see [Resource-based policies](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/security_iam_resource-based-policies.html).
- HTTP: `POST /as2805kekvalidation/generate` (success 200)
- CLI: `aws payment-cryptography-data generate-as2805-kek-validation`
- boto3: `generate_as2805_kek_validation` (client `payment-cryptography-data`)
- IAM actions: `payment-cryptography:GenerateAs2805KekValidation`

Request (`GenerateAs2805KekValidationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `KeyIdentifier` | string | body | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `keyARN` of sending KEK that Amazon Web Services Payment Cryptography uses for node-to-node initialization |
| `KekValidationType` | [As2805KekValidationType](shapes-1.md#as2805kekvalidationtype) | body | yes |  | Defines whether to generate a KEK validation request or KEK validation response for node-to-node initialization. |
| `RandomKeySendVariantMask` | [RandomKeySendVariantMask](shapes-1.md#randomkeysendvariantmask) | body | yes |  | The key variant to use for generating a random key for KEK validation during node-to-node initialization. |

Response (`GenerateAs2805KekValidationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `KeyArn` | string | body | length 70..150; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:key/[0-9a-zA-Z]{16,64}$` | The `keyARN` of sending KEK that Amazon Web Services Payment Cryptography validates for node-to-node initialization |
| `KeyCheckValue` | string | body | length 4..16; pattern `^[0-9a-fA-F]+$` | The key check value (KCV) of the sending KEK that Amazon Web Services Payment Cryptography validates for node-to-node initialization. |
| `RandomKeySend` | string | body | length 16..48; pattern `^(?:[0-9a-fA-F]{16}\|[0-9a-fA-F]{32}\|[0-9a-fA-F]{48})$`; sensitive | The random key generated for sending KEK validation. |
| `RandomKeyReceive` | string | body | length 16..48; pattern `^(?:[0-9a-fA-F]{16}\|[0-9a-fA-F]{32}\|[0-9a-fA-F]{48})$`; sensitive | The random key generated for receiving KEK validation. The initiating node sends this key to its partner node for validation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GenerateAuthRequestCryptogram`

- Generates an Authorization Request Cryptogram (ARQC) for an EMV chip payment card authorization. For more information, see [Generate auth request cryptogram](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/data-operations.generateauthrequestcryptogram.html) in the Amazon Web Services Payment Cryptography User Guide.<br>ARQC generation uses an Issuer Master Key (IMK) for application cryptograms (TR31_E0_EMV_MKEY_APP_CRYPTOGRAMS) to derive a session key, which is then used to generate the cryptogram from the provided transaction data (when applicable). To use this operation, you must first create or import an IMK-AC key by calling [CreateKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_CreateKey.html) or [ImportKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_ImportKey.html). The `KeyModesOfUse` should be set to `DeriveKey` for the IMK-AC encryption key.<br>Important:<br>This operation is intended for development and testing scenarios only. It is not recommended to use this operation as a substitute for card-based cryptogram generation in production payment flows.<br>For information about valid keys for this operation, see [Understanding key attributes](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/keys-validattributes.html) and [Key types for specific data operations](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/crypto-ops-validkeys-ops.html) in the Amazon Web Services Payment Cryptography User Guide.<br>Cross-account use: This operation supports cross-account use when the key has a resource-based policy that grants access. For more information, see [Resource-based policies](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/security_iam_resource-based-policies.html).<br>Related operations:<br>- VerifyAuthRequestCryptogram
- HTTP: `POST /cryptogram/generate` (success 200)
- CLI: `aws payment-cryptography-data generate-auth-request-cryptogram`
- boto3: `generate_auth_request_cryptogram` (client `payment-cryptography-data`)
- IAM actions: `payment-cryptography:GenerateAuthRequestCryptogram`

Request (`GenerateAuthRequestCryptogramInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `KeyIdentifier` | string | body | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `keyARN` of the IMK-AC (TR31_E0_EMV_MKEY_APP_CRYPTOGRAMS) that Amazon Web Services Payment Cryptography uses to generate the ARQC. |
| `TransactionData` | string | body | yes | length 2..1024; pattern `^[0-9a-fA-F]+$`; sensitive | The transaction data that Amazon Web Services Payment Cryptography uses for ARQC generation. The same transaction data is used for ARQC verification by the issuer using VerifyAuthRequestCryptogram. |
| `MajorKeyDerivationMode` | [MajorKeyDerivationMode](shapes-1.md#majorkeyderivationmode) | body | yes |  | The method to use when deriving the major encryption key for ARQC generation within Amazon Web Services Payment Cryptography. |
| `SessionKeyDerivationAttributes` | [SessionKeyDerivation](shapes-1.md#sessionkeyderivation) | body | yes |  | The attributes and values to use for deriving a session key for ARQC generation within Amazon Web Services Payment Cryptography. |

Response (`GenerateAuthRequestCryptogramOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `KeyArn` | string | body | length 70..150; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:key/[0-9a-zA-Z]{16,64}$` | The `keyARN` of the IMK-AC that Amazon Web Services Payment Cryptography uses for ARQC generation. |
| `KeyCheckValue` | string | body | length 4..16; pattern `^[0-9a-fA-F]+$` | The key check value (KCV) of the encryption key. The KCV is used to check if all parties holding a given key have the same key or to detect that a key has changed.<br>Amazon Web Services Payment Cryptography computes the KCV according to the CMAC specification. |
| `AuthRequestCryptogram` | string | body | length 16..16; pattern `^[0-9a-fA-F]+$`; sensitive | The Authorization Request Cryptogram (ARQC) generated by Amazon Web Services Payment Cryptography using the specified key and transaction data. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GenerateCardValidationData`

- Generates card-related validation data using algorithms such as Card Verification Values (CVV/CVV2), Dynamic Card Verification Values (dCVV/dCVV2), or Card Security Codes (CSC). For more information, see [Generate card data](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/generate-card-data.html) in the Amazon Web Services Payment Cryptography User Guide.<br>This operation generates a CVV or CSC value that is printed on a payment credit or debit card during card production. The CVV or CSC, PAN (Primary Account Number) and expiration date of the card are required to check its validity during transaction processing. To begin this operation, a CVK (Card Verification Key) encryption key is required. You can use [CreateKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_CreateKey.html) or [ImportKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_ImportKey.html) to establish a CVK within Amazon Web Services Payment Cryptography. The `KeyModesOfUse` should be set to `Generate` and `Verify` for a CVK encryption key.<br>For information about valid keys for this operation, see [Understanding key attributes](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/keys-validattributes.html) and [Key types for specific data operations](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/crypto-ops-validkeys-ops.html) in the Amazon Web Services Payment Cryptography User Guide.<br>Cross-account use: This operation supports cross-account use when the key has a resource-based policy that grants access. For more information, see [Resource-based policies](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/security_iam_resource-based-policies.html).<br>Related operations:<br>- [ImportKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_ImportKey.html)<br>- VerifyCardValidationData
- HTTP: `POST /cardvalidationdata/generate` (success 200)
- CLI: `aws payment-cryptography-data generate-card-validation-data`
- boto3: `generate_card_validation_data` (client `payment-cryptography-data`)
- IAM actions: `payment-cryptography:GenerateCardValidationData`

Request (`GenerateCardValidationDataInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `KeyIdentifier` | string | body | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `keyARN` of the CVK encryption key that Amazon Web Services Payment Cryptography uses to generate card data. |
| `PrimaryAccountNumber` | string | body | yes | length 12..19; pattern `^[0-9]+$`; sensitive | The Primary Account Number (PAN), a unique identifier for a payment credit or debit card that associates the card with a specific account holder. |
| `GenerationAttributes` | [CardGenerationAttributes](shapes-1.md#cardgenerationattributes) | body | yes |  | The algorithm for generating CVV or CSC values for the card within Amazon Web Services Payment Cryptography. |
| `ValidationDataLength` | integer | body | no | range 3..5 | The length of the CVV or CSC to be generated. The default value is 3. |

Response (`GenerateCardValidationDataOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `KeyArn` | string | body | length 70..150; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:key/[0-9a-zA-Z]{16,64}$` | The `keyARN` of the CVK encryption key that Amazon Web Services Payment Cryptography uses to generate CVV or CSC. |
| `KeyCheckValue` | string | body | length 4..16; pattern `^[0-9a-fA-F]+$` | The key check value (KCV) of the encryption key. The KCV is used to check if all parties holding a given key have the same key or to detect that a key has changed.<br>Amazon Web Services Payment Cryptography computes the KCV according to the CMAC specification. |
| `ValidationData` | string | body | length 3..5; pattern `^[0-9]+$`; sensitive | The CVV or CSC value that Amazon Web Services Payment Cryptography generates for the card. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GenerateMac`

- Generates a Message Authentication Code (MAC) cryptogram within Amazon Web Services Payment Cryptography.<br>You can use this operation to authenticate card-related data by using known data values to generate MAC for data validation between the sending and receiving parties. This operation uses message data, a secret encryption key and MAC algorithm to generate a unique MAC value for transmission. The receiving party of the MAC must use the same message data, secret encryption key and MAC algorithm to reproduce another MAC value for comparision.<br>You can use this operation to generate a DUPKT, CMAC, HMAC or EMV MAC by setting generation attributes and algorithm to the associated values. The MAC generation encryption key must have valid values for `KeyUsage` such as `TR31_M7_HMAC_KEY` for HMAC generation, and the key must have `KeyModesOfUse` set to `Generate`.<br>To generate a MAC using DK (ZKA) session key derivation, you must already have a DK (ZKA) key in your account with `KeyUsage` set to `TR31_11_ZKA_MASTER_KEY`, `KeyAlgorithm` set to `TDES_2KEY`, and `KeyModesOfUse` set to `DeriveKey`.<br>For information about valid keys for this operation, see [Understanding key attributes](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/keys-validattributes.html) and [Key types for specific data operations](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/crypto-ops-validkeys-ops.html) in the Amazon Web Services Payment Cryptography User Guide.<br>Cross-account use: This operation supports cross-account use when the key has a resource-based policy that grants access. For more information, see [Resource-based policies](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/security_iam_resource-based-policies.html).<br>Related operations:<br>- VerifyMac
- HTTP: `POST /mac/generate` (success 200)
- CLI: `aws payment-cryptography-data generate-mac`
- boto3: `generate_mac` (client `payment-cryptography-data`)
- IAM actions: `payment-cryptography:GenerateMac`

Request (`GenerateMacInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `KeyIdentifier` | string | body | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `keyARN` of the MAC generation encryption key. |
| `MessageData` | string | body | yes | length 2..8192; pattern `^(?:[0-9a-fA-F][0-9a-fA-F])+$`; sensitive | The data for which a MAC is under generation. This value must be hexBinary. |
| `GenerationAttributes` | [MacAttributes](shapes-1.md#macattributes) | body | yes |  | The attributes and data values to use for MAC generation within Amazon Web Services Payment Cryptography. |
| `MacLength` | integer | body | no | range 4..32 | The length of a MAC under generation. The unit and valid values depend on the MAC algorithm:<br>- `ISO9797_ALGORITHM1`, `ISO9797_ALGORITHM3`, and `CMAC` with a TDES key: 8 or 16 hexadecimal characters.<br>- `CMAC` with an AES key: 8, 16, or 32 hexadecimal characters.<br>- `AS2805_4_1`: 8 hexadecimal characters.<br>- `DukptCmac`, `DukptIso9797Algorithm1`, and `DukptIso9797Algorithm3`:<br>- TDES working key: 8 or 16 hexadecimal characters.<br>- AES working key: 8, 16, or 32 hexadecimal characters.<br>- `EmvMac`: 4 or 8 bytes.<br>- `ZkaGenerate`: 8 or 16 hexadecimal characters.<br>- HMAC: this value is currently ignored. The MAC is always the full output of the hash algorithm: 56, 64, 96, or 128 hexadecimal characters for SHA-224, SHA-256, SHA-384, or SHA-512. |

Response (`GenerateMacOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `KeyArn` | string | body | length 70..150; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:key/[0-9a-zA-Z]{16,64}$` | The `keyARN` of the encryption key that Amazon Web Services Payment Cryptography uses for MAC generation. |
| `KeyCheckValue` | string | body | length 4..16; pattern `^[0-9a-fA-F]+$` | The key check value (KCV) of the encryption key. The KCV is used to check if all parties holding a given key have the same key or to detect that a key has changed.<br>Amazon Web Services Payment Cryptography computes the KCV according to the CMAC specification. |
| `Mac` | string | body | length 4..128; pattern `^[0-9a-fA-F]+$`; sensitive | The MAC cryptogram generated within Amazon Web Services Payment Cryptography. |
| `RandomValue` | string | body | length 32..32; pattern `^[0-9a-fA-F]{32}$`; sensitive | This is the random value used to derive the MAC session key. Amazon Web Services Payment Cryptography returns it only when `GenerationAttributes` is `ZkaGenerate`. If you provided a `RandomValue` in the request, this is the same value. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GenerateMacEmvPinChange`

- Generates an issuer script mac for EMV payment cards that use offline PINs as the cardholder verification method (CVM).<br>This operation generates an authenticated issuer script response by appending the incoming message data (APDU command) with the target encrypted PIN block in ISO2 format. The command structure and method to send the issuer script update to the card is not defined by this operation and is typically determined by the applicable payment card scheme.<br>The primary inputs to this operation include the incoming new encrypted pinblock, PIN encryption key (PEK), issuer master key (IMK), primary account number (PAN), and the payment card derivation method.<br>The operation uses two issuer master keys - secure messaging for confidentiality (IMK-SMC) and secure messaging for integrity (IMK-SMI). The SMC key is used to internally derive a key to secure the pin, while SMI key is used to internally derive a key to authenticate the script reponse as per the [EMV 4.4 - Book 2 - Security and Key Management](https://www.emvco.com/specifications/) specification.<br>This operation supports Amex, EMV2000, EMVCommon, Mastercard and Visa derivation methods, each requiring specific input parameters. Users must follow the specific derivation method and input parameters defined by the respective payment card scheme.<br>Note:<br>Use GenerateMac operation when sending a script update to an EMV card that does not involve PIN change. When assigning IAM permissions, it is important to understand that EncryptData using EMV keys and GenerateMac perform similar functions to this command.<br>Cross-account use: This operation supports cross-account use when the key has a resource-based policy that grants access. For more information, see [Resource-based policies](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/security_iam_resource-based-policies.html).<br>Related operations:<br>- EncryptData<br>- GenerateMac
- HTTP: `POST /macemvpinchange/generate` (success 200)
- CLI: `aws payment-cryptography-data generate-mac-emv-pin-change`
- boto3: `generate_mac_emv_pin_change` (client `payment-cryptography-data`)
- IAM actions: `payment-cryptography:GenerateMacEmvPinChange`

Request (`GenerateMacEmvPinChangeInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NewPinPekIdentifier` | string | body | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `keyARN` of the PEK protecting the incoming new encrypted PIN block. |
| `NewEncryptedPinBlock` | string | body | yes | length 16..16; pattern `^[0-9a-fA-F]+$`; sensitive | The incoming new encrypted PIN block data for offline pin change on an EMV card. |
| `PinBlockFormat` | [PinBlockFormatForEmvPinChange](shapes-1.md#pinblockformatforemvpinchange) | body | yes |  | The PIN encoding format of the incoming new encrypted PIN block as specified in ISO 9564. |
| `SecureMessagingIntegrityKeyIdentifier` | string | body | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `keyARN` of the issuer master key (IMK-SMI) used to authenticate the issuer script response. |
| `SecureMessagingConfidentialityKeyIdentifier` | string | body | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `keyARN` of the issuer master key (IMK-SMC) used to protect the PIN block data in the issuer script response. |
| `MessageData` | string | body | yes | length 16..1024; pattern `^(?:[0-9a-fA-F][0-9a-fA-F])+$`; sensitive | The message data is the APDU command from the card reader or terminal. The target encrypted PIN block, after translation to ISO2 format, is appended to this message data to generate an issuer script response. |
| `DerivationMethodAttributes` | [DerivationMethodAttributes](shapes-1.md#derivationmethodattributes) | body | yes |  | The attributes and data values to derive payment card specific confidentiality and integrity keys. |

Response (`GenerateMacEmvPinChangeOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NewPinPekArn` | string | body | length 70..150; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:key/[0-9a-zA-Z]{16,64}$` | Returns the `keyArn` of the PEK protecting the incoming new encrypted PIN block. |
| `SecureMessagingIntegrityKeyArn` | string | body | length 70..150; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:key/[0-9a-zA-Z]{16,64}$` | Returns the `keyArn` of the IMK-SMI used by the operation. |
| `SecureMessagingConfidentialityKeyArn` | string | body | length 70..150; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:key/[0-9a-zA-Z]{16,64}$` | Returns the `keyArn` of the IMK-SMC used by the operation. |
| `Mac` | string | body | length 8..16; pattern `^[0-9a-fA-F]+$`; sensitive | Returns the mac of the issuer script containing message data and appended target encrypted pin block in ISO2 format. |
| `EncryptedPinBlock` | string | body | length 16..32; pattern `^[0-9a-fA-F]+$`; sensitive | Returns the incoming new encrpted PIN block. |
| `NewPinPekKeyCheckValue` | string | body | length 4..16; pattern `^[0-9a-fA-F]+$` | The key check value (KCV) of the PEK uprotecting the incoming new encrypted PIN block. |
| `SecureMessagingIntegrityKeyCheckValue` | string | body | length 4..16; pattern `^[0-9a-fA-F]+$` | The key check value (KCV) of the SMI issuer master key used by the operation. |
| `SecureMessagingConfidentialityKeyCheckValue` | string | body | length 4..16; pattern `^[0-9a-fA-F]+$` | The key check value (KCV) of the SMC issuer master key used by the operation. |
| `VisaAmexDerivationOutputs` | [VisaAmexDerivationOutputs](shapes-1.md#visaamexderivationoutputs) | body |  | The attribute values used for Amex and Visa derivation methods. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GeneratePinData`

- Generates pin-related data such as PIN, PIN Verification Value (PVV), PIN Block, and PIN Offset during new card issuance or reissuance. For more information, see [Generate PIN data](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/generate-pin-data.html) in the Amazon Web Services Payment Cryptography User Guide.<br>PIN data is never transmitted in clear to or from Amazon Web Services Payment Cryptography. This operation generates PIN, PVV, or PIN Offset and then encrypts it using Pin Encryption Key (PEK) to create an `EncryptedPinBlock` for transmission from Amazon Web Services Payment Cryptography. This operation uses a separate Pin Verification Key (PVK) for VISA PVV generation.<br>Using ECDH key exchange, you can receive cardholder selectable PINs into Amazon Web Services Payment Cryptography. The ECDH derived key protects the incoming PIN block. You can also use it for reveal PIN, wherein the generated PIN block is protected by the ECDH derived key before transmission from Amazon Web Services Payment Cryptography. For more information on establishing ECDH derived keys, see the [Generating keys](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/create-keys.html) in the Amazon Web Services Payment Cryptography User Guide.<br>For information about valid keys for this operation, see [Understanding key attributes](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/keys-validattributes.html) and [Key types for specific data operations](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/crypto-ops-validkeys-ops.html) in the Amazon Web Services Payment Cryptography User Guide.<br>Cross-account use: This operation supports cross-account use when the key has a resource-based policy that grants access. For more information, see [Resource-based policies](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/security_iam_resource-based-policies.html).<br>Related operations:<br>- GenerateCardValidationData<br>- TranslatePinData<br>- VerifyPinData
- HTTP: `POST /pindata/generate` (success 200)
- CLI: `aws payment-cryptography-data generate-pin-data`
- boto3: `generate_pin_data` (client `payment-cryptography-data`)
- IAM actions: `payment-cryptography:GeneratePinData`

Request (`GeneratePinDataInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GenerationKeyIdentifier` | string | body | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `keyARN` of the PEK that Amazon Web Services Payment Cryptography uses for pin data generation. |
| `EncryptionKeyIdentifier` | string | body | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `keyARN` of the PEK that Amazon Web Services Payment Cryptography uses to encrypt the PIN Block. For ECDH, it is the `keyARN` of the asymmetric ECC key. |
| `GenerationAttributes` | [PinGenerationAttributes](shapes-1.md#pingenerationattributes) | body | yes |  | The attributes and values to use for PIN, PVV, or PIN Offset generation. |
| `PinDataLength` | integer | body | no | range 4..12 | The length of PIN under generation. |
| `PrimaryAccountNumber` | string | body | no | length 12..19; pattern `^[0-9]+$`; sensitive | The Primary Account Number (PAN), a unique identifier for a payment credit or debit card that associates the card with a specific account holder.<br>For the PAN field of `ISO_FORMAT_0` and `ISO_FORMAT_3` PIN blocks, Amazon Web Services Payment Cryptography assumes that a PAN of exactly 12 digits does not include a check digit, and uses all 12 digits. `ISO_FORMAT_4` PIN blocks use the full PAN. |
| `PinBlockFormat` | [PinBlockFormatForPinData](shapes-1.md#pinblockformatforpindata) | body | yes |  | The PIN encoding format for pin data generation as specified in ISO 9564. Amazon Web Services Payment Cryptography supports `ISO_Format_0`, `ISO_Format_3` and `ISO_Format_4`.<br>The `ISO_Format_0` PIN block format is equivalent to the ANSI X9.8, VISA-1, and ECI-1 PIN block formats. It is similar to a VISA-4 PIN block format. It supports a PIN from 4 to 12 digits in length.<br>The `ISO_Format_3` PIN block format is the same as `ISO_Format_0` except that the fill digits are random values from 10 to 15.<br>The `ISO_Format_4` PIN block format is the only one supporting AES encryption. |
| `EncryptionWrappedKey` | [WrappedKey](shapes-1.md#wrappedkey) | body | no |  |  |

Response (`GeneratePinDataOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `GenerationKeyArn` | string | body | length 70..150; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:key/[0-9a-zA-Z]{16,64}$` | The `keyARN` of the pin data generation key that Amazon Web Services Payment Cryptography uses for PIN, PVV or PIN Offset generation. |
| `GenerationKeyCheckValue` | string | body | length 4..16; pattern `^[0-9a-fA-F]+$` | The key check value (KCV) of the encryption key. The KCV is used to check if all parties holding a given key have the same key or to detect that a key has changed.<br>Amazon Web Services Payment Cryptography computes the KCV according to the CMAC specification. |
| `EncryptionKeyArn` | string | body | length 70..150; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:key/[0-9a-zA-Z]{16,64}$` | The `keyARN` of the PEK that Amazon Web Services Payment Cryptography uses for encrypted pin block generation. For ECDH, it is the `keyARN` of the asymmetric ECC key. |
| `EncryptionKeyCheckValue` | string | body | length 4..16; pattern `^[0-9a-fA-F]+$` | The key check value (KCV) of the encryption key. The KCV is used to check if all parties holding a given key have the same key or to detect that a key has changed.<br>Amazon Web Services Payment Cryptography computes the KCV according to the CMAC specification. |
| `EncryptedPinBlock` | string | body | length 16..32; pattern `^[0-9a-fA-F]+$`; sensitive | The PIN block encrypted under PEK from Amazon Web Services Payment Cryptography. The encrypted PIN block is a composite of PAN (Primary Account Number) and PIN (Personal Identification Number), generated in accordance with ISO 9564 standard. |
| `PinData` | [PinData](shapes-1.md#pindata) | body |  | The attributes and values Amazon Web Services Payment Cryptography uses for pin data generation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ReEncryptData`

- Re-encrypts ciphertext using DUKPT, symmetric, or asymmetric data encryption keys.<br>You can either generate an encryption key within Amazon Web Services Payment Cryptography by calling [CreateKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_CreateKey.html) or import your own encryption key by calling [ImportKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_ImportKey.html). The `KeyArn` for use with this operation must be in a compatible key state with `KeyModesOfUse` set to `Encrypt`.<br>This operation also supports dynamic keys, allowing you to pass a dynamic encryption key as a TR-31 WrappedKeyBlock. This can be used when key material is frequently rotated, such as during every card transaction, and there is need to avoid importing short-lived keys into Amazon Web Services Payment Cryptography. To re-encrypt using dynamic keys, the `keyARN` is the Key Encryption Key (KEK) of the TR-31 wrapped encryption key material. The incoming wrapped key shall have a key purpose of D0 with a mode of use of B or D. For more information, see [Using Dynamic Keys](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/use-cases-acquirers-dynamickeys.html) in the Amazon Web Services Payment Cryptography User Guide.<br>Amazon Web Services Payment Cryptography supports the following encryption key schemes:<br>- DUKPT: `TDES` and `AES` algorithms. To encrypt using DUKPT, a DUKPT key must already exist within your account with `KeyModesOfUse` set to `DeriveKey` or a new DUKPT can be generated by calling [CreateKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_CreateKey.html).<br>- Symmetric: `TDES` and `AES` algorithms.<br>- Asymmetric: `RSA`. You can use an `RSA` key on either the incoming or the outgoing side, paired with a symmetric key on the other side.<br>For information about valid keys for this operation, see [Understanding key attributes](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/keys-validattributes.html) and [Key types for specific data operations](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/crypto-ops-validkeys-ops.html) in the Amazon Web Services Payment Cryptography User Guide.<br>Cross-account use: This operation supports cross-account use when the key has a resource-based policy that grants access. For more information, see [Resource-based policies](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/security_iam_resource-based-policies.html).<br>Related operations:<br>- DecryptData<br>- EncryptData<br>- [GetPublicCertificate](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_GetPublicKeyCertificate.html)<br>- [ImportKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_ImportKey.html)
- HTTP: `POST /keys/{IncomingKeyIdentifier}/reencrypt` (success 200)
- CLI: `aws payment-cryptography-data re-encrypt-data`
- boto3: `re_encrypt_data` (client `payment-cryptography-data`)
- IAM actions: `payment-cryptography:ReEncryptData`

Request (`ReEncryptDataInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `IncomingKeyIdentifier` | string | uri | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `keyARN` of the encryption key of incoming ciphertext data.<br>When a WrappedKeyBlock is provided, this value will be the identifier to the key wrapping key. Otherwise, it is the key identifier used to perform the operation. |
| `OutgoingKeyIdentifier` | string | body | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `keyARN` of the encryption key of outgoing ciphertext data after encryption by Amazon Web Services Payment Cryptography. |
| `CipherText` | string | body | yes | length 2..4224; pattern `^(?:[0-9a-fA-F][0-9a-fA-F])+$`; sensitive | Ciphertext to be encrypted. The minimum allowed length is 16 bytes and maximum allowed length is 4096 bytes. |
| `IncomingEncryptionAttributes` | [ReEncryptionAttributes](shapes-1.md#reencryptionattributes) | body | yes |  | The attributes and values for incoming ciphertext. |
| `OutgoingEncryptionAttributes` | [ReEncryptionAttributes](shapes-1.md#reencryptionattributes) | body | yes |  | The attributes and values for outgoing ciphertext data after encryption by Amazon Web Services Payment Cryptography. |
| `IncomingWrappedKey` | [WrappedKey](shapes-1.md#wrappedkey) | body | no |  | The WrappedKeyBlock containing the encryption key of incoming ciphertext data. |
| `OutgoingWrappedKey` | [WrappedKey](shapes-1.md#wrappedkey) | body | no |  | The WrappedKeyBlock containing the encryption key of outgoing ciphertext data after encryption by Amazon Web Services Payment Cryptography. |

Response (`ReEncryptDataOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `KeyArn` | string | body | length 70..150; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:key/[0-9a-zA-Z]{16,64}$` | The keyARN (Amazon Resource Name) of the encryption key that Amazon Web Services Payment Cryptography uses for plaintext encryption. |
| `KeyCheckValue` | string | body | length 4..16; pattern `^[0-9a-fA-F]+$` | The key check value (KCV) of the encryption key. The KCV is used to check if all parties holding a given key have the same key or to detect that a key has changed.<br>Amazon Web Services Payment Cryptography computes the KCV according to the CMAC specification. |
| `CipherText` | string | body | length 2..4224; pattern `^(?:[0-9a-fA-F][0-9a-fA-F])+$`; sensitive | The encrypted ciphertext. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TranslateKeyMaterial`

- Translates an cryptographic key between different wrapping keys without importing the key into Amazon Web Services Payment Cryptography.<br>This operation can be used when key material is frequently rotated, such as during every card transaction, and there is a need to avoid importing short-lived keys into Amazon Web Services Payment Cryptography. It translates short-lived transaction keys such as [PEK](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/terminology.html#terms.pek) generated for each transaction and wrapped with an [ECDH](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/terminology.html#terms.ecdh) derived wrapping key to another [KEK](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/terminology.html#terms.kek) wrapping key.<br>Before using this operation, you must first request the public key certificate of the ECC key pair generated within Amazon Web Services Payment Cryptography to establish an ECDH key agreement. In `TranslateKeyData`, the service uses its own ECC key pair, public certificate of receiving ECC key pair, and the key derivation parameters to generate a derived key. The service uses this derived key to unwrap the incoming transaction key received as a TR31WrappedKeyBlock and re-wrap using a user provided KEK to generate an outgoing Tr31WrappedKeyBlock.<br>For information about valid keys for this operation, see [Understanding key attributes](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/keys-validattributes.html) and [Key types for specific data operations](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/crypto-ops-validkeys-ops.html) in the Amazon Web Services Payment Cryptography User Guide.<br>Cross-account use: This operation supports cross-account use when the key has a resource-based policy that grants access. For more information, see [Resource-based policies](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/security_iam_resource-based-policies.html).<br>Related operations:<br>- [CreateKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_CreateKey.html)<br>- [GetPublicCertificate](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_GetPublicKeyCertificate.html)<br>- [ImportKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_ImportKey.html)
- HTTP: `POST /keymaterial/translate` (success 200)
- CLI: `aws payment-cryptography-data translate-key-material`
- boto3: `translate_key_material` (client `payment-cryptography-data`)
- IAM actions: `payment-cryptography:TranslateKeyMaterial`

Request (`TranslateKeyMaterialInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `IncomingKeyMaterial` | [IncomingKeyMaterial](shapes-1.md#incomingkeymaterial) | body | yes |  | Parameter information of the TR31WrappedKeyBlock containing the transaction key. |
| `OutgoingKeyMaterial` | [OutgoingKeyMaterial](shapes-1.md#outgoingkeymaterial) | body | yes |  | Parameter information of the wrapping key used to wrap the transaction key in the outgoing TR31WrappedKeyBlock. |
| `KeyCheckValueAlgorithm` | [KeyCheckValueAlgorithm](shapes-1.md#keycheckvaluealgorithm) | body | no |  | The key check value (KCV) algorithm used for calculating the KCV of the derived key. |

Response (`TranslateKeyMaterialOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `WrappedKey` | [WrappedWorkingKey](shapes-1.md#wrappedworkingkey) | body |  | The outgoing KEK wrapped TR31WrappedKeyBlock. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TranslatePinData`

- Translates encrypted PIN block from and to ISO 9564 formats 0,1,3,4. For more information, see [Translate PIN data](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/translate-pin-data.html) in the Amazon Web Services Payment Cryptography User Guide.<br>PIN block translation involves changing a PIN block from one encryption key to another and optionally change its format. PIN block translation occurs entirely within the HSM boundary and PIN data never enters or leaves Amazon Web Services Payment Cryptography in clear text. The encryption key transformation can be from PEK (Pin Encryption Key) to BDK (Base Derivation Key) for DUKPT or from BDK for DUKPT to PEK.<br>Amazon Web Services Payment Cryptography also supports use of dynamic keys, ECDH (Elliptic Curve Diffie-Hellman) based key exchange, and DK (ZKA) PAC session key derivation for this operation.<br>Dynamic keys allow you to pass a PEK as a TR-31 WrappedKeyBlock. They can be used when key material is frequently rotated, such as during every card transaction, and there is need to avoid importing short-lived keys into Amazon Web Services Payment Cryptography. To translate PIN block using dynamic keys, the `keyARN` is the Key Encryption Key (KEK) of the TR-31 wrapped PEK. The incoming wrapped key shall have a key purpose of P0 with a mode of use of B or D. For more information, see [Using Dynamic Keys](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/use-cases-acquirers-dynamickeys.html) in the Amazon Web Services Payment Cryptography User Guide.<br>Using ECDH key exchange, you can receive cardholder selectable PINs into Amazon Web Services Payment Cryptography. The ECDH derived key protects the incoming PIN block, which is translated to a PEK encrypted PIN block for use within the service. You can also use ECDH for reveal PIN, wherein the service translates the PIN block from PEK to a ECDH derived encryption key. For more information on establishing ECDH derived keys, see the [Creating keys](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/create-keys.html) in the Amazon Web Services Payment Cryptography User Guide.<br>To translate a PIN block using DK (ZKA), you must already have a DK (ZKA) key in your account with `KeyUsage` set to `TR31_11_ZKA_MASTER_KEY`, `KeyAlgorithm` set to `TDES_2KEY`, and `KeyModesOfUse` set to `DeriveKey`. Only one side of the translation can use a DK (ZKA) key, and the PIN block on that side must use ISO 9564 format 0. You can't use a DK (ZKA) key in a translation that specifies `IncomingAs2805Attributes`.<br>The allowed combinations of PIN block format translations are guided by PCI. It is important to note that not all encrypted PIN block formats (example, format 1) require PAN (Primary Account Number) as input. And as such, PIN block format that requires PAN (example, formats 0,3,4) cannot be translated to a format (format 1) that does not require a PAN for generation.<br>For information about valid keys for this operation, see [Understanding key attributes](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/keys-validattributes.html) and [Key types for specific data operations](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/crypto-ops-validkeys-ops.html) in the Amazon Web Services Payment Cryptography User Guide.<br>Note:<br>Amazon Web Services Payment Cryptography currently supports ISO PIN block 4 translation for PIN block built using legacy PAN length. That is, PAN is the right most 12 digits excluding the check digits.<br>Cross-account use: This operation supports cross-account use when the key has a resource-based policy that grants access. For more information, see [Resource-based policies](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/security_iam_resource-based-policies.html).<br>Related operations:<br>- GeneratePinData<br>- VerifyPinData
- HTTP: `POST /pindata/translate` (success 200)
- CLI: `aws payment-cryptography-data translate-pin-data`
- boto3: `translate_pin_data` (client `payment-cryptography-data`)
- IAM actions: `payment-cryptography:TranslatePinData`

Request (`TranslatePinDataInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `IncomingKeyIdentifier` | string | body | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `keyARN` of the encryption key under which incoming PIN block data is encrypted. This key type can be PEK, BDK, or DK (ZKA) key.<br>For dynamic keys, it is the `keyARN` of KEK of the TR-31 wrapped PEK. For ECDH, it is the `keyARN` of the asymmetric ECC key. |
| `OutgoingKeyIdentifier` | string | body | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `keyARN` of the encryption key for encrypting outgoing PIN block data. This key type can be PEK, BDK, or DK (ZKA) key.<br>For ECDH, it is the `keyARN` of the asymmetric ECC key. |
| `IncomingTranslationAttributes` | [TranslationIsoFormats](shapes-1.md#translationisoformats) | body | yes |  | The format of the incoming PIN block data for translation within Amazon Web Services Payment Cryptography. |
| `OutgoingTranslationAttributes` | [TranslationIsoFormats](shapes-1.md#translationisoformats) | body | yes |  | The format of the outgoing PIN block data after translation by Amazon Web Services Payment Cryptography. |
| `EncryptedPinBlock` | string | body | yes | length 16..32; pattern `^(?:[0-9a-fA-F][0-9a-fA-F])+$`; sensitive | The encrypted PIN block data that Amazon Web Services Payment Cryptography translates. |
| `IncomingDukptAttributes` | [DukptDerivationAttributes](shapes-1.md#dukptderivationattributes) | body | no |  | The attributes and values to use for incoming DUKPT encryption key for PIN block translation. |
| `OutgoingDukptAttributes` | [DukptDerivationAttributes](shapes-1.md#dukptderivationattributes) | body | no |  | The attributes and values to use for outgoing DUKPT encryption key after PIN block translation. |
| `IncomingWrappedKey` | [WrappedKey](shapes-1.md#wrappedkey) | body | no |  | The WrappedKeyBlock containing the encryption key under which incoming PIN block data is encrypted. |
| `OutgoingWrappedKey` | [WrappedKey](shapes-1.md#wrappedkey) | body | no |  | The WrappedKeyBlock containing the encryption key for encrypting outgoing PIN block data. |
| `IncomingAs2805Attributes` | [As2805PekDerivationAttributes](shapes-1.md#as2805pekderivationattributes) | body | no |  | The attributes and values to use for incoming AS2805 encryption key for PIN block translation. |
| `IncomingZkaAttributes` | [IncomingZkaPekDerivationAttributes](shapes-1.md#incomingzkapekderivationattributes) | body | no |  | The attributes and values to use for incoming DK (ZKA) key for PIN block translation. These attributes are required when the incoming key is a DK (ZKA) key, and you can't use them with any other incoming key. |
| `OutgoingZkaAttributes` | [OutgoingZkaPekDerivationAttributes](shapes-1.md#outgoingzkapekderivationattributes) | body | no |  | The attributes and values to use for outgoing DK (ZKA) key after PIN block translation. These attributes are optional, and you can use them only when the outgoing key is a DK (ZKA) key. |

Response (`TranslatePinDataOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PinBlock` | string | body | length 16..32; pattern `^[0-9a-fA-F]+$`; sensitive | The outgoing encrypted PIN block data after translation. |
| `KeyArn` | string | body | length 70..150; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:key/[0-9a-zA-Z]{16,64}$` | The `keyARN` of the encryption key that Amazon Web Services Payment Cryptography uses to encrypt outgoing PIN block data after translation. |
| `KeyCheckValue` | string | body | length 4..16; pattern `^[0-9a-fA-F]+$` | The key check value (KCV) of the encryption key. The KCV is used to check if all parties holding a given key have the same key or to detect that a key has changed.<br>Amazon Web Services Payment Cryptography computes the KCV according to the CMAC specification. |
| `RandomValue` | string | body | length 32..32; pattern `^[0-9a-fA-F]{32}$`; sensitive | This is the random value used to derive the outgoing PIN block session key. Amazon Web Services Payment Cryptography returns it only when the outgoing key is a DK (ZKA) key. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `VerifyAuthRequestCryptogram`

- Verifies Authorization Request Cryptogram (ARQC) for a EMV chip payment card authorization. For more information, see [Verify auth request cryptogram](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/data-operations.verifyauthrequestcryptogram.html) in the Amazon Web Services Payment Cryptography User Guide.<br>ARQC generation is done outside of Amazon Web Services Payment Cryptography and is typically generated on a point of sale terminal for an EMV chip card to obtain payment authorization during transaction time. For ARQC verification, you must first import the ARQC generated outside of Amazon Web Services Payment Cryptography by calling [ImportKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_ImportKey.html). This operation uses the imported ARQC and an major encryption key (DUKPT) created by calling [CreateKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_CreateKey.html) to either provide a boolean ARQC verification result or provide an APRC (Authorization Response Cryptogram) response using Method 1 or Method 2. The `ARPC_METHOD_1` uses `AuthResponseCode` to generate ARPC and `ARPC_METHOD_2` uses `CardStatusUpdate` to generate ARPC.<br>For information about valid keys for this operation, see [Understanding key attributes](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/keys-validattributes.html) and [Key types for specific data operations](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/crypto-ops-validkeys-ops.html) in the Amazon Web Services Payment Cryptography User Guide.<br>Cross-account use: This operation supports cross-account use when the key has a resource-based policy that grants access. For more information, see [Resource-based policies](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/security_iam_resource-based-policies.html).<br>Related operations:<br>- VerifyCardValidationData<br>- VerifyPinData
- HTTP: `POST /cryptogram/verify` (success 200)
- CLI: `aws payment-cryptography-data verify-auth-request-cryptogram`
- boto3: `verify_auth_request_cryptogram` (client `payment-cryptography-data`)
- IAM actions: `payment-cryptography:VerifyAuthRequestCryptogram`

Request (`VerifyAuthRequestCryptogramInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `KeyIdentifier` | string | body | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `keyARN` of the major encryption key that Amazon Web Services Payment Cryptography uses for ARQC verification. |
| `TransactionData` | string | body | yes | length 2..1024; pattern `^[0-9a-fA-F]+$`; sensitive | The transaction data that Amazon Web Services Payment Cryptography uses for ARQC verification. The same transaction is used for ARQC generation outside of Amazon Web Services Payment Cryptography. |
| `AuthRequestCryptogram` | string | body | yes | length 16..16; pattern `^[0-9a-fA-F]+$`; sensitive | The auth request cryptogram imported into Amazon Web Services Payment Cryptography for ARQC verification using a major encryption key and transaction data. |
| `MajorKeyDerivationMode` | [MajorKeyDerivationMode](shapes-1.md#majorkeyderivationmode) | body | yes |  | The method to use when deriving the major encryption key for ARQC verification within Amazon Web Services Payment Cryptography. The same key derivation mode was used for ARQC generation outside of Amazon Web Services Payment Cryptography. |
| `SessionKeyDerivationAttributes` | [SessionKeyDerivation](shapes-1.md#sessionkeyderivation) | body | yes |  | The attributes and values to use for deriving a session key for ARQC verification within Amazon Web Services Payment Cryptography. The same attributes were used for ARQC generation outside of Amazon Web Services Payment Cryptography. |
| `AuthResponseAttributes` | [CryptogramAuthResponse](shapes-1.md#cryptogramauthresponse) | body | no |  | The attributes and values for auth request cryptogram verification. These parameters are required in case using ARPC Method 1 or Method 2 for ARQC verification. |

Response (`VerifyAuthRequestCryptogramOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `KeyArn` | string | body | length 70..150; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:key/[0-9a-zA-Z]{16,64}$` | The `keyARN` of the major encryption key that Amazon Web Services Payment Cryptography uses for ARQC verification. |
| `KeyCheckValue` | string | body | length 4..16; pattern `^[0-9a-fA-F]+$` | The key check value (KCV) of the encryption key. The KCV is used to check if all parties holding a given key have the same key or to detect that a key has changed.<br>Amazon Web Services Payment Cryptography computes the KCV according to the CMAC specification. |
| `AuthResponseValue` | string | body | length 1..16; pattern `^[0-9a-fA-F]+$`; sensitive | The result for ARQC verification or ARPC generation within Amazon Web Services Payment Cryptography. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception), [`VerificationFailedException`](shapes-1.md#verificationfailedexception)

### `VerifyCardValidationData`

- Verifies card-related validation data using algorithms such as Card Verification Values (CVV/CVV2), Dynamic Card Verification Values (dCVV/dCVV2) and Card Security Codes (CSC). For more information, see [Verify card data](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/verify-card-data.html) in the Amazon Web Services Payment Cryptography User Guide.<br>This operation validates the CVV or CSC codes that is printed on a payment credit or debit card during card payment transaction. The input values are typically provided as part of an inbound transaction to an issuer or supporting platform partner. Amazon Web Services Payment Cryptography uses CVV or CSC, PAN (Primary Account Number) and expiration date of the card to check its validity during transaction processing. In this operation, the CVK (Card Verification Key) encryption key for use with card data verification is same as the one in used for GenerateCardValidationData.<br>For information about valid keys for this operation, see [Understanding key attributes](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/keys-validattributes.html) and [Key types for specific data operations](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/crypto-ops-validkeys-ops.html) in the Amazon Web Services Payment Cryptography User Guide.<br>Cross-account use: This operation supports cross-account use when the key has a resource-based policy that grants access. For more information, see [Resource-based policies](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/security_iam_resource-based-policies.html).<br>Related operations:<br>- GenerateCardValidationData<br>- VerifyAuthRequestCryptogram<br>- VerifyPinData
- HTTP: `POST /cardvalidationdata/verify` (success 200)
- CLI: `aws payment-cryptography-data verify-card-validation-data`
- boto3: `verify_card_validation_data` (client `payment-cryptography-data`)
- IAM actions: `payment-cryptography:VerifyCardValidationData`

Request (`VerifyCardValidationDataInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `KeyIdentifier` | string | body | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `keyARN` of the CVK encryption key that Amazon Web Services Payment Cryptography uses to verify card data. |
| `PrimaryAccountNumber` | string | body | yes | length 12..19; pattern `^[0-9]+$`; sensitive | The Primary Account Number (PAN), a unique identifier for a payment credit or debit card that associates the card with a specific account holder. |
| `VerificationAttributes` | [CardVerificationAttributes](shapes-1.md#cardverificationattributes) | body | yes |  | The algorithm to use for verification of card data within Amazon Web Services Payment Cryptography. |
| `ValidationData` | string | body | yes | length 3..5; pattern `^[0-9]+$`; sensitive | The CVV or CSC value for use for card data verification within Amazon Web Services Payment Cryptography. |

Response (`VerifyCardValidationDataOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `KeyArn` | string | body | length 70..150; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:key/[0-9a-zA-Z]{16,64}$` | The `keyARN` of the CVK encryption key that Amazon Web Services Payment Cryptography uses to verify CVV or CSC. |
| `KeyCheckValue` | string | body | length 4..16; pattern `^[0-9a-fA-F]+$` | The key check value (KCV) of the encryption key. The KCV is used to check if all parties holding a given key have the same key or to detect that a key has changed.<br>Amazon Web Services Payment Cryptography computes the KCV according to the CMAC specification. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception), [`VerificationFailedException`](shapes-1.md#verificationfailedexception)

### `VerifyMac`

- Verifies a Message Authentication Code (MAC).<br>You can use this operation to verify MAC for message data authentication such as . In this operation, you must use the same message data, secret encryption key and MAC algorithm that was used to generate MAC. You can use this operation to verify a DUPKT, CMAC, HMAC or EMV MAC by setting generation attributes and algorithm to the associated values.<br>To verify a MAC using DK (ZKA) session key derivation, you must already have a DK (ZKA) key in your account with `KeyUsage` set to `TR31_11_ZKA_MASTER_KEY`, `KeyAlgorithm` set to `TDES_2KEY`, and `KeyModesOfUse` set to `DeriveKey`.<br>For information about valid keys for this operation, see [Understanding key attributes](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/keys-validattributes.html) and [Key types for specific data operations](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/crypto-ops-validkeys-ops.html) in the Amazon Web Services Payment Cryptography User Guide.<br>Cross-account use: This operation supports cross-account use when the key has a resource-based policy that grants access. For more information, see [Resource-based policies](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/security_iam_resource-based-policies.html).<br>Related operations:<br>- GenerateMac
- HTTP: `POST /mac/verify` (success 200)
- CLI: `aws payment-cryptography-data verify-mac`
- boto3: `verify_mac` (client `payment-cryptography-data`)
- IAM actions: `payment-cryptography:VerifyMac`

Request (`VerifyMacInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `KeyIdentifier` | string | body | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `keyARN` of the encryption key that Amazon Web Services Payment Cryptography uses to verify MAC data. |
| `MessageData` | string | body | yes | length 2..8192; pattern `^(?:[0-9a-fA-F][0-9a-fA-F])+$`; sensitive | The data on for which MAC is under verification. This value must be hexBinary. |
| `Mac` | string | body | yes | length 4..128; pattern `^(?:[0-9a-fA-F][0-9a-fA-F])+$`; sensitive | The MAC being verified. |
| `VerificationAttributes` | [MacAttributes](shapes-1.md#macattributes) | body | yes |  | The attributes and data values to use for MAC verification within Amazon Web Services Payment Cryptography. |
| `MacLength` | integer | body | no | range 4..32 | The length of the MAC. The unit and valid values depend on the MAC algorithm:<br>- `ISO9797_ALGORITHM1`, `ISO9797_ALGORITHM3`, and `CMAC` with a TDES key: 8 or 16 hexadecimal characters.<br>- `CMAC` with an AES key: 8, 16, or 32 hexadecimal characters.<br>- `AS2805_4_1`: 8 hexadecimal characters.<br>- `DukptCmac`, `DukptIso9797Algorithm1`, and `DukptIso9797Algorithm3`:<br>- TDES working key: 8 or 16 hexadecimal characters.<br>- AES working key: 8, 16, or 32 hexadecimal characters.<br>- `EmvMac`: 4 or 8 bytes.<br>- `ZkaVerify`: 8 or 16 hexadecimal characters.<br>- HMAC: this value is currently ignored. `Mac` must be the full output of the hash algorithm: 56, 64, 96, or 128 hexadecimal characters for SHA-224, SHA-256, SHA-384, or SHA-512.<br>For `ISO9797_ALGORITHM1`, `ISO9797_ALGORITHM3`, `CMAC`, and `ZkaVerify`, the number of hexadecimal characters in `Mac` must equal this value. |

Response (`VerifyMacOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `KeyArn` | string | body | length 70..150; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:key/[0-9a-zA-Z]{16,64}$` | The `keyARN` of the encryption key that Amazon Web Services Payment Cryptography uses for MAC verification. |
| `KeyCheckValue` | string | body | length 4..16; pattern `^[0-9a-fA-F]+$` | The key check value (KCV) of the encryption key. The KCV is used to check if all parties holding a given key have the same key or to detect that a key has changed.<br>Amazon Web Services Payment Cryptography computes the KCV according to the CMAC specification. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception), [`VerificationFailedException`](shapes-1.md#verificationfailedexception)

### `VerifyPinData`

- Verifies pin-related data such as PIN and PIN Offset using algorithms including VISA PVV, IBM3624, and stored PIN block comparison. For more information, see [Verify PIN data](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/verify-pin-data.html) in the Amazon Web Services Payment Cryptography User Guide.<br>A card holder PIN data is never transmitted in clear to or from Amazon Web Services Payment Cryptography. For VISA PVV and IBM3624 methods, this operation uses a PIN Verification Key (PVK) for PIN or PIN Offset verification and a PIN Encryption Key (PEK) to decrypt the incoming `EncryptedPinBlock`. For the stored PIN block comparison method, both keys are PIN Encryption Keys (PEKs), and Amazon Web Services Payment Cryptography compares the PIN in the incoming `EncryptedPinBlock` with the PIN in the stored encrypted PIN block.<br>For information about valid keys for this operation, see [Understanding key attributes](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/keys-validattributes.html) and [Key types for specific data operations](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/crypto-ops-validkeys-ops.html) in the Amazon Web Services Payment Cryptography User Guide.<br>Cross-account use: This operation supports cross-account use when the key has a resource-based policy that grants access. For more information, see [Resource-based policies](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/security_iam_resource-based-policies.html).<br>Related operations:<br>- GeneratePinData<br>- TranslatePinData
- HTTP: `POST /pindata/verify` (success 200)
- CLI: `aws payment-cryptography-data verify-pin-data`
- boto3: `verify_pin_data` (client `payment-cryptography-data`)
- IAM actions: `payment-cryptography:VerifyPinData`

Request (`VerifyPinDataInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `VerificationKeyIdentifier` | string | body | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `keyARN` of the PIN verification key. For VISA PVV and IBM3624 methods, this is a PIN Verification Key (PVK). For the stored PIN block comparison method (`StoredPinBlock`), this is a PIN Encryption Key (PEK) that corresponds to the stored encrypted PIN block. |
| `EncryptionKeyIdentifier` | string | body | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `keyARN` of the encryption key under which the PIN block data is encrypted. This key type can be PEK or BDK. For the `StoredPinBlock` verification method, the key under which the PIN block is encrypted must be a PEK. |
| `VerificationAttributes` | [PinVerificationAttributes](shapes-1.md#pinverificationattributes) | body | yes |  | The attributes and values for PIN data verification. |
| `EncryptedPinBlock` | string | body | yes | length 16..32; pattern `^[0-9a-fA-F]+$`; sensitive | The encrypted PIN block data that Amazon Web Services Payment Cryptography verifies. |
| `PrimaryAccountNumber` | string | body | no | length 12..19; pattern `^[0-9]+$`; sensitive | The Primary Account Number (PAN), a unique identifier for a payment credit or debit card that associates the card with a specific account holder.<br>For the PAN field of `ISO_FORMAT_0` and `ISO_FORMAT_3` PIN blocks, Amazon Web Services Payment Cryptography assumes that a PAN of exactly 12 digits does not include a check digit, and uses all 12 digits. `ISO_FORMAT_4` PIN blocks use the full PAN.<br>To use the `StoredPinBlock` verification method, you must specify the PAN. Specify the card's full PAN, without truncating or padding it. If the PAN is 12 digits, see the `PinBlockFormat` member of `StoredPinBlockVerification` for how to build the PIN blocks. |
| `PinBlockFormat` | [PinBlockFormatForPinData](shapes-1.md#pinblockformatforpindata) | body | yes |  | The PIN encoding format for pin data generation as specified in ISO 9564. Amazon Web Services Payment Cryptography supports `ISO_FORMAT_0`, `ISO_FORMAT_3`, and `ISO_FORMAT_4`.<br>The `ISO_FORMAT_0` PIN block format is equivalent to the ANSI X9.8, VISA-1, and ECI-1 PIN block formats. It is similar to a VISA-4 PIN block format. It supports a PIN from 4 to 12 digits in length.<br>The `ISO_FORMAT_3` PIN block format is the same as `ISO_FORMAT_0` except that the fill digits are random values from 10 to 15.<br>The `ISO_FORMAT_4` PIN block format is the AES PIN block format, so the key that encrypts it must be an AES key.<br>For the `StoredPinBlock` verification method, this format can differ from the format of the stored PIN block. |
| `PinDataLength` | integer | body | no | range 4..12 | The length of PIN being verified. This value can be from 4 to 12 digits. If you do not specify this parameter, the entire PIN length that is protected by the offset value is validated. The `StoredPinBlock` verification method doesn't use this parameter and always compares the whole PIN.<br>Important:<br>If you want to validate only a part of the PIN, use the `PinDataLength` parameter. For example, if `PinDataLength` is set to 4 but the actual PIN is 6 digits, only the rightmost 4 digits are validated and 2 digits are not checked. You might do this intentionally if the cardholder PIN is 6 digits but the incoming PIN is only 4 digits, such as when the incoming network or merchant only supports a 4-digit PIN. |
| `DukptAttributes` | [DukptAttributes](shapes-1.md#dukptattributes) | body | no |  | The attributes and values for the DUKPT encrypted PIN block data. |
| `EncryptionWrappedKey` | [WrappedKey](shapes-1.md#wrappedkey) | body | no |  |  |

Response (`VerifyPinDataOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `VerificationKeyArn` | string | body | length 70..150; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:key/[0-9a-zA-Z]{16,64}$` | The `keyARN` of the PIN encryption key that Amazon Web Services Payment Cryptography uses for PIN or PIN Offset verification. |
| `VerificationKeyCheckValue` | string | body | length 4..16; pattern `^[0-9a-fA-F]+$` | The key check value (KCV) of the encryption key. The KCV is used to check if all parties holding a given key have the same key or to detect that a key has changed.<br>Amazon Web Services Payment Cryptography computes the KCV according to the CMAC specification. |
| `EncryptionKeyArn` | string | body | length 70..150; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:key/[0-9a-zA-Z]{16,64}$` | The `keyARN` of the PEK that Amazon Web Services Payment Cryptography uses for encrypted pin block generation. |
| `EncryptionKeyCheckValue` | string | body | length 4..16; pattern `^[0-9a-fA-F]+$` | The key check value (KCV) of the encryption key. The KCV is used to check if all parties holding a given key have the same key or to detect that a key has changed.<br>Amazon Web Services Payment Cryptography computes the KCV according to the CMAC specification. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception), [`VerificationFailedException`](shapes-1.md#verificationfailedexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/payment-cryptography-data/service/2022-02-03/payment-cryptography-data-2022-02-03.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_payment-cryptography.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `DecryptData`: `payment-cryptography:DecryptData` (linked to https://docs.aws.amazon.com/payment-cryptography/latest/DataAPIReference/API_DecryptData.html) | `EncryptData`: `payment-cryptography:EncryptData` (linked to https://docs.aws.amazon.com/payment-cryptography/latest/DataAPIReference/API_EncryptData.html) | `GenerateAs2805KekValidation`: `payment-cryptography:GenerateAs2805KekValidation` (linked to https://docs.aws.amazon.com/payment-cryptography/latest/DataAPIReference/API_GenerateAs2805KekValidation.html) | `GenerateAuthRequestCryptogram`: `payment-cryptography:GenerateAuthRequestCryptogram` (linked to https://docs.aws.amazon.com/payment-cryptography/latest/DataAPIReference/API_GenerateAuthRequestCryptogram.html) | `GenerateCardValidationData`: `payment-cryptography:GenerateCardValidationData` (linked to https://docs.aws.amazon.com/payment-cryptography/latest/DataAPIReference/API_GenerateCardValidationData.html) | `GenerateMac`: `payment-cryptography:GenerateMac` (linked to https://docs.aws.amazon.com/payment-cryptography/latest/DataAPIReference/API_GenerateMac.html) | `GenerateMacEmvPinChange`: `payment-cryptography:GenerateMacEmvPinChange` (linked to https://docs.aws.amazon.com/payment-cryptography/latest/DataAPIReference/API_GenerateMacEmvPinChange.html) | `GeneratePinData`: `payment-cryptography:GeneratePinData` (linked to https://docs.aws.amazon.com/payment-cryptography/latest/DataAPIReference/API_GeneratePinData.html) | `ReEncryptData`: `payment-cryptography:ReEncryptData` (linked to https://docs.aws.amazon.com/payment-cryptography/latest/DataAPIReference/API_ReEncryptData.html) | `TranslateKeyMaterial`: `payment-cryptography:TranslateKeyMaterial` (linked to https://docs.aws.amazon.com/payment-cryptography/latest/DataAPIReference/API_TranslateKeyMaterial.html) | `TranslatePinData`: `payment-cryptography:TranslatePinData` (linked to https://docs.aws.amazon.com/payment-cryptography/latest/DataAPIReference/API_TranslatePinData.html) | `VerifyAuthRequestCryptogram`: `payment-cryptography:VerifyAuthRequestCryptogram` (linked to https://docs.aws.amazon.com/payment-cryptography/latest/DataAPIReference/API_VerifyAuthRequestCryptogram.html) | `VerifyCardValidationData`: `payment-cryptography:VerifyCardValidationData` (linked to https://docs.aws.amazon.com/payment-cryptography/latest/DataAPIReference/API_VerifyCardValidationData.html) | `VerifyMac`: `payment-cryptography:VerifyMac` (linked to https://docs.aws.amazon.com/payment-cryptography/latest/DataAPIReference/API_VerifyMac.html) | `VerifyPinData`: `payment-cryptography:VerifyPinData` (linked to https://docs.aws.amazon.com/payment-cryptography/latest/DataAPIReference/API_VerifyPinData.html).
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/payment-cryptography-data/2022-02-03/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Source inconsistency: the model documentation of `GeneratePinDataInput.PinBlockFormat` writes the values as `ISO_Format_0`, `ISO_Format_3` and `ISO_Format_4`; the values of [PinBlockFormatForPinData](shapes-1.md#pinblockformatforpindata) are `ISO_FORMAT_0`, `ISO_FORMAT_1`, `ISO_FORMAT_3` and `ISO_FORMAT_4`. Send the upper-case values. The table keeps the model text.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/payment-cryptography-data/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
