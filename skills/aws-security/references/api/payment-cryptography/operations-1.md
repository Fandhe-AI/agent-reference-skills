---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/payment-cryptography/service/2021-09-14/payment-cryptography-2021-09-14.json
---

# Payment Cryptography Control Plane operations (payment-cryptography)

## Signature / Usage

Operations of `payment-cryptography` (sdkId `Payment Cryptography`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AddKeyReplicationRegions`, built from the `awsJson1_0` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: PaymentCryptographyControlPlane.AddKeyReplicationRegions
```

## Options / Props

### `AddKeyReplicationRegions`

- Adds replication Amazon Web Services Regions to an existing Amazon Web Services Payment Cryptography key, enabling the key to be used for cryptographic operations in additional Amazon Web Services Regions.<br>[Multi-Region key replication](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/keys-multi-region-replication.html) allow you to use the same key material across multiple Amazon Web Services Regions, providing lower latency for applications distributed across regions. When you add Replication Regions, Amazon Web Services Payment Cryptography securely replicates the key material to the specified Amazon Web Services Regions.<br>The key must be in an active state to add Replication Regions. You can add multiple regions in a single operation, and the key will be available for use in those regions once replication is complete.<br>Cross-account use: This operation supports cross-account use when the key has a resource-based policy that grants access. For more information, see [Resource-based policies](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/security_iam_resource-based-policies.html).<br>Related operations:<br>- [RemoveKeyReplicationRegions](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_RemoveKeyReplicationRegions.html)<br>- [EnableDefaultKeyReplicationRegions](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_EnableDefaultKeyReplicationRegions.html)<br>- [GetDefaultKeyReplicationRegions](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_GetDefaultKeyReplicationRegions.html)
- HTTP: `POST /` with `X-Amz-Target: PaymentCryptographyControlPlane.AddKeyReplicationRegions`
- CLI: `aws payment-cryptography add-key-replication-regions`
- boto3: `add_key_replication_regions` (client `payment-cryptography`)
- IAM actions: `payment-cryptography:AddKeyReplicationRegions`

Request (`AddKeyReplicationRegionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyIdentifier` | string | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The key identifier (ARN or alias) of the key for which to add replication regions.<br>This key must exist and be in a valid state for replication operations. |
| `ReplicationRegions` | list<string> | yes |  | The list of Amazon Web Services Regions to add to the key's replication configuration.<br>Each region must be a valid Amazon Web Services Region where Amazon Web Services Payment Cryptography is available. The key will be replicated to these regions, allowing cryptographic operations to be performed closer to your applications. |

Response (`AddKeyReplicationRegionsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Key` | [Key](shapes-1.md#key) |  | The updated key metadata after adding the replication regions.<br>This includes the current state of the key and its replication configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `AssociateMpaTeam`

- Associates a Multi-Party Approval (MPA) team with a protected operation. For more information, see [Multi-Party Approval](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/mpa.html) in the Amazon Web Services Payment Cryptography User Guide.<br>Cross-account use: This operation can't be used across different Amazon Web Services accounts.<br>Related operations:<br>- [DisassociateMpaTeam](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_DisassociateMpaTeam.html)<br>- [GetMpaTeamAssociation](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_GetMpaTeamAssociation.html)
- HTTP: `POST /` with `X-Amz-Target: PaymentCryptographyControlPlane.AssociateMpaTeam`
- CLI: `aws payment-cryptography associate-mpa-team`
- boto3: `associate_mpa_team` (client `payment-cryptography`)
- IAM actions: `payment-cryptography:AssociateMpaTeam`

Request (`AssociateMpaTeamInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [MpaOperation](shapes-1.md#mpaoperation) | yes |  | The protected operation to associate with the MPA team. Currently, the only supported value is `IMPORT_ROOT_PUBLIC_KEY_CERTIFICATE`. |
| `MpaTeamArn` | string | yes | length 20..2048; pattern `^arn:aws(-[^:]+)?:mpa:[a-z0-9-]{1,20}:[0-9]{12}:approval-team/[a-zA-Z0-9._-]+$` | The ARN of the MPA team to associate with the protected operation. |
| `RequesterComment` | string | no | length ..200; sensitive | The comment from the requester explaining the reason for the association.<br>Important:<br>Don't include personal, confidential or sensitive information in this field. This field may be displayed in plaintext in CloudTrail logs and other output. |

Response (`AssociateMpaTeamOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MpaTeamAssociation` | [MpaTeamAssociation](shapes-1.md#mpateamassociation) |  | The details of the MPA team association. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateAlias`

- Creates an alias, or a friendly name, for an Amazon Web Services Payment Cryptography key. You can use an alias to identify a key in the console and when you call cryptographic operations such as [EncryptData](https://docs.aws.amazon.com/payment-cryptography/latest/DataAPIReference/API_EncryptData.html) or [DecryptData](https://docs.aws.amazon.com/payment-cryptography/latest/DataAPIReference/API_DecryptData.html).<br>You can associate the alias with any key in the same Amazon Web Services Region. Each alias is associated with only one key at a time, but a key can have multiple aliases. You can't create an alias without a key. The alias must be unique in the account and Amazon Web Services Region, but you can create another alias with the same name in a different Amazon Web Services Region.<br>To change the key that's associated with the alias, call [UpdateAlias](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_UpdateAlias.html). To delete the alias, call [DeleteAlias](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_DeleteAlias.html). These operations don't affect the underlying key. To get the alias that you created, call [ListAliases](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_ListAliases.html).<br>Cross-account use: This operation can't be used across different Amazon Web Services accounts.<br>Related operations:<br>- [DeleteAlias](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_DeleteAlias.html)<br>- [GetAlias](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_GetAlias.html)<br>- [ListAliases](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_ListAliases.html)<br>- [UpdateAlias](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_UpdateAlias.html)
- HTTP: `POST /` with `X-Amz-Target: PaymentCryptographyControlPlane.CreateAlias`
- CLI: `aws payment-cryptography create-alias`
- boto3: `create_alias` (client `payment-cryptography`)
- IAM actions: `payment-cryptography:CreateAlias`
- Idempotent

Request (`CreateAliasInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AliasName` | string | yes | length 7..256; pattern `^alias/[a-zA-Z0-9/_-]+$` | A friendly name that you can use to refer to a key. An alias must begin with `alias/` followed by a name, for example `alias/ExampleAlias`. It can contain only alphanumeric characters, forward slashes (/), underscores (\_), and dashes (-).<br>Important:<br>Don't include personal, confidential or sensitive information in this field. This field may be displayed in plaintext in CloudTrail logs and other output. |
| `KeyArn` | string | no | length 70..150; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:key/[0-9a-zA-Z]{16,64}$` | The `KeyARN` of the key to associate with the alias. |

Response (`CreateAliasOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Alias` | [Alias](shapes-1.md#alias) |  | The alias for the key. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateKey`

- Creates an Amazon Web Services Payment Cryptography key, a logical representation of a cryptographic key, that is unique in your account and Amazon Web Services Region. You use keys for cryptographic functions such as encryption and decryption.<br>In addition to the key material used in cryptographic operations, an Amazon Web Services Payment Cryptography key includes metadata such as the key ARN, key usage, key origin, creation date, description, and key state.<br>When you create a key, you specify both immutable and mutable data about the key. The immutable data contains key attributes that define the scope and cryptographic operations that you can perform using the key, for example key class (example: `SYMMETRIC_KEY`), key algorithm (example: `TDES_2KEY`), key usage (example: `TR31_P0_PIN_ENCRYPTION_KEY`) and key modes of use (example: `Encrypt`). Amazon Web Services Payment Cryptography binds key attributes to keys using key blocks when you store or export them. Amazon Web Services Payment Cryptography stores the key contents wrapped and never stores or transmits them in the clear.<br>For information about valid combinations of key attributes, see [Understanding key attributes](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/keys-validattributes.html) in the Amazon Web Services Payment Cryptography User Guide. The mutable data contained within a key includes usage timestamp and key deletion timestamp and can be modified after creation.<br>You can use the `CreateKey` operation to generate an ECC (Elliptic Curve Cryptography) key pair used for establishing an ECDH (Elliptic Curve Diffie-Hellman) key agreement between two parties. In the ECDH key agreement process, both parties generate their own ECC key pair with key usage K3 and exchange the public keys. Each party then use their private key, the received public key from the other party, and the key derivation parameters including key derivation function, hash algorithm, derivation data, and key algorithm to derive a shared key.<br>To maintain the single-use principle of cryptographic keys in payments, ECDH derived keys should not be used for multiple purposes, such as a `TR31_P0_PIN_ENCRYPTION_KEY` and `TR31_K1_KEY_BLOCK_PROTECTION_KEY`. When creating ECC key pairs in Amazon Web Services Payment Cryptography you can optionally set the `DeriveKeyUsage` parameter, which defines the key usage bound to the symmetric key that will be derived using the ECC key pair.<br>You can use the `CreateKey` operation to generate a `TR31_11_ZKA_MASTER_KEY` key used for session key derivation.<br>Set the following parameters:<br>- `KeyClass`: `SYMMETRIC_KEY`<br>- `KeyAlgorithm`: `TDES_2KEY`<br>- `KeyModesOfUse`: `DeriveKey`<br>- `KeyUsage`: `TR31_11_ZKA_MASTER_KEY`<br>`TDES_2KEY` is the only key algorithm allowed, and `DeriveKey` is the only key mode of use allowed, for this key usage.<br>Cross-account use: This operation can't be used across different Amazon Web Services accounts.<br>Related operations:<br>- [DeleteKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_DeleteKey.html)<br>- [GetKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_GetKey.html)<br>- [ListKeys](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_ListKeys.html)
- HTTP: `POST /` with `X-Amz-Target: PaymentCryptographyControlPlane.CreateKey`
- CLI: `aws payment-cryptography create-key`
- boto3: `create_key` (client `payment-cryptography`)
- IAM actions: `payment-cryptography:CreateKey`, `payment-cryptography:TagResource`

Request (`CreateKeyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyAttributes` | [KeyAttributes](shapes-1.md#keyattributes) | yes |  | The role of the key, the algorithm it supports, and the cryptographic operations allowed with the key. This data is immutable after the key is created. |
| `KeyCheckValueAlgorithm` | [KeyCheckValueAlgorithm](shapes-1.md#keycheckvaluealgorithm) | no |  | The algorithm that Amazon Web Services Payment Cryptography uses to calculate the key check value (KCV). It is used to validate the key integrity.<br>For TDES keys, the KCV is computed by encrypting 8 bytes, each with value of zero, with the key to be checked and retaining the 3 highest order bytes of the encrypted result. For AES keys, the KCV is computed using a CMAC algorithm where the input data is 16 bytes of zero and retaining the 3 highest order bytes of the encrypted result. For HMAC keys, the KCV is computed using the hash selected at key creation on a zero-length message, taking the leftmost 3 bytes. |
| `Exportable` | boolean | yes |  | Specifies whether the key is exportable from the service. |
| `Enabled` | boolean | no |  | Specifies whether to enable the key. If the key is enabled, it is activated for use within the service. If the key is not enabled, then it is created but not activated. The default value is enabled. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | Assigns one or more tags to the Amazon Web Services Payment Cryptography key. Use this parameter to tag a key when it is created. To tag an existing Amazon Web Services Payment Cryptography key, use the [TagResource](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_TagResource.html) operation.<br>Each tag consists of a tag key and a tag value. Both the tag key and the tag value are required, but the tag value can be an empty (null) string. You can't have more than one tag on an Amazon Web Services Payment Cryptography key with the same tag key.<br>Important:<br>Don't include personal, confidential or sensitive information in this field. This field may be displayed in plaintext in CloudTrail logs and other output.<br>Note:<br>Tagging or untagging an Amazon Web Services Payment Cryptography key can allow or deny permission to the key. |
| `DeriveKeyUsage` | [DeriveKeyUsage](shapes-1.md#derivekeyusage) | no |  | The intended cryptographic usage of keys derived from the ECC key pair to be created.<br>After creating an ECC key pair, you cannot change the intended cryptographic usage of keys derived from it using ECDH. |
| `ReplicationRegions` | list<string> | no |  |  |

Response (`CreateKeyOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Key` | [Key](shapes-1.md#key) |  | The key material that contains all the key attributes. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteAlias`

- Deletes the alias, but doesn't affect the underlying key.<br>Each key can have multiple aliases. To get the aliases of all keys, use the [UpdateAlias](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_UpdateAlias.html) operation. To change the alias of a key, first use [DeleteAlias](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_DeleteAlias.html) to delete the current alias and then use [CreateAlias](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_CreateAlias.html) to create a new alias. To associate an existing alias with a different key, call [UpdateAlias](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_UpdateAlias.html).<br>Cross-account use: This operation can't be used across different Amazon Web Services accounts.<br>Related operations:<br>- [CreateAlias](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_CreateAlias.html)<br>- [GetAlias](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_GetAlias.html)<br>- [ListAliases](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_ListAliases.html)<br>- [UpdateAlias](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_UpdateAlias.html)
- HTTP: `POST /` with `X-Amz-Target: PaymentCryptographyControlPlane.DeleteAlias`
- CLI: `aws payment-cryptography delete-alias`
- boto3: `delete_alias` (client `payment-cryptography`)
- IAM actions: `payment-cryptography:DeleteAlias`
- Idempotent

Request (`DeleteAliasInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AliasName` | string | yes | length 7..256; pattern `^alias/[a-zA-Z0-9/_-]+$` | A friendly name that you can use to refer Amazon Web Services Payment Cryptography key. This value must begin with `alias/` followed by a name, such as `alias/ExampleAlias`. |

Response (`DeleteAliasOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteKey`

- Deletes the key material and metadata associated with Amazon Web Services Payment Cryptography key.<br>Key deletion is irreversible. After a key is deleted, you can't perform cryptographic operations using the key. For example, you can't decrypt data that was encrypted by a deleted Amazon Web Services Payment Cryptography key, and the data may become unrecoverable. Because key deletion is destructive, Amazon Web Services Payment Cryptography has a safety mechanism to prevent accidental deletion of a key. When you call this operation, Amazon Web Services Payment Cryptography disables the specified key but doesn't delete it until after a waiting period set using `DeleteKeyInDays`. The default waiting period is 7 days. During the waiting period, the `KeyState` is `DELETE_PENDING`. After the key is deleted, the `KeyState` is `DELETE_COMPLETE`.<br>You should delete a key only when you are sure that you don't need to use it anymore and no other parties are utilizing this key. If you aren't sure, consider deactivating it instead by calling [StopKeyUsage](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_StopKeyUsage.html).<br>Cross-account use: This operation supports cross-account use when the key has a resource-based policy that grants access. For more information, see [Resource-based policies](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/security_iam_resource-based-policies.html).<br>Related operations:<br>- [RestoreKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_RestoreKey.html)<br>- [StartKeyUsage](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_StartKeyUsage.html)<br>- [StopKeyUsage](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_StopKeyUsage.html)
- HTTP: `POST /` with `X-Amz-Target: PaymentCryptographyControlPlane.DeleteKey`
- CLI: `aws payment-cryptography delete-key`
- boto3: `delete_key` (client `payment-cryptography`)
- IAM actions: `payment-cryptography:DeleteKey`
- Idempotent

Request (`DeleteKeyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyIdentifier` | string | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `KeyARN` of the key that is scheduled for deletion. |
| `DeleteKeyInDays` | integer | no | range 3..180 | The waiting period for key deletion. The default value is seven days. |

Response (`DeleteKeyOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Key` | [Key](shapes-1.md#key) |  | The `KeyARN` of the key that is scheduled for deletion. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteResourcePolicy`

- Removes the resource-based policy attached to an Amazon Web Services Payment Cryptography key.<br>Cross-account use: This operation can't be used across different Amazon Web Services accounts.<br>Related operations:<br>- [PutResourcePolicy](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_PutResourcePolicy.html)<br>- [GetResourcePolicy](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_GetResourcePolicy.html)
- HTTP: `POST /` with `X-Amz-Target: PaymentCryptographyControlPlane.DeleteResourcePolicy`
- CLI: `aws payment-cryptography delete-resource-policy`
- boto3: `delete_resource_policy` (client `payment-cryptography`)
- IAM actions: `payment-cryptography:DeleteResourcePolicy`
- Idempotent

Request (`DeleteResourcePolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 70..150; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:key/[0-9a-zA-Z]{16,64}$` | The `KeyARN` of the key whose resource-based policy you want to delete. |

Response (`DeleteResourcePolicyOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DisableDefaultKeyReplicationRegions`

- Disables [Multi-Region key replication](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/keys-multi-region-replication.html) settings for the specified Amazon Web Services Regions in your Amazon Web Services account, preventing new keys from being automatically replicated to those regions.<br>After disabling Multi-Region key replication for specific regions, new keys created in your account will not be automatically replicated to those regions. You can still manually add replication to those regions for individual keys using the [AddKeyReplicationRegions](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_AddKeyReplicationRegions.html) operation.<br>This operation does not affect existing keys or their current replication configuration.<br>Cross-account use: This operation can't be used across different Amazon Web Services accounts.<br>Related operations:<br>- [EnableDefaultKeyReplicationRegions](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_EnableDefaultKeyReplicationRegions.html)<br>- [GetDefaultKeyReplicationRegions](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_GetDefaultKeyReplicationRegions.html)
- HTTP: `POST /` with `X-Amz-Target: PaymentCryptographyControlPlane.DisableDefaultKeyReplicationRegions`
- CLI: `aws payment-cryptography disable-default-key-replication-regions`
- boto3: `disable_default_key_replication_regions` (client `payment-cryptography`)
- IAM actions: `payment-cryptography:DisableDefaultKeyReplicationRegions`

Request (`DisableDefaultKeyReplicationRegionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationRegions` | list<string> | yes |  | The list of Amazon Web Services Regions to remove from the account's default replication regions.<br>New keys created after this operation will not automatically be replicated to these regions, though existing keys with replication to these regions will be unaffected. |

Response (`DisableDefaultKeyReplicationRegionsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EnabledReplicationRegions` | list<string> |  | The remaining list of regions where default key replication is still enabled for the account.<br>This reflects the account's default replication configuration after removing the specified regions. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DisassociateMpaTeam`

- Removes the association between a Multi-Party Approval (MPA) team and a protected operation.<br>Cross-account use: This operation can't be used across different Amazon Web Services accounts.<br>Related operations:<br>- [AssociateMpaTeam](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_AssociateMpaTeam.html)<br>- [GetMpaTeamAssociation](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_GetMpaTeamAssociation.html)
- HTTP: `POST /` with `X-Amz-Target: PaymentCryptographyControlPlane.DisassociateMpaTeam`
- CLI: `aws payment-cryptography disassociate-mpa-team`
- boto3: `disassociate_mpa_team` (client `payment-cryptography`)
- IAM actions: `payment-cryptography:DisassociateMpaTeam`

Request (`DisassociateMpaTeamInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [MpaOperation](shapes-1.md#mpaoperation) | yes |  | The protected operation to disassociate from the MPA team. Currently, the only supported value is `IMPORT_ROOT_PUBLIC_KEY_CERTIFICATE`. |
| `RequesterComment` | string | no | length ..200; sensitive | The comment from the requester explaining the reason for the disassociation.<br>Important:<br>Don't include personal, confidential or sensitive information in this field. This field may be displayed in plaintext in CloudTrail logs and other output. |

Response (`DisassociateMpaTeamOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MpaTeamAssociation` | [MpaTeamAssociation](shapes-1.md#mpateamassociation) |  | The details of the MPA team association. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `EnableDefaultKeyReplicationRegions`

- Enables [Multi-Region key replication](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/keys-multi-region-replication.html) settings for your Amazon Web Services account, causing new keys to be automatically replicated to the specified Amazon Web Services Regions when created.<br>When Multi-Region key replication are enabled, any new keys created in your account will automatically be replicated to these regions unless you explicitly override this behavior during key creation. This simplifies key management for applications that operate across multiple regions.<br>Existing keys are not affected by this operation - only keys created after enabling default replication will be automatically replicated.<br>Cross-account use: This operation can't be used across different Amazon Web Services accounts.<br>Related operations:<br>- [DisableDefaultKeyReplicationRegions](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_DisableDefaultKeyReplicationRegions.html)<br>- [GetDefaultKeyReplicationRegions](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_GetDefaultKeyReplicationRegions.html)
- HTTP: `POST /` with `X-Amz-Target: PaymentCryptographyControlPlane.EnableDefaultKeyReplicationRegions`
- CLI: `aws payment-cryptography enable-default-key-replication-regions`
- boto3: `enable_default_key_replication_regions` (client `payment-cryptography`)
- IAM actions: `payment-cryptography:EnableDefaultKeyReplicationRegions`

Request (`EnableDefaultKeyReplicationRegionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicationRegions` | list<string> | yes |  | The list of Amazon Web Services Regions to enable as default replication regions for the Amazon Web Services account for [Multi-Region key replication](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/keys-multi-region-replication.html).<br>New keys created in this account will automatically be replicated to these regions unless explicitly overridden during key creation. |

Response (`EnableDefaultKeyReplicationRegionsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EnabledReplicationRegions` | list<string> |  | The complete list of regions where default key replication is now enabled for the account.<br>This includes both previously enabled regions and the newly added regions from this operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ExportKey`

- Exports a key from Amazon Web Services Payment Cryptography.<br>Amazon Web Services Payment Cryptography simplifies key exchange by replacing the existing paper-based approach with a modern electronic approach. With `ExportKey` you can export symmetric keys using either symmetric and asymmetric key exchange mechanisms. Using this operation, you can share your Amazon Web Services Payment Cryptography generated keys with other service partners to perform cryptographic operations outside of Amazon Web Services Payment Cryptography<br>For symmetric key exchange, Amazon Web Services Payment Cryptography uses the ANSI X9 TR-31 norm in accordance with PCI PIN guidelines. And for asymmetric key exchange, Amazon Web Services Payment Cryptography supports ANSI X9 TR-34 norm, RSA unwrap, and ECDH (Elliptic Curve Diffie-Hellman) key exchange mechanisms. Asymmetric key exchange methods are typically used to establish bi-directional trust between the two parties exhanging keys and are used for initial key exchange such as Key Encryption Key (KEK). After which you can export working keys using symmetric method to perform various cryptographic operations within Amazon Web Services Payment Cryptography.<br>PCI requires specific minimum key strength of wrapping keys used to protect the keys being exchanged electronically. These requirements can change when PCI standards are revised. The rules specify that wrapping keys used for transport must be at least as strong as the key being protected. For more information on recommended key strength of wrapping keys and key exchange mechanism, see [Importing and exporting keys](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/keys-importexport.html) in the Amazon Web Services Payment Cryptography User Guide.<br>You can also use `ExportKey` functionality to generate and export an IPEK (Initial Pin Encryption Key) from Amazon Web Services Payment Cryptography using either TR-31 or TR-34 export key exchange. IPEK is generated from BDK (Base Derivation Key) and `ExportDukptInitialKey` attribute KSN (`KeySerialNumber`). The generated IPEK does not persist within Amazon Web Services Payment Cryptography and has to be re-generated each time during export.<br>For key exchange using TR-31 or TR-34 key blocks, you can also export optional blocks within the key block header which contain additional attribute information about the key. The `KeyVersion` within `KeyBlockHeaders` indicates the version of the key within the key block. Furthermore, `KeyExportability` within `KeyBlockHeaders` can be used to further restrict exportability of the key after export from Amazon Web Services Payment Cryptography.<br>The `OptionalBlocks` contain the additional data related to the key. For information on data type that can be included within optional blocks, refer to [ASC X9.143-2022](https://webstore.ansi.org/standards/ascx9/ansix91432022).<br>Note:<br>Data included in key block headers is signed but transmitted in clear text. Sensitive or confidential information should not be included in optional blocks. Refer to ASC X9.143-2022 standard for information on allowed data type.<br>To export initial keys (KEK) or IPEK using TR-34<br>Using this operation, you can export initial key using TR-34 asymmetric key exchange. You can only export KEK generated within Amazon Web Services Payment Cryptography. In TR-34 terminology, the sending party of the key is called Key Distribution Host (KDH) and the receiving party of the key is called Key Receiving Device (KRD). During key export process, KDH is Amazon Web Services Payment Cryptography which initiates key export and KRD is the user receiving the key.<br>To initiate TR-34 key export, the KRD must obtain an export token by calling [GetParametersForExport](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_GetParametersForExport.html). This operation also generates a key pair for the purpose of key export, signs the key and returns back the signing public key certificate (also known as KDH signing certificate) and root certificate chain. The KDH uses the private key to sign the the export payload and the signing public key certificate is provided to KRD to verify the signature. The KRD can import the root certificate into its Hardware Security Module (HSM), as required. The export token and the associated KDH signing certificate expires after 30 days.<br>Next the KRD generates a key pair for the the purpose of encrypting the KDH key and provides the public key cerificate (also known as KRD wrapping certificate) back to KDH. The KRD will also import the root cerificate chain into Amazon Web Services Payment Cryptography by calling [ImportKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_ImportKey.html) for `RootCertificatePublicKey`. The KDH, Amazon Web Services Payment Cryptography, will use the KRD wrapping cerificate to encrypt (wrap) the key under export and signs it with signing private key to generate a TR-34 WrappedKeyBlock. For more information on TR-34 key export, see section [Exporting symmetric keys](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/keys-export.html) in the Amazon Web Services Payment Cryptography User Guide.<br>Set the following parameters:<br>- `ExportAttributes`: Specify export attributes in case of IPEK export. This parameter is optional for KEK export.<br>- `ExportKeyIdentifier`: The `KeyARN` of the KEK or BDK (in case of IPEK) under export.<br>- `KeyMaterial`: Use `Tr34KeyBlock` parameters.<br>- `CertificateAuthorityPublicKeyIdentifier`: The `KeyARN` of the certificate chain that signed the KRD wrapping key certificate.<br>- `ExportToken`: Obtained from KDH by calling [GetParametersForImport](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_GetParametersForImport.html).<br>- `WrappingKeyCertificate`: The public key certificate in PEM format (base64 encoded) of the KRD wrapping key Amazon Web Services Payment Cryptography uses for encryption of the TR-34 export payload. This certificate must be signed by the root certificate (CertificateAuthorityPublicKeyIdentifier) imported into Amazon Web Services Payment Cryptography.<br>When this operation is successful, Amazon Web Services Payment Cryptography returns the KEK or IPEK as a TR-34 WrappedKeyBlock.<br>To export initial keys (KEK) or IPEK using RSA Wrap and Unwrap<br>Using this operation, you can export initial key using asymmetric RSA wrap and unwrap key exchange method. To initiate export, generate an asymmetric key pair on the receiving HSM and obtain the public key certificate in PEM format (base64 encoded) for the purpose of wrapping and the root certifiate chain. Import the root certificate into Amazon Web Services Payment Cryptography by calling [ImportKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_ImportKey.html) for `RootCertificatePublicKey`.<br>Next call `ExportKey` and set the following parameters:<br>- `CertificateAuthorityPublicKeyIdentifier`: The `KeyARN` of the certificate chain that signed wrapping key certificate.<br>- `KeyMaterial`: Set to `KeyCryptogram`.<br>- `WrappingKeyCertificate`: The public key certificate in PEM format (base64 encoded) obtained by the receiving HSM and signed by the root certificate (CertificateAuthorityPublicKeyIdentifier) imported into Amazon Web Services Payment Cryptography. The receiving HSM uses its private key component to unwrap the WrappedKeyCryptogram.<br>When this operation is successful, Amazon Web Services Payment Cryptography returns the WrappedKeyCryptogram.<br>To export working keys or IPEK using TR-31<br>Using this operation, you can export working keys or IPEK using TR-31 symmetric key exchange. In TR-31, you must use an initial key such as KEK to encrypt or wrap the key under export. To establish a KEK, you can use [CreateKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_CreateKey.html) or [ImportKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_ImportKey.html).<br>Set the following parameters:<br>- `ExportAttributes`: Specify export attributes in case of IPEK export. This parameter is optional for KEK export.<br>- `ExportKeyIdentifier`: The `KeyARN` of the KEK or BDK (in case of IPEK) under export.<br>- `KeyMaterial`: Use `Tr31KeyBlock` parameters.<br>To export working keys using ECDH<br>You can also use ECDH key agreement to export working keys in a TR-31 keyblock, where the wrapping key is an ECDH derived key.<br>To initiate a TR-31 key export using ECDH, both sides must create an ECC key pair with key usage K3 and exchange public key certificates. In Amazon Web Services Payment Cryptography, you can do this by calling `CreateKey`. If you have not already done so, you must import the CA chain that issued the receiving public key certificate by calling `ImportKey` with input `RootCertificatePublicKey` for root CA or `TrustedPublicKey` for intermediate CA. You can then complete a TR-31 key export by deriving a shared wrapping key using the service ECC key pair, public certificate of your ECC key pair outside of Amazon Web Services Payment Cryptography, and the key derivation parameters including key derivation function, hash algorithm, derivation data, key algorithm.<br>- `KeyMaterial`: Use `DiffieHellmanTr31KeyBlock` parameters.<br>- `PrivateKeyIdentifier`: The `KeyArn` of the ECC key pair created within Amazon Web Services Payment Cryptography to derive a shared KEK.<br>- `PublicKeyCertificate`: The public key certificate of the receiving ECC key pair in PEM format (base64 encoded) to derive a shared KEK.<br>- `CertificateAuthorityPublicKeyIdentifier`: The `keyARN` of the CA that signed the public key certificate of the receiving ECC key pair.<br>When this operation is successful, Amazon Web Services Payment Cryptography returns the working key as a TR-31 WrappedKeyBlock, where the wrapping key is the ECDH derived key.<br>Cross-account use: This operation supports cross-account use when the key has a resource-based policy that grants access. For more information, see [Resource-based policies](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/security_iam_resource-based-policies.html).<br>Related operations:<br>- [GetParametersForExport](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_GetParametersForExport.html)<br>- [ImportKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_ImportKey.html)
- HTTP: `POST /` with `X-Amz-Target: PaymentCryptographyControlPlane.ExportKey`
- CLI: `aws payment-cryptography export-key`
- boto3: `export_key` (client `payment-cryptography`)
- IAM actions: `payment-cryptography:ExportKey`

Request (`ExportKeyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyMaterial` | [ExportKeyMaterial](shapes-1.md#exportkeymaterial) | yes |  | The key block format type, for example, TR-34 or TR-31, to use during key material export. |
| `ExportKeyIdentifier` | string | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `KeyARN` of the key under export from Amazon Web Services Payment Cryptography. |
| `ExportAttributes` | [ExportAttributes](shapes-1.md#exportattributes) | no |  | The attributes for IPEK generation during export. |

Response (`ExportKeyOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WrappedKey` | [WrappedKey](shapes-1.md#wrappedkey) |  | The key material under export as a TR-34 WrappedKeyBlock or a TR-31 WrappedKeyBlock. or a RSA WrappedKeyCryptogram. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAlias`

- Gets the Amazon Web Services Payment Cryptography key associated with the alias.<br>Cross-account use: This operation can't be used across different Amazon Web Services accounts.<br>Related operations:<br>- [CreateAlias](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_CreateAlias.html)<br>- [DeleteAlias](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_DeleteAlias.html)<br>- [ListAliases](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_ListAliases.html)<br>- [UpdateAlias](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_UpdateAlias.html)
- HTTP: `POST /` with `X-Amz-Target: PaymentCryptographyControlPlane.GetAlias`
- CLI: `aws payment-cryptography get-alias`
- boto3: `get_alias` (client `payment-cryptography`)
- IAM actions: `payment-cryptography:GetAlias`
- Read-only

Request (`GetAliasInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AliasName` | string | yes | length 7..256; pattern `^alias/[a-zA-Z0-9/_-]+$` | The alias of the Amazon Web Services Payment Cryptography key. |

Response (`GetAliasOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Alias` | [Alias](shapes-1.md#alias) |  | The alias of the Amazon Web Services Payment Cryptography key. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetCertificateSigningRequest`

- Creates a certificate signing request (CSR) from a key pair.
- HTTP: `POST /` with `X-Amz-Target: PaymentCryptographyControlPlane.GetCertificateSigningRequest`
- CLI: `aws payment-cryptography get-certificate-signing-request`
- boto3: `get_certificate_signing_request` (client `payment-cryptography`)
- IAM actions: `payment-cryptography:GetCertificateSigningRequest`

Request (`GetCertificateSigningRequestInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyIdentifier` | string | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | Asymmetric key used for generating the certificate signing request |
| `SigningAlgorithm` | [SigningAlgorithmType](shapes-1.md#signingalgorithmtype) | yes |  | The cryptographic algorithm used to sign your CSR. |
| `CertificateSubject` | [CertificateSubjectType](shapes-1.md#certificatesubjecttype) | yes |  | The metadata used to create the CSR. |

Response (`GetCertificateSigningRequestOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CertificateSigningRequest` | string | length 1..32768; pattern `^[^\[;\]<>]+$`; sensitive | The certificate signing request generated using the key pair associated with the key identifier. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetDefaultKeyReplicationRegions`

- Retrieves the list of Amazon Web Services Regions where [Multi-Region key replication](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/keys-multi-region-replication.html) is currently enabled for your Amazon Web Services account.<br>This operation returns the current Multi-Region key replication configuration. New keys created in your account will be automatically replicated to these regions unless explicitly overridden during key creation.<br>Cross-account use: This operation can't be used across different Amazon Web Services accounts.<br>Related operations:<br>- [EnableDefaultKeyReplicationRegions](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_EnableDefaultKeyReplicationRegions.html)<br>- [DisableDefaultKeyReplicationRegions](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_DisableDefaultKeyReplicationRegions.html)
- HTTP: `POST /` with `X-Amz-Target: PaymentCryptographyControlPlane.GetDefaultKeyReplicationRegions`
- CLI: `aws payment-cryptography get-default-key-replication-regions`
- boto3: `get_default_key_replication_regions` (client `payment-cryptography`)
- IAM actions: `payment-cryptography:GetDefaultKeyReplicationRegions`

Request (`GetDefaultKeyReplicationRegionsInput`):

(no members)

Response (`GetDefaultKeyReplicationRegionsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EnabledReplicationRegions` | list<string> |  | The list of regions where default key replication is currently enabled for the account.<br>New keys created in this account will automatically be replicated to these regions unless explicitly configured otherwise during key creation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetKey`

- Gets the key metadata for an Amazon Web Services Payment Cryptography key, including the immutable and mutable attributes specified when the key was created. Returns key metadata including attributes, state, and timestamps, but does not return the actual cryptographic key material.<br>Cross-account use: This operation supports cross-account use when the key has a resource-based policy that grants access. For more information, see [Resource-based policies](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/security_iam_resource-based-policies.html).<br>Related operations:<br>- [CreateKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_CreateKey.html)<br>- [DeleteKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_DeleteKey.html)<br>- [ListKeys](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_ListKeys.html)
- HTTP: `POST /` with `X-Amz-Target: PaymentCryptographyControlPlane.GetKey`
- CLI: `aws payment-cryptography get-key`
- boto3: `get_key` (client `payment-cryptography`)
- IAM actions: `payment-cryptography:GetKey`
- Read-only

Request (`GetKeyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyIdentifier` | string | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `KeyARN` of the Amazon Web Services Payment Cryptography key. |

Response (`GetKeyOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Key` | [Key](shapes-1.md#key) |  | Contains the key metadata, including both immutable and mutable attributes for the key, but does not include actual cryptographic key material. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetMpaTeamAssociation`

- Returns the Multi-Party Approval (MPA) team association for a protected operation.<br>Cross-account use: This operation can't be used across different Amazon Web Services accounts.<br>Related operations:<br>- [AssociateMpaTeam](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_AssociateMpaTeam.html)<br>- [DisassociateMpaTeam](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_DisassociateMpaTeam.html)
- HTTP: `POST /` with `X-Amz-Target: PaymentCryptographyControlPlane.GetMpaTeamAssociation`
- CLI: `aws payment-cryptography get-mpa-team-association`
- boto3: `get_mpa_team_association` (client `payment-cryptography`)
- IAM actions: `payment-cryptography:GetMpaTeamAssociation`
- Read-only

Request (`GetMpaTeamAssociationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [MpaOperation](shapes-1.md#mpaoperation) | yes |  | The protected operation whose MPA team association you want to retrieve. Currently, the only supported value is `IMPORT_ROOT_PUBLIC_KEY_CERTIFICATE`. |

Response (`GetMpaTeamAssociationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `MpaTeamAssociation` | [MpaTeamAssociation](shapes-1.md#mpateamassociation) |  | The details of the MPA team association. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetParametersForExport`

- Gets the export token and the signing key certificate to initiate a TR-34 key export from Amazon Web Services Payment Cryptography.<br>The signing key certificate signs the wrapped key under export within the TR-34 key payload. The export token and signing key certificate must be in place and operational before calling [ExportKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_ExportKey.html). The export token expires in 30 days. You can use the same export token to export multiple keys from your service account.<br>To return a previously generated export token and signing key certificate instead of generating new ones, set `ReuseLastGeneratedToken` to `true`.<br>Cross-account use: This operation can't be used across different Amazon Web Services accounts.<br>Related operations:<br>- [ExportKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_ExportKey.html)<br>- [GetParametersForImport](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_GetParametersForImport.html)
- HTTP: `POST /` with `X-Amz-Target: PaymentCryptographyControlPlane.GetParametersForExport`
- CLI: `aws payment-cryptography get-parameters-for-export`
- boto3: `get_parameters_for_export` (client `payment-cryptography`)
- IAM actions: `payment-cryptography:GetParametersForExport`

Request (`GetParametersForExportInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyMaterialType` | [KeyMaterialType](shapes-1.md#keymaterialtype) | yes |  | The key block format type (for example, TR-34 or TR-31) to use during key material export. Export token is only required for a TR-34 key export, `TR34_KEY_BLOCK`. Export token is not required for TR-31 key export. |
| `SigningKeyAlgorithm` | [KeyAlgorithm](shapes-1.md#keyalgorithm) | yes |  | The signing key algorithm to generate a signing key certificate. This certificate signs the wrapped key under export within the TR-34 key block. `RSA_2048` is the only signing key algorithm allowed. |
| `ReuseLastGeneratedToken` | boolean | no |  | Specifies whether to reuse the existing export token and signing key certificate. If set to `true` and a valid export token exists for the same key material type and signing key algorithm with at least 7 days of remaining validity, the existing token and signing key certificate are returned. Otherwise, a new export token and signing key certificate are generated. The default value is `false`, which generates a new export token and signing key certificate on every call. |

Response (`GetParametersForExportOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SigningKeyCertificate` | string | length 1..32768; pattern `^[^\[;\]<>]+$` | The signing key certificate in PEM format (base64 encoded) of the public key for signature within the TR-34 key block. The certificate expires after 30 days. |
| `SigningKeyCertificateChain` | string | length 1..32768; pattern `^[^\[;\]<>]+$` | The root certificate authority (CA) that signed the signing key certificate in PEM format (base64 encoded). |
| `SigningKeyAlgorithm` | [KeyAlgorithm](shapes-1.md#keyalgorithm) |  | The algorithm of the signing key certificate for use in TR-34 key block generation. `RSA_2048` is the only signing key algorithm allowed. |
| `ExportToken` | string | pattern `^(export-token-[0-9a-zA-Z]{16,64})?$` | The export token to initiate key export from Amazon Web Services Payment Cryptography. The export token expires after 30 days. You can use the same export token to export multiple keys from the same service account. |
| `ParametersValidUntilTimestamp` | timestamp |  | The validity period of the export token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetParametersForImport`

- Gets the import token and the wrapping key certificate in PEM format (base64 encoded) to initiate a TR-34 WrappedKeyBlock or a RSA WrappedKeyCryptogram import into Amazon Web Services Payment Cryptography.<br>The wrapping key certificate wraps the key under import. The import token and wrapping key certificate must be in place and operational before calling [ImportKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_ImportKey.html). The import token expires in 30 days. You can use the same import token to import multiple keys into your service account.<br>To return a previously generated import token and wrapping key certificate instead of generating new ones, set `ReuseLastGeneratedToken` to `true`.<br>Cross-account use: This operation can't be used across different Amazon Web Services accounts.<br>Related operations:<br>- [GetParametersForExport](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_GetParametersForExport.html)<br>- [ImportKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_ImportKey.html)
- HTTP: `POST /` with `X-Amz-Target: PaymentCryptographyControlPlane.GetParametersForImport`
- CLI: `aws payment-cryptography get-parameters-for-import`
- boto3: `get_parameters_for_import` (client `payment-cryptography`)
- IAM actions: `payment-cryptography:GetParametersForImport`

Request (`GetParametersForImportInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyMaterialType` | [KeyMaterialType](shapes-1.md#keymaterialtype) | yes |  | The method to use for key material import. Import token is only required for TR-34 WrappedKeyBlock (`TR34_KEY_BLOCK`) and RSA WrappedKeyCryptogram (`KEY_CRYPTOGRAM`).<br>Import token is not required for TR-31, root public key cerificate or trusted public key certificate. |
| `WrappingKeyAlgorithm` | [KeyAlgorithm](shapes-1.md#keyalgorithm) | yes |  | The wrapping key algorithm to generate a wrapping key certificate. This certificate wraps the key under import.<br>At this time, `RSA_2048` is the allowed algorithm for TR-34 WrappedKeyBlock import. Additionally, `RSA_2048`, `RSA_3072`, `RSA_4096` are the allowed algorithms for RSA WrappedKeyCryptogram import. |
| `ReuseLastGeneratedToken` | boolean | no |  | Specifies whether to reuse the existing import token and wrapping key certificate. If set to `true` and a valid import token exists for the same key material type and wrapping key algorithm with at least 7 days of remaining validity, the existing token and wrapping key certificate are returned. Otherwise, a new import token and wrapping key certificate are generated. The default value is `false`, which generates a new import token and wrapping key certificate on every call. |

Response (`GetParametersForImportOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `WrappingKeyCertificate` | string | length 1..32768; pattern `^[^\[;\]<>]+$` | The wrapping key certificate in PEM format (base64 encoded) of the wrapping key for use within the TR-34 key block. The certificate expires in 30 days. |
| `WrappingKeyCertificateChain` | string | length 1..32768; pattern `^[^\[;\]<>]+$` | The Amazon Web Services Payment Cryptography root certificate authority (CA) that signed the wrapping key certificate in PEM format (base64 encoded). |
| `WrappingKeyAlgorithm` | [KeyAlgorithm](shapes-1.md#keyalgorithm) |  | The algorithm of the wrapping key for use within TR-34 WrappedKeyBlock or RSA WrappedKeyCryptogram. |
| `ImportToken` | string | pattern `^(import-token-[0-9a-zA-Z]{16,64})?$` | The import token to initiate key import into Amazon Web Services Payment Cryptography. The import token expires after 30 days. You can use the same import token to import multiple keys to the same service account. |
| `ParametersValidUntilTimestamp` | timestamp |  | The validity period of the import token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetPublicKeyCertificate`

- Gets the public key certificate of the asymmetric key pair that exists within Amazon Web Services Payment Cryptography.<br>Unlike the private key of an asymmetric key, which never leaves Amazon Web Services Payment Cryptography unencrypted, callers with `GetPublicKeyCertificate` permission can download the public key certificate of the asymmetric key. You can share the public key certificate to allow others to encrypt messages and verify signatures outside of Amazon Web Services Payment Cryptography<br>Cross-account use: This operation supports cross-account use when the key has a resource-based policy that grants access. For more information, see [Resource-based policies](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/security_iam_resource-based-policies.html).
- HTTP: `POST /` with `X-Amz-Target: PaymentCryptographyControlPlane.GetPublicKeyCertificate`
- CLI: `aws payment-cryptography get-public-key-certificate`
- boto3: `get_public_key_certificate` (client `payment-cryptography`)
- IAM actions: `payment-cryptography:GetPublicKeyCertificate`
- Read-only

Request (`GetPublicKeyCertificateInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyIdentifier` | string | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `KeyARN` of the asymmetric key pair. |

Response (`GetPublicKeyCertificateOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `KeyCertificate` | string | length 1..32768; pattern `^[^\[;\]<>]+$` | The public key component of the asymmetric key pair in a certificate PEM format (base64 encoded). It is signed by the root certificate authority (CA). The certificate is valid for 90 days from the time it is issued. The service returns a cached certificate if one exists with at least 30 days of remaining validity. Otherwise, a new 90-day certificate is issued. |
| `KeyCertificateChain` | string | length 1..32768; pattern `^[^\[;\]<>]+$` | The root certificate authority (CA) that signed the public key certificate in PEM format (base64 encoded) of the asymmetric key pair. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetResourcePolicy`

- Returns the resource-based policy attached to an Amazon Web Services Payment Cryptography key.<br>Cross-account use: This operation can't be used across different Amazon Web Services accounts.<br>Related operations:<br>- [PutResourcePolicy](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_PutResourcePolicy.html)<br>- [DeleteResourcePolicy](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_DeleteResourcePolicy.html)
- HTTP: `POST /` with `X-Amz-Target: PaymentCryptographyControlPlane.GetResourcePolicy`
- CLI: `aws payment-cryptography get-resource-policy`
- boto3: `get_resource_policy` (client `payment-cryptography`)
- IAM actions: `payment-cryptography:GetResourcePolicy`
- Read-only

Request (`GetResourcePolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 70..150; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:key/[0-9a-zA-Z]{16,64}$` | The `KeyARN` of the key whose resource-based policy you want to retrieve. |

Response (`GetResourcePolicyOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceArn` | string | length 70..150; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:key/[0-9a-zA-Z]{16,64}$` | The `KeyARN` of the key. |
| `Policy` | string | length 1..20480; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The resource-based policy attached to the key, in JSON format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ImportKey`

- Imports symmetric keys and public key certificates in PEM format (base64 encoded) into Amazon Web Services Payment Cryptography.<br>Amazon Web Services Payment Cryptography simplifies key exchange by replacing the existing paper-based approach with a modern electronic approach. With `ImportKey` you can import symmetric keys using either symmetric and asymmetric key exchange mechanisms.<br>For symmetric key exchange, Amazon Web Services Payment Cryptography uses the ANSI X9 TR-31 norm in accordance with PCI PIN guidelines. And for asymmetric key exchange, Amazon Web Services Payment Cryptography supports ANSI X9 TR-34 norm, RSA unwrap, and ECDH (Elliptic Curve Diffie-Hellman) key exchange mechanisms. Asymmetric key exchange methods are typically used to establish bi-directional trust between the two parties exhanging keys and are used for initial key exchange such as Key Encryption Key (KEK) or Zone Master Key (ZMK). After which you can import working keys using symmetric method to perform various cryptographic operations within Amazon Web Services Payment Cryptography.<br>PCI requires specific minimum key strength of wrapping keys used to protect the keys being exchanged electronically. These requirements can change when PCI standards are revised. The rules specify that wrapping keys used for transport must be at least as strong as the key being protected. For more information on recommended key strength of wrapping keys and key exchange mechanism, see [Importing and exporting keys](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/keys-importexport.html) in the Amazon Web Services Payment Cryptography User Guide.<br>You can also import a root public key certificate, used to sign other public key certificates, or a trusted public key certificate under an already established root public key certificate.<br>To import a public root key certificate<br>Using this operation, you can import the public component (in PEM cerificate format) of your private root key. You can use the imported public root key certificate for digital signatures, for example signing wrapping key or signing key in TR-34, within your Amazon Web Services Payment Cryptography account.<br>Set the following parameters:<br>- `KeyMaterial`: `RootCertificatePublicKey`<br>- `KeyClass`: `PUBLIC_KEY`<br>- `KeyModesOfUse`: `Verify`<br>- `KeyUsage`: `TR31_S0_ASYMMETRIC_KEY_FOR_DIGITAL_SIGNATURE`<br>- `PublicKeyCertificate`: The public key certificate in PEM format (base64 encoded) of the private root key under import.<br>To import a trusted public key certificate<br>The root public key certificate must be in place and operational before you import a trusted public key certificate. Set the following parameters:<br>- `KeyMaterial`: `TrustedCertificatePublicKey`<br>- `CertificateAuthorityPublicKeyIdentifier`: `KeyArn` of the `RootCertificatePublicKey`.<br>- `KeyModesOfUse` and `KeyUsage`: Corresponding to the cryptographic operations such as wrap, sign, or encrypt that you will allow the trusted public key certificate to perform.<br>- `PublicKeyCertificate`: The trusted public key certificate in PEM format (base64 encoded) under import.<br>To import initial keys (KEK or ZMK or similar) using TR-34<br>Using this operation, you can import initial key using TR-34 asymmetric key exchange. In TR-34 terminology, the sending party of the key is called Key Distribution Host (KDH) and the receiving party of the key is called Key Receiving Device (KRD). During the key import process, KDH is the user who initiates the key import and KRD is Amazon Web Services Payment Cryptography who receives the key.<br>To initiate TR-34 key import, the KDH must obtain an import token by calling [GetParametersForImport](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_GetParametersForImport.html). This operation generates an encryption keypair for the purpose of key import, signs the key and returns back the wrapping key certificate (also known as KRD wrapping certificate) and the root certificate chain. The KDH must trust and install the KRD wrapping certificate on its HSM and use it to encrypt (wrap) the KDH key during TR-34 WrappedKeyBlock generation. The import token and associated KRD wrapping certificate expires after 30 days.<br>Next the KDH generates a key pair for the purpose of signing the encrypted KDH key and provides the public certificate of the signing key to Amazon Web Services Payment Cryptography. The KDH will also need to import the root certificate chain of the KDH signing certificate by calling `ImportKey` for `RootCertificatePublicKey`. For more information on TR-34 key import, see section [Importing symmetric keys](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/keys-import.html) in the Amazon Web Services Payment Cryptography User Guide.<br>Set the following parameters:<br>- `KeyMaterial`: Use `Tr34KeyBlock` parameters.<br>- `CertificateAuthorityPublicKeyIdentifier`: The `KeyARN` of the certificate chain that signed the KDH signing key certificate.<br>- `ImportToken`: Obtained from KRD by calling [GetParametersForImport](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_GetParametersForImport.html).<br>- `WrappedKeyBlock`: The TR-34 wrapped key material from KDH. It contains the KDH key under import, wrapped with KRD wrapping certificate and signed by KDH signing private key. This TR-34 key block is typically generated by the KDH Hardware Security Module (HSM) outside of Amazon Web Services Payment Cryptography.<br>- `SigningKeyCertificate`: The public key certificate in PEM format (base64 encoded) of the KDH signing key generated under the root certificate (CertificateAuthorityPublicKeyIdentifier) imported in Amazon Web Services Payment Cryptography.<br>To import initial keys (KEK or ZMK or similar) using RSA Wrap and Unwrap<br>Using this operation, you can import initial key using asymmetric RSA wrap and unwrap key exchange method. To initiate import, call [GetParametersForImport](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_GetParametersForImport.html) with `KeyMaterial` set to `KEY_CRYPTOGRAM` to generate an import token. This operation also generates an encryption keypair for the purpose of key import, signs the key and returns back the wrapping key certificate in PEM format (base64 encoded) and its root certificate chain. The import token and associated KRD wrapping certificate expires after 30 days.<br>You must trust and install the wrapping certificate and its certificate chain on the sending HSM and use it to wrap the key under export for WrappedKeyCryptogram generation. Next call `ImportKey` with `KeyMaterial` set to `KEY_CRYPTOGRAM` and provide the `ImportToken` and `KeyAttributes` for the key under import.<br>To import working keys using TR-31<br>Amazon Web Services Payment Cryptography uses TR-31 symmetric key exchange norm to import working keys. A KEK must be established within Amazon Web Services Payment Cryptography by using TR-34 key import or by using [CreateKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_CreateKey.html). To initiate a TR-31 key import, set the following parameters:<br>- `KeyMaterial`: Use `Tr31KeyBlock` parameters.<br>- `WrappedKeyBlock`: The TR-31 wrapped key material. It contains the key under import, encrypted using KEK. The TR-31 key block is typically generated by a HSM outside of Amazon Web Services Payment Cryptography.<br>- `WrappingKeyIdentifier`: The `KeyArn` of the KEK that Amazon Web Services Payment Cryptography uses to decrypt or unwrap the key under import.<br>To import working keys using ECDH<br>You can also use ECDH key agreement to import working keys as a TR-31 keyblock, where the wrapping key is an ECDH derived key.<br>To initiate a TR-31 key import using ECDH, both sides must create an ECC key pair with key usage K3 and exchange public key certificates. In Amazon Web Services Payment Cryptography, you can do this by calling `CreateKey` and then `GetPublicKeyCertificate` to retrieve its public key certificate. Next, you can then generate a TR-31 WrappedKeyBlock using your own ECC key pair, the public certificate of the service's ECC key pair, and the key derivation parameters including key derivation function, hash algorithm, derivation data, and key algorithm. If you have not already done so, you must import the CA chain that issued the receiving public key certificate by calling `ImportKey` with input `RootCertificatePublicKey` for root CA or `TrustedPublicKey` for intermediate CA. To complete the TR-31 key import, you can use the following parameters. It is important that the ECDH key derivation parameters you use should match those used during import to derive the same shared wrapping key within Amazon Web Services Payment Cryptography.<br>- `KeyMaterial`: Use `DiffieHellmanTr31KeyBlock` parameters.<br>- `PrivateKeyIdentifier`: The `KeyArn` of the ECC key pair created within Amazon Web Services Payment Cryptography to derive a shared KEK.<br>- `PublicKeyCertificate`: The public key certificate of the receiving ECC key pair in PEM format (base64 encoded) to derive a shared KEK.<br>- `CertificateAuthorityPublicKeyIdentifier`: The `keyARN` of the CA that signed the public key certificate of the receiving ECC key pair.<br>To import keys with key usage `TR31_11_ZKA_MASTER_KEY`<br>Using this operation, you can import a `TR31_11_ZKA_MASTER_KEY` key as a `Tr31KeyBlock`, `DiffieHellmanTr31KeyBlock`, `Tr34KeyBlock`, or `KeyCryptogram`. You can use the imported key for session key derivation.<br>The key under import must have the following attributes:<br>- `KeyClass`: `SYMMETRIC_KEY`<br>- `KeyAlgorithm`: `TDES_2KEY`<br>- `KeyModesOfUse`: `DeriveKey`<br>- `KeyUsage`: `TR31_11_ZKA_MASTER_KEY`<br>When you use `KeyCryptogram`, provide these values in `KeyAttributes` for the key under import.<br>Cross-account use: This operation supports cross-account use when the key has a resource-based policy that grants access. For more information, see [Resource-based policies](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/security_iam_resource-based-policies.html).<br>Related operations:<br>- [ExportKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_ExportKey.html)<br>- [GetParametersForImport](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_GetParametersForImport.html)
- HTTP: `POST /` with `X-Amz-Target: PaymentCryptographyControlPlane.ImportKey`
- CLI: `aws payment-cryptography import-key`
- boto3: `import_key` (client `payment-cryptography`)
- IAM actions: `payment-cryptography:ImportKey`, `payment-cryptography:TagResource`

Request (`ImportKeyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyMaterial` | [ImportKeyMaterial](shapes-1.md#importkeymaterial) | yes |  | The key or public key certificate type to use during key material import, for example TR-34 or RootCertificatePublicKey. |
| `KeyCheckValueAlgorithm` | [KeyCheckValueAlgorithm](shapes-1.md#keycheckvaluealgorithm) | no |  | The algorithm that Amazon Web Services Payment Cryptography uses to calculate the key check value (KCV). It is used to validate the key integrity.<br>For TDES keys, the KCV is computed by encrypting 8 bytes, each with value of zero, with the key to be checked and retaining the 3 highest order bytes of the encrypted result. For AES keys, the KCV is computed using a CMAC algorithm where the input data is 16 bytes of zero and retaining the 3 highest order bytes of the encrypted result. For HMAC keys, the KCV is computed using the hash selected at key creation on a zero-length message, taking the leftmost 3 bytes. |
| `Enabled` | boolean | no |  | Specifies whether import key is enabled. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | Assigns one or more tags to the Amazon Web Services Payment Cryptography key. Use this parameter to tag a key when it is imported. To tag an existing Amazon Web Services Payment Cryptography key, use the [TagResource](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_TagResource.html) operation.<br>Each tag consists of a tag key and a tag value. Both the tag key and the tag value are required, but the tag value can be an empty (null) string. You can't have more than one tag on an Amazon Web Services Payment Cryptography key with the same tag key. If you specify an existing tag key with a different tag value, Amazon Web Services Payment Cryptography replaces the current tag value with the specified one.<br>Important:<br>Don't include personal, confidential or sensitive information in this field. This field may be displayed in plaintext in CloudTrail logs and other output.<br>Note:<br>Tagging or untagging an Amazon Web Services Payment Cryptography key can allow or deny permission to the key. |
| `ReplicationRegions` | list<string> | no |  |  |
| `RequesterComment` | string | no | length ..200; sensitive | The comment from the requester explaining the reason for the import.<br>Important:<br>Don't include personal, confidential or sensitive information in this field. This field may be displayed in plaintext in CloudTrail logs and other output. |

Response (`ImportKeyOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Key` | [Key](shapes-1.md#key) |  | The `KeyARN` of the key material imported within Amazon Web Services Payment Cryptography. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAliases`

- Lists the aliases for all keys in the caller's Amazon Web Services account and Amazon Web Services Region. You can filter the aliases by `keyARN`. For more information, see [Using aliases](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/keys-managealias.html) in the Amazon Web Services Payment Cryptography User Guide.<br>This is a paginated operation, which means that each response might contain only a subset of all the aliases. When the response contains only a subset of aliases, it includes a `NextToken` value. Use this value in a subsequent `ListAliases` request to get more aliases. When you receive a response with no NextToken (or an empty or null value), that means there are no more aliases to get.<br>Cross-account use: This operation can't be used across different Amazon Web Services accounts.<br>Related operations:<br>- [CreateAlias](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_CreateAlias.html)<br>- [DeleteAlias](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_DeleteAlias.html)<br>- [GetAlias](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_GetAlias.html)<br>- [UpdateAlias](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_UpdateAlias.html)
- HTTP: `POST /` with `X-Amz-Target: PaymentCryptographyControlPlane.ListAliases`
- CLI: `aws payment-cryptography list-aliases`
- boto3: `list_aliases` (client `payment-cryptography`)
- IAM actions: `payment-cryptography:ListAliases`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Aliases`
- Read-only

Request (`ListAliasesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyArn` | string | no | length 70..150; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:key/[0-9a-zA-Z]{16,64}$` | The `keyARN` for which you want to list all aliases. |
| `NextToken` | string | no | length 1..8192 | Use this parameter in a subsequent request after you receive a response with truncated results. Set it to the value of `NextToken` from the truncated response you just received. |
| `MaxResults` | integer | no | range 1..100 | Use this parameter to specify the maximum number of items to return. When this value is present, Amazon Web Services Payment Cryptography does not return more than the specified number of items, but it might return fewer.<br>This value is optional. If you include a value, it must be between 1 and 100, inclusive. If you do not include a value, it defaults to 50. |

Response (`ListAliasesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Aliases` | list<[Alias](shapes-1.md#alias)> |  | The list of aliases. Each alias describes the `KeyArn` contained within. |
| `NextToken` | string | length 1..8192 | The token for the next set of results, or an empty or null value if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListKeys`

- Lists the keys in the caller's Amazon Web Services account and Amazon Web Services Region. You can filter the list of keys.<br>This is a paginated operation, which means that each response might contain only a subset of all the keys. When the response contains only a subset of keys, it includes a `NextToken` value. Use this value in a subsequent `ListKeys` request to get more keys. When you receive a response with no NextToken (or an empty or null value), that means there are no more keys to get.<br>Cross-account use: This operation can't be used across different Amazon Web Services accounts.<br>Related operations:<br>- [CreateKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_CreateKey.html)<br>- [DeleteKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_DeleteKey.html)<br>- [GetKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_GetKey.html)
- HTTP: `POST /` with `X-Amz-Target: PaymentCryptographyControlPlane.ListKeys`
- CLI: `aws payment-cryptography list-keys`
- boto3: `list_keys` (client `payment-cryptography`)
- IAM actions: `payment-cryptography:ListKeys`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Keys`
- Read-only

Request (`ListKeysInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyState` | [KeyState](shapes-1.md#keystate) | no |  | The key state of the keys you want to list. |
| `NextToken` | string | no | length 1..8192 | Use this parameter in a subsequent request after you receive a response with truncated results. Set it to the value of `NextToken` from the truncated response you just received. |
| `MaxResults` | integer | no | range 1..100 | Use this parameter to specify the maximum number of items to return. When this value is present, Amazon Web Services Payment Cryptography does not return more than the specified number of items, but it might return fewer.<br>This value is optional. If you include a value, it must be between 1 and 100, inclusive. If you do not include a value, it defaults to 50. |

Response (`ListKeysOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Keys` | list<[KeySummary](shapes-1.md#keysummary)> |  | The list of keys created within the caller's Amazon Web Services account and Amazon Web Services Region. |
| `NextToken` | string | length 1..8192 | The token for the next set of results, or an empty or null value if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists the tags for an Amazon Web Services resource.<br>This is a paginated operation, which means that each response might contain only a subset of all the tags. When the response contains only a subset of tags, it includes a `NextToken` value. Use this value in a subsequent `ListTagsForResource` request to get more tags. When you receive a response with no NextToken (or an empty or null value), that means there are no more tags to get.<br>Cross-account use: This operation supports cross-account use when the key has a resource-based policy that grants access. For more information, see [Resource-based policies](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/security_iam_resource-based-policies.html).<br>Related operations:<br>- [TagResource](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_TagResource.html)<br>- [UntagResource](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_UntagResource.html)
- HTTP: `POST /` with `X-Amz-Target: PaymentCryptographyControlPlane.ListTagsForResource`
- CLI: `aws payment-cryptography list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `payment-cryptography`)
- IAM actions: `payment-cryptography:ListTagsForResource`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Tags`
- Read-only

Request (`ListTagsForResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 70..150; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:key/[0-9a-zA-Z]{16,64}$` | The `KeyARN` of the key whose tags you are getting. |
| `NextToken` | string | no | length 1..8192 | Use this parameter in a subsequent request after you receive a response with truncated results. Set it to the value of `NextToken` from the truncated response you just received. |
| `MaxResults` | integer | no | range 1..100 | Use this parameter to specify the maximum number of items to return. When this value is present, Amazon Web Services Payment Cryptography does not return more than the specified number of items, but it might return fewer.<br>This value is optional. If you include a value, it must be between 1 and 100, inclusive. If you do not include a value, it defaults to 50. |

Response (`ListTagsForResourceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..200 | The list of tags associated with a `ResourceArn`. Each tag will list the key-value pair contained within that tag. |
| `NextToken` | string | length 1..8192 | The token for the next set of results, or an empty or null value if there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutResourcePolicy`

- Attaches or replaces a resource-based policy on an Amazon Web Services Payment Cryptography key. A resource-based policy can grant cross-account access to your key.<br>If the policy would grant public access, the request fails with a `PublicPolicyException`.<br>To remove a resource-based policy from a key, use [DeleteResourcePolicy](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_DeleteResourcePolicy.html).<br>Cross-account use: This operation can't be used across different Amazon Web Services accounts.<br>Related operations:<br>- [GetResourcePolicy](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_GetResourcePolicy.html)<br>- [DeleteResourcePolicy](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_DeleteResourcePolicy.html)
- HTTP: `POST /` with `X-Amz-Target: PaymentCryptographyControlPlane.PutResourcePolicy`
- CLI: `aws payment-cryptography put-resource-policy`
- boto3: `put_resource_policy` (client `payment-cryptography`)
- IAM actions: `payment-cryptography:PutResourcePolicy`
- Idempotent

Request (`PutResourcePolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 70..150; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:key/[0-9a-zA-Z]{16,64}$` | The `KeyARN` of the key to attach the resource-based policy to. |
| `Policy` | string | yes | length 1..20480; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The resource-based policy to attach to the key, in JSON format. |

Response (`PutResourcePolicyOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceArn` | string | length 70..150; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:key/[0-9a-zA-Z]{16,64}$` | The `KeyARN` of the key that the resource-based policy was attached to. |
| `Policy` | string | length 1..20480; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The resource-based policy that was attached to the key. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`PublicPolicyException`](shapes-1.md#publicpolicyexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `RemoveKeyReplicationRegions`

- Removes Replication Regions from an existing Amazon Web Services Payment Cryptography key, disabling the key's availability for cryptographic operations in the specified Amazon Web Services Regions.<br>When you remove Replication Regions, the key material is securely deleted from those regions and can no longer be used for cryptographic operations there. This operation is irreversible for the specified Amazon Web Services Regions. For more information, see [Multi-Region key replication](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/keys-multi-region-replication.html).<br>Important:<br>Ensure that no active cryptographic operations or applications depend on the key in the regions you're removing before performing this operation.<br>Cross-account use: This operation supports cross-account use when the key has a resource-based policy that grants access. For more information, see [Resource-based policies](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/security_iam_resource-based-policies.html).<br>Related operations:<br>- [AddKeyReplicationRegions](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_AddKeyReplicationRegions.html)<br>- [DisableDefaultKeyReplicationRegions](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_DisableDefaultKeyReplicationRegions.html)
- HTTP: `POST /` with `X-Amz-Target: PaymentCryptographyControlPlane.RemoveKeyReplicationRegions`
- CLI: `aws payment-cryptography remove-key-replication-regions`
- boto3: `remove_key_replication_regions` (client `payment-cryptography`)
- IAM actions: `payment-cryptography:RemoveKeyReplicationRegions`

Request (`RemoveKeyReplicationRegionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyIdentifier` | string | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The key identifier (ARN or alias) of the key from which to remove replication regions.<br>This key must exist and have replication enabled in the specified regions. |
| `ReplicationRegions` | list<string> | yes |  | The list of Amazon Web Services Regions to remove from the key's replication configuration.<br>The key will no longer be available for cryptographic operations in these regions after removal. Ensure no active operations depend on the key in these regions before removal. |

Response (`RemoveKeyReplicationRegionsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Key` | [Key](shapes-1.md#key) |  | The updated key metadata after removing the replication regions.<br>This reflects the current state of the key and its updated replication configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `RestoreKey`

- Cancels a scheduled key deletion during the waiting period. Use this operation to restore a `Key` that is scheduled for deletion.<br>During the waiting period, the `KeyState` is `DELETE_PENDING` and `deletePendingTimestamp` contains the date and time after which the `Key` will be deleted. After `Key` is restored, the `KeyState` is `CREATE_COMPLETE`, and the value for `deletePendingTimestamp` is removed.<br>Cross-account use: This operation supports cross-account use when the key has a resource-based policy that grants access. For more information, see [Resource-based policies](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/security_iam_resource-based-policies.html).<br>Related operations:<br>- [DeleteKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_DeleteKey.html)<br>- [StartKeyUsage](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_StartKeyUsage.html)<br>- [StopKeyUsage](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_StopKeyUsage.html)
- HTTP: `POST /` with `X-Amz-Target: PaymentCryptographyControlPlane.RestoreKey`
- CLI: `aws payment-cryptography restore-key`
- boto3: `restore_key` (client `payment-cryptography`)
- IAM actions: `payment-cryptography:RestoreKey`

Request (`RestoreKeyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyIdentifier` | string | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `KeyARN` of the key to be restored within Amazon Web Services Payment Cryptography. |

Response (`RestoreKeyOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Key` | [Key](shapes-1.md#key) |  | The key material of the restored key. The `KeyState` will change to `CREATE_COMPLETE` and value for `DeletePendingTimestamp` gets removed. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartKeyUsage`

- Enables an Amazon Web Services Payment Cryptography key, which makes it active for cryptographic operations within Amazon Web Services Payment Cryptography<br>Cross-account use: This operation supports cross-account use when the key has a resource-based policy that grants access. For more information, see [Resource-based policies](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/security_iam_resource-based-policies.html).<br>Related operations:<br>- [StopKeyUsage](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_StopKeyUsage.html)
- HTTP: `POST /` with `X-Amz-Target: PaymentCryptographyControlPlane.StartKeyUsage`
- CLI: `aws payment-cryptography start-key-usage`
- boto3: `start_key_usage` (client `payment-cryptography`)
- IAM actions: `payment-cryptography:StartKeyUsage`

Request (`StartKeyUsageInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyIdentifier` | string | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `KeyArn` of the key. |

Response (`StartKeyUsageOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Key` | [Key](shapes-1.md#key) |  | The `KeyARN` of the Amazon Web Services Payment Cryptography key activated for use. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StopKeyUsage`

- Disables an Amazon Web Services Payment Cryptography key, which makes it inactive within Amazon Web Services Payment Cryptography.<br>You can use this operation instead of [DeleteKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_DeleteKey.html) to deactivate a key. You can enable the key in the future by calling [StartKeyUsage](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_StartKeyUsage.html).<br>Cross-account use: This operation supports cross-account use when the key has a resource-based policy that grants access. For more information, see [Resource-based policies](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/security_iam_resource-based-policies.html).<br>Related operations:<br>- [DeleteKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_DeleteKey.html)<br>- [StartKeyUsage](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_StartKeyUsage.html)
- HTTP: `POST /` with `X-Amz-Target: PaymentCryptographyControlPlane.StopKeyUsage`
- CLI: `aws payment-cryptography stop-key-usage`
- boto3: `stop_key_usage` (client `payment-cryptography`)
- IAM actions: `payment-cryptography:StopKeyUsage`

Request (`StopKeyUsageInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyIdentifier` | string | yes | length 7..322; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:(key/[0-9a-zA-Z]{16,64}\|alias/[a-zA-Z0-9/_-]+)$\|^alias/[a-zA-Z0-9/_-]+$` | The `KeyArn` of the key. |

Response (`StopKeyUsageOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Key` | [Key](shapes-1.md#key) |  | The `KeyARN` of the key. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Adds or edits tags on an Amazon Web Services Payment Cryptography key.<br>Note:<br>Tagging or untagging an Amazon Web Services Payment Cryptography key can allow or deny permission to the key.<br>Each tag consists of a tag key and a tag value, both of which are case-sensitive strings. The tag value can be an empty (null) string. To add a tag, specify a new tag key and a tag value. To edit a tag, specify an existing tag key and a new tag value. You can also add tags to an Amazon Web Services Payment Cryptography key when you create it with [CreateKey](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_CreateKey.html).<br>Cross-account use: This operation supports cross-account use when the key has a resource-based policy that grants access. For more information, see [Resource-based policies](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/security_iam_resource-based-policies.html).<br>Related operations:<br>- [ListTagsForResource](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_ListTagsForResource.html)<br>- [UntagResource](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_UntagResource.html)
- HTTP: `POST /` with `X-Amz-Target: PaymentCryptographyControlPlane.TagResource`
- CLI: `aws payment-cryptography tag-resource`
- boto3: `tag_resource` (client `payment-cryptography`)
- IAM actions: `payment-cryptography:TagResource`

Request (`TagResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 70..150; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:key/[0-9a-zA-Z]{16,64}$` | The `KeyARN` of the key whose tags are being updated. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..200 | One or more tags. Each tag consists of a tag key and a tag value. The tag value can be an empty (null) string. You can't have more than one tag on an Amazon Web Services Payment Cryptography key with the same tag key. If you specify an existing tag key with a different tag value, Amazon Web Services Payment Cryptography replaces the current tag value with the new one.<br>Important:<br>Don't include personal, confidential or sensitive information in this field. This field may be displayed in plaintext in CloudTrail logs and other output.<br>To use this parameter, you must have [TagResource](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_TagResource.html) permission in an IAM policy.<br>Important:<br>Don't include personal, confidential or sensitive information in this field. This field may be displayed in plaintext in CloudTrail logs and other output. |

Response (`TagResourceOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Deletes a tag from an Amazon Web Services Payment Cryptography key.<br>Note:<br>Tagging or untagging an Amazon Web Services Payment Cryptography key can allow or deny permission to the key.<br>Cross-account use: This operation supports cross-account use when the key has a resource-based policy that grants access. For more information, see [Resource-based policies](https://docs.aws.amazon.com/payment-cryptography/latest/userguide/security_iam_resource-based-policies.html).<br>Related operations:<br>- [ListTagsForResource](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_ListTagsForResource.html)<br>- [TagResource](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_TagResource.html)
- HTTP: `POST /` with `X-Amz-Target: PaymentCryptographyControlPlane.UntagResource`
- CLI: `aws payment-cryptography untag-resource`
- boto3: `untag_resource` (client `payment-cryptography`)
- IAM actions: `payment-cryptography:UntagResource`

Request (`UntagResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 70..150; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:key/[0-9a-zA-Z]{16,64}$` | The `KeyARN` of the key whose tags are being removed. |
| `TagKeys` | list<string> | yes | length 0..200 | One or more tag keys. Don't include the tag values.<br>If the Amazon Web Services Payment Cryptography key doesn't have the specified tag key, Amazon Web Services Payment Cryptography doesn't throw an exception or return a response. To confirm that the operation succeeded, use the [ListTagsForResource](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_ListTagsForResource.html) operation. |

Response (`UntagResourceOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateAlias`

- Associates an existing Amazon Web Services Payment Cryptography alias with a different key. Each alias is associated with only one Amazon Web Services Payment Cryptography key at a time, although a key can have multiple aliases. The alias and the Amazon Web Services Payment Cryptography key must be in the same Amazon Web Services account and Amazon Web Services Region<br>Cross-account use: This operation can't be used across different Amazon Web Services accounts.<br>Related operations:<br>- [CreateAlias](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_CreateAlias.html)<br>- [DeleteAlias](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_DeleteAlias.html)<br>- [GetAlias](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_GetAlias.html)<br>- [ListAliases](https://docs.aws.amazon.com/payment-cryptography/latest/APIReference/API_ListAliases.html)
- HTTP: `POST /` with `X-Amz-Target: PaymentCryptographyControlPlane.UpdateAlias`
- CLI: `aws payment-cryptography update-alias`
- boto3: `update_alias` (client `payment-cryptography`)
- IAM actions: `payment-cryptography:UpdateAlias`

Request (`UpdateAliasInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AliasName` | string | yes | length 7..256; pattern `^alias/[a-zA-Z0-9/_-]+$` | The alias whose associated key is changing. |
| `KeyArn` | string | no | length 70..150; pattern `^arn:aws:payment-cryptography:[a-z]{2}-[a-z]{1,16}-[0-9]+:[0-9]{12}:key/[0-9a-zA-Z]{16,64}$` | The `KeyARN` for the key that you are updating or removing from the alias. |

Response (`UpdateAliasOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Alias` | [Alias](shapes-1.md#alias) |  | The alias name. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceUnavailableException`](shapes-1.md#serviceunavailableexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/payment-cryptography/service/2021-09-14/payment-cryptography-2021-09-14.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_payment-cryptography.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/payment-cryptography/2021-09-14/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/payment-cryptography/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
