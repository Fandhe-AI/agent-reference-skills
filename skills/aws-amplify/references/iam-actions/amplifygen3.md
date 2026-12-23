---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_amplifygen3.html
---

# AWS Amplify Gen 3 IAM actions, resources and condition keys (`amplifygen3`)

## Signature / Usage

Use `amplifygen3:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `amplifygen3` from the Service Authorization Reference.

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
| `amplifygen3:AcceptForkPullRequestDeployment` | Grants permission to accept a pull request deployment from a forked repository | Write | Environment\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:CancelGradualRollout` | Grants permission to cancel a gradual rollout for an alias of an environment | Write | Alias\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:Connect` | Grants permission to connect to an Amplify Gen 3 backend as a service identity, through the REST interface or Postgres relay | Write | Branch\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:CreateApp` | Grants permission to create a new App | Write | App\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `amplifygen3:CreateDeployment` | Grants permission to create a deployment for an environment of an App | Write | Environment\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `amplifygen3:CreateDomainAssociation` | Grants permission to create a new domain association for an App | Write | DomainAssociation\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `amplifygen3:CreateEnvironment` | Grants permission to create a new environment for an App | Write | Environment\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `amplifygen3:CreateIntegrationConfiguration` | Grants permission to create a new integration configuration | Write | IntegrationConfiguration\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `amplifygen3:CreateIntegrationConnection` | Grants permission to create a connection between an integration configuration and an environment | Write | Environment\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:CreateNetworkConnector` | Grants permission to create a new network connector | Write | NetworkConnector\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `amplifygen3:CreateSourceUpload` | Grants permission to create a source upload and retrieve a pre-signed URL for uploading source artifacts | Write | not listed | not listed |
| `amplifygen3:DeleteAlias` | Grants permission to delete an alias for an environment of an App | Write | Alias\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:DeleteApp` | Grants permission to delete an App | Write | App\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:DeleteBackendFromApp` | Grants permission to delete the backend from an App | Write | App\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:DeleteBranch` | Grants permission to delete a branch for an environment of an App | Write | Branch\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:DeleteDeployment` | Grants permission to delete a deployment for an environment of an App | Write | Deployment\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:DeleteDomainAssociation` | Grants permission to delete a domain association for an App | Write | DomainAssociation\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:DeleteEnvironment` | Grants permission to delete an environment for an App | Write | Environment\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:DeleteEnvironmentVariables` | Grants permission to delete environment variables for an environment of an App | Write | Environment\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:DeleteGitConnection` | Grants permission to delete a Git connection | Write | not listed | not listed |
| `amplifygen3:DeleteIdentityProviderConfig` | Grants permission to delete the identity provider configuration for an App | Write | App\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:DeleteIntegrationConfiguration` | Grants permission to delete an integration configuration | Write | IntegrationConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:DeleteIntegrationConnection` | Grants permission to delete an integration connection | Write | not listed | not listed |
| `amplifygen3:DeleteNetworkConnector` | Grants permission to delete a network connector | Write | NetworkConnector\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:DeleteSourceUpload` | Grants permission to delete a source upload | Write | not listed | not listed |
| `amplifygen3:DisableAccessControl` | Grants permission to disable access control for an environment of an App | Write | Environment\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:EnableAccessControl` | Grants permission to enable access control for an environment of an App | Write | Environment\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:GetAccessControl` | Grants permission to retrieve the access control configuration for an environment of an App | Read | Environment\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:GetAlias` | Grants permission to retrieve an alias for an environment of an App | Read | Alias\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:GetApiKey` | Grants permission to retrieve an API key of a branch | Read | Branch\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:GetApp` | Grants permission to retrieve an App | Read | App\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:GetBranch` | Grants permission to retrieve a branch for an environment of an App | Read | Branch\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:GetDeployment` | Grants permission to retrieve a deployment for an environment of an App | Read | Deployment\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:GetDomainAssociation` | Grants permission to retrieve a domain association for an App | Read | DomainAssociation\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:GetDomainConnectUrl` | Grants permission to retrieve a domain connect redirect URL for one-click DNS setup | Read | DomainAssociation\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:GetEnvironment` | Grants permission to retrieve an environment for an App | Read | Environment\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:GetEnvironmentsForNetworkConnector` | Grants permission to retrieve the environments associated with a network connector | List | NetworkConnector\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:GetFile` | Grants permission to retrieve a file from a repository | Read | not listed | not listed |
| `amplifygen3:GetFolder` | Grants permission to retrieve a folder from a repository | Read | not listed | not listed |
| `amplifygen3:GetIdentityProviderConfig` | Grants permission to retrieve the identity provider configuration for an App | Read | App\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:GetIntegrationConfiguration` | Grants permission to retrieve an integration configuration | Read | IntegrationConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:GetIntegrationConnection` | Grants permission to retrieve an integration connection | Read | not listed | not listed |
| `amplifygen3:GetNetworkConnector` | Grants permission to retrieve a network connector | Read | NetworkConnector\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:GetRestoreWindow` | Grants permission to retrieve the point-in-time restore window of a branch | Read | Branch\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:GetSourceUpload` | Grants permission to retrieve a source upload | Read | not listed | not listed |
| `amplifygen3:ListAccessControls` | Grants permission to list access control configurations for an App | List | App\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:ListAliases` | Grants permission to list aliases for an environment of an App | List | Environment\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:ListApiKeys` | Grants permission to list the API keys of a branch | List | Branch\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:ListApps` | Grants permission to list Apps | List | not listed | not listed |
| `amplifygen3:ListBranches` | Grants permission to list branches for an environment of an App | List | Environment\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:ListDeploymentsForApp` | Grants permission to list deployments for an App | List | App\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:ListDeploymentsForEnvironment` | Grants permission to list deployments for an environment of an App | List | Environment\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:ListDomainAssociationsForAccount` | Grants permission to list domain associations for an account | List | not listed | not listed |
| `amplifygen3:ListDomainAssociationsForApp` | Grants permission to list domain associations for an App | List | App\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:ListEnvironmentVariables` | Grants permission to list environment variables for an environment of an App | Read | Environment\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:ListEnvironments` | Grants permission to list environments for an App | List | App\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:ListGitBranches` | Grants permission to list branches for a repository | List | not listed | not listed |
| `amplifygen3:ListGitConnections` | Grants permission to list Git connections | List | not listed | not listed |
| `amplifygen3:ListIntegrationConfigurations` | Grants permission to list integration configurations | List | not listed | not listed |
| `amplifygen3:ListIntegrationConnections` | Grants permission to list integration connections | List | not listed | not listed |
| `amplifygen3:ListIntegrationTypes` | Grants permission to list the available integration types | List | not listed | not listed |
| `amplifygen3:ListNetworkConnectors` | Grants permission to list network connectors | List | not listed | not listed |
| `amplifygen3:ListPlanViolations` | Grants permission to list the resources in your account that a target plan tier does not support | Read | not listed | not listed |
| `amplifygen3:ListRepositories` | Grants permission to list repositories for a Git connection | List | not listed | not listed |
| `amplifygen3:ListSourceUploads` | Grants permission to list source uploads | List | not listed | not listed |
| `amplifygen3:ListTagsForResource` | Grants permission to list tags for a resource | Read | Alias, App, Branch, Deployment, DomainAssociation, Environment, IntegrationConfiguration, NetworkConnector | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:PutEnvironmentVariables` | Grants permission to set environment variables for an environment of an App | Write | Environment\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:PutIdentityProviderConfig` | Grants permission to set the identity provider configuration for an App | Write | App\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:ResetCache` | Grants permission to purge cached content by cache tag for a deployment of an environment | Write | Deployment\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:RestoreBranch` | Grants permission to restore a branch to a point in time into a new branch | Write | Branch\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:ResumeBackend` | Grants permission to resume the paused backend of an App | Write | App\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:RevokeApiKey` | Grants permission to revoke an API key of a branch | Write | Branch\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:RotateIdentityProviderSecret` | Grants permission to rotate the client secret of the identity provider configuration for an App | Write | App\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:StartAuthorizationFlow` | Grants permission to start an authorization flow for connecting a Git provider | Write | not listed | not listed |
| `amplifygen3:StartCacheRevalidation` | Grants permission to revalidate cached content by cache tag for a deployment of an environment | Write | Deployment\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:TagResource` | Grants permission to tag a resource | Tagging, Write | Alias, App, Branch, Deployment, DomainAssociation, Environment, IntegrationConfiguration, NetworkConnector | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `amplifygen3:UntagResource` | Grants permission to remove tags from a resource | Tagging, Write | Alias, App, Branch, Deployment, DomainAssociation, Environment, IntegrationConfiguration, NetworkConnector | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `amplifygen3:UpdateAccessControl` | Grants permission to update the access control configuration for an environment of an App | Write | Environment\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:UpdateAliasRouting` | Grants permission to update the routing configuration of an alias for an environment of an App | Write | Alias\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:UpdateApp` | Grants permission to update an App | Write | App\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:UpdateDomainAssociation` | Grants permission to update a domain association for an App | Write | DomainAssociation\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:UpdateEnvironment` | Grants permission to update an environment for an App | Write | Environment\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:UpdateIntegrationConfiguration` | Grants permission to update an integration configuration | Write | IntegrationConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:UpdateNetworkConnector` | Grants permission to update a network connector | Write | NetworkConnector\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:AllowVendedLogDeliveryForResource` | Grants permission to configure vended log delivery for AmplifyGen3 | Permissions management, Write | Environment\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:AssociateWebACL` | Grants permission to associate a WebACL with an App | Write | App\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:DisassociateWebACL` | Grants permission to disassociate a WebACL from an App | Write | App\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:GetWebACLForResource` | Grants permission to retrieve the WebACL associated with an App | Read | App\* | `aws:ResourceTag/${TagKey}` |
| `amplifygen3:ListResourcesForWebACL` | Grants permission to list the resources associated with a WebACL | List | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `Alias` | `arn:${Partition}:amplifygen3:${Region}:${Account}:app/${AppName}/environment/${EnvironmentName}/alias/${AliasName}` | `aws:ResourceTag/${TagKey}` |
| `App` | `arn:${Partition}:amplifygen3:${Region}:${Account}:app/${AppName}` | `aws:ResourceTag/${TagKey}` |
| `Branch` | `arn:${Partition}:amplifygen3:${Region}:${Account}:app/${AppName}/environment/${EnvironmentName}/branch/${BranchName}` | `aws:ResourceTag/${TagKey}` |
| `Deployment` | `arn:${Partition}:amplifygen3:${Region}:${Account}:app/${AppName}/environment/${EnvironmentName}/deployment/${DeploymentId}` | `aws:ResourceTag/${TagKey}` |
| `DomainAssociation` | `arn:${Partition}:amplifygen3:${Region}:${Account}:app/${AppName}/domain/${DomainName}` | `aws:ResourceTag/${TagKey}` |
| `Environment` | `arn:${Partition}:amplifygen3:${Region}:${Account}:app/${AppName}/environment/${EnvironmentName}` | `aws:ResourceTag/${TagKey}` |
| `IntegrationConfiguration` | `arn:${Partition}:amplifygen3:${Region}:${Account}:integration-configuration/${IntegrationName}` | `aws:ResourceTag/${TagKey}` |
| `NetworkConnector` | `arn:${Partition}:amplifygen3:${Region}:${Account}:network-connector/${NetworkConnectorName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a tag's key and value in a request | String |
| `aws:ResourceTag/${TagKey}` | Filters actions based on the presence of tag key-value pairs in the request | String |
| `aws:TagKeys` | Filters access by the tag keys in a request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AcceptForkPullRequestDeployment` | not listed | `amplifygen3:AcceptForkPullRequestDeployment` |
| `CancelGradualRollout` | not listed | `amplifygen3:CancelGradualRollout` |
| `CreateApp` | not listed | `amplifygen3:CreateApp`, `amplifygen3:TagResource`, `iam:PassRole` |
| `CreateDeployment` | not listed | `amplifygen3:CreateDeployment`, `amplifygen3:TagResource` |
| `CreateDomainAssociation` | not listed | `amplifygen3:CreateDomainAssociation`, `amplifygen3:TagResource` |
| `CreateEnvironment` | not listed | `amplifygen3:CreateEnvironment`, `amplifygen3:TagResource`, `iam:PassRole` |
| `CreateIntegrationConfiguration` | not listed | `amplifygen3:CreateIntegrationConfiguration`, `amplifygen3:TagResource` |
| `CreateIntegrationConnection` | not listed | `amplifygen3:CreateIntegrationConnection` |
| `CreateNetworkConnector` | not listed | `amplifygen3:CreateNetworkConnector`, `amplifygen3:TagResource`, `iam:PassRole` |
| `CreateSourceUpload` | not listed | `amplifygen3:CreateSourceUpload` |
| `DeleteAlias` | not listed | `amplifygen3:DeleteAlias` |
| `DeleteApp` | not listed | `amplifygen3:DeleteApp` |
| `DeleteBackendFromApp` | not listed | `amplifygen3:DeleteBackendFromApp` |
| `DeleteBranch` | not listed | `amplifygen3:DeleteBranch` |
| `DeleteDeployment` | not listed | `amplifygen3:DeleteDeployment` |
| `DeleteDomainAssociation` | not listed | `amplifygen3:DeleteDomainAssociation` |
| `DeleteEnvironment` | not listed | `amplifygen3:DeleteEnvironment` |
| `DeleteEnvironmentVariables` | not listed | `amplifygen3:DeleteEnvironmentVariables` |
| `DeleteGitConnection` | not listed | `amplifygen3:DeleteGitConnection` |
| `DeleteIdentityProviderConfig` | not listed | `amplifygen3:DeleteIdentityProviderConfig` |
| `DeleteIntegrationConfiguration` | not listed | `amplifygen3:DeleteIntegrationConfiguration` |
| `DeleteIntegrationConnection` | not listed | `amplifygen3:DeleteIntegrationConnection` |
| `DeleteNetworkConnector` | not listed | `amplifygen3:DeleteNetworkConnector` |
| `DeleteSourceUpload` | not listed | `amplifygen3:DeleteSourceUpload` |
| `DisableAccessControl` | not listed | `amplifygen3:DisableAccessControl` |
| `EnableAccessControl` | not listed | `amplifygen3:EnableAccessControl` |
| `GetAccessControl` | not listed | `amplifygen3:GetAccessControl` |
| `GetAlias` | not listed | `amplifygen3:GetAlias` |
| `GetApiKey` | not listed | `amplifygen3:GetApiKey` |
| `GetApp` | not listed | `amplifygen3:GetApp` |
| `GetBranch` | not listed | `amplifygen3:GetBranch` |
| `GetDeployment` | not listed | `amplifygen3:GetDeployment` |
| `GetDomainAssociation` | not listed | `amplifygen3:GetDomainAssociation` |
| `GetDomainConnectUrl` | not listed | `amplifygen3:GetDomainConnectUrl` |
| `GetEnvironment` | not listed | `amplifygen3:GetEnvironment` |
| `GetEnvironmentsForNetworkConnector` | not listed | `amplifygen3:GetEnvironmentsForNetworkConnector` |
| `GetFile` | not listed | `amplifygen3:GetFile` |
| `GetFolder` | not listed | `amplifygen3:GetFolder` |
| `GetIdentityProviderConfig` | not listed | `amplifygen3:GetIdentityProviderConfig` |
| `GetIntegrationConfiguration` | not listed | `amplifygen3:GetIntegrationConfiguration` |
| `GetIntegrationConnection` | not listed | `amplifygen3:GetIntegrationConnection` |
| `GetNetworkConnector` | not listed | `amplifygen3:GetNetworkConnector` |
| `GetRestoreWindow` | not listed | `amplifygen3:GetRestoreWindow` |
| `GetSourceUpload` | not listed | `amplifygen3:GetSourceUpload` |
| `ListAccessControls` | not listed | `amplifygen3:ListAccessControls` |
| `ListAliases` | not listed | `amplifygen3:ListAliases` |
| `ListApiKeys` | not listed | `amplifygen3:ListApiKeys` |
| `ListApps` | not listed | `amplifygen3:ListApps` |
| `ListBranches` | not listed | `amplifygen3:ListBranches` |
| `ListDeploymentsForApp` | not listed | `amplifygen3:ListDeploymentsForApp` |
| `ListDeploymentsForEnvironment` | not listed | `amplifygen3:ListDeploymentsForEnvironment` |
| `ListDomainAssociationsForAccount` | not listed | `amplifygen3:ListDomainAssociationsForAccount` |
| `ListDomainAssociationsForApp` | not listed | `amplifygen3:ListDomainAssociationsForApp` |
| `ListEnvironmentVariables` | not listed | `amplifygen3:ListEnvironmentVariables` |
| `ListEnvironments` | not listed | `amplifygen3:ListEnvironments` |
| `ListGitBranches` | not listed | `amplifygen3:ListGitBranches` |
| `ListGitConnections` | not listed | `amplifygen3:ListGitConnections` |
| `ListIntegrationConfigurations` | not listed | `amplifygen3:ListIntegrationConfigurations` |
| `ListIntegrationConnections` | not listed | `amplifygen3:ListIntegrationConnections` |
| `ListIntegrationTypes` | not listed | `amplifygen3:ListIntegrationTypes` |
| `ListNetworkConnectors` | not listed | `amplifygen3:ListNetworkConnectors` |
| `ListPlanViolations` | not listed | `amplifygen3:ListPlanViolations` |
| `ListRepositories` | not listed | `amplifygen3:ListRepositories` |
| `ListSourceUploads` | not listed | `amplifygen3:ListSourceUploads` |
| `ListTagsForResource` | not listed | `amplifygen3:ListTagsForResource` |
| `PutEnvironmentVariables` | not listed | `amplifygen3:PutEnvironmentVariables` |
| `PutIdentityProviderConfig` | not listed | `amplifygen3:PutIdentityProviderConfig` |
| `ResetCache` | not listed | `amplifygen3:ResetCache` |
| `RestoreBranch` | not listed | `amplifygen3:RestoreBranch` |
| `ResumeBackend` | not listed | `amplifygen3:ResumeBackend` |
| `RevokeApiKey` | not listed | `amplifygen3:RevokeApiKey` |
| `RotateIdentityProviderSecret` | not listed | `amplifygen3:RotateIdentityProviderSecret` |
| `StartAuthorizationFlow` | not listed | `amplifygen3:StartAuthorizationFlow` |
| `StartCacheRevalidation` | not listed | `amplifygen3:StartCacheRevalidation` |
| `TagResource` | not listed | `amplifygen3:TagResource` |
| `UntagResource` | not listed | `amplifygen3:UntagResource` |
| `UpdateAccessControl` | not listed | `amplifygen3:UpdateAccessControl` |
| `UpdateAliasRouting` | not listed | `amplifygen3:UpdateAliasRouting` |
| `UpdateApp` | not listed | `amplifygen3:UpdateApp` |
| `UpdateDomainAssociation` | not listed | `amplifygen3:UpdateDomainAssociation` |
| `UpdateEnvironment` | not listed | `amplifygen3:UpdateEnvironment`, `iam:PassRole` |
| `UpdateIntegrationConfiguration` | not listed | `amplifygen3:UpdateIntegrationConfiguration` |
| `UpdateNetworkConnector` | not listed | `amplifygen3:UpdateNetworkConnector`, `iam:PassRole` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_amplifygen3.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/amplify/latest/userguide/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
