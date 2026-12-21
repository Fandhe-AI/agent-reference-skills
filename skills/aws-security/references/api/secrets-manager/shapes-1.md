---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/secrets-manager/service/2017-10-17/secrets-manager-2017-10-17.json
---

# AWS Secrets Manager data types (secrets-manager)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `secrets-manager`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/secrets-manager/service/2017-10-17/secrets-manager-2017-10-17.json#L682-L693 (shape `DecryptionFailure`, lines 682-693 of the model file, verbatim):

```json
    "com.amazonaws.secretsmanager#DecryptionFailure": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "com.amazonaws.secretsmanager#ErrorMessage"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Secrets Manager can't decrypt the protected secret text using the provided KMS key. </p>",
        "smithy.api#error": "client"
      }
    },
```

## Options / Props

### APIErrorType

- Kind: structure
- The error Secrets Manager encountered while retrieving an individual secret as part of BatchGetSecretValue.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretId` | string | no | length 1..2048 | The ARN or name of the secret. |
| `ErrorCode` | string | no |  | The error Secrets Manager encountered while retrieving an individual secret as part of BatchGetSecretValue, for example `ResourceNotFoundException`,`InvalidParameterException`, `InvalidRequestException`, `DecryptionFailure`, or `AccessDeniedException`. |
| `Message` | string | no |  | A message describing the error. |

### CrossAccountPrimaryType

- Kind: structure
- Contains information about the primary secret that a cross-account replica secret replicates from, including its ARN and replication status. This information is only available for cross-account replica secrets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrimarySecretARN` | string | no | length 20..2048 | The ARN of the primary secret replicating into this replica secret. |
| `ReplicationStatus` | [StatusType](shapes-1.md#statustype) | no |  | The status of replication from the primary secret to this replica. The status can be:<br>- `InSync`: Replication to the replica secret is complete.<br>- `Failed`: Replication to the replica secret was unable to be completed.<br>- `InProgress`: Replication to the replica secret has started but is not complete.<br>- `Pending`: Replication has not yet started for the replica secret.<br>- `Detached`: Replication to the replica secret was stopped by the primary. |
| `StatusMessage` | string | no | length 1..4096 | A message that describes the replication status, if Secrets Manager has more information to provide. |

### CrossAccountReplicaEntry

- Kind: structure
- Information about a cross-account replica secret. This information is only available for cross-account primary secrets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReplicaSecretARN` | string | no | length 20..2048 | The ARN of the replica secret. |
| `ReplicationRoleARN` | string | no | length 20..2048 | The ARN of the IAM role that Secrets Manager assumes to replicate to this replica, if one was specified when the replica was associated. |
| `ReplicationStatus` | [StatusType](shapes-1.md#statustype) | no |  | The status of replication from this primary secret. The status can be:<br>- `InSync`: Replication from the primary secret is complete.<br>- `Failed`: Replication from the primary secret was unable to be completed.<br>- `InProgress`: Replication from the primary secret has started but is not complete.<br>- `Detached`: Replication from the primary secret was stopped by the replica. |
| `StatusMessage` | string | no | length 1..4096 | A message that describes the replication status, if Secrets Manager has more information to provide. |

### DecryptionFailure

- Kind: structure (error, client)
- Secrets Manager can't decrypt the protected secret text using the provided KMS key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### EncryptionFailure

- Kind: structure (error, client)
- Secrets Manager can't encrypt the protected secret text using the provided KMS key. Check that the KMS key is available, enabled, and not in an invalid state. For more information, see [Key state: Effect on your KMS key](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ExternalSecretRotationMetadataItem

- Kind: structure
- The metadata needed to successfully rotate a managed external secret. A list of key value pairs in JSON format specified by the partner. For more information, see [Managed external secret partners](https://docs.aws.amazon.com/secretsmanager/latest/userguide/mes-partners.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1..256 | The key that identifies the item. |
| `Value` | string | no | length 1..2048 | The value of the specified item. |

### Filter

- Kind: structure
- Allows you to add filters when you use the search function in Secrets Manager. For more information, see [Find secrets in Secrets Manager](https://docs.aws.amazon.com/secretsmanager/latest/userguide/manage_search-secret.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | [FilterNameStringType](shapes-1.md#filternamestringtype) | no |  | The following are keys you can use:<br>- description: Prefix match, not case-sensitive.<br>- name: Prefix match, case-sensitive.<br>- tag-key: Prefix match, case-sensitive.<br>- tag-value: Prefix match, case-sensitive.<br>- primary-region: Prefix match, case-sensitive.<br>- owning-service: Prefix match, case-sensitive.<br>- all: Breaks the filter value string into words and then searches all attributes for matches. Not case-sensitive. |
| `Values` | list<string> | no | length 1..10 | The keyword to filter for.<br>You can prefix your search value with an exclamation mark (`!`) in order to perform negation filters. |

### FilterNameStringType

- Kind: enum

| Value | Description |
|---|---|
| `description` |  |
| `name` |  |
| `tag-key` |  |
| `tag-value` |  |
| `primary-region` |  |
| `owning-service` |  |
| `all` |  |

### InternalServiceError

- Kind: structure (error, server)
- An error occurred on the server side.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidNextTokenException

- Kind: structure (error, client)
- The `NextToken` value is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidParameterException

- Kind: structure (error, client)
- The parameter name or value is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidRequestException

- Kind: structure (error, client)
- A parameter value is not valid for the current state of the resource.<br>Possible causes:<br>- The secret is scheduled for deletion.<br>- You tried to enable rotation on a secret that doesn't already have a Lambda function ARN configured and you didn't include such an ARN as a parameter in this call.<br>- The secret is managed by another service, and you must use that service to update it. For more information, see [Secrets managed by other Amazon Web Services services](https://docs.aws.amazon.com/secretsmanager/latest/userguide/service-linked-secrets.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### LimitExceededException

- Kind: structure (error, client)
- The request failed because it would exceed one of the Secrets Manager quotas.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### MalformedPolicyDocumentException

- Kind: structure (error, client)
- The resource policy has syntax errors.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### PreconditionNotMetException

- Kind: structure (error, client)
- The request failed because you did not complete all the prerequisite steps.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### PublicPolicyException

- Kind: structure (error, client)
- The `BlockPublicPolicy` parameter is set to true, and the resource policy did not prevent broad access to the secret.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ReplicaRegionType

- Kind: structure
- A custom type that specifies a `Region` and the `KmsKeyId` for a replica secret.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Region` | string | no | length 1..128; pattern `^([a-z]+-)+\d+$` | A Region code. For a list of Region codes, see [Name and code of Regions](https://docs.aws.amazon.com/general/latest/gr/rande.html#regional-endpoints). |
| `KmsKeyId` | string | no | length 0..2048 | The ARN, key ID, or alias of the KMS key to encrypt the secret. If you don't include this field, Secrets Manager uses `aws/secretsmanager`. |

### ReplicaRestrictionType

- Kind: enum

| Value | Description |
|---|---|
| `SameOrg` |  |
| `NoRestriction` |  |

### ReplicationStatusType

- Kind: structure
- A replication object consisting of a `RegionReplicationStatus` object and includes a Region, KMSKeyId, status, and status message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Region` | string | no | length 1..128; pattern `^([a-z]+-)+\d+$` | The Region where replication occurs. |
| `KmsKeyId` | string | no | length 0..2048 | Can be an `ARN`, `Key ID`, or `Alias`. |
| `Status` | [StatusType](shapes-1.md#statustype) | no |  | The status can be `InProgress`, `Failed`, or `InSync`. |
| `StatusMessage` | string | no | length 1..4096 | Status message such as "Secret with this name already exists in this region". |
| `LastAccessedDate` | timestamp | no |  | The date that the secret was last accessed in the Region. This field is omitted if the secret has never been retrieved in the Region. |

### ResourceExistsException

- Kind: structure (error, client)
- A resource with the ID you requested already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourceNotFoundException

- Kind: structure (error, client)
- Secrets Manager can't find the resource that you asked for.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourcePolicySummary

- Kind: structure
- A structure that contains details about a resource policy attached to a secret. It does not contain the contents of the resource policy. To view the contents of the policy, use [GetResourcePolicy](https://docs.aws.amazon.com/secretsmanager/latest/apireference/API_GetResourcePolicy.html) .

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyName` | string | no | length 1..64; pattern `^[0-9A-Za-z\-\_]+$` | The name of the resource policy. |

### RotationRulesType

- Kind: structure
- A structure that defines the rotation configuration for the secret.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutomaticallyAfterDays` | long | no | range 1..1000 | The number of days between rotations of the secret. You can use this value to check that your secret meets your compliance guidelines for how often secrets must be rotated. If you use this field to set the rotation schedule, Secrets Manager calculates the next rotation date based on the previous rotation. Manually updating the secret value by calling `PutSecretValue` or `UpdateSecret` is considered a valid rotation.<br>In `DescribeSecret` and `ListSecrets`, this value is calculated from the rotation schedule after every successful rotation. In `RotateSecret`, you can set the rotation schedule in `RotationRules` with `AutomaticallyAfterDays` or `ScheduleExpression`, but not both. To set a rotation schedule in hours, use `ScheduleExpression`. |
| `Duration` | string | no | length 2..3; pattern `^[0-9]+h$` | The length of the rotation window in hours, for example `3h` for a three hour window. Secrets Manager rotates your secret at any time during this window. The window must not extend into the next rotation window or the next UTC day. The window starts according to the `ScheduleExpression`. If you don't specify a `Duration`, for a `ScheduleExpression` in hours, the window automatically closes after one hour. For a `ScheduleExpression` in days, the window automatically closes at the end of the UTC day. For more information, including examples, see [Schedule expressions in Secrets Manager rotation](https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotate-secrets_schedule.html) in the Secrets Manager Users Guide. |
| `ScheduleExpression` | string | no | length 1..256; pattern `^[0-9A-Za-z\(\)#\?\*\-\/, ]+$` | A `cron()` or `rate()` expression that defines the schedule for rotating your secret. Secrets Manager rotation schedules use UTC time zone. Secrets Manager rotates your secret any time during a rotation window.<br>Secrets Manager `rate()` expressions represent the interval in hours or days that you want to rotate your secret, for example `rate(12 hours)` or `rate(10 days)`. You can rotate a secret as often as every four hours. If you use a `rate()` expression, the rotation window starts at midnight. For a rate in hours, the default rotation window closes after one hour. For a rate in days, the default rotation window closes at the end of the day. You can set the `Duration` to change the rotation window. The rotation window must not extend into the next UTC day or into the next rotation window.<br>You can use a `cron()` expression to create a rotation schedule that is more detailed than a rotation interval. For more information, including examples, see [Schedule expressions in Secrets Manager rotation](https://docs.aws.amazon.com/secretsmanager/latest/userguide/rotate-secrets_schedule.html) in the Secrets Manager Users Guide. For a cron expression that represents a schedule in hours, the default rotation window closes after one hour. For a cron expression that represents a schedule in days, the default rotation window closes at the end of the day. You can set the `Duration` to change the rotation window. The rotation window must not extend into the next UTC day or into the next rotation window. |

### SecretListEntry

- Kind: structure
- A structure that contains the details about a secret. It does not include the encrypted `SecretString` and `SecretBinary` values. To get those values, use [GetSecretValue](https://docs.aws.amazon.com/secretsmanager/latest/apireference/API_GetSecretValue.html) .

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ARN` | string | no | length 20..2048 | The Amazon Resource Name (ARN) of the secret. |
| `Name` | string | no | length 1..256 | The friendly name of the secret. |
| `Type` | string | no | length 0..256 | The exact string that identifies the third-party partner that holds the external secret. For more information, see [Managed external secret partners](https://docs.aws.amazon.com/secretsmanager/latest/userguide/mes-partners.html). |
| `Description` | string | no | length 0..2048 | The user-provided description of the secret. |
| `KmsKeyId` | string | no | length 0..2048 | The ARN of the KMS key that Secrets Manager uses to encrypt the secret value. If the secret is encrypted with the Amazon Web Services managed key `aws/secretsmanager`, this field is omitted. |
| `RotationEnabled` | boolean | no |  | Indicates whether automatic, scheduled rotation is enabled for this secret. |
| `RotationLambdaARN` | string | no | length 0..2048 | The ARN of an Amazon Web Services Lambda function invoked by Secrets Manager to rotate and expire the secret either automatically per the schedule or manually by a call to [`RotateSecret`](https://docs.aws.amazon.com/secretsmanager/latest/apireference/API_RotateSecret.html). |
| `RotationRules` | [RotationRulesType](shapes-1.md#rotationrulestype) | no |  | A structure that defines the rotation configuration for the secret. |
| `ExternalSecretRotationMetadata` | list<[ExternalSecretRotationMetadataItem](shapes-1.md#externalsecretrotationmetadataitem)> | no |  | The metadata needed to successfully rotate a managed external secret. A list of key value pairs in JSON format specified by the partner. For more information about the required information, see [Managed external secrets partners](https://docs.aws.amazon.com/secretsmanager/latest/userguide/mes-partners.html). |
| `ExternalSecretRotationRoleArn` | string | no | length 20..2048 | The role that Secrets Manager assumes to call APIs required to perform the rotation. For more information about the required information, see [Managed external secrets partners](https://docs.aws.amazon.com/secretsmanager/latest/userguide/mes-partners.html). |
| `LastRotatedDate` | timestamp | no |  | The most recent date and time that the Secrets Manager rotation process was successfully completed. This value is null if the secret hasn't ever rotated. |
| `LastChangedDate` | timestamp | no |  | The last date and time that this secret was modified in any way. |
| `LastAccessedDate` | timestamp | no |  | The date that the secret was last accessed in the Region. This field is omitted if the secret has never been retrieved in the Region. |
| `DeletedDate` | timestamp | no |  | The date and time the deletion of the secret occurred. Not present on active secrets. The secret can be recovered until the number of days in the recovery window has passed, as specified in the `RecoveryWindowInDays` parameter of the [`DeleteSecret`](https://docs.aws.amazon.com/secretsmanager/latest/apireference/API_DeleteSecret.html) operation. |
| `NextRotationDate` | timestamp | no |  | The next rotation is scheduled to occur on or before this date. If the secret isn't configured for rotation or rotation has been disabled, Secrets Manager returns null. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The list of user-defined tags associated with the secret. To add tags to a secret, use [`TagResource`](https://docs.aws.amazon.com/secretsmanager/latest/apireference/API_TagResource.html). To remove tags, use [`UntagResource`](https://docs.aws.amazon.com/secretsmanager/latest/apireference/API_UntagResource.html). |
| `SecretVersionsToStages` | map<string, list<string>> | no |  | A list of all of the currently assigned `SecretVersionStage` staging labels and the `SecretVersionId` attached to each one. Staging labels are used to keep track of the different versions during the rotation process.<br>Note:<br>A version that does not have any `SecretVersionStage` is considered deprecated and subject to deletion. Such versions are not included in this list. |
| `OwningService` | string | no | length 1..128 | Returns the name of the service that created the secret. |
| `CreatedDate` | timestamp | no |  | The date and time when a secret was created. |
| `PrimaryRegion` | string | no | length 1..128; pattern `^([a-z]+-)+\d+$` | The Region where Secrets Manager originated the secret. |

### SecretValueEntry

- Kind: structure
- A structure that contains the secret value and other details for a secret.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ARN` | string | no | length 20..2048 | The Amazon Resource Name (ARN) of the secret. |
| `Name` | string | no | length 1..256 | The friendly name of the secret. |
| `VersionId` | string | no | length 32..64 | The unique version identifier of this version of the secret. |
| `SecretBinary` | blob | no | length 1..65536; sensitive | The decrypted secret value, if the secret value was originally provided as binary data in the form of a byte array. The parameter represents the binary data as a [base64-encoded](https://tools.ietf.org/html/rfc4648#section-4) string. |
| `SecretString` | string | no | length 1..65536; sensitive | The decrypted secret value, if the secret value was originally provided as a string or through the Secrets Manager console. |
| `VersionStages` | list<string> | no | length 1..20 | A list of all of the staging labels currently attached to this version of the secret. |
| `CreatedDate` | timestamp | no |  | The date the secret was created. |

### SecretVersionsListEntry

- Kind: structure
- A structure that contains information about one version of a secret.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VersionId` | string | no | length 32..64 | The unique version identifier of this version of the secret. |
| `VersionStages` | list<string> | no | length 1..20 | An array of staging labels that are currently associated with this version of the secret. |
| `LastAccessedDate` | timestamp | no |  | The date that this version of the secret was last accessed. Note that the resolution of this field is at the date level and does not include the time. |
| `CreatedDate` | timestamp | no |  | The date and time this version of the secret was created. |
| `KmsKeyIds` | list<string> | no |  | The KMS keys used to encrypt the secret version. |

### SortByType

- Kind: enum

| Value | Description |
|---|---|
| `created-date` |  |
| `last-accessed-date` |  |
| `last-changed-date` |  |
| `name` |  |

### SortOrderType

- Kind: enum

| Value | Description |
|---|---|
| `asc` |  |
| `desc` |  |

### StatusType

- Kind: enum

| Value | Description |
|---|---|
| `InSync` |  |
| `Failed` |  |
| `InProgress` |  |
| `Pending` |  |
| `Detached` |  |

### Tag

- Kind: structure
- A structure that contains information about a tag.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1..128 | The key identifier, or name, of the tag. |
| `Value` | string | no | length 0..256 | The string value associated with the key of the tag. |

### ValidationErrorsEntry

- Kind: structure
- Displays errors that occurred during validation of the resource policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CheckName` | string | no | length 1..512 | Checks the name of the policy. |
| `ErrorMessage` | string | no |  | Displays error messages if validation encounters problems during validation of the resource policy. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/secrets-manager/service/2017-10-17/secrets-manager-2017-10-17.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Mentions deprecation: members of the data type `SecretListEntry`: the model description of `SecretVersionsToStages` says "A version that does not have any SecretVersionStage is considered deprecated and subject to deletion. Such versions are not included in this list." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).

## Related

- [README](README.md)
