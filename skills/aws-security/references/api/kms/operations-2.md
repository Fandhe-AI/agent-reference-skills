---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/kms/service/2014-11-01/kms-2014-11-01.json
---

# AWS Key Management Service operations (kms) (part 2/2)

## Signature / Usage

Operations of `kms` (sdkId `KMS`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ImportKeyMaterial`

- Imports or reimports key material into an existing KMS key that was created without key material. You can also use this operation to set or update the expiration model and expiration date of the imported key material.<br>By default, KMS creates KMS keys with key material that it generates. You can also generate and import your own key material. For more information about importing key material, see [Importing key material](https://docs.aws.amazon.com/kms/latest/developerguide/importing-keys.html).<br>For asymmetric and HMAC keys, you cannot change the key material after the initial import. You can import multiple key materials into symmetric encryption keys and rotate the key material on demand using `RotateKeyOnDemand`.<br>You can import new key materials into multi-Region symmetric encryption keys. To do so, you must import the new key material into the primary Region key. Then you can import the same key materials into the replica Region keys. You cannot directly import new key material into the replica Region keys.<br>To import new key material for a multi-Region symmetric key, you’ll need to complete the following:<br>- Call `ImportKeyMaterial` on the primary Region key with the `ImportType`set to `NEW_KEY_MATERIAL`.<br>- Call `ImportKeyMaterial` on the replica Region key with the `ImportType` set to `EXISTING_KEY_MATERIAL` using the same key material imported to the primary Region key. You must do this for every replica Region key before you can perform the RotateKeyOnDemand operation on the primary Region key.<br>After you import key material, you can [reimport the same key material](https://docs.aws.amazon.com/kms/latest/developerguide/importing-keys-import-key-material.html#reimport-key-material) into that KMS key or, if the key supports on-demand rotation, import new key material. You can use the `ImportType` parameter to indicate whether you are importing new key material or re-importing previously imported key material. You might reimport key material to replace key material that expired or key material that you deleted. You might also reimport key material to change the expiration model or expiration date of the key material.<br>Each time you import key material into KMS, you can determine whether (`ExpirationModel`) and when (`ValidTo`) the key material expires. To change the expiration of your key material, you must import it again, either by calling `ImportKeyMaterial` or using the [import features](https://docs.aws.amazon.com/kms/latest/developerguide/importing-keys-import-key-material.html#importing-keys-import-key-material-console) of the KMS console.<br>Before you call `ImportKeyMaterial`, complete these steps:<br>- Create or identify a KMS key with `EXTERNAL` origin, which indicates that the KMS key is designed for imported key material.<br>To create a new KMS key for imported key material, call the CreateKey operation with an `Origin` value of `EXTERNAL`. You can create a symmetric encryption KMS key, HMAC KMS key, asymmetric encryption KMS key, asymmetric key agreement key, or asymmetric signing KMS key. You can also import key material into a [multi-Region key](https://docs.aws.amazon.com/kms/latest/developerguide/multi-region-keys-overview.html) of any supported type. However, you can't import key material into a KMS key in a [custom key store](https://docs.aws.amazon.com/kms/latest/developerguide/key-store-overview.html).<br>- Call the GetParametersForImport operation to get a public key and import token set for importing key material.<br>- Use the public key in the GetParametersForImport response to encrypt your key material.<br>Then, in an `ImportKeyMaterial` request, you submit your encrypted key material and import token. When calling this operation, you must specify the following values:<br>- The key ID or key ARN of the KMS key to associate with the imported key material. Its `Origin` must be `EXTERNAL` and its `KeyState` must be `PendingImport` or `Enabled`. You cannot perform this operation on a KMS key in a [custom key store](https://docs.aws.amazon.com/kms/latest/developerguide/key-store-overview.html), or on a KMS key in a different Amazon Web Services account. To get the `Origin` and `KeyState` of a KMS key, call DescribeKey.<br>- The encrypted key material.<br>- The import token that GetParametersForImport returned. You must use a public key and token from the same `GetParametersForImport` response.<br>- Whether the key material expires (`ExpirationModel`) and, if so, when (`ValidTo`). For help with this choice, see [Setting an expiration time](https://docs.aws.amazon.com/kms/latest/developerguide/importing-keys-import-key-material.html#importing-keys-expiration) in the Key Management Service Developer Guide.<br>If you set an expiration date, KMS deletes the key material from the KMS key on the specified date, making the KMS key unusable. To use the KMS key in cryptographic operations again, you must reimport the same key material. However, you can delete and reimport the key material at any time, including before the key material expires. Each time you reimport, you can eliminate or reset the expiration time.<br>When this operation is successful, the state of the KMS key changes to `Enabled`, and you can use the KMS key in cryptographic operations. For symmetric encryption keys, you will need to import all of the key materials associated with the KMS key to change its state to `Enabled`. Use the `ListKeyRotations` operation to list the ID and import state of each key material associated with a KMS key.<br>If this operation fails, use the exception to help determine the problem. If the error is related to the key material, the import token, or wrapping key, use GetParametersForImport to get a new public key and import token for the KMS key and repeat the import procedure. For help, see [Create a KMS key with imported key material](https://docs.aws.amazon.com/kms/latest/developerguide/importing-keys-conceptual.html) in the Key Management Service Developer Guide.<br>The KMS key that you use for this operation must be in a compatible key state. For details, see [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide.<br>Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web Services account.<br>Required permissions: [kms:ImportKeyMaterial](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (key policy)<br>Related operations:<br>- DeleteImportedKeyMaterial<br>- GetParametersForImport<br>- ListKeyRotations<br>- RotateKeyOnDemand<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.ImportKeyMaterial`
- CLI: `aws kms import-key-material`
- boto3: `import_key_material` (client `kms`)
- IAM actions: `kms:ImportKeyMaterial`

Request (`ImportKeyMaterialRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes | length 1..2048 | The identifier of the KMS key that will be associated with the imported key material. This must be the same KMS key specified in the `KeyID` parameter of the corresponding GetParametersForImport request. The `Origin` of the KMS key must be `EXTERNAL` and its `KeyState` must be `PendingImport`.<br>The KMS key can be a symmetric encryption KMS key, HMAC KMS key, asymmetric encryption KMS key, or asymmetric signing KMS key, including a [multi-Region key](https://docs.aws.amazon.com/kms/latest/developerguide/multi-region-keys-overview.html) of any supported type. You cannot perform this operation on a KMS key in a custom key store, or on a KMS key in a different Amazon Web Services account.<br>Specify the key ID or key ARN of the KMS key.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. |
| `ImportToken` | blob | yes | length 1..6144 | The import token that you received in the response to a previous GetParametersForImport request. It must be from the same response that contained the public key that you used to encrypt the key material. |
| `EncryptedKeyMaterial` | blob | yes | length 1..6144 | The encrypted key material to import. The key material must be encrypted under the public wrapping key that GetParametersForImport returned, using the wrapping algorithm that you specified in the same `GetParametersForImport` request. |
| `ValidTo` | timestamp | no |  | The date and time when the imported key material expires. This parameter is required when the value of the `ExpirationModel` parameter is `KEY_MATERIAL_EXPIRES`. Otherwise it is not valid.<br>The value of this parameter must be a future date and time. The maximum value is 365 days from the request date.<br>When the key material expires, KMS deletes the key material from the KMS key. Without its key material, the KMS key is unusable. To use the KMS key in cryptographic operations, you must reimport the same key material.<br>You cannot change the `ExpirationModel` or `ValidTo` values for the current import after the request completes. To change either value, you must delete (DeleteImportedKeyMaterial) and reimport the key material. |
| `ExpirationModel` | [ExpirationModelType](shapes-1.md#expirationmodeltype) | no |  | Specifies whether the key material expires. The default is `KEY_MATERIAL_EXPIRES`. For help with this choice, see [Setting an expiration time](https://docs.aws.amazon.com/kms/latest/developerguide/importing-keys-import-key-material.html#importing-keys-expiration) in the Key Management Service Developer Guide.<br>When the value of `ExpirationModel` is `KEY_MATERIAL_EXPIRES`, you must specify a value for the `ValidTo` parameter. When value is `KEY_MATERIAL_DOES_NOT_EXPIRE`, you must omit the `ValidTo` parameter.<br>You cannot change the `ExpirationModel` or `ValidTo` values for the current import after the request completes. To change either value, you must reimport the key material. |
| `ImportType` | [ImportType](shapes-1.md#importtype) | no |  | Indicates whether the key material being imported is previously associated with this KMS key or not. This parameter is optional and only usable with symmetric encryption keys. If no key material has ever been imported into the KMS key, and this parameter is omitted, the parameter defaults to `NEW_KEY_MATERIAL`. After the first key material is imported, if this parameter is omitted then the parameter defaults to `EXISTING_KEY_MATERIAL`.<br>For multi-Region keys, you must first import new key material into the primary Region key. You should use the `NEW_KEY_MATERIAL` import type when importing key material into the primary Region key. Then, you can import the same key material into the replica Region key. The import type for the replica Region key should be `EXISTING_KEY_MATERIAL`. |
| `KeyMaterialDescription` | string | no | length 0..256; pattern `^[a-zA-Z0-9:/_\s.-]+$` | Description for the key material being imported. This parameter is optional and only usable with symmetric encryption keys. If you do not specify a key material description, KMS retains the value you specified when you last imported the same key material into this KMS key. |
| `KeyMaterialId` | string | no | length 64..64; pattern `^[a-f0-9]+$` | Identifies the key material being imported. This parameter is optional and only usable with symmetric encryption keys. You cannot specify a key material ID with `ImportType` set to `NEW_KEY_MATERIAL`. Whenever you import key material into a symmetric encryption key, KMS assigns a unique identifier to the key material based on the KMS key ID and the imported key material. When you re-import key material with a specified key material ID, KMS:<br>- Computes the identifier for the key material<br>- Matches the computed identifier against the specified key material ID<br>- Verifies that the key material ID is already associated with the KMS key<br>To get the list of key material IDs associated with a KMS key, use ListKeyRotations. |

Response (`ImportKeyMaterialResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `KeyId` | string | length 1..2048 | The Amazon Resource Name ([key ARN](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-ARN)) of the KMS key into which key material was imported. |
| `KeyMaterialId` | string | length 64..64; pattern `^[a-f0-9]+$` | Identifies the imported key material. |

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`ExpiredImportTokenException`](shapes-1.md#expiredimporttokenexception), [`IncorrectKeyMaterialException`](shapes-1.md#incorrectkeymaterialexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidCiphertextException`](shapes-1.md#invalidciphertextexception), [`InvalidImportTokenException`](shapes-1.md#invalidimporttokenexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

Example from the model (`smithy.api#examples` of `ImportKeyMaterial`, lines 4841-4854 of the model file, verbatim): To import key material into a KMS key

```json
          {
            "title": "To import key material into a KMS key",
            "documentation": "The following example imports key material into the specified KMS key.",
            "input": {
              "KeyId": "1234abcd-12ab-34cd-56ef-1234567890ab",
              "ImportToken": "<binary data>",
              "EncryptedKeyMaterial": "<binary data>",
              "ExpirationModel": "KEY_MATERIAL_DOES_NOT_EXPIRE"
            },
            "output": {
              "KeyId": "arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab",
              "KeyMaterialId": "0b7fd7ddbac6eef27907413567cad8c810e2883dc8a7534067a82ee1142fc1e6"
            }
          }
```

### `ListAliases`

- Gets a list of aliases in the caller's Amazon Web Services account and region. For more information about aliases, see CreateAlias.<br>By default, the `ListAliases` operation returns all aliases in the account and region. To get only the aliases associated with a particular KMS key, use the `KeyId` parameter.<br>The `ListAliases` response can include aliases that you created and associated with your customer managed keys, and aliases that Amazon Web Services created and associated with Amazon Web Services managed keys in your account. You can recognize Amazon Web Services aliases because their names have the format `aws/<service-name>`, such as `aws/dynamodb`.<br>The response might also include aliases that have no `TargetKeyId` field. These are predefined aliases that Amazon Web Services has created but has not yet associated with a KMS key. Aliases that Amazon Web Services creates in your account, including predefined aliases, do not count against your [KMS aliases quota](https://docs.aws.amazon.com/kms/latest/developerguide/resource-limits.html#aliases-per-key).<br>Cross-account use: No. `ListAliases` does not return aliases in other Amazon Web Services accounts.<br>Required permissions: [kms:ListAliases](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (IAM policy)<br>For details, see [Controlling access to aliases](https://docs.aws.amazon.com/kms/latest/developerguide/alias-access.html) in the Key Management Service Developer Guide.<br>Related operations:<br>- CreateAlias<br>- DeleteAlias<br>- UpdateAlias<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.ListAliases`
- CLI: `aws kms list-aliases`
- boto3: `list_aliases` (client `kms`)
- IAM actions: `kms:ListAliases`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, items `Aliases`, pageSize `Limit`

Request (`ListAliasesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | no | length 1..2048 | Lists only aliases that are associated with the specified KMS key. Enter a KMS key in your Amazon Web Services account.<br>This parameter is optional. If you omit it, `ListAliases` returns all aliases in the account and Region.<br>Specify the key ID or key ARN of the KMS key.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. |
| `Limit` | integer | no | range 1..1000 | Use this parameter to specify the maximum number of items to return. When this value is present, KMS does not return more than the specified number of items, but it might return fewer.<br>This value is optional. If you include a value, it must be between 1 and 100, inclusive. If you do not include a value, it defaults to 50. |
| `Marker` | string | no | length 1..1024; pattern `^[\u0020-\u00FF]*$` | Use this parameter in a subsequent request after you receive a response with truncated results. Set it to the value of `NextMarker` from the truncated response you just received. |

Response (`ListAliasesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Aliases` | list<[AliasListEntry](shapes-1.md#aliaslistentry)> |  | A list of aliases. |
| `NextMarker` | string | length 1..1024; pattern `^[\u0020-\u00FF]*$` | When `Truncated` is true, this element is present and contains the value to use for the `Marker` parameter in a subsequent request. |
| `Truncated` | boolean | model default `false` | A flag that indicates whether there are more items in the list. When this value is true, the list in this response is truncated. To get more items, pass the value of the `NextMarker` element in this response to the `Marker` parameter in a subsequent request. |

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidMarkerException`](shapes-1.md#invalidmarkerexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`NotFoundException`](shapes-1.md#notfoundexception)

Example from the model (`smithy.api#examples` of `ListAliases`, lines 5955-6003 of the model file, verbatim): To list aliases

```json
          {
            "title": "To list aliases",
            "documentation": "The following example lists aliases.",
            "output": {
              "Aliases": [
                {
                  "AliasArn": "arn:aws:kms:us-east-2:111122223333:alias/aws/acm",
                  "AliasName": "alias/aws/acm",
                  "TargetKeyId": "da03f6f7-d279-427a-9cae-de48d07e5b66"
                },
                {
                  "AliasArn": "arn:aws:kms:us-east-2:111122223333:alias/aws/ebs",
                  "AliasName": "alias/aws/ebs",
                  "TargetKeyId": "25a217e7-7170-4b8c-8bf6-045ea5f70e5b"
                },
                {
                  "AliasArn": "arn:aws:kms:us-east-2:111122223333:alias/aws/rds",
                  "AliasName": "alias/aws/rds",
                  "TargetKeyId": "7ec3104e-c3f2-4b5c-bf42-bfc4772c6685"
                },
                {
                  "AliasArn": "arn:aws:kms:us-east-2:111122223333:alias/aws/redshift",
                  "AliasName": "alias/aws/redshift",
                  "TargetKeyId": "08f7a25a-69e2-4fb5-8f10-393db27326fa"
                },
                {
                  "AliasArn": "arn:aws:kms:us-east-2:111122223333:alias/aws/s3",
                  "AliasName": "alias/aws/s3",
                  "TargetKeyId": "d2b0f1a3-580d-4f79-b836-bc983be8cfa5"
                },
                {
                  "AliasArn": "arn:aws:kms:us-east-2:111122223333:alias/example1",
                  "AliasName": "alias/example1",
                  "TargetKeyId": "4da1e216-62d0-46c5-a7c0-5f3a3d2f8046"
                },
                {
                  "AliasArn": "arn:aws:kms:us-east-2:111122223333:alias/example2",
                  "AliasName": "alias/example2",
                  "TargetKeyId": "f32fef59-2cc2-445b-8573-2d73328acbee"
                },
                {
                  "AliasArn": "arn:aws:kms:us-east-2:111122223333:alias/example3",
                  "AliasName": "alias/example3",
                  "TargetKeyId": "1374ef38-d34e-4d5f-b2c9-4e0daee38855"
                }
              ],
              "Truncated": false
            }
          }
```

### `ListGrants`

- Gets a list of all grants for the specified KMS key.<br>You must specify the KMS key in all requests. You can filter the grant list by grant ID, grantee principal, or grantee service principal.<br>For detailed information about grants, including grant terminology, see [Grants in KMS](https://docs.aws.amazon.com/kms/latest/developerguide/grants.html) in the Key Management Service Developer Guide . For examples of creating grants in several programming languages, see [Use CreateGrant with an Amazon Web Services SDK or CLI](https://docs.aws.amazon.com/kms/latest/developerguide/example_kms_CreateGrant_section.html).<br>Note:<br>When a grant is created with the `GranteePrincipal` field, the `ListGrants` response usually contains the user or role designated as the grantee principal in the grant. However, if the grantee principal is an Amazon Web Services service, the `GranteePrincipal` field contains an Amazon Web Services [service principal](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html#principal-services), which might correspond to several different grantee principals, such as an IAM user, IAM role, or Amazon Web Services account.<br>When a grant is created with the `GranteeServicePrincipal` field, the `ListGrants` response always includes a `GranteeServicePrincipal` that indicates the grantee is actually an Amazon Web Services [service principal](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html#principal-services).<br>Cross-account use: Yes. To perform this operation on a KMS key in a different Amazon Web Services account, specify the key ARN in the value of the `KeyId` parameter.<br>Required permissions: [kms:ListGrants](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (key policy)<br>Related operations:<br>- CreateGrant<br>- ListRetirableGrants<br>- RetireGrant<br>- RevokeGrant<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.ListGrants`
- CLI: `aws kms list-grants`
- boto3: `list_grants` (client `kms`)
- IAM actions: `kms:ListGrants`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, items `Grants`, pageSize `Limit`

Request (`ListGrantsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Limit` | integer | no | range 1..1000 | Use this parameter to specify the maximum number of items to return. When this value is present, KMS does not return more than the specified number of items, but it might return fewer.<br>This value is optional. If you include a value, it must be between 1 and 100, inclusive. If you do not include a value, it defaults to 50. |
| `Marker` | string | no | length 1..1024; pattern `^[\u0020-\u00FF]*$` | Use this parameter in a subsequent request after you receive a response with truncated results. Set it to the value of `NextMarker` from the truncated response you just received. |
| `KeyId` | string | yes | length 1..2048 | Returns only grants for the specified KMS key. This parameter is required.<br>Specify the key ID or key ARN of the KMS key. To specify a KMS key in a different Amazon Web Services account, you must use the key ARN.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. |
| `GrantId` | string | no | length 1..128 | Returns only the grant with the specified grant ID. The grant ID uniquely identifies the grant. |
| `GranteePrincipal` | string | no | length 1..256; pattern `^[\w+=,.@:/-]+$` | Returns only grants where the specified principal is the grantee principal for the grant.<br>You can specify either `GranteePrincipal` or `GranteeServicePrincipal`, but not both. |
| `GranteeServicePrincipal` | string | no | length 1..128; pattern `^([A-Za-z0-9\-]+)\.([A-Za-z0-9\-]+)(\.[A-Za-z0-9\-]+)+$` | Returns only grants where the specified Amazon Web Services service principal is the grantee service principal for the grant. This filter is only usable by callers in a service principal.<br>You can specify either `GranteePrincipal` or `GranteeServicePrincipal`, but not both. |

Response (`ListGrantsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Grants` | list<[GrantListEntry](shapes-1.md#grantlistentry)> |  | A list of grants. |
| `NextMarker` | string | length 1..1024; pattern `^[\u0020-\u00FF]*$` | When `Truncated` is true, this element is present and contains the value to use for the `Marker` parameter in a subsequent request. |
| `Truncated` | boolean | model default `false` | A flag that indicates whether there are more items in the list. When this value is true, the list in this response is truncated. To get more items, pass the value of the `NextMarker` element in this response to the `Marker` parameter in a subsequent request. |

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidGrantIdException`](shapes-1.md#invalidgrantidexception), [`InvalidMarkerException`](shapes-1.md#invalidmarkerexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `ListKeyPolicies`

- Gets the names of the key policies that are attached to a KMS key. This operation is designed to get policy names that you can use in a GetKeyPolicy operation. The valid policy names are `default` and `AWS_RAM`.<br>For information about the `AWS_RAM` key policy, see [Sharing KMS keys with RAM](https://docs.aws.amazon.com/kms/latest/developerguide/key-sharing-ram.html) in the Key Management Service Developer Guide.<br>Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web Services account.<br>Required permissions: [kms:ListKeyPolicies](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (key policy)<br>Related operations:<br>- GetKeyPolicy<br>- [PutKeyPolicy](https://docs.aws.amazon.com/kms/latest/APIReference/API_PutKeyPolicy.html)<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.ListKeyPolicies`
- CLI: `aws kms list-key-policies`
- boto3: `list_key_policies` (client `kms`)
- IAM actions: `kms:ListKeyPolicies`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, items `PolicyNames`, pageSize `Limit`

Request (`ListKeyPoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes | length 1..2048 | Gets the names of key policies for the specified KMS key.<br>Specify the key ID or key ARN of the KMS key.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. |
| `Limit` | integer | no | range 1..1000 | Use this parameter to specify the maximum number of items to return. When this value is present, KMS does not return more than the specified number of items, but it might return fewer.<br>This value is optional. If you include a value, it must be between 1 and 1000, inclusive. If you do not include a value, it defaults to 100.<br>A KMS key can have at most two key policies, `default` and `AWS_RAM`. |
| `Marker` | string | no | length 1..1024; pattern `^[\u0020-\u00FF]*$` | Use this parameter in a subsequent request after you receive a response with truncated results. Set it to the value of `NextMarker` from the truncated response you just received. |

Response (`ListKeyPoliciesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PolicyNames` | list<string> |  | A list of key policy names. Valid values are:<br>default<br>The key policy that you manage.<br>AWS_RAM<br>The key policy that RAM manages for KMS keys that you share through RAM. |
| `NextMarker` | string | length 1..1024; pattern `^[\u0020-\u00FF]*$` | When `Truncated` is true, this element is present and contains the value to use for the `Marker` parameter in a subsequent request. |
| `Truncated` | boolean | model default `false` | A flag that indicates whether there are more items in the list. When this value is true, the list in this response is truncated. To get more items, pass the value of the `NextMarker` element in this response to the `Marker` parameter in a subsequent request. |

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`NotFoundException`](shapes-1.md#notfoundexception)

Example from the model (`smithy.api#examples` of `ListKeyPolicies`, lines 6204-6216 of the model file, verbatim): To list key policies for a KMS key

```json
          {
            "title": "To list key policies for a KMS key",
            "documentation": "The following example lists key policies for the specified KMS key.",
            "input": {
              "KeyId": "1234abcd-12ab-34cd-56ef-1234567890ab"
            },
            "output": {
              "PolicyNames": [
                "default"
              ],
              "Truncated": false
            }
          },
```

Example from the model (`smithy.api#examples` of `ListKeyPolicies`, lines 6217-6230 of the model file, verbatim): To list key policies for a KMS key that has an AWS_RAM key policy

```json
          {
            "title": "To list key policies for a KMS key that has an AWS_RAM key policy",
            "documentation": "The following example lists key policies for a KMS key that has an AWS_RAM key policy. AWS Resource Access Manager (AWS RAM) manages the AWS_RAM key policy for KMS keys that you share through AWS RAM.",
            "input": {
              "KeyId": "1234abcd-12ab-34cd-56ef-1234567890ab"
            },
            "output": {
              "PolicyNames": [
                "AWS_RAM",
                "default"
              ],
              "Truncated": false
            }
          }
```

### `ListKeyRotations`

- Returns information about the key materials associated with the specified KMS key. You can use the optional `IncludeKeyMaterial` parameter to control which key materials are included in the response.<br>You must specify the KMS key in all requests. You can refine the key rotations list by limiting the number of rotations returned.<br>For detailed information about automatic and on-demand key rotations, see [Rotate KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/rotate-keys.html) in the Key Management Service Developer Guide.<br>Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web Services account.<br>Required permissions: [kms:ListKeyRotations](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (key policy)<br>Related operations:<br>- EnableKeyRotation<br>- DeleteImportedKeyMaterial<br>- DisableKeyRotation<br>- GetKeyRotationStatus<br>- ImportKeyMaterial<br>- RotateKeyOnDemand<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.ListKeyRotations`
- CLI: `aws kms list-key-rotations`
- boto3: `list_key_rotations` (client `kms`)
- IAM actions: `kms:ListKeyRotations`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, items `Rotations`, pageSize `Limit`

Request (`ListKeyRotationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes | length 1..2048 | Gets the key rotations for the specified KMS key.<br>Specify the key ID or key ARN of the KMS key.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. |
| `IncludeKeyMaterial` | [IncludeKeyMaterial](shapes-1.md#includekeymaterial) | no |  | Use this optional parameter to control which key materials associated with this key are listed in the response. The default value of this parameter is `ROTATIONS_ONLY`. If you omit this parameter, KMS returns information on the key materials created by automatic or on-demand key rotation. When you specify a value of `ALL_KEY_MATERIAL`, KMS adds the first key material and any imported key material pending rotation to the response. This parameter can only be used with KMS keys that support automatic or on-demand key rotation. |
| `Limit` | integer | no | range 1..1000 | Use this parameter to specify the maximum number of items to return. When this value is present, KMS does not return more than the specified number of items, but it might return fewer.<br>This value is optional. If you include a value, it must be between 1 and 1000, inclusive. If you do not include a value, it defaults to 100. |
| `Marker` | string | no | length 1..1024; pattern `^[\u0020-\u00FF]*$` | Use this parameter in a subsequent request after you receive a response with truncated results. Set it to the value of `NextMarker` from the truncated response you just received. |

Response (`ListKeyRotationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Rotations` | list<[RotationsListEntry](shapes-1.md#rotationslistentry)> |  | A list of completed key material rotations. When the optional input parameter `IncludeKeyMaterial` is specified with a value of `ALL_KEY_MATERIAL`, this list includes the first key material and any imported key material pending rotation. |
| `NextMarker` | string | length 1..1024; pattern `^[\u0020-\u00FF]*$` | When `Truncated` is true, this element is present and contains the value to use for the `Marker` parameter in a subsequent request. |
| `Truncated` | boolean | model default `false` | A flag that indicates whether there are more items in the list. When this value is true, the list in this response is truncated. To get more items, pass the value of the `NextMarker` element in this response to the `Marker` parameter in a subsequent request. |

Errors: [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidMarkerException`](shapes-1.md#invalidmarkerexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `ListKeys`

- Gets a list of all KMS keys in the caller's Amazon Web Services account and Region.<br>You can also use `ListKeys` to list KMS keys in the Region that other Amazon Web Services accounts shared with the caller's Amazon Web Services account through Resource Access Manager (RAM). To list them, use the `ResourceOwners` parameter. If you omit `ResourceOwners`, `ListKeys` lists only the KMS keys in the caller's Amazon Web Services account.<br>When `ResourceOwners` includes `OTHER_ACCOUNTS_VIA_RAM`, `ListKeys` returns the KMS keys that other Amazon Web Services accounts currently share with the caller's Amazon Web Services account through RAM. For information about how and when a resource that another account shares becomes available to your Amazon Web Services account, see [Access Amazon Web Services resources shared with you](https://docs.aws.amazon.com/ram/latest/userguide/working-with-shared.html) in the RAM User Guide.<br>Cross-account use: No. This operation doesn't take a KMS key parameter, so you can't use it to list the KMS keys of a specific Amazon Web Services account. The only KMS keys in other Amazon Web Services accounts that `ListKeys` returns are the ones that other accounts shared with the caller's Amazon Web Services account through RAM. To list them, set the `ResourceOwners` parameter to include `OTHER_ACCOUNTS_VIA_RAM`.<br>Required permissions: [kms:ListKeys](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (IAM policy)<br>The same `kms:ListKeys` permission lets you list the KMS keys that other accounts shared with you through RAM. KMS doesn't evaluate the key policies of shared KMS keys when it lists them. To use a shared KMS key, you need permission for each operation on that KMS key.<br>Related operations:<br>- CreateKey<br>- DescribeKey<br>- ListAliases<br>- ListResourceTags<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).<br>KMS keys that other Amazon Web Services accounts share with you can take some time to appear in or disappear from `ListKeys` results after changes to resource shares, such as accepting an invitation or deleting a resource share.
- HTTP: `POST /` with `X-Amz-Target: TrentService.ListKeys`
- CLI: `aws kms list-keys`
- boto3: `list_keys` (client `kms`)
- IAM actions: `kms:ListKeys`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, items `Keys`, pageSize `Limit`

Request (`ListKeysRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Limit` | integer | no | range 1..1000 | Use this parameter to specify the maximum number of items to return. When this value is present, KMS does not return more than the specified number of items, but it might return fewer.<br>This value is optional. If you include a value, it must be between 1 and 1000, inclusive. If you do not include a value, it defaults to 100. |
| `Marker` | string | no | length 1..1024; pattern `^[\u0020-\u00FF]*$` | Use this parameter in a subsequent request after you receive a response with truncated results. Set it to the value of `NextMarker` from the truncated response you just received. |
| `ResourceOwners` | list<[ResourceOwnerType](shapes-1.md#resourceownertype)> | no | length 1..2 | Specifies whose KMS keys to list. Use this parameter to list KMS keys that other Amazon Web Services accounts shared with your Amazon Web Services account through Resource Access Manager (RAM).<br>Specify one or two values. Valid values are:<br>SELF<br>Lists the KMS keys in your Amazon Web Services account and Region.<br>OTHER_ACCOUNTS_VIA_RAM<br>Lists the KMS keys in the Region that other Amazon Web Services accounts currently share with your Amazon Web Services account through RAM. This list doesn't include KMS keys that your Amazon Web Services account owns. For each of these KMS keys, the key ARN in the response contains the account ID of the Amazon Web Services account that owns the KMS key.<br>If you omit this parameter, `ListKeys` lists only the KMS keys in your Amazon Web Services account. If you specify both values, in either order, `ListKeys` returns the KMS keys in your Amazon Web Services account first, and then the KMS keys that other Amazon Web Services accounts shared with you. A single response doesn't contain both kinds of KMS keys.<br>When `ResourceOwners` includes `OTHER_ACCOUNTS_VIA_RAM`, a response can contain fewer KMS keys than the `Limit` value, or none, even when `Truncated` is true. To get all of the KMS keys, continue calling `ListKeys` with the `NextMarker` value from each response until `Truncated` is false. Use a `NextMarker` value only in a request that has the same `ResourceOwners` value as the request that returned it. Otherwise, the request can fail with an `InvalidMarkerException`.<br>KMS keys that other Amazon Web Services accounts share with you can take some time to appear in or disappear from the results after changes to resource shares. |

Response (`ListKeysResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Keys` | list<[KeyListEntry](shapes-1.md#keylistentry)> |  | A list of KMS keys. For a KMS key that another Amazon Web Services account shared with you through RAM, the key ARN contains the account ID of the Amazon Web Services account that owns the KMS key. |
| `NextMarker` | string | length 1..1024; pattern `^[\u0020-\u00FF]*$` | When `Truncated` is true, this element is present and contains the value to use for the `Marker` parameter in a subsequent request. |
| `Truncated` | boolean | model default `false` | A flag that indicates whether there are more items in the list. When this value is true, the list in this response is truncated. To get more items, pass the value of the `NextMarker` element in this response to the `Marker` parameter in a subsequent request. |

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`InvalidMarkerException`](shapes-1.md#invalidmarkerexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception)

Example from the model (`smithy.api#examples` of `ListKeys`, lines 6414-6450 of the model file, verbatim): To list KMS keys

```json
          {
            "title": "To list KMS keys",
            "documentation": "The following example lists KMS keys.",
            "output": {
              "Keys": [
                {
                  "KeyArn": "arn:aws:kms:us-east-2:111122223333:key/0d990263-018e-4e65-a703-eff731de951e",
                  "KeyId": "0d990263-018e-4e65-a703-eff731de951e"
                },
                {
                  "KeyArn": "arn:aws:kms:us-east-2:111122223333:key/144be297-0ae1-44ac-9c8f-93cd8c82f841",
                  "KeyId": "144be297-0ae1-44ac-9c8f-93cd8c82f841"
                },
                {
                  "KeyArn": "arn:aws:kms:us-east-2:111122223333:key/21184251-b765-428e-b852-2c7353e72571",
                  "KeyId": "21184251-b765-428e-b852-2c7353e72571"
                },
                {
                  "KeyArn": "arn:aws:kms:us-east-2:111122223333:key/214fe92f-5b03-4ae1-b350-db2a45dbe10c",
                  "KeyId": "214fe92f-5b03-4ae1-b350-db2a45dbe10c"
                },
                {
                  "KeyArn": "arn:aws:kms:us-east-2:111122223333:key/339963f2-e523-49d3-af24-a0fe752aa458",
                  "KeyId": "339963f2-e523-49d3-af24-a0fe752aa458"
                },
                {
                  "KeyArn": "arn:aws:kms:us-east-2:111122223333:key/b776a44b-df37-4438-9be4-a27494e4271a",
                  "KeyId": "b776a44b-df37-4438-9be4-a27494e4271a"
                },
                {
                  "KeyArn": "arn:aws:kms:us-east-2:111122223333:key/deaf6c9e-cf2c-46a6-bf6d-0b6d487cffbb",
                  "KeyId": "deaf6c9e-cf2c-46a6-bf6d-0b6d487cffbb"
                }
              ],
              "Truncated": false
            }
          },
```

Example from the model (`smithy.api#examples` of `ListKeys`, lines 6451-6472 of the model file, verbatim): To list KMS keys that other accounts shared with you through AWS RAM

```json
          {
            "title": "To list KMS keys that other accounts shared with you through AWS RAM",
            "documentation": "The following example lists the KMS keys in the Region that other AWS accounts shared with your AWS account through AWS Resource Access Manager (AWS RAM).",
            "input": {
              "ResourceOwners": [
                "OTHER_ACCOUNTS_VIA_RAM"
              ]
            },
            "output": {
              "Keys": [
                {
                  "KeyArn": "arn:aws:kms:us-east-2:444455556666:key/1234abcd-12ab-34cd-56ef-1234567890ab",
                  "KeyId": "1234abcd-12ab-34cd-56ef-1234567890ab"
                },
                {
                  "KeyArn": "arn:aws:kms:us-east-2:444455556666:key/0987dcba-09fe-87dc-65ba-ab0987654321",
                  "KeyId": "0987dcba-09fe-87dc-65ba-ab0987654321"
                }
              ],
              "Truncated": false
            }
          }
```

### `ListResourceTags`

- Returns all tags on the specified KMS key.<br>For general information about tags, including the format and syntax, see [Tagging Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) in the Amazon Web Services General Reference. For information about using tags in KMS, see [Tags in KMS](https://docs.aws.amazon.com/kms/latest/developerguide/tagging-keys.html).<br>Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web Services account.<br>Required permissions: [kms:ListResourceTags](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (key policy)<br>Related operations:<br>- CreateKey<br>- ReplicateKey<br>- TagResource<br>- UntagResource<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.ListResourceTags`
- CLI: `aws kms list-resource-tags`
- boto3: `list_resource_tags` (client `kms`)
- IAM actions: `kms:ListResourceTags`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, items `Tags`, pageSize `Limit`

Request (`ListResourceTagsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes | length 1..2048 | Gets tags on the specified KMS key.<br>Specify the key ID or key ARN of the KMS key.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. |
| `Limit` | integer | no | range 1..1000 | Use this parameter to specify the maximum number of items to return. When this value is present, KMS does not return more than the specified number of items, but it might return fewer.<br>This value is optional. If you include a value, it must be between 1 and 50, inclusive. If you do not include a value, it defaults to 50. |
| `Marker` | string | no | length 1..1024; pattern `^[\u0020-\u00FF]*$` | Use this parameter in a subsequent request after you receive a response with truncated results. Set it to the value of `NextMarker` from the truncated response you just received.<br>Do not attempt to construct this value. Use only the value of `NextMarker` from the truncated response you just received. |

Response (`ListResourceTagsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> |  | A list of tags. Each tag consists of a tag key and a tag value.<br>Note:<br>Tagging or untagging a KMS key can allow or deny permission to the KMS key. For details, see [ABAC for KMS](https://docs.aws.amazon.com/kms/latest/developerguide/abac.html) in the Key Management Service Developer Guide. |
| `NextMarker` | string | length 1..1024; pattern `^[\u0020-\u00FF]*$` | When `Truncated` is true, this element is present and contains the value to use for the `Marker` parameter in a subsequent request.<br>Do not assume or infer any information from this value. |
| `Truncated` | boolean | model default `false` | A flag that indicates whether there are more items in the list. When this value is true, the list in this response is truncated. To get more items, pass the value of the `NextMarker` element in this response to the `Marker` parameter in a subsequent request. |

Errors: [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidMarkerException`](shapes-1.md#invalidmarkerexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`NotFoundException`](shapes-1.md#notfoundexception)

Example from the model (`smithy.api#examples` of `ListResourceTags`, lines 6560-6583 of the model file, verbatim): To list tags for a KMS key

```json
          {
            "title": "To list tags for a KMS key",
            "documentation": "The following example lists tags for a KMS key.",
            "input": {
              "KeyId": "1234abcd-12ab-34cd-56ef-1234567890ab"
            },
            "output": {
              "Tags": [
                {
                  "TagKey": "CostCenter",
                  "TagValue": "87654"
                },
                {
                  "TagKey": "CreatedBy",
                  "TagValue": "ExampleUser"
                },
                {
                  "TagKey": "Purpose",
                  "TagValue": "Test"
                }
              ],
              "Truncated": false
            }
          }
```

### `ListRetirableGrants`

- Returns information about all grants in the Amazon Web Services account and Region that have the specified retiring principal or retiring service principal.<br>You can specify any principal in your Amazon Web Services account. The grants that are returned include grants for KMS keys in your Amazon Web Services account and other Amazon Web Services accounts. You might use this operation to determine which grants you may retire. To retire a grant, use the RetireGrant operation.<br>For detailed information about grants, including grant terminology, see [Grants in KMS](https://docs.aws.amazon.com/kms/latest/developerguide/grants.html) in the Key Management Service Developer Guide . For examples of creating grants in several programming languages, see [Use CreateGrant with an Amazon Web Services SDK or CLI](https://docs.aws.amazon.com/kms/latest/developerguide/example_kms_CreateGrant_section.html).<br>Cross-account use: You must specify a principal in your Amazon Web Services account. This operation returns a list of grants where the retiring principal specified in the `ListRetirableGrants` request is the same retiring principal on the grant. This can include grants on KMS keys owned by other Amazon Web Services accounts, but you do not need `kms:ListRetirableGrants` permission (or any other additional permission) in any Amazon Web Services account other than your own.<br>Required permissions: [kms:ListRetirableGrants](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (IAM policy) in your Amazon Web Services account.<br>Note:<br>When listing retirable grants by `RetiringPrincipal`, KMS authorizes `ListRetirableGrants` requests by evaluating the caller account's kms:ListRetirableGrants permissions. The authorized resource in `ListRetirableGrants` calls is the retiring principal specified in the request. KMS does not evaluate the caller's permissions to verify their access to any KMS keys or grants that might be returned by the `ListRetirableGrants` call.<br>The `RetiringServicePrincipal` filter is only usable by callers in a service principal.<br>Related operations:<br>- CreateGrant<br>- ListGrants<br>- RetireGrant<br>- RevokeGrant<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.ListRetirableGrants`
- CLI: `aws kms list-retirable-grants`
- boto3: `list_retirable_grants` (client `kms`)
- IAM actions: `kms:ListRetirableGrants`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, items `Grants`, pageSize `Limit`

Request (`ListRetirableGrantsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Limit` | integer | no | range 1..1000 | Use this parameter to specify the maximum number of items to return. When this value is present, KMS does not return more than the specified number of items, but it might return fewer.<br>This value is optional. If you include a value, it must be between 1 and 100, inclusive. If you do not include a value, it defaults to 50. |
| `Marker` | string | no | length 1..1024; pattern `^[\u0020-\u00FF]*$` | Use this parameter in a subsequent request after you receive a response with truncated results. Set it to the value of `NextMarker` from the truncated response you just received. |
| `RetiringPrincipal` | string | no | length 1..256; pattern `^[\w+=,.@:/-]+$` | The retiring principal for which to list grants. Enter a principal in your Amazon Web Services account.<br>To specify the retiring principal, use the [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of an Amazon Web Services principal. Valid principals include Amazon Web Services accounts, IAM users, IAM roles, federated users, and assumed role users. For help with the ARN syntax for a principal, see [IAM ARNs](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_identifiers.html#identifiers-arns) in the Identity and Access Management User Guide .<br>You must specify either `RetiringPrincipal` or `RetiringServicePrincipal`, but not both. |
| `RetiringServicePrincipal` | string | no | length 1..128; pattern `^([A-Za-z0-9\-]+)\.([A-Za-z0-9\-]+)(\.[A-Za-z0-9\-]+)+$` | The retiring service principal for which to list grants. This filter is only usable by callers in a service principal.<br>You must specify either `RetiringPrincipal` or `RetiringServicePrincipal`, but not both. |

Response (`ListGrantsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Grants` | list<[GrantListEntry](shapes-1.md#grantlistentry)> |  | A list of grants. |
| `NextMarker` | string | length 1..1024; pattern `^[\u0020-\u00FF]*$` | When `Truncated` is true, this element is present and contains the value to use for the `Marker` parameter in a subsequent request. |
| `Truncated` | boolean | model default `false` | A flag that indicates whether there are more items in the list. When this value is true, the list in this response is truncated. To get more items, pass the value of the `NextMarker` element in this response to the `Marker` parameter in a subsequent request. |

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidMarkerException`](shapes-1.md#invalidmarkerexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `PutKeyPolicy`

- Attaches a key policy to the specified KMS key. You can use this operation to set only the `default` key policy.<br>For more information about key policies, see [Key Policies](https://docs.aws.amazon.com/kms/latest/developerguide/key-policies.html) in the Key Management Service Developer Guide. For help writing and formatting a JSON policy document, see the [IAM JSON Policy Reference](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies.html) in the Identity and Access Management User Guide . For examples of adding a key policy in multiple programming languages, see [Use PutKeyPolicy with an Amazon Web Services SDK or CLI](https://docs.aws.amazon.com/kms/latest/developerguide/example_kms_PutKeyPolicy_section.html) in the Key Management Service Developer Guide.<br>A KMS key can also have an `AWS_RAM` key policy, which Resource Access Manager (RAM) manages for KMS keys that you share through RAM. You can't use `PutKeyPolicy` to create, change, or delete the `AWS_RAM` key policy. If you set `PolicyName` to `AWS_RAM`, the request fails with a `ValidationException` and the message `The AWS_RAM policy can only be managed by the RAM service.` To view the `AWS_RAM` key policy, use GetKeyPolicy. For information about sharing KMS keys, see [Sharing KMS keys with RAM](https://docs.aws.amazon.com/kms/latest/developerguide/key-sharing-ram.html) in the Key Management Service Developer Guide.<br>Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web Services account.<br>Required permissions: [kms:PutKeyPolicy](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (key policy)<br>You can use the [kms:PolicyName](https://docs.aws.amazon.com/kms/latest/developerguide/conditions-kms.html#conditions-kms-policy-name) condition key to control access to this operation based on the value of the `PolicyName` parameter in the request. If the request doesn't include `PolicyName`, the value of `kms:PolicyName` is `default`.<br>Related operations: GetKeyPolicy<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.PutKeyPolicy`
- CLI: `aws kms put-key-policy`
- boto3: `put_key_policy` (client `kms`)
- IAM actions: `kms:PutKeyPolicy`

Request (`PutKeyPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes | length 1..2048 | Sets the key policy on the specified KMS key.<br>Specify the key ID or key ARN of the KMS key.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. |
| `PolicyName` | string | no | length 1..128; pattern `^[\w]+$` | The name of the key policy. If no policy name is specified, the default value is `default`. Valid values are `default` and `AWS_RAM`, but you can set only the `default` key policy. RAM manages the `AWS_RAM` key policy for KMS keys that you share through RAM. If you specify `AWS_RAM`, the request fails with a `ValidationException`, or with an `AccessDeniedException` if you don't have permission to call `PutKeyPolicy` with that policy name. |
| `Policy` | string | yes | length 1..131072; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The key policy to attach to the KMS key.<br>The key policy must meet the following criteria:<br>- The key policy must allow the calling principal to make a subsequent `PutKeyPolicy` request on the KMS key. This reduces the risk that the KMS key becomes unmanageable. For more information, see [Default key policy](https://docs.aws.amazon.com/kms/latest/developerguide/key-policy-default.html#prevent-unmanageable-key) in the Key Management Service Developer Guide. (To omit this condition, set `BypassPolicyLockoutSafetyCheck` to true.)<br>- Each statement in the key policy must contain one or more principals. The principals in the key policy must exist and be visible to KMS. When you create a new Amazon Web Services principal, you might need to enforce a delay before including the new principal in a key policy because the new principal might not be immediately visible to KMS. For more information, see [Changes that I make are not always immediately visible](https://docs.aws.amazon.com/IAM/latest/UserGuide/troubleshoot_general.html#troubleshoot_general_eventual-consistency) in the Amazon Web Services Identity and Access Management User Guide.<br>Note:<br>If either of the required `Resource` or `Action` elements are missing from a key policy statement, the policy statement has no effect. When a key policy statement is missing one of these elements, the KMS console correctly reports an error, but the `PutKeyPolicy` API request succeeds, even though the policy statement is ineffective.<br>For more information on required key policy elements, see [Elements in a key policy](https://docs.aws.amazon.com/kms/latest/developerguide/key-policy-overview.html#key-policy-elements) in the Key Management Service Developer Guide.<br>A key policy document can include only the following characters:<br>- Printable ASCII characters from the space character (`\u0020`) through the end of the ASCII character range.<br>- Printable characters in the Basic Latin and Latin-1 Supplement character set (through `\u00FF`).<br>- The tab (`\u0009`), line feed (`\u000A`), and carriage return (`\u000D`) special characters<br>Note:<br>If the key policy exceeds the length constraint, KMS returns a `LimitExceededException`.<br>For information about key policies, see [Key policies in KMS](https://docs.aws.amazon.com/kms/latest/developerguide/key-policies.html) in the Key Management Service Developer Guide.For help writing and formatting a JSON policy document, see the [IAM JSON Policy Reference](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies.html) in the Identity and Access Management User Guide . |
| `BypassPolicyLockoutSafetyCheck` | boolean | no | model default `false` | Skips ("bypasses") the key policy lockout safety check. The default value is false.<br>Important:<br>Setting this value to true increases the risk that the KMS key becomes unmanageable. Do not set this value to true indiscriminately.<br>For more information, see [Default key policy](https://docs.aws.amazon.com/kms/latest/developerguide/key-policy-default.html#prevent-unmanageable-key) in the Key Management Service Developer Guide.<br>Use this parameter only when you intend to prevent the principal that is making the request from making a subsequent [PutKeyPolicy](https://docs.aws.amazon.com/kms/latest/APIReference/API_PutKeyPolicy.html) request on the KMS key.<br>The key policy lockout safety check and the `BypassPolicyLockoutSafetyCheck` parameter apply only to the `default` key policy. The check evaluates only the new `default` key policy, with `kms:PolicyName` set to `default`. It doesn't consider permissions in the `AWS_RAM` key policy. |

Response: none

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MalformedPolicyDocumentException`](shapes-1.md#malformedpolicydocumentexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

Example from the model (`smithy.api#examples` of `PutKeyPolicy`, lines 7033-7041 of the model file, verbatim): To attach a key policy to a KMS key

```json
          {
            "title": "To attach a key policy to a KMS key",
            "documentation": "The following example attaches a key policy to the specified KMS key.",
            "input": {
              "KeyId": "1234abcd-12ab-34cd-56ef-1234567890ab",
              "PolicyName": "default",
              "Policy": "{\n    \"Version\": \"2012-10-17\",\n    \"Id\": \"custom-policy-2016-12-07\",\n    \"Statement\": [\n        {\n            \"Sid\": \"Enable IAM User Permissions\",\n            \"Effect\": \"Allow\",\n            \"Principal\": {\n                \"AWS\": \"arn:aws:iam::111122223333:root\"\n            },\n            \"Action\": \"kms:*\",\n            \"Resource\": \"*\"\n        },\n        {\n            \"Sid\": \"Allow access for Key Administrators\",\n            \"Effect\": \"Allow\",\n            \"Principal\": {\n                \"AWS\": [\n                    \"arn:aws:iam::111122223333:user/ExampleAdminUser\",\n                    \"arn:aws:iam::111122223333:role/ExampleAdminRole\"\n                ]\n            },\n            \"Action\": [\n                \"kms:Create*\",\n                \"kms:Describe*\",\n                \"kms:Enable*\",\n                \"kms:List*\",\n                \"kms:Put*\",\n                \"kms:Update*\",\n                \"kms:Revoke*\",\n                \"kms:Disable*\",\n                \"kms:Get*\",\n                \"kms:Delete*\",\n                \"kms:ScheduleKeyDeletion\",\n                \"kms:CancelKeyDeletion\"\n            ],\n            \"Resource\": \"*\"\n        },\n        {\n            \"Sid\": \"Allow use of the key\",\n            \"Effect\": \"Allow\",\n            \"Principal\": {\n                \"AWS\": \"arn:aws:iam::111122223333:role/ExamplePowerUserRole\"\n            },\n            \"Action\": [\n                \"kms:Encrypt\",\n                \"kms:Decrypt\",\n                \"kms:ReEncrypt*\",\n                \"kms:GenerateDataKey*\",\n                \"kms:DescribeKey\"\n            ],\n            \"Resource\": \"*\"\n        },\n        {\n            \"Sid\": \"Allow attachment of persistent resources\",\n            \"Effect\": \"Allow\",\n            \"Principal\": {\n                \"AWS\": \"arn:aws:iam::111122223333:role/ExamplePowerUserRole\"\n            },\n            \"Action\": [\n                \"kms:CreateGrant\",\n                \"kms:ListGrants\",\n                \"kms:RevokeGrant\"\n            ],\n            \"Resource\": \"*\",\n            \"Condition\": {\n                \"Bool\": {\n                    \"kms:GrantIsForAWSResource\": \"true\"\n                }\n            }\n        }\n    ]\n}\n"
            }
          }
```

### `ReEncrypt`

- Decrypts ciphertext and then reencrypts it entirely within KMS. You can use this operation to change the KMS key under which data is encrypted, such as when you [manually rotate](https://docs.aws.amazon.com/kms/latest/developerguide/rotate-keys-manually.html) a KMS key or change the KMS key that protects a ciphertext. You can also use it to reencrypt ciphertext under the same KMS key, such as to change the [encryption context](https://docs.aws.amazon.com/kms/latest/developerguide/encrypt_context.html) of a ciphertext.<br>The `ReEncrypt` operation can decrypt ciphertext that was encrypted by using a KMS key in an KMS operation, such as Encrypt or GenerateDataKey. It can also decrypt ciphertext that was encrypted by using the public key of an [asymmetric KMS key](https://docs.aws.amazon.com/kms/latest/developerguide/symmetric-asymmetric.html) outside of KMS. However, it cannot decrypt ciphertext produced by other libraries, such as the [Amazon Web Services Encryption SDK](https://docs.aws.amazon.com/encryption-sdk/latest/developer-guide/) or [Amazon S3 client-side encryption](https://docs.aws.amazon.com/AmazonS3/latest/dev/UsingClientSideEncryption.html). These libraries return a ciphertext format that is incompatible with KMS.<br>When you use the `ReEncrypt` operation, you need to provide information for the decrypt operation and the subsequent encrypt operation.<br>- If your ciphertext was encrypted under an asymmetric KMS key, you must use the `SourceKeyId` parameter to identify the KMS key that encrypted the ciphertext. You must also supply the encryption algorithm that was used. This information is required to decrypt the data.<br>- If your ciphertext was encrypted under a symmetric encryption KMS key, the `SourceKeyId` parameter is optional. KMS can get this information from metadata that it adds to the symmetric ciphertext blob. This feature adds durability to your implementation by ensuring that authorized users can decrypt ciphertext decades after it was encrypted, even if they've lost track of the key ID. However, specifying the source KMS key is always recommended as a best practice. When you use the `SourceKeyId` parameter to specify a KMS key, KMS uses only the KMS key you specify. If the ciphertext was encrypted under a different KMS key, the `ReEncrypt` operation fails. This practice ensures that you use the KMS key that you intend.<br>- To reencrypt the data, you must use the `DestinationKeyId` parameter to specify the KMS key that re-encrypts the data after it is decrypted. If the destination KMS key is an asymmetric KMS key, you must also provide the encryption algorithm. The algorithm that you choose must be compatible with the KMS key.<br>Important:<br>When you use an asymmetric KMS key to encrypt or reencrypt data, be sure to record the KMS key and encryption algorithm that you choose. You will be required to provide the same KMS key and encryption algorithm when you decrypt the data. If the KMS key and algorithm do not match the values used to encrypt the data, the decrypt operation fails.<br>You are not required to supply the key ID and encryption algorithm when you decrypt with symmetric encryption KMS keys because KMS stores this information in the ciphertext blob. KMS cannot store metadata in ciphertext generated with asymmetric keys. The standard format for asymmetric key ciphertext does not include configurable fields.<br>The KMS key that you use for this operation must be in a compatible key state. For details, see [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide.<br>Note:<br>When using grants with `SourceArn` constraints for `ReEncrypt` operations, the grants on both the source KMS key (for `ReEncryptFrom`) and the destination KMS key (for `ReEncryptTo`) must specify the same `SourceArn` value.<br>Cross-account use: Yes. The source KMS key and destination KMS key can be in different Amazon Web Services accounts. Either or both KMS keys can be in a different account than the caller. To specify a KMS key in a different account, use the [key ARN](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-ARN) or [alias ARN](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-alias-ARN). A short [key ID](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-id) is also acceptable for the source key when decrypting symmetric ciphertexts, though using a full key ARN is recommended to be more explicit about the intended KMS key.<br>Required permissions:<br>- [kms:ReEncryptFrom](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) permission on the source KMS key (key policy)<br>- [kms:ReEncryptTo](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) permission on the destination KMS key (key policy)<br>To permit reencryption from or to a KMS key, include the `"kms:ReEncrypt*"` permission in your [key policy](https://docs.aws.amazon.com/kms/latest/developerguide/key-policies.html). This permission is automatically included in the key policy when you use the console to create a KMS key. But you must include it manually when you create a KMS key programmatically or when you use the PutKeyPolicy operation to set a key policy.<br>Related operations:<br>- Decrypt<br>- Encrypt<br>- GenerateDataKey<br>- GenerateDataKeyPair<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.ReEncrypt`
- CLI: `aws kms re-encrypt`
- boto3: `re_encrypt` (client `kms`)
- IAM actions: `kms:ReEncryptFrom`, `kms:ReEncryptTo`

Request (`ReEncryptRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CiphertextBlob` | blob | no | length 1..6144 | Ciphertext of the data to reencrypt.<br>This parameter is required in all cases except when `DryRun` is `true` and `DryRunModifiers` is set to `IGNORE_CIPHERTEXT`. |
| `SourceEncryptionContext` | map<string, string> | no |  | Specifies the encryption context to use to decrypt the ciphertext. Enter the same encryption context that was used to encrypt the ciphertext.<br>An encryption context is a collection of non-secret key-value pairs that represent additional authenticated data. When you use an encryption context to encrypt data, you must specify the same (an exact case-sensitive match) encryption context to decrypt the data. An encryption context is supported only on operations with symmetric encryption KMS keys. On operations with symmetric encryption KMS keys, an encryption context is optional, but it is strongly recommended.<br>For more information, see [Encryption context](https://docs.aws.amazon.com/kms/latest/developerguide/encrypt_context.html) in the Key Management Service Developer Guide. |
| `SourceKeyId` | string | no | length 1..2048 | Specifies the KMS key that KMS will use to decrypt the ciphertext before it is re-encrypted.<br>Enter a key ID of the KMS key that was used to encrypt the ciphertext. If you identify a different KMS key, the `ReEncrypt` operation throws an `IncorrectKeyException`.<br>This parameter is required only when the ciphertext was encrypted under an asymmetric KMS key or when `DryRun` is `true` and `DryRunModifiers` is set to `IGNORE_CIPHERTEXT`. If you used a symmetric encryption KMS key, KMS can get the KMS key from metadata that it adds to the symmetric ciphertext blob. However, it is always recommended as a best practice. This practice ensures that you use the KMS key that you intend.<br>To specify a KMS key, use its key ID, key ARN, alias name, or alias ARN. When using an alias name, prefix it with `"alias/"`. To specify a KMS key in a different Amazon Web Services account, you should use the key ARN or alias ARN.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Alias name: `alias/ExampleAlias`<br>- Alias ARN: `arn:aws:kms:us-east-2:111122223333:alias/ExampleAlias`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. To get the alias name and alias ARN, use ListAliases. |
| `DestinationKeyId` | string | yes | length 1..2048 | A unique identifier for the KMS key that is used to reencrypt the data. Specify a symmetric encryption KMS key or an asymmetric KMS key with a `KeyUsage` value of `ENCRYPT_DECRYPT`. To find the `KeyUsage` value of a KMS key, use the DescribeKey operation.<br>To specify a KMS key, use its key ID, key ARN, alias name, or alias ARN. When using an alias name, prefix it with `"alias/"`. To specify a KMS key in a different Amazon Web Services account, you must use the key ARN or alias ARN.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Alias name: `alias/ExampleAlias`<br>- Alias ARN: `arn:aws:kms:us-east-2:111122223333:alias/ExampleAlias`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. To get the alias name and alias ARN, use ListAliases. |
| `DestinationEncryptionContext` | map<string, string> | no |  | Specifies that encryption context to use when the reencrypting the data.<br>Important:<br>Do not include confidential or sensitive information in this field. This field may be displayed in plaintext in CloudTrail logs and other output.<br>A destination encryption context is valid only when the destination KMS key is a symmetric encryption KMS key. The standard ciphertext format for asymmetric KMS keys does not include fields for metadata.<br>An encryption context is a collection of non-secret key-value pairs that represent additional authenticated data. When you use an encryption context to encrypt data, you must specify the same (an exact case-sensitive match) encryption context to decrypt the data. An encryption context is supported only on operations with symmetric encryption KMS keys. On operations with symmetric encryption KMS keys, an encryption context is optional, but it is strongly recommended.<br>For more information, see [Encryption context](https://docs.aws.amazon.com/kms/latest/developerguide/encrypt_context.html) in the Key Management Service Developer Guide. |
| `SourceEncryptionAlgorithm` | [EncryptionAlgorithmSpec](shapes-1.md#encryptionalgorithmspec) | no |  | Specifies the encryption algorithm that KMS will use to decrypt the ciphertext before it is reencrypted. The default value, `SYMMETRIC_DEFAULT`, represents the algorithm used for symmetric encryption KMS keys.<br>Specify the same algorithm that was used to encrypt the ciphertext. If you specify a different algorithm, the decrypt attempt fails.<br>This parameter is required only when the ciphertext was encrypted under an asymmetric KMS key. |
| `DestinationEncryptionAlgorithm` | [EncryptionAlgorithmSpec](shapes-1.md#encryptionalgorithmspec) | no |  | Specifies the encryption algorithm that KMS will use to reecrypt the data after it has decrypted it. The default value, `SYMMETRIC_DEFAULT`, represents the encryption algorithm used for symmetric encryption KMS keys.<br>This parameter is required only when the destination KMS key is an asymmetric KMS key. |
| `GrantTokens` | list<string> | no | length 0..10 | A list of grant tokens.<br>Use a grant token when your permission to call this operation comes from a new grant that has not yet achieved eventual consistency. For more information, see [Grant token](https://docs.aws.amazon.com/kms/latest/developerguide/grants.html#grant_token) and [Using a grant token](https://docs.aws.amazon.com/kms/latest/developerguide/using-grant-token.html) in the Key Management Service Developer Guide. |
| `DryRun` | boolean | no |  | Checks if your request will succeed. `DryRun` is an optional parameter.<br>To learn more about how to use this parameter, see [Testing your permissions](https://docs.aws.amazon.com/kms/latest/developerguide/testing-permissions.html) in the Key Management Service Developer Guide. |
| `DryRunModifiers` | list<[DryRunModifierType](shapes-1.md#dryrunmodifiertype)> | no |  | Specifies the modifiers to apply to the dry run operation. `DryRunModifiers` is an optional parameter that only applies when `DryRun` is set to `true`.<br>When set to `IGNORE_CIPHERTEXT`, KMS performs only authorization validation without ciphertext validation. This allows you to test permissions without requiring a valid ciphertext blob.<br>To learn more about how to use this parameter, see [Testing your permissions](https://docs.aws.amazon.com/kms/latest/developerguide/testing-permissions.html) in the Key Management Service Developer Guide. |

Response (`ReEncryptResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CiphertextBlob` | blob | length 1..6144 | The reencrypted data. When you use the HTTP API or the Amazon Web Services CLI, the value is Base64-encoded. Otherwise, it is not Base64-encoded. |
| `SourceKeyId` | string | length 1..2048 | Unique identifier of the KMS key used to originally encrypt the data. |
| `KeyId` | string | length 1..2048 | The Amazon Resource Name ([key ARN](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-ARN)) of the KMS key that was used to reencrypt the data. |
| `SourceEncryptionAlgorithm` | [EncryptionAlgorithmSpec](shapes-1.md#encryptionalgorithmspec) |  | The encryption algorithm that was used to decrypt the ciphertext before it was reencrypted. |
| `DestinationEncryptionAlgorithm` | [EncryptionAlgorithmSpec](shapes-1.md#encryptionalgorithmspec) |  | The encryption algorithm that was used to reencrypt the data. |
| `SourceKeyMaterialId` | string | length 64..64; pattern `^[a-f0-9]+$` | The identifier of the key material used to originally encrypt the data. This field is present only when the original encryption used a symmetric encryption KMS key. |
| `DestinationKeyMaterialId` | string | length 64..64; pattern `^[a-f0-9]+$` | The identifier of the key material used to reencrypt the data. This field is present only when data is reencrypted using a symmetric encryption KMS key. |

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`DisabledException`](shapes-1.md#disabledexception), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`IncorrectKeyException`](shapes-1.md#incorrectkeyexception), [`InvalidCiphertextException`](shapes-1.md#invalidciphertextexception), [`InvalidGrantTokenException`](shapes-1.md#invalidgranttokenexception), [`InvalidKeyUsageException`](shapes-1.md#invalidkeyusageexception), [`KeyUnavailableException`](shapes-1.md#keyunavailableexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`NotFoundException`](shapes-1.md#notfoundexception)

Example from the model (`smithy.api#examples` of `ReEncrypt`, lines 7126-7142 of the model file, verbatim): To reencrypt data

```json
          {
            "title": "To reencrypt data",
            "documentation": "The following example reencrypts data with the specified KMS key.",
            "input": {
              "CiphertextBlob": "<binary data>",
              "DestinationKeyId": "0987dcba-09fe-87dc-65ba-ab0987654321"
            },
            "output": {
              "CiphertextBlob": "<binary data>",
              "KeyId": "arn:aws:kms:us-east-2:111122223333:key/0987dcba-09fe-87dc-65ba-ab0987654321",
              "DestinationKeyMaterialId": "0b7fd7ddbac6eef27907413567cad8c810e2883dc8a7534067a82ee1142fc1e6",
              "DestinationEncryptionAlgorithm": "SYMMETRIC_DEFAULT",
              "SourceEncryptionAlgorithm": "SYMMETRIC_DEFAULT",
              "SourceKeyId": "arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab",
              "SourceKeyMaterialId": "1c6be7ddbac6eef27907413567cad8c810e2883dc8a7534067a82ee1142fc1e6"
            }
          }
```

### `ReplicateKey`

- Replicates a multi-Region key into the specified Region. This operation creates a multi-Region replica key based on a multi-Region primary key in a different Region of the same Amazon Web Services partition. You can create multiple replicas of a primary key, but each must be in a different Region. To create a multi-Region primary key, use the CreateKey operation.<br>This operation supports multi-Region keys, an KMS feature that lets you create multiple interoperable KMS keys in different Amazon Web Services Regions. Because these KMS keys have the same key ID, key material, and other metadata, you can use them interchangeably to encrypt data in one Amazon Web Services Region and decrypt it in a different Amazon Web Services Region without re-encrypting the data or making a cross-Region call. For more information about multi-Region keys, see [Multi-Region keys in KMS](https://docs.aws.amazon.com/kms/latest/developerguide/multi-region-keys-overview.html) in the Key Management Service Developer Guide.<br>A replica key is a fully-functional KMS key that can be used independently of its primary and peer replica keys. A primary key and its replica keys share properties that make them interoperable. They have the same [key ID](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-id) and key material. They also have the same key spec, key usage, key material origin, and automatic key rotation status. KMS automatically synchronizes these shared properties among related multi-Region keys. All other properties of a replica key can differ, including its [key policy](https://docs.aws.amazon.com/kms/latest/developerguide/key-policies.html), [tags](https://docs.aws.amazon.com/kms/latest/developerguide/tagging-keys.html), [aliases](https://docs.aws.amazon.com/kms/latest/developerguide/kms-alias.html), and [key state](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html). KMS pricing and quotas for KMS keys apply to each primary key and replica key.<br>When this operation completes, the new replica key has a transient key state of `Creating`. This key state changes to `Enabled` (or `PendingImport`) after a few seconds when the process of creating the new replica key is complete. While the key state is `Creating`, you can manage key, but you cannot yet use it in cryptographic operations. If you are creating and using the replica key programmatically, retry on `KMSInvalidStateException` or call `DescribeKey` to check its `KeyState` value before using it. For details about the `Creating` key state, see [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide.<br>You cannot create more than one replica of a primary key in any Region. If the Region already includes a replica of the key you're trying to replicate, `ReplicateKey` returns an `AlreadyExistsException` error. If the key state of the existing replica is `PendingDeletion`, you can cancel the scheduled key deletion (CancelKeyDeletion) or wait for the key to be deleted. The new replica key you create will have the same [shared properties](https://docs.aws.amazon.com/kms/latest/developerguide/multi-region-keys-overview.html#mrk-sync-properties) as the original replica key.<br>The CloudTrail log of a `ReplicateKey` operation records a `ReplicateKey` operation in the primary key's Region and a CreateKey operation in the replica key's Region.<br>If you replicate a multi-Region primary key with imported key material, the replica key is created with no key material. You must import the same key material that you imported into the primary key.<br>To convert a replica key to a primary key, use the UpdatePrimaryRegion operation.<br>Note:<br>`ReplicateKey` uses different default values for the `KeyPolicy` and `Tags` parameters than those used in the KMS console. For details, see the parameter descriptions.<br>Cross-account use: No. You cannot use this operation to create a replica key in a different Amazon Web Services account.<br>Required permissions:<br>- `kms:ReplicateKey` on the primary key (in the primary key's Region). Include this permission in the primary key's key policy.<br>- `kms:CreateKey` in an IAM policy in the replica Region.<br>- To use the `Tags` parameter, `kms:TagResource` in an IAM policy in the replica Region.<br>Related operations<br>- CreateKey<br>- UpdatePrimaryRegion<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.ReplicateKey`
- CLI: `aws kms replicate-key`
- boto3: `replicate_key` (client `kms`)
- IAM actions: `kms:ReplicateKey`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `kms:CreateKey`, `kms:TagResource`

Request (`ReplicateKeyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes | length 1..2048 | Identifies the multi-Region primary key that is being replicated. To determine whether a KMS key is a multi-Region primary key, use the DescribeKey operation to check the value of the `MultiRegionKeyType` property.<br>Specify the key ID or key ARN of a multi-Region primary key.<br>For example:<br>- Key ID: `mrk-1234abcd12ab34cd56ef1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/mrk-1234abcd12ab34cd56ef1234567890ab`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. |
| `ReplicaRegion` | string | yes | length 1..32; pattern `^([a-z]+-){2,3}\d+$` | The Region ID of the Amazon Web Services Region for this replica key.<br>Enter the Region ID, such as `us-east-1` or `ap-southeast-2`. For a list of Amazon Web Services Regions in which KMS is supported, see [KMS service endpoints](https://docs.aws.amazon.com/general/latest/gr/kms.html#kms_region) in the Amazon Web Services General Reference.<br>The replica must be in a different Amazon Web Services Region than its primary key and other replicas of that primary key, but in the same Amazon Web Services partition. KMS must be available in the replica Region. If the Region is not enabled by default, the Amazon Web Services account must be enabled in the Region. For information about Amazon Web Services partitions, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) in the Amazon Web Services General Reference. For information about enabling and disabling Regions, see [Enabling a Region](https://docs.aws.amazon.com/general/latest/gr/rande-manage.html#rande-manage-enable) and [Disabling a Region](https://docs.aws.amazon.com/general/latest/gr/rande-manage.html#rande-manage-disable) in the Amazon Web Services General Reference. |
| `Policy` | string | no | length 1..131072; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The key policy to attach to the KMS key. This parameter is optional. If you do not provide a key policy, KMS attaches the [default key policy](https://docs.aws.amazon.com/kms/latest/developerguide/key-policy-default.html) to the KMS key.<br>The key policy is not a shared property of multi-Region keys. You can specify the same key policy or a different key policy for each key in a set of related multi-Region keys. KMS does not synchronize this property.<br>If you provide a key policy, it must meet the following criteria:<br>- The key policy must allow the calling principal to make a subsequent `PutKeyPolicy` request on the KMS key. This reduces the risk that the KMS key becomes unmanageable. For more information, see [Default key policy](https://docs.aws.amazon.com/kms/latest/developerguide/key-policy-default.html#prevent-unmanageable-key) in the Key Management Service Developer Guide. (To omit this condition, set `BypassPolicyLockoutSafetyCheck` to true.)<br>- Each statement in the key policy must contain one or more principals. The principals in the key policy must exist and be visible to KMS. When you create a new Amazon Web Services principal, you might need to enforce a delay before including the new principal in a key policy because the new principal might not be immediately visible to KMS. For more information, see [Changes that I make are not always immediately visible](https://docs.aws.amazon.com/IAM/latest/UserGuide/troubleshoot_general.html#troubleshoot_general_eventual-consistency) in the Amazon Web Services Identity and Access Management User Guide.<br>A key policy document can include only the following characters:<br>- Printable ASCII characters from the space character (`\u0020`) through the end of the ASCII character range.<br>- Printable characters in the Basic Latin and Latin-1 Supplement character set (through `\u00FF`).<br>- The tab (`\u0009`), line feed (`\u000A`), and carriage return (`\u000D`) special characters<br>For information about key policies, see [Key policies in KMS](https://docs.aws.amazon.com/kms/latest/developerguide/key-policies.html) in the Key Management Service Developer Guide. For help writing and formatting a JSON policy document, see the [IAM JSON Policy Reference](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies.html) in the Identity and Access Management User Guide . |
| `BypassPolicyLockoutSafetyCheck` | boolean | no | model default `false` | Skips ("bypasses") the key policy lockout safety check. The default value is false.<br>Important:<br>Setting this value to true increases the risk that the KMS key becomes unmanageable. Do not set this value to true indiscriminately.<br>For more information, see [Default key policy](https://docs.aws.amazon.com/kms/latest/developerguide/key-policy-default.html#prevent-unmanageable-key) in the Key Management Service Developer Guide.<br>Use this parameter only when you intend to prevent the principal that is making the request from making a subsequent [PutKeyPolicy](https://docs.aws.amazon.com/kms/latest/APIReference/API_PutKeyPolicy.html) request on the KMS key. |
| `Description` | string | no | length 0..8192 | A description of the KMS key. The default value is an empty string (no description).<br>Important:<br>Do not include confidential or sensitive information in this field. This field may be displayed in plaintext in CloudTrail logs and other output.<br>The description is not a shared property of multi-Region keys. You can specify the same description or a different description for each key in a set of related multi-Region keys. KMS does not synchronize this property. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | Assigns one or more tags to the replica key. Use this parameter to tag the KMS key when it is created. To tag an existing KMS key, use the TagResource operation.<br>Important:<br>Do not include confidential or sensitive information in this field. This field may be displayed in plaintext in CloudTrail logs and other output.<br>Note:<br>Tagging or untagging a KMS key can allow or deny permission to the KMS key. For details, see [ABAC for KMS](https://docs.aws.amazon.com/kms/latest/developerguide/abac.html) in the Key Management Service Developer Guide.<br>To use this parameter, you must have [kms:TagResource](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) permission in an IAM policy.<br>Tags are not a shared property of multi-Region keys. You can specify the same tags or different tags for each key in a set of related multi-Region keys. KMS does not synchronize this property.<br>Each tag consists of a tag key and a tag value. Both the tag key and the tag value are required, but the tag value can be an empty (null) string. You cannot have more than one tag on a KMS key with the same tag key. If you specify an existing tag key with a different tag value, KMS replaces the current tag value with the specified one.<br>When you add tags to an Amazon Web Services resource, Amazon Web Services generates a cost allocation report with usage and costs aggregated by tags. Tags can also be used to control access to a KMS key. For details, see [Tags in KMS](https://docs.aws.amazon.com/kms/latest/developerguide/tagging-keys.html). |

Response (`ReplicateKeyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ReplicaKeyMetadata` | [KeyMetadata](shapes-1.md#keymetadata) |  | Displays details about the new replica key, including its Amazon Resource Name ([key ARN](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-ARN)) and [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html). It also includes the ARN and Amazon Web Services Region of its primary key and other replica keys. |
| `ReplicaPolicy` | string | length 1..131072; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The key policy of the new replica key. The value is a key policy document in JSON format. |
| `ReplicaTags` | list<[Tag](shapes-1.md#tag)> |  | The tags on the new replica key. The value is a list of tag key and tag value pairs. |

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`DisabledException`](shapes-1.md#disabledexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MalformedPolicyDocumentException`](shapes-1.md#malformedpolicydocumentexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TagException`](shapes-1.md#tagexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

Example from the model (`smithy.api#examples` of `ReplicateKey`, lines 7338-7379 of the model file, verbatim): To replicate a multi-Region key in a different AWS Region

```json
          {
            "title": "To replicate a multi-Region key in a different AWS Region",
            "documentation": "This example creates a multi-Region replica key in us-west-2 of a multi-Region primary key in us-east-1.",
            "input": {
              "KeyId": "arn:aws:kms:us-east-1:111122223333:key/mrk-1234abcd12ab34cd56ef1234567890ab",
              "ReplicaRegion": "us-west-2"
            },
            "output": {
              "ReplicaKeyMetadata": {
                "MultiRegion": true,
                "MultiRegionConfiguration": {
                  "MultiRegionKeyType": "REPLICA",
                  "PrimaryKey": {
                    "Arn": "arn:aws:kms:us-east-1:111122223333:key/mrk-1234abcd12ab34cd56ef1234567890ab",
                    "Region": "us-east-1"
                  },
                  "ReplicaKeys": [
                    {
                      "Arn": "arn:aws:kms:us-west-2:111122223333:key/mrk-1234abcd12ab34cd56ef1234567890ab",
                      "Region": "us-west-2"
                    }
                  ]
                },
                "AWSAccountId": "111122223333",
                "Arn": "arn:aws:kms:us-west-2:111122223333:key/mrk-1234abcd12ab34cd56ef1234567890ab",
                "CreationDate": 1607472987.918,
                "Description": "",
                "Enabled": true,
                "KeyId": "mrk-1234abcd12ab34cd56ef1234567890ab",
                "KeyManager": "CUSTOMER",
                "KeyState": "Enabled",
                "KeyUsage": "ENCRYPT_DECRYPT",
                "Origin": "AWS_KMS",
                "CustomerMasterKeySpec": "SYMMETRIC_DEFAULT",
                "EncryptionAlgorithms": [
                  "SYMMETRIC_DEFAULT"
                ]
              },
              "ReplicaPolicy": "{\n  \"Version\" : \"2012-10-17\",\n  \"Id\" : \"key-default-1\",...}",
              "ReplicaTags": []
            }
          }
```

### `RetireGrant`

- Deletes a grant. Typically, you retire a grant when you no longer need its permissions. To identify the grant to retire, use a [grant token](https://docs.aws.amazon.com/kms/latest/developerguide/grants.html#grant_token), or both the grant ID and a key identifier (key ID or key ARN) of the KMS key. The CreateGrant operation returns both values.<br>This operation can be called by the retiring principal for a grant, by the grantee principal if the grant allows the `RetireGrant` operation, and by the Amazon Web Services account in which the grant is created. It can also be called by principals to whom permission for retiring a grant is delegated.<br>For detailed information about grants, including grant terminology, see [Grants in KMS](https://docs.aws.amazon.com/kms/latest/developerguide/grants.html) in the Key Management Service Developer Guide . For examples of creating grants in several programming languages, see [Use CreateGrant with an Amazon Web Services SDK or CLI](https://docs.aws.amazon.com/kms/latest/developerguide/example_kms_CreateGrant_section.html).<br>Cross-account use: Yes. You can retire a grant on a KMS key in a different Amazon Web Services account.<br>Required permissions: Permission to retire a grant is determined primarily by the grant. For details, see [Retiring and revoking grants](https://docs.aws.amazon.com/kms/latest/developerguide/grant-delete.html) in the Key Management Service Developer Guide.<br>Related operations:<br>- CreateGrant<br>- ListGrants<br>- ListRetirableGrants<br>- RevokeGrant<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.RetireGrant`
- CLI: `aws kms retire-grant`
- boto3: `retire_grant` (client `kms`)
- IAM actions: `kms:RetireGrant`

Request (`RetireGrantRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GrantToken` | string | no | length 1..8192 | Identifies the grant to be retired. You can use a grant token to identify a new grant even before it has achieved eventual consistency.<br>Only the CreateGrant operation returns a grant token. For details, see [Grant token](https://docs.aws.amazon.com/kms/latest/developerguide/grants.html#grant_token) and [Eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/grants.html#terms-eventual-consistency) in the Key Management Service Developer Guide. |
| `KeyId` | string | no | length 1..2048 | The key ARN KMS key associated with the grant. To find the key ARN, use the ListKeys operation.<br>For example: `arn:aws:kms:us-east-2:444455556666:key/1234abcd-12ab-34cd-56ef-1234567890ab` |
| `GrantId` | string | no | length 1..128 | Identifies the grant to retire. To get the grant ID, use CreateGrant, ListGrants, or ListRetirableGrants.<br>- Grant ID Example - 0123456789012345678901234567890123456789012345678901234567890123 |
| `DryRun` | boolean | no |  | Checks if your request will succeed. `DryRun` is an optional parameter.<br>To learn more about how to use this parameter, see [Testing your permissions](https://docs.aws.amazon.com/kms/latest/developerguide/testing-permissions.html) in the Key Management Service Developer Guide. |

Response: none

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidGrantIdException`](shapes-1.md#invalidgrantidexception), [`InvalidGrantTokenException`](shapes-1.md#invalidgranttokenexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`NotFoundException`](shapes-1.md#notfoundexception)

Example from the model (`smithy.api#examples` of `RetireGrant`, lines 7525-7532 of the model file, verbatim): To retire a grant

```json
          {
            "title": "To retire a grant",
            "documentation": "The following example retires a grant.",
            "input": {
              "KeyId": "arn:aws:kms:us-east-2:444455556666:key/1234abcd-12ab-34cd-56ef-1234567890ab",
              "GrantId": "0c237476b39f8bc44e45212e08498fbe3151305030726c0590dd8d3e9f3d6a60"
            }
          }
```

### `RevokeGrant`

- Deletes the specified grant. You revoke a grant to terminate the permissions that the grant allows. For more information, see [Retiring and revoking grants](https://docs.aws.amazon.com/kms/latest/developerguide/grant-delete.html) in the Key Management Service Developer Guide .<br>When you create, retire, or revoke a grant, there might be a brief delay, usually less than five minutes, until the grant is available throughout KMS. This state is known as eventual consistency. For details, see [Eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/grants.html#terms-eventual-consistency) in the Key Management Service Developer Guide .<br>For detailed information about grants, including grant terminology, see [Grants in KMS](https://docs.aws.amazon.com/kms/latest/developerguide/grants.html) in the Key Management Service Developer Guide . For examples of creating grants in several programming languages, see [Use CreateGrant with an Amazon Web Services SDK or CLI](https://docs.aws.amazon.com/kms/latest/developerguide/example_kms_CreateGrant_section.html).<br>Cross-account use: Yes. To perform this operation on a KMS key in a different Amazon Web Services account, specify the key ARN in the value of the `KeyId` parameter.<br>Required permissions: [kms:RevokeGrant](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (key policy).<br>Related operations:<br>- CreateGrant<br>- ListGrants<br>- ListRetirableGrants<br>- RetireGrant<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.RevokeGrant`
- CLI: `aws kms revoke-grant`
- boto3: `revoke_grant` (client `kms`)
- IAM actions: `kms:RevokeGrant`

Request (`RevokeGrantRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes | length 1..2048 | A unique identifier for the KMS key associated with the grant. To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey.<br>Specify the key ID or key ARN of the KMS key. To specify a KMS key in a different Amazon Web Services account, you must use the key ARN.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. |
| `GrantId` | string | yes | length 1..128 | Identifies the grant to revoke. To get the grant ID, use CreateGrant, ListGrants, or ListRetirableGrants. |
| `DryRun` | boolean | no |  | Checks if your request will succeed. `DryRun` is an optional parameter.<br>To learn more about how to use this parameter, see [Testing your permissions](https://docs.aws.amazon.com/kms/latest/developerguide/testing-permissions.html) in the Key Management Service Developer Guide. |

Response: none

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidGrantIdException`](shapes-1.md#invalidgrantidexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`NotFoundException`](shapes-1.md#notfoundexception)

Example from the model (`smithy.api#examples` of `RevokeGrant`, lines 7602-7609 of the model file, verbatim): To revoke a grant

```json
          {
            "title": "To revoke a grant",
            "documentation": "The following example revokes a grant.",
            "input": {
              "KeyId": "1234abcd-12ab-34cd-56ef-1234567890ab",
              "GrantId": "0c237476b39f8bc44e45212e08498fbe3151305030726c0590dd8d3e9f3d6a60"
            }
          }
```

### `RotateKeyOnDemand`

- Immediately initiates rotation of the key material of the specified symmetric encryption KMS key.<br>You can perform [on-demand rotation](https://docs.aws.amazon.com/kms/latest/developerguide/rotating-keys-on-demand.html) of the key material in customer managed KMS keys, regardless of whether or not [automatic key rotation](https://docs.aws.amazon.com/kms/latest/developerguide/rotating-keys-enable-disable.html) is enabled. On-demand rotations do not change existing automatic rotation schedules. For example, consider a KMS key that has automatic key rotation enabled with a rotation period of 730 days. If the key is scheduled to automatically rotate on April 14, 2024, and you perform an on-demand rotation on April 10, 2024, the key will automatically rotate, as scheduled, on April 14, 2024 and every 730 days thereafter.<br>Note:<br>You can perform on-demand key rotation a maximum of 25 times per KMS key. You can use the KMS console to view the number of remaining on-demand rotations available for a KMS key.<br>You can use GetKeyRotationStatus to identify any in progress on-demand rotations. You can use ListKeyRotations to identify the date that completed on-demand rotations were performed. You can monitor rotation of the key material for your KMS keys in CloudTrail and Amazon CloudWatch.<br>On-demand key rotation is supported only on symmetric encryption KMS keys. You cannot perform on-demand rotation of [asymmetric KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/symmetric-asymmetric.html), [HMAC KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/hmac.html), or KMS keys in a [custom key store](https://docs.aws.amazon.com/kms/latest/developerguide/key-store-overview.html). When you initiate on-demand key rotation on a symmetric encryption KMS key with imported key material, you must have already imported [new key material](https://docs.aws.amazon.com/kms/latest/developerguide/importing-keys-import-key-material.html) and that key material's state should be `PENDING_ROTATION`. Use the `ListKeyRotations` operation to check the state of all key materials associated with a KMS key. To perform on-demand rotation of a set of related [multi-Region keys](https://docs.aws.amazon.com/kms/latest/developerguide/rotate-keys.html#multi-region-rotate), import new key material in the primary Region key, import the same key material in each replica Region key, and invoke the on-demand rotation on the primary Region key.<br>You cannot initiate on-demand rotation of [Amazon Web Services managed KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-managed-key). KMS always rotates the key material of Amazon Web Services managed keys every year. Rotation of [Amazon Web Services owned KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-owned-key) is managed by the Amazon Web Services service that owns the key.<br>The KMS key that you use for this operation must be in a compatible key state. For details, see [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide.<br>Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web Services account.<br>Required permissions: [kms:RotateKeyOnDemand](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (key policy)<br>Related operations:<br>- EnableKeyRotation<br>- DisableKeyRotation<br>- GetKeyRotationStatus<br>- ImportKeyMaterial<br>- ListKeyRotations<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.RotateKeyOnDemand`
- CLI: `aws kms rotate-key-on-demand`
- boto3: `rotate_key_on_demand` (client `kms`)
- IAM actions: `kms:RotateKeyOnDemand`

Request (`RotateKeyOnDemandRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes | length 1..2048 | Identifies a symmetric encryption KMS key. You cannot perform on-demand rotation of [asymmetric KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/symmetric-asymmetric.html), [HMAC KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/hmac.html), multi-Region KMS keys with [imported key material](https://docs.aws.amazon.com/kms/latest/developerguide/importing-keys.html), or KMS keys in a [custom key store](https://docs.aws.amazon.com/kms/latest/developerguide/key-store-overview.html). To perform on-demand rotation of a set of related [multi-Region keys](https://docs.aws.amazon.com/kms/latest/developerguide/rotate-keys.html#multi-region-rotate), invoke the on-demand rotation on the primary key.<br>Specify the key ID or key ARN of the KMS key.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. |

Response (`RotateKeyOnDemandResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `KeyId` | string | length 1..2048 | Identifies the symmetric encryption KMS key that you initiated on-demand rotation on. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`DisabledException`](shapes-1.md#disabledexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

Example from the model (`smithy.api#examples` of `RotateKeyOnDemand`, lines 7681-7690 of the model file, verbatim): To perform on-demand rotation of key material

```json
          {
            "title": "To perform on-demand rotation of key material",
            "documentation": "The following example immediately initiates rotation of the key material for the specified KMS key.",
            "input": {
              "KeyId": "1234abcd-12ab-34cd-56ef-1234567890ab"
            },
            "output": {
              "KeyId": "1234abcd-12ab-34cd-56ef-1234567890ab"
            }
          }
```

### `ScheduleKeyDeletion`

- Schedules the deletion of a KMS key. By default, KMS applies a waiting period of 30 days, but you can specify a waiting period of 7-30 days. When this operation is successful, the key state of the KMS key changes to `PendingDeletion` and the key can't be used in any cryptographic operations. It remains in this state for the duration of the waiting period. Before the waiting period ends, you can use CancelKeyDeletion to cancel the deletion of the KMS key. After the waiting period ends, KMS deletes the KMS key, its key material, and all KMS data associated with it, including all aliases that refer to it.<br>Important:<br>Deleting a KMS key is a destructive and potentially dangerous operation. When a KMS key is deleted, all data that was encrypted under the KMS key is unrecoverable. (The only exception is a [multi-Region replica key](https://docs.aws.amazon.com/kms/latest/developerguide/multi-region-keys-delete.html), or an [asymmetric or HMAC KMS key with imported key material](https://docs.aws.amazon.com/kms/latest/developerguide/deleting-keys.html#import-delete-key).) To prevent the use of a KMS key without deleting it, use DisableKey.<br>You can schedule the deletion of a multi-Region primary key and its replica keys at any time. However, KMS will not delete a multi-Region primary key with existing replica keys. If you schedule the deletion of a primary key with replicas, its key state changes to `PendingReplicaDeletion` and it cannot be replicated or used in cryptographic operations. This status can continue indefinitely. When the last of its replicas keys is deleted (not just scheduled), the key state of the primary key changes to `PendingDeletion` and its waiting period (`PendingWindowInDays`) begins. For details, see [Deleting multi-Region keys](https://docs.aws.amazon.com/kms/latest/developerguide/deleting-keys.html#deleting-mrks) in the Key Management Service Developer Guide.<br>When KMS [deletes a KMS key from an CloudHSM key store](https://docs.aws.amazon.com/kms/latest/developerguide/deleting-keys.html#delete-cmk-keystore), it makes a best effort to delete the associated key material from the associated CloudHSM cluster. However, you might need to manually [delete the orphaned key material](https://docs.aws.amazon.com/kms/latest/developerguide/fix-keystore.html#fix-keystore-orphaned-key) from the cluster and its backups. [Deleting a KMS key from an external key store](https://docs.aws.amazon.com/kms/latest/developerguide/deleting-keys.html#delete-xks-key) has no effect on the associated external key. However, for both types of custom key stores, deleting a KMS key is destructive and irreversible. You cannot decrypt ciphertext encrypted under the KMS key by using only its associated external key or CloudHSM key. Also, you cannot recreate a KMS key in an external key store by creating a new KMS key with the same key material.<br>For more information about scheduling a KMS key for deletion, see [Deleting KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/deleting-keys.html) in the Key Management Service Developer Guide.<br>The KMS key that you use for this operation must be in a compatible key state. For details, see [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide.<br>Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web Services account.<br>Required permissions: kms:ScheduleKeyDeletion (key policy)<br>Related operations<br>- CancelKeyDeletion<br>- DisableKey<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.ScheduleKeyDeletion`
- CLI: `aws kms schedule-key-deletion`
- boto3: `schedule_key_deletion` (client `kms`)
- IAM actions: `kms:ScheduleKeyDeletion`

Request (`ScheduleKeyDeletionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes | length 1..2048 | The unique identifier of the KMS key to delete.<br>Specify the key ID or key ARN of the KMS key.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. |
| `PendingWindowInDays` | integer | no | range 1..365 | The waiting period, specified in number of days. After the waiting period ends, KMS deletes the KMS key.<br>If the KMS key is a multi-Region primary key with replica keys, the waiting period begins when the last of its replica keys is deleted. Otherwise, the waiting period begins immediately.<br>This value is optional. If you include a value, it must be between 7 and 30, inclusive. If you do not include a value, it defaults to 30. You can use the [`kms:ScheduleKeyDeletionPendingWindowInDays`](https://docs.aws.amazon.com/kms/latest/developerguide/conditions-kms.html#conditions-kms-schedule-key-deletion-pending-window-in-days) condition key to further constrain the values that principals can specify in the `PendingWindowInDays` parameter. |

Response (`ScheduleKeyDeletionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `KeyId` | string | length 1..2048 | The Amazon Resource Name ([key ARN](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-ARN)) of the KMS key whose deletion is scheduled. |
| `DeletionDate` | timestamp |  | The date and time after which KMS deletes the KMS key.<br>If the KMS key is a multi-Region primary key with replica keys, this field does not appear. The deletion date for the primary key isn't known until its last replica key is deleted. |
| `KeyState` | [KeyState](shapes-1.md#keystate) |  | The current status of the KMS key.<br>For more information about how key state affects the use of a KMS key, see [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide. |
| `PendingWindowInDays` | integer | range 1..365 | The waiting period before the KMS key is deleted.<br>If the KMS key is a multi-Region primary key with replicas, the waiting period begins when the last of its replica keys is deleted. Otherwise, the waiting period begins immediately. |

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `Sign`

- Creates a [digital signature](https://en.wikipedia.org/wiki/Digital_signature) for a message or message digest by using the private key in an asymmetric signing KMS key. To verify the signature, use the Verify operation, or use the public key in the same asymmetric KMS key outside of KMS. For information about asymmetric KMS keys, see [Asymmetric KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/symmetric-asymmetric.html) in the Key Management Service Developer Guide.<br>Digital signatures are generated and verified by using asymmetric key pair, such as an RSA, ECC, or ML-DSA pair that is represented by an asymmetric KMS key. The key owner (or an authorized user) uses their private key to sign a message. Anyone with the public key can verify that the message was signed with that particular private key and that the message hasn't changed since it was signed.<br>To use the `Sign` operation, provide the following information:<br>- Use the `KeyId` parameter to identify an asymmetric KMS key with a `KeyUsage` value of `SIGN_VERIFY`. To get the `KeyUsage` value of a KMS key, use the DescribeKey operation. The caller must have `kms:Sign` permission on the KMS key.<br>- Use the `Message` parameter to specify the message or message digest to sign. You can submit messages of up to 4096 bytes. To sign a larger message, generate a hash digest of the message, and then provide the hash digest in the `Message` parameter. To indicate whether the message is a full message, a digest, an ML-DSA EXTERNAL_MU, or an Ed25519ph pre-hash, use the `MessageType` parameter.<br>- Choose a signing algorithm that is compatible with the KMS key.<br>Important:<br>When signing a message, be sure to record the KMS key and the signing algorithm. This information is required to verify the signature.<br>Note:<br>Best practices recommend that you limit the time during which any signature is effective. This deters an attack where the actor uses a signed message to establish validity repeatedly or long after the message is superseded. Signatures do not include a timestamp, but you can include a timestamp in the signed message to help you detect when its time to refresh the signature.<br>To verify the signature that this operation generates, use the Verify operation. Or use the GetPublicKey operation to download the public key and then use the public key to verify the signature outside of KMS.<br>The KMS key that you use for this operation must be in a compatible key state. For details, see [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide.<br>Cross-account use: Yes. To perform this operation with a KMS key in a different Amazon Web Services account, specify the key ARN or alias ARN in the value of the `KeyId` parameter.<br>Required permissions: [kms:Sign](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (key policy)<br>Related operations: Verify<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.Sign`
- CLI: `aws kms sign`
- boto3: `sign` (client `kms`)
- IAM actions: `kms:Sign`

Request (`SignRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes | length 1..2048 | Identifies an asymmetric KMS key. KMS uses the private key in the asymmetric KMS key to sign the message. The `KeyUsage` type of the KMS key must be `SIGN_VERIFY`. To find the `KeyUsage` of a KMS key, use the DescribeKey operation.<br>To specify a KMS key, use its key ID, key ARN, alias name, or alias ARN. When using an alias name, prefix it with `"alias/"`. To specify a KMS key in a different Amazon Web Services account, you must use the key ARN or alias ARN.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Alias name: `alias/ExampleAlias`<br>- Alias ARN: `arn:aws:kms:us-east-2:111122223333:alias/ExampleAlias`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. To get the alias name and alias ARN, use ListAliases. |
| `Message` | blob | yes | length 1..4096; sensitive | Specifies the message or message digest to sign. Messages can be 0-4096 bytes. To sign a larger message, provide a message digest.<br>If you provide a message digest, use the `DIGEST` value of `MessageType` to prevent the digest from being hashed again while signing. For ED25519_PH_SHA_512, provide the SHA-512 digest and use the `PRE_HASH` value instead. |
| `MessageType` | [MessageType](shapes-1.md#messagetype) | no |  | Tells KMS whether the value of the `Message` parameter should be hashed as part of the signing algorithm. Use `RAW` for unhashed messages; use `DIGEST` for message digests, which are already hashed; use `EXTERNAL_MU` for 64-byte representative μ used in ML-DSA signing as defined in NIST FIPS 204 Section 6.2; use `PRE_HASH` for the 64-byte SHA-512 digest of a message used in ED25519_PH_SHA_512 (HashEdDSA) signing as defined in NIST FIPS 186-5 Section 7.8.<br>When the value of `MessageType` is `RAW`, KMS uses the standard signing algorithm, which begins with a hash function. When the value is `DIGEST`, KMS skips the hashing step in the signing algorithm. When the value is `EXTERNAL_MU` KMS skips the concatenated hashing of the public key hash and the message done in the ML-DSA signing algorithm. When the value is `PRE_HASH`, KMS skips the SHA-512 hash of the message done in the HashEdDSA signing algorithm.<br>Important:<br>Use the `DIGEST`, `EXTERNAL_MU`, or `PRE_HASH` value only when the value of the `Message` parameter is a message digest. If you use the `DIGEST` value with an unhashed message, the security of the signing operation can be compromised.<br>When using ECC_NIST_EDWARDS25519 KMS keys:<br>- The ED25519_SHA_512 signing algorithm requires `MessageType:RAW`.<br>- The ED25519_PH_SHA_512 signing algorithm accepts `MessageType:RAW` for a full message and `MessageType:PRE_HASH` for the 64-byte SHA-512 digest of a message. Both produce the same standard HashEdDSA signature. Use `PRE_HASH` to sign messages larger than 4096 bytes.<br>Important:<br>When you specify the ED25519_PH_SHA_512 signing algorithm with `MessageType:DIGEST`, KMS still performs the SHA-512 prehash described in [Step 1 of Section 7.8.1 in FIPS 186-5](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.186-5.pdf#page=39). This means the input is hashed twice: once by you and once by KMS. To sign a SHA-512 digest without hashing it again, use `MessageType:PRE_HASH`.<br>When the value of `MessageType` is `DIGEST`, the length of the `Message` value must match the length of hashed messages for the specified signing algorithm.<br>When the value of `MessageType` is `EXTERNAL_MU` the length of the `Message` value must be 64 bytes.<br>When the value of `MessageType` is `PRE_HASH`, the signing algorithm must be ED25519_PH_SHA_512 and the length of the `Message` value must be 64 bytes. In the China Regions, ED25519_PH_SHA_512 supports only `MessageType:DIGEST`. `RAW` and `PRE_HASH` are not available.<br>You can submit a message digest and omit the `MessageType` or specify `RAW` so the digest is hashed again while signing. However, this can cause verification failures when verifying with a system that assumes a single hash.<br>The hashing algorithm that `Sign` uses is based on the `SigningAlgorithm` value.<br>- Signing algorithms that end in SHA_256 use the SHA_256 hashing algorithm.<br>- Signing algorithms that end in SHA_384 use the SHA_384 hashing algorithm.<br>- Signing algorithms that end in SHA_512 use the SHA_512 hashing algorithm.<br>- Signing algorithms that end in SHAKE_256 use the SHAKE_256 hashing algorithm.<br>- SM2DSA uses the SM3 hashing algorithm. For details, see [Offline verification with SM2 key pairs](https://docs.aws.amazon.com/kms/latest/developerguide/offline-operations.html#key-spec-sm-offline-verification). |
| `GrantTokens` | list<string> | no | length 0..10 | A list of grant tokens.<br>Use a grant token when your permission to call this operation comes from a new grant that has not yet achieved eventual consistency. For more information, see [Grant token](https://docs.aws.amazon.com/kms/latest/developerguide/grants.html#grant_token) and [Using a grant token](https://docs.aws.amazon.com/kms/latest/developerguide/using-grant-token.html) in the Key Management Service Developer Guide. |
| `SigningAlgorithm` | [SigningAlgorithmSpec](shapes-1.md#signingalgorithmspec) | yes |  | Specifies the signing algorithm to use when signing the message.<br>Choose an algorithm that is compatible with the type and size of the specified asymmetric KMS key. When signing with RSA key pairs, RSASSA-PSS algorithms are preferred. We include RSASSA-PKCS1-v1_5 algorithms for compatibility with existing applications. |
| `DryRun` | boolean | no |  | Checks if your request will succeed. `DryRun` is an optional parameter.<br>To learn more about how to use this parameter, see [Testing your permissions](https://docs.aws.amazon.com/kms/latest/developerguide/testing-permissions.html) in the Key Management Service Developer Guide. |

Response (`SignResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `KeyId` | string | length 1..2048 | The Amazon Resource Name ([key ARN](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-ARN)) of the asymmetric KMS key that was used to sign the message. |
| `Signature` | blob | length 1..6144 | The cryptographic signature that was generated for the message.<br>- When used with the supported RSA signing algorithms, the encoding of this value is defined by [PKCS #1 in RFC 8017](https://tools.ietf.org/html/rfc8017).<br>- When used with the `ECDSA_SHA_256`, `ECDSA_SHA_384`, or `ECDSA_SHA_512` signing algorithms, this value is a DER-encoded object as defined by ANSI X9.62–2005 and [RFC 3279 Section 2.2.3](https://tools.ietf.org/html/rfc3279#section-2.2.3). This is the most commonly used signature format and is appropriate for most uses.<br>When you use the HTTP API or the Amazon Web Services CLI, the value is Base64-encoded. Otherwise, it is not Base64-encoded. |
| `SigningAlgorithm` | [SigningAlgorithmSpec](shapes-1.md#signingalgorithmspec) |  | The signing algorithm that was used to sign the message. |

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`DisabledException`](shapes-1.md#disabledexception), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`InvalidGrantTokenException`](shapes-1.md#invalidgranttokenexception), [`InvalidKeyUsageException`](shapes-1.md#invalidkeyusageexception), [`KeyUnavailableException`](shapes-1.md#keyunavailableexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`NotFoundException`](shapes-1.md#notfoundexception)

Example from the model (`smithy.api#examples` of `Sign`, lines 7949-7963 of the model file, verbatim): To digitally sign a message digest with an asymmetric KMS key.

```json
          {
            "title": "To digitally sign a message digest with an asymmetric KMS key.",
            "documentation": "This operation uses the private key in an asymmetric RSA signing KMS key to generate a digital signature for a message digest. In this example, a large message was hashed and the resulting digest is provided in the Message parameter. To tell KMS not to hash the message again, the MessageType field is set to DIGEST",
            "input": {
              "KeyId": "alias/RSA_signing_key",
              "Message": "<message digest to be signed>",
              "MessageType": "DIGEST",
              "SigningAlgorithm": "RSASSA_PKCS1_V1_5_SHA_256"
            },
            "output": {
              "KeyId": "arn:aws:kms:us-east-2:111122223333:key/0987dcba-09fe-87dc-65ba-ab0987654321",
              "Signature": "<binary data>",
              "SigningAlgorithm": "RSASSA_PKCS1_V1_5_SHA_256"
            }
          },
```

Example from the model (`smithy.api#examples` of `Sign`, lines 7964-7978 of the model file, verbatim): To digitally sign a message with an asymmetric KMS key.

```json
          {
            "title": "To digitally sign a message with an asymmetric KMS key.",
            "documentation": "This operation uses the private key in an asymmetric elliptic curve (ECC) KMS key to generate a digital signature for a given message.",
            "input": {
              "KeyId": "alias/ECC_signing_key",
              "Message": "<message to be signed>",
              "MessageType": "RAW",
              "SigningAlgorithm": "ECDSA_SHA_384"
            },
            "output": {
              "KeyId": "arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab",
              "Signature": "<binary data>",
              "SigningAlgorithm": "ECDSA_SHA_384"
            }
          }
```

### `TagResource`

- Adds or edits tags on a [customer managed key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#customer-mgn-key).<br>Note:<br>Tagging or untagging a KMS key can allow or deny permission to the KMS key. For details, see [ABAC for KMS](https://docs.aws.amazon.com/kms/latest/developerguide/abac.html) in the Key Management Service Developer Guide.<br>Each tag consists of a tag key and a tag value, both of which are case-sensitive strings. The tag value can be an empty (null) string. To add a tag, specify a new tag key and a tag value. To edit a tag, specify an existing tag key and a new tag value.<br>You can use this operation to tag a [customer managed key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#customer-mgn-key), but you cannot tag an [Amazon Web Services managed key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-managed-key), an [Amazon Web Services owned key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-owned-key), a [custom key store](https://docs.aws.amazon.com/kms/latest/developerguide/key-store-overview.html), or an [alias](https://docs.aws.amazon.com/kms/latest/developerguide/kms-alias.html).<br>You can also add tags to a KMS key while creating it (CreateKey) or replicating it (ReplicateKey).<br>For information about using tags in KMS, see [Tagging keys](https://docs.aws.amazon.com/kms/latest/developerguide/tagging-keys.html). For general information about tags, including the format and syntax, see [Tagging Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) in the Amazon Web Services General Reference.<br>The KMS key that you use for this operation must be in a compatible key state. For details, see [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide.<br>Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web Services account.<br>Required permissions: [kms:TagResource](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (key policy)<br>Related operations<br>- CreateKey<br>- ListResourceTags<br>- ReplicateKey<br>- UntagResource<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.TagResource`
- CLI: `aws kms tag-resource`
- boto3: `tag_resource` (client `kms`)
- IAM actions: `kms:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes | length 1..2048 | Identifies a customer managed key in the account and Region.<br>Specify the key ID or key ARN of the KMS key.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes |  | One or more tags. Each tag consists of a tag key and a tag value. The tag value can be an empty (null) string.<br>Important:<br>Do not include confidential or sensitive information in this field. This field may be displayed in plaintext in CloudTrail logs and other output.<br>You cannot have more than one tag on a KMS key with the same tag key. If you specify an existing tag key with a different tag value, KMS replaces the current tag value with the specified one. |

Response: none

Errors: [`InvalidArnException`](shapes-1.md#invalidarnexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TagException`](shapes-1.md#tagexception)

Example from the model (`smithy.api#examples` of `TagResource`, lines 8235-8247 of the model file, verbatim): To tag a KMS key

```json
          {
            "title": "To tag a KMS key",
            "documentation": "The following example tags a KMS key.",
            "input": {
              "KeyId": "1234abcd-12ab-34cd-56ef-1234567890ab",
              "Tags": [
                {
                  "TagKey": "Purpose",
                  "TagValue": "Test"
                }
              ]
            }
          }
```

### `UntagResource`

- Deletes tags from a [customer managed key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#customer-mgn-key). To delete a tag, specify the tag key and the KMS key.<br>Note:<br>Tagging or untagging a KMS key can allow or deny permission to the KMS key. For details, see [ABAC for KMS](https://docs.aws.amazon.com/kms/latest/developerguide/abac.html) in the Key Management Service Developer Guide.<br>When it succeeds, the `UntagResource` operation doesn't return any output. Also, if the specified tag key isn't found on the KMS key, it doesn't throw an exception or return a response. To confirm that the operation worked, use the ListResourceTags operation.<br>For information about using tags in KMS, see [Tagging keys](https://docs.aws.amazon.com/kms/latest/developerguide/tagging-keys.html). For general information about tags, including the format and syntax, see [Tagging Amazon Web Services resources](https://docs.aws.amazon.com/general/latest/gr/aws_tagging.html) in the Amazon Web Services General Reference.<br>The KMS key that you use for this operation must be in a compatible key state. For details, see [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide.<br>Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web Services account.<br>Required permissions: [kms:UntagResource](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (key policy)<br>Related operations<br>- CreateKey<br>- ListResourceTags<br>- ReplicateKey<br>- TagResource<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.UntagResource`
- CLI: `aws kms untag-resource`
- boto3: `untag_resource` (client `kms`)
- IAM actions: `kms:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes | length 1..2048 | Identifies the KMS key from which you are removing tags.<br>Specify the key ID or key ARN of the KMS key.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. |
| `TagKeys` | list<string> | yes |  | One or more tag keys. Specify only the tag keys, not the tag values. |

Response: none

Errors: [`InvalidArnException`](shapes-1.md#invalidarnexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TagException`](shapes-1.md#tagexception)

Example from the model (`smithy.api#examples` of `UntagResource`, lines 9911-9921 of the model file, verbatim): To remove tags from a KMS key

```json
          {
            "title": "To remove tags from a KMS key",
            "documentation": "The following example removes tags from a KMS key.",
            "input": {
              "KeyId": "1234abcd-12ab-34cd-56ef-1234567890ab",
              "TagKeys": [
                "Purpose",
                "CostCenter"
              ]
            }
          }
```

### `UpdateAlias`

- Associates an existing KMS alias with a different KMS key. Each alias is associated with only one KMS key at a time, although a KMS key can have multiple aliases. The alias and the KMS key must be in the same Amazon Web Services account and Region.<br>Note:<br>Adding, deleting, or updating an alias can allow or deny permission to the KMS key. For details, see [ABAC for KMS](https://docs.aws.amazon.com/kms/latest/developerguide/abac.html) in the Key Management Service Developer Guide.<br>The current and new KMS key must be the same type (both symmetric or both asymmetric or both HMAC), and they must have the same key usage. This restriction prevents errors in code that uses aliases. If you must assign an alias to a different type of KMS key, use DeleteAlias to delete the old alias and CreateAlias to create a new alias.<br>You cannot use `UpdateAlias` to change an alias name. To change an alias name, use DeleteAlias to delete the old alias and CreateAlias to create a new alias.<br>Because an alias is not a property of a KMS key, you can create, update, and delete the aliases of a KMS key without affecting the KMS key. Also, aliases do not appear in the response from the DescribeKey operation. To get the aliases of all KMS keys in the account, use the ListAliases operation.<br>The KMS key that you use for this operation must be in a compatible key state. For details, see [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide.<br>Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web Services account.<br>Required permissions<br>- [kms:UpdateAlias](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) on the alias (IAM policy).<br>- [kms:UpdateAlias](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) on the current KMS key (key policy).<br>- [kms:UpdateAlias](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) on the new KMS key (key policy).<br>For details, see [Controlling access to aliases](https://docs.aws.amazon.com/kms/latest/developerguide/kms-alias.html#alias-access) in the Key Management Service Developer Guide.<br>Related operations:<br>- CreateAlias<br>- DeleteAlias<br>- ListAliases<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.UpdateAlias`
- CLI: `aws kms update-alias`
- boto3: `update_alias` (client `kms`)
- IAM actions: `kms:UpdateAlias`

Request (`UpdateAliasRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AliasName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9:/_-]+$` | Identifies the alias that is changing its KMS key. This value must begin with `alias/` followed by the alias name, such as `alias/ExampleAlias`. You cannot use `UpdateAlias` to change the alias name.<br>Important:<br>Do not include confidential or sensitive information in this field. This field may be displayed in plaintext in CloudTrail logs and other output. |
| `TargetKeyId` | string | yes | length 1..2048 | Identifies the [customer managed key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#customer-mgn-key) to associate with the alias. You don't have permission to associate an alias with an [Amazon Web Services managed key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-managed-key).<br>The KMS key must be in the same Amazon Web Services account and Region as the alias. Also, the new target KMS key must be the same type as the current target KMS key (both symmetric or both asymmetric or both HMAC) and they must have the same key usage.<br>Specify the key ID or key ARN of the KMS key.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey.<br>To verify that the alias is mapped to the correct KMS key, use ListAliases. |

Response: none

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

Example from the model (`smithy.api#examples` of `UpdateAlias`, lines 9975-9982 of the model file, verbatim): To update an alias

```json
          {
            "title": "To update an alias",
            "documentation": "The following example updates the specified alias to refer to the specified KMS key.",
            "input": {
              "AliasName": "alias/ExampleAlias",
              "TargetKeyId": "1234abcd-12ab-34cd-56ef-1234567890ab"
            }
          }
```

### `UpdateCustomKeyStore`

- Changes the properties of a custom key store. You can use this operation to change the properties of an CloudHSM key store or an external key store.<br>Use the required `CustomKeyStoreId` parameter to identify the custom key store. Use the remaining optional parameters to change its properties. This operation does not return any property values. To verify the updated property values, use the DescribeCustomKeyStores operation.<br>This operation is part of the custom key stores feature in KMS, which combines the convenience and extensive integration of KMS with the isolation and control of a key store that you own and manage.<br>Important:<br>When updating the properties of an external key store, verify that the updated settings connect your key store, via the external key store proxy, to the same external key manager as the previous settings, or to a backup or snapshot of the external key manager with the same cryptographic keys. If the updated connection settings fail, you can fix them and retry, although an extended delay might disrupt Amazon Web Services services. However, if KMS permanently loses its access to cryptographic keys, ciphertext encrypted under those keys is unrecoverable.<br>Note:<br>For external key stores:<br>Some external key managers provide a simpler method for updating an external key store. For details, see your external key manager documentation.<br>When updating an external key store in the KMS console, you can upload a JSON-based proxy configuration file with the desired values. You cannot upload the proxy configuration file to the `UpdateCustomKeyStore` operation. However, you can use the file to help you determine the correct values for the `UpdateCustomKeyStore` parameters.<br>For an CloudHSM key store, you can use this operation to change the custom key store friendly name (`NewCustomKeyStoreName`), to tell KMS about a change to the `kmsuser` crypto user password (`KeyStorePassword`), or to associate the custom key store with a different, but related, CloudHSM cluster (`CloudHsmClusterId`). To update most properties of an CloudHSM key store, the `ConnectionState` of the CloudHSM key store must be `DISCONNECTED`. However, you can update the `CustomKeyStoreName` of an AWS CloudHSM key store when it is in the `CONNECTED` or `DISCONNECTED` state.<br>For an external key store, you can use this operation to change the custom key store friendly name (`NewCustomKeyStoreName`), or to tell KMS about a change to the external key store proxy authentication credentials (`XksProxyAuthenticationCredential`), connection method (`XksProxyConnectivity`), external proxy endpoint (`XksProxyUriEndpoint`) and path (`XksProxyUriPath`). For external key stores with an `XksProxyConnectivity` of `VPC_ENDPOINT_SERVICE`, you can also update the Amazon VPC endpoint service name (`XksProxyVpcEndpointServiceName`). To update most properties of an external key store, the `ConnectionState` of the external key store must be `DISCONNECTED`. However, you can update the `CustomKeyStoreName`, `XksProxyAuthenticationCredential`, and `XksProxyUriPath` of an external key store when it is in the CONNECTED or DISCONNECTED state.<br>If your update requires a `DISCONNECTED` state, before using `UpdateCustomKeyStore`, use the DisconnectCustomKeyStore operation to disconnect the custom key store. After the `UpdateCustomKeyStore` operation completes, use the ConnectCustomKeyStore to reconnect the custom key store. To find the `ConnectionState` of the custom key store, use the DescribeCustomKeyStores operation.<br>Before updating the custom key store, verify that the new values allow KMS to connect the custom key store to its backing key store. For example, before you change the `XksProxyUriPath` value, verify that the external key store proxy is reachable at the new path.<br>If the operation succeeds, it returns a JSON object with no properties.<br>Cross-account use: No. You cannot perform this operation on a custom key store in a different Amazon Web Services account.<br>Required permissions: [kms:UpdateCustomKeyStore](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (IAM policy)<br>Related operations:<br>- ConnectCustomKeyStore<br>- CreateCustomKeyStore<br>- DeleteCustomKeyStore<br>- DescribeCustomKeyStores<br>- DisconnectCustomKeyStore<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.UpdateCustomKeyStore`
- CLI: `aws kms update-custom-key-store`
- boto3: `update_custom_key_store` (client `kms`)
- IAM actions: `kms:UpdateCustomKeyStore`

Request (`UpdateCustomKeyStoreRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomKeyStoreId` | string | yes | length 1..64 | Identifies the custom key store that you want to update. Enter the ID of the custom key store. To find the ID of a custom key store, use the DescribeCustomKeyStores operation. |
| `NewCustomKeyStoreName` | string | no | length 1..256 | Changes the friendly name of the custom key store to the value that you specify. The custom key store name must be unique in the Amazon Web Services account.<br>Important:<br>Do not include confidential or sensitive information in this field. This field may be displayed in plaintext in CloudTrail logs and other output.<br>To change this value, the custom key store can be connected or disconnected. |
| `KeyStorePassword` | string | no | length 7..32; sensitive | Enter the current password of the `kmsuser` crypto user (CU) in the CloudHSM cluster that is associated with the custom key store. This parameter is valid only for custom key stores with a `CustomKeyStoreType` of `AWS_CLOUDHSM`.<br>This parameter tells KMS the current password of the `kmsuser` crypto user (CU). It does not set or change the password of any users in the CloudHSM cluster.<br>To change this value, the CloudHSM key store must be disconnected. |
| `CloudHsmClusterId` | string | no | length 19..24; pattern `^cluster-[2-7a-zA-Z]{11,16}$` | Associates the custom key store with a related CloudHSM cluster. This parameter is valid only for custom key stores with a `CustomKeyStoreType` of `AWS_CLOUDHSM`.<br>Enter the cluster ID of the cluster that you used to create the custom key store or a cluster that shares a backup history and has the same cluster certificate as the original cluster. You cannot use this parameter to associate a custom key store with an unrelated cluster. In addition, the replacement cluster must [fulfill the requirements](https://docs.aws.amazon.com/kms/latest/developerguide/create-keystore.html#before-keystore) for a cluster associated with a custom key store. To view the cluster certificate of a cluster, use the [DescribeClusters](https://docs.aws.amazon.com/cloudhsm/latest/APIReference/API_DescribeClusters.html) operation.<br>To change this value, the CloudHSM key store must be disconnected. |
| `XksProxyUriEndpoint` | string | no | length 10..128; pattern `^https://[a-zA-Z0-9.-]+$` | Changes the URI endpoint that KMS uses to connect to your external key store proxy (XKS proxy). This parameter is valid only for custom key stores with a `CustomKeyStoreType` of `EXTERNAL_KEY_STORE`.<br>For external key stores with an `XksProxyConnectivity` value of `PUBLIC_ENDPOINT`, the protocol must be HTTPS.<br>For external key stores with an `XksProxyConnectivity` value of `VPC_ENDPOINT_SERVICE`, specify `https://` followed by the private DNS name associated with the VPC endpoint service. Each external key store must use a different private DNS name.<br>The combined `XksProxyUriEndpoint` and `XksProxyUriPath` values must be unique in the Amazon Web Services account and Region.<br>To change this value, the external key store must be disconnected. |
| `XksProxyUriPath` | string | no | length 10..128; pattern `^(/[a-zA-Z0-9\/_-]+/kms/xks/v\d{1,2})$\|^(/kms/xks/v\d{1,2})$` | Changes the base path to the proxy APIs for this external key store. To find this value, see the documentation for your external key manager and external key store proxy (XKS proxy). This parameter is valid only for custom key stores with a `CustomKeyStoreType` of `EXTERNAL_KEY_STORE`.<br>The value must start with `/` and must end with `/kms/xks/v1`, where `v1` represents the version of the KMS external key store proxy API. You can include an optional prefix between the required elements such as `/example/kms/xks/v1`.<br>The combined `XksProxyUriEndpoint` and `XksProxyUriPath` values must be unique in the Amazon Web Services account and Region.<br>You can change this value when the external key store is connected or disconnected. |
| `XksProxyVpcEndpointServiceName` | string | no | length 20..64; pattern `^(com\|eu)\.amazonaws\.vpce\.([a-z]+-){2,3}\d+\.vpce-svc-[0-9a-z]+$` | Changes the name that KMS uses to identify the Amazon VPC endpoint service for your external key store proxy (XKS proxy). This parameter is valid when the `CustomKeyStoreType` is `EXTERNAL_KEY_STORE` and the `XksProxyConnectivity` is `VPC_ENDPOINT_SERVICE`.<br>To change this value, the external key store must be disconnected. |
| `XksProxyVpcEndpointServiceOwner` | string | no | length 12..12; pattern `^[0-9]{12}$` | Changes the Amazon Web Services account ID that KMS uses to identify the Amazon VPC endpoint service for your external key store proxy (XKS proxy). This parameter is optional. If not specified, the current Amazon Web Services account ID for the VPC endpoint service will not be updated.<br>To change this value, the external key store must be disconnected. |
| `XksProxyAuthenticationCredential` | [XksProxyAuthenticationCredentialType](shapes-1.md#xksproxyauthenticationcredentialtype) | no |  | Changes the credentials that KMS uses to sign requests to the external key store proxy (XKS proxy). This parameter is valid only for custom key stores with a `CustomKeyStoreType` of `EXTERNAL_KEY_STORE`.<br>You must specify both the `AccessKeyId` and `SecretAccessKey` value in the authentication credential, even if you are only updating one value.<br>This parameter doesn't establish or change your authentication credentials on the proxy. It just tells KMS the credential that you established with your external key store proxy. For example, if you rotate the credential on your external key store proxy, you can use this parameter to update the credential in KMS.<br>You can change this value when the external key store is connected or disconnected. |
| `XksProxyConnectivity` | [XksProxyConnectivityType](shapes-1.md#xksproxyconnectivitytype) | no |  | Changes the connectivity setting for the external key store. To indicate that the external key store proxy uses a Amazon VPC endpoint service to communicate with KMS, specify `VPC_ENDPOINT_SERVICE`. Otherwise, specify `PUBLIC_ENDPOINT`.<br>If you change the `XksProxyConnectivity` to `VPC_ENDPOINT_SERVICE`, you must also change the `XksProxyUriEndpoint` and add an `XksProxyVpcEndpointServiceName` value.<br>If you change the `XksProxyConnectivity` to `PUBLIC_ENDPOINT`, you must also change the `XksProxyUriEndpoint` and specify a null or empty string for the `XksProxyVpcEndpointServiceName` value.<br>To change this value, the external key store must be disconnected. |

Response (`UpdateCustomKeyStoreResponse`):

(no members)

Errors: [`CloudHsmClusterInvalidConfigurationException`](shapes-1.md#cloudhsmclusterinvalidconfigurationexception), [`CloudHsmClusterNotActiveException`](shapes-1.md#cloudhsmclusternotactiveexception), [`CloudHsmClusterNotFoundException`](shapes-1.md#cloudhsmclusternotfoundexception), [`CloudHsmClusterNotRelatedException`](shapes-1.md#cloudhsmclusternotrelatedexception), [`CustomKeyStoreInvalidStateException`](shapes-1.md#customkeystoreinvalidstateexception), [`CustomKeyStoreNameInUseException`](shapes-1.md#customkeystorenameinuseexception), [`CustomKeyStoreNotFoundException`](shapes-1.md#customkeystorenotfoundexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`XksProxyIncorrectAuthenticationCredentialException`](shapes-1.md#xksproxyincorrectauthenticationcredentialexception), [`XksProxyInvalidConfigurationException`](shapes-1.md#xksproxyinvalidconfigurationexception), [`XksProxyInvalidResponseException`](shapes-1.md#xksproxyinvalidresponseexception), [`XksProxyUriEndpointInUseException`](shapes-1.md#xksproxyuriendpointinuseexception), [`XksProxyUriInUseException`](shapes-1.md#xksproxyuriinuseexception), [`XksProxyUriUnreachableException`](shapes-1.md#xksproxyuriunreachableexception), [`XksProxyVpcEndpointServiceInUseException`](shapes-1.md#xksproxyvpcendpointserviceinuseexception), [`XksProxyVpcEndpointServiceInvalidConfigurationException`](shapes-1.md#xksproxyvpcendpointserviceinvalidconfigurationexception), [`XksProxyVpcEndpointServiceNotFoundException`](shapes-1.md#xksproxyvpcendpointservicenotfoundexception)

Example from the model (`smithy.api#examples` of `UpdateCustomKeyStore`, lines 10072-10080 of the model file, verbatim): To edit the friendly name of a custom key store

```json
          {
            "title": "To edit the friendly name of a custom key store",
            "documentation": "This example changes the friendly name of the AWS KMS custom key store to the name that you specify. This operation does not return any data. To verify that the operation worked, use the DescribeCustomKeyStores operation.",
            "input": {
              "CustomKeyStoreId": "cks-1234567890abcdef0",
              "NewCustomKeyStoreName": "DevelopmentKeys"
            },
            "output": {}
          },
```

Example from the model (`smithy.api#examples` of `UpdateCustomKeyStore`, lines 10090-10100 of the model file, verbatim): To update the proxy connectivity of an external key store to VPC_ENDPOINT_SERVICE

```json
          {
            "title": "To update the proxy connectivity of an external key store to VPC_ENDPOINT_SERVICE",
            "documentation": "To change the external key store proxy connectivity option from public endpoint connectivity to VPC endpoint service connectivity, in addition to changing the <code>XksProxyConnectivity</code> value, you must change the <code>XksProxyUriEndpoint</code> value to reflect the private DNS name associated with the VPC endpoint service. You must also add an <code>XksProxyVpcEndpointServiceName</code> value.",
            "input": {
              "CustomKeyStoreId": "cks-1234567890abcdef0",
              "XksProxyConnectivity": "VPC_ENDPOINT_SERVICE",
              "XksProxyUriEndpoint": "https://myproxy-private.xks.example.com",
              "XksProxyVpcEndpointServiceName": "com.amazonaws.vpce.us-east-1.vpce-svc-example"
            },
            "output": {}
          },
```

Example from the model (`smithy.api#examples` of `UpdateCustomKeyStore`, lines 10101-10109 of the model file, verbatim): To edit the proxy URI path of an external key store.

```json
          {
            "title": "To edit the proxy URI path of an external key store.",
            "documentation": "This example updates the proxy URI path for an external key store",
            "input": {
              "CustomKeyStoreId": "cks-1234567890abcdef0",
              "XksProxyUriPath": "/new-path/kms/xks/v1"
            },
            "output": {}
          },
```

Example from the model (`smithy.api#examples` of `UpdateCustomKeyStore`, lines 10110-10118 of the model file, verbatim): To associate the custom key store with a different, but related, AWS CloudHSM cluster.

```json
          {
            "title": "To associate the custom key store with a different, but related, AWS CloudHSM cluster.",
            "documentation": "This example changes the AWS CloudHSM cluster that is associated with an AWS CloudHSM key store to a related cluster, such as a different backup of the same cluster. This operation does not return any data. To verify that the operation worked, use the DescribeCustomKeyStores operation.",
            "input": {
              "CustomKeyStoreId": "cks-1234567890abcdef0",
              "CloudHsmClusterId": "cluster-234abcdefABC"
            },
            "output": {}
          }
```

### `UpdateKeyDescription`

- Updates the description of a KMS key. To see the description of a KMS key, use DescribeKey.<br>The KMS key that you use for this operation must be in a compatible key state. For details, see [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide.<br>Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web Services account.<br>Required permissions: [kms:UpdateKeyDescription](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (key policy)<br>Related operations<br>- CreateKey<br>- DescribeKey<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.UpdateKeyDescription`
- CLI: `aws kms update-key-description`
- boto3: `update_key_description` (client `kms`)
- IAM actions: `kms:UpdateKeyDescription`

Request (`UpdateKeyDescriptionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes | length 1..2048 | Updates the description of the specified KMS key.<br>Specify the key ID or key ARN of the KMS key.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. |
| `Description` | string | yes | length 0..8192 | New description for the KMS key.<br>Important:<br>Do not include confidential or sensitive information in this field. This field may be displayed in plaintext in CloudTrail logs and other output. |

Response: none

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`NotFoundException`](shapes-1.md#notfoundexception)

Example from the model (`smithy.api#examples` of `UpdateKeyDescription`, lines 10226-10233 of the model file, verbatim): To update the description of a KMS key

```json
          {
            "title": "To update the description of a KMS key",
            "documentation": "The following example updates the description of the specified KMS key.",
            "input": {
              "KeyId": "1234abcd-12ab-34cd-56ef-1234567890ab",
              "Description": "Example description that indicates the intended use of this KMS key."
            }
          }
```

### `UpdatePrimaryRegion`

- Changes the primary key of a multi-Region key.<br>This operation changes the replica key in the specified Region to a primary key and changes the former primary key to a replica key. For example, suppose you have a primary key in `us-east-1` and a replica key in `eu-west-2`. If you run `UpdatePrimaryRegion` with a `PrimaryRegion` value of `eu-west-2`, the primary key is now the key in `eu-west-2`, and the key in `us-east-1` becomes a replica key. For details, see [Change the primary key in a set of multi-Region keys](https://docs.aws.amazon.com/kms/latest/developerguide/multi-region-update.html) in the Key Management Service Developer Guide.<br>This operation supports multi-Region keys, an KMS feature that lets you create multiple interoperable KMS keys in different Amazon Web Services Regions. Because these KMS keys have the same key ID, key material, and other metadata, you can use them interchangeably to encrypt data in one Amazon Web Services Region and decrypt it in a different Amazon Web Services Region without re-encrypting the data or making a cross-Region call. For more information about multi-Region keys, see [Multi-Region keys in KMS](https://docs.aws.amazon.com/kms/latest/developerguide/multi-region-keys-overview.html) in the Key Management Service Developer Guide.<br>The primary key of a multi-Region key is the source for properties that are always shared by primary and replica keys, including the key material, [key ID](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-id), [key spec](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-spec), [key usage](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-usage), [key material origin](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-origin), and [automatic key rotation](https://docs.aws.amazon.com/kms/latest/developerguide/rotate-keys.html). It's the only key that can be replicated. You cannot [delete the primary key](https://docs.aws.amazon.com/kms/latest/APIReference/API_ScheduleKeyDeletion.html) until all replica keys are deleted.<br>The key ID and primary Region that you specify uniquely identify the replica key that will become the primary key. The primary Region must already have a replica key. This operation does not create a KMS key in the specified Region. To find the replica keys, use the DescribeKey operation on the primary key or any replica key. To create a replica key, use the ReplicateKey operation.<br>You can run this operation while using the affected multi-Region keys in cryptographic operations. This operation should not delay, interrupt, or cause failures in cryptographic operations.<br>Even after this operation completes, the process of updating the primary Region might still be in progress for a few more seconds. Operations such as `DescribeKey` might display both the old and new primary keys as replicas. The old and new primary keys have a transient key state of `Updating`. The original key state is restored when the update is complete. While the key state is `Updating`, you can use the keys in cryptographic operations, but you cannot replicate the new primary key or perform certain management operations, such as enabling or disabling these keys. For details about the `Updating` key state, see [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide.<br>This operation does not return any output. To verify that primary key is changed, use the DescribeKey operation.<br>Cross-account use: No. You cannot use this operation in a different Amazon Web Services account.<br>Required permissions:<br>- `kms:UpdatePrimaryRegion` on the current primary key (in the primary key's Region). Include this permission primary key's key policy.<br>- `kms:UpdatePrimaryRegion` on the current replica key (in the replica key's Region). Include this permission in the replica key's key policy.<br>Related operations<br>- CreateKey<br>- ReplicateKey<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.UpdatePrimaryRegion`
- CLI: `aws kms update-primary-region`
- boto3: `update_primary_region` (client `kms`)
- IAM actions: `kms:UpdatePrimaryRegion`

Request (`UpdatePrimaryRegionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes | length 1..2048 | Identifies the current primary key. When the operation completes, this KMS key will be a replica key.<br>Specify the key ID or key ARN of a multi-Region primary key.<br>For example:<br>- Key ID: `mrk-1234abcd12ab34cd56ef1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/mrk-1234abcd12ab34cd56ef1234567890ab`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. |
| `PrimaryRegion` | string | yes | length 1..32; pattern `^([a-z]+-){2,3}\d+$` | The Amazon Web Services Region of the new primary key. Enter the Region ID, such as `us-east-1` or `ap-southeast-2`. There must be an existing replica key in this Region.<br>When the operation completes, the multi-Region key in this Region will be the primary key. |

Response: none

Errors: [`DisabledException`](shapes-1.md#disabledexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

Example from the model (`smithy.api#examples` of `UpdatePrimaryRegion`, lines 10290-10297 of the model file, verbatim): To update the primary Region of a multi-Region KMS key

```json
          {
            "title": "To update the primary Region of a multi-Region KMS key",
            "documentation": "The following UpdatePrimaryRegion example changes the multi-Region replica key in the eu-central-1 Region to the primary key. The current primary key in the us-west-1 Region becomes a replica key. \n\nThe KeyId parameter identifies the current primary key in the us-west-1 Region. The PrimaryRegion parameter indicates the Region of the replica key that will become the new primary key.\n\nThis operation does not return any output. To verify that primary key is changed, use the DescribeKey operation.",
            "input": {
              "KeyId": "arn:aws:kms:us-west-1:111122223333:key/mrk-1234abcd12ab34cd56ef1234567890ab",
              "PrimaryRegion": "eu-central-1"
            }
          }
```

### `Verify`

- Verifies a digital signature that was generated by the Sign operation.<br>Verification confirms that an authorized user signed the message with the specified KMS key and signing algorithm, and the message hasn't changed since it was signed. If the signature is verified, the value of the `SignatureValid` field in the response is `True`. If the signature verification fails, the `Verify` operation fails with an `KMSInvalidSignatureException` exception.<br>A digital signature is generated by using the private key in an asymmetric KMS key. The signature is verified by using the public key in the same asymmetric KMS key. For information about asymmetric KMS keys, see [Asymmetric KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/symmetric-asymmetric.html) in the Key Management Service Developer Guide.<br>To use the `Verify` operation, specify the same asymmetric KMS key, message, and signing algorithm that were used to produce the signature. The message type does not need to be the same as the one used for signing, but it must indicate whether the value of the `Message` parameter should be hashed as part of the verification process.<br>You can also verify the digital signature by using the public key of the KMS key outside of KMS. Use the GetPublicKey operation to download the public key in the asymmetric KMS key and then use the public key to verify the signature outside of KMS. The advantage of using the `Verify` operation is that it is performed within KMS. As a result, it's easy to call, the operation is performed within the FIPS boundary, it is logged in CloudTrail, and you can use key policy and IAM policy to determine who is authorized to use the KMS key to verify signatures.<br>To verify a signature outside of KMS with an SM2 public key (China Regions only), you must specify the distinguishing ID. By default, KMS uses `1234567812345678` as the distinguishing ID. For more information, see [Offline verification with SM2 key pairs](https://docs.aws.amazon.com/kms/latest/developerguide/offline-operations.html#key-spec-sm-offline-verification).<br>The KMS key that you use for this operation must be in a compatible key state. For details, see [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide.<br>Cross-account use: Yes. To perform this operation with a KMS key in a different Amazon Web Services account, specify the key ARN or alias ARN in the value of the `KeyId` parameter.<br>Required permissions: [kms:Verify](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (key policy)<br>Related operations: Sign<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.Verify`
- CLI: `aws kms verify`
- boto3: `verify` (client `kms`)
- IAM actions: `kms:Verify`

Request (`VerifyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes | length 1..2048 | Identifies the asymmetric KMS key that will be used to verify the signature. This must be the same KMS key that was used to generate the signature. If you specify a different KMS key, the signature verification fails.<br>To specify a KMS key, use its key ID, key ARN, alias name, or alias ARN. When using an alias name, prefix it with `"alias/"`. To specify a KMS key in a different Amazon Web Services account, you must use the key ARN or alias ARN.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Alias name: `alias/ExampleAlias`<br>- Alias ARN: `arn:aws:kms:us-east-2:111122223333:alias/ExampleAlias`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. To get the alias name and alias ARN, use ListAliases. |
| `Message` | blob | yes | length 1..4096; sensitive | Specifies the message that was signed. You can submit a raw message of up to 4096 bytes, or a hash digest of the message. If you submit a digest, use the `MessageType` parameter with a value of `DIGEST`, or `PRE_HASH` for ED25519_PH_SHA_512.<br>If the message specified here is different from the message that was signed, the signature verification fails. A message and its hash digest are considered to be the same message. |
| `MessageType` | [MessageType](shapes-1.md#messagetype) | no |  | Tells KMS whether the value of the `Message` parameter should be hashed as part of the signing algorithm. Use `RAW` for unhashed messages; use `DIGEST` for message digests, which are already hashed; use `EXTERNAL_MU` for 64-byte representative μ used in ML-DSA signing as defined in NIST FIPS 204 Section 6.2; use `PRE_HASH` for the 64-byte SHA-512 digest of a message used in ED25519_PH_SHA_512 (HashEdDSA) signing as defined in NIST FIPS 186-5 Section 7.8.<br>When the value of `MessageType` is `RAW`, KMS uses the standard signing algorithm, which begins with a hash function. When the value is `DIGEST`, KMS skips the hashing step in the signing algorithm. When the value is `EXTERNAL_MU` KMS skips the concatenated hashing of the public key hash and the message done in the ML-DSA signing algorithm. When the value is `PRE_HASH`, KMS skips the SHA-512 hash of the message done in the HashEdDSA signing algorithm.<br>Important:<br>Use the `DIGEST`, `EXTERNAL_MU`, or `PRE_HASH` value only when the value of the `Message` parameter is a message digest. If you use the `DIGEST` value with an unhashed message, the security of the signing operation can be compromised.<br>When using ECC_NIST_EDWARDS25519 KMS keys:<br>- The ED25519_SHA_512 signing algorithm requires `MessageType:RAW`.<br>- The ED25519_PH_SHA_512 signing algorithm accepts `MessageType:RAW` for a full message and `MessageType:PRE_HASH` for the 64-byte SHA-512 digest of a message. Both verify the same standard HashEdDSA signature. Use `PRE_HASH` to verify signatures over messages larger than 4096 bytes.<br>Important:<br>When you specify the ED25519_PH_SHA_512 signing algorithm with `MessageType:DIGEST`, KMS still performs the SHA-512 prehash described in [Step 1 of Section 7.8.1 in FIPS 186-5](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.186-5.pdf#page=39). This means the input is hashed twice: once by you and once by KMS. To verify a signature over a SHA-512 digest without hashing it again, use `MessageType:PRE_HASH`.<br>When the value of `MessageType` is `DIGEST`, the length of the `Message` value must match the length of hashed messages for the specified signing algorithm.<br>When the value of `MessageType` is `EXTERNAL_MU` the length of the `Message` value must be 64 bytes.<br>When the value of `MessageType` is `PRE_HASH`, the signing algorithm must be ED25519_PH_SHA_512 and the length of the `Message` value must be 64 bytes. In the China Regions, ED25519_PH_SHA_512 supports only `MessageType:DIGEST`. `RAW` and `PRE_HASH` are not available.<br>You can submit a message digest and omit the `MessageType` or specify `RAW` so the digest is hashed again while signing. However, if the signed message is hashed once while signing, but twice while verifying, verification fails, even when the message hasn't changed.<br>The hashing algorithm that `Verify` uses is based on the `SigningAlgorithm` value.<br>- Signing algorithms that end in SHA_256 use the SHA_256 hashing algorithm.<br>- Signing algorithms that end in SHA_384 use the SHA_384 hashing algorithm.<br>- Signing algorithms that end in SHA_512 use the SHA_512 hashing algorithm.<br>- Signing algorithms that end in SHAKE_256 use the SHAKE_256 hashing algorithm.<br>- SM2DSA uses the SM3 hashing algorithm. For details, see [Offline verification with SM2 key pairs](https://docs.aws.amazon.com/kms/latest/developerguide/offline-operations.html#key-spec-sm-offline-verification). |
| `Signature` | blob | yes | length 1..6144 | The signature that the `Sign` operation generated. |
| `SigningAlgorithm` | [SigningAlgorithmSpec](shapes-1.md#signingalgorithmspec) | yes |  | The signing algorithm that was used to sign the message. If you submit a different algorithm, the signature verification fails. |
| `GrantTokens` | list<string> | no | length 0..10 | A list of grant tokens.<br>Use a grant token when your permission to call this operation comes from a new grant that has not yet achieved eventual consistency. For more information, see [Grant token](https://docs.aws.amazon.com/kms/latest/developerguide/grants.html#grant_token) and [Using a grant token](https://docs.aws.amazon.com/kms/latest/developerguide/using-grant-token.html) in the Key Management Service Developer Guide. |
| `DryRun` | boolean | no |  | Checks if your request will succeed. `DryRun` is an optional parameter.<br>To learn more about how to use this parameter, see [Testing your permissions](https://docs.aws.amazon.com/kms/latest/developerguide/testing-permissions.html) in the Key Management Service Developer Guide. |

Response (`VerifyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `KeyId` | string | length 1..2048 | The Amazon Resource Name ([key ARN](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-ARN)) of the asymmetric KMS key that was used to verify the signature. |
| `SignatureValid` | boolean | model default `false` | A Boolean value that indicates whether the signature was verified. A value of `True` indicates that the `Signature` was produced by signing the `Message` with the specified `KeyID` and `SigningAlgorithm.` If the signature is not verified, the `Verify` operation fails with a `KMSInvalidSignatureException` exception. |
| `SigningAlgorithm` | [SigningAlgorithmSpec](shapes-1.md#signingalgorithmspec) |  | The signing algorithm that was used to verify the signature. |

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`DisabledException`](shapes-1.md#disabledexception), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`InvalidGrantTokenException`](shapes-1.md#invalidgranttokenexception), [`InvalidKeyUsageException`](shapes-1.md#invalidkeyusageexception), [`KeyUnavailableException`](shapes-1.md#keyunavailableexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidSignatureException`](shapes-1.md#kmsinvalidsignatureexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`NotFoundException`](shapes-1.md#notfoundexception)

Example from the model (`smithy.api#examples` of `Verify`, lines 10366-10381 of the model file, verbatim): To use an asymmetric KMS key to verify a digital signature

```json
          {
            "title": "To use an asymmetric KMS key to verify a digital signature",
            "documentation": "This operation uses the public key in an elliptic curve (ECC) asymmetric key to verify a digital signature within AWS KMS.",
            "input": {
              "KeyId": "alias/ECC_signing_key",
              "Message": "<message to be verified>",
              "MessageType": "RAW",
              "Signature": "<binary data>",
              "SigningAlgorithm": "ECDSA_SHA_384"
            },
            "output": {
              "KeyId": "arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab",
              "SignatureValid": true,
              "SigningAlgorithm": "ECDSA_SHA_384"
            }
          },
```

Example from the model (`smithy.api#examples` of `Verify`, lines 10382-10397 of the model file, verbatim): To use an asymmetric KMS key to verify a digital signature on a message digest

```json
          {
            "title": "To use an asymmetric KMS key to verify a digital signature on a message digest",
            "documentation": "This operation uses the public key in an RSA asymmetric signing key pair to verify the digital signature of a message digest. Hashing a message into a digest before sending it to KMS lets you verify messages that exceed the 4096-byte message size limit. To indicate that the value of Message is a digest, use the MessageType parameter ",
            "input": {
              "KeyId": "arn:aws:kms:us-east-2:111122223333:key/0987dcba-09fe-87dc-65ba-ab0987654321",
              "Message": "<message digest to be verified>",
              "MessageType": "DIGEST",
              "Signature": "<binary data>",
              "SigningAlgorithm": "RSASSA_PSS_SHA_512"
            },
            "output": {
              "KeyId": "arn:aws:kms:us-east-2:111122223333:key/0987dcba-09fe-87dc-65ba-ab0987654321",
              "SignatureValid": true,
              "SigningAlgorithm": "RSASSA_PSS_SHA_512"
            }
          }
```

### `VerifyMac`

- Verifies the hash-based message authentication code (HMAC) for a specified message, HMAC KMS key, and MAC algorithm. To verify the HMAC, `VerifyMac` computes an HMAC using the message, HMAC KMS key, and MAC algorithm that you specify, and compares the computed HMAC to the HMAC that you specify. If the HMACs are identical, the verification succeeds; otherwise, it fails. Verification indicates that the message hasn't changed since the HMAC was calculated, and the specified key was used to generate and verify the HMAC.<br>HMAC KMS keys and the HMAC algorithms that KMS uses conform to industry standards defined in [RFC 2104](https://datatracker.ietf.org/doc/html/rfc2104).<br>This operation is part of KMS support for HMAC KMS keys. For details, see [HMAC keys in KMS](https://docs.aws.amazon.com/kms/latest/developerguide/hmac.html) in the Key Management Service Developer Guide.<br>The KMS key that you use for this operation must be in a compatible key state. For details, see [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide.<br>Cross-account use: Yes. To perform this operation with a KMS key in a different Amazon Web Services account, specify the key ARN or alias ARN in the value of the `KeyId` parameter.<br>Required permissions: [kms:VerifyMac](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (key policy)<br>Related operations: GenerateMac<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.VerifyMac`
- CLI: `aws kms verify-mac`
- boto3: `verify_mac` (client `kms`)
- IAM actions: `kms:VerifyMac`

Request (`VerifyMacRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | blob | yes | length 1..4096; sensitive | The message that will be used in the verification. Enter the same message that was used to generate the HMAC.<br>GenerateMac and `VerifyMac` do not provide special handling for message digests. If you generated an HMAC for a hash digest of a message, you must verify the HMAC for the same hash digest. |
| `KeyId` | string | yes | length 1..2048 | The KMS key that will be used in the verification.<br>Enter a key ID of the KMS key that was used to generate the HMAC. If you identify a different KMS key, the `VerifyMac` operation fails. |
| `MacAlgorithm` | [MacAlgorithmSpec](shapes-1.md#macalgorithmspec) | yes |  | The MAC algorithm that will be used in the verification. Enter the same MAC algorithm that was used to compute the HMAC. This algorithm must be supported by the HMAC KMS key identified by the `KeyId` parameter. |
| `Mac` | blob | yes | length 1..6144 | The HMAC to verify. Enter the HMAC that was generated by the GenerateMac operation when you specified the same message, HMAC KMS key, and MAC algorithm as the values specified in this request. |
| `GrantTokens` | list<string> | no | length 0..10 | A list of grant tokens.<br>Use a grant token when your permission to call this operation comes from a new grant that has not yet achieved eventual consistency. For more information, see [Grant token](https://docs.aws.amazon.com/kms/latest/developerguide/grants.html#grant_token) and [Using a grant token](https://docs.aws.amazon.com/kms/latest/developerguide/using-grant-token.html) in the Key Management Service Developer Guide. |
| `DryRun` | boolean | no |  | Checks if your request will succeed. `DryRun` is an optional parameter.<br>To learn more about how to use this parameter, see [Testing your permissions](https://docs.aws.amazon.com/kms/latest/developerguide/testing-permissions.html) in the Key Management Service Developer Guide. |

Response (`VerifyMacResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `KeyId` | string | length 1..2048 | The HMAC KMS key used in the verification. |
| `MacValid` | boolean | model default `false` | A Boolean value that indicates whether the HMAC was verified. A value of `True` indicates that the HMAC (`Mac`) was generated with the specified `Message`, HMAC KMS key (`KeyID`) and `MacAlgorithm.`.<br>If the HMAC is not verified, the `VerifyMac` operation fails with a `KMSInvalidMacException` exception. This exception indicates that one or more of the inputs changed since the HMAC was computed. |
| `MacAlgorithm` | [MacAlgorithmSpec](shapes-1.md#macalgorithmspec) |  | The MAC algorithm used in the verification. |

Errors: [`DisabledException`](shapes-1.md#disabledexception), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`InvalidGrantTokenException`](shapes-1.md#invalidgranttokenexception), [`InvalidKeyUsageException`](shapes-1.md#invalidkeyusageexception), [`KeyUnavailableException`](shapes-1.md#keyunavailableexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidMacException`](shapes-1.md#kmsinvalidmacexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`NotFoundException`](shapes-1.md#notfoundexception)

Example from the model (`smithy.api#examples` of `VerifyMac`, lines 10441-10455 of the model file, verbatim): To verify an HMAC

```json
          {
            "title": "To verify an HMAC",
            "documentation": "This example verifies an HMAC for a particular message, HMAC KMS keys, and MAC algorithm. A value of 'true' in the MacValid value in the response indicates that the HMAC is valid.",
            "input": {
              "Message": "Hello World",
              "KeyId": "1234abcd-12ab-34cd-56ef-1234567890ab",
              "MacAlgorithm": "HMAC_SHA_384",
              "Mac": "<HMAC_TAG>"
            },
            "output": {
              "KeyId": "arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab",
              "MacValid": true,
              "MacAlgorithm": "HMAC_SHA_384"
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/kms/service/2014-11-01/kms-2014-11-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_kms.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/kms/2014-11-01/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 1 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/kms/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
