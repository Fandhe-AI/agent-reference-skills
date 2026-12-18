---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloud9.html
---

# AWS Cloud9 IAM actions, resources and condition keys (`cloud9`)

## Signature / Usage

Use `cloud9:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `cloud9` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/cloud9/latest/user-guide/security-iam.html (lines 671-680 of its Markdown twin https://docs.aws.amazon.com/cloud9/latest/user-guide/security-iam.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": "cloud9:DescribeEnvironments",
      "Resource": "*"
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `cloud9:CreateEnvironmentEC2` | Grants permission to create an AWS Cloud9 development environment, launches an Amazon Elastic Compute Cloud (Amazon EC2) instance, and then hosts the environment on the instance | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `cloud9:EnvironmentName`, `cloud9:InstanceType`, `cloud9:OwnerArn`, `cloud9:SubnetId`, `cloud9:UserArn` |
| `cloud9:CreateEnvironmentMembership` | Grants permission to add an environment member to an AWS Cloud9 development environment | Write | environment\* | `aws:ResourceTag/${TagKey}`, `cloud9:EnvironmentId`, `cloud9:Permissions`, `cloud9:UserArn` |
| `cloud9:DeleteEnvironment` | Grants permission to delete an AWS Cloud9 development environment. If the environment is hosted on an Amazon Elastic Compute Cloud (Amazon EC2) instance, also terminates the instance | Write | environment\* | `aws:ResourceTag/${TagKey}` |
| `cloud9:DeleteEnvironmentMembership` | Grants permission to delete an environment member from an AWS Cloud9 development environment | Write | environment\* | `aws:ResourceTag/${TagKey}`, `cloud9:EnvironmentId`, `cloud9:UserArn` |
| `cloud9:DescribeEnvironmentMemberships` | Grants permission to get information about environment members for an AWS Cloud9 development environment | Read | environment\* | `aws:ResourceTag/${TagKey}`, `cloud9:EnvironmentId`, `cloud9:UserArn` |
| `cloud9:DescribeEnvironmentStatus` | Grants permission to get status information for an AWS Cloud9 development environment | Read | environment\* | `aws:ResourceTag/${TagKey}` |
| `cloud9:DescribeEnvironments` | Grants permission to get information about AWS Cloud9 development environments | Read | environment\* | `aws:ResourceTag/${TagKey}` |
| `cloud9:ListEnvironments` | Grants permission to get a list of AWS Cloud9 development environment identifiers | Read | not listed | not listed |
| `cloud9:ListTagsForResource` | Grants permission to list tags for a cloud9 environment | Read | environment\* | `aws:ResourceTag/${TagKey}` |
| `cloud9:TagResource` | Grants permission to add tags to a cloud9 environment | Tagging, Write | environment\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cloud9:UntagResource` | Grants permission to remove tags from a cloud9 environment | Tagging, Write | environment\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cloud9:UpdateEnvironment` | Grants permission to change the settings of an existing AWS Cloud9 development environment | Write | environment\* | `aws:ResourceTag/${TagKey}` |
| `cloud9:UpdateEnvironmentMembership` | Grants permission to change the settings of an existing environment member for an AWS Cloud9 development environment | Write | environment\* | `aws:ResourceTag/${TagKey}`, `cloud9:EnvironmentId`, `cloud9:Permissions`, `cloud9:UserArn` |
| `cloud9:ActivateEC2Remote` | Grants permission to start the Amazon EC2 instance that your AWS Cloud9 IDE connects to | Write | environment\* | `aws:ResourceTag/${TagKey}` |
| `cloud9:CreateEnvironmentSSH` | Grants permission to create an AWS Cloud9 SSH development environment | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `cloud9:EnvironmentName`, `cloud9:OwnerArn` |
| `cloud9:CreateEnvironmentToken` | Grants permission to create an authentication token that allows a connection between the AWS Cloud9 IDE and the user's environment | Read | environment\* | `aws:ResourceTag/${TagKey}` |
| `cloud9:DescribeEC2Remote` | Grants permission to get details about the connection to the EC2 development environment, including host, user, and port | Read | environment\* | `aws:ResourceTag/${TagKey}` |
| `cloud9:DescribeSSHRemote` | Grants permission to get details about the connection to the SSH development environment, including host, user, and port | Read | environment\* | `aws:ResourceTag/${TagKey}` |
| `cloud9:GetEnvironmentConfig` | Grants permission to get configuration information that's used to initialize the AWS Cloud9 IDE | Read | environment\* | `aws:ResourceTag/${TagKey}` |
| `cloud9:GetEnvironmentSettings` | Grants permission to get the AWS Cloud9 IDE settings for a specified development environment | Read | environment\* | `aws:ResourceTag/${TagKey}` |
| `cloud9:GetMembershipSettings` | Grants permission to get the AWS Cloud9 IDE settings for a specified environment member | Read | environment\* | `aws:ResourceTag/${TagKey}` |
| `cloud9:GetMigrationExperiences` | Grants permission to get the migration experience for a cloud9 user | Read | not listed | not listed |
| `cloud9:GetUserPublicKey` | Grants permission to get the user's public SSH key, which is used by AWS Cloud9 to connect to SSH development environments | Read | not listed | `cloud9:UserArn` |
| `cloud9:GetUserSettings` | Grants permission to get the AWS Cloud9 IDE settings for a specified user | Read | not listed | not listed |
| `cloud9:ModifyTemporaryCredentialsOnEnvironmentEC2` | Grants permission to set AWS managed temporary credentials on the Amazon EC2 instance that's used by the AWS Cloud9 integrated development environment (IDE) | Write | environment\* | `aws:ResourceTag/${TagKey}` |
| `cloud9:UpdateEnvironmentSettings` | Grants permission to update the AWS Cloud9 IDE settings for a specified development environment | Write | environment\* | `aws:ResourceTag/${TagKey}` |
| `cloud9:UpdateMembershipSettings` | Grants permission to update the AWS Cloud9 IDE settings for a specified environment member | Write | environment\* | `aws:ResourceTag/${TagKey}` |
| `cloud9:UpdateSSHRemote` | Grants permission to update details about the connection to the SSH development environment, including host, user, and port | Write | environment\* | `aws:ResourceTag/${TagKey}` |
| `cloud9:UpdateUserSettings` | Grants permission to update IDE-specific settings of an AWS Cloud9 user | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `environment` | `arn:${Partition}:cloud9:${Region}:${Account}:environment:${ResourceId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |
| `cloud9:EnvironmentId` | Filters access by the AWS Cloud9 environment ID | String |
| `cloud9:EnvironmentName` | Filters access by the AWS Cloud9 environment name | String |
| `cloud9:InstanceType` | Filters access by the instance type of the AWS Cloud9 environment's Amazon EC2 instance | String |
| `cloud9:OwnerArn` | Filters access by the owner ARN specified | ARN |
| `cloud9:Permissions` | Filters access by the type of AWS Cloud9 permissions | String |
| `cloud9:SubnetId` | Filters access by the subnet ID that the AWS Cloud9 environment will be created in | String |
| `cloud9:UserArn` | Filters access by the user ARN specified | ARN |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateEnvironmentEC2` | not listed | `cloud9:CreateEnvironmentEC2`, `cloud9:TagResource` |
| `CreateEnvironmentMembership` | not listed | `cloud9:CreateEnvironmentMembership` |
| `DeleteEnvironment` | not listed | `cloud9:DeleteEnvironment` |
| `DeleteEnvironmentMembership` | not listed | `cloud9:DeleteEnvironmentMembership` |
| `DescribeEnvironmentMemberships` | not listed | `cloud9:DescribeEnvironmentMemberships` |
| `DescribeEnvironmentStatus` | not listed | `cloud9:DescribeEnvironmentStatus` |
| `DescribeEnvironments` | not listed | `cloud9:DescribeEnvironments` |
| `ListEnvironments` | not listed | `cloud9:ListEnvironments` |
| `ListTagsForResource` | not listed | `cloud9:ListTagsForResource` |
| `TagResource` | not listed | `cloud9:TagResource` |
| `UntagResource` | not listed | `cloud9:UntagResource` |
| `UpdateEnvironment` | not listed | `cloud9:UpdateEnvironment` |
| `UpdateEnvironmentMembership` | not listed | `cloud9:UpdateEnvironmentMembership` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloud9.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/cloud9/latest/user-guide/security-iam.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/cloud9/latest/user-guide/security-iam.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
