---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudshell.html
---

# AWS CloudShell IAM actions, resources and condition keys (`cloudshell`)

## Signature / Usage

Use `cloudshell:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `cloudshell` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/cloudshell/latest/userguide/sec-auth-with-identities.html (lines 65-75 of its Markdown twin https://docs.aws.amazon.com/cloudshell/latest/userguide/sec-auth-with-identities.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [{
        "Sid": "DenyCloudShell",
        "Effect": "Deny",
        "Action": [
            "cloudshell:*"
        ],
        "Resource": "*"
    }]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `cloudshell:ApproveCommand` | Grants permission to approve a command sent by another AWS service | Read | Environment\* | not listed |
| `cloudshell:CreateEnvironment` | Grants permissions to create a CloudShell environment | Write | not listed | `cloudshell:SecurityGroupIds`, `cloudshell:SubnetIds`, `cloudshell:VpcIds` |
| `cloudshell:CreateSession` | Grants permissions to connect to a CloudShell environment from the AWS Management Console | Write | Environment\* | not listed |
| `cloudshell:DeleteEnvironment` | Grants permission to delete a CloudShell environment | Write | Environment\* | not listed |
| `cloudshell:DescribeEnvironments` | Grants permission to return descriptions of existing user's environments | List | not listed | not listed |
| `cloudshell:GetEnvironmentStatus` | Grants permission to read a CloudShell environment status | Read | Environment\* | not listed |
| `cloudshell:GetFileDownloadUrls` | Grants permissions to download files from a CloudShell environment | Write | Environment\* | not listed |
| `cloudshell:GetFileUploadUrls` | Grants permissions to upload files to a CloudShell environment | Write | Environment\* | not listed |
| `cloudshell:PutCredentials` | Grants permissions to forward console credentials to the environment | Write | Environment\* | not listed |
| `cloudshell:StartEnvironment` | Grants permission to start a stopped CloudShell environment | Write | Environment\* | not listed |
| `cloudshell:StopEnvironment` | Grants permission to stop a running CloudShell environment | Write | Environment\* | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `Environment` | `arn:${Partition}:cloudshell:${Region}:${Account}:environment/${EnvironmentId}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `cloudshell:SecurityGroupIds` | Filters access by security group ids. Available during CreateEnvironment operation | ArrayOfString |
| `cloudshell:SubnetIds` | Filters access by subnet ids. Available during CreateEnvironment operation | ArrayOfString |
| `cloudshell:VpcIds` | Filters access by vpc ids. Available during CreateEnvironment operation | ArrayOfString |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudshell.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/cloudshell/latest/userguide/sec-auth-with-identities.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/cloudshell/latest/userguide/sec-auth-with-identities.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
