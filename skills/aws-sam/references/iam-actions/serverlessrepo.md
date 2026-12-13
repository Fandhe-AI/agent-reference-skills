---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_serverlessrepo.html
---

# AWS Serverless Application Repository IAM actions, resources and condition keys (`serverlessrepo`)

## Signature / Usage

Use `serverlessrepo:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `serverlessrepo` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `serverlessrepo:CreateApplication` | Grants permission to create an application, optionally including an AWS SAM file to create the first application version in the same call | Write | not listed | not listed |
| `serverlessrepo:CreateApplicationVersion` | Grants permission to create an application version | Write | applications\* | not listed |
| `serverlessrepo:CreateCloudFormationChangeSet` | Grants permission to create an AWS CloudFormation ChangeSet for the given application | Write | applications\* | `serverlessrepo:applicationType` |
| `serverlessrepo:CreateCloudFormationTemplate` | Grants permission to create an AWS CloudFormation template | Write | applications\* | `serverlessrepo:applicationType` |
| `serverlessrepo:DeleteApplication` | Grants permission to delete the specified application | Write | applications\* | not listed |
| `serverlessrepo:GetApplication` | Grants permission to get the specified application | Read | applications\* | `serverlessrepo:applicationType` |
| `serverlessrepo:GetApplicationPolicy` | Grants permission to get the policy for the specified application | Read | applications\* | not listed |
| `serverlessrepo:GetCloudFormationTemplate` | Grants permission to get the specified AWS CloudFormation template | Read | applications\* | not listed |
| `serverlessrepo:ListApplicationDependencies` | Grants permission to retrieve the list of applications nested in the containing application | List | applications\* | `serverlessrepo:applicationType` |
| `serverlessrepo:ListApplicationVersions` | Grants permission to list versions for the specified application owned by the requester | List | applications\* | `serverlessrepo:applicationType` |
| `serverlessrepo:ListApplications` | Grants permission to list applications owned by the requester | List | not listed | not listed |
| `serverlessrepo:PutApplicationPolicy` | Grants permission to put the policy for the specified application | Write | applications\* | not listed |
| `serverlessrepo:SearchApplications` | Grants permission to get all applications authorized for this user | Read | not listed | `serverlessrepo:applicationType` |
| `serverlessrepo:UnshareApplication` | Grants permission to unshare the specified application | Write | applications\* | not listed |
| `serverlessrepo:UpdateApplication` | Grants permission to update meta-data of the application | Write | applications\* | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `applications` | `arn:${Partition}:serverlessrepo:${Region}:${Account}:applications/${ResourceId}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `serverlessrepo:applicationType` | Filters access by application type | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateApplication` | not listed | `serverlessrepo:CreateApplication` |
| `CreateApplicationVersion` | not listed | `serverlessrepo:CreateApplicationVersion` |
| `CreateCloudFormationChangeSet` | not listed | `serverlessrepo:CreateCloudFormationChangeSet` |
| `CreateCloudFormationTemplate` | not listed | `serverlessrepo:CreateCloudFormationTemplate` |
| `DeleteApplication` | not listed | `serverlessrepo:DeleteApplication` |
| `GetApplication` | not listed | `serverlessrepo:GetApplication` |
| `GetApplicationPolicy` | not listed | `serverlessrepo:GetApplicationPolicy` |
| `GetCloudFormationTemplate` | not listed | `serverlessrepo:GetCloudFormationTemplate` |
| `ListApplicationDependencies` | not listed | `serverlessrepo:ListApplicationDependencies` |
| `ListApplicationVersions` | not listed | `serverlessrepo:ListApplicationVersions` |
| `ListApplications` | not listed | `serverlessrepo:ListApplications` |
| `PutApplicationPolicy` | not listed | `serverlessrepo:PutApplicationPolicy` |
| `UnshareApplication` | not listed | `serverlessrepo:UnshareApplication` |
| `UpdateApplication` | not listed | `serverlessrepo:UpdateApplication` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_serverlessrepo.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: none of the searched AWS documentation pages (1 page(s) of the service's own guide and 655 pages of the IAM User Guide, Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `serverlessrepo:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
