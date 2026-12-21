---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/secrets-manager/service/2017-10-17/secrets-manager-2017-10-17.json
---

# AWS Secrets Manager operations (secrets-manager)

## Signature / Usage

Operations of `secrets-manager` (sdkId `Secrets Manager`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AssociateCrossAccountReplica`

- Links a primary secret in your account to a replica secret in a different Amazon Web Services account and starts replication to this replica. The replica secret must already exist in the other Amazon Web Services account. Create the replica with CreateSecret and set its `CrossAccountPrimaryARN` field set to this primary secret's ARN. When you call AssociateCrossAccountReplica, Secrets Manager calls AcceptCrossAccountReplication on the replica secret on your behalf.<br>The primary and replica secrets must be in the same Amazon Web Services Region and partition, and you must call this operation from the account that owns the primary secret. A primary secret can have at most one cross-account replica. This operation is idempotent, so you can call it again for the same replica to repair replication. If the association fails, Secrets Manager does not modify either the primary or replica secret.<br>Secrets Manager generates a CloudTrail log entry when you call this action. Do not include sensitive information in request parameters because it might be logged. For more information, see [Logging Secrets Manager events with CloudTrail](https://docs.aws.amazon.com/secretsmanager/latest/userguide/retrieve-ct-entries.html).<br>Required permissions: `secretsmanager:AssociateCrossAccountReplica`, `secretsmanager:GetSecretValue` on the primary secret, and `secretsmanager:AcceptCrossAccountReplication` on the replica secret. You must also have `kms:Decrypt` permission for the Key Management Service (KMS) key that encrypts the primary secret, and `kms:Encrypt` permission for the Amazon Web Services KMS key that encrypts the replica secret. If you supply `ReplicationRoleARN`, you also need `iam:PassRole` for that role. For more information, see [IAM policy actions for Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/reference_iam-permissions.html#reference_iam-permissions_actions) and [Authentication and access control in Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access.html).
- HTTP: `POST /` with `X-Amz-Target: secretsmanager.AssociateCrossAccountReplica`
- CLI: `aws secretsmanager associate-cross-account-replica`
- boto3: `associate_cross_account_replica` (client `secretsmanager`)
- IAM actions: `secretsmanager:AssociateCrossAccountReplica`, `secretsmanager:GetSecretValue`, `iam:PassRole`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `secretsmanager:AcceptCrossAccountReplication`, `kms:Decrypt`, `kms:Encrypt`

Request (`AssociateCrossAccountReplicaRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretId` | string | yes | length 1..2048 | The ARN or name of the primary secret in your account to replicate.<br>For an ARN, we recommend that you specify a complete ARN rather than a partial ARN. See [Finding a secret from a partial ARN](https://docs.aws.amazon.com/secretsmanager/latest/userguide/troubleshoot.html#ARN_secretnamehyphen). |
| `CrossAccountReplicaARN` | string | yes | length 20..2048 | The ARN of the replica secret in the other Amazon Web Services account. The replica secret must be in the same Region and partition as the primary secret. Additionally, the replica account owner must have created the replica secret as a cross-account replica of the primary secret. For more information see CreateSecret. |
| `ReplicaRestriction` | [ReplicaRestrictionType](shapes-1.md#replicarestrictiontype) | no |  | Whether the replica account must belong to the same Amazon Web Services organization as the primary account:<br>- `SameOrg`, which requires the replica account to be in the same organization as the primary account. This is the default.<br>- `NoRestriction`, which allows the replica account to be in any organization. |
| `ReplicationRoleARN` | string | no | length 20..2048 | The ARN of an IAM role in the primary account that Secrets Manager assumes to perform replication. If you don't include this field, Secrets Manager replicates using the credentials of caller who updates the primary secret. For more information, see [Cross-account replication permissions](https://docs.aws.amazon.com/secretsmanager/latest/userguide/cross-account-replicate-permissions.html). |

Response (`AssociateCrossAccountReplicaResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ARN` | string | length 20..2048 | The ARN of the primary secret. |
| `CrossAccountReplicaARN` | string | length 20..2048 | The ARN of the replica secret in the other account. |
| `ReplicationStatus` | [StatusType](shapes-1.md#statustype) |  | The status of replication to the replica secret. Possible values:<br>- `InSync`, which indicates that replication to the replica completed successfully and the replica is up to date.<br>- `Failed`, which indicates that replication to the replica did not succeed.<br>- `InProgress`, which indicates that Secrets Manager is replicating to the replica.<br>- `Pending`, which indicates that replication has not yet started.<br>- `Detached`, which indicates that primary secret is no longer linked to the replica secret. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `AssociateCrossAccountReplica`, lines 103-115 of the model file, verbatim): To replicate a secret to another account

```json
          {
            "title": "To replicate a secret to another account",
            "documentation": "The following example links a primary secret to a replica secret in another AWS account and starts replication. The replica secret was previously created in the other account using CreateSecret with the CrossAccountPrimaryARN set to this primary secret.",
            "input": {
              "SecretId": "MyTestDatabaseSecret",
              "CrossAccountReplicaARN": "arn:aws:secretsmanager:us-west-2:222222222222:secret:MyReplicaSecret-a1b2c3"
            },
            "output": {
              "ARN": "arn:aws:secretsmanager:us-west-2:123456789012:secret:MyTestDatabaseSecret-a1b2c3",
              "CrossAccountReplicaARN": "arn:aws:secretsmanager:us-west-2:222222222222:secret:MyReplicaSecret-a1b2c3",
              "ReplicationStatus": "InProgress"
            }
          }
```

### `BatchGetSecretValue`

- Retrieves the contents of the encrypted fields `SecretString` or `SecretBinary` for up to 20 secrets. To retrieve a single secret, call GetSecretValue.<br>To choose which secrets to retrieve, you can specify a list of secrets by name or ARN, or you can use filters. If Secrets Manager encounters errors such as `AccessDeniedException` while attempting to retrieve any of the secrets, you can see the errors in `Errors` in the response.<br>Secrets Manager generates CloudTrail `GetSecretValue` log entries for each secret you request when you call this action. Do not include sensitive information in request parameters because it might be logged. For more information, see [Logging Secrets Manager events with CloudTrail](https://docs.aws.amazon.com/secretsmanager/latest/userguide/retrieve-ct-entries.html).<br>Required permissions: `secretsmanager:BatchGetSecretValue`, and you must have `secretsmanager:GetSecretValue` for each secret. If you use filters, you must also have `secretsmanager:ListSecrets`. If the secrets are encrypted using customer-managed keys instead of the Amazon Web Services managed key `aws/secretsmanager`, then you also need `kms:Decrypt` permissions for the keys. For more information, see [IAM policy actions for Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/reference_iam-permissions.html#reference_iam-permissions_actions) and [Authentication and access control in Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access.html).
- HTTP: `POST /` with `X-Amz-Target: secretsmanager.BatchGetSecretValue`
- CLI: `aws secretsmanager batch-get-secret-value`
- boto3: `batch_get_secret_value` (client `secretsmanager`)
- IAM actions: `secretsmanager:BatchGetSecretValue`, `secretsmanager:GetSecretValue`, `secretsmanager:ListSecrets`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `kms:Decrypt`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`BatchGetSecretValueRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretIdList` | list<string> | no | length 1..20 | The ARN or names of the secrets to retrieve. You must include `Filters` or `SecretIdList`, but not both. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no | length 0..10 | The filters to choose which secrets to retrieve. You must include `Filters` or `SecretIdList`, but not both. |
| `MaxResults` | integer | no | range 1..20 | The number of results to include in the response.<br>If there are more results available, in the response, Secrets Manager includes `NextToken`. To get the next results, call `BatchGetSecretValue` again with the value from `NextToken`. To use this parameter, you must also use the `Filters` parameter. |
| `NextToken` | string | no | length 1..4096 | A token that indicates where the output should continue from, if a previous call did not show all results. To get the next results, call `BatchGetSecretValue` again with this value. |

Response (`BatchGetSecretValueResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SecretValues` | list<[SecretValueEntry](shapes-1.md#secretvalueentry)> |  | A list of secret values. |
| `NextToken` | string | length 1..4096 | Secrets Manager includes this value if there's more output available than what is included in the current response. This can occur even when the response includes no values at all, such as when you ask for a filtered view of a long list. To get the next results, call `BatchGetSecretValue` again with this value. |
| `Errors` | list<[APIErrorType](shapes-1.md#apierrortype)> |  | A list of errors Secrets Manager encountered while attempting to retrieve individual secrets. |

Errors: [`DecryptionFailure`](shapes-1.md#decryptionfailure), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `CancelRotateSecret`

- Turns off automatic rotation, and if a rotation is currently in progress, cancels the rotation.<br>If you cancel a rotation in progress, it can leave the `VersionStage` labels in an unexpected state. You might need to remove the staging label `AWSPENDING` from the partially created version. You also need to determine whether to roll back to the previous version of the secret by moving the staging label `AWSCURRENT` to the version that has `AWSPENDING`. To determine which version has a specific staging label, call DescribeSecret. Then use UpdateSecretVersionStage to change staging labels. For more information, see [How rotation works](https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotate-secrets_how.html).<br>To turn on automatic rotation again, call RotateSecret.<br>Secrets Manager generates a CloudTrail log entry when you call this action. Do not include sensitive information in request parameters because it might be logged. For more information, see [Logging Secrets Manager events with CloudTrail](https://docs.aws.amazon.com/secretsmanager/latest/userguide/retrieve-ct-entries.html).<br>Required permissions: `secretsmanager:CancelRotateSecret`. For more information, see [IAM policy actions for Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/reference_iam-permissions.html#reference_iam-permissions_actions) and [Authentication and access control in Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access.html).
- HTTP: `POST /` with `X-Amz-Target: secretsmanager.CancelRotateSecret`
- CLI: `aws secretsmanager cancel-rotate-secret`
- boto3: `cancel_rotate_secret` (client `secretsmanager`)
- IAM actions: `secretsmanager:CancelRotateSecret`

Request (`CancelRotateSecretRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretId` | string | yes | length 1..2048 | The ARN or name of the secret.<br>For an ARN, we recommend that you specify a complete ARN rather than a partial ARN. See [Finding a secret from a partial ARN](https://docs.aws.amazon.com/secretsmanager/latest/userguide/troubleshoot.html#ARN_secretnamehyphen). |

Response (`CancelRotateSecretResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ARN` | string | length 20..2048 | The ARN of the secret. |
| `Name` | string | length 1..256 | The name of the secret. |
| `VersionId` | string | length 32..64 | The unique identifier of the version of the secret created during the rotation. This version might not be complete, and should be evaluated for possible deletion. We recommend that you remove the `VersionStage` value `AWSPENDING` from this version so that Secrets Manager can delete it. Failing to clean up a cancelled rotation can block you from starting future rotations. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `CancelRotateSecret`, lines 362-372 of the model file, verbatim): To cancel scheduled rotation for a secret

```json
          {
            "title": "To cancel scheduled rotation for a secret",
            "documentation": "The following example shows how to cancel rotation for a secret. The operation sets the RotationEnabled field to false and cancels all scheduled rotations. To resume scheduled rotations, you must re-enable rotation by calling the rotate-secret operation.",
            "input": {
              "SecretId": "MyTestDatabaseSecret"
            },
            "output": {
              "ARN": "arn:aws:secretsmanager:us-west-2:123456789012:secret:MyTestDatabaseSecret-a1b2c3",
              "Name": "Name"
            }
          }
```

### `CreateSecret`

- Creates a new secret. A secret can be a password, a set of credentials such as a user name and password, an OAuth token, or other secret information that you store in an encrypted form in Secrets Manager. The secret also includes the connection information to access a database or other service. Secrets Manager does not encrypt this connection information. A secret in Secrets Manager consists of both the encrypted secret versions and the metadata that Secrets Manager uses to manage the secret.<br>For secrets that use managed rotation, you need to create the secret through the managing service. For more information, see [Secrets Manager secrets managed by other Amazon Web Services services](https://docs.aws.amazon.com/secretsmanager/latest/userguide/service-linked-secrets.html).<br>For information about creating a secret in the console, see [Create a secret](https://docs.aws.amazon.com/secretsmanager/latest/userguide/manage_create-basic-secret.html).<br>To create a secret, you can provide the secret value to be encrypted in either the `SecretString` parameter or the `SecretBinary` parameter, but not both. If you include `SecretString` or `SecretBinary`, then Secrets Manager creates an initial secret version and automatically attaches the staging label `AWSCURRENT` to it.<br>For database credentials you want to rotate, for Secrets Manager to be able to rotate the secret, you must make sure the JSON you store in the `SecretString` matches the [JSON structure of a database secret](https://docs.aws.amazon.com/secretsmanager/latest/userguide/reference_secret_json_structure.html).<br>If you don't specify an KMS encryption key, Secrets Manager uses the Amazon Web Services managed key `aws/secretsmanager`. If this key doesn't already exist in your account, then Secrets Manager creates it for you automatically. All users and roles in the Amazon Web Services account automatically have access to use `aws/secretsmanager`. Creating `aws/secretsmanager` can result in a one-time delay to complete the secret creation.<br>If the secret is in a different Amazon Web Services account from the credentials calling the API, then you can't use `aws/secretsmanager` to encrypt the secret, and you must create and use a customer managed KMS key.<br>To create a cross-account replica secret, include `CrossAccountPrimaryARN`. The replica must use a customer managed KMS key, and can't include `AddReplicaRegions`, `Description`, `SecretBinary`, `SecretString`, or `Type`.<br>Secrets Manager generates a CloudTrail log entry when you call this action. Do not include sensitive information in request parameters except `SecretBinary` or `SecretString` because it might be logged. For more information, see [Logging Secrets Manager events with CloudTrail](https://docs.aws.amazon.com/secretsmanager/latest/userguide/retrieve-ct-entries.html).<br>Required permissions: `secretsmanager:CreateSecret`. If you include tags in the secret, you also need `secretsmanager:TagResource`. To add replica Regions, you must also have `secretsmanager:ReplicateSecretToRegions`. To create a cross-account replica secret, you must also have `secretsmanager:PutResourcePolicy` permissions. For more information, see [IAM policy actions for Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/reference_iam-permissions.html#reference_iam-permissions_actions) and [Authentication and access control in Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access.html).<br>To encrypt the secret with a KMS key other than `aws/secretsmanager`, you need `kms:GenerateDataKey` and `kms:Decrypt` permission to the key.<br>Important:<br>When you enter commands in a command shell, there is a risk of the command history being accessed or utilities having access to your command parameters. This is a concern if the command includes the value of a secret. Learn how to [Mitigate the risks of using command-line tools to store Secrets Manager secrets](https://docs.aws.amazon.com/secretsmanager/latest/userguide/security_cli-exposure-risks.html).
- HTTP: `POST /` with `X-Amz-Target: secretsmanager.CreateSecret`
- CLI: `aws secretsmanager create-secret`
- boto3: `create_secret` (client `secretsmanager`)
- IAM actions: `secretsmanager:CreateSecret`, `secretsmanager:PutResourcePolicy`, `secretsmanager:ReplicateSecretToRegions`, `secretsmanager:TagResource`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `kms:GenerateDataKey`, `kms:Decrypt`

Request (`CreateSecretRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..512 | The name of the new secret.<br>The secret name can contain ASCII letters, numbers, and the following characters: /\_+=.@-<br>Do not end your secret name with a hyphen followed by six characters. If you do so, you risk confusion and unexpected results when searching for a secret by partial ARN. Secrets Manager automatically adds a hyphen and six random characters after the secret name at the end of the ARN. |
| `ClientRequestToken` | string | no | length 32..64 | If you include `SecretString` or `SecretBinary`, then Secrets Manager creates an initial version for the secret, and this parameter specifies the unique identifier for the new version.<br>Note:<br>If you use the Amazon Web Services CLI or one of the Amazon Web Services SDKs to call this operation, then you can leave this parameter empty. The CLI or SDK generates a random UUID for you and includes it as the value for this parameter in the request.<br>If you generate a raw HTTP request to the Secrets Manager service endpoint, then you must generate a `ClientRequestToken` and include it in the request.<br>This value helps ensure idempotency. Secrets Manager uses this value to prevent the accidental creation of duplicate versions if there are failures and retries during a rotation. We recommend that you generate a [UUID-type](https://wikipedia.org/wiki/Universally_unique_identifier) value to ensure uniqueness of your versions within the specified secret.<br>- If the `ClientRequestToken` value isn't already associated with a version of the secret then a new version of the secret is created.<br>- If a version with this value already exists and the version `SecretString` and `SecretBinary` values are the same as those in the request, then the request is ignored.<br>- If a version with this value already exists and that version's `SecretString` and `SecretBinary` values are different from those in the request, then the request fails because you cannot modify an existing version. Instead, use PutSecretValue to create a new version.<br>This value becomes the `VersionId` of the new version. |
| `Description` | string | no | length 0..2048 | The description of the secret. |
| `KmsKeyId` | string | no | length 0..2048 | The ARN, key ID, or alias of the KMS key that Secrets Manager uses to encrypt the secret value in the secret. An alias is always prefixed by `alias/`, for example `alias/aws/secretsmanager`. For more information, see [About aliases](https://docs.aws.amazon.com/kms/latest/developerguide/alias-about.html).<br>To use a KMS key in a different account, use the key ARN or the alias ARN.<br>If you don't specify this value, then Secrets Manager uses the key `aws/secretsmanager`. If that key doesn't yet exist, then Secrets Manager creates it for you automatically the first time it encrypts the secret value.<br>If the secret is in a different Amazon Web Services account from the credentials calling the API, then you can't use `aws/secretsmanager` to encrypt the secret, and you must create and use a customer managed KMS key. |
| `SecretBinary` | blob | no | length 1..65536; sensitive | The binary data to encrypt and store in the new version of the secret. We recommend that you store your binary data in a file and then pass the contents of the file as a parameter.<br>Either `SecretString` or `SecretBinary` must have a value, but not both.<br>This parameter is not available in the Secrets Manager console.<br>Sensitive: This field contains sensitive information, so the service does not include it in CloudTrail log entries. If you create your own log entries, you must also avoid logging the information in this field. |
| `SecretString` | string | no | length 1..65536; sensitive | The text data to encrypt and store in this new version of the secret. We recommend you use a JSON structure of key/value pairs for your secret value.<br>Either `SecretString` or `SecretBinary` must have a value, but not both.<br>If you create a secret by using the Secrets Manager console then Secrets Manager puts the protected secret text in only the `SecretString` parameter. The Secrets Manager console stores the information as a JSON structure of key/value pairs that a Lambda rotation function can parse.<br>Sensitive: This field contains sensitive information, so the service does not include it in CloudTrail log entries. If you create your own log entries, you must also avoid logging the information in this field. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of tags to attach to the secret. Each tag is a key and value pair of strings in a JSON text string, for example:<br>`[{"Key":"CostCenter","Value":"12345"},{"Key":"environment","Value":"production"}]`<br>Secrets Manager tag key names are case sensitive. A tag with the key "ABC" is a different tag from one with key "abc".<br>If you check tags in permissions policies as part of your security strategy, then adding or removing a tag can change permissions. If the completion of this operation would result in you losing your permissions for this secret, then Secrets Manager blocks the operation and returns an `Access Denied` error. For more information, see [Control access to secrets using tags](https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access_examples.html#tag-secrets-abac) and [Limit access to identities with tags that match secrets' tags](https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access_examples.html#auth-and-access_tags2).<br>For information about how to format a JSON parameter for the various command line tool environments, see [Using JSON for Parameters](https://docs.aws.amazon.com/cli/latest/userguide/cli-using-param.html#cli-using-param-json). If your command-line tool or SDK requires quotation marks around the parameter, you should use single quotes to avoid confusion with the double quotes required in the JSON text.<br>For tag quotas and naming restrictions, see [Service quotas for Tagging](https://docs.aws.amazon.com/general/latest/gr/arg.html#taged-reference-quotas) in the Amazon Web Services General Reference guide. |
| `AddReplicaRegions` | list<[ReplicaRegionType](shapes-1.md#replicaregiontype)> | no | length 1.. | A list of Regions and KMS keys to replicate secrets. |
| `ForceOverwriteReplicaSecret` | boolean | no | model default `false` | Specifies whether to overwrite a secret with the same name in the destination Region. By default, secrets aren't overwritten. |
| `Type` | string | no | length 0..256 | The exact string that identifies the partner that holds the external secret. For more information, see [Using Secrets Manager managed external secrets](https://docs.aws.amazon.com/secretsmanager/latest/userguide/managed-external-secrets.html). |
| `CrossAccountPrimaryARN` | string | no | length 20..2048 | The ARN of a primary secret in another Amazon Web Services account. Include this field to create a cross-account replica secret that receives replicated data from that primary secret. The primary secret must be in the same Amazon Web Services Region and partition as the replica, and you must specify a customer managed KMS key in `KmsKeyId`. You can't include `SecretString`, `SecretBinary`, `Description`, `AddReplicaRegions`, or `Type`. |

Response (`CreateSecretResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ARN` | string | length 20..2048 | The ARN of the new secret. The ARN includes the name of the secret followed by six random characters. This ensures that if you create a new secret with the same name as a deleted secret, then users with access to the old secret don't get access to the new secret because the ARNs are different. |
| `Name` | string | length 1..256 | The name of the new secret. |
| `VersionId` | string | length 32..64 | The unique identifier associated with the version of the new secret. |
| `ReplicationStatus` | list<[ReplicationStatusType](shapes-1.md#replicationstatustype)> |  | A list of the replicas of this secret and their status:<br>- `Failed`, which indicates that the replica was not created.<br>- `InProgress`, which indicates that Secrets Manager is in the process of creating the replica.<br>- `InSync`, which indicates that the replica was created. |

Errors: [`DecryptionFailure`](shapes-1.md#decryptionfailure), [`EncryptionFailure`](shapes-1.md#encryptionfailure), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MalformedPolicyDocumentException`](shapes-1.md#malformedpolicydocumentexception), [`PreconditionNotMetException`](shapes-1.md#preconditionnotmetexception), [`ResourceExistsException`](shapes-1.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `CreateSecret`, lines 469-483 of the model file, verbatim): To create a basic secret

```json
          {
            "title": "To create a basic secret",
            "documentation": "The following example shows how to create a secret. The credentials stored in the encrypted secret value are retrieved from a file on disk named mycreds.json.",
            "input": {
              "Name": "MyTestDatabaseSecret",
              "Description": "My test database secret created with the CLI",
              "SecretString": "{\"username\":\"david\",\"password\":\"EXAMPLE-PASSWORD\"}",
              "ClientRequestToken": "EXAMPLE1-90ab-cdef-fedc-ba987SECRET1"
            },
            "output": {
              "ARN": "arn:aws:secretsmanager:us-west-2:123456789012:secret:MyTestDatabaseSecret-a1b2c3",
              "Name": "MyTestDatabaseSecret",
              "VersionId": "EXAMPLE1-90ab-cdef-fedc-ba987SECRET1"
            }
          },
```

Example from the model (`smithy.api#examples` of `CreateSecret`, lines 484-496 of the model file, verbatim): To create a cross-account replica secret

```json
          {
            "title": "To create a cross-account replica secret",
            "documentation": "The following example creates a secret that receives replicated data from a primary secret in another AWS account, by setting the CrossAccountPrimaryARN parameter. After creating the replica, link it to the primary secret from the primary account with AssociateCrossAccountReplica.",
            "input": {
              "Name": "MyReplicaSecret",
              "KmsKeyId": "arn:aws:kms:us-west-2:222222222222:key/EXAMPLE1-90ab-cdef-fedc-ba987EXAMPLE",
              "CrossAccountPrimaryARN": "arn:aws:secretsmanager:us-west-2:123456789012:secret:MyTestDatabaseSecret-a1b2c3"
            },
            "output": {
              "ARN": "arn:aws:secretsmanager:us-west-2:222222222222:secret:MyReplicaSecret-a1b2c3",
              "Name": "MyReplicaSecret"
            }
          }
```

### `DeleteResourcePolicy`

- Deletes the resource-based permission policy attached to the secret. To attach a policy to a secret, use PutResourcePolicy.<br>Secrets Manager generates a CloudTrail log entry when you call this action. Do not include sensitive information in request parameters because it might be logged. For more information, see [Logging Secrets Manager events with CloudTrail](https://docs.aws.amazon.com/secretsmanager/latest/userguide/retrieve-ct-entries.html).<br>Required permissions: `secretsmanager:DeleteResourcePolicy`. For more information, see [IAM policy actions for Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/reference_iam-permissions.html#reference_iam-permissions_actions) and [Authentication and access control in Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access.html).
- HTTP: `POST /` with `X-Amz-Target: secretsmanager.DeleteResourcePolicy`
- CLI: `aws secretsmanager delete-resource-policy`
- boto3: `delete_resource_policy` (client `secretsmanager`)
- IAM actions: `secretsmanager:DeleteResourcePolicy`

Request (`DeleteResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretId` | string | yes | length 1..2048 | The ARN or name of the secret to delete the attached resource-based policy for.<br>For an ARN, we recommend that you specify a complete ARN rather than a partial ARN. See [Finding a secret from a partial ARN](https://docs.aws.amazon.com/secretsmanager/latest/userguide/troubleshoot.html#ARN_secretnamehyphen). |
| `PolicyName` | string | no | length 1..64; pattern `^[0-9A-Za-z\-\_]+$` | The name of the resource policy to delete. If you don't specify this field, Secrets Manager uses `default`. You can only delete the `default` policy; if you specify any other name, the operation returns an `InvalidParameterException`. |

Response (`DeleteResourcePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ARN` | string | length 20..2048 | The ARN of the secret that the resource-based policy was deleted for. |
| `Name` | string | length 1..512 | The name of the secret that the resource-based policy was deleted for. |
| `PolicyName` | string | length 1..64; pattern `^[0-9A-Za-z\-\_]+$` | The name of the deleted resource policy. If you didn't specify `PolicyName` in the request, this is `default`. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `DeleteResourcePolicy`, lines 719-730 of the model file, verbatim): To delete the resource-based policy attached to a secret

```json
          {
            "title": "To delete the resource-based policy attached to a secret",
            "documentation": "The following example shows how to delete the resource-based policy that is attached to a secret.",
            "input": {
              "SecretId": "MyTestDatabaseSecret"
            },
            "output": {
              "ARN": "arn:aws:secretsmanager:us-west-2:123456789012:secret:MyTestDatabaseSecret-a1b2c3",
              "Name": "MyTestDatabaseSecret",
              "PolicyName": "default"
            }
          }
```

### `DeleteSecret`

- Deletes a secret and all of its versions. You can specify a recovery window during which you can restore the secret. The minimum recovery window is 7 days. The default recovery window is 30 days. Secrets Manager attaches a `DeletionDate` stamp to the secret that specifies the end of the recovery window. At the end of the recovery window, Secrets Manager deletes the secret permanently.<br>You can't delete a primary secret that is replicated to other Regions. You must first delete the replicas using RemoveRegionsFromReplication, and then delete the primary secret. When you delete a replica, it is deleted immediately.<br>You can't delete a cross-account primary secret that is associated with a cross-account replica secret. You must first disassociate each of the replicas using DisassociateCrossAccountReplica, before deleting the primary secret. Similarly, you can't delete a cross-account replica secret without first stopping replication. Call StopReplicationToReplica to stop replication, and then you can delete the secret.<br>You can't directly delete a version of a secret. Instead, you remove all staging labels from the version using UpdateSecretVersionStage. This marks the version as deprecated, and then Secrets Manager can automatically delete the version in the background.<br>To determine whether an application still uses a secret, you can create an Amazon CloudWatch alarm to alert you to any attempts to access a secret during the recovery window. For more information, see [Monitor secrets scheduled for deletion](https://docs.aws.amazon.com/secretsmanager/latest/userguide/monitoring_cloudwatch_deleted-secrets.html).<br>Secrets Manager performs the permanent secret deletion at the end of the waiting period as a background task with low priority. There is no guarantee of a specific time after the recovery window for the permanent delete to occur.<br>At any time before recovery window ends, you can use RestoreSecret to remove the `DeletionDate` and cancel the deletion of the secret.<br>When a secret is scheduled for deletion, you cannot retrieve the secret value. You must first cancel the deletion with RestoreSecret and then you can retrieve the secret.<br>Secrets Manager generates a CloudTrail log entry when you call this action. Do not include sensitive information in request parameters because it might be logged. For more information, see [Logging Secrets Manager events with CloudTrail](https://docs.aws.amazon.com/secretsmanager/latest/userguide/retrieve-ct-entries.html).<br>Required permissions: `secretsmanager:DeleteSecret`. For more information, see [IAM policy actions for Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/reference_iam-permissions.html#reference_iam-permissions_actions) and [Authentication and access control in Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access.html).
- HTTP: `POST /` with `X-Amz-Target: secretsmanager.DeleteSecret`
- CLI: `aws secretsmanager delete-secret`
- boto3: `delete_secret` (client `secretsmanager`)
- IAM actions: `secretsmanager:DeleteSecret`

Request (`DeleteSecretRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretId` | string | yes | length 1..2048 | The ARN or name of the secret to delete.<br>For an ARN, we recommend that you specify a complete ARN rather than a partial ARN. See [Finding a secret from a partial ARN](https://docs.aws.amazon.com/secretsmanager/latest/userguide/troubleshoot.html#ARN_secretnamehyphen). |
| `RecoveryWindowInDays` | long | no |  | The number of days from 7 to 30 that Secrets Manager waits before permanently deleting the secret. You can't use both this parameter and `ForceDeleteWithoutRecovery` in the same call. If you don't use either, then by default Secrets Manager uses a 30 day recovery window. |
| `ForceDeleteWithoutRecovery` | boolean | no |  | Specifies whether to delete the secret without any recovery window. You can't use both this parameter and `RecoveryWindowInDays` in the same call. If you don't use either, then by default Secrets Manager uses a 30 day recovery window.<br>Secrets Manager performs the actual deletion with an asynchronous background process, so there might be a short delay before the secret is permanently deleted. If you delete a secret and then immediately create a secret with the same name, use appropriate back off and retry logic.<br>If you forcibly delete an already deleted or nonexistent secret, the operation does not return `ResourceNotFoundException`.<br>Important:<br>Use this parameter with caution. This parameter causes the operation to skip the normal recovery window before the permanent deletion that Secrets Manager would normally impose with the `RecoveryWindowInDays` parameter. If you delete a secret with the `ForceDeleteWithoutRecovery` parameter, then you have no opportunity to recover the secret. You lose the secret permanently. |

Response (`DeleteSecretResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ARN` | string | length 20..2048 | The ARN of the secret. |
| `Name` | string | length 1..256 | The name of the secret. |
| `DeletionDate` | timestamp |  | The date and time after which this secret Secrets Manager can permanently delete this secret, and it can no longer be restored. This value is the date and time of the delete request plus the number of days in `RecoveryWindowInDays`. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DescribeSecret`

- Retrieves the details of a secret. It does not include the encrypted secret value. Secrets Manager only returns fields that have a value in the response.<br>Note:<br>The `VersionIdsToStages` field in the response includes every version ID that has a staging label attached, even if that version doesn't contain a secret value. In contrast, `ListSecretVersionIds` only returns versions that contain a secret value. To check whether a secret version contains a value, call GetSecretValue.<br>Secrets Manager generates a CloudTrail log entry when you call this action. Do not include sensitive information in request parameters because it might be logged. For more information, see [Logging Secrets Manager events with CloudTrail](https://docs.aws.amazon.com/secretsmanager/latest/userguide/retrieve-ct-entries.html).<br>Required permissions: `secretsmanager:DescribeSecret`. For more information, see [IAM policy actions for Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/reference_iam-permissions.html#reference_iam-permissions_actions) and [Authentication and access control in Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access.html).
- HTTP: `POST /` with `X-Amz-Target: secretsmanager.DescribeSecret`
- CLI: `aws secretsmanager describe-secret`
- boto3: `describe_secret` (client `secretsmanager`)
- IAM actions: `secretsmanager:DescribeSecret`

Request (`DescribeSecretRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretId` | string | yes | length 1..2048 | The ARN or name of the secret.<br>For an ARN, we recommend that you specify a complete ARN rather than a partial ARN. See [Finding a secret from a partial ARN](https://docs.aws.amazon.com/secretsmanager/latest/userguide/troubleshoot.html#ARN_secretnamehyphen). |

Response (`DescribeSecretResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ARN` | string | length 20..2048 | The ARN of the secret. |
| `Name` | string | length 1..256 | The name of the secret. |
| `Type` | string | length 0..256 | The exact string that identifies the partner that holds the external secret. For more information, see [Using Secrets Manager managed external secrets](https://docs.aws.amazon.com/secretsmanager/latest/userguide/managed-external-secrets.html). |
| `Description` | string | length 0..2048 | The description of the secret. |
| `KmsKeyId` | string | length 0..2048 | The key ID or alias ARN of the KMS key that Secrets Manager uses to encrypt the secret value. If the secret is encrypted with the Amazon Web Services managed key `aws/secretsmanager`, this field is omitted. Secrets created using the console use an KMS key ID. |
| `RotationEnabled` | boolean |  | Specifies whether automatic rotation is turned on for this secret. If the secret has never been configured for rotation, Secrets Manager returns null.<br>To turn on rotation, use RotateSecret. To turn off rotation, use CancelRotateSecret. |
| `RotationLambdaARN` | string | length 0..2048 | The ARN of the Lambda function that Secrets Manager invokes to rotate the secret. |
| `RotationRules` | [RotationRulesType](shapes-1.md#rotationrulestype) |  | The rotation schedule and Lambda function for this secret. If the secret previously had rotation turned on, but it is now turned off, this field shows the previous rotation schedule and rotation function. If the secret never had rotation turned on, this field is omitted. |
| `ExternalSecretRotationMetadata` | list<[ExternalSecretRotationMetadataItem](shapes-1.md#externalsecretrotationmetadataitem)> |  | The metadata needed to successfully rotate a managed external secret. A list of key value pairs in JSON format specified by the partner. For more information about the required information, see [Managed external secrets partners](https://docs.aws.amazon.com/secretsmanager/latest/userguide/mes-partners.html). |
| `ExternalSecretRotationRoleArn` | string | length 20..2048 | The Amazon Resource Name (ARN) of the role that allows Secrets Manager to rotate a secret held by a third-party partner. For more information, see [Security and permissions](https://docs.aws.amazon.com/secretsmanager/latest/userguide/mes-security.html). |
| `LastRotatedDate` | timestamp |  | The last date and time that Secrets Manager rotated the secret. If the secret isn't configured for rotation or rotation has been disabled, Secrets Manager returns null. |
| `LastChangedDate` | timestamp |  | The last date and time that this secret was modified in any way. |
| `LastAccessedDate` | timestamp |  | The date that the secret was last accessed in the Region. This field is omitted if the secret has never been retrieved in the Region. |
| `DeletedDate` | timestamp |  | The date the secret is scheduled for deletion. If it is not scheduled for deletion, this field is omitted. When you delete a secret, Secrets Manager requires a recovery window of at least 7 days before deleting the secret. Some time after the deleted date, Secrets Manager deletes the secret, including all of its versions.<br>If a secret is scheduled for deletion, then its details, including the encrypted secret value, is not accessible. To cancel a scheduled deletion and restore access to the secret, use RestoreSecret. |
| `NextRotationDate` | timestamp |  | The next rotation is scheduled to occur on or before this date. If the secret isn't configured for rotation or rotation has been disabled, Secrets Manager returns null. If rotation fails, Secrets Manager retries the entire rotation process multiple times. If rotation is unsuccessful, this date may be in the past.<br>This date represents the latest date that rotation will occur, but it is not an approximate rotation date. In some cases, for example if you turn off automatic rotation and then turn it back on, the next rotation may occur much sooner than this date. |
| `Tags` | list<[Tag](shapes-1.md#tag)> |  | The list of tags attached to the secret. To add tags to a secret, use TagResource. To remove tags, use UntagResource. |
| `VersionIdsToStages` | map<string, list<string>> |  | A list of the versions of the secret that have staging labels attached. Versions that don't have staging labels are considered deprecated and Secrets Manager can delete them.<br>Secrets Manager uses staging labels to indicate the status of a secret version during rotation. The three staging labels for rotation are:<br>- `AWSCURRENT`, which indicates the current version of the secret.<br>- `AWSPENDING`, which indicates the version of the secret that contains new secret information that will become the next current version when rotation finishes.<br>During rotation, Secrets Manager creates an `AWSPENDING` version ID before creating the new secret version. To check if a secret version exists, call GetSecretValue.<br>- `AWSPREVIOUS`, which indicates the previous current version of the secret. You can use this as the last known good version.<br>For more information about rotation and staging labels, see [How rotation works](https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotate-secrets_how.html). |
| `OwningService` | string | length 1..128 | The ID of the service that created this secret. For more information, see [Secrets managed by other Amazon Web Services services](https://docs.aws.amazon.com/secretsmanager/latest/userguide/service-linked-secrets.html). |
| `CreatedDate` | timestamp |  | The date the secret was created. |
| `PrimaryRegion` | string | length 1..128; pattern `^([a-z]+-)+\d+$` | The Region the secret is in. If a secret is replicated to other Regions, the replicas are listed in `ReplicationStatus`. |
| `ReplicationStatus` | list<[ReplicationStatusType](shapes-1.md#replicationstatustype)> |  | A list of the replicas of this secret and their status:<br>- `Failed`, which indicates that the replica was not created.<br>- `InProgress`, which indicates that Secrets Manager is in the process of creating the replica.<br>- `InSync`, which indicates that the replica was created. |
| `CrossAccountPrimary` | [CrossAccountPrimaryType](shapes-1.md#crossaccountprimarytype) |  | Information about the primary secret in the other Amazon Web Services account that this cross-account replica secret replicates from, including the primary secret ARN and the replication status. This field is omitted if the secret is not a cross-account replica. |
| `CrossAccountReplicas` | list<[CrossAccountReplicaEntry](shapes-1.md#crossaccountreplicaentry)> | length 1..100 | A list of this secret's cross-account replica secrets and their replication status, if this secret is the primary for cross-account replication. This field is omitted if the secret has no cross-account replicas. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DisassociateCrossAccountReplica`

- Removes the link between a primary secret in your account and a cross-account replica secret, and stops replication to the replica secret. Call this operation on the primary secret. This action removes the replica association created by AssociateCrossAccountReplica.<br>Disassociating the replica from the primary does not delete the replica secret or convert the replica secret to a standalone secret. The replica secret remains in the other account and its replication status changes to `Detached`. Secrets Manager no longer sends updates from the primary secret to the replica secret after disassociation. To convert a detached replica into a standalone secret, call StopReplicationToReplica on the replica secret.<br>You must disassociate a cross-account replica before you call DeleteSecret for the primary secret. The DeleteSecret call fails if any replicas are still associated with the primary secret.<br>Secrets Manager generates a CloudTrail log entry when you call this action. Do not include sensitive information in request parameters because it might be logged. For more information, see [Logging Secrets Manager events with CloudTrail](https://docs.aws.amazon.com/secretsmanager/latest/userguide/retrieve-ct-entries.html).<br>Required permissions: `secretsmanager:DisassociateCrossAccountReplica`. For more information, see [IAM policy actions for Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/reference_iam-permissions.html#reference_iam-permissions_actions) and [Authentication and access control in Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access.html).
- HTTP: `POST /` with `X-Amz-Target: secretsmanager.DisassociateCrossAccountReplica`
- CLI: `aws secretsmanager disassociate-cross-account-replica`
- boto3: `disassociate_cross_account_replica` (client `secretsmanager`)
- IAM actions: `secretsmanager:DisassociateCrossAccountReplica`

Request (`DisassociateCrossAccountReplicaRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretId` | string | yes | length 1..2048 | The ARN or name of the primary secret in your account.<br>For an ARN, we recommend that you specify a complete ARN rather than a partial ARN. See [Finding a secret from a partial ARN](https://docs.aws.amazon.com/secretsmanager/latest/userguide/troubleshoot.html#ARN_secretnamehyphen). |
| `CrossAccountReplicaARN` | string | yes | length 20..2048 | The ARN of the cross-account replica secret to unlink from the primary secret. |

Response (`DisassociateCrossAccountReplicaResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ARN` | string | length 20..2048 | The ARN of the primary secret. |
| `CrossAccountReplicaARN` | string | length 20..2048 | The ARN of the replica secret that was unlinked from the primary secret. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `DisassociateCrossAccountReplica`, lines 1102-1113 of the model file, verbatim): To stop replicating a secret to another account from the primary account

```json
          {
            "title": "To stop replicating a secret to another account from the primary account",
            "documentation": "The following example, called from the primary account, removes the link between a primary secret and its cross-account replica and stops replication. The replica secret remains in the other account, now with a replication status of Detached.",
            "input": {
              "SecretId": "MyTestDatabaseSecret",
              "CrossAccountReplicaARN": "arn:aws:secretsmanager:us-west-2:222222222222:secret:MyReplicaSecret-a1b2c3"
            },
            "output": {
              "ARN": "arn:aws:secretsmanager:us-west-2:123456789012:secret:MyTestDatabaseSecret-a1b2c3",
              "CrossAccountReplicaARN": "arn:aws:secretsmanager:us-west-2:222222222222:secret:MyReplicaSecret-a1b2c3"
            }
          }
```

### `GetRandomPassword`

- Generates a random password. We recommend that you specify the maximum length and include every character type that the system you are generating a password for can support. By default, Secrets Manager uses uppercase and lowercase letters, numbers, and the following characters in passwords: `` !\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~ ``<br>Secrets Manager generates a CloudTrail log entry when you call this action.<br>Required permissions: `secretsmanager:GetRandomPassword`. For more information, see [IAM policy actions for Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/reference_iam-permissions.html#reference_iam-permissions_actions) and [Authentication and access control in Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access.html).
- HTTP: `POST /` with `X-Amz-Target: secretsmanager.GetRandomPassword`
- CLI: `aws secretsmanager get-random-password`
- boto3: `get_random_password` (client `secretsmanager`)
- IAM actions: `secretsmanager:GetRandomPassword`

Request (`GetRandomPasswordRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PasswordLength` | long | no | range 1..4096 | The length of the password. If you don't include this parameter, the default length is 32 characters. |
| `ExcludeCharacters` | string | no | length 0..4096 | A string of the characters that you don't want in the password. |
| `ExcludeNumbers` | boolean | no |  | Specifies whether to exclude numbers from the password. If you don't include this switch, the password can contain numbers. |
| `ExcludePunctuation` | boolean | no |  | Specifies whether to exclude the following punctuation characters from the password: `` ! " # $ % & ' ( ) * + , - . / : ; < = > ? @ [ \ ] ^ _ ` { \| } ~ ``. If you don't include this switch, the password can contain punctuation. |
| `ExcludeUppercase` | boolean | no |  | Specifies whether to exclude uppercase letters from the password. If you don't include this switch, the password can contain uppercase letters. |
| `ExcludeLowercase` | boolean | no |  | Specifies whether to exclude lowercase letters from the password. If you don't include this switch, the password can contain lowercase letters. |
| `IncludeSpace` | boolean | no |  | Specifies whether to include the space character. If you include this switch, the password can contain space characters. |
| `RequireEachIncludedType` | boolean | no |  | Specifies whether to include at least one upper and lowercase letter, one number, and one punctuation. If you don't include this switch, the password contains at least one of every character type. |

Response (`GetRandomPasswordResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RandomPassword` | string | length 0..4096; sensitive | A string with the password. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

Example from the model (`smithy.api#examples` of `GetRandomPassword`, lines 1387-1398 of the model file, verbatim): To generate a random password

```json
          {
            "title": "To generate a random password",
            "documentation": "The following example shows how to request a randomly generated password. This example includes the optional flags to require spaces and at least one character of each included type. It specifies a length of 20 characters.",
            "input": {
              "PasswordLength": 20,
              "IncludeSpace": true,
              "RequireEachIncludedType": true
            },
            "output": {
              "RandomPassword": "EXAMPLE-PASSWORD"
            }
          }
```

### `GetResourcePolicy`

- Retrieves the JSON text of the resource-based policy document attached to the secret. For more information about permissions policies attached to a secret, see [Permissions policies attached to a secret](https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access_resource-policies.html).<br>Secrets Manager generates a CloudTrail log entry when you call this action. Do not include sensitive information in request parameters because it might be logged. For more information, see [Logging Secrets Manager events with CloudTrail](https://docs.aws.amazon.com/secretsmanager/latest/userguide/retrieve-ct-entries.html).<br>Required permissions: `secretsmanager:GetResourcePolicy`. For more information, see [IAM policy actions for Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/reference_iam-permissions.html#reference_iam-permissions_actions) and [Authentication and access control in Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access.html).
- HTTP: `POST /` with `X-Amz-Target: secretsmanager.GetResourcePolicy`
- CLI: `aws secretsmanager get-resource-policy`
- boto3: `get_resource_policy` (client `secretsmanager`)
- IAM actions: `secretsmanager:GetResourcePolicy`

Request (`GetResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretId` | string | yes | length 1..2048 | The ARN or name of the secret to retrieve the attached resource-based policy for.<br>For an ARN, we recommend that you specify a complete ARN rather than a partial ARN. See [Finding a secret from a partial ARN](https://docs.aws.amazon.com/secretsmanager/latest/userguide/troubleshoot.html#ARN_secretnamehyphen). |
| `PolicyName` | string | no | length 1..64; pattern `^[0-9A-Za-z\-\_]+$` | The name of the resource policy to retrieve. If you don't specify this field, Secrets Manager uses `default`. If you specify a name other than `default` and no policy with that name exists, the operation returns a `ResourceNotFoundException`. |

Response (`GetResourcePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ARN` | string | length 20..2048 | The ARN of the secret that the resource-based policy was retrieved for. |
| `Name` | string | length 1..512 | The name of the secret that the resource-based policy was retrieved for. |
| `ResourcePolicy` | string | length 1..20480 | A JSON-formatted string that contains the permissions policy attached to the secret. For more information about permissions policies, see [Authentication and access control for Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access.html). |
| `PolicyName` | string | length 1..64; pattern `^[0-9A-Za-z\-\_]+$` | The name of the resource policy. If you didn't specify `PolicyName` in the request, this is `default`. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `GetResourcePolicy`, lines 1503-1515 of the model file, verbatim): To retrieve the resource-based policy attached to a secret

```json
          {
            "title": "To retrieve the resource-based policy attached to a secret",
            "documentation": "The following example shows how to retrieve the resource-based policy that is attached to a secret.",
            "input": {
              "SecretId": "MyTestDatabaseSecret"
            },
            "output": {
              "ARN": "arn:aws:secretsmanager:us-west-2:123456789012:secret:MyTestDatabaseSecret-a1b2c3",
              "Name": "MyTestDatabaseSecret",
              "ResourcePolicy": "{\n\"Version\":\"2012-10-17\",\n\"Statement\":[{\n\"Effect\":\"Allow\",\n\"Principal\":{\n\"AWS\":\"arn:aws:iam::123456789012:root\"\n},\n\"Action\":\"secretsmanager:GetSecretValue\",\n\"Resource\":\"*\"\n}]\n}",
              "PolicyName": "default"
            }
          }
```

### `GetSecretValue`

- Retrieves the contents of the encrypted fields `SecretString` or `SecretBinary` from the specified version of a secret, whichever contains content.<br>To retrieve the values for a group of secrets, call BatchGetSecretValue.<br>We recommend that you cache your secret values by using client-side caching. Caching secrets improves speed and reduces your costs. For more information, see [Cache secrets for your applications](https://docs.aws.amazon.com/secretsmanager/latest/userguide/retrieving-secrets.html).<br>To retrieve the previous version of a secret, use `VersionStage` and specify AWSPREVIOUS. To revert to the previous version of a secret, call [UpdateSecretVersionStage](https://docs.aws.amazon.com/cli/latest/reference/secretsmanager/update-secret-version-stage.html).<br>Secrets Manager generates a CloudTrail log entry when you call this action. Do not include sensitive information in request parameters because it might be logged. For more information, see [Logging Secrets Manager events with CloudTrail](https://docs.aws.amazon.com/secretsmanager/latest/userguide/retrieve-ct-entries.html).<br>Required permissions: `secretsmanager:GetSecretValue`. If the secret is encrypted using a customer-managed key instead of the Amazon Web Services managed key `aws/secretsmanager`, then you also need `kms:Decrypt` permissions for that key. For more information, see [IAM policy actions for Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/reference_iam-permissions.html#reference_iam-permissions_actions) and [Authentication and access control in Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access.html).
- HTTP: `POST /` with `X-Amz-Target: secretsmanager.GetSecretValue`
- CLI: `aws secretsmanager get-secret-value`
- boto3: `get_secret_value` (client `secretsmanager`)
- IAM actions: `secretsmanager:GetSecretValue`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `kms:Decrypt`

Request (`GetSecretValueRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretId` | string | yes | length 1..2048 | The ARN or name of the secret to retrieve. To retrieve a secret from another account, you must use an ARN.<br>For an ARN, we recommend that you specify a complete ARN rather than a partial ARN. See [Finding a secret from a partial ARN](https://docs.aws.amazon.com/secretsmanager/latest/userguide/troubleshoot.html#ARN_secretnamehyphen). |
| `VersionId` | string | no | length 32..64 | The unique identifier of the version of the secret to retrieve. If you include both this parameter and `VersionStage`, the two parameters must refer to the same secret version. If you don't specify either a `VersionStage` or `VersionId`, then Secrets Manager returns the `AWSCURRENT` version.<br>This value is typically a [UUID-type](https://wikipedia.org/wiki/Universally_unique_identifier) value with 32 hexadecimal digits. |
| `VersionStage` | string | no | length 1..256 | The staging label of the version of the secret to retrieve.<br>Secrets Manager uses staging labels to keep track of different versions during the rotation process. If you include both this parameter and `VersionId`, the two parameters must refer to the same secret version. If you don't specify either a `VersionStage` or `VersionId`, Secrets Manager returns the `AWSCURRENT` version. |

Response (`GetSecretValueResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ARN` | string | length 20..2048 | The ARN of the secret. |
| `Name` | string | length 1..256 | The friendly name of the secret. |
| `VersionId` | string | length 32..64 | The unique identifier of this version of the secret. |
| `SecretBinary` | blob | length 1..65536; sensitive | The decrypted secret value, if the secret value was originally provided as binary data in the form of a byte array. When you retrieve a `SecretBinary` using the HTTP API, the Python SDK, or the Amazon Web Services CLI, the value is Base64-encoded. Otherwise, it is not encoded.<br>If the secret was created by using the Secrets Manager console, or if the secret value was originally provided as a string, then this field is omitted. The secret value appears in `SecretString` instead.<br>Sensitive: This field contains sensitive information, so the service does not include it in CloudTrail log entries. If you create your own log entries, you must also avoid logging the information in this field. |
| `SecretString` | string | length 1..65536; sensitive | The decrypted secret value, if the secret value was originally provided as a string or through the Secrets Manager console.<br>If this secret was created by using the console, then Secrets Manager stores the information as a JSON structure of key/value pairs.<br>Sensitive: This field contains sensitive information, so the service does not include it in CloudTrail log entries. If you create your own log entries, you must also avoid logging the information in this field. |
| `VersionStages` | list<string> | length 1..20 | A list of all of the staging labels currently attached to this version of the secret. |
| `CreatedDate` | timestamp |  | The date and time that this version of the secret was created. If you don't specify which version in `VersionId` or `VersionStage`, then Secrets Manager uses the `AWSCURRENT` version. |

Errors: [`DecryptionFailure`](shapes-1.md#decryptionfailure), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `GetSecretValue`, lines 1600-1616 of the model file, verbatim): To retrieve the encrypted secret value of a secret

```json
          {
            "title": "To retrieve the encrypted secret value of a secret",
            "documentation": "The following example shows how to retrieve a secret string value.",
            "input": {
              "SecretId": "MyTestDatabaseSecret"
            },
            "output": {
              "ARN": "arn:aws:secretsmanager:us-west-2:123456789012:secret:MyTestDatabaseSecret-a1b2c3",
              "CreatedDate": 1523477145.713,
              "Name": "MyTestDatabaseSecret",
              "SecretString": "{\n  \"username\":\"david\",\n  \"password\":\"EXAMPLE-PASSWORD\"\n}\n",
              "VersionId": "EXAMPLE1-90ab-cdef-fedc-ba987SECRET1",
              "VersionStages": [
                "AWSPREVIOUS"
              ]
            }
          }
```

### `ListResourcePolicies`

- Lists the resource-based policies attached to a secret. The response contains only the names of the policies, not their contents. Secrets Manager lists `default` first, followed by any other policies in alphabetical order. To get the contents of a policy, use GetResourcePolicy. You can modify only the `default` policy.<br>Secrets Manager generates a CloudTrail log entry when you call this action. Do not include sensitive information in request parameters because it might be logged. For more information, see [Logging Secrets Manager events with CloudTrail](https://docs.aws.amazon.com/secretsmanager/latest/userguide/retrieve-ct-entries.html).<br>Required permissions: `secretsmanager:ListResourcePolicies`. For more information, see [IAM policy actions for Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/reference_iam-permissions.html#reference_iam-permissions_actions) and [Authentication and access control in Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access.html).
- HTTP: `POST /` with `X-Amz-Target: secretsmanager.ListResourcePolicies`
- CLI: `aws secretsmanager list-resource-policies`
- boto3: `list_resource_policies` (client `secretsmanager`)
- IAM actions: `secretsmanager:ListResourcePolicies`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ResourcePolicies`, pageSize `MaxResults`

Request (`ListResourcePoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretId` | string | yes | length 1..2048 | The ARN or name of the secret.<br>For an ARN, we recommend that you specify a complete ARN rather than a partial ARN. See [Finding a secret from a partial ARN](https://docs.aws.amazon.com/secretsmanager/latest/userguide/troubleshoot.html#ARN_secretnamehyphen). |
| `MaxResults` | integer | no | range 1..100 | The number of results to include in the response. If you don't specify this value, the service returns up to 100 results.<br>If there are more results available, in the response, Secrets Manager includes `NextToken`. To get the next results, call `ListResourcePolicies` again with the value from `NextToken`. |
| `NextToken` | string | no | length 1..4096 | A token that indicates where the output should continue from, if a previous call did not show all results. To get the next results, call `ListResourcePolicies` again with this value. |

Response (`ListResourcePoliciesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourcePolicies` | list<[ResourcePolicySummary](shapes-1.md#resourcepolicysummary)> | length 0..100 | A list of the resource policies attached to the secret. |
| `NextToken` | string | length 1..4096 | Secrets Manager includes this value if there's more output available than what is included in the current response. To get the next results, call `ListResourcePolicies` again with this value. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `ListResourcePolicies`, lines 1815-1828 of the model file, verbatim): To list the resource-based policies attached to a secret

```json
          {
            "title": "To list the resource-based policies attached to a secret",
            "documentation": "The following example shows how to list the resource-based policies attached to a secret.",
            "input": {
              "SecretId": "MyTestDatabaseSecret"
            },
            "output": {
              "ResourcePolicies": [
                {
                  "PolicyName": "default"
                }
              ]
            }
          }
```

### `ListSecretVersionIds`

- Lists the versions of a secret. Secrets Manager uses staging labels to indicate the different versions of a secret. For more information, see [Secrets Manager concepts: Versions](https://docs.aws.amazon.com/secretsmanager/latest/userguide/getting-started.html#term_version).<br>To list the secrets in the account, use ListSecrets.<br>Note:<br>`ListSecretVersionIds` only returns versions that contain a secret value. To see all version IDs that have staging labels attached, including ones without a secret value, call `DescribeSecret` and check `VersionIdsToStages`.<br>Secrets Manager generates a CloudTrail log entry when you call this action. Do not include sensitive information in request parameters because it might be logged. For more information, see [Logging Secrets Manager events with CloudTrail](https://docs.aws.amazon.com/secretsmanager/latest/userguide/retrieve-ct-entries.html).<br>Required permissions: `secretsmanager:ListSecretVersionIds`. For more information, see [IAM policy actions for Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/reference_iam-permissions.html#reference_iam-permissions_actions) and [Authentication and access control in Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access.html).
- HTTP: `POST /` with `X-Amz-Target: secretsmanager.ListSecretVersionIds`
- CLI: `aws secretsmanager list-secret-version-ids`
- boto3: `list_secret_version_ids` (client `secretsmanager`)
- IAM actions: `secretsmanager:ListSecretVersionIds`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListSecretVersionIdsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretId` | string | yes | length 1..2048 | The ARN or name of the secret whose versions you want to list.<br>For an ARN, we recommend that you specify a complete ARN rather than a partial ARN. See [Finding a secret from a partial ARN](https://docs.aws.amazon.com/secretsmanager/latest/userguide/troubleshoot.html#ARN_secretnamehyphen). |
| `MaxResults` | integer | no | range 1..100 | The number of results to include in the response.<br>If there are more results available, in the response, Secrets Manager includes `NextToken`. To get the next results, call `ListSecretVersionIds` again with the value from `NextToken`. |
| `NextToken` | string | no | length 1..4096 | A token that indicates where the output should continue from, if a previous call did not show all results. To get the next results, call `ListSecretVersionIds` again with this value. |
| `IncludeDeprecated` | boolean | no |  | Specifies whether to include versions of secrets that don't have any staging labels attached to them. Versions without staging labels are considered deprecated and are subject to deletion by Secrets Manager. By default, versions without staging labels aren't included. |

Response (`ListSecretVersionIdsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Versions` | list<[SecretVersionsListEntry](shapes-1.md#secretversionslistentry)> |  | A list of the versions of the secret. |
| `NextToken` | string | length 1..4096 | Secrets Manager includes this value if there's more output available than what is included in the current response. This can occur even when the response includes no values at all, such as when you ask for a filtered view of a long list. To get the next results, call `ListSecretVersionIds` again with this value. |
| `ARN` | string | length 20..2048 | The ARN of the secret. |
| `Name` | string | length 1..256 | The name of the secret. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `ListSecretVersionIds`, lines 1911-1942 of the model file, verbatim): To list all of the secret versions associated with a secret

```json
          {
            "title": "To list all of the secret versions associated with a secret",
            "documentation": "The following example shows how to retrieve a list of all of the versions of a secret, including those without any staging labels.",
            "input": {
              "SecretId": "MyTestDatabaseSecret",
              "IncludeDeprecated": true
            },
            "output": {
              "Versions": [
                {
                  "VersionId": "EXAMPLE1-90ab-cdef-fedc-ba987EXAMPLE",
                  "VersionStages": [
                    "AWSPREVIOUS"
                  ],
                  "CreatedDate": 1523477145.713
                },
                {
                  "VersionId": "EXAMPLE2-90ab-cdef-fedc-ba987EXAMPLE",
                  "VersionStages": [
                    "AWSCURRENT"
                  ],
                  "CreatedDate": 1523486221.391
                },
                {
                  "CreatedDate": 1511974462.36,
                  "VersionId": "EXAMPLE3-90ab-cdef-fedc-ba987EXAMPLE;"
                }
              ],
              "ARN": "arn:aws:secretsmanager:us-west-2:123456789012:secret:MyTestDatabaseSecret-a1b2c3",
              "Name": "MyTestDatabaseSecret"
            }
          }
```

### `ListSecrets`

- Lists the secrets that are stored by Secrets Manager in the Amazon Web Services account, not including secrets that are marked for deletion. To see secrets marked for deletion, use the Secrets Manager console.<br>All Secrets Manager operations are eventually consistent. ListSecrets might not reflect changes from the last five minutes. You can get more recent information for a specific secret by calling DescribeSecret.<br>To list the versions of a secret, use ListSecretVersionIds.<br>To retrieve the values for the secrets, call BatchGetSecretValue or GetSecretValue.<br>For information about finding secrets in the console, see [Find secrets in Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/manage_search-secret.html).<br>Secrets Manager generates a CloudTrail log entry when you call this action. Do not include sensitive information in request parameters because it might be logged. For more information, see [Logging Secrets Manager events with CloudTrail](https://docs.aws.amazon.com/secretsmanager/latest/userguide/retrieve-ct-entries.html).<br>Required permissions: `secretsmanager:ListSecrets`. For more information, see [IAM policy actions for Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/reference_iam-permissions.html#reference_iam-permissions_actions) and [Authentication and access control in Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access.html).
- HTTP: `POST /` with `X-Amz-Target: secretsmanager.ListSecrets`
- CLI: `aws secretsmanager list-secrets`
- boto3: `list_secrets` (client `secretsmanager`)
- IAM actions: `secretsmanager:ListSecrets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListSecretsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IncludePlannedDeletion` | boolean | no |  | Specifies whether to include secrets scheduled for deletion. By default, secrets scheduled for deletion aren't included. |
| `MaxResults` | integer | no | range 1..100 | The number of results to include in the response.<br>If there are more results available, in the response, Secrets Manager includes `NextToken`. To get the next results, call `ListSecrets` again with the value from `NextToken`. |
| `NextToken` | string | no | length 1..4096 | A token that indicates where the output should continue from, if a previous call did not show all results. To get the next results, call `ListSecrets` again with this value. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no | length 0..10 | The filters to apply to the list of secrets. |
| `SortOrder` | [SortOrderType](shapes-1.md#sortordertype) | no |  | Secrets are listed by `CreatedDate`. |
| `SortBy` | [SortByType](shapes-1.md#sortbytype) | no |  | If not specified, secrets are listed by `CreatedDate`. |

Response (`ListSecretsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SecretList` | list<[SecretListEntry](shapes-1.md#secretlistentry)> |  | A list of the secrets in the account. |
| `NextToken` | string | length 1..4096 | Secrets Manager includes this value if there's more output available than what is included in the current response. This can occur even when the response includes no values at all, such as when you ask for a filtered view of a long list. To get the next results, call `ListSecrets` again with this value. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

Example from the model (`smithy.api#examples` of `ListSecrets`, lines 2042-2071 of the model file, verbatim): To list the secrets in your account

```json
          {
            "title": "To list the secrets in your account",
            "documentation": "The following example shows how to list all of the secrets in your account.",
            "output": {
              "SecretList": [
                {
                  "ARN": "arn:aws:secretsmanager:us-west-2:123456789012:secret:MyTestDatabaseSecret-a1b2c3",
                  "Name": "MyTestDatabaseSecret",
                  "Description": "My test database secret",
                  "LastChangedDate": 1523477145.729,
                  "SecretVersionsToStages": {
                    "EXAMPLE1-90ab-cdef-fedc-ba987EXAMPLE": [
                      "AWSCURRENT"
                    ]
                  }
                },
                {
                  "ARN": "arn:aws:secretsmanager:us-west-2:123456789012:secret:MyTestDatabaseSecret1-d4e5f6",
                  "Name": "MyTestDatabaseSecret1",
                  "Description": "Another secret created for a different database",
                  "LastChangedDate": 1523482025.685,
                  "SecretVersionsToStages": {
                    "EXAMPLE2-90ab-cdef-fedc-ba987EXAMPLE": [
                      "AWSCURRENT"
                    ]
                  }
                }
              ]
            }
          }
```

### `PutResourcePolicy`

- Attaches a resource-based permission policy to a secret. A resource-based policy is optional. For more information, see [Authentication and access control for Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access.html)<br>For information about attaching a policy in the console, see [Attach a permissions policy to a secret](https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access_resource-based-policies.html).<br>Secrets Manager generates a CloudTrail log entry when you call this action. Do not include sensitive information in request parameters because it might be logged. For more information, see [Logging Secrets Manager events with CloudTrail](https://docs.aws.amazon.com/secretsmanager/latest/userguide/retrieve-ct-entries.html).<br>Required permissions: `secretsmanager:PutResourcePolicy`. For more information, see [IAM policy actions for Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/reference_iam-permissions.html#reference_iam-permissions_actions) and [Authentication and access control in Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access.html).
- HTTP: `POST /` with `X-Amz-Target: secretsmanager.PutResourcePolicy`
- CLI: `aws secretsmanager put-resource-policy`
- boto3: `put_resource_policy` (client `secretsmanager`)
- IAM actions: `secretsmanager:PutResourcePolicy`

Request (`PutResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretId` | string | yes | length 1..2048 | The ARN or name of the secret to attach the resource-based policy.<br>For an ARN, we recommend that you specify a complete ARN rather than a partial ARN. See [Finding a secret from a partial ARN](https://docs.aws.amazon.com/secretsmanager/latest/userguide/troubleshoot.html#ARN_secretnamehyphen). |
| `ResourcePolicy` | string | yes | length 1..20480 | A JSON-formatted string for an Amazon Web Services resource-based policy. For example policies, see [Permissions policy examples](https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access_examples.html). |
| `PolicyName` | string | no | length 1..64; pattern `^[0-9A-Za-z\-\_]+$` | The name of the resource policy to attach. If you don't specify this field, Secrets Manager uses `default`. You can only attach the `default` policy; if you specify any other name, the operation returns an `InvalidParameterException`. |
| `BlockPublicPolicy` | boolean | no |  | Specifies whether to block resource-based policies that allow broad access to the secret, for example those that use a wildcard for the principal. By default, public policies aren't blocked.<br>Important:<br>Resource policy validation and the BlockPublicPolicy parameter help protect your resources by preventing public access from being granted through the resource policies that are directly attached to your secrets. In addition to using these features, carefully inspect the following policies to confirm that they do not grant public access:<br>- Identity-based policies attached to associated Amazon Web Services principals (for example, IAM roles)<br>- Resource-based policies attached to associated Amazon Web Services resources (for example, Key Management Service (KMS) keys)<br>To review permissions to your secrets, see [Determine who has permissions to your secrets](https://docs.aws.amazon.com/secretsmanager/latest/userguide/determine-acccess_examine-iam-policies.html). |

Response (`PutResourcePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ARN` | string | length 20..2048 | The ARN of the secret. |
| `Name` | string | length 1..512 | The name of the secret. |
| `PolicyName` | string | length 1..64; pattern `^[0-9A-Za-z\-\_]+$` | The name of the resource policy. If you didn't specify `PolicyName` in the request, this is `default`. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`MalformedPolicyDocumentException`](shapes-1.md#malformedpolicydocumentexception), [`PublicPolicyException`](shapes-1.md#publicpolicyexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `PutResourcePolicy`, lines 2300-2312 of the model file, verbatim): To add a resource-based policy to a secret

```json
          {
            "title": "To add a resource-based policy to a secret",
            "documentation": "The following example shows how to add a resource-based policy to a secret.",
            "input": {
              "SecretId": "MyTestDatabaseSecret",
              "ResourcePolicy": "{\n\"Version\":\"2012-10-17\",\n\"Statement\":[{\n\"Effect\":\"Allow\",\n\"Principal\":{\n\"AWS\":\"arn:aws:iam::123456789012:root\"\n},\n\"Action\":\"secretsmanager:GetSecretValue\",\n\"Resource\":\"*\"\n}]\n}"
            },
            "output": {
              "ARN": "arn:aws:secretsmanager:us-west-2:123456789012:secret:MyTestDatabaseSecret-a1b2c3",
              "Name": "MyTestDatabaseSecret",
              "PolicyName": "default"
            }
          }
```

### `PutSecretValue`

- Creates a new version of your secret by creating a new encrypted value and attaching it to the secret. version can contain a new `SecretString` value or a new `SecretBinary` value.<br>Do not call `PutSecretValue` at a sustained rate of more than once every 10 minutes. When you update the secret value, Secrets Manager creates a new version of the secret. Secrets Manager keeps 100 of the most recent versions, but it keeps all secret versions created in the last 24 hours. If you call `PutSecretValue` more than once every 10 minutes, you will create more versions than Secrets Manager removes, and you will reach the quota for secret versions.<br>You can specify the staging labels to attach to the new version in `VersionStages`. If you don't include `VersionStages`, then Secrets Manager automatically moves the staging label `AWSCURRENT` to this version. If this operation creates the first version for the secret, then Secrets Manager automatically attaches the staging label `AWSCURRENT` to it. If this operation moves the staging label `AWSCURRENT` from another version to this version, then Secrets Manager also automatically moves the staging label `AWSPREVIOUS` to the version that `AWSCURRENT` was removed from.<br>This operation is idempotent. If you call this operation with a `ClientRequestToken` that matches an existing version's VersionId, and you specify the same secret data, the operation succeeds but does nothing. However, if the secret data is different, then the operation fails because you can't modify an existing version; you can only create new ones.<br>Secrets Manager generates a CloudTrail log entry when you call this action. Do not include sensitive information in request parameters except `SecretBinary`, `SecretString`, or `RotationToken` because it might be logged. For more information, see [Logging Secrets Manager events with CloudTrail](https://docs.aws.amazon.com/secretsmanager/latest/userguide/retrieve-ct-entries.html).<br>Required permissions: `secretsmanager:PutSecretValue`. For more information, see [IAM policy actions for Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/reference_iam-permissions.html#reference_iam-permissions_actions) and [Authentication and access control in Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access.html).<br>Important:<br>When you enter commands in a command shell, there is a risk of the command history being accessed or utilities having access to your command parameters. This is a concern if the command includes the value of a secret. Learn how to [Mitigate the risks of using command-line tools to store Secrets Manager secrets](https://docs.aws.amazon.com/secretsmanager/latest/userguide/security_cli-exposure-risks.html).
- HTTP: `POST /` with `X-Amz-Target: secretsmanager.PutSecretValue`
- CLI: `aws secretsmanager put-secret-value`
- boto3: `put_secret_value` (client `secretsmanager`)
- IAM actions: `secretsmanager:PutSecretValue`

Request (`PutSecretValueRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretId` | string | yes | length 1..2048 | The ARN or name of the secret to add a new version to.<br>For an ARN, we recommend that you specify a complete ARN rather than a partial ARN. See [Finding a secret from a partial ARN](https://docs.aws.amazon.com/secretsmanager/latest/userguide/troubleshoot.html#ARN_secretnamehyphen).<br>If the secret doesn't already exist, use `CreateSecret` instead. |
| `ClientRequestToken` | string | no | length 32..64 | A unique identifier for the new version of the secret.<br>Note:<br>If you use the Amazon Web Services CLI or one of the Amazon Web Services SDKs to call this operation, then you can leave this parameter empty. The CLI or SDK generates a random UUID for you and includes it as the value for this parameter in the request.<br>If you generate a raw HTTP request to the Secrets Manager service endpoint, then you must generate a `ClientRequestToken` and include it in the request.<br>This value helps ensure idempotency. Secrets Manager uses this value to prevent the accidental creation of duplicate versions if there are failures and retries during a rotation. We recommend that you generate a [UUID-type](https://wikipedia.org/wiki/Universally_unique_identifier) value to ensure uniqueness of your versions within the specified secret.<br>- If the `ClientRequestToken` value isn't already associated with a version of the secret then a new version of the secret is created.<br>- If a version with this value already exists and that version's `SecretString` or `SecretBinary` values are the same as those in the request then the request is ignored. The operation is idempotent.<br>- If a version with this value already exists and the version of the `SecretString` and `SecretBinary` values are different from those in the request, then the request fails because you can't modify a secret version. You can only create new versions to store new secret values.<br>This value becomes the `VersionId` of the new version. |
| `SecretBinary` | blob | no | length 1..65536; sensitive | The binary data to encrypt and store in the new version of the secret. To use this parameter in the command-line tools, we recommend that you store your binary data in a file and then pass the contents of the file as a parameter.<br>You must include `SecretBinary` or `SecretString`, but not both.<br>You can't access this value from the Secrets Manager console.<br>Sensitive: This field contains sensitive information, so the service does not include it in CloudTrail log entries. If you create your own log entries, you must also avoid logging the information in this field. |
| `SecretString` | string | no | length 1..65536; sensitive | The text to encrypt and store in the new version of the secret.<br>You must include `SecretBinary` or `SecretString`, but not both.<br>We recommend you create the secret string as JSON key/value pairs, as shown in the example.<br>Sensitive: This field contains sensitive information, so the service does not include it in CloudTrail log entries. If you create your own log entries, you must also avoid logging the information in this field. |
| `VersionStages` | list<string> | no | length 1..20 | A list of staging labels to attach to this version of the secret. Secrets Manager uses staging labels to track versions of a secret through the rotation process.<br>If you specify a staging label that's already associated with a different version of the same secret, then Secrets Manager removes the label from the other version and attaches it to this version. If you specify `AWSCURRENT`, and it is already attached to another version, then Secrets Manager also moves the staging label `AWSPREVIOUS` to the version that `AWSCURRENT` was removed from.<br>If you don't include `VersionStages`, then Secrets Manager automatically moves the staging label `AWSCURRENT` to this version. |
| `RotationToken` | string | no | length 36..256; pattern `^[a-zA-Z0-9\-]+$`; sensitive | A unique identifier that indicates the source of the request. Required for secret rotations using an IAM assumed role or cross-account rotation, in which you rotate a secret in one account by using a Lambda rotation function in another account. In both cases, the rotation function assumes an IAM role to call Secrets Manager, and then Secrets Manager validates the identity using the token. For more information, see [How rotation works](https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotating-secrets.html) and [Rotation by Lambda functions](https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotate-secrets_lambda).<br>Sensitive: This field contains sensitive information, so the service does not include it in CloudTrail log entries. If you create your own log entries, you must also avoid logging the information in this field. |

Response (`PutSecretValueResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ARN` | string | length 20..2048 | The ARN of the secret. |
| `Name` | string | length 1..256 | The name of the secret. |
| `VersionId` | string | length 32..64 | The unique identifier of the version of the secret. |
| `VersionStages` | list<string> | length 1..20 | The list of staging labels that are currently attached to this version of the secret. Secrets Manager uses staging labels to track a version as it progresses through the secret rotation process. |

Errors: [`DecryptionFailure`](shapes-1.md#decryptionfailure), [`EncryptionFailure`](shapes-1.md#encryptionfailure), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceExistsException`](shapes-1.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `PutSecretValue`, lines 2414-2430 of the model file, verbatim): To store a secret value in a new version of a secret

```json
          {
            "title": "To store a secret value in a new version of a secret",
            "documentation": "The following example shows how to create a new version of the secret. Alternatively, you can use the update-secret command.",
            "input": {
              "SecretId": "MyTestDatabaseSecret",
              "SecretString": "{\"username\":\"david\",\"password\":\"EXAMPLE-PASSWORD\"}",
              "ClientRequestToken": "EXAMPLE2-90ab-cdef-fedc-ba987EXAMPLE"
            },
            "output": {
              "ARN": "arn:aws:secretsmanager:us-west-2:123456789012:secret:MyTestDatabaseSecret-a1b2c3",
              "Name": "MyTestDatabaseSecret",
              "VersionId": "EXAMPLE2-90ab-cdef-fedc-ba987EXAMPLE",
              "VersionStages": [
                "AWSCURRENT"
              ]
            }
          }
```

### `RemoveRegionsFromReplication`

- For a secret that is replicated to other Regions, deletes the secret replicas from the Regions you specify.<br>Secrets Manager generates a CloudTrail log entry when you call this action. Do not include sensitive information in request parameters because it might be logged. For more information, see [Logging Secrets Manager events with CloudTrail](https://docs.aws.amazon.com/secretsmanager/latest/userguide/retrieve-ct-entries.html).<br>Required permissions: `secretsmanager:RemoveRegionsFromReplication`. For more information, see [IAM policy actions for Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/reference_iam-permissions.html#reference_iam-permissions_actions) and [Authentication and access control in Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access.html).
- HTTP: `POST /` with `X-Amz-Target: secretsmanager.RemoveRegionsFromReplication`
- CLI: `aws secretsmanager remove-regions-from-replication`
- boto3: `remove_regions_from_replication` (client `secretsmanager`)
- IAM actions: `secretsmanager:RemoveRegionsFromReplication`

Request (`RemoveRegionsFromReplicationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretId` | string | yes | length 1..2048 | The ARN or name of the secret. |
| `RemoveReplicaRegions` | list<string> | yes | length 1.. | The Regions of the replicas to remove. |

Response (`RemoveRegionsFromReplicationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ARN` | string | length 20..2048 | The ARN of the primary secret. |
| `ReplicationStatus` | list<[ReplicationStatusType](shapes-1.md#replicationstatustype)> |  | The status of replicas for this secret after you remove Regions. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ReplicateSecretToRegions`

- Replicates the secret to a new Regions. See [Multi-Region secrets](https://docs.aws.amazon.com/secretsmanager/latest/userguide/create-manage-multi-region-secrets.html).<br>Secrets Manager generates a CloudTrail log entry when you call this action. Do not include sensitive information in request parameters because it might be logged. For more information, see [Logging Secrets Manager events with CloudTrail](https://docs.aws.amazon.com/secretsmanager/latest/userguide/retrieve-ct-entries.html).<br>Required permissions: `secretsmanager:ReplicateSecretToRegions`. If the primary secret is encrypted with a KMS key other than `aws/secretsmanager`, you also need `kms:Decrypt` permission to the key. To encrypt the replicated secret with a KMS key other than `aws/secretsmanager`, you need `kms:GenerateDataKey` and `kms:Encrypt` to the key. For more information, see [IAM policy actions for Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/reference_iam-permissions.html#reference_iam-permissions_actions) and [Authentication and access control in Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access.html).
- HTTP: `POST /` with `X-Amz-Target: secretsmanager.ReplicateSecretToRegions`
- CLI: `aws secretsmanager replicate-secret-to-regions`
- boto3: `replicate_secret_to_regions` (client `secretsmanager`)
- IAM actions: `secretsmanager:ReplicateSecretToRegions`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `kms:Decrypt`, `kms:GenerateDataKey`, `kms:Encrypt`

Request (`ReplicateSecretToRegionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretId` | string | yes | length 1..2048 | The ARN or name of the secret to replicate. |
| `AddReplicaRegions` | list<[ReplicaRegionType](shapes-1.md#replicaregiontype)> | yes | length 1.. | A list of Regions in which to replicate the secret. |
| `ForceOverwriteReplicaSecret` | boolean | no | model default `false` | Specifies whether to overwrite a secret with the same name in the destination Region. By default, secrets aren't overwritten. |

Response (`ReplicateSecretToRegionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ARN` | string | length 20..2048 | The ARN of the primary secret. |
| `ReplicationStatus` | list<[ReplicationStatusType](shapes-1.md#replicationstatustype)> |  | The status of replication. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `ReplicateSecretToRegions`, lines 2679-2701 of the model file, verbatim): Example

```json
          {
            "title": "Example",
            "documentation": "The following example replicates a secret to eu-west-3. The replica is encrypted with the AWS managed key aws/secretsmanager.",
            "input": {
              "SecretId": "MyTestSecret",
              "AddReplicaRegions": [
                {
                  "Region": "eu-west-3"
                }
              ],
              "ForceOverwriteReplicaSecret": true
            },
            "output": {
              "ARN": "arn:aws:secretsmanager:us-west-2:123456789012:secret:MyTestSecret-1a2b3c",
              "ReplicationStatus": [
                {
                  "Region": "eu-west-3",
                  "KmsKeyId": "alias/aws/secretsmanager",
                  "Status": "InProgress"
                }
              ]
            }
          }
```

### `RestoreSecret`

- Cancels the scheduled deletion of a secret by removing the `DeletedDate` time stamp. You can access a secret again after it has been restored.<br>Secrets Manager generates a CloudTrail log entry when you call this action. Do not include sensitive information in request parameters because it might be logged. For more information, see [Logging Secrets Manager events with CloudTrail](https://docs.aws.amazon.com/secretsmanager/latest/userguide/retrieve-ct-entries.html).<br>Required permissions: `secretsmanager:RestoreSecret`. For more information, see [IAM policy actions for Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/reference_iam-permissions.html#reference_iam-permissions_actions) and [Authentication and access control in Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access.html).
- HTTP: `POST /` with `X-Amz-Target: secretsmanager.RestoreSecret`
- CLI: `aws secretsmanager restore-secret`
- boto3: `restore_secret` (client `secretsmanager`)
- IAM actions: `secretsmanager:RestoreSecret`

Request (`RestoreSecretRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretId` | string | yes | length 1..2048 | The ARN or name of the secret to restore.<br>For an ARN, we recommend that you specify a complete ARN rather than a partial ARN. See [Finding a secret from a partial ARN](https://docs.aws.amazon.com/secretsmanager/latest/userguide/troubleshoot.html#ARN_secretnamehyphen). |

Response (`RestoreSecretResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ARN` | string | length 20..2048 | The ARN of the secret that was restored. |
| `Name` | string | length 1..256 | The name of the secret that was restored. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `RestoreSecret`, lines 2889-2899 of the model file, verbatim): To restore a previously deleted secret

```json
          {
            "title": "To restore a previously deleted secret",
            "documentation": "The following example shows how to restore a secret that you previously scheduled for deletion.",
            "input": {
              "SecretId": "MyTestDatabaseSecret"
            },
            "output": {
              "ARN": "arn:aws:secretsmanager:us-west-2:123456789012:secret:MyTestDatabaseSecret-a1b2c3",
              "Name": "MyTestDatabaseSecret"
            }
          }
```

### `RotateSecret`

- Configures and starts the asynchronous process of rotating the secret. For information about rotation, see [Rotate secrets](https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotating-secrets.html) in the Secrets Manager User Guide. If you include the configuration parameters, the operation sets the values for the secret and then immediately starts a rotation. If you don't include the configuration parameters, the operation starts a rotation with the values already stored in the secret.<br>When rotation is successful, the `AWSPENDING` staging label might be attached to the same version as the `AWSCURRENT` version, or it might not be attached to any version. If the `AWSPENDING` staging label is present but not attached to the same version as `AWSCURRENT`, then any later invocation of `RotateSecret` assumes that a previous rotation request is still in progress and returns an error. When rotation is unsuccessful, the `AWSPENDING` staging label might be attached to an empty secret version. For more information, see [Troubleshoot rotation](https://docs.aws.amazon.com/secretsmanager/latest/userguide/troubleshoot_rotation.html) in the Secrets Manager User Guide.<br>Secrets Manager generates a CloudTrail log entry when you call this action. Do not include sensitive information in request parameters because it might be logged. For more information, see [Logging Secrets Manager events with CloudTrail](https://docs.aws.amazon.com/secretsmanager/latest/userguide/retrieve-ct-entries.html).<br>Required permissions: `secretsmanager:RotateSecret`. For more information, see [IAM policy actions for Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/reference_iam-permissions.html#reference_iam-permissions_actions) and [Authentication and access control in Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access.html). You also need `lambda:InvokeFunction` permissions on the rotation function. For more information, see [Permissions for rotation](https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotating-secrets-required-permissions-function.html).
- HTTP: `POST /` with `X-Amz-Target: secretsmanager.RotateSecret`
- CLI: `aws secretsmanager rotate-secret`
- boto3: `rotate_secret` (client `secretsmanager`)
- IAM actions: `secretsmanager:RotateSecret`, `iam:PassRole`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `lambda:InvokeFunction`

Request (`RotateSecretRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretId` | string | yes | length 1..2048 | The ARN or name of the secret to rotate.<br>For an ARN, we recommend that you specify a complete ARN rather than a partial ARN. See [Finding a secret from a partial ARN](https://docs.aws.amazon.com/secretsmanager/latest/userguide/troubleshoot.html#ARN_secretnamehyphen). |
| `ClientRequestToken` | string | no | length 32..64 | A unique identifier for the new version of the secret. You only need to specify this value if you implement your own retry logic and you want to ensure that Secrets Manager doesn't attempt to create a secret version twice.<br>Note:<br>If you use the Amazon Web Services CLI or one of the Amazon Web Services SDKs to call this operation, then you can leave this parameter empty. The CLI or SDK generates a random UUID for you and includes it as the value for this parameter in the request.<br>If you generate a raw HTTP request to the Secrets Manager service endpoint, then you must generate a `ClientRequestToken` and include it in the request.<br>This value helps ensure idempotency. Secrets Manager uses this value to prevent the accidental creation of duplicate versions if there are failures and retries during a rotation. We recommend that you generate a [UUID-type](https://wikipedia.org/wiki/Universally_unique_identifier) value to ensure uniqueness of your versions within the specified secret. |
| `RotationLambdaARN` | string | no | length 0..2048 | For secrets that use a Lambda rotation function to rotate, the ARN of the Lambda rotation function.<br>For secrets that use managed rotation, omit this field. For more information, see [Managed rotation](https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotate-secrets_managed.html) in the Secrets Manager User Guide. |
| `RotationRules` | [RotationRulesType](shapes-1.md#rotationrulestype) | no |  | A structure that defines the rotation configuration for this secret.<br>Important:<br>When changing an existing rotation schedule and setting `RotateImmediately` to `false`:<br>- If using `AutomaticallyAfterDays` or a `ScheduleExpression` with `rate()`, the previously scheduled rotation might still occur.<br>- To prevent unintended rotations, use a `ScheduleExpression` with `cron()` for granular control over rotation windows. |
| `ExternalSecretRotationMetadata` | list<[ExternalSecretRotationMetadataItem](shapes-1.md#externalsecretrotationmetadataitem)> | no |  | The metadata needed to successfully rotate a managed external secret. A list of key value pairs in JSON format specified by the partner. For more information about the required information, see [Using Secrets Manager managed external secrets](https://docs.aws.amazon.com/secretsmanager/latest/userguide/managed-external-secrets.html) |
| `ExternalSecretRotationRoleArn` | string | no | length 20..2048 | The Amazon Resource Name (ARN) of the role that allows Secrets Manager to rotate a secret held by a third-party partner. For more information, see [Security and permissions](https://docs.aws.amazon.com/secretsmanager/latest/userguide/mes-security.html). |
| `RotateImmediately` | boolean | no |  | Specifies whether to rotate the secret immediately or wait until the next scheduled rotation window. The rotation schedule is defined in RotateSecretRequest$RotationRules.<br>The default for `RotateImmediately` is `true`. If you don't specify this value, Secrets Manager rotates the secret immediately.<br>If you set `RotateImmediately` to `false`, Secrets Manager tests the rotation configuration by running the [`testSecret` step](https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotate-secrets_how.html) of the Lambda rotation function. This test creates an `AWSPENDING` version of the secret and then removes it.<br>When changing an existing rotation schedule and setting `RotateImmediately` to `false`:<br>- If using `AutomaticallyAfterDays` or a `ScheduleExpression` with `rate()`, the previously scheduled rotation might still occur.<br>- To prevent unintended rotations, use a `ScheduleExpression` with `cron()` for granular control over rotation windows.<br>Rotation is an asynchronous process. For more information, see [How rotation works](https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotate-secrets_how.html). |

Response (`RotateSecretResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ARN` | string | length 20..2048 | The ARN of the secret. |
| `Name` | string | length 1..256 | The name of the secret. |
| `VersionId` | string | length 32..64 | The ID of the new version of the secret. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `RotateSecret`, lines 2972-2988 of the model file, verbatim): To configure rotation for a secret

```json
          {
            "title": "To configure rotation for a secret",
            "documentation": "The following example configures rotation for a secret using a cron expression. The first rotation happens immediately after the changes are stored in the secret. The rotation schedule is the first and 15th day of every month. The rotation window begins at 4:00 PM UTC and ends at 6:00 PM.",
            "input": {
              "SecretId": "MyTestDatabaseSecret",
              "RotationLambdaARN": "arn:aws:lambda:us-west-2:123456789012:function:MyTestDatabaseRotationLambda",
              "RotationRules": {
                "ScheduleExpression": "cron(0 16 1,15 * ? *)",
                "Duration": "2h"
              }
            },
            "output": {
              "ARN": "arn:aws:secretsmanager:us-west-2:123456789012:secret:MyTestDatabaseSecret-a1b2c3",
              "Name": "MyTestDatabaseSecret",
              "VersionId": "EXAMPLE2-90ab-cdef-fedc-ba987SECRET2"
            }
          },
```

Example from the model (`smithy.api#examples` of `RotateSecret`, lines 2989-3000 of the model file, verbatim): To request an immediate rotation for a secret

```json
          {
            "title": "To request an immediate rotation for a secret",
            "documentation": "The following example requests an immediate invocation of the secret's Lambda rotation function. It assumes that the specified secret already has rotation configured. The rotation function runs asynchronously in the background.",
            "input": {
              "SecretId": "MyTestDatabaseSecret"
            },
            "output": {
              "ARN": "arn:aws:secretsmanager:us-west-2:123456789012:secret:MyTestDatabaseSecret-a1b2c3",
              "Name": "MyTestDatabaseSecret",
              "VersionId": "EXAMPLE2-90ab-cdef-fedc-ba987SECRET2"
            }
          }
```

### `StopReplicationToReplica`

- Removes the link between a replica secret and its primary secret, and stops replication to the replica. You call this operation from the replica account or Region. Depending on the type of replica, the behavior is:<br>- Cross-Region replica: promotes the replica to a standalone primary secret in the replica Region.<br>- Cross-account replica: promotes the replica in your account to a standalone secret and stops replication from its primary secret in the other account. Secrets Manager updates the primary secret's replication status to `Detached` for this replica.<br>To stop cross-account replication from the primary account instead, use DisassociateCrossAccountReplica.<br>Secrets Manager generates a CloudTrail log entry when you call this action. Do not include sensitive information in request parameters because it might be logged. For more information, see [Logging Secrets Manager events with CloudTrail](https://docs.aws.amazon.com/secretsmanager/latest/userguide/retrieve-ct-entries.html).<br>Required permissions: `secretsmanager:StopReplicationToReplica`. For cross-account replica secrets, you must also have `secretsmanager:DeleteResourcePolicy` permissions. For more information, see [IAM policy actions for Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/reference_iam-permissions.html#reference_iam-permissions_actions) and [Authentication and access control in Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access.html).
- HTTP: `POST /` with `X-Amz-Target: secretsmanager.StopReplicationToReplica`
- CLI: `aws secretsmanager stop-replication-to-replica`
- boto3: `stop_replication_to_replica` (client `secretsmanager`)
- IAM actions: `secretsmanager:DeleteResourcePolicy`, `secretsmanager:StopReplicationToReplica`

Request (`StopReplicationToReplicaRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretId` | string | yes | length 1..2048 | The ARN or name of the replica secret.<br>For a cross-region replica, the replica ARN is the same as the original primary secret ARN except that the Region is changed to the replica Region. For a cross-account replica, this is the ARN or name of the replica secret in your account. |

Response (`StopReplicationToReplicaResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ARN` | string | length 20..2048 | The ARN of the promoted secret. For a cross-region replica, this ARN is the same as the original primary secret's ARN except that the Region is changed. For a cross-account replica, this is the ARN of the promoted secret in your account. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `StopReplicationToReplica`, lines 3593-3602 of the model file, verbatim): To stop cross-account replication from the replica account

```json
          {
            "title": "To stop cross-account replication from the replica account",
            "documentation": "The following example, called from the replica account, unlinks a cross-account replica secret from its primary secret in another account and stops replication. The secret remains in the replica account as a standalone secret.",
            "input": {
              "SecretId": "arn:aws:secretsmanager:us-west-2:222222222222:secret:MyReplicaSecret-a1b2c3"
            },
            "output": {
              "ARN": "arn:aws:secretsmanager:us-west-2:222222222222:secret:MyReplicaSecret-a1b2c3"
            }
          }
```

### `TagResource`

- Attaches tags to a secret. Tags consist of a key name and a value. Tags are part of the secret's metadata. They are not associated with specific versions of the secret. This operation appends tags to the existing list of tags.<br>For tag quotas and naming restrictions, see [Service quotas for Tagging](https://docs.aws.amazon.com/general/latest/gr/arg.html#taged-reference-quotas) in the Amazon Web Services General Reference guide.<br>Important:<br>If you use tags as part of your security strategy, then adding or removing a tag can change permissions. If successfully completing this operation would result in you losing your permissions for this secret, then the operation is blocked and returns an Access Denied error.<br>Secrets Manager generates a CloudTrail log entry when you call this action. Do not include sensitive information in request parameters because it might be logged. For more information, see [Logging Secrets Manager events with CloudTrail](https://docs.aws.amazon.com/secretsmanager/latest/userguide/retrieve-ct-entries.html).<br>Required permissions: `secretsmanager:TagResource`. For more information, see [IAM policy actions for Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/reference_iam-permissions.html#reference_iam-permissions_actions) and [Authentication and access control in Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access.html).
- HTTP: `POST /` with `X-Amz-Target: secretsmanager.TagResource`
- CLI: `aws secretsmanager tag-resource`
- boto3: `tag_resource` (client `secretsmanager`)
- IAM actions: `secretsmanager:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretId` | string | yes | length 1..2048 | The identifier for the secret to attach tags to. You can specify either the Amazon Resource Name (ARN) or the friendly name of the secret.<br>For an ARN, we recommend that you specify a complete ARN rather than a partial ARN. See [Finding a secret from a partial ARN](https://docs.aws.amazon.com/secretsmanager/latest/userguide/troubleshoot.html#ARN_secretnamehyphen). |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes |  | The tags to attach to the secret as a JSON text string argument. Each element in the list consists of a `Key` and a `Value`.<br>For storing multiple values, we recommend that you use a JSON text string argument and specify key/value pairs. For more information, see [Specifying parameter values for the Amazon Web Services CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters.html) in the Amazon Web Services CLI User Guide. |

Response: none

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `TagResource`, lines 3701-3717 of the model file, verbatim): To add tags to a secret

```json
          {
            "title": "To add tags to a secret",
            "documentation": "The following example shows how to attach two tags each with a Key and Value to a secret. There is no output from this API. To see the result, use the DescribeSecret operation.",
            "input": {
              "SecretId": "MyExampleSecret",
              "Tags": [
                {
                  "Key": "FirstTag",
                  "Value": "SomeValue"
                },
                {
                  "Key": "SecondTag",
                  "Value": "AnotherValue"
                }
              ]
            }
          }
```

### `UntagResource`

- Removes specific tags from a secret.<br>This operation is idempotent. If a requested tag is not attached to the secret, no error is returned and the secret metadata is unchanged.<br>Important:<br>If you use tags as part of your security strategy, then removing a tag can change permissions. If successfully completing this operation would result in you losing your permissions for this secret, then the operation is blocked and returns an Access Denied error.<br>Secrets Manager generates a CloudTrail log entry when you call this action. Do not include sensitive information in request parameters because it might be logged. For more information, see [Logging Secrets Manager events with CloudTrail](https://docs.aws.amazon.com/secretsmanager/latest/userguide/retrieve-ct-entries.html).<br>Required permissions: `secretsmanager:UntagResource`. For more information, see [IAM policy actions for Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/reference_iam-permissions.html#reference_iam-permissions_actions) and [Authentication and access control in Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access.html).
- HTTP: `POST /` with `X-Amz-Target: secretsmanager.UntagResource`
- CLI: `aws secretsmanager untag-resource`
- boto3: `untag_resource` (client `secretsmanager`)
- IAM actions: `secretsmanager:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretId` | string | yes | length 1..2048 | The ARN or name of the secret.<br>For an ARN, we recommend that you specify a complete ARN rather than a partial ARN. See [Finding a secret from a partial ARN](https://docs.aws.amazon.com/secretsmanager/latest/userguide/troubleshoot.html#ARN_secretnamehyphen). |
| `TagKeys` | list<string> | yes |  | A list of tag key names to remove from the secret. You don't specify the value. Both the key and its associated value are removed.<br>This parameter requires a JSON text string argument.<br>For storing multiple values, we recommend that you use a JSON text string argument and specify key/value pairs. For more information, see [Specifying parameter values for the Amazon Web Services CLI](https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters.html) in the Amazon Web Services CLI User Guide. |

Response: none

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `UntagResource`, lines 3780-3790 of the model file, verbatim): To remove tags from a secret

```json
          {
            "title": "To remove tags from a secret",
            "documentation": "The following example shows how to remove two tags from a secret's metadata. For each, both the tag and the associated value are removed. There is no output from this API. To see the result, use the DescribeSecret operation.",
            "input": {
              "SecretId": "MyTestDatabaseSecret",
              "TagKeys": [
                "FirstTag",
                "SecondTag"
              ]
            }
          }
```

### `UpdateSecret`

- Modifies the details of a secret, including metadata and the secret value. To change the secret value, you can also use PutSecretValue.<br>To change the rotation configuration of a secret, use RotateSecret instead.<br>To change a secret so that it is managed by another service, you need to recreate the secret in that service. See [Secrets Manager secrets managed by other Amazon Web Services services](https://docs.aws.amazon.com/secretsmanager/latest/userguide/service-linked-secrets.html).<br>We recommend you avoid calling `UpdateSecret` at a sustained rate of more than once every 10 minutes. When you call `UpdateSecret` to update the secret value, Secrets Manager creates a new version of the secret. Secrets Manager removes outdated versions when there are more than 100, but it does not remove versions created less than 24 hours ago. If you update the secret value more than once every 10 minutes, you create more versions than Secrets Manager removes, and you will reach the quota for secret versions.<br>If you include `SecretString` or `SecretBinary` to create a new secret version, Secrets Manager automatically moves the staging label `AWSCURRENT` to the new version. Then it attaches the label `AWSPREVIOUS` to the version that `AWSCURRENT` was removed from.<br>If you call this operation with a `ClientRequestToken` that matches an existing version's `VersionId`, the operation results in an error. You can't modify an existing version, you can only create a new version. To remove a version, remove all staging labels from it. See UpdateSecretVersionStage.<br>Secrets Manager generates a CloudTrail log entry when you call this action. Do not include sensitive information in request parameters except `SecretBinary` or `SecretString` because it might be logged. For more information, see [Logging Secrets Manager events with CloudTrail](https://docs.aws.amazon.com/secretsmanager/latest/userguide/retrieve-ct-entries.html).<br>Required permissions: `secretsmanager:UpdateSecret`. For more information, see [IAM policy actions for Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/reference_iam-permissions.html#reference_iam-permissions_actions) and [Authentication and access control in Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access.html). If you use a customer managed key, you must also have `kms:GenerateDataKey`, `kms:Encrypt`, and `kms:Decrypt` permissions on the key. If you change the KMS key and you don't have `kms:Encrypt` permission to the new key, Secrets Manager does not re-encrypt existing secret versions with the new key. For more information, see [Secret encryption and decryption](https://docs.aws.amazon.com/secretsmanager/latest/userguide/security-encryption.html).<br>Important:<br>When you enter commands in a command shell, there is a risk of the command history being accessed or utilities having access to your command parameters. This is a concern if the command includes the value of a secret. Learn how to [Mitigate the risks of using command-line tools to store Secrets Manager secrets](https://docs.aws.amazon.com/secretsmanager/latest/userguide/security_cli-exposure-risks.html).
- HTTP: `POST /` with `X-Amz-Target: secretsmanager.UpdateSecret`
- CLI: `aws secretsmanager update-secret`
- boto3: `update_secret` (client `secretsmanager`)
- IAM actions: `secretsmanager:UpdateSecret`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `kms:GenerateDataKey`, `kms:Encrypt`, `kms:Decrypt`

Request (`UpdateSecretRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretId` | string | yes | length 1..2048 | The ARN or name of the secret.<br>For an ARN, we recommend that you specify a complete ARN rather than a partial ARN. See [Finding a secret from a partial ARN](https://docs.aws.amazon.com/secretsmanager/latest/userguide/troubleshoot.html#ARN_secretnamehyphen). |
| `ClientRequestToken` | string | no | length 32..64 | If you include `SecretString` or `SecretBinary`, then Secrets Manager creates a new version for the secret, and this parameter specifies the unique identifier for the new version.<br>Note:<br>If you use the Amazon Web Services CLI or one of the Amazon Web Services SDKs to call this operation, then you can leave this parameter empty. The CLI or SDK generates a random UUID for you and includes it as the value for this parameter in the request.<br>If you generate a raw HTTP request to the Secrets Manager service endpoint, then you must generate a `ClientRequestToken` and include it in the request.<br>This value helps ensure idempotency. Secrets Manager uses this value to prevent the accidental creation of duplicate versions if there are failures and retries during a rotation. We recommend that you generate a [UUID-type](https://wikipedia.org/wiki/Universally_unique_identifier) value to ensure uniqueness of your versions within the specified secret. |
| `Description` | string | no | length 0..2048 | The description of the secret. |
| `KmsKeyId` | string | no | length 0..2048 | The ARN, key ID, or alias of the KMS key that Secrets Manager uses to encrypt new secret versions as well as any existing versions with the staging labels `AWSCURRENT`, `AWSPENDING`, or `AWSPREVIOUS`. If you don't have `kms:Encrypt` permission to the new key, Secrets Manager does not re-encrypt existing secret versions with the new key. For more information about versions and staging labels, see [Concepts: Version](https://docs.aws.amazon.com/secretsmanager/latest/userguide/getting-started.html#term_version).<br>A key alias is always prefixed by `alias/`, for example `alias/aws/secretsmanager`. For more information, see [About aliases](https://docs.aws.amazon.com/kms/latest/developerguide/alias-about.html).<br>If you set this to an empty string, Secrets Manager uses the Amazon Web Services managed key `aws/secretsmanager`. If this key doesn't already exist in your account, then Secrets Manager creates it for you automatically. All users and roles in the Amazon Web Services account automatically have access to use `aws/secretsmanager`. Creating `aws/secretsmanager` can result in a one-time significant delay in returning the result.<br>Important:<br>You can only use the Amazon Web Services managed key `aws/secretsmanager` if you call this operation using credentials from the same Amazon Web Services account that owns the secret. If the secret is in a different account, then you must use a customer managed key and provide the ARN of that KMS key in this field. The user making the call must have permissions to both the secret and the KMS key in their respective accounts. |
| `SecretBinary` | blob | no | length 1..65536; sensitive | The binary data to encrypt and store in the new version of the secret. We recommend that you store your binary data in a file and then pass the contents of the file as a parameter.<br>Either `SecretBinary` or `SecretString` must have a value, but not both.<br>You can't access this parameter in the Secrets Manager console.<br>Sensitive: This field contains sensitive information, so the service does not include it in CloudTrail log entries. If you create your own log entries, you must also avoid logging the information in this field. |
| `SecretString` | string | no | length 1..65536; sensitive | The text data to encrypt and store in the new version of the secret. We recommend you use a JSON structure of key/value pairs for your secret value.<br>Either `SecretBinary` or `SecretString` must have a value, but not both.<br>Sensitive: This field contains sensitive information, so the service does not include it in CloudTrail log entries. If you create your own log entries, you must also avoid logging the information in this field. |
| `Type` | string | no | length 0..256 | The exact string that identifies the third-party partner that holds the external secret. For more information, see [Managed external secret partners](https://docs.aws.amazon.com/secretsmanager/latest/userguide/mes-partners.html). |

Response (`UpdateSecretResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ARN` | string | length 20..2048 | The ARN of the secret that was updated. |
| `Name` | string | length 1..256 | The name of the secret that was updated. |
| `VersionId` | string | length 32..64 | If Secrets Manager created a new version of the secret during this operation, then `VersionId` contains the unique identifier of the new version. |

Errors: [`DecryptionFailure`](shapes-1.md#decryptionfailure), [`EncryptionFailure`](shapes-1.md#encryptionfailure), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MalformedPolicyDocumentException`](shapes-1.md#malformedpolicydocumentexception), [`PreconditionNotMetException`](shapes-1.md#preconditionnotmetexception), [`ResourceExistsException`](shapes-1.md#resourceexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `UpdateSecret`, lines 3872-3884 of the model file, verbatim): To update the description of a secret

```json
          {
            "title": "To update the description of a secret",
            "documentation": "The following example shows how to modify the description of a secret.",
            "input": {
              "SecretId": "MyTestDatabaseSecret",
              "Description": "This is a new description for the secret.",
              "ClientRequestToken": "EXAMPLE1-90ab-cdef-fedc-ba987EXAMPLE"
            },
            "output": {
              "ARN": "arn:aws:secretsmanager:us-west-2:123456789012:secret:MyTestDatabaseSecret-a1b2c3",
              "Name": "MyTestDatabaseSecret"
            }
          },
```

Example from the model (`smithy.api#examples` of `UpdateSecret`, lines 3885-3896 of the model file, verbatim): To update the KMS key associated with a secret

```json
          {
            "title": "To update the KMS key associated with a secret",
            "documentation": "This example shows how to update the KMS customer managed key (CMK) used to encrypt the secret value. The KMS CMK must be in the same region as the secret.",
            "input": {
              "SecretId": "MyTestDatabaseSecret",
              "KmsKeyId": "arn:aws:kms:us-west-2:123456789012:key/EXAMPLE2-90ab-cdef-fedc-ba987EXAMPLE"
            },
            "output": {
              "ARN": "arn:aws:secretsmanager:us-west-2:123456789012:secret:MyTestDatabaseSecret-a1b2c3",
              "Name": "MyTestDatabaseSecret"
            }
          }
```

### `UpdateSecretVersionStage`

- Modifies the staging labels attached to a version of a secret. Secrets Manager uses staging labels to track a version as it progresses through the secret rotation process. Each staging label can be attached to only one version at a time. To add a staging label to a version when it is already attached to another version, Secrets Manager first removes it from the other version first and then attaches it to this one. For more information about versions and staging labels, see [Concepts: Version](https://docs.aws.amazon.com/secretsmanager/latest/userguide/getting-started.html#term_version).<br>The staging labels that you specify in the `VersionStage` parameter are added to the existing list of staging labels for the version.<br>You can move the `AWSCURRENT` staging label to this version by including it in this call.<br>Note:<br>Whenever you move `AWSCURRENT`, Secrets Manager automatically moves the label `AWSPREVIOUS` to the version that `AWSCURRENT` was removed from.<br>If this action results in the last label being removed from a version, then the version is considered to be 'deprecated' and can be deleted by Secrets Manager.<br>Secrets Manager generates a CloudTrail log entry when you call this action. Do not include sensitive information in request parameters because it might be logged. For more information, see [Logging Secrets Manager events with CloudTrail](https://docs.aws.amazon.com/secretsmanager/latest/userguide/retrieve-ct-entries.html).<br>Required permissions: `secretsmanager:UpdateSecretVersionStage`. For more information, see [IAM policy actions for Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/reference_iam-permissions.html#reference_iam-permissions_actions) and [Authentication and access control in Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access.html).
- HTTP: `POST /` with `X-Amz-Target: secretsmanager.UpdateSecretVersionStage`
- CLI: `aws secretsmanager update-secret-version-stage`
- boto3: `update_secret_version_stage` (client `secretsmanager`)
- IAM actions: `secretsmanager:UpdateSecretVersionStage`

Request (`UpdateSecretVersionStageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretId` | string | yes | length 1..2048 | The ARN or the name of the secret with the version and staging labelsto modify.<br>For an ARN, we recommend that you specify a complete ARN rather than a partial ARN. See [Finding a secret from a partial ARN](https://docs.aws.amazon.com/secretsmanager/latest/userguide/troubleshoot.html#ARN_secretnamehyphen). |
| `VersionStage` | string | yes | length 1..256 | The staging label to add to this version. |
| `RemoveFromVersionId` | string | no | length 32..64 | The ID of the version that the staging label is to be removed from. If the staging label you are trying to attach to one version is already attached to a different version, then you must include this parameter and specify the version that the label is to be removed from. If the label is attached and you either do not specify this parameter, or the version ID does not match, then the operation fails. |
| `MoveToVersionId` | string | no | length 32..64 | The ID of the version to add the staging label to. To remove a label from a version, then do not specify this parameter.<br>If the staging label is already attached to a different version of the secret, then you must also specify the `RemoveFromVersionId` parameter. |

Response (`UpdateSecretVersionStageResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ARN` | string | length 20..2048 | The ARN of the secret that was updated. |
| `Name` | string | length 1..256 | The name of the secret that was updated. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `UpdateSecretVersionStage`, lines 4006-4018 of the model file, verbatim): To add a staging label attached to a version of a secret

```json
          {
            "title": "To add a staging label attached to a version of a secret",
            "documentation": "The following example shows you how to add a staging label to a version of a secret. You can review the results by running the operation ListSecretVersionIds and viewing the VersionStages response field for the affected version.",
            "input": {
              "SecretId": "MyTestDatabaseSecret",
              "VersionStage": "STAGINGLABEL1",
              "MoveToVersionId": "EXAMPLE1-90ab-cdef-fedc-ba987SECRET1"
            },
            "output": {
              "ARN": "arn:aws:secretsmanager:us-west-2:123456789012:secret:MyTestDatabaseSecret-a1b2c3",
              "Name": "MyTestDatabaseSecret"
            }
          },
```

Example from the model (`smithy.api#examples` of `UpdateSecretVersionStage`, lines 4019-4031 of the model file, verbatim): To delete a staging label attached to a version of a secret

```json
          {
            "title": "To delete a staging label attached to a version of a secret",
            "documentation": "The following example shows you how to delete a staging label that is attached to a version of a secret. You can review the results by running the operation ListSecretVersionIds and viewing the VersionStages response field for the affected version.",
            "input": {
              "SecretId": "MyTestDatabaseSecret",
              "VersionStage": "STAGINGLABEL1",
              "RemoveFromVersionId": "EXAMPLE1-90ab-cdef-fedc-ba987SECRET1"
            },
            "output": {
              "ARN": "arn:aws:secretsmanager:us-west-2:123456789012:secret:MyTestDatabaseSecret-a1b2c3",
              "Name": "MyTestDatabaseSecret"
            }
          },
```

Example from the model (`smithy.api#examples` of `UpdateSecretVersionStage`, lines 4032-4045 of the model file, verbatim): To move a staging label from one version of a secret to another

```json
          {
            "title": "To move a staging label from one version of a secret to another",
            "documentation": "The following example shows you how to move a staging label that is attached to one version of a secret to a different version. You can review the results by running the operation ListSecretVersionIds and viewing the VersionStages response field for the affected version.",
            "input": {
              "SecretId": "MyTestDatabaseSecret",
              "VersionStage": "AWSCURRENT",
              "RemoveFromVersionId": "EXAMPLE1-90ab-cdef-fedc-ba987SECRET1",
              "MoveToVersionId": "EXAMPLE2-90ab-cdef-fedc-ba987SECRET2"
            },
            "output": {
              "ARN": "arn:aws:secretsmanager:us-west-2:123456789012:secret:MyTestDatabaseSecret-a1b2c3",
              "Name": "MyTestDatabaseSecret"
            }
          }
```

### `ValidateResourcePolicy`

- Validates that a resource policy does not grant a wide range of principals access to your secret. A resource-based policy is optional for secrets.<br>The API performs three checks when validating the policy:<br>- Sends a call to [Zelkova](https://aws.amazon.com/blogs/security/protect-sensitive-data-in-the-cloud-with-automated-reasoning-zelkova/), an automated reasoning engine, to ensure your resource policy does not allow broad access to your secret, for example policies that use a wildcard for the principal.<br>- Checks for correct syntax in a policy.<br>- Verifies the policy does not lock out a caller.<br>Secrets Manager generates a CloudTrail log entry when you call this action. Do not include sensitive information in request parameters because it might be logged. For more information, see [Logging Secrets Manager events with CloudTrail](https://docs.aws.amazon.com/secretsmanager/latest/userguide/retrieve-ct-entries.html).<br>Required permissions: `secretsmanager:ValidateResourcePolicy` and `secretsmanager:PutResourcePolicy`. For more information, see [IAM policy actions for Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/reference_iam-permissions.html#reference_iam-permissions_actions) and [Authentication and access control in Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access.html).
- HTTP: `POST /` with `X-Amz-Target: secretsmanager.ValidateResourcePolicy`
- CLI: `aws secretsmanager validate-resource-policy`
- boto3: `validate_resource_policy` (client `secretsmanager`)
- IAM actions: `secretsmanager:PutResourcePolicy`, `secretsmanager:ValidateResourcePolicy`

Request (`ValidateResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretId` | string | no | length 1..2048 | The ARN or name of the secret with the resource-based policy you want to validate. |
| `ResourcePolicy` | string | yes | length 1..20480 | A JSON-formatted string that contains an Amazon Web Services resource-based policy. The policy in the string identifies who can access or manage this secret and its versions. For example policies, see [Permissions policy examples](https://docs.aws.amazon.com/secretsmanager/latest/userguide/auth-and-access_examples.html). |

Response (`ValidateResourcePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PolicyValidationPassed` | boolean | model default `false` | True if your policy passes validation, otherwise false. |
| `ValidationErrors` | list<[ValidationErrorsEntry](shapes-1.md#validationerrorsentry)> |  | Validation errors if your policy didn't pass validation. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`MalformedPolicyDocumentException`](shapes-1.md#malformedpolicydocumentexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `ValidateResourcePolicy`, lines 4131-4142 of the model file, verbatim): To validate a resource-based policy to a secret

```json
          {
            "title": "To validate a resource-based policy to a secret",
            "documentation": "The following example shows how to validate a resource-based policy to a secret.",
            "input": {
              "SecretId": "MyTestDatabaseSecret",
              "ResourcePolicy": "{\n\"Version\":\"2012-10-17\",\n\"Statement\":[{\n\"Effect\":\"Allow\",\n\"Principal\":{\n\"AWS\":\"arn:aws:iam::123456789012:root\"\n},\n\"Action\":\"secretsmanager:GetSecretValue\",\n\"Resource\":\"*\"\n}]\n}"
            },
            "output": {
              "PolicyValidationPassed": true,
              "ValidationErrors": []
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/secrets-manager/service/2017-10-17/secrets-manager-2017-10-17.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Mentions deprecation: the model description of the operation `DeleteSecret` says "You can't directly delete a version of a secret. Instead, you remove all staging labels from the version using UpdateSecretVersionStage. This marks the version as deprecated, and then Secrets Manager can automatically delete the version in the background." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: output members of the operation `DescribeSecret`: the model description of `VersionIdsToStages` says "A list of the versions of the secret that have staging labels attached. Versions that don't have staging labels are considered deprecated and Secrets Manager can delete them." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Mentions deprecation: the model description of the operation `UpdateSecretVersionStage` says "If this action results in the last label being removed from a version, then the version is considered to be 'deprecated' and can be deleted by Secrets Manager." (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_secretsmanager.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation. "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/secretsmanager/2017-10-17/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 2 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/secretsmanager/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
