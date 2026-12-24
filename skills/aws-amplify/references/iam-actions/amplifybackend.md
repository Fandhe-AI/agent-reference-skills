---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_amplifybackend.html
---

# AWS Amplify Admin IAM actions, resources and condition keys (`amplifybackend`)

## Signature / Usage

Use `amplifybackend:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `amplifybackend` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `amplifybackend:CloneBackend` | Grants permission to clone an existing Amplify Admin backend environment into a new Amplify Admin backend enviroment | Write | backend\* | not listed |
| `amplifybackend:CreateBackend` | Grants permission to create a new Amplify Admin backend environment by Amplify appId | Write | created-backend\* | not listed |
| `amplifybackend:CreateBackendAPI` | Grants permission to create an API for an existing Amplify Admin backend environment by appId and backendEnvironmentName | Write | api\*, backend\*, environment\* | not listed |
| `amplifybackend:CreateBackendAuth` | Grants permission to create an auth resource for an existing Amplify Admin backend environment by appId and backendEnvironmentName | Write | auth\*, backend\*, environment\* | not listed |
| `amplifybackend:CreateBackendConfig` | Grants permission to create a new Amplify Admin backend config by Amplify appId | Write | config\* | not listed |
| `amplifybackend:CreateBackendStorage` | Grants permission to create a backend storage resource | Write | backend\*, environment\*, storage\* | not listed |
| `amplifybackend:CreateToken` | Grants permission to create an Amplify Admin challenge token by appId | Write | backend\*, token\* | not listed |
| `amplifybackend:DeleteBackend` | Grants permission to delete an existing Amplify Admin backend environment by appId and backendEnvironmentName | Write | backend\*, environment\* | not listed |
| `amplifybackend:DeleteBackendAPI` | Grants permission to delete an API of an existing Amplify Admin backend environment by appId and backendEnvironmentName | Write | api\*, backend\*, environment\* | not listed |
| `amplifybackend:DeleteBackendAuth` | Grants permission to delete an auth resource of an existing Amplify Admin backend environment by appId and backendEnvironmentName | Write | auth\*, backend\*, environment\* | not listed |
| `amplifybackend:DeleteBackendStorage` | Grants permission to delete a backend storage resource | Write | backend\*, environment\*, storage\* | not listed |
| `amplifybackend:DeleteToken` | Grants permission to delete an Amplify Admin challenge token by appId | Write | backend\*, token\* | not listed |
| `amplifybackend:GenerateBackendAPIModels` | Grants permission to generate models for an API of an existing Amplify Admin backend environment by appId and backendEnvironmentName | Write | api\*, backend\*, environment\* | not listed |
| `amplifybackend:GetBackend` | Grants permission to retrieve an existing Amplify Admin backend environment by appId and backendEnvironmentName | Read | backend\*, environment\* | not listed |
| `amplifybackend:GetBackendAPI` | Grants permission to retrieve an API of an existing Amplify Admin backend environment by appId and backendEnvironmentName | Read | api\*, backend\*, environment\* | not listed |
| `amplifybackend:GetBackendAPIModels` | Grants permission to retrieve models for an API of an existing Amplify Admin backend environment by appId and backendEnvironmentName | Read | api\*, backend\*, environment\* | not listed |
| `amplifybackend:GetBackendAuth` | Grants permission to retrieve an auth resource of an existing Amplify Admin backend environment by appId and backendEnvironmentName | Read | auth\*, backend\*, environment\* | not listed |
| `amplifybackend:GetBackendJob` | Grants permission to retrieve a job of an existing Amplify Admin backend environment by appId and backendEnvironmentName | Read | backend\*, job\* | not listed |
| `amplifybackend:GetBackendStorage` | Grants permission to retrieve an existing backend storage resource | Read | backend\*, environment\* | not listed |
| `amplifybackend:GetToken` | Grants permission to retrieve an Amplify Admin challenge token by appId | Read | backend\*, token\* | not listed |
| `amplifybackend:ImportBackendAuth` | Grants permission to import an existing auth resource of an Amplify Admin backend environment by appId and backendEnvironmentName | Write | auth\*, backend\*, environment\* | not listed |
| `amplifybackend:ImportBackendStorage` | Grants permission to import an existing backend storage resource | Write | backend\*, environment\*, storage\* | not listed |
| `amplifybackend:ListBackendJobs` | Grants permission to retrieve the jobs of an existing Amplify Admin backend environment by appId and backendEnvironmentName | List | backend\*, job\* | not listed |
| `amplifybackend:ListS3Buckets` | Grants permission to retrieve s3 buckets | List | not listed | not listed |
| `amplifybackend:RemoveAllBackends` | Grants permission to delete all existing Amplify Admin backend environments by appId | Write | backend\*, environment\* | not listed |
| `amplifybackend:RemoveBackendConfig` | Grants permission to delete an Amplify Admin backend config by Amplify appId | Write | config\* | not listed |
| `amplifybackend:UpdateBackendAPI` | Grants permission to update an API of an existing Amplify Admin backend environment by appId and backendEnvironmentName | Write | api\*, backend\*, environment\* | not listed |
| `amplifybackend:UpdateBackendAuth` | Grants permission to update an auth resource of an existing Amplify Admin backend environment by appId and backendEnvironmentName | Write | auth\*, backend\*, environment\* | not listed |
| `amplifybackend:UpdateBackendConfig` | Grants permission to update an Amplify Admin backend config by Amplify appId | Write | config\* | not listed |
| `amplifybackend:UpdateBackendJob` | Grants permission to update a job of an existing Amplify Admin backend environment by appId and backendEnvironmentName | Write | backend\*, job\* | not listed |
| `amplifybackend:UpdateBackendStorage` | Grants permission to update a backend storage resource | Write | backend\*, environment\*, storage\* | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `api` | `arn:${Partition}:amplifybackend:${Region}:${Account}:/backend/${AppId}/api/*` | not listed |
| `auth` | `arn:${Partition}:amplifybackend:${Region}:${Account}:/backend/${AppId}/auth/*` | not listed |
| `backend` | `arn:${Partition}:amplifybackend:${Region}:${Account}:/backend/${AppId}/*` | not listed |
| `config` | `arn:${Partition}:amplifybackend:${Region}:${Account}:/backend/${AppId}/config/*` | not listed |
| `created-backend` | `arn:${Partition}:amplifybackend:${Region}:${Account}:/backend/*` | not listed |
| `environment` | `arn:${Partition}:amplifybackend:${Region}:${Account}:/backend/${AppId}/environments/*` | not listed |
| `job` | `arn:${Partition}:amplifybackend:${Region}:${Account}:/backend/${AppId}/job/*` | not listed |
| `storage` | `arn:${Partition}:amplifybackend:${Region}:${Account}:/backend/${AppId}/storage/*` | not listed |
| `token` | `arn:${Partition}:amplifybackend:${Region}:${Account}:/backend/${AppId}/challenge/*` | not listed |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CloneBackend` | not listed | `amplifybackend:CloneBackend` |
| `CreateBackend` | not listed | `amplifybackend:CreateBackend` |
| `CreateBackendAPI` | not listed | `amplifybackend:CreateBackendAPI` |
| `CreateBackendAuth` | not listed | `amplifybackend:CreateBackendAuth` |
| `CreateBackendConfig` | not listed | `amplifybackend:CreateBackendConfig` |
| `CreateBackendStorage` | not listed | `amplifybackend:CreateBackendStorage` |
| `CreateToken` | not listed | `amplifybackend:CreateToken` |
| `DeleteBackend` | not listed | `amplifybackend:DeleteBackend` |
| `DeleteBackendAPI` | not listed | `amplifybackend:DeleteBackendAPI` |
| `DeleteBackendAuth` | not listed | `amplifybackend:DeleteBackendAuth` |
| `DeleteBackendStorage` | not listed | `amplifybackend:DeleteBackendStorage` |
| `DeleteToken` | not listed | `amplifybackend:DeleteToken` |
| `GenerateBackendAPIModels` | not listed | `amplifybackend:GenerateBackendAPIModels` |
| `GetBackend` | not listed | `amplifybackend:GetBackend` |
| `GetBackendAPI` | not listed | `amplifybackend:GetBackendAPI` |
| `GetBackendAPIModels` | not listed | `amplifybackend:GetBackendAPIModels` |
| `GetBackendAuth` | not listed | `amplifybackend:GetBackendAuth` |
| `GetBackendJob` | not listed | `amplifybackend:GetBackendJob` |
| `GetBackendStorage` | not listed | `amplifybackend:GetBackendStorage` |
| `GetToken` | not listed | `amplifybackend:GetToken` |
| `ImportBackendAuth` | not listed | `amplifybackend:ImportBackendAuth` |
| `ImportBackendStorage` | not listed | `amplifybackend:ImportBackendStorage` |
| `ListBackendJobs` | not listed | `amplifybackend:ListBackendJobs` |
| `ListS3Buckets` | not listed | `amplifybackend:ListS3Buckets` |
| `RemoveAllBackends` | not listed | `amplifybackend:RemoveAllBackends` |
| `RemoveBackendConfig` | not listed | `amplifybackend:RemoveBackendConfig` |
| `UpdateBackendAPI` | not listed | `amplifybackend:UpdateBackendAPI` |
| `UpdateBackendAuth` | not listed | `amplifybackend:UpdateBackendAuth` |
| `UpdateBackendConfig` | not listed | `amplifybackend:UpdateBackendConfig` |
| `UpdateBackendJob` | not listed | `amplifybackend:UpdateBackendJob` |
| `UpdateBackendStorage` | not listed | `amplifybackend:UpdateBackendStorage` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_amplifybackend.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: no page of the AWS Amplify User Guide, the AWS Amplify Hosting User Guide and the AWS Amplify Admin UI API Reference (all pages searched, retrieved 2026-12-24), and none of the 655 searched pages of the IAM User Guide (retrieved 2026-12-01), contains a JSON policy example whose `Action` or `NotAction` names `amplifybackend:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
