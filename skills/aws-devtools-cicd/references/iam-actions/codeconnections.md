---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codeconnections.html
---

# AWS CodeConnections IAM actions, resources and condition keys (`codeconnections`)

## Signature / Usage

Use `codeconnections:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `codeconnections` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/dtconsole/latest/userguide/security_iam_id-based-policy-examples-connections.html (lines 257-274 of its Markdown twin https://docs.aws.amazon.com/dtconsole/latest/userguide/security_iam_id-based-policy-examples-connections.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Id": "ConnectionsforReadOnly",
    "Statement": [
        {
            "Sid": "ReadsAPIAccess",
            "Effect": "Allow",
            "Action": [
            "codeconnections:GetConnection",
            "codeconnections:ListConnections",
            "codeconnections:ListInstallationTargets",
            "codeconnections:GetInstallationUrl",
            "codeconnections:ListTagsForResource"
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
| `codeconnections:CreateConnection` | Grants permission to create a Connection resource | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `codeconnections:ProviderType` |
| `codeconnections:CreateHost` | Grants permission to create a host resource | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `codeconnections:ProviderType`, `codeconnections:VpcId` |
| `codeconnections:CreateRepositoryLink` | Grants permission to create a repository link | Write | Connection\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `codeconnections:CreateSyncConfiguration` | Grants permission to create a template sync config | Write | RepositoryLink\* | `aws:ResourceTag/${TagKey}`, `codeconnections:Branch` |
| `codeconnections:DeleteConnection` | Grants permission to delete a Connection resource | Write | Connection\* | `aws:ResourceTag/${TagKey}` |
| `codeconnections:DeleteHost` | Grants permission to delete a host resource | Write | Host\* | `aws:ResourceTag/${TagKey}` |
| `codeconnections:DeleteRepositoryLink` | Grants permission to delete a repository link | Write | RepositoryLink\* | `aws:ResourceTag/${TagKey}` |
| `codeconnections:DeleteSyncConfiguration` | Grants permission to delete a sync configuration | Write | not listed | not listed |
| `codeconnections:GetConnection` | Grants permission to get details about a Connection resource | Read | Connection\* | `aws:ResourceTag/${TagKey}` |
| `codeconnections:GetHost` | Grants permission to get details about a host resource | Read | Host\* | `aws:ResourceTag/${TagKey}` |
| `codeconnections:GetRepositoryLink` | Grants permission to describe a repository link | Read | RepositoryLink\* | `aws:ResourceTag/${TagKey}` |
| `codeconnections:GetRepositorySyncStatus` | Grants permission to get the latest sync status for a repository | Read | RepositoryLink\* | `aws:ResourceTag/${TagKey}`, `codeconnections:Branch` |
| `codeconnections:GetResourcePolicy` | Grants permission to retrieve the resource policy configured for a Connection | Read | Connection\* | `aws:ResourceTag/${TagKey}` |
| `codeconnections:GetResourceSyncStatus` | Grants permission to get the latest sync status for a resource (cfn stack or other resources) | Read | not listed | not listed |
| `codeconnections:GetSyncBlockerSummary` | Grants permission to describe service sync blockers on a resource (cfn stack or other resources) | Read | not listed | not listed |
| `codeconnections:GetSyncConfiguration` | Grants permission to describe a sync configuration | Read | not listed | not listed |
| `codeconnections:ListConnections` | Grants permission to list Connection resources | List | Connection\* | `aws:ResourceTag/${TagKey}`, `codeconnections:ProviderTypeFilter` |
| `codeconnections:ListHosts` | Grants permission to list host resources | List | not listed | `codeconnections:ProviderTypeFilter` |
| `codeconnections:ListRepositoryLinks` | Grants permission to list repository links | List | not listed | not listed |
| `codeconnections:ListRepositorySyncDefinitions` | Grants permission to list repository sync definitions | List | not listed | not listed |
| `codeconnections:ListSyncConfigurations` | Grants permission to list sync configurations for a repository link | List | not listed | not listed |
| `codeconnections:ListTagsForResource` | Grants permission to the set of key-value pairs that are used to manage the resource | List | Connection, Host, RepositoryLink | `aws:ResourceTag/${TagKey}` |
| `codeconnections:TagResource` | Grants permission to add or modify the tags of the given resource | Tagging, Write | Connection, Host, RepositoryLink | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `codeconnections:UntagResource` | Grants permission to remove tags from an AWS resource | Tagging, Write | Connection, Host, RepositoryLink | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `codeconnections:UpdateConnectionInstallation` | Grants permission to update a Connection resource with an installation of the CodeStar Connections App | Write | Connection\* | `aws:ResourceTag/${TagKey}`, `codeconnections:InstallationId` |
| `codeconnections:UpdateHost` | Grants permission to update a host resource | Write | Host\* | `aws:ResourceTag/${TagKey}`, `codeconnections:VpcId` |
| `codeconnections:UpdateRepositoryLink` | Grants permission to update a repository link | Write | RepositoryLink\* | `aws:ResourceTag/${TagKey}` |
| `codeconnections:UpdateSyncBlocker` | Grants permission to update a sync blocker for a resource (cfn stack or other resources) | Write | not listed | not listed |
| `codeconnections:UpdateSyncConfiguration` | Grants permission to update a sync configuration | Write | not listed | `codeconnections:Branch` |
| `codeconnections:GetConnectionToken` | Grants permission to get a Connection token to call provider actions | Read | Connection\* | `aws:ResourceTag/${TagKey}` |
| `codeconnections:GetIndividualAccessToken` | Grants permission to associate a third party, such as a Bitbucket App installation, with a Connection | Read | not listed | `codeconnections:ProviderType` |
| `codeconnections:GetInstallationUrl` | Grants permission to associate a third party, such as a Bitbucket App installation, with a Connection | Read | not listed | `codeconnections:ProviderType` |
| `codeconnections:ListInstallationTargets` | Grants permission to associate a third party, such as a Bitbucket App installation, with a Connection | List | not listed | not listed |
| `codeconnections:PassConnection` | Grants permission to pass a Connection resource to an AWS service that accepts a Connection ARN as input, such as codepipeline:CreatePipeline | Read | Connection\* | `aws:ResourceTag/${TagKey}`, `codeconnections:PassedToService` |
| `codeconnections:PassRepository` | Grants permission to pass a repository link resource to an AWS service that accepts a RepositoryLinkId as input, such as codeconnections:CreateSyncConfiguration | Read | RepositoryLink\* | `aws:ResourceTag/${TagKey}`, `codeconnections:PassedToService` |
| `codeconnections:RegisterAppCode` | Grants permission to associate a third party server, such as a GitHub Enterprise Server instance, with a Host | Read | not listed | `codeconnections:HostArn` |
| `codeconnections:StartAppRegistrationHandshake` | Grants permission to associate a third party server, such as a GitHub Enterprise Server instance, with a Host | Read | not listed | `codeconnections:HostArn` |
| `codeconnections:StartOAuthHandshake` | Grants permission to associate a third party, such as a Bitbucket App installation, with a Connection | Read | not listed | `codeconnections:ProviderType` |
| `codeconnections:UseConnection` | Grants permission to use a Connection resource to call provider actions | Read | Connection\* | `aws:ResourceTag/${TagKey}`, `codeconnections:BranchName`, `codeconnections:FullRepositoryId`, `codeconnections:OwnerId`, `codeconnections:ProviderAction`, `codeconnections:ProviderPermissionsRequired`, `codeconnections:RepositoryName` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `Connection` | `arn:${Partition}:codeconnections:${Region}:${Account}:connection/${ConnectionId}` | `aws:ResourceTag/${TagKey}` |
| `Host` | `arn:${Partition}:codeconnections:${Region}:${Account}:host/${HostId}` | `aws:ResourceTag/${TagKey}` |
| `RepositoryLink` | `arn:${Partition}:codeconnections:${Region}:${Account}:repository-link/${RepositoryLinkId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |
| `codeconnections:Branch` | Filters access by the branch name that is passed in the request | String |
| `codeconnections:BranchName` | Filters access by the branch name that is passed in the request. Applies only to UseConnection requests for access to a specific repository branch | String |
| `codeconnections:FullRepositoryId` | Filters access by the repository that is passed in the request. Applies only to UseConnection requests for access to a specific repository | String |
| `codeconnections:HostArn` | Filters access by the host resource associated with the connection used in the request | ARN |
| `codeconnections:InstallationId` | Filters access by the third-party ID (such as the Bitbucket App installation ID for CodeConnections) that is used to update a Connection. Allows you to restrict which third-party App installations can be used to make a Connection | String |
| `codeconnections:OwnerId` | Filters access by the owner of the third-party repository. Applies only to UseConnection requests for access to repositories owned by a specific user | String |
| `codeconnections:PassedToService` | Filters access by the service to which the principal is allowed to pass a Connection or RepositoryLink | String |
| `codeconnections:ProviderAction` | Filters access by the provider action in a UseConnection request such as ListRepositories. See documentation for all valid values | String |
| `codeconnections:ProviderPermissionsRequired` | Filters access by the write permissions of a provider action in a UseConnection request. Valid types include read\_only and read\_write | String |
| `codeconnections:ProviderType` | Filters access by the type of third-party provider passed in the request | String |
| `codeconnections:ProviderTypeFilter` | Filters access by the type of third-party provider used to filter results | String |
| `codeconnections:RepositoryName` | Filters access by the repository name that is passed in the request. Applies only to UseConnection requests for access to repositories owned by a specific user | String |
| `codeconnections:VpcId` | Filters access by the VpcId passed in the request | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateConnection` | not listed | `codeconnections:CreateConnection`, `codeconnections:TagResource`, `codestar-connections:CreateConnection`, `codestar-connections:TagResource` |
| `CreateHost` | not listed | `codeconnections:CreateHost`, `codeconnections:TagResource`, `codestar-connections:CreateHost`, `codestar-connections:TagResource` |
| `CreateRepositoryLink` | not listed | `codeconnections:CreateRepositoryLink`, `codeconnections:PassConnection`, `codeconnections:TagResource`, `codeconnections:UseConnection`, `codestar-connections:CreateRepositoryLink`, `codestar-connections:PassConnection`, `codestar-connections:TagResource`, `codestar-connections:UseConnection` |
| `CreateSyncConfiguration` | not listed | `codeconnections:CreateSyncConfiguration`, `codeconnections:PassRepository`, `codestar-connections:CreateSyncConfiguration`, `codestar-connections:PassRepository`, `iam:PassRole` |
| `DeleteConnection` | not listed | `codeconnections:DeleteConnection`, `codestar-connections:DeleteConnection` |
| `DeleteHost` | not listed | `codeconnections:DeleteHost`, `codestar-connections:DeleteHost` |
| `DeleteRepositoryLink` | not listed | `codeconnections:DeleteRepositoryLink`, `codestar-connections:DeleteRepositoryLink` |
| `DeleteSyncConfiguration` | not listed | `codeconnections:DeleteSyncConfiguration`, `codestar-connections:DeleteSyncConfiguration` |
| `GetConnection` | not listed | `codeconnections:GetConnection`, `codestar-connections:GetConnection` |
| `GetHost` | not listed | `codeconnections:GetHost`, `codestar-connections:GetHost` |
| `GetRepositoryLink` | not listed | `codeconnections:GetRepositoryLink`, `codestar-connections:GetRepositoryLink` |
| `GetRepositorySyncStatus` | not listed | `codeconnections:GetRepositorySyncStatus`, `codestar-connections:GetRepositorySyncStatus` |
| `GetResourceSyncStatus` | not listed | `codeconnections:GetResourceSyncStatus`, `codestar-connections:GetResourceSyncStatus` |
| `GetSyncBlockerSummary` | not listed | `codeconnections:GetSyncBlockerSummary`, `codestar-connections:GetSyncBlockerSummary` |
| `GetSyncConfiguration` | not listed | `codeconnections:GetSyncConfiguration`, `codestar-connections:GetSyncConfiguration` |
| `ListConnections` | not listed | `codeconnections:ListConnections`, `codestar-connections:ListConnections` |
| `ListHosts` | not listed | `codeconnections:ListHosts`, `codestar-connections:ListHosts` |
| `ListRepositoryLinks` | not listed | `codeconnections:ListRepositoryLinks`, `codestar-connections:ListRepositoryLinks` |
| `ListRepositorySyncDefinitions` | not listed | `codeconnections:ListRepositorySyncDefinitions`, `codestar-connections:ListRepositorySyncDefinitions` |
| `ListSyncConfigurations` | not listed | `codeconnections:ListSyncConfigurations`, `codestar-connections:ListSyncConfigurations` |
| `ListTagsForResource` | not listed | `codeconnections:ListTagsForResource`, `codestar-connections:ListTagsForResource` |
| `TagResource` | not listed | `codeconnections:TagResource`, `codestar-connections:TagResource` |
| `UntagResource` | not listed | `codeconnections:UntagResource`, `codestar-connections:UntagResource` |
| `UpdateHost` | not listed | `codeconnections:UpdateHost`, `codestar-connections:UpdateHost` |
| `UpdateRepositoryLink` | not listed | `codeconnections:PassConnection`, `codeconnections:UpdateRepositoryLink`, `codeconnections:UseConnection`, `codestar-connections:PassConnection`, `codestar-connections:UpdateRepositoryLink`, `codestar-connections:UseConnection` |
| `UpdateSyncBlocker` | not listed | `codeconnections:UpdateSyncBlocker`, `codestar-connections:UpdateSyncBlocker` |
| `UpdateSyncConfiguration` | not listed | `codeconnections:PassRepository`, `codeconnections:UpdateSyncConfiguration`, `codestar-connections:PassRepository`, `codestar-connections:UpdateSyncConfiguration`, `iam:PassRole` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codeconnections.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/dtconsole/latest/userguide/security_iam_id-based-policy-examples-connections.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/dtconsole/latest/userguide/security_iam_id-based-policy-examples-connections.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
