---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_secretsmanager.html
---

# AWS Secrets Manager IAM actions, resources and condition keys (`secretsmanager`)

## Signature / Usage

Use `secretsmanager:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `secretsmanager` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/credential-broker-security.html (lines 302-320 of its Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/credential-broker-security.md, retrieved 2026-12-01, verbatim: a policy example from the IAM User Guide):

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "ReadTheSecretOnlyThroughCredentialBroker",
      "Effect": "Allow",
      "Action": [
        "secretsmanager:GetSecretValue",
        "secretsmanager:DescribeSecret"
      ],
      "Resource": "arn:aws:secretsmanager:us-east-1:111122223333:secret:my-oauth-client-AbCdEf",
      "Condition": {
        "ForAnyValue:StringEquals": {
          "aws:CalledVia": ["credentialbroker.amazonaws.com"]
        }
      }
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `secretsmanager:AssociateCrossAccountReplica` | Grants permission to replicate a cross-account primary secret to a cross-account replica secret | Write | Secret\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `secretsmanager:CrossAccountReplicaARN`, `secretsmanager:ReplicaRestriction`, `secretsmanager:ReplicationRoleARN`, `secretsmanager:resource/AllowRotationLambdaArn`, `secretsmanager:resource/Type`, `secretsmanager:ResourceTag/tag-key`, `secretsmanager:SecretId`, `secretsmanager:SecretPrimaryRegion` |
| `secretsmanager:BatchGetSecretValue` | Grants permission to retrieve and decrypt a list of secrets | Read | not listed | not listed |
| `secretsmanager:CancelRotateSecret` | Grants permission to cancel an in-progress secret rotation | Write | Secret\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `secretsmanager:resource/AllowRotationLambdaArn`, `secretsmanager:resource/Type`, `secretsmanager:ResourceTag/tag-key`, `secretsmanager:SecretId`, `secretsmanager:SecretPrimaryRegion` |
| `secretsmanager:CreateSecret` | Grants permission to create a secret that stores encrypted data that can be queried and rotated | Write | Secret\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `secretsmanager:AddReplicaRegions`, `secretsmanager:CrossAccountPrimaryARN`, `secretsmanager:Description`, `secretsmanager:ForceOverwriteReplicaSecret`, `secretsmanager:KmsKeyArn`, `secretsmanager:KmsKeyId`, `secretsmanager:Name`, `secretsmanager:resource/AllowRotationLambdaArn`, `secretsmanager:resource/Type`, `secretsmanager:ResourceTag/tag-key`, `secretsmanager:SecretPrimaryRegion`, `secretsmanager:Type` |
| `secretsmanager:DeleteResourcePolicy` | Grants permission to delete the resource policy attached to a secret | Permissions management, Write | Secret\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `secretsmanager:PolicyName`, `secretsmanager:resource/AllowRotationLambdaArn`, `secretsmanager:resource/Type`, `secretsmanager:ResourceTag/tag-key`, `secretsmanager:SecretId`, `secretsmanager:SecretPrimaryRegion` |
| `secretsmanager:DeleteSecret` | Grants permission to delete a secret | Write | Secret\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `secretsmanager:ForceDeleteWithoutRecovery`, `secretsmanager:RecoveryWindowInDays`, `secretsmanager:resource/AllowRotationLambdaArn`, `secretsmanager:resource/Type`, `secretsmanager:ResourceTag/tag-key`, `secretsmanager:SecretId`, `secretsmanager:SecretPrimaryRegion` |
| `secretsmanager:DescribeSecret` | Grants permission to retrieve the metadata about a secret, but not the encrypted data | Read | Secret\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `secretsmanager:resource/AllowRotationLambdaArn`, `secretsmanager:resource/Type`, `secretsmanager:ResourceTag/tag-key`, `secretsmanager:SecretId`, `secretsmanager:SecretPrimaryRegion` |
| `secretsmanager:DisassociateCrossAccountReplica` | Grants permission to stop replication from a cross-account primary secret to a cross-account replica secret | Write | Secret\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `secretsmanager:CrossAccountReplicaARN`, `secretsmanager:resource/AllowRotationLambdaArn`, `secretsmanager:resource/Type`, `secretsmanager:ResourceTag/tag-key`, `secretsmanager:SecretId`, `secretsmanager:SecretPrimaryRegion` |
| `secretsmanager:GetRandomPassword` | Grants permission to generate a random string for use in password creation | Read | not listed | not listed |
| `secretsmanager:GetResourcePolicy` | Grants permission to get the resource policy attached to a secret | Read | Secret\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `secretsmanager:PolicyName`, `secretsmanager:resource/AllowRotationLambdaArn`, `secretsmanager:resource/Type`, `secretsmanager:ResourceTag/tag-key`, `secretsmanager:SecretId`, `secretsmanager:SecretPrimaryRegion` |
| `secretsmanager:GetSecretValue` | Grants permission to retrieve and decrypt the encrypted data | Read | Secret\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `secretsmanager:resource/AllowRotationLambdaArn`, `secretsmanager:resource/Type`, `secretsmanager:ResourceTag/tag-key`, `secretsmanager:SecretId`, `secretsmanager:SecretPrimaryRegion`, `secretsmanager:VersionId`, `secretsmanager:VersionStage` |
| `secretsmanager:ListResourcePolicies` | Grants permission to list the resource polices attached to a secret | Read | Secret\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `secretsmanager:resource/AllowRotationLambdaArn`, `secretsmanager:resource/Type`, `secretsmanager:ResourceTag/tag-key`, `secretsmanager:SecretId`, `secretsmanager:SecretPrimaryRegion` |
| `secretsmanager:ListSecretVersionIds` | Grants permission to list the available versions of a secret | Read | Secret\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `secretsmanager:resource/AllowRotationLambdaArn`, `secretsmanager:resource/Type`, `secretsmanager:ResourceTag/tag-key`, `secretsmanager:SecretId`, `secretsmanager:SecretPrimaryRegion` |
| `secretsmanager:ListSecrets` | Grants permission to list the available secrets | List | not listed | not listed |
| `secretsmanager:PutResourcePolicy` | Grants permission to attach a resource policy to a secret | Permissions management, Write | Secret\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `secretsmanager:BlockPublicPolicy`, `secretsmanager:PolicyName`, `secretsmanager:resource/AllowRotationLambdaArn`, `secretsmanager:resource/Type`, `secretsmanager:ResourceTag/tag-key`, `secretsmanager:SecretId`, `secretsmanager:SecretPrimaryRegion` |
| `secretsmanager:PutSecretValue` | Grants permission to create a new version of the secret with new encrypted data | Write | Secret\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `secretsmanager:resource/AllowRotationLambdaArn`, `secretsmanager:resource/Type`, `secretsmanager:ResourceTag/tag-key`, `secretsmanager:SecretId`, `secretsmanager:SecretPrimaryRegion` |
| `secretsmanager:RemoveRegionsFromReplication` | Grants permission to remove regions from replication | Write | Secret\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `secretsmanager:resource/AllowRotationLambdaArn`, `secretsmanager:resource/Type`, `secretsmanager:ResourceTag/tag-key`, `secretsmanager:SecretId`, `secretsmanager:SecretPrimaryRegion` |
| `secretsmanager:ReplicateSecretToRegions` | Grants permission to convert an existing secret to a multi-Region secret and begin replicating the secret to a list of new regions | Write | Secret\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `secretsmanager:AddReplicaRegions`, `secretsmanager:ForceOverwriteReplicaSecret`, `secretsmanager:resource/AllowRotationLambdaArn`, `secretsmanager:resource/Type`, `secretsmanager:ResourceTag/tag-key`, `secretsmanager:SecretId`, `secretsmanager:SecretPrimaryRegion` |
| `secretsmanager:RestoreSecret` | Grants permission to cancel deletion of a secret | Write | Secret\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `secretsmanager:resource/AllowRotationLambdaArn`, `secretsmanager:resource/Type`, `secretsmanager:ResourceTag/tag-key`, `secretsmanager:SecretId`, `secretsmanager:SecretPrimaryRegion` |
| `secretsmanager:RotateSecret` | Grants permission to start rotation of a secret | Write | Secret\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `secretsmanager:ExternalSecretRotationRoleArn`, `secretsmanager:ModifyRotationRules`, `secretsmanager:resource/AllowRotationLambdaArn`, `secretsmanager:resource/Type`, `secretsmanager:ResourceTag/tag-key`, `secretsmanager:RotateImmediately`, `secretsmanager:RotationLambdaARN`, `secretsmanager:SecretId`, `secretsmanager:SecretPrimaryRegion` |
| `secretsmanager:StopReplicationToReplica` | Grants permission to remove the secret from replication and promote the secret to a standalone secret | Write | Secret\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `secretsmanager:resource/AllowRotationLambdaArn`, `secretsmanager:resource/Type`, `secretsmanager:ResourceTag/tag-key`, `secretsmanager:SecretId`, `secretsmanager:SecretPrimaryRegion` |
| `secretsmanager:TagResource` | Grants permission to add tags to a secret | Tagging, Write | Secret\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `secretsmanager:resource/AllowRotationLambdaArn`, `secretsmanager:resource/Type`, `secretsmanager:ResourceTag/tag-key`, `secretsmanager:SecretId`, `secretsmanager:SecretPrimaryRegion` |
| `secretsmanager:UntagResource` | Grants permission to remove tags from a secret | Tagging, Write | Secret\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `secretsmanager:resource/AllowRotationLambdaArn`, `secretsmanager:resource/Type`, `secretsmanager:ResourceTag/tag-key`, `secretsmanager:SecretId`, `secretsmanager:SecretPrimaryRegion` |
| `secretsmanager:UpdateSecret` | Grants permission to update a secret with new metadata or with a new version of the encrypted data | Write | Secret\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `secretsmanager:Description`, `secretsmanager:KmsKeyArn`, `secretsmanager:KmsKeyId`, `secretsmanager:resource/AllowRotationLambdaArn`, `secretsmanager:resource/Type`, `secretsmanager:ResourceTag/tag-key`, `secretsmanager:SecretId`, `secretsmanager:SecretPrimaryRegion`, `secretsmanager:Type` |
| `secretsmanager:UpdateSecretVersionStage` | Grants permission to move a stage from one secret to another | Write | Secret\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `secretsmanager:resource/AllowRotationLambdaArn`, `secretsmanager:resource/Type`, `secretsmanager:ResourceTag/tag-key`, `secretsmanager:SecretId`, `secretsmanager:SecretPrimaryRegion`, `secretsmanager:VersionStage` |
| `secretsmanager:ValidateResourcePolicy` | Grants permission to validate a resource policy before attaching policy | Permissions management, Write | Secret\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `secretsmanager:resource/AllowRotationLambdaArn`, `secretsmanager:resource/Type`, `secretsmanager:ResourceTag/tag-key`, `secretsmanager:SecretId`, `secretsmanager:SecretPrimaryRegion` |
| `secretsmanager:AcceptCrossAccountReplication` | Grants permission to accept a cross-account replication request on a replica secret | Write | Secret\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `secretsmanager:CrossAccountReplicaARN`, `secretsmanager:ReplicaRestriction`, `secretsmanager:ReplicationRoleARN`, `secretsmanager:resource/AllowRotationLambdaArn`, `secretsmanager:resource/Type`, `secretsmanager:ResourceTag/tag-key`, `secretsmanager:SecretId`, `secretsmanager:SecretPrimaryRegion` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `Secret` | `arn:${Partition}:secretsmanager:${Region}:${Account}:secret:${SecretId}` | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `secretsmanager:ResourceTag/tag-key`, `secretsmanager:SecretPrimaryRegion`, `secretsmanager:resource/AllowRotationLambdaArn`, `secretsmanager:resource/Type` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a key that is present in the request the user makes to the Secrets Manager service | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the list of all the tag key names present in the request the user makes to the Secrets Manager service | ArrayOfString |
| `secretsmanager:AddReplicaRegions` | Filters access by the list of Regions in which to replicate the secret | ArrayOfString |
| `secretsmanager:BlockPublicPolicy` | Filters access by whether the resource policy blocks broad AWS account access | Bool |
| `secretsmanager:CrossAccountPrimaryARN` | Filters access by the cross-account primary secret ARN provided in the request when calling against a cross-account replica secret | ARN |
| `secretsmanager:CrossAccountReplicaARN` | Filters access by the cross-account replica secret ARN provided in the request when calling against a cross-account primary secret | ARN |
| `secretsmanager:Description` | Filters access by the description text in the request | String |
| `secretsmanager:ExternalSecretRotationRoleArn` | Filters access by the managed external secret rotation role ARN in the request | ARN |
| `secretsmanager:ForceDeleteWithoutRecovery` | Filters access by whether the secret is to be deleted immediately without any recovery window | Bool |
| `secretsmanager:ForceOverwriteReplicaSecret` | Filters access by whether to overwrite a secret with the same name in the destination Region | Bool |
| `secretsmanager:KmsKeyArn` | Filters access by the key ARN of the KMS key in the request | ARN |
| `secretsmanager:KmsKeyId` | Filters access by the key identifier of the KMS key in the request. Deprecated: Use secretsmanager:KmsKeyArn | String |
| `secretsmanager:ModifyRotationRules` | Filters access by whether the rotation rules of the secret are to be modified | Bool |
| `secretsmanager:Name` | Filters access by the friendly name of the secret in the request | String |
| `secretsmanager:PolicyName` | Filters access by the resource policy name in the request | String |
| `secretsmanager:RecoveryWindowInDays` | Filters access by the number of days that Secrets Manager waits before it can delete the secret | Numeric |
| `secretsmanager:ReplicaRestriction` | Filters access by the cross-account replica restriction in the request | String |
| `secretsmanager:ReplicationRoleARN` | Filters access by cross-account replication role ARN in the request | ARN |
| `secretsmanager:ResourceTag/tag-key` | Filters access by a tag key and value pair | String |
| `secretsmanager:RotateImmediately` | Filters access by whether the secret is to be rotated immediately | Bool |
| `secretsmanager:RotationLambdaARN` | Filters access by the ARN of the rotation Lambda function in the request | ARN |
| `secretsmanager:SecretId` | Filters access by the SecretID value in the request | ARN |
| `secretsmanager:SecretPrimaryRegion` | Filters access by primary region in which the secret is created if the secret is a multi-Region secret | String |
| `secretsmanager:Type` | Filters access by the managed external secret type in the request | String |
| `secretsmanager:VersionId` | Filters access by the unique identifier of the version of the secret in the request | String |
| `secretsmanager:VersionStage` | Filters access by the list of version stages in the request | String |
| `secretsmanager:resource/AllowRotationLambdaArn` | Filters access by the ARN of the rotation Lambda function associated with the secret | ARN |
| `secretsmanager:resource/Type` | Filters access by the managed external secret type associated with the secret | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateCrossAccountReplica` | not listed | `secretsmanager:AssociateCrossAccountReplica`, `secretsmanager:GetSecretValue`, `iam:PassRole` |
| `BatchGetSecretValue` | not listed | `secretsmanager:BatchGetSecretValue`, `secretsmanager:GetSecretValue`, `secretsmanager:ListSecrets` |
| `CancelRotateSecret` | not listed | `secretsmanager:CancelRotateSecret` |
| `CreateSecret` | not listed | `secretsmanager:CreateSecret`, `secretsmanager:PutResourcePolicy`, `secretsmanager:ReplicateSecretToRegions`, `secretsmanager:TagResource` |
| `DeleteResourcePolicy` | not listed | `secretsmanager:DeleteResourcePolicy` |
| `DeleteSecret` | not listed | `secretsmanager:DeleteSecret` |
| `DescribeSecret` | not listed | `secretsmanager:DescribeSecret` |
| `DisassociateCrossAccountReplica` | not listed | `secretsmanager:DisassociateCrossAccountReplica` |
| `GetRandomPassword` | not listed | `secretsmanager:GetRandomPassword` |
| `GetResourcePolicy` | not listed | `secretsmanager:GetResourcePolicy` |
| `GetSecretValue` | not listed | `secretsmanager:GetSecretValue` |
| `ListResourcePolicies` | not listed | `secretsmanager:ListResourcePolicies` |
| `ListSecretVersionIds` | not listed | `secretsmanager:ListSecretVersionIds` |
| `ListSecrets` | not listed | `secretsmanager:ListSecrets` |
| `PutResourcePolicy` | not listed | `secretsmanager:PutResourcePolicy` |
| `PutSecretValue` | not listed | `secretsmanager:PutSecretValue` |
| `RemoveRegionsFromReplication` | not listed | `secretsmanager:RemoveRegionsFromReplication` |
| `ReplicateSecretToRegions` | not listed | `secretsmanager:ReplicateSecretToRegions` |
| `RestoreSecret` | not listed | `secretsmanager:RestoreSecret` |
| `RotateSecret` | not listed | `secretsmanager:RotateSecret`, `iam:PassRole` |
| `StopReplicationToReplica` | not listed | `secretsmanager:DeleteResourcePolicy`, `secretsmanager:StopReplicationToReplica` |
| `TagResource` | not listed | `secretsmanager:TagResource` |
| `UntagResource` | not listed | `secretsmanager:UntagResource` |
| `UpdateSecret` | not listed | `secretsmanager:UpdateSecret` |
| `UpdateSecretVersionStage` | not listed | `secretsmanager:UpdateSecretVersionStage` |
| `ValidateResourcePolicy` | not listed | `secretsmanager:PutResourcePolicy`, `secretsmanager:ValidateResourcePolicy` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_secretsmanager.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/credential-broker-security.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/credential-broker-security.md). The policy example in Signature / Usage is copied from this page of the IAM User Guide (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
