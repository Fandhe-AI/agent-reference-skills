# AWS Key Management Service API (kms)

| Name | Description | Path |
|---|---|---|
| `CancelKeyDeletion` | Cancels the deletion of a KMS key. | [operations-1.md](operations-1.md#cancelkeydeletion) |
| `ConnectCustomKeyStore` | Connects or reconnects a custom key store to its backing key store. | [operations-1.md](operations-1.md#connectcustomkeystore) |
| `CreateAlias` | Creates a friendly name for a KMS key. | [operations-1.md](operations-1.md#createalias) |
| `CreateCustomKeyStore` | Creates a custom key store backed by a key store that you own and manage. | [operations-1.md](operations-1.md#createcustomkeystore) |
| `CreateGrant` | Adds a grant to a KMS key. | [operations-1.md](operations-1.md#creategrant) |
| `CreateKey` | Creates a unique customer managed KMS key in your Amazon Web Services account and Region. | [operations-1.md](operations-1.md#createkey) |
| `Decapsulate` | Recovers the shared secret that was encapsulated with the public key of an ML-KEM KMS key. | [operations-1.md](operations-1.md#decapsulate) |
| `Decrypt` | You can use this operation to decrypt ciphertext that was encrypted under a symmetric encryption KMS key or an ... | [operations-1.md](operations-1.md#decrypt) |
| `DeleteAlias` | Deletes the specified alias. | [operations-1.md](operations-1.md#deletealias) |
| `DeleteCustomKeyStore` | Deletes a custom key store. | [operations-1.md](operations-1.md#deletecustomkeystore) |
| `DeleteImportedKeyMaterial` | Deletes key material that was previously imported. | [operations-1.md](operations-1.md#deleteimportedkeymaterial) |
| `DeriveSharedSecret` | Derives a shared secret using a key agreement algorithm. | [operations-1.md](operations-1.md#derivesharedsecret) |
| `DescribeCustomKeyStores` | Gets information about custom key stores in the account and Region. | [operations-1.md](operations-1.md#describecustomkeystores) |
| `DescribeKey` | Provides detailed information about a KMS key. | [operations-1.md](operations-1.md#describekey) |
| `DisableKey` | Sets the state of a KMS key to disabled. | [operations-1.md](operations-1.md#disablekey) |
| `DisableKeyRotation` | Disables automatic rotation of the key material of the specified symmetric encryption KMS key. | [operations-1.md](operations-1.md#disablekeyrotation) |
| `DisconnectCustomKeyStore` | Disconnects the custom key store from its backing key store. | [operations-1.md](operations-1.md#disconnectcustomkeystore) |
| `EnableKey` | Sets the key state of a KMS key to enabled. | [operations-1.md](operations-1.md#enablekey) |
| `EnableKeyRotation` | Enables automatic rotation of the key material of the specified symmetric encryption KMS key. | [operations-1.md](operations-1.md#enablekeyrotation) |
| `Encapsulate` | Generates a shared secret and its encapsulated (ciphertext) form using the public key of an ML-KEM KMS key pair. | [operations-1.md](operations-1.md#encapsulate) |
| `Encrypt` | Encrypts plaintext of up to 4,096 bytes using a KMS key. | [operations-1.md](operations-1.md#encrypt) |
| `GenerateDataKey` | Returns a unique symmetric data key for use outside of KMS. | [operations-1.md](operations-1.md#generatedatakey) |
| `GenerateDataKeyPair` | Returns a unique asymmetric data key pair for use outside of KMS. | [operations-1.md](operations-1.md#generatedatakeypair) |
| `GenerateDataKeyPairWithoutPlaintext` | Returns a unique asymmetric data key pair for use outside of KMS. | [operations-1.md](operations-1.md#generatedatakeypairwithoutplaintext) |
| `GenerateDataKeyWithoutPlaintext` | Returns a unique symmetric data key for use outside of KMS. | [operations-1.md](operations-1.md#generatedatakeywithoutplaintext) |
| `GenerateMac` | Generates a hash-based message authentication code (HMAC) for a message using an HMAC KMS key and a MAC algorithm that ... | [operations-1.md](operations-1.md#generatemac) |
| `GenerateRandom` | Returns a random byte string that is cryptographically secure. | [operations-1.md](operations-1.md#generaterandom) |
| `GetKeyLastUsage` | Returns usage information about the last successful cryptographic operation performed with a specified KMS key, ... | [operations-1.md](operations-1.md#getkeylastusage) |
| `GetKeyPolicy` | Gets a key policy attached to the specified KMS key. | [operations-1.md](operations-1.md#getkeypolicy) |
| `GetKeyRotationStatus` | Provides detailed information about the rotation status for a KMS key, including whether automatic rotation of the key ... | [operations-1.md](operations-1.md#getkeyrotationstatus) |
| `GetParametersForImport` | Returns the public key and an import token you need to import or reimport key material for a KMS key. | [operations-1.md](operations-1.md#getparametersforimport) |
| `GetPublicKey` | Returns the public key of an asymmetric KMS key. | [operations-1.md](operations-1.md#getpublickey) |
| Data types | Structures, unions, enums and errors referenced by the operations of `kms`. | [shapes-1.md](shapes-1.md) |
