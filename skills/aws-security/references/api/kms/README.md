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
| `ImportKeyMaterial` | Imports or reimports key material into an existing KMS key that was created without key material. | [operations-2.md](operations-2.md#importkeymaterial) |
| `ListAliases` | Gets a list of aliases in the caller's Amazon Web Services account and region. | [operations-2.md](operations-2.md#listaliases) |
| `ListGrants` | Gets a list of all grants for the specified KMS key. | [operations-2.md](operations-2.md#listgrants) |
| `ListKeyPolicies` | Gets the names of the key policies that are attached to a KMS key. | [operations-2.md](operations-2.md#listkeypolicies) |
| `ListKeyRotations` | Returns information about the key materials associated with the specified KMS key. | [operations-2.md](operations-2.md#listkeyrotations) |
| `ListKeys` | Gets a list of all KMS keys in the caller's Amazon Web Services account and Region. | [operations-2.md](operations-2.md#listkeys) |
| `ListResourceTags` | Returns all tags on the specified KMS key. | [operations-2.md](operations-2.md#listresourcetags) |
| `ListRetirableGrants` | Returns information about all grants in the Amazon Web Services account and Region that have the specified retiring ... | [operations-2.md](operations-2.md#listretirablegrants) |
| `PutKeyPolicy` | Attaches a key policy to the specified KMS key. | [operations-2.md](operations-2.md#putkeypolicy) |
| `ReEncrypt` | Decrypts ciphertext and then reencrypts it entirely within KMS. | [operations-2.md](operations-2.md#reencrypt) |
| `ReplicateKey` | Replicates a multi-Region key into the specified Region. | [operations-2.md](operations-2.md#replicatekey) |
| `RetireGrant` | Deletes a grant. | [operations-2.md](operations-2.md#retiregrant) |
| `RevokeGrant` | Deletes the specified grant. | [operations-2.md](operations-2.md#revokegrant) |
| `RotateKeyOnDemand` | Immediately initiates rotation of the key material of the specified symmetric encryption KMS key. | [operations-2.md](operations-2.md#rotatekeyondemand) |
| `ScheduleKeyDeletion` | Schedules the deletion of a KMS key. | [operations-2.md](operations-2.md#schedulekeydeletion) |
| `Sign` | Creates a digital signature for a message or message digest by using the private key in an asymmetric signing KMS key. | [operations-2.md](operations-2.md#sign) |
| `TagResource` | Adds or edits tags on a customer managed key. | [operations-2.md](operations-2.md#tagresource) |
| `UntagResource` | Deletes tags from a customer managed key. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateAlias` | Associates an existing KMS alias with a different KMS key. | [operations-2.md](operations-2.md#updatealias) |
| `UpdateCustomKeyStore` | Changes the properties of a custom key store. | [operations-2.md](operations-2.md#updatecustomkeystore) |
| `UpdateKeyDescription` | Updates the description of a KMS key. | [operations-2.md](operations-2.md#updatekeydescription) |
| `UpdatePrimaryRegion` | Changes the primary key of a multi-Region key. | [operations-2.md](operations-2.md#updateprimaryregion) |
| `Verify` | Verifies a digital signature that was generated by the Sign operation. | [operations-2.md](operations-2.md#verify) |
| `VerifyMac` | Verifies the hash-based message authentication code (HMAC) for a specified message, HMAC KMS key, and MAC algorithm. | [operations-2.md](operations-2.md#verifymac) |
| Data types | Structures, unions, enums and errors referenced by the operations of `kms`. | [shapes-1.md](shapes-1.md) |
