---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codestar-connections.html
---

# AWS CodeStar Connections IAM actions, resources and condition keys (`codestar-connections`)

## Signature / Usage

Use `codestar-connections:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `codestar-connections` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/dtconsole/latest/userguide/security_iam_id-based-policy-examples-connections.html (lines 66-91 of its Markdown twin https://docs.aws.amazon.com/dtconsole/latest/userguide/security_iam_id-based-policy-examples-connections.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "codestar-connections:CreateConnection",
                "codestar-connections:DeleteConnection",
                "codestar-connections:GetConnection",
                "codestar-connections:ListConnections",
                "codestar-connections:GetInstallationUrl",
                "codestar-connections:GetIndividualAccessToken",
                "codestar-connections:ListInstallationTargets",
                "codestar-connections:StartOAuthHandshake",
                "codestar-connections:UpdateConnectionInstallation",
                "codestar-connections:UseConnection",
                "codestar-connections:TagResource",
                "codestar-connections:ListTagsForResource",
                "codestar-connections:UntagResource"
            ],
            "Resource": [
                "*"
            ]
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `codestar-connections:CreateConnection` | Grants permission to create a Connection resource | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `codestar-connections:ProviderType` |
| `codestar-connections:CreateHost` | Grants permission to create a host resource | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `codestar-connections:ProviderType`, `codestar-connections:VpcId` |
| `codestar-connections:CreateRepositoryLink` | Grants permission to create a repository link | Write | Connection\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `codestar-connections:CreateSyncConfiguration` | Grants permission to create a template sync config | Write | RepositoryLink\* | `aws:ResourceTag/${TagKey}`, `codestar-connections:Branch` |
| `codestar-connections:DeleteConnection` | Grants permission to delete a Connection resource | Write | Connection\* | `aws:ResourceTag/${TagKey}` |
| `codestar-connections:DeleteHost` | Grants permission to delete a host resource | Write | Host\* | `aws:ResourceTag/${TagKey}` |
| `codestar-connections:DeleteRepositoryLink` | Grants permission to delete a repository link | Write | RepositoryLink\* | `aws:ResourceTag/${TagKey}` |
| `codestar-connections:DeleteSyncConfiguration` | Grants permission to delete a sync configuration | Write | not listed | not listed |
| `codestar-connections:GetConnection` | Grants permission to get details about a Connection resource | Read | Connection\* | `aws:ResourceTag/${TagKey}` |
| `codestar-connections:GetHost` | Grants permission to get details about a host resource | Read | Host\* | `aws:ResourceTag/${TagKey}` |
| `codestar-connections:GetRepositoryLink` | Grants permission to describe a repository link | Read | RepositoryLink\* | `aws:ResourceTag/${TagKey}` |
| `codestar-connections:GetRepositorySyncStatus` | Grants permission to get the latest sync status for a repository | Read | RepositoryLink\* | `aws:ResourceTag/${TagKey}`, `codestar-connections:Branch` |
| `codestar-connections:GetResourceSyncStatus` | Grants permission to get the latest sync status for a resource (cfn stack or other resources) | Read | not listed | not listed |
| `codestar-connections:GetSyncBlockerSummary` | Grants permission to describe service sync blockers on a resource (cfn stack or other resources) | Read | not listed | not listed |
| `codestar-connections:GetSyncConfiguration` | Grants permission to describe a sync configuration | Read | not listed | not listed |
| `codestar-connections:ListConnections` | Grants permission to list Connection resources | List | Connection\* | `aws:ResourceTag/${TagKey}`, `codestar-connections:ProviderTypeFilter` |
| `codestar-connections:ListHosts` | Grants permission to list host resources | List | not listed | `codestar-connections:ProviderTypeFilter` |
| `codestar-connections:ListRepositoryLinks` | Grants permission to list repository links | List | not listed | not listed |
| `codestar-connections:ListRepositorySyncDefinitions` | Grants permission to list repository sync definitions | List | not listed | not listed |
| `codestar-connections:ListSyncConfigurations` | Grants permission to list sync configurations for a repository link | List | not listed | not listed |
| `codestar-connections:ListTagsForResource` | Grants permission to the set of key-value pairs that are used to manage the resource | List | Connection, Host, RepositoryLink | `aws:ResourceTag/${TagKey}` |
| `codestar-connections:TagResource` | Grants permission to add or modify the tags of the given resource | Tagging, Write | Connection, Host, RepositoryLink | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `codestar-connections:UntagResource` | Grants permission to remove tags from an AWS resource | Tagging, Write | Connection, Host, RepositoryLink | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `codestar-connections:UpdateConnectionInstallation` | Grants permission to update a Connection resource with an installation of the CodeStar Connections App | Write | Connection\* | `aws:ResourceTag/${TagKey}`, `codestar-connections:InstallationId` |
| `codestar-connections:UpdateHost` | Grants permission to update a host resource | Write | Host\* | `aws:ResourceTag/${TagKey}`, `codestar-connections:VpcId` |
| `codestar-connections:UpdateRepositoryLink` | Grants permission to update a repository link | Write | RepositoryLink\* | `aws:ResourceTag/${TagKey}` |
| `codestar-connections:UpdateSyncBlocker` | Grants permission to update a sync blocker for a resource (cfn stack or other resources) | Write | not listed | not listed |
| `codestar-connections:UpdateSyncConfiguration` | Grants permission to update a sync configuration | Write | not listed | `codestar-connections:Branch` |
| `codestar-connections:GetConnectionToken` | Grants permission to get a Connection token to call provider actions | Read | Connection\* | `aws:ResourceTag/${TagKey}` |
| `codestar-connections:GetIndividualAccessToken` | Grants permission to associate a third party, such as a Bitbucket App installation, with a Connection | Read | not listed | `codestar-connections:ProviderType` |
| `codestar-connections:GetInstallationUrl` | Grants permission to associate a third party, such as a Bitbucket App installation, with a Connection | Read | not listed | `codestar-connections:ProviderType` |
| `codestar-connections:ListInstallationTargets` | Grants permission to associate a third party, such as a Bitbucket App installation, with a Connection | List | not listed | not listed |
| `codestar-connections:PassConnection` | Grants permission to pass a Connection resource to an AWS service that accepts a Connection ARN as input, such as codepipeline:CreatePipeline | Read | Connection\* | `aws:ResourceTag/${TagKey}`, `codestar-connections:PassedToService` |
| `codestar-connections:PassRepository` | Grants permission to pass a repository link resource to an AWS service that accepts a RepositoryLinkId as input, such as codestar-connections:CreateSyncConfiguration | Read | RepositoryLink\* | `aws:ResourceTag/${TagKey}`, `codestar-connections:PassedToService` |
| `codestar-connections:RegisterAppCode` | Grants permission to associate a third party server, such as a GitHub Enterprise Server instance, with a Host | Read | not listed | `codestar-connections:HostArn` |
| `codestar-connections:StartAppRegistrationHandshake` | Grants permission to associate a third party server, such as a GitHub Enterprise Server instance, with a Host | Read | not listed | `codestar-connections:HostArn` |
| `codestar-connections:StartOAuthHandshake` | Grants permission to associate a third party, such as a Bitbucket App installation, with a Connection | Read | not listed | `codestar-connections:ProviderType` |
| `codestar-connections:UseConnection` | Grants permission to use a Connection resource to call provider actions | Read | Connection\* | `aws:ResourceTag/${TagKey}`, `codestar-connections:BranchName`, `codestar-connections:FullRepositoryId`, `codestar-connections:OwnerId`, `codestar-connections:ProviderAction`, `codestar-connections:ProviderPermissionsRequired`, `codestar-connections:RepositoryName` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `Connection` | `arn:${Partition}:codestar-connections:${Region}:${Account}:connection/${ConnectionId}` | `aws:ResourceTag/${TagKey}` |
| `Host` | `arn:${Partition}:codestar-connections:${Region}:${Account}:host/${HostId}` | `aws:ResourceTag/${TagKey}` |
| `RepositoryLink` | `arn:${Partition}:codestar-connections:${Region}:${Account}:repository-link/${RepositoryLinkId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |
| `codestar-connections:Branch` | Filters access by the branch name that is passed in the request | String |
| `codestar-connections:BranchName` | Filters access by the branch name that is passed in the request. Applies only to UseConnection requests for access to a specific repository branch | String |
| `codestar-connections:FullRepositoryId` | Filters access by the repository that is passed in the request. Applies only to UseConnection requests for access to a specific repository | String |
| `codestar-connections:HostArn` | Filters access by the host resource associated with the connection used in the request | ARN |
| `codestar-connections:InstallationId` | Filters access by the third-party ID (such as the Bitbucket App installation ID for CodeStar Connections) that is used to update a Connection. Allows you to restrict which third-party App installations can be used to make a Connection | String |
| `codestar-connections:OwnerId` | Filters access by the owner of the third-party repository. Applies only to UseConnection requests for access to repositories owned by a specific user | String |
| `codestar-connections:PassedToService` | Filters access by the service to which the principal is allowed to pass a Connection or RepositoryLink | String |
| `codestar-connections:ProviderAction` | Filters access by the provider action in a UseConnection request such as ListRepositories. See documentation for all valid values | String |
| `codestar-connections:ProviderPermissionsRequired` | Filters access by the write permissions of a provider action in a UseConnection request. Valid types include read\_only and read\_write | String |
| `codestar-connections:ProviderType` | Filters access by the type of third-party provider passed in the request | String |
| `codestar-connections:ProviderTypeFilter` | Filters access by the type of third-party provider used to filter results | String |
| `codestar-connections:RepositoryName` | Filters access by the repository name that is passed in the request. Applies only to UseConnection requests for access to repositories owned by a specific user | String |
| `codestar-connections:VpcId` | Filters access by the VpcId passed in the request | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateConnection` | not listed | `codestar-connections:CreateConnection`, `codestar-connections:TagResource`, `codeconnections:CreateConnection`, `codeconnections:TagResource` |
| `CreateHost` | not listed | `codestar-connections:CreateHost`, `codestar-connections:TagResource`, `codeconnections:CreateHost`, `codeconnections:TagResource` |
| `CreateRepositoryLink` | not listed | `codestar-connections:CreateRepositoryLink`, `codestar-connections:PassConnection`, `codestar-connections:TagResource`, `codestar-connections:UseConnection`, `codeconnections:CreateRepositoryLink`, `codeconnections:PassConnection`, `codeconnections:TagResource`, `codeconnections:UseConnection` |
| `CreateSyncConfiguration` | not listed | `codestar-connections:CreateSyncConfiguration`, `codestar-connections:PassRepository`, `codeconnections:CreateSyncConfiguration`, `codeconnections:PassRepository`, `iam:PassRole` |
| `DeleteConnection` | not listed | `codestar-connections:DeleteConnection`, `codeconnections:DeleteConnection` |
| `DeleteHost` | not listed | `codestar-connections:DeleteHost`, `codeconnections:DeleteHost` |
| `DeleteRepositoryLink` | not listed | `codestar-connections:DeleteRepositoryLink`, `codeconnections:DeleteRepositoryLink` |
| `DeleteSyncConfiguration` | not listed | `codestar-connections:DeleteSyncConfiguration`, `codeconnections:DeleteSyncConfiguration` |
| `GetConnection` | not listed | `codestar-connections:GetConnection`, `codeconnections:GetConnection` |
| `GetHost` | not listed | `codestar-connections:GetHost`, `codeconnections:GetHost` |
| `GetRepositoryLink` | not listed | `codestar-connections:GetRepositoryLink`, `codeconnections:GetRepositoryLink` |
| `GetRepositorySyncStatus` | not listed | `codestar-connections:GetRepositorySyncStatus`, `codeconnections:GetRepositorySyncStatus` |
| `GetResourceSyncStatus` | not listed | `codestar-connections:GetResourceSyncStatus`, `codeconnections:GetResourceSyncStatus` |
| `GetSyncBlockerSummary` | not listed | `codestar-connections:GetSyncBlockerSummary`, `codeconnections:GetSyncBlockerSummary` |
| `GetSyncConfiguration` | not listed | `codestar-connections:GetSyncConfiguration`, `codeconnections:GetSyncConfiguration` |
| `ListConnections` | not listed | `codestar-connections:ListConnections`, `codeconnections:ListConnections` |
| `ListHosts` | not listed | `codestar-connections:ListHosts`, `codeconnections:ListHosts` |
| `ListRepositoryLinks` | not listed | `codestar-connections:ListRepositoryLinks`, `codeconnections:ListRepositoryLinks` |
| `ListRepositorySyncDefinitions` | not listed | `codestar-connections:ListRepositorySyncDefinitions`, `codeconnections:ListRepositorySyncDefinitions` |
| `ListSyncConfigurations` | not listed | `codestar-connections:ListSyncConfigurations`, `codeconnections:ListSyncConfigurations` |
| `ListTagsForResource` | not listed | `codestar-connections:ListTagsForResource`, `codeconnections:ListTagsForResource` |
| `TagResource` | not listed | `codestar-connections:TagResource`, `codeconnections:TagResource` |
| `UntagResource` | not listed | `codestar-connections:UntagResource`, `codeconnections:UntagResource` |
| `UpdateHost` | not listed | `codestar-connections:UpdateHost`, `codeconnections:UpdateHost` |
| `UpdateRepositoryLink` | not listed | `codestar-connections:PassConnection`, `codestar-connections:UpdateRepositoryLink`, `codestar-connections:UseConnection`, `codeconnections:PassConnection`, `codeconnections:UpdateRepositoryLink`, `codeconnections:UseConnection` |
| `UpdateSyncBlocker` | not listed | `codestar-connections:UpdateSyncBlocker`, `codeconnections:UpdateSyncBlocker` |
| `UpdateSyncConfiguration` | not listed | `codestar-connections:PassRepository`, `codestar-connections:UpdateSyncConfiguration`, `codeconnections:PassRepository`, `codeconnections:UpdateSyncConfiguration`, `iam:PassRole` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codestar-connections.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/dtconsole/latest/userguide/security_iam_id-based-policy-examples-connections.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/dtconsole/latest/userguide/security_iam_id-based-policy-examples-connections.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
