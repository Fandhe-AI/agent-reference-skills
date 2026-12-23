---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/payment-cryptography-data/service/2022-02-03/payment-cryptography-data-2022-02-03.json
---

# Payment Cryptography Data Plane data types (payment-cryptography-data)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `payment-cryptography-data`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/payment-cryptography-data/service/2022-02-03/payment-cryptography-data-2022-02-03.json#L5083-L5089 (shape `TranslationPinDataIsoFormat1`, lines 5083-5089 of the model file, verbatim):

```json
    "com.amazonaws.paymentcryptographydata#TranslationPinDataIsoFormat1": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>Parameters that are required for ISO9564 PIN format 1 translation.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AmexAttributes

- Kind: structure
- Parameters to derive the confidentiality and integrity keys for a payment card using Amex derivation method.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MajorKeyDerivationMode` | [MajorKeyDerivationMode](shapes-1.md#majorkeyderivationmode) | yes |  | The method to use when deriving the master key for a payment card using Amex derivation. |
| `PrimaryAccountNumber` | string | yes | length 12..19; pattern `^[0-9]+$`; sensitive | The Primary Account Number (PAN) of the cardholder. |
| `PanSequenceNumber` | string | yes | length 2..2; pattern `^[0-9]+$` | A number that identifies and differentiates payment cards with the same Primary Account Number (PAN). Typically 00 is used, if no value is provided by the terminal. |
| `ApplicationTransactionCounter` | string | yes | length 4..4; pattern `^[0-9a-fA-F]+$` | The transaction counter of the current transaction that is provided by the terminal during transaction processing. |
| `AuthorizationRequestKeyIdentifier` | string | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `keyArn` of the issuer master key for cryptogram (IMK-AC) for the payment card. |
| `CurrentPinAttributes` | [CurrentPinAttributes](shapes-1.md#currentpinattributes) | no |  | The encrypted pinblock of the old pin stored on the chip card. |

### AmexCardSecurityCodeVersion1

- Kind: structure
- Card data parameters that are required to generate a Card Security Code (CSC2) for an AMEX payment card.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CardExpiryDate` | string | yes | length 4..4; pattern `^[0-9]+$`; sensitive | The expiry date of a payment card. |

### AmexCardSecurityCodeVersion2

- Kind: structure
- Card data parameters that are required to generate a Card Security Code (CSC2) for an AMEX payment card.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CardExpiryDate` | string | yes | length 4..4; pattern `^[0-9]+$`; sensitive | The expiry date of a payment card. |
| `ServiceCode` | string | yes | length 3..3; pattern `^[0-9]+$`; sensitive | The service code of the AMEX payment card. This is different from the Card Security Code (CSC). |

### As2805KekValidationType

- Kind: union
- Parameter information for generating a random key for KEK validation to perform node-to-node initialization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KekValidationRequest` | [KekValidationRequest](shapes-1.md#kekvalidationrequest) | no |  | Parameter information for generating a KEK validation request during node-to-node initialization. |
| `KekValidationResponse` | [KekValidationResponse](shapes-1.md#kekvalidationresponse) | no |  | Parameter information for generating a KEK validation response during node-to-node initialization. |

### As2805PekDerivationAttributes

- Kind: structure
- Parameter information to use a PEK derived using AS2805.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SystemTraceAuditNumber` | string | yes | length 6..6; pattern `^[0-9]+$` | The system trace audit number for the transaction. |
| `TransactionAmount` | string | yes | length 12..12; pattern `^[0-9]+$` | The transaction amount for the transaction. |

### AsymmetricEncryptionAttributes

- Kind: structure
- Parameters for plaintext encryption using asymmetric keys.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PaddingType` | [PaddingType](shapes-1.md#paddingtype) | no |  | The padding to be included with the data. |

### CardGenerationAttributes

- Kind: union
- Card data parameters that are required to generate Card Verification Values (CVV/CVV2), Dynamic Card Verification Values (dCVV/dCVV2), or Card Security Codes (CSC).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AmexCardSecurityCodeVersion1` | [AmexCardSecurityCodeVersion1](shapes-1.md#amexcardsecuritycodeversion1) | no |  |  |
| `AmexCardSecurityCodeVersion2` | [AmexCardSecurityCodeVersion2](shapes-1.md#amexcardsecuritycodeversion2) | no |  | Card data parameters that are required to generate a Card Security Code (CSC2) for an AMEX payment card. |
| `CardVerificationValue1` | [CardVerificationValue1](shapes-1.md#cardverificationvalue1) | no |  | Card data parameters that are required to generate Card Verification Value (CVV) for the payment card. |
| `CardVerificationValue2` | [CardVerificationValue2](shapes-1.md#cardverificationvalue2) | no |  | Card data parameters that are required to generate Card Verification Value (CVV2) for the payment card. |
| `CardHolderVerificationValue` | [CardHolderVerificationValue](shapes-1.md#cardholderverificationvalue) | no |  | Card data parameters that are required to generate a cardholder verification value for the payment card. |
| `DynamicCardVerificationCode` | [DynamicCardVerificationCode](shapes-1.md#dynamiccardverificationcode) | no |  | Card data parameters that are required to generate CDynamic Card Verification Code (dCVC) for the payment card. |
| `DynamicCardVerificationValue` | [DynamicCardVerificationValue](shapes-1.md#dynamiccardverificationvalue) | no |  | Card data parameters that are required to generate CDynamic Card Verification Value (dCVV) for the payment card. |

### CardHolderVerificationValue

- Kind: structure
- Card data parameters that are required to generate a cardholder verification value for the payment card.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UnpredictableNumber` | string | yes | length 2..8; pattern `^[0-9a-fA-F]+$` | A random number generated by the issuer. |
| `PanSequenceNumber` | string | yes | length 2..2; pattern `^[0-9]+$` | A number that identifies and differentiates payment cards with the same Primary Account Number (PAN). |
| `ApplicationTransactionCounter` | string | yes | length 2..4; pattern `^[0-9a-fA-F]+$` | The transaction counter value that comes from a point of sale terminal. |

### CardVerificationAttributes

- Kind: union
- Card data parameters that are requried to verify Card Verification Values (CVV/CVV2), Dynamic Card Verification Values (dCVV/dCVV2), or Card Security Codes (CSC).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AmexCardSecurityCodeVersion1` | [AmexCardSecurityCodeVersion1](shapes-1.md#amexcardsecuritycodeversion1) | no |  |  |
| `AmexCardSecurityCodeVersion2` | [AmexCardSecurityCodeVersion2](shapes-1.md#amexcardsecuritycodeversion2) | no |  | Card data parameters that are required to verify a Card Security Code (CSC2) for an AMEX payment card. |
| `CardVerificationValue1` | [CardVerificationValue1](shapes-1.md#cardverificationvalue1) | no |  | Card data parameters that are required to verify Card Verification Value (CVV) for the payment card. |
| `CardVerificationValue2` | [CardVerificationValue2](shapes-1.md#cardverificationvalue2) | no |  | Card data parameters that are required to verify Card Verification Value (CVV2) for the payment card. |
| `CardHolderVerificationValue` | [CardHolderVerificationValue](shapes-1.md#cardholderverificationvalue) | no |  | Card data parameters that are required to verify a cardholder verification value for the payment card. |
| `DynamicCardVerificationCode` | [DynamicCardVerificationCode](shapes-1.md#dynamiccardverificationcode) | no |  | Card data parameters that are required to verify CDynamic Card Verification Code (dCVC) for the payment card. |
| `DynamicCardVerificationValue` | [DynamicCardVerificationValue](shapes-1.md#dynamiccardverificationvalue) | no |  | Card data parameters that are required to verify CDynamic Card Verification Value (dCVV) for the payment card. |
| `DiscoverDynamicCardVerificationCode` | [DiscoverDynamicCardVerificationCode](shapes-1.md#discoverdynamiccardverificationcode) | no |  | Card data parameters that are required to verify CDynamic Card Verification Code (dCVC) for the payment card. |

### CardVerificationValue1

- Kind: structure
- Card data parameters that are required to verify CVV (Card Verification Value) for the payment card.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CardExpiryDate` | string | yes | length 4..4; pattern `^[0-9]+$`; sensitive | The expiry date of a payment card. |
| `ServiceCode` | string | yes | length 3..3; pattern `^[0-9]+$`; sensitive | The service code of the payment card. This is different from Card Security Code (CSC). |

### CardVerificationValue2

- Kind: structure
- Card data parameters that are required to verify Card Verification Value (CVV2) for the payment card.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CardExpiryDate` | string | yes | length 4..4; pattern `^[0-9]+$`; sensitive | The expiry date of a payment card. |

### CryptogramAuthResponse

- Kind: union
- Parameters that are required for Authorization Response Cryptogram (ARPC) generation after Authorization Request Cryptogram (ARQC) verification is successful.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ArpcMethod1` | [CryptogramVerificationArpcMethod1](shapes-1.md#cryptogramverificationarpcmethod1) | no |  | Parameters that are required for ARPC response generation using method1 after ARQC verification is successful. |
| `ArpcMethod2` | [CryptogramVerificationArpcMethod2](shapes-1.md#cryptogramverificationarpcmethod2) | no |  | Parameters that are required for ARPC response generation using method2 after ARQC verification is successful. |

### CryptogramVerificationArpcMethod1

- Kind: structure
- Parameters that are required for ARPC response generation using method1 after ARQC verification is successful.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthResponseCode` | string | yes | length 4..4; pattern `^[0-9a-fA-F]+$` | The auth code used to calculate APRC after ARQC verification is successful. This is the same auth code used for ARQC generation outside of Amazon Web Services Payment Cryptography. |

### CryptogramVerificationArpcMethod2

- Kind: structure
- Parameters that are required for ARPC response generation using method2 after ARQC verification is successful.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CardStatusUpdate` | string | yes | length 8..8; pattern `^[0-9a-fA-F]+$` | The data indicating whether the issuer approves or declines an online transaction using an EMV chip card. |
| `ProprietaryAuthenticationData` | string | no | length 1..16; pattern `^[0-9a-fA-F]+$`; sensitive | The proprietary authentication data used by issuer for communication during online transaction using an EMV chip card. |

### CurrentPinAttributes

- Kind: structure
- The parameter values of the current PIN to be changed on the EMV chip card.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CurrentPinPekIdentifier` | string | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `keyArn` of the current PIN PEK. |
| `CurrentEncryptedPinBlock` | string | yes | length 16..16; pattern `^[0-9a-fA-F]+$`; sensitive | The encrypted pinblock of the current pin stored on the chip card. |

### DerivationMethodAttributes

- Kind: union
- Parameters to derive the payment card specific confidentiality and integrity keys.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EmvCommon` | [EmvCommonAttributes](shapes-1.md#emvcommonattributes) | no |  | Parameters to derive the confidentiality and integrity keys for a payment card using Emv common derivation method. |
| `Amex` | [AmexAttributes](shapes-1.md#amexattributes) | no |  | Parameters to derive the confidentiality and integrity keys for a payment card using Amex derivation method. |
| `Visa` | [VisaAttributes](shapes-1.md#visaattributes) | no |  | Parameters to derive the confidentiality and integrity keys for a a payment card using Visa derivation method. |
| `Emv2000` | [Emv2000Attributes](shapes-1.md#emv2000attributes) | no |  | Parameters to derive the confidentiality and integrity keys for a payment card using Emv2000 derivation method. |
| `Mastercard` | [MasterCardAttributes](shapes-1.md#mastercardattributes) | no |  | Parameters to derive the confidentiality and integrity keys for a payment card using Mastercard derivation method. |

### DiffieHellmanDerivationData

- Kind: union
- The shared information used when deriving a key using ECDH.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SharedInformation` | string | no | length 2..2048; pattern `^(?:[0-9a-fA-F][0-9a-fA-F])+$` | A string containing information that binds the ECDH derived key to the two parties involved or to the context of the key.<br>It may include details like identities of the two parties deriving the key, context of the operation, session IDs, and optionally a nonce. It must not contain zero bytes. It is not recommended to reuse shared information for multiple ECDH key derivations, as it could result in derived key material being the same across different derivations. |

### DiscoverDynamicCardVerificationCode

- Kind: structure
- Parameters that are required to generate or verify dCVC (Dynamic Card Verification Code).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CardExpiryDate` | string | yes | length 4..4; pattern `^[0-9]+$`; sensitive | The expiry date of a payment card. |
| `UnpredictableNumber` | string | yes | length 2..8; pattern `^[0-9a-fA-F]+$` | A random number that is generated by the issuer. |
| `ApplicationTransactionCounter` | string | yes | length 2..4; pattern `^[0-9a-fA-F]+$` | The transaction counter value that comes from the terminal. |

### DukptAttributes

- Kind: structure
- Parameters that are used for Derived Unique Key Per Transaction (DUKPT) derivation algorithm.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeySerialNumber` | string | yes | length 16..24; pattern `^(?:[0-9a-fA-F]{16}\|[0-9a-fA-F]{20}\|[0-9a-fA-F]{24})$` | The unique identifier known as Key Serial Number (KSN) that comes from an encrypting device using DUKPT encryption method. The KSN is derived from the encrypting device unique identifier and an internal transaction counter. |
| `DukptDerivationType` | [DukptDerivationType](shapes-1.md#dukptderivationtype) | yes |  | The key type derived using DUKPT from a Base Derivation Key (BDK) and Key Serial Number (KSN). This must be less than or equal to the strength of the BDK. For example, you can't use `AES_128` as a derivation type for a BDK of `AES_128` or `TDES_2KEY`. |

### DukptDerivationAttributes

- Kind: structure
- Parameters required for encryption or decryption of data using DUKPT.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeySerialNumber` | string | yes | length 16..24; pattern `^(?:[0-9a-fA-F]{16}\|[0-9a-fA-F]{20}\|[0-9a-fA-F]{24})$` | The unique identifier known as Key Serial Number (KSN) that comes from an encrypting device using DUKPT encryption method. The KSN is derived from the encrypting device unique identifier and an internal transaction counter. |
| `DukptKeyDerivationType` | [DukptDerivationType](shapes-1.md#dukptderivationtype) | no |  | The key type derived using DUKPT from a Base Derivation Key (BDK) and Key Serial Number (KSN). This must be less than or equal to the strength of the BDK. For example, you can't use `AES_128` as a derivation type for a BDK of `AES_128` or `TDES_2KEY` |
| `DukptKeyVariant` | [DukptKeyVariant](shapes-1.md#dukptkeyvariant) | no |  | The type of use of DUKPT, which can be for incoming data decryption, outgoing data encryption, or both. |

### DukptDerivationType

- Kind: enum

| Value | Description |
|---|---|
| `TDES_2KEY` |  |
| `TDES_3KEY` |  |
| `AES_128` |  |
| `AES_192` |  |
| `AES_256` |  |

### DukptEncryptionAttributes

- Kind: structure
- Parameters that are required to encrypt plaintext data using DUKPT.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeySerialNumber` | string | yes | length 16..24; pattern `^(?:[0-9a-fA-F]{16}\|[0-9a-fA-F]{20}\|[0-9a-fA-F]{24})$` | The unique identifier known as Key Serial Number (KSN) that comes from an encrypting device using DUKPT encryption method. The KSN is derived from the encrypting device unique identifier and an internal transaction counter. |
| `Mode` | [DukptEncryptionMode](shapes-1.md#dukptencryptionmode) | no |  | The block cipher method to use for encryption.<br>The default is CBC. |
| `DukptKeyDerivationType` | [DukptDerivationType](shapes-1.md#dukptderivationtype) | no |  | The key type encrypted using DUKPT from a Base Derivation Key (BDK) and Key Serial Number (KSN). This must be less than or equal to the strength of the BDK. For example, you can't use `AES_128` as a derivation type for a BDK of `AES_128` or `TDES_2KEY` |
| `DukptKeyVariant` | [DukptKeyVariant](shapes-1.md#dukptkeyvariant) | no |  | The type of use of DUKPT, which can be incoming data decryption, outgoing data encryption, or both. |
| `InitializationVector` | string | no | length 16..32; pattern `^(?:[0-9a-fA-F]{16}\|[0-9a-fA-F]{32})$`; sensitive | An input used to provide the intial state. If no value is provided, Amazon Web Services Payment Cryptography defaults it to zero. |

### DukptEncryptionMode

- Kind: enum

| Value | Description |
|---|---|
| `ECB` |  |
| `CBC` |  |

### DukptKeyVariant

- Kind: enum

| Value | Description |
|---|---|
| `BIDIRECTIONAL` |  |
| `REQUEST` |  |
| `RESPONSE` |  |

### DynamicCardVerificationCode

- Kind: structure
- Parameters that are required to generate or verify Dynamic Card Verification Value (dCVV).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UnpredictableNumber` | string | yes | length 2..8; pattern `^[0-9a-fA-F]+$` | A random number generated by the issuer. |
| `PanSequenceNumber` | string | yes | length 2..2; pattern `^[0-9]+$` | A number that identifies and differentiates payment cards with the same Primary Account Number (PAN). |
| `ApplicationTransactionCounter` | string | yes | length 2..4; pattern `^[0-9a-fA-F]+$` | The transaction counter value that comes from the terminal. |
| `TrackData` | string | yes | length 2..160; pattern `^[0-9a-fA-F]+$`; sensitive | The data on the two tracks of magnetic cards used for financial transactions. This includes the cardholder name, PAN, expiration date, bank ID (BIN) and several other numbers the issuing bank uses to validate the data received. |

### DynamicCardVerificationValue

- Kind: structure
- Parameters that are required to generate or verify Dynamic Card Verification Value (dCVV).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PanSequenceNumber` | string | yes | length 2..2; pattern `^[0-9]+$` | A number that identifies and differentiates payment cards with the same Primary Account Number (PAN). |
| `CardExpiryDate` | string | yes | length 4..4; pattern `^[0-9]+$`; sensitive | The expiry date of a payment card. |
| `ServiceCode` | string | yes | length 3..3; pattern `^[0-9]+$`; sensitive | The service code of the payment card. This is different from Card Security Code (CSC). |
| `ApplicationTransactionCounter` | string | yes | length 2..4; pattern `^[0-9a-fA-F]+$` | The transaction counter value that comes from the terminal. |

### EcdhDerivationAttributes

- Kind: structure
- Parameters required to establish ECDH based key exchange.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateAuthorityPublicKeyIdentifier` | string | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `keyArn` of the certificate that signed the client's `PublicKeyCertificate`. |
| `PublicKeyCertificate` | string | yes | length 1..32768; pattern `^[^\[;\]<>]+$` | The client's public key certificate in PEM format (base64 encoded) to use for ECDH key derivation. |
| `KeyAlgorithm` | [SymmetricKeyAlgorithm](shapes-1.md#symmetrickeyalgorithm) | yes |  | The key algorithm of the derived ECDH key. |
| `KeyDerivationFunction` | [KeyDerivationFunction](shapes-1.md#keyderivationfunction) | yes |  | The key derivation function to use for deriving a key using ECDH. |
| `KeyDerivationHashAlgorithm` | [KeyDerivationHashAlgorithm](shapes-1.md#keyderivationhashalgorithm) | yes |  | The hash type to use for deriving a key using ECDH. |
| `SharedInformation` | string | yes | length 2..2048; pattern `^(?:[0-9a-fA-F][0-9a-fA-F])+$` | A byte string containing information that binds the ECDH derived key to the two parties involved or to the context of the key.<br>It may include details like identities of the two parties deriving the key, context of the operation, session IDs, and optionally a nonce. It must not contain zero bytes, and re-using shared information for multiple ECDH key derivations is not recommended. |

### Emv2000Attributes

- Kind: structure
- Parameters to derive the confidentiality and integrity keys for a payment card using EMV2000 deruv.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MajorKeyDerivationMode` | [MajorKeyDerivationMode](shapes-1.md#majorkeyderivationmode) | yes |  | The method to use when deriving the master key for the payment card. |
| `PrimaryAccountNumber` | string | yes | length 12..19; pattern `^[0-9]+$`; sensitive | The Primary Account Number (PAN) of the cardholder. |
| `PanSequenceNumber` | string | yes | length 2..2; pattern `^[0-9]+$` | A number that identifies and differentiates payment cards with the same Primary Account Number (PAN). Typically 00 is used, if no value is provided by the terminal. |
| `ApplicationTransactionCounter` | string | yes | length 4..4; pattern `^[0-9a-fA-F]+$` | The transaction counter of the current transaction that is provided by the terminal during transaction processing. |

### EmvCommonAttributes

- Kind: structure
- Parameters to derive the confidentiality and integrity keys for an Emv common payment card.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MajorKeyDerivationMode` | [MajorKeyDerivationMode](shapes-1.md#majorkeyderivationmode) | yes |  | The method to use when deriving the master key for the payment card. |
| `PrimaryAccountNumber` | string | yes | length 12..19; pattern `^[0-9]+$`; sensitive | The Primary Account Number (PAN) of the cardholder. |
| `PanSequenceNumber` | string | yes | length 2..2; pattern `^[0-9]+$` | A number that identifies and differentiates payment cards with the same Primary Account Number (PAN). Typically 00 is used, if no value is provided by the terminal. |
| `ApplicationCryptogram` | string | yes | length 16..16; pattern `^[0-9a-fA-F]+$`; sensitive | The application cryptogram for the current transaction that is provided by the terminal during transaction processing. |
| `Mode` | [EmvEncryptionMode](shapes-1.md#emvencryptionmode) | yes |  | The block cipher method to use for encryption. |
| `PinBlockPaddingType` | [PinBlockPaddingType](shapes-1.md#pinblockpaddingtype) | yes |  | The padding to be added to the PIN block prior to encryption.<br>Padding type should be `ISO_IEC_7816_4`, if `PinBlockLengthPosition` is set to `FRONT_OF_PIN_BLOCK`. No padding is required, if `PinBlockLengthPosition` is set to `NONE`. |
| `PinBlockLengthPosition` | [PinBlockLengthPosition](shapes-1.md#pinblocklengthposition) | yes |  | Specifies if PIN block length should be added to front of the pin block.<br>If value is set to `FRONT_OF_PIN_BLOCK`, then PIN block padding type should be `ISO_IEC_7816_4`. |

### EmvEncryptionAttributes

- Kind: structure
- Parameters for plaintext encryption using EMV keys.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MajorKeyDerivationMode` | [EmvMajorKeyDerivationMode](shapes-1.md#emvmajorkeyderivationmode) | yes |  | The EMV derivation mode to use for ICC master key derivation as per EMV version 4.3 book 2. |
| `PrimaryAccountNumber` | string | yes | length 12..19; pattern `^[0-9]+$`; sensitive | The Primary Account Number (PAN), a unique identifier for a payment credit or debit card and associates the card to a specific account holder. |
| `PanSequenceNumber` | string | yes | length 2..2; pattern `^[0-9]+$` | A number that identifies and differentiates payment cards with the same Primary Account Number (PAN). Typically 00 is used, if no value is provided by the terminal. |
| `SessionDerivationData` | string | yes | length 16..16; pattern `^[0-9a-fA-F]+$`; sensitive | The derivation value used to derive the ICC session key. It is typically the application transaction counter value padded with zeros or previous ARQC value padded with zeros as per EMV version 4.3 book 2. |
| `Mode` | [EmvEncryptionMode](shapes-1.md#emvencryptionmode) | no |  | The block cipher method to use for encryption. |
| `InitializationVector` | string | no | length 16..32; pattern `^(?:[0-9a-fA-F]{16}\|[0-9a-fA-F]{32})$`; sensitive | An input used to provide the intial state. If no value is provided, Amazon Web Services Payment Cryptography defaults it to zero. |

### EmvEncryptionMode

- Kind: enum

| Value | Description |
|---|---|
| `ECB` |  |
| `CBC` |  |

### EmvMajorKeyDerivationMode

- Kind: enum

| Value | Description |
|---|---|
| `EMV_OPTION_A` |  |
| `EMV_OPTION_B` |  |

### EncryptionDecryptionAttributes

- Kind: union
- Parameters that are required to perform encryption and decryption operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Symmetric` | [SymmetricEncryptionAttributes](shapes-1.md#symmetricencryptionattributes) | no |  | Parameters that are required to perform encryption and decryption using symmetric keys. |
| `Asymmetric` | [AsymmetricEncryptionAttributes](shapes-1.md#asymmetricencryptionattributes) | no |  |  |
| `Dukpt` | [DukptEncryptionAttributes](shapes-1.md#dukptencryptionattributes) | no |  |  |
| `Emv` | [EmvEncryptionAttributes](shapes-1.md#emvencryptionattributes) | no |  | Parameters for plaintext encryption using EMV keys. |
| `ZkaEncrypt` | [ZkaEncryptAttributes](shapes-1.md#zkaencryptattributes) | no |  | Parameters for plaintext encryption using DK (ZKA) keys. You can use these parameters only with `EncryptData`. |
| `ZkaDecrypt` | [ZkaDecryptAttributes](shapes-1.md#zkadecryptattributes) | no |  | Parameters for ciphertext decryption using DK (ZKA) keys. You can use these parameters only with `DecryptData`. |

### EncryptionMode

- Kind: enum

| Value | Description |
|---|---|
| `ECB` |  |
| `CBC` |  |
| `CFB` |  |
| `CFB1` |  |
| `CFB8` |  |
| `CFB64` |  |
| `CFB128` |  |
| `OFB` |  |

### Ibm3624NaturalPin

- Kind: structure
- Parameters that are required to generate or verify Ibm3624 natural PIN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DecimalizationTable` | string | yes | length 16..16; pattern `^[0-9]+$`; sensitive | The decimalization table to use for IBM 3624 PIN algorithm. The table is used to convert the algorithm intermediate result from hexadecimal characters to decimal. |
| `PinValidationDataPadCharacter` | string | yes | length 1..1; pattern `^[0-9A-F]+$` | The padding character for validation data. |
| `PinValidationData` | string | yes | length 4..16; pattern `^[0-9]+$`; sensitive | The unique data for cardholder identification. |

### Ibm3624PinFromOffset

- Kind: structure
- Parameters that are required to generate or verify Ibm3624 PIN from offset PIN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DecimalizationTable` | string | yes | length 16..16; pattern `^[0-9]+$`; sensitive | The decimalization table to use for IBM 3624 PIN algorithm. The table is used to convert the algorithm intermediate result from hexadecimal characters to decimal. |
| `PinValidationDataPadCharacter` | string | yes | length 1..1; pattern `^[0-9A-F]+$` | The padding character for validation data. |
| `PinValidationData` | string | yes | length 4..16; pattern `^[0-9]+$`; sensitive | The unique data for cardholder identification. |
| `PinOffset` | string | yes | length 4..12; pattern `^[0-9]+$`; sensitive | The PIN offset value. |

### Ibm3624PinOffset

- Kind: structure
- Pparameters that are required to generate or verify Ibm3624 PIN offset PIN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EncryptedPinBlock` | string | yes | length 16..32; pattern `^[0-9a-fA-F]+$`; sensitive | The encrypted PIN block data. According to ISO 9564 standard, a PIN Block is an encoded representation of a payment card Personal Account Number (PAN) and the cardholder Personal Identification Number (PIN). |
| `DecimalizationTable` | string | yes | length 16..16; pattern `^[0-9]+$`; sensitive | The decimalization table to use for IBM 3624 PIN algorithm. The table is used to convert the algorithm intermediate result from hexadecimal characters to decimal. |
| `PinValidationDataPadCharacter` | string | yes | length 1..1; pattern `^[0-9A-F]+$` | The padding character for validation data. |
| `PinValidationData` | string | yes | length 4..16; pattern `^[0-9]+$`; sensitive | The unique data for cardholder identification. |

### Ibm3624PinVerification

- Kind: structure
- Parameters that are required to generate or verify Ibm3624 PIN verification PIN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DecimalizationTable` | string | yes | length 16..16; pattern `^[0-9]+$`; sensitive | The decimalization table to use for IBM 3624 PIN algorithm. The table is used to convert the algorithm intermediate result from hexadecimal characters to decimal. |
| `PinValidationDataPadCharacter` | string | yes | length 1..1; pattern `^[0-9A-F]+$` | The padding character for validation data. |
| `PinValidationData` | string | yes | length 4..16; pattern `^[0-9]+$`; sensitive | The unique data for cardholder identification. |
| `PinOffset` | string | yes | length 4..12; pattern `^[0-9]+$`; sensitive | The PIN offset value. |

### Ibm3624RandomPin

- Kind: structure
- Parameters that are required to generate or verify Ibm3624 random PIN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DecimalizationTable` | string | yes | length 16..16; pattern `^[0-9]+$`; sensitive | The decimalization table to use for IBM 3624 PIN algorithm. The table is used to convert the algorithm intermediate result from hexadecimal characters to decimal. |
| `PinValidationDataPadCharacter` | string | yes | length 1..1; pattern `^[0-9A-F]+$` | The padding character for validation data. |
| `PinValidationData` | string | yes | length 4..16; pattern `^[0-9]+$`; sensitive | The unique data for cardholder identification. |

### IncomingDiffieHellmanTr31KeyBlock

- Kind: structure
- Parameter information of a TR31KeyBlock wrapped using an ECDH derived key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrivateKeyIdentifier` | string | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `keyARN` of the asymmetric ECC key pair. |
| `CertificateAuthorityPublicKeyIdentifier` | string | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `keyArn` of the certificate that signed the client's `PublicKeyCertificate`. |
| `PublicKeyCertificate` | string | yes | length 1..32768; pattern `^[^\[;\]<>]+$` | The client's public key certificate in PEM format (base64 encoded) to use for ECDH key derivation. |
| `DeriveKeyAlgorithm` | [SymmetricKeyAlgorithm](shapes-1.md#symmetrickeyalgorithm) | yes |  | The key algorithm of the derived ECDH key. |
| `KeyDerivationFunction` | [KeyDerivationFunction](shapes-1.md#keyderivationfunction) | yes |  | The key derivation function to use for deriving a key using ECDH. |
| `KeyDerivationHashAlgorithm` | [KeyDerivationHashAlgorithm](shapes-1.md#keyderivationhashalgorithm) | yes |  | The hash type to use for deriving a key using ECDH. |
| `DerivationData` | [DiffieHellmanDerivationData](shapes-1.md#diffiehellmanderivationdata) | yes |  |  |
| `WrappedKeyBlock` | string | yes | length 56..9984; pattern `^[0-9a-zA-Z]+$`; sensitive | The WrappedKeyBlock containing the transaction key wrapped using an ECDH dervied key. |

### IncomingKeyMaterial

- Kind: union
- Parameter information of the incoming WrappedKeyBlock containing the transaction key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DiffieHellmanTr31KeyBlock` | [IncomingDiffieHellmanTr31KeyBlock](shapes-1.md#incomingdiffiehellmantr31keyblock) | no |  | Parameter information of the TR31WrappedKeyBlock containing the transaction key wrapped using an ECDH dervied key. |

### IncomingZkaPekDerivationAttributes

- Kind: structure
- Parameter information to use an incoming PEK derived from a DK (ZKA) key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RandomValue` | string | yes | length 32..32; pattern `^[0-9a-fA-F]{32}$`; sensitive | The random value that you receive from the sending party to derive the incoming PIN block session key. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The request processing has failed because of an unknown error, exception, or failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### KekValidationRequest

- Kind: structure
- Parameter information for generating a KEK validation request during node-to-node initialization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeriveKeyAlgorithm` | [SymmetricKeyAlgorithm](shapes-1.md#symmetrickeyalgorithm) | yes |  | The key derivation algorithm to use for generating a KEK validation request. |
| `RandomKeyMaxLength` | [RandomKeyMaxLength](shapes-1.md#randomkeymaxlength) | no |  | The maximum length of the random key to generate for a KEK validation request. |

### KekValidationResponse

- Kind: structure
- Parameter information for generating a KEK validation response during node-to-node initialization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RandomKeySend` | string | yes | length 16..48; pattern `^(?:[0-9a-fA-F]{16}\|[0-9a-fA-F]{32}\|[0-9a-fA-F]{48})$`; sensitive | The random key send value received from the initiating node to generate a KEK validation response. |

### KeyCheckValueAlgorithm

- Kind: enum

| Value | Description |
|---|---|
| `CMAC` |  |
| `ANSI_X9_24` |  |
| `HMAC` |  |
| `SHA_1` |  |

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

### MacAlgorithm

- Kind: enum

| Value | Description |
|---|---|
| `ISO9797_ALGORITHM1` |  |
| `ISO9797_ALGORITHM3` |  |
| `CMAC` |  |
| `HMAC` |  |
| `HMAC_SHA224` |  |
| `HMAC_SHA256` |  |
| `HMAC_SHA384` |  |
| `HMAC_SHA512` |  |
| `AS2805_4_1` |  |

### MacAlgorithmDukpt

- Kind: structure
- Parameters required for DUKPT MAC generation and verification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeySerialNumber` | string | yes | length 16..24; pattern `^(?:[0-9a-fA-F]{16}\|[0-9a-fA-F]{20}\|[0-9a-fA-F]{24})$` | The unique identifier known as Key Serial Number (KSN) that comes from an encrypting device using DUKPT encryption method. The KSN is derived from the encrypting device unique identifier and an internal transaction counter. |
| `DukptKeyVariant` | [DukptKeyVariant](shapes-1.md#dukptkeyvariant) | yes |  | The type of use of DUKPT, which can be MAC generation, MAC verification, or both. |
| `DukptDerivationType` | [DukptDerivationType](shapes-1.md#dukptderivationtype) | no |  | The key type derived using DUKPT from a Base Derivation Key (BDK) and Key Serial Number (KSN). This must be less than or equal to the strength of the BDK. For example, you can't use `AES_128` as a derivation type for a BDK of `AES_128` or `TDES_2KEY`. |

### MacAlgorithmEmv

- Kind: structure
- Parameters that are required for EMV MAC generation and verification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MajorKeyDerivationMode` | [MajorKeyDerivationMode](shapes-1.md#majorkeyderivationmode) | yes |  | The method to use when deriving the master key for EMV MAC generation or verification. |
| `PrimaryAccountNumber` | string | yes | length 12..19; pattern `^[0-9]+$`; sensitive | The Primary Account Number (PAN), a unique identifier for a payment credit or debit card and associates the card to a specific account holder. |
| `PanSequenceNumber` | string | yes | length 2..2; pattern `^[0-9]+$` | A number that identifies and differentiates payment cards with the same Primary Account Number (PAN). |
| `SessionKeyDerivationMode` | [SessionKeyDerivationMode](shapes-1.md#sessionkeyderivationmode) | yes |  | The method of deriving a session key for EMV MAC generation or verification. |
| `SessionKeyDerivationValue` | [SessionKeyDerivationValue](shapes-1.md#sessionkeyderivationvalue) | yes |  | Parameters that are required to generate session key for EMV generation and verification. |

### MacAlgorithmZkaGenerate

- Kind: structure
- Parameters required for DK (ZKA) MAC generation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Algorithm` | [ZkaMacAlgorithm](shapes-1.md#zkamacalgorithm) | yes |  | The encryption algorithm for MAC generation. |
| `RandomValue` | string | no | length 32..32; pattern `^[0-9a-fA-F]{32}$`; sensitive | The random value to derive the MAC session key. If no value is provided, Amazon Web Services Payment Cryptography generates one and returns it in the response. |

### MacAlgorithmZkaVerify

- Kind: structure
- Parameters required for DK (ZKA) MAC verification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Algorithm` | [ZkaMacAlgorithm](shapes-1.md#zkamacalgorithm) | yes |  | The encryption algorithm for MAC verification. |
| `RandomValue` | string | yes | length 32..32; pattern `^[0-9a-fA-F]{32}$`; sensitive | The random value that you receive from the generating party to derive the MAC session key. |

### MacAttributes

- Kind: union
- Parameters that are required for DUKPT, HMAC, or EMV MAC generation or verification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Algorithm` | [MacAlgorithm](shapes-1.md#macalgorithm) | no |  | The encryption algorithm for MAC generation or verification.<br>For HMAC, the algorithm you choose depends on the key algorithm of the `TR31_M7_HMAC_KEY` key:<br>- `HMAC`: the key algorithm must be `HMAC_SHA224`, `HMAC_SHA256`, `HMAC_SHA384`, or `HMAC_SHA512`. The hash algorithm is the one set by the key.<br>- `HMAC_SHA224`, `HMAC_SHA256`, `HMAC_SHA384`, and `HMAC_SHA512`: the key algorithm must be `TDES_2KEY`, `TDES_3KEY`, `AES_128`, `AES_192`, or `AES_256`. You cannot use these values with an `HMAC_SHA*` key; use `HMAC` instead. |
| `EmvMac` | [MacAlgorithmEmv](shapes-1.md#macalgorithmemv) | no |  | Parameters that are required for MAC generation or verification using EMV MAC algorithm. |
| `DukptIso9797Algorithm1` | [MacAlgorithmDukpt](shapes-1.md#macalgorithmdukpt) | no |  | Parameters that are required for MAC generation or verification using DUKPT ISO 9797 algorithm1. |
| `DukptIso9797Algorithm3` | [MacAlgorithmDukpt](shapes-1.md#macalgorithmdukpt) | no |  | Parameters that are required for MAC generation or verification using DUKPT ISO 9797 algorithm3. |
| `DukptCmac` | [MacAlgorithmDukpt](shapes-1.md#macalgorithmdukpt) | no |  | Parameters that are required for MAC generation or verification using DUKPT CMAC algorithm. |
| `ZkaGenerate` | [MacAlgorithmZkaGenerate](shapes-1.md#macalgorithmzkagenerate) | no |  | Parameters that are required for MAC generation using a DK (ZKA) key. You can use these parameters only with `GenerateMac`. |
| `ZkaVerify` | [MacAlgorithmZkaVerify](shapes-1.md#macalgorithmzkaverify) | no |  | Parameters that are required for MAC verification using a DK (ZKA) key. You can use these parameters only with `VerifyMac`. |

### MajorKeyDerivationMode

- Kind: enum

| Value | Description |
|---|---|
| `EMV_OPTION_A` |  |
| `EMV_OPTION_B` |  |

### MasterCardAttributes

- Kind: structure
- Parameters to derive the confidentiality and integrity keys for a Mastercard payment card.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MajorKeyDerivationMode` | [MajorKeyDerivationMode](shapes-1.md#majorkeyderivationmode) | yes |  | The method to use when deriving the master key for the payment card. |
| `PrimaryAccountNumber` | string | yes | length 12..19; pattern `^[0-9]+$`; sensitive | The Primary Account Number (PAN) of the cardholder. |
| `PanSequenceNumber` | string | yes | length 2..2; pattern `^[0-9]+$` | A number that identifies and differentiates payment cards with the same Primary Account Number (PAN). Typically 00 is used, if no value is provided by the terminal. |
| `ApplicationCryptogram` | string | yes | length 16..16; pattern `^[0-9a-fA-F]+$`; sensitive | The application cryptogram for the current transaction that is provided by the terminal during transaction processing. |

### OutgoingKeyMaterial

- Kind: union
- Parameter information of the outgoing TR31WrappedKeyBlock containing the transaction key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Tr31KeyBlock` | [OutgoingTr31KeyBlock](shapes-1.md#outgoingtr31keyblock) | no |  | Parameter information of the TR31WrappedKeyBlock containing the transaction key wrapped using a KEK. |

### OutgoingTr31KeyBlock

- Kind: structure
- Parameter information of the TR31WrappedKeyBlock containing the transaction key wrapped using a KEK.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WrappingKeyIdentifier` | string | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `keyARN` of the KEK used to wrap the transaction key. |

### OutgoingZkaPekDerivationAttributes

- Kind: structure
- Parameter information to use an outgoing PEK derived from a DK (ZKA) key. Amazon Web Services Payment Cryptography generates the random value for the derivation and returns it in the response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RandomValue` | string | no | length 32..32; pattern `^[0-9a-fA-F]{32}$`; sensitive | Amazon Web Services Payment Cryptography generates this value. You can't specify it. |

### PaddingType

- Kind: enum

| Value | Description |
|---|---|
| `PKCS1` |  |
| `OAEP_SHA1` |  |
| `OAEP_SHA256` |  |
| `OAEP_SHA512` |  |

### PinBlockFormatForEmvPinChange

- Kind: enum

| Value | Description |
|---|---|
| `ISO_FORMAT_0` |  |
| `ISO_FORMAT_1` |  |
| `ISO_FORMAT_3` |  |

### PinBlockFormatForPinData

- Kind: enum

| Value | Description |
|---|---|
| `ISO_FORMAT_0` |  |
| `ISO_FORMAT_1` |  |
| `ISO_FORMAT_3` |  |
| `ISO_FORMAT_4` |  |

### PinBlockLengthPosition

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `FRONT_OF_PIN_BLOCK` |  |

### PinBlockPaddingType

- Kind: enum

| Value | Description |
|---|---|
| `NO_PADDING` |  |
| `ISO_IEC_7816_4` |  |

### PinData

- Kind: union
- Parameters that are required to generate, translate, or verify PIN data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PinOffset` | string | no | length 4..12; pattern `^[0-9]+$`; sensitive | The PIN offset value. |
| `VerificationValue` | string | no | length 4..12; pattern `^[0-9]+$`; sensitive | The unique data to identify a cardholder. In most cases, this is the same as cardholder's Primary Account Number (PAN). If a value is not provided, it defaults to PAN. |

### PinGenerationAttributes

- Kind: union
- Parameters that are required for PIN data generation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VisaPin` | [VisaPin](shapes-1.md#visapin) | no |  | Parameters that are required to generate or verify Visa PIN. |
| `VisaPinVerificationValue` | [VisaPinVerificationValue](shapes-1.md#visapinverificationvalue) | no |  | Parameters that are required to generate or verify Visa PIN Verification Value (PVV). |
| `Ibm3624PinOffset` | [Ibm3624PinOffset](shapes-1.md#ibm3624pinoffset) | no |  | Parameters that are required to generate or verify Ibm3624 PIN offset PIN. |
| `Ibm3624NaturalPin` | [Ibm3624NaturalPin](shapes-1.md#ibm3624naturalpin) | no |  | Parameters that are required to generate or verify Ibm3624 natural PIN. |
| `Ibm3624RandomPin` | [Ibm3624RandomPin](shapes-1.md#ibm3624randompin) | no |  | Parameters that are required to generate or verify Ibm3624 random PIN. |
| `Ibm3624PinFromOffset` | [Ibm3624PinFromOffset](shapes-1.md#ibm3624pinfromoffset) | no |  | Parameters that are required to generate or verify Ibm3624 PIN from offset PIN. |

### PinVerificationAttributes

- Kind: union
- Parameters that are required for PIN data verification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VisaPin` | [VisaPinVerification](shapes-1.md#visapinverification) | no |  | Parameters that are required to generate or verify Visa PIN. |
| `Ibm3624Pin` | [Ibm3624PinVerification](shapes-1.md#ibm3624pinverification) | no |  | Parameters that are required to generate or verify Ibm3624 PIN. |
| `StoredPinBlock` | [StoredPinBlockVerification](shapes-1.md#storedpinblockverification) | no |  | Parameters that are required to verify a PIN by comparing two encrypted PIN blocks. To use this method, you must also specify a `PrimaryAccountNumber` of 12 to 19 digits. |

### RandomKeyMaxLength

- Kind: enum

| Value | Description |
|---|---|
| `BYTES_8` |  |
| `BYTES_16` |  |
| `BYTES_24` |  |

### RandomKeySendVariantMask

- Kind: enum

| Value | Description |
|---|---|
| `VARIANT_MASK_82C0` |  |
| `VARIANT_MASK_82` |  |

### ReEncryptionAttributes

- Kind: union
- Parameters that are required to perform reencryption operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Symmetric` | [SymmetricEncryptionAttributes](shapes-1.md#symmetricencryptionattributes) | no |  | Specifies the parameters required to encrypt data using symmetric keys. |
| `Asymmetric` | [AsymmetricEncryptionAttributes](shapes-1.md#asymmetricencryptionattributes) | no |  | Specifies the parameters required to encrypt data using an asymmetric key pair. You must specify a `PaddingType`. |
| `Dukpt` | [DukptEncryptionAttributes](shapes-1.md#dukptencryptionattributes) | no |  | Specifies the parameters required to encrypt data using DUKPT. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The request was denied due to an invalid resource error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | no |  | The resource that is missing. |

### SessionKeyAmex

- Kind: structure
- Parameters to derive session key for an Amex payment card.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrimaryAccountNumber` | string | yes | length 12..19; pattern `^[0-9]+$`; sensitive | The Primary Account Number (PAN) of the cardholder. A PAN is a unique identifier for a payment credit or debit card and associates the card to a specific account holder. |
| `PanSequenceNumber` | string | yes | length 2..2; pattern `^[0-9]+$` | A number that identifies and differentiates payment cards with the same Primary Account Number (PAN). |

### SessionKeyDerivation

- Kind: union
- Parameters to derive a session key for Authorization Response Cryptogram (ARQC) verification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EmvCommon` | [SessionKeyEmvCommon](shapes-1.md#sessionkeyemvcommon) | no |  | Parameters to derive session key for an Emv common payment card for ARQC verification. |
| `Mastercard` | [SessionKeyMastercard](shapes-1.md#sessionkeymastercard) | no |  | Parameters to derive session key for a Mastercard payment card for ARQC verification. |
| `Emv2000` | [SessionKeyEmv2000](shapes-1.md#sessionkeyemv2000) | no |  | Parameters to derive session key for an Emv2000 payment card for ARQC verification. |
| `Amex` | [SessionKeyAmex](shapes-1.md#sessionkeyamex) | no |  | Parameters to derive session key for an Amex payment card for ARQC verification. |
| `Visa` | [SessionKeyVisa](shapes-1.md#sessionkeyvisa) | no |  | Parameters to derive session key for a Visa payment cardfor ARQC verification. |
| `UnionPay` | [SessionKeyUnionPay](shapes-1.md#sessionkeyunionpay) | no |  | Parameters to derive session key for a UnionPay payment card for Authorization Request Cryptogram (ARQC) generation and verification. |

### SessionKeyDerivationMode

- Kind: enum

| Value | Description |
|---|---|
| `EMV_COMMON_SESSION_KEY` |  |
| `EMV2000` |  |
| `AMEX` |  |
| `MASTERCARD_SESSION_KEY` |  |
| `VISA` |  |
| `UNION_PAY` |  |

### SessionKeyDerivationValue

- Kind: union
- Parameters to derive session key value using a MAC EMV algorithm.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApplicationCryptogram` | string | no | length 16..16; pattern `^[0-9a-fA-F]+$`; sensitive | The cryptogram provided by the terminal during transaction processing. |
| `ApplicationTransactionCounter` | string | no | length 4..4; pattern `^[0-9a-fA-F]+$` | The transaction counter that is provided by the terminal during transaction processing. |

### SessionKeyEmv2000

- Kind: structure
- Parameters to derive session key for an Emv2000 payment card for ARQC verification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrimaryAccountNumber` | string | yes | length 12..19; pattern `^[0-9]+$`; sensitive | The Primary Account Number (PAN) of the cardholder. A PAN is a unique identifier for a payment credit or debit card and associates the card to a specific account holder. |
| `PanSequenceNumber` | string | yes | length 2..2; pattern `^[0-9]+$` | A number that identifies and differentiates payment cards with the same Primary Account Number (PAN). |
| `ApplicationTransactionCounter` | string | yes | length 4..4; pattern `^[0-9a-fA-F]+$` | The transaction counter that is provided by the terminal during transaction processing. |

### SessionKeyEmvCommon

- Kind: structure
- Parameters to derive session key for an Emv common payment card for ARQC verification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrimaryAccountNumber` | string | yes | length 12..19; pattern `^[0-9]+$`; sensitive | The Primary Account Number (PAN) of the cardholder. A PAN is a unique identifier for a payment credit or debit card and associates the card to a specific account holder. |
| `PanSequenceNumber` | string | yes | length 2..2; pattern `^[0-9]+$` | A number that identifies and differentiates payment cards with the same Primary Account Number (PAN). |
| `ApplicationTransactionCounter` | string | yes | length 4..4; pattern `^[0-9a-fA-F]+$` | The transaction counter that is provided by the terminal during transaction processing. |

### SessionKeyMastercard

- Kind: structure
- Parameters to derive session key for Mastercard payment card for ARQC verification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrimaryAccountNumber` | string | yes | length 12..19; pattern `^[0-9]+$`; sensitive | The Primary Account Number (PAN) of the cardholder. A PAN is a unique identifier for a payment credit or debit card and associates the card to a specific account holder. |
| `PanSequenceNumber` | string | yes | length 2..2; pattern `^[0-9]+$` | A number that identifies and differentiates payment cards with the same Primary Account Number (PAN). |
| `ApplicationTransactionCounter` | string | yes | length 4..4; pattern `^[0-9a-fA-F]+$` | The transaction counter that is provided by the terminal during transaction processing. |
| `UnpredictableNumber` | string | yes | length 8..8; pattern `^[0-9a-fA-F]+$` | A random number generated by the issuer. |

### SessionKeyUnionPay

- Kind: structure
- Parameters to derive session key for a UnionPay payment card for Authorization Request Cryptogram (ARQC) generation and verification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrimaryAccountNumber` | string | yes | length 12..19; pattern `^[0-9]+$`; sensitive | The Primary Account Number (PAN) of the cardholder. A PAN is a unique identifier for a payment credit or debit card and associates the card to a specific account holder. |
| `PanSequenceNumber` | string | yes | length 2..2; pattern `^[0-9]+$` | A number that identifies and differentiates payment cards with the same Primary Account Number (PAN). If not used, enter `00`. |
| `ApplicationTransactionCounter` | string | yes | length 4..4; pattern `^[0-9a-fA-F]+$` | The transaction counter that the terminal provides during transaction processing. This value is in hexadecimal format. For example, enter a decimal counter of 109 as `006D`. |

### SessionKeyVisa

- Kind: structure
- Parameters to derive session key for Visa payment card for ARQC verification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrimaryAccountNumber` | string | yes | length 12..19; pattern `^[0-9]+$`; sensitive | The Primary Account Number (PAN) of the cardholder. A PAN is a unique identifier for a payment credit or debit card and associates the card to a specific account holder. |
| `PanSequenceNumber` | string | yes | length 2..2; pattern `^[0-9]+$` | A number that identifies and differentiates payment cards with the same Primary Account Number (PAN). |

### StoredPinBlockVerification

- Kind: structure
- Parameters that are required for verifying a PIN by comparing two encrypted PIN blocks. Both the `VerificationKeyIdentifier` and `EncryptionKeyIdentifier` must be PIN Encryption Keys (PEKs). Each PEK must match the format of the PIN block it encrypts: a TDES PEK for an `ISO_FORMAT_0` or `ISO_FORMAT_3` PIN block, and an AES PEK for an `ISO_FORMAT_4` PIN block. The incoming PIN block is in the request's `PinBlockFormat`, encrypted under the `EncryptionKeyIdentifier` key or, if you specify `EncryptionWrappedKey`, under the key that it provides. The stored PIN block is in the `PinBlockFormat` of this structure, encrypted under the `VerificationKeyIdentifier` key. You must also specify a `PrimaryAccountNumber` of 12 to 19 digits. You can't use DUKPT with this method.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EncryptedPinBlock` | string | yes | length 16..32; pattern `^[0-9a-fA-F]+$`; sensitive | The encrypted PIN block to compare against, encrypted under the key identified by `VerificationKeyIdentifier`. |
| `PinBlockFormat` | [PinBlockFormatForPinData](shapes-1.md#pinblockformatforpindata) | yes |  | The PIN block format of the stored encrypted PIN block. Must be `ISO_FORMAT_0`, `ISO_FORMAT_3`, or `ISO_FORMAT_4`. It can differ from the `PinBlockFormat` value specified in the `VerifyPinData` request.<br>Note:<br>If the PAN is 12 digits and you compare an `ISO_FORMAT_4` PIN block with an `ISO_FORMAT_0` or `ISO_FORMAT_3` PIN block, Amazon Web Services Payment Cryptography derives the `ISO_FORMAT_0` or `ISO_FORMAT_3` PAN digits from the full PAN as specified in ISO 9564-1. For this comparison, specify the 12-digit PAN, and build the `ISO_FORMAT_0` or `ISO_FORMAT_3` PIN block with a 0 followed by the first 11 digits of the PAN as its PAN field. To build it with `GeneratePinData`, specify that 12-digit value as the `PrimaryAccountNumber`. If the `ISO_FORMAT_0` or `ISO_FORMAT_3` PIN block was built from the 12-digit PAN as provided, the result is not reliable: the comparison usually fails with a PIN verification failure (`VerificationFailedException`), and for some PANs a PIN other than the one in the PIN block can verify. Do not compare such PIN blocks. This issue doesn't affect PANs of 13 to 19 digits. |

### SymmetricEncryptionAttributes

- Kind: structure
- Parameters requried to encrypt plaintext data using symmetric keys.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Mode` | [EncryptionMode](shapes-1.md#encryptionmode) | yes |  | The block cipher method to use for encryption. |
| `InitializationVector` | string | no | length 16..32; pattern `^(?:[0-9a-fA-F]{16}\|[0-9a-fA-F]{32})$`; sensitive | An input used to provide the intial state. If no value is provided, Amazon Web Services Payment Cryptography defaults it to zero. |
| `PaddingType` | [PaddingType](shapes-1.md#paddingtype) | no |  | The padding to be included with the data. |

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

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### TranslationIsoFormats

- Kind: union
- Parameters that are required for translation between ISO9564 PIN block formats 0,1,3,4.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IsoFormat0` | [TranslationPinDataIsoFormat034](shapes-1.md#translationpindataisoformat034) | no |  | Parameters that are required for ISO9564 PIN format 0 translation. |
| `IsoFormat1` | [TranslationPinDataIsoFormat1](shapes-1.md#translationpindataisoformat1) | no |  | Parameters that are required for ISO9564 PIN format 1 translation. |
| `IsoFormat3` | [TranslationPinDataIsoFormat034](shapes-1.md#translationpindataisoformat034) | no |  | Parameters that are required for ISO9564 PIN format 3 translation. |
| `IsoFormat4` | [TranslationPinDataIsoFormat034](shapes-1.md#translationpindataisoformat034) | no |  | Parameters that are required for ISO9564 PIN format 4 translation. |
| `As2805Format0` | [TranslationPinDataAs2805Format0](shapes-1.md#translationpindataas2805format0) | no |  | Parameters that are required for AS2805 PIN format 0 translation. |

### TranslationPinDataAs2805Format0

- Kind: structure
- Parameters that are required for translation between AS2805 PIN format 0 translation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrimaryAccountNumber` | string | yes | length 12..19; pattern `^[0-9]+$`; sensitive | The Primary Account Number (PAN) of the cardholder. A PAN is a unique identifier for a payment credit or debit card and associates the card to a specific account holder. |

### TranslationPinDataIsoFormat034

- Kind: structure
- Parameters that are required for translation between ISO9564 PIN format 0,3,4 translation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrimaryAccountNumber` | string | yes | length 12..19; pattern `^[0-9]+$`; sensitive | The Primary Account Number (PAN) of the cardholder. A PAN is a unique identifier for a payment credit or debit card and associates the card to a specific account holder. |

### TranslationPinDataIsoFormat1

- Kind: structure
- Parameters that are required for ISO9564 PIN format 1 translation.

(no members)

### ValidationException

- Kind: structure (error, client)
- The request was denied due to an invalid request error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `fieldList` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | The request was denied due to an invalid request error. |

### ValidationExceptionField

- Kind: structure
- The request was denied due to an invalid request error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `path` | string | yes |  | The request was denied due to an invalid request error. |
| `message` | string | yes |  | The request was denied due to an invalid request error. |

### VerificationFailedException

- Kind: structure (error, client, HTTP 400)
- This request failed verification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Reason` | [VerificationFailedReason](shapes-1.md#verificationfailedreason) | yes |  | The reason for the exception. |
| `Message` | string | yes |  |  |

### VerificationFailedReason

- Kind: enum

| Value | Description |
|---|---|
| `INVALID_MAC` |  |
| `INVALID_PIN` |  |
| `INVALID_VALIDATION_DATA` |  |
| `INVALID_AUTH_REQUEST_CRYPTOGRAM` |  |

### VisaAmexDerivationOutputs

- Kind: structure
- The attributes values used for Amex and Visa derivation methods.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuthorizationRequestKeyArn` | string | yes | length 70..150; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:key/[0-9a-zA-Z]{16,64}$` | The `keyArn` of the issuer master key for cryptogram (IMK-AC) used by the operation. |
| `AuthorizationRequestKeyCheckValue` | string | yes | length 4..16; pattern `^[0-9a-fA-F]+$` | The key check value (KCV) of the issuer master key for cryptogram (IMK-AC) used by the operation. |
| `CurrentPinPekArn` | string | no | length 70..150; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:key/[0-9a-zA-Z]{16,64}$` | The `keyArn` of the current PIN PEK. |
| `CurrentPinPekKeyCheckValue` | string | no | length 4..16; pattern `^[0-9a-fA-F]+$` | The key check value (KCV) of the current PIN PEK. |

### VisaAttributes

- Kind: structure
- Parameters to derive the confidentiality and integrity keys for a Visa payment card.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MajorKeyDerivationMode` | [MajorKeyDerivationMode](shapes-1.md#majorkeyderivationmode) | yes |  | The method to use when deriving the master key for the payment card. |
| `PrimaryAccountNumber` | string | yes | length 12..19; pattern `^[0-9]+$`; sensitive | The Primary Account Number (PAN) of the cardholder. |
| `PanSequenceNumber` | string | yes | length 2..2; pattern `^[0-9]+$` | A number that identifies and differentiates payment cards with the same Primary Account Number (PAN). Typically 00 is used, if no value is provided by the terminal. |
| `ApplicationTransactionCounter` | string | yes | length 4..4; pattern `^[0-9a-fA-F]+$` | The transaction counter of the current transaction that is provided by the terminal during transaction processing. |
| `AuthorizationRequestKeyIdentifier` | string | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `keyArn` of the issuer master key for cryptogram (IMK-AC) for the payment card. |
| `CurrentPinAttributes` | [CurrentPinAttributes](shapes-1.md#currentpinattributes) | no |  | The encrypted pinblock of the old pin stored on the chip card. |

### VisaPin

- Kind: structure
- Parameters that are required to generate or verify Visa PIN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PinVerificationKeyIndex` | integer | yes | range 0..6 | The value for PIN verification index. It is used in the Visa PIN algorithm to calculate the PVV (PIN Verification Value). |

### VisaPinVerification

- Kind: structure
- Parameters that are required to generate or verify Visa PIN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PinVerificationKeyIndex` | integer | yes | range 0..6 | The value for PIN verification index. It is used in the Visa PIN algorithm to calculate the PVV (PIN Verification Value). |
| `VerificationValue` | string | yes | length 4..12; pattern `^[0-9]+$`; sensitive | Parameters that are required to generate or verify Visa PVV (PIN Verification Value). |

### VisaPinVerificationValue

- Kind: structure
- Parameters that are required to generate or verify Visa PVV (PIN Verification Value).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EncryptedPinBlock` | string | yes | length 16..32; pattern `^[0-9a-fA-F]+$`; sensitive | The encrypted PIN block data to verify. |
| `PinVerificationKeyIndex` | integer | yes | range 0..6 | The value for PIN verification index. It is used in the Visa PIN algorithm to calculate the PVV (PIN Verification Value). |

### WrappedKey

- Kind: structure
- Parameter information of a WrappedKeyBlock for encryption key exchange.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WrappedKeyMaterial` | [WrappedKeyMaterial](shapes-1.md#wrappedkeymaterial) | yes |  | Parameter information of a WrappedKeyBlock for encryption key exchange. |
| `KeyCheckValueAlgorithm` | [KeyCheckValueAlgorithm](shapes-1.md#keycheckvaluealgorithm) | no |  | The algorithm that Amazon Web Services Payment Cryptography uses to calculate the key check value (KCV). It is used to validate the key integrity.<br>For TDES keys, the KCV is computed by encrypting 8 bytes, each with value of zero, with the key to be checked and retaining the 3 highest order bytes of the encrypted result. For AES keys, the KCV is computed using a CMAC algorithm where the input data is 16 bytes of zero and retaining the 3 highest order bytes of the encrypted result. |

### WrappedKeyMaterial

- Kind: union
- Parameter information of a WrappedKeyBlock for encryption key exchange.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Tr31KeyBlock` | string | no | length 56..9984; pattern `^[0-9a-zA-Z]+$`; sensitive | The TR-31 wrapped key block. |
| `DiffieHellmanSymmetricKey` | [EcdhDerivationAttributes](shapes-1.md#ecdhderivationattributes) | no |  | The parameter information for deriving a ECDH shared key. |

### WrappedKeyMaterialFormat

- Kind: enum

| Value | Description |
|---|---|
| `KEY_CRYPTOGRAM` |  |
| `TR31_KEY_BLOCK` |  |
| `TR34_KEY_BLOCK` |  |

### WrappedWorkingKey

- Kind: structure
- The parameter information of the outgoing wrapped key block.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WrappedKeyMaterial` | string | yes | length 32..16384; sensitive | The wrapped key block of the outgoing transaction key. |
| `KeyCheckValue` | string | yes | length 4..16; pattern `^[0-9a-fA-F]+$` | The key check value (KCV) of the key contained within the outgoing TR31WrappedKeyBlock.<br>The KCV is used to check if all parties holding a given key have the same key or to detect that a key has changed. For more information on KCV, see [KCV](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/terminology.html#terms.kcv) in the Amazon Web Services Payment Cryptography User Guide. |
| `WrappedKeyMaterialFormat` | [WrappedKeyMaterialFormat](shapes-1.md#wrappedkeymaterialformat) | yes |  | The key block format of the wrapped key. |

### ZkaDecryptAttributes

- Kind: structure
- Parameters that are required to decrypt ciphertext using a DK (ZKA) key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Mode` | [ZkaEncryptionMode](shapes-1.md#zkaencryptionmode) | yes |  | The block cipher method to use for decryption. |
| `RandomValue` | string | yes | length 32..32; pattern `^[0-9a-fA-F]{32}$`; sensitive | The random value that you receive from the encrypting party to derive the data session key. |
| `InitializationVector` | string | no | length 16..32; pattern `^(?:[0-9a-fA-F]{16}\|[0-9a-fA-F]{32})$`; sensitive | An input used to provide the initial state. This value must be 16 hexadecimal characters. If no value is provided, Amazon Web Services Payment Cryptography defaults it to zero. |

### ZkaEncryptAttributes

- Kind: structure
- Parameters that are required to encrypt plaintext data using a DK (ZKA) key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Mode` | [ZkaEncryptionMode](shapes-1.md#zkaencryptionmode) | yes |  | The block cipher method to use for encryption. |
| `RandomValue` | string | no | length 32..32; pattern `^[0-9a-fA-F]{32}$`; sensitive | The random value to derive the data session key. If no value is provided, Amazon Web Services Payment Cryptography generates one and returns it in the response. |
| `InitializationVector` | string | no | length 16..32; pattern `^(?:[0-9a-fA-F]{16}\|[0-9a-fA-F]{32})$`; sensitive | An input used to provide the initial state. This value must be 16 hexadecimal characters. If no value is provided, Amazon Web Services Payment Cryptography defaults it to zero. |

### ZkaEncryptionMode

- Kind: enum

| Value | Description |
|---|---|
| `CBC` |  |

### ZkaMacAlgorithm

- Kind: enum

| Value | Description |
|---|---|
| `ISO9797_ALGORITHM3` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/payment-cryptography-data/service/2022-02-03/payment-cryptography-data-2022-02-03.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
