# Payment Cryptography Data Plane API (payment-cryptography-data)

| Name | Description | Path |
|---|---|---|
| `DecryptData` | Decrypts ciphertext data to plaintext using a symmetric (TDES, AES), asymmetric (RSA), or derived (DUKPT, EMV, or DK ... | [operations-1.md](operations-1.md#decryptdata) |
| `EncryptData` | Encrypts plaintext data to ciphertext using a symmetric (TDES, AES), asymmetric (RSA), or derived (DUKPT, EMV, or DK ... | [operations-1.md](operations-1.md#encryptdata) |
| `GenerateAs2805KekValidation` | Generates a `KekValidationRequest` or a `KekValidationResponse` for node-to-node initialization between payment ... | [operations-1.md](operations-1.md#generateas2805kekvalidation) |
| `GenerateAuthRequestCryptogram` | Generates an Authorization Request Cryptogram (ARQC) for an EMV chip payment card authorization. | [operations-1.md](operations-1.md#generateauthrequestcryptogram) |
| `GenerateCardValidationData` | Generates card-related validation data using algorithms such as Card Verification Values (CVV/CVV2), Dynamic Card ... | [operations-1.md](operations-1.md#generatecardvalidationdata) |
| `GenerateMac` | Generates a Message Authentication Code (MAC) cryptogram within Amazon Web Services Payment Cryptography. | [operations-1.md](operations-1.md#generatemac) |
| `GenerateMacEmvPinChange` | Generates an issuer script mac for EMV payment cards that use offline PINs as the cardholder verification method (CVM). | [operations-1.md](operations-1.md#generatemacemvpinchange) |
| `GeneratePinData` | Generates pin-related data such as PIN, PIN Verification Value (PVV), PIN Block, and PIN Offset during new card ... | [operations-1.md](operations-1.md#generatepindata) |
| `ReEncryptData` | Re-encrypts ciphertext using DUKPT, symmetric, or asymmetric data encryption keys. | [operations-1.md](operations-1.md#reencryptdata) |
| `TranslateKeyMaterial` | Translates an cryptographic key between different wrapping keys without importing the key into Amazon Web Services ... | [operations-1.md](operations-1.md#translatekeymaterial) |
| `TranslatePinData` | Translates encrypted PIN block from and to ISO 9564 formats 0,1,3,4. | [operations-1.md](operations-1.md#translatepindata) |
| `VerifyAuthRequestCryptogram` | Verifies Authorization Request Cryptogram (ARQC) for a EMV chip payment card authorization. | [operations-1.md](operations-1.md#verifyauthrequestcryptogram) |
| `VerifyCardValidationData` | Verifies card-related validation data using algorithms such as Card Verification Values (CVV/CVV2), Dynamic Card ... | [operations-1.md](operations-1.md#verifycardvalidationdata) |
| `VerifyMac` | Verifies a Message Authentication Code (MAC). | [operations-1.md](operations-1.md#verifymac) |
| `VerifyPinData` | Verifies pin-related data such as PIN and PIN Offset using algorithms including VISA PVV, IBM3624, and stored PIN block ... | [operations-1.md](operations-1.md#verifypindata) |
| Data types | Structures, unions, enums and errors referenced by the operations of `payment-cryptography-data`. | [shapes-1.md](shapes-1.md) |
