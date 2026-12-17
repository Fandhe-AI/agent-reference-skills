---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codecatalyst/service/2022-09-28/codecatalyst-2022-09-28.json
---

# Amazon CodeCatalyst data types (codecatalyst)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `codecatalyst`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codecatalyst/service/2022-09-28/codecatalyst-2022-09-28.json#L5608-L5614 (shape `WorkflowRunSortCriteria`, lines 5608-5614 of the model file, verbatim):

```json
    "com.amazonaws.codecatalyst#WorkflowRunSortCriteria": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>Information used to sort workflow runs in the returned list.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- The request was denied because you don't have sufficient access to perform this action. Verify that you are a member of a role that allows this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### AccessTokenSummary

- Kind: structure
- Information about a specified personal access token (PAT).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..36 | The system-generated ID of the personal access token. |
| `name` | string | yes | length 1..100 | The friendly name of the personal access token. |
| `expiresTime` | timestamp | no |  | The date and time when the personal access token will expire, in coordinated universal time (UTC) timestamp format as specified in [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339#section-5.6). |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request was denied because the requested operation would cause a conflict with the current state of a service resource associated with the request. Another user might have updated the resource. Reload, make sure you have the latest data, and then try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### DevEnvironmentAccessDetails

- Kind: structure
- Information about connection details for a Dev Environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `streamUrl` | string | yes | sensitive | The URL used to send commands to and from the Dev Environment. |
| `tokenValue` | string | yes | sensitive | An encrypted token value that contains session and caller information used to authenticate the connection. |

### DevEnvironmentRepositorySummary

- Kind: structure
- Information about the source repsitory for a Dev Environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^(?!.*[.]git$)[\w\-.]*$` | The name of the source repository. |
| `branchName` | string | no | length 1..100 | The name of the branch in a source repository cloned into the Dev Environment. |

### DevEnvironmentSessionConfiguration

