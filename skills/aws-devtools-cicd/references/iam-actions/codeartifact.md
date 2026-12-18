---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codeartifact.html
---

# AWS CodeArtifact IAM actions, resources and condition keys (`codeartifact`)

## Signature / Usage

Use `codeartifact:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `codeartifact` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/codeartifact/latest/ug/security_iam_id-based-policy-examples.html (lines 215-224 of its Markdown twin https://docs.aws.amazon.com/codeartifact/latest/ug/security_iam_id-based-policy-examples.md, retrieved 2026-12-17, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 1 placeholder value in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
   "Version":"2012-10-17",
   "Statement": [
      {
         "Effect": "Allow",
         "Action": "codeartifact:ListDomains",
         "Resource": "arn:aws:codeartifact:us-east-2:111122223333:domain/my*"      
      }
   ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `codeartifact:AssociateExternalConnection` | Grants permission to add an external connection to a repository | Write | repository\* | `aws:ResourceTag/${TagKey}` |
| `codeartifact:AssociateWithDownstreamRepository` | Grants permission to associate an existing repository as an upstream repository to another repository | Write | repository\* | `aws:ResourceTag/${TagKey}` |
| `codeartifact:CopyPackageVersions` | Grants permission to copy package versions from one repository to another repository in the same domain | Write | package\*, repository\* | `aws:ResourceTag/${TagKey}` |
| `codeartifact:CreateDomain` | Grants permission to create a new domain | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `codeartifact:CreatePackageGroup` | Grants permission to create a package group | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `codeartifact:CreateRepository` | Grants permission to create a new repository | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `codeartifact:DeleteDomain` | Grants permission to delete a domain | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `codeartifact:DeleteDomainPermissionsPolicy` | Grants permission to delete the resource policy set on a domain | Permissions management, Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `codeartifact:DeletePackage` | Grants permission to delete a package | Write | package\* | not listed |
| `codeartifact:DeletePackageGroup` | Grants permission to delete a package group | Write | package-group\* | `aws:ResourceTag/${TagKey}` |
| `codeartifact:DeletePackageVersions` | Grants permission to delete package versions | Write | package\* | not listed |
| `codeartifact:DeleteRepository` | Grants permission to delete a repository | Write | repository\* | `aws:ResourceTag/${TagKey}` |
| `codeartifact:DeleteRepositoryPermissionsPolicy` | Grants permission to delete the resource policy set on a repository | Permissions management, Write | repository\* | `aws:ResourceTag/${TagKey}` |
| `codeartifact:DescribeDomain` | Grants permission to return information about a domain | Read | domain\* | `aws:ResourceTag/${TagKey}` |
| `codeartifact:DescribePackage` | Grants permission to retrieve information about a package | Read | package\* | not listed |
| `codeartifact:DescribePackageGroup` | Grants permission to return detailed information about a package group | Read | package-group\* | `aws:ResourceTag/${TagKey}` |
| `codeartifact:DescribePackageVersion` | Grants permission to return information about a package version | Read | package\* | not listed |
| `codeartifact:DescribeRepository` | Grants permission to return detailed information about a repository | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `codeartifact:DisassociateExternalConnection` | Grants permission to disassociate an external connection from a repository | Write | repository\* | `aws:ResourceTag/${TagKey}` |
| `codeartifact:DisposePackageVersions` | Grants permission to set the status of package versions to Disposed and delete their assets | Write | package\* | not listed |
| `codeartifact:GetAssociatedPackageGroup` | Grants permission to return a package's associated package group | Read | package-group\* | `aws:ResourceTag/${TagKey}` |
| `codeartifact:GetAuthorizationToken` | Grants permission to generate a temporary authentication token for accessing repositories in a domain | Read | domain\* | `aws:ResourceTag/${TagKey}` |
| `codeartifact:GetDomainPermissionsPolicy` | Grants permission to return a domain's resource policy | Read | domain\* | `aws:ResourceTag/${TagKey}` |
| `codeartifact:GetPackageVersionAsset` | Grants permission to return an asset (or file) that is part of a package version | Read | package\* | not listed |
| `codeartifact:GetPackageVersionReadme` | Grants permission to return a package version's readme file | Read | package\* | not listed |
| `codeartifact:GetRepositoryEndpoint` | Grants permission to return an endpoint for a repository | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `codeartifact:GetRepositoryPermissionsPolicy` | Grants permission to return a repository's resource policy | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `codeartifact:ListAllowedRepositoriesForGroup` | Grants permission to list the allowed repositories for a package group | List | package-group\* | `aws:ResourceTag/${TagKey}` |
| `codeartifact:ListAssociatedPackages` | Grants permission to list the packages associated to a package group | List | package-group\* | `aws:ResourceTag/${TagKey}` |
| `codeartifact:ListDomains` | Grants permission to list the domains in the current user's AWS account | List | not listed | not listed |
| `codeartifact:ListPackageGroups` | Grants permission to list the package groups in a domain | List | domain\* | `aws:ResourceTag/${TagKey}` |
| `codeartifact:ListPackageVersionAssets` | Grants permission to list a package version's assets | List | package\* | not listed |
| `codeartifact:ListPackageVersionDependencies` | Grants permission to list the direct dependencies of a package version | List | package\* | not listed |
| `codeartifact:ListPackageVersions` | Grants permission to list a package's versions | List | package\* | not listed |
| `codeartifact:ListPackages` | Grants permission to list the packages in a repository | List | repository\* | `aws:ResourceTag/${TagKey}` |
| `codeartifact:ListRepositories` | Grants permission to list the repositories administered by the calling account | List | not listed | not listed |
| `codeartifact:ListRepositoriesInDomain` | Grants permission to list the repositories in a domain | List | domain\* | `aws:ResourceTag/${TagKey}` |
| `codeartifact:ListSubPackageGroups` | Grants permission to list the sub package groups for a parent package group | List | package-group\* | `aws:ResourceTag/${TagKey}` |
| `codeartifact:ListTagsForResource` | Grants permission to list tags for a CodeArtifact resource | List | domain, package-group, repository | `aws:ResourceTag/${TagKey}` |
| `codeartifact:PublishPackageVersion` | Grants permission to publish assets and metadata to a repository endpoint | Write | package\* | not listed |
| `codeartifact:PutDomainPermissionsPolicy` | Grants permission to attach a resource policy to a domain | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `codeartifact:PutPackageMetadata` | Grants permission to add, modify or remove package metadata using a repository endpoint | Write | package\* | not listed |
| `codeartifact:PutPackageOriginConfiguration` | Grants permission to set origin configuration for a package | Write | package\* | not listed |
| `codeartifact:PutRepositoryPermissionsPolicy` | Grants permission to attach a resource policy to a repository | Write | repository\* | `aws:ResourceTag/${TagKey}` |
| `codeartifact:ReadFromRepository` | Grants permission to return package assets and metadata from a repository endpoint | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `codeartifact:TagResource` | Grants permission to tag a CodeArtifact resource | Tagging, Write | domain, package-group, repository | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `codeartifact:UntagResource` | Grants permission to remove a tag from a CodeArtifact resource | Tagging, Write | domain, package-group, repository | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `codeartifact:UpdatePackageGroup` | Grants permission to modify the properties of a package group | Write | package-group\* | `aws:ResourceTag/${TagKey}` |
| `codeartifact:UpdatePackageGroupOriginConfiguration` | Grants permission to modify the package origin configuration of a package group | Write | package-group\* | `aws:ResourceTag/${TagKey}` |
| `codeartifact:UpdatePackageVersionsStatus` | Grants permission to modify the status of one or more versions of a package | Write | package\* | not listed |
| `codeartifact:UpdateRepository` | Grants permission to modify the properties of a repository | Write | repository\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `domain` | `arn:${Partition}:codeartifact:${Region}:${Account}:domain/${DomainName}` | `aws:ResourceTag/${TagKey}` |
| `package` | `arn:${Partition}:codeartifact:${Region}:${Account}:package/${DomainName}/${RepositoryName}/${PackageFormat}/${PackageNamespace}/${PackageName}` | not listed |
| `package-group` | `arn:${Partition}:codeartifact:${Region}:${Account}:package-group/${DomainName}${EncodedPackageGroupPattern}` | `aws:ResourceTag/${TagKey}` |
| `repository` | `arn:${Partition}:codeartifact:${Region}:${Account}:repository/${DomainName}/${RepositoryName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codeartifact.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/codeartifact/latest/ug/security_iam_id-based-policy-examples.html (retrieved 2026-12-17 as the Markdown twin https://docs.aws.amazon.com/codeartifact/latest/ug/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 215-224 the Markdown twin wraps 1 placeholder value of the policy example in double curly braces (for example `{{111122223333}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 0 entries for this prefix (the rows of "API operations and the actions they authorize"). For 46 further operations of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.

## Related

- [README](README.md)
