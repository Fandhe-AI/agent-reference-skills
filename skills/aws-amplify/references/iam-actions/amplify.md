---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_amplify.html
---

# AWS Amplify IAM actions, resources and condition keys (`amplify`)

## Signature / Usage

Use `amplify:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `amplify` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/amplify/latest/userguide/security_iam_id-based-policy-examples.html (lines 93-175 of its Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
   {
     "Version": "2012-10-17",
     "Statement": [
       {
         "Effect": "Allow",
         "Action": [
           "amplify:*",
           "amplifygen3:*",
           "amplifygen3:Connect",
           "signin:CreateOAuth2Token",
           "ecr:GetAuthorizationToken",
           "ecr:BatchGetImage",
           "ecr:GetDownloadUrlForLayer",
           "signer:GetRevocationStatus",
           "logs:GetLogEvents",
           "logs:FilterLogEvents",
           "logs:GetQueryResults",
           "logs:DescribeLogGroups",
           "logs:DescribeLogStreams",
           "logs:StartQuery",
           "logs:StopQuery",
           "logs:PutRetentionPolicy",
           "logs:DeleteRetentionPolicy",
           "cloudwatch:GetMetricData",
           "cloudwatch:ListMetrics",
           "cloudwatch:PutMetricAlarm",
           "iam:GetPolicy",
           "iam:ListRoles",
           "iam:PassRole",
           "iam:GetRole",
           "iam:CreateRole",
           "iam:AttachRolePolicy",
           "iam:ListAttachedRolePolicies",
           "s3:ListBucket",
           "s3:CreateBucket",
           "s3:PutBucketPublicAccessBlock",
           "s3:PutEncryptionConfiguration",
           "s3:GetBucketPolicy",
           "s3:PutBucketPolicy",
           "sts:GetCallerIdentity",
           "sts:AssumeRole",
           "tag:GetTagKeys",
           "tag:GetTagValues",
           "dsql:CreateCluster",
           "dsql:ListClusters",
           "dsql:GetCluster",
           "dsql:DbConnect",
           "dsql:DbConnectAdmin",
           "wafv2:AssociateWebACL",
           "wafv2:CreateIPSet",
           "wafv2:CreateWebACL",
           "wafv2:DeleteIPSet",
           "wafv2:DeleteWebACL",
           "wafv2:DisassociateWebACL",
           "wafv2:GetIPSet",
           "wafv2:GetLoggingConfiguration",
           "wafv2:GetPermissionPolicy",
           "wafv2:GetSampledRequests",
           "wafv2:GetWebACL",
           "wafv2:ListTagsForResource",
           "wafv2:ListWebACLs",
           "wafv2:UpdateIPSet",
           "wafv2:UpdateWebACL",
           "bedrock:ListFoundationModels",
           "bedrock:GetFoundationModel",
           "bedrock:ListInferenceProfiles",
           "bedrock:GetInferenceProfile",
           "bedrock:Converse",
           "bedrock:ConverseStream",
           "bedrock:InvokeModel",
           "bedrock:InvokeModelWithResponseStream",
           "bedrock:CountTokens",
           "bedrock:PutUseCaseForModelAccess",
           "bedrock:GetUseCaseForModelAccess",
           "route53:ListHostedZones",
           "ec2:DescribeVpcs",
           "ec2:DescribeSubnets",
           "ec2:DescribeSecurityGroups"
         ],
         "Resource": "*"
       }
     ]
   }
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `amplify:AssociateWebACL` | Grants permission to associate a WebACL to a Resource | Write | apps\* | `aws:ResourceTag/${TagKey}` |
| `amplify:CreateApp` | Grants permission to create a new Amplify App | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `amplify:CreateBackendEnvironment` | Grants permission to create a new backend environment for an Amplify App | Write | apps\* | `aws:ResourceTag/${TagKey}` |
| `amplify:CreateBranch` | Grants permission to create a new Branch for an Amplify App | Write | branches\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `amplify:CreateDeployment` | Grants permission to create a deployment for manual deploy apps. (Apps are not connected to repository) | Write | branches\* | `aws:ResourceTag/${TagKey}` |
| `amplify:CreateDomainAssociation` | Grants permission to create a new DomainAssociation on an App | Write | domains\* | `aws:ResourceTag/${TagKey}` |
| `amplify:CreateWebHook` | Grants permission to create a new webhook on an App | Write | branches\* | `aws:ResourceTag/${TagKey}` |
| `amplify:DeleteApp` | Grants permission to delete an existing Amplify App by appId | Write | apps\* | `aws:ResourceTag/${TagKey}` |
| `amplify:DeleteBackendEnvironment` | Grants permission to delete a branch for an Amplify App | Write | apps\* | `aws:ResourceTag/${TagKey}` |
| `amplify:DeleteBranch` | Grants permission to delete a branch for an Amplify App | Write | branches\* | `aws:ResourceTag/${TagKey}` |
| `amplify:DeleteDomainAssociation` | Grants permission to delete a DomainAssociation | Write | domains\* | `aws:ResourceTag/${TagKey}` |
| `amplify:DeleteJob` | Grants permission to delete a job, for an Amplify branch, part of Amplify App | Write | jobs\* | not listed |
| `amplify:DeleteWebHook` | Grants permission to delete a webhook by id | Write | webhooks\* | `aws:ResourceTag/${TagKey}` |
| `amplify:DisassociateWebACL` | Grants permission to disassociate a WebACL from a Resource | Write | apps\* | `aws:ResourceTag/${TagKey}` |
| `amplify:GenerateAccessLogs` | Grants permission to generate website access logs for a specific time range via a pre-signed URL | Write | apps\* | `aws:ResourceTag/${TagKey}` |
| `amplify:GetApp` | Grants permission to retrieve an existing Amplify App by appId | Read | apps\* | `aws:ResourceTag/${TagKey}` |
| `amplify:GetArtifactUrl` | Grants permission to retrieve artifact info that corresponds to a artifactId | Read | apps\* | `aws:ResourceTag/${TagKey}` |
| `amplify:GetBackendEnvironment` | Grants permission to retrieve a backend environment for an Amplify App | Read | apps\* | `aws:ResourceTag/${TagKey}` |
| `amplify:GetBranch` | Grants permission to retrieve a branch for an Amplify App | Read | branches\* | `aws:ResourceTag/${TagKey}` |
| `amplify:GetDomainAssociation` | Grants permission to retrieve domain info that corresponds to an appId and domainName | Read | domains\* | `aws:ResourceTag/${TagKey}` |
| `amplify:GetJob` | Grants permission to get a job for a branch, part of an Amplify App | Read | jobs\* | not listed |
| `amplify:GetWebACLForResource` | Grants permission to retrieve the WebACL associated with a Resource | Read | apps\* | `aws:ResourceTag/${TagKey}` |
| `amplify:GetWebHook` | Grants permission to retrieve webhook info that corresponds to a webhookId | Read | webhooks\* | `aws:ResourceTag/${TagKey}` |
| `amplify:ListApps` | Grants permission to list existing Amplify Apps | List | not listed | not listed |
| `amplify:ListArtifacts` | Grants permission to list artifacts with an app, a branch, a job and an artifact type | List | apps\* | `aws:ResourceTag/${TagKey}` |
| `amplify:ListBackendEnvironments` | Grants permission to list backend environments for an Amplify App | List | apps\* | `aws:ResourceTag/${TagKey}` |
| `amplify:ListBranches` | Grants permission to list branches for an Amplify App | List | apps\* | `aws:ResourceTag/${TagKey}` |
| `amplify:ListDomainAssociations` | Grants permission to list domains with an app | List | apps\* | `aws:ResourceTag/${TagKey}` |
| `amplify:ListJobs` | Grants permission to list Jobs for a branch, part of an Amplify App | List | branches\* | `aws:ResourceTag/${TagKey}` |
| `amplify:ListResourcesForWebACL` | Grants permission to list the Resources associated with a WebACL | List | not listed | not listed |
| `amplify:ListTagsForResource` | Grants permission to list tags for an AWS Amplify Console resource | Read | apps, branches, domains, webhooks | `aws:ResourceTag/${TagKey}` |
| `amplify:ListWebHooks` | Grants permission to list webhooks on an App | List | apps\* | `aws:ResourceTag/${TagKey}` |
| `amplify:StartDeployment` | Grants permission to start a deployment for manual deploy apps. (Apps are not connected to repository) | Write | branches\* | `aws:ResourceTag/${TagKey}` |
| `amplify:StartJob` | Grants permission to start a new job for a branch, part of an Amplify App | Write | jobs\* | not listed |
| `amplify:StopJob` | Grants permission to stop a job that is in progress, for an Amplify branch, part of Amplify App | Write | jobs\* | not listed |
| `amplify:TagResource` | Grants permission to tag an AWS Amplify Console resource | Tagging, Write | apps, branches, domains, webhooks | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `amplify:UntagResource` | Grants permission to remove a tag from an AWS Amplify Console resource | Tagging, Write | apps, branches, domains, webhooks | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `amplify:UpdateApp` | Grants permission to update an existing Amplify App | Write | apps\* | `aws:ResourceTag/${TagKey}` |
| `amplify:UpdateBranch` | Grants permission to update a branch for an Amplify App | Write | branches\* | `aws:ResourceTag/${TagKey}` |
| `amplify:UpdateDomainAssociation` | Grants permission to update a DomainAssociation on an App | Write | domains\* | `aws:ResourceTag/${TagKey}` |
| `amplify:UpdateWebHook` | Grants permission to update a webhook | Write | webhooks\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `apps` | `arn:${Partition}:amplify:${Region}:${Account}:apps/${AppId}` | `aws:ResourceTag/${TagKey}` |
| `branches` | `arn:${Partition}:amplify:${Region}:${Account}:apps/${AppId}/branches/${BranchName}` | `aws:ResourceTag/${TagKey}` |
| `domains` | `arn:${Partition}:amplify:${Region}:${Account}:apps/${AppId}/domains/${DomainName}` | `aws:ResourceTag/${TagKey}` |
| `jobs` | `arn:${Partition}:amplify:${Region}:${Account}:apps/${AppId}/branches/${BranchName}/jobs/${JobId}` | not listed |
| `webhooks` | `arn:${Partition}:amplify:${Region}:${Account}:webhooks/${WebhookId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a tag's key and value in a request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by a tag's key associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys in a request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateApp` | not listed | `amplify:CreateApp`, `amplify:TagResource`, `iam:PassRole` |
| `CreateBackendEnvironment` | not listed | `amplify:CreateBackendEnvironment` |
| `CreateBranch` | not listed | `amplify:CreateBranch`, `amplify:TagResource`, `iam:PassRole` |
| `CreateDeployment` | not listed | `amplify:CreateDeployment` |
| `CreateDomainAssociation` | not listed | `amplify:CreateDomainAssociation`, `iam:PassRole` |
| `CreateWebhook` | not listed | `amplify:CreateWebHook` |
| `DeleteApp` | not listed | `amplify:DeleteApp` |
| `DeleteBackendEnvironment` | not listed | `amplify:DeleteBackendEnvironment` |
| `DeleteBranch` | not listed | `amplify:DeleteBranch` |
| `DeleteDomainAssociation` | not listed | `amplify:DeleteDomainAssociation` |
| `DeleteJob` | not listed | `amplify:DeleteJob` |
| `DeleteWebhook` | not listed | `amplify:DeleteWebHook` |
| `GenerateAccessLogs` | not listed | `amplify:GenerateAccessLogs` |
| `GetApp` | not listed | `amplify:GetApp` |
| `GetArtifactUrl` | not listed | `amplify:GetArtifactUrl` |
| `GetBackendEnvironment` | not listed | `amplify:GetBackendEnvironment` |
| `GetBranch` | not listed | `amplify:GetBranch` |
| `GetDomainAssociation` | not listed | `amplify:GetDomainAssociation` |
| `GetJob` | not listed | `amplify:GetJob` |
| `GetWebhook` | not listed | `amplify:GetWebHook` |
| `ListApps` | not listed | `amplify:ListApps` |
| `ListArtifacts` | not listed | `amplify:ListArtifacts` |
| `ListBackendEnvironments` | not listed | `amplify:ListBackendEnvironments` |
| `ListBranches` | not listed | `amplify:ListBranches` |
| `ListDomainAssociations` | not listed | `amplify:ListDomainAssociations` |
| `ListJobs` | not listed | `amplify:ListJobs` |
| `ListTagsForResource` | not listed | `amplify:ListTagsForResource` |
| `ListWebhooks` | not listed | `amplify:ListWebHooks` |
| `StartDeployment` | not listed | `amplify:StartDeployment` |
| `StartJob` | not listed | `amplify:StartJob` |
| `StopJob` | not listed | `amplify:StopJob` |
| `TagResource` | not listed | `amplify:TagResource` |
| `UntagResource` | not listed | `amplify:UntagResource` |
| `UpdateApp` | not listed | `amplify:UpdateApp`, `iam:PassRole` |
| `UpdateBranch` | not listed | `amplify:UpdateBranch`, `iam:PassRole` |
| `UpdateDomainAssociation` | not listed | `amplify:UpdateDomainAssociation`, `iam:PassRole` |
| `UpdateWebhook` | not listed | `amplify:UpdateWebHook` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_amplify.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/amplify/latest/userguide/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