- Kind: structure
- Information about the configuration of a Dev Environment session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionType` | string | yes |  | The type of the session. |
| `executeCommandSessionConfiguration` | [ExecuteCommandSessionConfiguration](shapes-1.md#executecommandsessionconfiguration) | no |  | Information about optional commands that will be run on the Dev Environment when the SSH session begins. |

### DevEnvironmentSessionSummary

- Kind: structure
- Information about active sessions for a Dev Environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceName` | string | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `projectName` | string | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `devEnvironmentId` | string | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The system-generated unique ID of the Dev Environment. |
| `startedTime` | timestamp | yes |  | The date and time the session started, in coordinated universal time (UTC) timestamp format as specified in [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339#section-5.6) |
| `id` | string | yes | length 1..96 | The system-generated unique ID of the Dev Environment session. |

### DevEnvironmentSummary

- Kind: structure
- Information about a Dev Environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceName` | string | no | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `projectName` | string | no | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the project in the space. |
| `id` | string | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The system-generated unique ID for the Dev Environment. |
| `lastUpdatedTime` | timestamp | yes |  | The time when the Dev Environment was last updated, in coordinated universal time (UTC) timestamp format as specified in [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339#section-5.6). |
| `creatorId` | string | yes | length ..1024 | The system-generated unique ID of the user who created the Dev Environment. |
| `status` | string | yes |  | The status of the Dev Environment. |
| `statusReason` | string | no | length ..1024 | The reason for the status. |
| `repositories` | list<[DevEnvironmentRepositorySummary](shapes-1.md#devenvironmentrepositorysummary)> | yes |  | Information about the repositories that will be cloned into the Dev Environment. If no rvalue is specified, no repository is cloned. |
| `alias` | string | no | length ..128 | The user-specified alias for the Dev Environment. |
| `ides` | list<[Ide](shapes-1.md#ide)> | no | length 0..1 | Information about the integrated development environment (IDE) configured for a Dev Environment. |
| `instanceType` | string | yes |  | The Amazon EC2 instace type used for the Dev Environment. |
| `inactivityTimeoutMinutes` | integer | yes | range 0..1200; model default `0` | The amount of time the Dev Environment will run without any activity detected before stopping, in minutes. Dev Environments consume compute minutes when running. |
| `persistentStorage` | [PersistentStorage](shapes-1.md#persistentstorage) | yes |  | Information about the configuration of persistent storage for the Dev Environment. |
| `vpcConnectionName` | string | no | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the connection used to connect to Amazon VPC used when the Dev Environment was created, if any. |

### EmailAddress

- Kind: structure
- Information about an email address.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `email` | string | no |  | The email address. |
| `verified` | boolean | no |  | Whether the email address has been verified. |

### EventLogEntry

- Kind: structure
- Information about an entry in an event log of Amazon CodeCatalyst activity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The system-generated unique ID of the event. |
| `eventName` | string | yes |  | The name of the event. |
| `eventType` | string | yes |  | The type of the event. |
| `eventCategory` | string | yes |  | The category for the event. |
| `eventSource` | string | yes |  | The source of the event. |
| `eventTime` | timestamp | yes |  | The time the event took place, in coordinated universal time (UTC) timestamp format as specified in [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339#section-5.6). |
| `operationType` | string | yes |  | The type of the event. |
| `userIdentity` | [UserIdentity](shapes-1.md#useridentity) | yes |  | The system-generated unique ID of the user whose actions are recorded in the event. |
| `projectInformation` | [ProjectInformation](shapes-1.md#projectinformation) | no |  | Information about the project where the event occurred. |
| `requestId` | string | no |  | The system-generated unique ID of the request. |
| `requestPayload` | [EventPayload](shapes-1.md#eventpayload) | no |  | Information about the payload of the request. |
| `responsePayload` | [EventPayload](shapes-1.md#eventpayload) | no |  | Information about the payload of the response, if any. |
| `errorCode` | string | no |  | The code of the error, if any. |
| `sourceIpAddress` | string | no |  | The IP address of the user whose actions are recorded in the event. |
| `userAgent` | string | no |  | The user agent whose actions are recorded in the event. |

### EventPayload

- Kind: structure
- Information about the payload of an event recording Amazon CodeCatalyst activity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `contentType` | string | no |  | The type of content in the event payload. |
| `data` | string | no |  | The data included in the event payload. |

### ExecuteCommandSessionConfiguration

- Kind: structure
- Information about the commands that will be run on a Dev Environment when an SSH session begins.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `command` | string | yes | length 1..255 | The command used at the beginning of the SSH session to a Dev Environment. |
| `arguments` | list<string> | no |  | An array of arguments containing arguments and members. |

### Filter

- Kind: structure
- Information about a filter used to limit results of a query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes |  | A key that can be used to sort results. |
| `values` | list<string> | yes |  | The values of the key. |
| `comparisonOperator` | string | no |  | The operator used to compare the fields. |

### Ide

- Kind: structure
- Information about an integrated development environment (IDE) used in a Dev Environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `runtime` | string | no | length 1..400 | A link to the IDE runtime image. |
| `name` | string | no | length 1..128 | The name of the IDE. |

### IdeConfiguration

- Kind: structure
- Information about the configuration of an integrated development environment (IDE) for a Dev Environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `runtime` | string | no | length 1..400 | A link to the IDE runtime image.<br>Note:<br>This parameter is not required for `VSCode`. |
| `name` | string | no | length 1..128 | The name of the IDE. Valid values include `Cloud9`, `IntelliJ`, `PyCharm`, `GoLand`, and `VSCode`. |

### ListSourceRepositoriesItem

- Kind: structure
- Information about a source repository returned in a list of source repositories.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The system-generated unique ID of the source repository. |
| `name` | string | yes | length 1..100; pattern `^(?!.*[.]git$)[\w\-.]*$` | The name of the source repository. |
| `description` | string | no | length 1..255 | The description of the repository, if any. |
| `lastUpdatedTime` | timestamp | yes |  | The time the source repository was last updated, in coordinated universal time (UTC) timestamp format as specified in [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339#section-5.6). |
| `createdTime` | timestamp | yes |  | The time the source repository was created, in coordinated universal time (UTC) timestamp format as specified in [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339#section-5.6). |

### ListSourceRepositoryBranchesItem

- Kind: structure
- Information about a branch of a source repository returned in a list of branches.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ref` | string | no | length 1..255 | The Git reference name of the branch. |
| `name` | string | no | length 1..100 | The name of the branch. |
| `lastUpdatedTime` | timestamp | no |  | The time the branch was last updated, in coordinated universal time (UTC) timestamp format as specified in [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339#section-5.6). |
| `headCommitId` | string | no |  | The commit ID of the tip of the branch at the time of the request, also known as the head commit. |

### PersistentStorage

- Kind: structure
- Information about the persistent storage for a Dev Environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sizeInGiB` | integer | yes | range 0..64 | The size of the persistent storage in gigabytes (specifically GiB).<br>Note:<br>Valid values for storage are based on memory sizes in 16GB increments. Valid values are 16, 32, and 64. |

### PersistentStorageConfiguration

- Kind: structure
- Information about the configuration of persistent storage for a Dev Environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sizeInGiB` | integer | yes | range 0..64 | The size of the persistent storage in gigabytes (specifically GiB).<br>Note:<br>Valid values for storage are based on memory sizes in 16GB increments. Valid values are 16, 32, and 64. |

### ProjectInformation

- Kind: structure
- Information about a project in a space.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the project in the space. |
| `projectId` | string | no |  | The system-generated unique ID of the project. |

### ProjectListFilter

- Kind: structure
- nformation about the filter used to narrow the results returned in a list of projects.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes |  | A key that can be used to sort results. |
| `values` | list<string> | yes |  | The values of the key. |
| `comparisonOperator` | string | no |  | The operator used to compare the fields. |

### ProjectSummary

- Kind: structure
- Information about a project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the project in the space. |
| `displayName` | string | no |  | The friendly name displayed to users of the project in Amazon CodeCatalyst. |
| `description` | string | no |  | The description of the project. |

### RepositoryInput

- Kind: structure
- Information about a repository that will be cloned to a Dev Environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^(?!.*[.]git$)[\w\-.]*$` | The name of the source repository. |
| `branchName` | string | no | length 1..100 | The name of the branch in a source repository. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The request was denied because the specified resource was not found. Verify that the spelling is correct and that you have access to the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request was denied because one or more resources has reached its limits for the tier the space belongs to. Either reduce the number of resources, or change the tier if applicable.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### SpaceSummary

- Kind: structure
- Information about an space.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 3..63; pattern `^[a-zA-Z0-9]+(?:[-_\.][a-zA-Z0-9]+)*$` | The name of the space. |
| `regionName` | string | yes | length 3..16; pattern `^(us(?:-gov)?\|af\|ap\|ca\|cn\|eu\|sa)-(central\|(?:north\|south)?(?:east\|west)?)-(\d+)$` | The Amazon Web Services Region where the space exists. |
| `displayName` | string | no |  | The friendly name of the space displayed to users. |
| `description` | string | no |  | The description of the space. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### UserIdentity

- Kind: structure
- Information about a user whose activity is recorded in an event for a space.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userType` | string | yes |  | The role assigned to the user in a Amazon CodeCatalyst space or project when the event occurred. |
| `principalId` | string | yes |  | The ID of the Amazon CodeCatalyst service principal. |
| `userName` | string | no |  | The display name of the user in Amazon CodeCatalyst. |
| `awsAccountId` | string | no |  | The Amazon Web Services account number of the user in Amazon Web Services, if any. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request was denied because an input failed to satisfy the constraints specified by the service. Check the spelling and input requirements, and then try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### WorkflowDefinition

- Kind: structure
- Information about a workflow definition file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `path` | string | yes |  | The path to the workflow definition file stored in the source repository for the project, including the file name. |

### WorkflowDefinitionSummary

- Kind: structure
- Information about a workflow definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `path` | string | yes |  | The path to the workflow definition file stored in the source repository for the project, including the file name. |

### WorkflowRunSortCriteria

- Kind: structure
- Information used to sort workflow runs in the returned list.

(no members)

### WorkflowRunStatusReason

- Kind: structure
- Information about the status of a workflow run.

(no members)

### WorkflowRunSummary

- Kind: structure
- Information about a workflow run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The system-generated unique ID of the workflow run. |
| `workflowId` | string | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The system-generated unique ID of the workflow. |
| `workflowName` | string | yes |  | The name of the workflow. |
| `status` | string | yes |  | The status of the workflow run. |
| `statusReasons` | list<[WorkflowRunStatusReason](shapes-1.md#workflowrunstatusreason)> | no |  | The reasons for the workflow run status. |
| `startTime` | timestamp | yes |  | The date and time the workflow run began, in coordinated universal time (UTC) timestamp format as specified in [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339#section-5.6). |
| `endTime` | timestamp | no |  | The date and time the workflow run ended, in coordinated universal time (UTC) timestamp format as specified in [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339#section-5.6) |
| `lastUpdatedTime` | timestamp | yes |  | The date and time the workflow was last updated, in coordinated universal time (UTC) timestamp format as specified in [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339#section-5.6) |

### WorkflowSortCriteria

- Kind: structure
- Information used to sort workflows in the returned list.

(no members)

### WorkflowSummary

- Kind: structure
- Information about a workflow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The system-generated unique ID of a workflow. |
| `name` | string | yes |  | The name of the workflow. |
| `sourceRepositoryName` | string | yes | length 1..100; pattern `^(?!.*[.]git$)[\w\-.]*$` | The name of the source repository where the workflow definition file is stored. |
| `sourceBranchName` | string | yes | length 1..100 | The name of the branch of the source repository where the workflow definition file is stored. |
| `definition` | [WorkflowDefinitionSummary](shapes-1.md#workflowdefinitionsummary) | yes |  | Information about the workflow definition file. |
| `createdTime` | timestamp | yes |  | The date and time the workflow was created, in coordinated universal time (UTC) timestamp format as specified in [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339#section-5.6) |
| `lastUpdatedTime` | timestamp | yes |  | The date and time the workflow was last updated, in coordinated universal time (UTC) timestamp format as specified in [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339#section-5.6) |
| `runMode` | string | yes |  | The run mode of the workflow. |
| `status` | string | yes |  | The status of the workflow. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codecatalyst/service/2022-09-28/codecatalyst-2022-09-28.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
