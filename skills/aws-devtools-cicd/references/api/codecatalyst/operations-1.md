---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codecatalyst/service/2022-09-28/codecatalyst-2022-09-28.json
---

# Amazon CodeCatalyst operations (codecatalyst)

## Signature / Usage

Operations of `codecatalyst` (sdkId `CodeCatalyst`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateAccessToken`, built from the `smithy.api#http` trait; no values or body.

```http
PUT /v1/accessTokens HTTP/1.1
```

## Options / Props

### `CreateAccessToken`

- Creates a personal access token (PAT) for the current user. A personal access token (PAT) is similar to a password. It is associated with your user identity for use across all spaces and projects in Amazon CodeCatalyst. You use PATs to access CodeCatalyst from resources that include integrated development environments (IDEs) and Git-based source repositories. PATs represent you in Amazon CodeCatalyst and you can manage them in your user settings.For more information, see [Managing personal access tokens in Amazon CodeCatalyst](https://docs.aws.amazon.com/codecatalyst/latest/userguide/ipa-tokens-keys.html).
- HTTP: `PUT /v1/accessTokens` (success 201)
- CLI: `aws codecatalyst create-access-token`
- boto3: `create_access_token` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference

Request (`CreateAccessTokenRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..100 | The friendly name of the personal access token. |
| `expiresTime` | timestamp | body | no |  | The date and time the personal access token expires, in coordinated universal time (UTC) timestamp format as specified in [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339#section-5.6). |

Response (`CreateAccessTokenResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `secret` | string | body | length 1..4000; sensitive | The secret value of the personal access token. |
| `name` | string | body | length 1..100 | The friendly name of the personal access token. |
| `expiresTime` | timestamp | body |  | The date and time the personal access token expires, in coordinated universal time (UTC) timestamp format as specified in [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339#section-5.6). If not specified, the default is one year from creation. |
| `accessTokenId` | string | body | length 1..36 | The system-generated unique ID of the access token. |

### `CreateDevEnvironment`

- Creates a Dev Environment in Amazon CodeCatalyst, a cloud-based development environment that you can use to quickly work on the code stored in the source repositories of your project.<br>Note:<br>When created in the Amazon CodeCatalyst console, by default a Dev Environment is configured to have a 2 core processor, 4GB of RAM, and 16GB of persistent storage. None of these defaults apply to a Dev Environment created programmatically.
- HTTP: `PUT /v1/spaces/{spaceName}/projects/{projectName}/devEnvironments` (success 201)
- CLI: `aws codecatalyst create-dev-environment`
- boto3: `create_dev_environment` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`CreateDevEnvironmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `spaceName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `projectName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `repositories` | list<[RepositoryInput](shapes-1.md#repositoryinput)> | body | no |  | The source repository that contains the branch to clone into the Dev Environment. |
| `clientToken` | string | body | no | length 1..1024 | A user-specified idempotency token. Idempotency ensures that an API request completes only once. With an idempotent request, if the original request completes successfully, the subsequent retries return the result from the original successful request and have no additional effect. |
| `alias` | string | body | no | length 1..128; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The user-defined alias for a Dev Environment. |
| `ides` | list<[IdeConfiguration](shapes-1.md#ideconfiguration)> | body | no | length 0..1 | Information about the integrated development environment (IDE) configured for a Dev Environment.<br>Note:<br>An IDE is required to create a Dev Environment. For Dev Environment creation, this field contains configuration information and must be provided. |
| `instanceType` | string | body | yes |  | The Amazon EC2 instace type to use for the Dev Environment. |
| `inactivityTimeoutMinutes` | integer | body | no | range 0..1200; model default `0` | The amount of time the Dev Environment will run without any activity detected before stopping, in minutes. Only whole integers are allowed. Dev Environments consume compute minutes when running. |
| `persistentStorage` | [PersistentStorageConfiguration](shapes-1.md#persistentstorageconfiguration) | body | yes |  | Information about the amount of storage allocated to the Dev Environment.<br>Note:<br>By default, a Dev Environment is configured to have 16GB of persistent storage when created from the Amazon CodeCatalyst console, but there is no default when programmatically creating a Dev Environment. Valid values for persistent storage are based on memory sizes in 16GB increments. Valid values are 16, 32, and 64. |
| `vpcConnectionName` | string | body | no | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the connection that will be used to connect to Amazon VPC, if any. |

Response (`CreateDevEnvironmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `spaceName` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `projectName` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `id` | string | body | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The system-generated unique ID of the Dev Environment. |
| `vpcConnectionName` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the connection used to connect to Amazon VPC used when the Dev Environment was created, if any. |

### `CreateProject`

- Creates a project in a specified space.
- HTTP: `PUT /v1/spaces/{spaceName}/projects` (success 201)
- CLI: `aws codecatalyst create-project`
- boto3: `create_project` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`CreateProjectRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `spaceName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `displayName` | string | body | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\. ][a-zA-Z0-9]+)*$` | The friendly name of the project that will be displayed to users. |
| `description` | string | body | no | length 0..200; pattern `^[a-zA-Z0-9]+(?:[-_a-zA-Z0-9.,;:/\+=?&$% \n\t\r])*$` | The description of the project. This description will be displayed to all users of the project. We recommend providing a brief description of the project and its intended purpose. |

Response (`CreateProjectResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `spaceName` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `name` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `displayName` | string | body |  | The friendly name of the project. |
| `description` | string | body |  | The description of the project. |

### `CreateSourceRepository`

- Creates an empty Git-based source repository in a specified project. The repository is created with an initial empty commit with a default branch named `main`.
- HTTP: `PUT /v1/spaces/{spaceName}/projects/{projectName}/sourceRepositories/{name}` (success 201)
- CLI: `aws codecatalyst create-source-repository`
- boto3: `create_source_repository` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`CreateSourceRepositoryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `spaceName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `projectName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `name` | string | uri | yes | length 1..100; pattern `^(?!.*[.]git$)[\w\-.]*$` | The name of the source repository. For more information about name requirements, see [Quotas for source repositories](https://docs.aws.amazon.com/codecatalyst/latest/userguide/source-quotas.html). |
| `description` | string | body | no | length 1..255 | The description of the source repository. |

Response (`CreateSourceRepositoryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `spaceName` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `projectName` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `name` | string | body | length 1..100; pattern `^(?!.*[.]git$)[\w\-.]*$` | The name of the source repository. |
| `description` | string | body | length 1..255 | The description of the source repository. |

### `CreateSourceRepositoryBranch`

- Creates a branch in a specified source repository in Amazon CodeCatalyst.<br>Note:<br>This API only creates a branch in a source repository hosted in Amazon CodeCatalyst. You cannot use this API to create a branch in a linked repository.
- HTTP: `PUT /v1/spaces/{spaceName}/projects/{projectName}/sourceRepositories/{sourceRepositoryName}/branches/{name}` (success 201)
- CLI: `aws codecatalyst create-source-repository-branch`
- boto3: `create_source_repository_branch` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`CreateSourceRepositoryBranchRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `spaceName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `projectName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `sourceRepositoryName` | string | uri | yes | length 1..100; pattern `^(?!.*[.]git$)[\w\-.]*$` | The name of the repository where you want to create a branch. |
| `name` | string | uri | yes | length 1..100 | The name for the branch you're creating. |
| `headCommitId` | string | body | no |  | The commit ID in an existing branch from which you want to create the new branch. |

Response (`CreateSourceRepositoryBranchResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ref` | string | body | length 1..255 | The Git reference name of the branch. |
| `name` | string | body | length 1..100 | The name of the newly created branch. |
| `lastUpdatedTime` | timestamp | body |  | The time the branch was last updated, in coordinated universal time (UTC) timestamp format as specified in [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339#section-5.6). |
| `headCommitId` | string | body |  | The commit ID of the tip of the newly created branch. |

### `DeleteAccessToken`

- Deletes a specified personal access token (PAT). A personal access token can only be deleted by the user who created it.
- HTTP: `DELETE /v1/accessTokens/{id}` (success 200)
- CLI: `aws codecatalyst delete-access-token`
- boto3: `delete_access_token` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`DeleteAccessTokenRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes | length 1..36 | The ID of the personal access token to delete. You can find the IDs of all PATs associated with your Amazon Web Services Builder ID in a space by calling ListAccessTokens. |

Response (`DeleteAccessTokenResponse`):

(no members)

### `DeleteDevEnvironment`

- Deletes a Dev Environment.
- HTTP: `DELETE /v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{id}` (success 200)
- CLI: `aws codecatalyst delete-dev-environment`
- boto3: `delete_dev_environment` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`DeleteDevEnvironmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `spaceName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `projectName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `id` | string | uri | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The system-generated unique ID of the Dev Environment you want to delete. To retrieve a list of Dev Environment IDs, use ListDevEnvironments. |

Response (`DeleteDevEnvironmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `spaceName` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `projectName` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `id` | string | body | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The system-generated unique ID of the deleted Dev Environment. |

### `DeleteProject`

- Deletes a project in a space.
- HTTP: `DELETE /v1/spaces/{spaceName}/projects/{name}` (success 200)
- CLI: `aws codecatalyst delete-project`
- boto3: `delete_project` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`DeleteProjectRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `spaceName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `name` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. To retrieve a list of project names, use ListProjects. |

Response (`DeleteProjectResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `spaceName` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `name` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `displayName` | string | body |  | The friendly name displayed to users of the project in Amazon CodeCatalyst. |

### `DeleteSourceRepository`

- Deletes a source repository in Amazon CodeCatalyst. You cannot use this API to delete a linked repository. It can only be used to delete a Amazon CodeCatalyst source repository.
- HTTP: `DELETE /v1/spaces/{spaceName}/projects/{projectName}/sourceRepositories/{name}` (success 200)
- CLI: `aws codecatalyst delete-source-repository`
- boto3: `delete_source_repository` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`DeleteSourceRepositoryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `spaceName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `projectName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `name` | string | uri | yes | length 1..100; pattern `^(?!.*[.]git$)[\w\-.]*$` | The name of the source repository. |

Response (`DeleteSourceRepositoryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `spaceName` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `projectName` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `name` | string | body | length 1..100; pattern `^(?!.*[.]git$)[\w\-.]*$` | The name of the repository. |

### `DeleteSpace`

- Deletes a space.<br>Important:<br>Deleting a space cannot be undone. Additionally, since space names must be unique across Amazon CodeCatalyst, you cannot reuse names of deleted spaces.
- HTTP: `DELETE /v1/spaces/{name}` (success 200)
- CLI: `aws codecatalyst delete-space`
- boto3: `delete_space` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`DeleteSpaceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. To retrieve a list of space names, use ListSpaces. |

Response (`DeleteSpaceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `displayName` | string | body |  | The friendly name of the space displayed to users of the space in Amazon CodeCatalyst. |

### `GetDevEnvironment`

- Returns information about a Dev Environment for a source repository in a project. Dev Environments are specific to the user who creates them.
- HTTP: `GET /v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{id}` (success 200)
- CLI: `aws codecatalyst get-dev-environment`
- boto3: `get_dev_environment` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`GetDevEnvironmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `spaceName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `projectName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `id` | string | uri | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The system-generated unique ID of the Dev Environment for which you want to view information. To retrieve a list of Dev Environment IDs, use ListDevEnvironments. |

Response (`GetDevEnvironmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `spaceName` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `projectName` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `id` | string | body | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The system-generated unique ID of the Dev Environment. |
| `lastUpdatedTime` | timestamp | body |  | The time when the Dev Environment was last updated, in coordinated universal time (UTC) timestamp format as specified in [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339#section-5.6). |
| `creatorId` | string | body | length ..1024 | The system-generated unique ID of the user who created the Dev Environment. |
| `status` | string | body |  | The current status of the Dev Environment. |
| `statusReason` | string | body | length ..1024 | The reason for the status. |
| `repositories` | list<[DevEnvironmentRepositorySummary](shapes-1.md#devenvironmentrepositorysummary)> | body |  | The source repository that contains the branch cloned into the Dev Environment. |
| `alias` | string | body | length ..128 | The user-specified alias for the Dev Environment. |
| `ides` | list<[Ide](shapes-1.md#ide)> | body | length 0..1 | Information about the integrated development environment (IDE) configured for the Dev Environment. |
| `instanceType` | string | body |  | The Amazon EC2 instace type to use for the Dev Environment. |
| `inactivityTimeoutMinutes` | integer | body | range 0..1200; model default `0` | The amount of time the Dev Environment will run without any activity detected before stopping, in minutes. |
| `persistentStorage` | [PersistentStorage](shapes-1.md#persistentstorage) | body |  | Information about the amount of storage allocated to the Dev Environment. By default, a Dev Environment is configured to have 16GB of persistent storage. |
| `vpcConnectionName` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the connection used to connect to Amazon VPC used when the Dev Environment was created, if any. |

### `GetProject`

- Returns information about a project.
- HTTP: `GET /v1/spaces/{spaceName}/projects/{name}` (success 200)
- CLI: `aws codecatalyst get-project`
- boto3: `get_project` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`GetProjectRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `spaceName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `name` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |

Response (`GetProjectResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `spaceName` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `name` | string | body |  | The name of the project in the space. |
| `displayName` | string | body |  | The friendly name of the project displayed to users in Amazon CodeCatalyst. |
| `description` | string | body |  | The description of the project. |

### `GetSourceRepository`

- Returns information about a source repository.
- HTTP: `GET /v1/spaces/{spaceName}/projects/{projectName}/sourceRepositories/{name}` (success 200)
- CLI: `aws codecatalyst get-source-repository`
- boto3: `get_source_repository` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`GetSourceRepositoryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `spaceName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `projectName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `name` | string | uri | yes | length 1..100; pattern `^(?!.*[.]git$)[\w\-.]*$` | The name of the source repository. |

Response (`GetSourceRepositoryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `spaceName` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `projectName` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `name` | string | body | length 1..100; pattern `^(?!.*[.]git$)[\w\-.]*$` | The name of the source repository. |
| `description` | string | body | length 1..255 | The description of the source repository. |
| `lastUpdatedTime` | timestamp | body |  | The time the source repository was last updated, in coordinated universal time (UTC) timestamp format as specified in [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339#section-5.6). |
| `createdTime` | timestamp | body |  | The time the source repository was created, in coordinated universal time (UTC) timestamp format as specified in [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339#section-5.6). |

### `GetSourceRepositoryCloneUrls`

- Returns information about the URLs that can be used with a Git client to clone a source repository.
- HTTP: `GET /v1/spaces/{spaceName}/projects/{projectName}/sourceRepositories/{sourceRepositoryName}/cloneUrls` (success 200)
- CLI: `aws codecatalyst get-source-repository-clone-urls`
- boto3: `get_source_repository_clone_urls` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`GetSourceRepositoryCloneUrlsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `spaceName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `projectName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `sourceRepositoryName` | string | uri | yes | length 1..100; pattern `^(?!.*[.]git$)[\w\-.]*$` | The name of the source repository. |

Response (`GetSourceRepositoryCloneUrlsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `https` | string | body |  | The HTTPS URL to use when cloning the source repository. |

### `GetSpace`

- Returns information about an space.
- HTTP: `GET /v1/spaces/{name}` (success 200)
- CLI: `aws codecatalyst get-space`
- boto3: `get_space` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`GetSpaceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |

Response (`GetSpaceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `regionName` | string | body | length 3..16; pattern `^(us(?:-gov)?\|af\|ap\|ca\|cn\|eu\|sa)-(central\|(?:north\|south)?(?:east\|west)?)-(\d+)$` | The Amazon Web Services Region where the space exists. |
| `displayName` | string | body |  | The friendly name of the space displayed to users. |
| `description` | string | body |  | The description of the space. |

### `GetSubscription`

- Returns information about the Amazon Web Services account used for billing purposes and the billing plan for the space.
- HTTP: `GET /v1/spaces/{spaceName}/subscription` (success 200)
- CLI: `aws codecatalyst get-subscription`
- boto3: `get_subscription` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`GetSubscriptionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `spaceName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |

Response (`GetSubscriptionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `subscriptionType` | string | body |  | The type of the billing plan for the space. |
| `awsAccountName` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The display name of the Amazon Web Services account used for billing for the space. |
| `pendingSubscriptionType` | string | body |  | The type of the billing plan that the space will be changed to at the start of the next billing cycle. This applies only to changes that reduce the functionality available for the space. Billing plan changes that increase functionality are applied immediately. For more information, see [Pricing](https://codecatalyst.aws/explore/pricing). |
| `pendingSubscriptionStartTime` | timestamp | body |  | The day and time the pending change will be applied to the space, in coordinated universal time (UTC) timestamp format as specified in [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339#section-5.6). |

### `GetUserDetails`

- Returns information about a user.
- HTTP: `GET /userDetails` (success 200)
- CLI: `aws codecatalyst get-user-details`
- boto3: `get_user_details` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`GetUserDetailsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | query `id` | no | length 1..256 | The system-generated unique ID of the user. |
| `userName` | string | query `userName` | no | length 3..100; pattern `^[a-zA-Z0-9_.-]{3,100}$` | The name of the user as displayed in Amazon CodeCatalyst. |

Response (`GetUserDetailsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `userId` | string | body |  | The system-generated unique ID of the user. |
| `userName` | string | body |  | The name of the user as displayed in Amazon CodeCatalyst. |
| `displayName` | string | body |  | The friendly name displayed for the user in Amazon CodeCatalyst. |
| `primaryEmail` | [EmailAddress](shapes-1.md#emailaddress) | body |  | The email address provided by the user when they signed up. |
| `version` | string | body |  |  |

### `GetWorkflow`

- Returns information about a workflow.
- HTTP: `GET /v1/spaces/{spaceName}/projects/{projectName}/workflows/{id}` (success 200)
- CLI: `aws codecatalyst get-workflow`
- boto3: `get_workflow` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`GetWorkflowRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `spaceName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `id` | string | uri | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The ID of the workflow. To rerieve a list of workflow IDs, use ListWorkflows. |
| `projectName` | string | uri | yes | length 1..; length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |

Response (`GetWorkflowResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `spaceName` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `projectName` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `id` | string | body | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The ID of the workflow. |
| `name` | string | body |  | The name of the workflow. |
| `sourceRepositoryName` | string | body | length 1..100; pattern `^(?!.*[.]git$)[\w\-.]*$` | The name of the source repository where the workflow YAML is stored. |
| `sourceBranchName` | string | body | length 1..100 | The name of the branch that contains the workflow YAML. |
| `definition` | [WorkflowDefinition](shapes-1.md#workflowdefinition) | body |  | Information about the workflow definition file for the workflow. |
| `createdTime` | timestamp | body |  | The date and time the workflow was created, in coordinated universal time (UTC) timestamp format as specified in [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339#section-5.6) |
| `lastUpdatedTime` | timestamp | body |  | The date and time the workflow was last updated, in coordinated universal time (UTC) timestamp format as specified in [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339#section-5.6) |
| `runMode` | string | body |  | The behavior to use when multiple workflows occur at the same time. For more information, see [https://docs.aws.amazon.com/codecatalyst/latest/userguide/workflows-configure-runs.html](https://docs.aws.amazon.com/codecatalyst/latest/userguide/workflows-configure-runs.html) in the Amazon CodeCatalyst User Guide. |
| `status` | string | body |  | The status of the workflow. |

### `GetWorkflowRun`

- Returns information about a specified run of a workflow.
- HTTP: `GET /v1/spaces/{spaceName}/projects/{projectName}/workflowRuns/{id}` (success 200)
- CLI: `aws codecatalyst get-workflow-run`
- boto3: `get_workflow_run` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`GetWorkflowRunRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `spaceName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `id` | string | uri | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The ID of the workflow run. To retrieve a list of workflow run IDs, use ListWorkflowRuns. |
| `projectName` | string | uri | yes | length 1..; length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |

Response (`GetWorkflowRunResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `spaceName` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `projectName` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `id` | string | body | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The ID of the workflow run. |
| `workflowId` | string | body | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The ID of the workflow. |
| `status` | string | body |  | The status of the workflow run. |
| `statusReasons` | list<[WorkflowRunStatusReason](shapes-1.md#workflowrunstatusreason)> | body |  | Information about the reasons for the status of the workflow run. |
| `startTime` | timestamp | body |  | The date and time the workflow run began, in coordinated universal time (UTC) timestamp format as specified in [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339#section-5.6) |
| `endTime` | timestamp | body |  | The date and time the workflow run ended, in coordinated universal time (UTC) timestamp format as specified in [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339#section-5.6). |
| `lastUpdatedTime` | timestamp | body |  | The date and time the workflow run status was last updated, in coordinated universal time (UTC) timestamp format as specified in [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339#section-5.6) |

### `ListAccessTokens`

- Lists all personal access tokens (PATs) associated with the user who calls the API. You can only list PATs associated with your Amazon Web Services Builder ID.
- HTTP: `POST /v1/accessTokens` (success 200)
- CLI: `aws codecatalyst list-access-tokens`
- boto3: `list_access_tokens` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListAccessTokensRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no | range ..10 | The maximum number of results to show in a single call to this API. If the number of results is larger than the number you specified, the response will include a `NextToken` element, which you can use to obtain additional results. |
| `nextToken` | string | body | no | length 1..10000 | A token returned from a call to this API to indicate the next batch of results to return, if any. |

Response (`ListAccessTokensResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[AccessTokenSummary](shapes-1.md#accesstokensummary)> | body |  | A list of personal access tokens (PATs) associated with the calling user identity. |
| `nextToken` | string | body |  | A token returned from a call to this API to indicate the next batch of results to return, if any. |

### `ListDevEnvironmentSessions`

- Retrieves a list of active sessions for a Dev Environment in a project.
- HTTP: `POST /v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{devEnvironmentId}/sessions` (success 200)
- CLI: `aws codecatalyst list-dev-environment-sessions`
- boto3: `list_dev_environment_sessions` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListDevEnvironmentSessionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `spaceName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `projectName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `devEnvironmentId` | string | uri | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The system-generated unique ID of the Dev Environment. |
| `nextToken` | string | body | no | length 1..10000 | A token returned from a call to this API to indicate the next batch of results to return, if any. |
| `maxResults` | integer | body | no | range 1..200 | The maximum number of results to show in a single call to this API. If the number of results is larger than the number you specified, the response will include a `NextToken` element, which you can use to obtain additional results. |

Response (`ListDevEnvironmentSessionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[DevEnvironmentSessionSummary](shapes-1.md#devenvironmentsessionsummary)> | body |  | Information about each session retrieved in the list. |
| `nextToken` | string | body |  | A token returned from a call to this API to indicate the next batch of results to return, if any. |

### `ListDevEnvironments`

- Retrieves a list of Dev Environments in a project.
- HTTP: `POST /v1/spaces/{spaceName}/devEnvironments` (success 200)
- CLI: `aws codecatalyst list-dev-environments`
- boto3: `list_dev_environments` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListDevEnvironmentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `spaceName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `projectName` | string | body | no | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `filters` | list<[Filter](shapes-1.md#filter)> | body | no |  | Information about filters to apply to narrow the results returned in the list. |
| `nextToken` | string | body | no | length 1..10000 | A token returned from a call to this API to indicate the next batch of results to return, if any. |
| `maxResults` | integer | body | no | range 1..50 | The maximum number of results to show in a single call to this API. If the number of results is larger than the number you specified, the response will include a `NextToken` element, which you can use to obtain additional results. |

Response (`ListDevEnvironmentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[DevEnvironmentSummary](shapes-1.md#devenvironmentsummary)> | body |  | Information about the Dev Environments in a project. |
| `nextToken` | string | body |  | A token returned from a call to this API to indicate the next batch of results to return, if any. |

### `ListEventLogs`

- Retrieves a list of events that occurred during a specific time in a space. You can use these events to audit user and system activity in a space. For more information, see [Monitoring](https://docs.aws.amazon.com/codecatalyst/latest/userguide/ipa-monitoring.html) in the Amazon CodeCatalyst User Guide.<br>Note:<br>ListEventLogs guarantees events for the last 30 days in a given space. You can also view and retrieve a list of management events over the last 90 days for Amazon CodeCatalyst in the CloudTrail console by viewing Event history, or by creating a trail to create and maintain a record of events that extends past 90 days. For more information, see [Working with CloudTrail Event History](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/view-cloudtrail-events.html) and [Working with CloudTrail trails](https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-getting-started.html).
- HTTP: `POST /v1/spaces/{spaceName}/eventLogs` (success 200)
- CLI: `aws codecatalyst list-event-logs`
- boto3: `list_event_logs` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListEventLogsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `spaceName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `startTime` | timestamp | body | yes |  | The date and time when you want to start retrieving events, in coordinated universal time (UTC) timestamp format as specified in [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339#section-5.6). |
| `endTime` | timestamp | body | yes |  | The time after which you do not want any events retrieved, in coordinated universal time (UTC) timestamp format as specified in [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339#section-5.6). |
| `eventName` | string | body | no |  | The name of the event. |
| `nextToken` | string | body | no | length 1..10000 | A token returned from a call to this API to indicate the next batch of results to return, if any. |
| `maxResults` | integer | body | no | range 1..250 | The maximum number of results to show in a single call to this API. If the number of results is larger than the number you specified, the response will include a `NextToken` element, which you can use to obtain additional results. |

Response (`ListEventLogsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | A token returned from a call to this API to indicate the next batch of results to return, if any. |
| `items` | list<[EventLogEntry](shapes-1.md#eventlogentry)> | body |  | Information about each event retrieved in the list. |

### `ListProjects`

- Retrieves a list of projects.
- HTTP: `POST /v1/spaces/{spaceName}/projects` (success 200)
- CLI: `aws codecatalyst list-projects`
- boto3: `list_projects` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListProjectsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `spaceName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `nextToken` | string | body | no | length 1..10000 | A token returned from a call to this API to indicate the next batch of results to return, if any. |
| `maxResults` | integer | body | no | range 1..100 | The maximum number of results to show in a single call to this API. If the number of results is larger than the number you specified, the response will include a `NextToken` element, which you can use to obtain additional results. |
| `filters` | list<[ProjectListFilter](shapes-1.md#projectlistfilter)> | body | no |  | Information about filters to apply to narrow the results returned in the list. |

Response (`ListProjectsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | A token returned from a call to this API to indicate the next batch of results to return, if any. |
| `items` | list<[ProjectSummary](shapes-1.md#projectsummary)> | body |  | Information about the projects. |

### `ListSourceRepositories`

- Retrieves a list of source repositories in a project.
- HTTP: `POST /v1/spaces/{spaceName}/projects/{projectName}/sourceRepositories` (success 200)
- CLI: `aws codecatalyst list-source-repositories`
- boto3: `list_source_repositories` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListSourceRepositoriesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `spaceName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `projectName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `nextToken` | string | body | no | length 1..10000 | A token returned from a call to this API to indicate the next batch of results to return, if any. |
| `maxResults` | integer | body | no | range 1..200 | The maximum number of results to show in a single call to this API. If the number of results is larger than the number you specified, the response will include a `NextToken` element, which you can use to obtain additional results. |

Response (`ListSourceRepositoriesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[ListSourceRepositoriesItem](shapes-1.md#listsourcerepositoriesitem)> | body |  | Information about the source repositories. |
| `nextToken` | string | body |  | A token returned from a call to this API to indicate the next batch of results to return, if any. |

### `ListSourceRepositoryBranches`

- Retrieves a list of branches in a specified source repository.
- HTTP: `POST /v1/spaces/{spaceName}/projects/{projectName}/sourceRepositories/{sourceRepositoryName}/branches` (success 200)
- CLI: `aws codecatalyst list-source-repository-branches`
- boto3: `list_source_repository_branches` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListSourceRepositoryBranchesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `spaceName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `projectName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `sourceRepositoryName` | string | uri | yes | length 1..100; pattern `^(?!.*[.]git$)[\w\-.]*$` | The name of the source repository. |
| `nextToken` | string | body | no | length 1..10000 | A token returned from a call to this API to indicate the next batch of results to return, if any. |
| `maxResults` | integer | body | no | range 1..50 | The maximum number of results to show in a single call to this API. If the number of results is larger than the number you specified, the response will include a `NextToken` element, which you can use to obtain additional results. |

Response (`ListSourceRepositoryBranchesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | A token returned from a call to this API to indicate the next batch of results to return, if any. |
| `items` | list<[ListSourceRepositoryBranchesItem](shapes-1.md#listsourcerepositorybranchesitem)> | body |  | Information about the source branches. |

### `ListSpaces`

- Retrieves a list of spaces.
- HTTP: `POST /v1/spaces` (success 200)
- CLI: `aws codecatalyst list-spaces`
- boto3: `list_spaces` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `items`
- Read-only

Request (`ListSpacesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | body | no | length 1..10000 | A token returned from a call to this API to indicate the next batch of results to return, if any. |

Response (`ListSpacesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | A token returned from a call to this API to indicate the next batch of results to return, if any. |
| `items` | list<[SpaceSummary](shapes-1.md#spacesummary)> | body |  | Information about the spaces. |

### `ListWorkflowRuns`

- Retrieves a list of workflow runs of a specified workflow.
- HTTP: `POST /v1/spaces/{spaceName}/projects/{projectName}/workflowRuns` (success 200)
- CLI: `aws codecatalyst list-workflow-runs`
- boto3: `list_workflow_runs` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListWorkflowRunsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `spaceName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `workflowId` | string | query `workflowId` | no | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The ID of the workflow. To retrieve a list of workflow IDs, use ListWorkflows. |
| `projectName` | string | uri | yes | length 1..; length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | A token returned from a call to this API to indicate the next batch of results to return, if any. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of results to show in a single call to this API. If the number of results is larger than the number you specified, the response will include a `NextToken` element, which you can use to obtain additional results. |
| `sortBy` | list<[WorkflowRunSortCriteria](shapes-1.md#workflowrunsortcriteria)> | body | no | length ..1 | Information used to sort the items in the returned list. |

Response (`ListWorkflowRunsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | A token returned from a call to this API to indicate the next batch of results to return, if any. |
| `items` | list<[WorkflowRunSummary](shapes-1.md#workflowrunsummary)> | body |  | Information about the runs of a workflow. |

### `ListWorkflows`

- Retrieves a list of workflows in a specified project.
- HTTP: `POST /v1/spaces/{spaceName}/projects/{projectName}/workflows` (success 200)
- CLI: `aws codecatalyst list-workflows`
- boto3: `list_workflows` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListWorkflowsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `spaceName` | string | uri | yes | length 1..; length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `projectName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | A token returned from a call to this API to indicate the next batch of results to return, if any. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to show in a single call to this API. If the number of results is larger than the number you specified, the response will include a `NextToken` element, which you can use to obtain additional results. |
| `sortBy` | list<[WorkflowSortCriteria](shapes-1.md#workflowsortcriteria)> | body | no | length ..1 | Information used to sort the items in the returned list. |

Response (`ListWorkflowsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body |  | A token returned from a call to this API to indicate the next batch of results to return, if any. |
| `items` | list<[WorkflowSummary](shapes-1.md#workflowsummary)> | body |  | Information about the workflows in a project. |

### `StartDevEnvironment`

- Starts a specified Dev Environment and puts it into an active state.
- HTTP: `PUT /v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{id}/start` (success 200)
- CLI: `aws codecatalyst start-dev-environment`
- boto3: `start_dev_environment` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`StartDevEnvironmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `spaceName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `projectName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `id` | string | uri | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The system-generated unique ID of the Dev Environment. |
| `ides` | list<[IdeConfiguration](shapes-1.md#ideconfiguration)> | body | no | length 0..1 | Information about the integrated development environment (IDE) configured for a Dev Environment. |
| `instanceType` | string | body | no |  | The Amazon EC2 instace type to use for the Dev Environment. |
| `inactivityTimeoutMinutes` | integer | body | no | range 0..1200; model default `0` | The amount of time the Dev Environment will run without any activity detected before stopping, in minutes. Only whole integers are allowed. Dev Environments consume compute minutes when running. |

Response (`StartDevEnvironmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `spaceName` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `projectName` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `id` | string | body | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The system-generated unique ID of the Dev Environment. |
| `status` | string | body |  | The status of the Dev Environment. |

### `StartDevEnvironmentSession`

- Starts a session for a specified Dev Environment.
- HTTP: `PUT /v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{id}/session` (success 200)
- CLI: `aws codecatalyst start-dev-environment-session`
- boto3: `start_dev_environment_session` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference

Request (`StartDevEnvironmentSessionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `spaceName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `projectName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `id` | string | uri | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The system-generated unique ID of the Dev Environment. |
| `sessionConfiguration` | [DevEnvironmentSessionConfiguration](shapes-1.md#devenvironmentsessionconfiguration) | body | yes |  |  |

Response (`StartDevEnvironmentSessionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `accessDetails` | [DevEnvironmentAccessDetails](shapes-1.md#devenvironmentaccessdetails) | body | sensitive |  |
| `sessionId` | string | body | length 1..96 | The system-generated unique ID of the Dev Environment session. |
| `spaceName` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `projectName` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `id` | string | body | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The system-generated unique ID of the Dev Environment. |

### `StartWorkflowRun`

- Begins a run of a specified workflow.
- HTTP: `PUT /v1/spaces/{spaceName}/projects/{projectName}/workflowRuns` (success 200)
- CLI: `aws codecatalyst start-workflow-run`
- boto3: `start_workflow_run` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`StartWorkflowRunRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `spaceName` | string | uri | yes | length 1..; length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `projectName` | string | uri | yes | length 1..; length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `workflowId` | string | query `workflowId` | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The system-generated unique ID of the workflow. To retrieve a list of workflow IDs, use ListWorkflows. |
| `clientToken` | string | body | no | length 1..64; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | A user-specified idempotency token. Idempotency ensures that an API request completes only once. With an idempotent request, if the original request completes successfully, the subsequent retries return the result from the original successful request and have no additional effect. |

Response (`StartWorkflowRunResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `spaceName` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `projectName` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `id` | string | body | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The system-generated unique ID of the workflow run. |
| `workflowId` | string | body | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The system-generated unique ID of the workflow. |

### `StopDevEnvironment`

- Pauses a specified Dev Environment and places it in a non-running state. Stopped Dev Environments do not consume compute minutes.
- HTTP: `PUT /v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{id}/stop` (success 200)
- CLI: `aws codecatalyst stop-dev-environment`
- boto3: `stop_dev_environment` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`StopDevEnvironmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `spaceName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `projectName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `id` | string | uri | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The system-generated unique ID of the Dev Environment. |

Response (`StopDevEnvironmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `spaceName` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `projectName` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `id` | string | body | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The system-generated unique ID of the Dev Environment. |
| `status` | string | body |  | The status of the Dev Environment. |

### `StopDevEnvironmentSession`

- Stops a session for a specified Dev Environment.
- HTTP: `DELETE /v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{id}/session/{sessionId}` (success 200)
- CLI: `aws codecatalyst stop-dev-environment-session`
- boto3: `stop_dev_environment_session` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`StopDevEnvironmentSessionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `spaceName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `projectName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `id` | string | uri | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The system-generated unique ID of the Dev Environment. To obtain this ID, use ListDevEnvironments. |
| `sessionId` | string | uri | yes | length 1..96 | The system-generated unique ID of the Dev Environment session. This ID is returned by StartDevEnvironmentSession. |

Response (`StopDevEnvironmentSessionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `spaceName` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `projectName` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `id` | string | body | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The system-generated unique ID of the Dev Environment. |
| `sessionId` | string | body | length 1..96 | The system-generated unique ID of the Dev Environment session. |

### `UpdateDevEnvironment`

- Changes one or more values for a Dev Environment. Updating certain values of the Dev Environment will cause a restart.
- HTTP: `PATCH /v1/spaces/{spaceName}/projects/{projectName}/devEnvironments/{id}` (success 200)
- CLI: `aws codecatalyst update-dev-environment`
- boto3: `update_dev_environment` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`UpdateDevEnvironmentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `spaceName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `projectName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `id` | string | uri | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The system-generated unique ID of the Dev Environment. |
| `alias` | string | body | no | length ..128; pattern `^$\|^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The user-specified alias for the Dev Environment. Changing this value will not cause a restart. |
| `ides` | list<[IdeConfiguration](shapes-1.md#ideconfiguration)> | body | no | length 0..1 | Information about the integrated development environment (IDE) configured for a Dev Environment. |
| `instanceType` | string | body | no |  | The Amazon EC2 instace type to use for the Dev Environment.<br>Note:<br>Changing this value will cause a restart of the Dev Environment if it is running. |
| `inactivityTimeoutMinutes` | integer | body | no | range 0..1200; model default `0` | The amount of time the Dev Environment will run without any activity detected before stopping, in minutes. Only whole integers are allowed. Dev Environments consume compute minutes when running.<br>Note:<br>Changing this value will cause a restart of the Dev Environment if it is running. |
| `clientToken` | string | body | no | length 1..1024 | A user-specified idempotency token. Idempotency ensures that an API request completes only once. With an idempotent request, if the original request completes successfully, the subsequent retries return the result from the original successful request and have no additional effect. |

Response (`UpdateDevEnvironmentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `id` | string | body | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The system-generated unique ID of the Dev Environment. |
| `spaceName` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `projectName` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `alias` | string | body | length 1..128; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The user-specified alias for the Dev Environment. |
| `ides` | list<[IdeConfiguration](shapes-1.md#ideconfiguration)> | body | length 0..1 | Information about the integrated development environment (IDE) configured for the Dev Environment. |
| `instanceType` | string | body |  | The Amazon EC2 instace type to use for the Dev Environment. |
| `inactivityTimeoutMinutes` | integer | body | range 0..1200; model default `0` | The amount of time the Dev Environment will run without any activity detected before stopping, in minutes. |
| `clientToken` | string | body | length 1..1024 | A user-specified idempotency token. Idempotency ensures that an API request completes only once. With an idempotent request, if the original request completes successfully, the subsequent retries return the result from the original successful request and have no additional effect. |

### `UpdateProject`

- Changes one or more values for a project.
- HTTP: `PATCH /v1/spaces/{spaceName}/projects/{name}` (success 200)
- CLI: `aws codecatalyst update-project`
- boto3: `update_project` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`UpdateProjectRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `spaceName` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `name` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project. |
| `description` | string | body | no | length 0..200; pattern `^[a-zA-Z0-9]+(?:[-_a-zA-Z0-9.,;:/\+=?&$% \n\t\r])*$` | The description of the project. |

Response (`UpdateProjectResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `spaceName` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `name` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project. |
| `displayName` | string | body |  | The friendly name of the project displayed to users in Amazon CodeCatalyst. |
| `description` | string | body |  | The description of the project. |

### `UpdateSpace`

- Changes one or more values for a space.
- HTTP: `PATCH /v1/spaces/{name}` (success 200)
- CLI: `aws codecatalyst update-space`
- boto3: `update_space` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`UpdateSpaceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | uri | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `description` | string | body | no | length 0..200; pattern `^[a-zA-Z0-9]+(?:[-_a-zA-Z0-9.,;:/\+=?&$% \n\t\r])*$` | The description of the space. |

Response (`UpdateSpaceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `displayName` | string | body |  | The friendly name of the space displayed to users in Amazon CodeCatalyst. |
| `description` | string | body |  | The description of the space. |

### `VerifySession`

- Verifies whether the calling user has a valid Amazon CodeCatalyst login and session. If successful, this returns the ID of the user in Amazon CodeCatalyst.
- HTTP: `GET /session` (success 200)
- CLI: `aws codecatalyst verify-session`
- boto3: `verify_session` (client `codecatalyst`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request: none

Response (`VerifySessionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `identity` | string | body | length 1..256 | The system-generated unique ID of the user in Amazon CodeCatalyst. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codecatalyst/service/2022-09-28/codecatalyst-2022-09-28.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/reference_policies_actions-resources-contextkeys.html (no section maps operations of this service) (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/codecatalyst/2022-09-28/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/codecatalyst/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
