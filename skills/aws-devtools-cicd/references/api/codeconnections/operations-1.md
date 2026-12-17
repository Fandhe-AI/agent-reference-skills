---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codeconnections/service/2023-12-01/codeconnections-2023-12-01.json
---

# AWS CodeConnections operations (codeconnections)

## Signature / Usage

Operations of `codeconnections` (sdkId `CodeConnections`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateConnection`, built from the `awsJson1_0` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: CodeConnections_20231201.CreateConnection
```

## Options / Props

### `CreateConnection`

- Creates a connection that can then be given to other Amazon Web Services services like CodePipeline so that it can access third-party code repositories. The connection is in pending status until the third-party connection handshake is completed from the console.
- HTTP: `POST /` with `X-Amz-Target: CodeConnections_20231201.CreateConnection`
- CLI: `aws codeconnections create-connection`
- boto3: `create_connection` (client `codeconnections`)
- IAM actions: `codeconnections:CreateConnection`, `codeconnections:TagResource`, `codestar-connections:CreateConnection`, `codestar-connections:TagResource`

Request (`CreateConnectionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProviderType` | [ProviderType](shapes-1.md#providertype) | no |  | The name of the external provider where your third-party code repository is configured. |
| `ConnectionName` | string | yes | length 1..32; pattern `^[\s\S]*$` | The name of the connection to be created. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | The key-value pair to use when tagging the resource. |
| `HostArn` | string | no | length 0..256; pattern `^arn:aws(-[\w]+)*:(codestar-connections\|codeconnections):.+:[0-9]{12}:host\/.+$` | The Amazon Resource Name (ARN) of the host associated with the connection to be created. |
| `ProviderEndpoint` | string | no | length 1..512; pattern `.*` | The endpoint of the ghe.com tenant where your organization resides. Provide this parameter only when `ProviderType` is `GitHubEnterpriseCloudDataResidency`. Leave this parameter empty for all other provider types. |

Response (`CreateConnectionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConnectionArn` | string | length 0..256; pattern `^arn:aws(-[\w]+)*:(codestar-connections\|codeconnections):[a-z0-9\-]+:[0-9]{12}:connection\/[\w\-]+$` | The Amazon Resource Name (ARN) of the connection to be created. The ARN is used as the connection reference when the connection is shared between Amazon Web Services services.<br>Note:<br>The ARN is never reused if the connection is deleted. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..200 | Specifies the tags applied to the resource. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-1.md#resourceunavailableexception), [`UnsupportedProviderTypeException`](shapes-1.md#unsupportedprovidertypeexception)

### `CreateHost`

- Creates a resource that represents the infrastructure where a third-party provider is installed. The host is used when you create connections to an installed third-party provider type, such as GitHub Enterprise Server. You create one host for all connections to that provider.<br>Note:<br>A host created through the CLI or the SDK is in `PENDING` status by default. You can make its status `AVAILABLE` by setting up the host in the console.
- HTTP: `POST /` with `X-Amz-Target: CodeConnections_20231201.CreateHost`
- CLI: `aws codeconnections create-host`
- boto3: `create_host` (client `codeconnections`)
- IAM actions: `codeconnections:CreateHost`, `codeconnections:TagResource`, `codestar-connections:CreateHost`, `codestar-connections:TagResource`

Request (`CreateHostInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..64; pattern `.*` | The name of the host to be created. |
| `ProviderType` | [ProviderType](shapes-1.md#providertype) | yes |  | The name of the installed provider to be associated with your connection. The host resource represents the infrastructure where your provider type is installed. The valid provider type is GitHub Enterprise Server. |
| `ProviderEndpoint` | string | yes | length 1..512; pattern `.*` | The endpoint of the infrastructure to be represented by the host after it is created. |
| `VpcConfiguration` | [VpcConfiguration](shapes-1.md#vpcconfiguration) | no |  | The VPC configuration to be provisioned for the host. A VPC must be configured and the infrastructure to be represented by the host must already be connected to the VPC. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | Tags for the host to be created. |

Response (`CreateHostOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HostArn` | string | length 0..256; pattern `^arn:aws(-[\w]+)*:(codestar-connections\|codeconnections):.+:[0-9]{12}:host\/.+$` | The Amazon Resource Name (ARN) of the host to be created. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..200 | Tags for the created host. |

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `CreateRepositoryLink`

- Creates a link to a specified external Git repository. A repository link allows Git sync to monitor and sync changes to files in a specified Git repository.
- HTTP: `POST /` with `X-Amz-Target: CodeConnections_20231201.CreateRepositoryLink`
- CLI: `aws codeconnections create-repository-link`
- boto3: `create_repository_link` (client `codeconnections`)
- IAM actions: `codeconnections:CreateRepositoryLink`, `codeconnections:PassConnection`, `codeconnections:TagResource`, `codeconnections:UseConnection`, `codestar-connections:CreateRepositoryLink`, `codestar-connections:PassConnection`, `codestar-connections:TagResource`, `codestar-connections:UseConnection`

Request (`CreateRepositoryLinkInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectionArn` | string | yes | length 0..256; pattern `^arn:aws(-[\w]+)*:(codestar-connections\|codeconnections):[a-z0-9\-]+:[0-9]{12}:connection\/[\w\-]+$` | The Amazon Resource Name (ARN) of the connection to be associated with the repository link. |
| `OwnerId` | string | yes | length 1..255; pattern `^.*$` | The owner ID for the repository associated with a specific sync configuration, such as the owner ID in GitHub. |
| `RepositoryName` | string | yes | length 1..128; pattern `^.*$` | The name of the repository to be associated with the repository link. |
| `EncryptionKeyArn` | string | no | length 1..1024; pattern `^arn:aws(-[\w]+)*:kms:[a-z\-0-9]+:\d{12}:key/[a-zA-Z0-9\-]+$` | The Amazon Resource Name (ARN) encryption key for the repository to be associated with the repository link. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | The tags for the repository to be associated with the repository link. |

Response (`CreateRepositoryLinkOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RepositoryLinkInfo` | [RepositoryLinkInfo](shapes-1.md#repositorylinkinfo) |  | The returned information about the created repository link. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `CreateSyncConfiguration`

- Creates a sync configuration which allows Amazon Web Services to sync content from a Git repository to update a specified Amazon Web Services resource. Parameters for the sync configuration are determined by the sync type.
- HTTP: `POST /` with `X-Amz-Target: CodeConnections_20231201.CreateSyncConfiguration`
- CLI: `aws codeconnections create-sync-configuration`
- boto3: `create_sync_configuration` (client `codeconnections`)
- IAM actions: `codeconnections:CreateSyncConfiguration`, `codeconnections:PassRepository`, `codestar-connections:CreateSyncConfiguration`, `codestar-connections:PassRepository`, `iam:PassRole`

Request (`CreateSyncConfigurationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Branch` | string | yes | length 1..255; pattern `^.*$` | The branch in the repository from which changes will be synced. |
| `ConfigFile` | string | yes |  | The file name of the configuration file that manages syncing between the connection and the repository. This configuration file is stored in the repository. |
| `RepositoryLinkId` | string | yes | pattern `^[0-9a-fA-F]{8}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{12}$` | The ID of the repository link created for the connection. A repository link allows Git sync to monitor and sync changes to files in a specified Git repository. |
| `ResourceName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\\-]*$` | The name of the Amazon Web Services resource (for example, a CloudFormation stack in the case of CFN_STACK_SYNC) that will be synchronized from the linked repository. |
| `RoleArn` | string | yes | length 1..1024; pattern `^arn:aws(-[\w]+)*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM role that grants permission for Amazon Web Services to use Git sync to update a given Amazon Web Services resource on your behalf. |
| `SyncType` | [SyncConfigurationType](shapes-1.md#syncconfigurationtype) | yes |  | The type of sync configuration. |
| `PublishDeploymentStatus` | [PublishDeploymentStatus](shapes-1.md#publishdeploymentstatus) | no |  | Whether to enable or disable publishing of deployment status to source providers. |
| `TriggerResourceUpdateOn` | [TriggerResourceUpdateOn](shapes-1.md#triggerresourceupdateon) | no |  | When to trigger Git sync to begin the stack update. |
| `PullRequestComment` | [PullRequestComment](shapes-1.md#pullrequestcomment) | no |  | A toggle that specifies whether to enable or disable pull request comments for the sync configuration to be created. |

Response (`CreateSyncConfigurationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SyncConfiguration` | [SyncConfiguration](shapes-1.md#syncconfiguration) |  | The created sync configuration for the connection. A sync configuration allows Amazon Web Services to sync content from a Git repository to update a specified Amazon Web Services resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `DeleteConnection`

- The connection to be deleted.
- HTTP: `POST /` with `X-Amz-Target: CodeConnections_20231201.DeleteConnection`
- CLI: `aws codeconnections delete-connection`
- boto3: `delete_connection` (client `codeconnections`)
- IAM actions: `codeconnections:DeleteConnection`, `codestar-connections:DeleteConnection`

Request (`DeleteConnectionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectionArn` | string | yes | length 0..256; pattern `^arn:aws(-[\w]+)*:(codestar-connections\|codeconnections):[a-z0-9\-]+:[0-9]{12}:connection\/[\w\-]+$` | The Amazon Resource Name (ARN) of the connection to be deleted.<br>Note:<br>The ARN is never reused if the connection is deleted. |

Response (`DeleteConnectionOutput`):

(no members)

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `DeleteHost`

- The host to be deleted. Before you delete a host, all connections associated to the host must be deleted.<br>Note:<br>A host cannot be deleted if it is in the VPC_CONFIG_INITIALIZING or VPC_CONFIG_DELETING state.
- HTTP: `POST /` with `X-Amz-Target: CodeConnections_20231201.DeleteHost`
- CLI: `aws codeconnections delete-host`
- boto3: `delete_host` (client `codeconnections`)
- IAM actions: `codeconnections:DeleteHost`, `codestar-connections:DeleteHost`

Request (`DeleteHostInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HostArn` | string | yes | length 0..256; pattern `^arn:aws(-[\w]+)*:(codestar-connections\|codeconnections):.+:[0-9]{12}:host\/.+$` | The Amazon Resource Name (ARN) of the host to be deleted. |

Response (`DeleteHostOutput`):

(no members)

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-1.md#resourceunavailableexception)

### `DeleteRepositoryLink`

- Deletes the association between your connection and a specified external Git repository.
- HTTP: `POST /` with `X-Amz-Target: CodeConnections_20231201.DeleteRepositoryLink`
- CLI: `aws codeconnections delete-repository-link`
- boto3: `delete_repository_link` (client `codeconnections`)
- IAM actions: `codeconnections:DeleteRepositoryLink`, `codestar-connections:DeleteRepositoryLink`

Request (`DeleteRepositoryLinkInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RepositoryLinkId` | string | yes | pattern `^[0-9a-fA-F]{8}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{12}$` | The ID of the repository link to be deleted. |

Response (`DeleteRepositoryLinkOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`SyncConfigurationStillExistsException`](shapes-1.md#syncconfigurationstillexistsexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnsupportedProviderTypeException`](shapes-1.md#unsupportedprovidertypeexception)

### `DeleteSyncConfiguration`

- Deletes the sync configuration for a specified repository and connection.
- HTTP: `POST /` with `X-Amz-Target: CodeConnections_20231201.DeleteSyncConfiguration`
- CLI: `aws codeconnections delete-sync-configuration`
- boto3: `delete_sync_configuration` (client `codeconnections`)
- IAM actions: `codeconnections:DeleteSyncConfiguration`, `codestar-connections:DeleteSyncConfiguration`

Request (`DeleteSyncConfigurationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SyncType` | [SyncConfigurationType](shapes-1.md#syncconfigurationtype) | yes |  | The type of sync configuration to be deleted. |
| `ResourceName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\\-]*$` | The name of the Amazon Web Services resource associated with the sync configuration to be deleted. |

Response (`DeleteSyncConfigurationOutput`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetConnection`

- Returns the connection ARN and details such as status, owner, and provider type.
- HTTP: `POST /` with `X-Amz-Target: CodeConnections_20231201.GetConnection`
- CLI: `aws codeconnections get-connection`
- boto3: `get_connection` (client `codeconnections`)
- IAM actions: `codeconnections:GetConnection`, `codestar-connections:GetConnection`

Request (`GetConnectionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectionArn` | string | yes | length 0..256; pattern `^arn:aws(-[\w]+)*:(codestar-connections\|codeconnections):[a-z0-9\-]+:[0-9]{12}:connection\/[\w\-]+$` | The Amazon Resource Name (ARN) of a connection. |

Response (`GetConnectionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Connection` | [Connection](shapes-1.md#connection) |  | The connection details, such as status, owner, and provider type. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-1.md#resourceunavailableexception)

### `GetHost`

- Returns the host ARN and details such as status, provider type, endpoint, and, if applicable, the VPC configuration.
- HTTP: `POST /` with `X-Amz-Target: CodeConnections_20231201.GetHost`
- CLI: `aws codeconnections get-host`
- boto3: `get_host` (client `codeconnections`)
- IAM actions: `codeconnections:GetHost`, `codestar-connections:GetHost`

Request (`GetHostInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HostArn` | string | yes | length 0..256; pattern `^arn:aws(-[\w]+)*:(codestar-connections\|codeconnections):.+:[0-9]{12}:host\/.+$` | The Amazon Resource Name (ARN) of the requested host. |

Response (`GetHostOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Name` | string | length 1..64; pattern `.*` | The name of the requested host. |
| `Status` | string | length 1..64; pattern `.*` | The status of the requested host. |
| `ProviderType` | [ProviderType](shapes-1.md#providertype) |  | The provider type of the requested host, such as GitHub Enterprise Server. |
| `ProviderEndpoint` | string | length 1..512; pattern `.*` | The endpoint of the infrastructure represented by the requested host. |
| `VpcConfiguration` | [VpcConfiguration](shapes-1.md#vpcconfiguration) |  | The VPC configuration of the requested host. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-1.md#resourceunavailableexception)

### `GetRepositoryLink`

- Returns details about a repository link. A repository link allows Git sync to monitor and sync changes from files in a specified Git repository.
- HTTP: `POST /` with `X-Amz-Target: CodeConnections_20231201.GetRepositoryLink`
- CLI: `aws codeconnections get-repository-link`
- boto3: `get_repository_link` (client `codeconnections`)
- IAM actions: `codeconnections:GetRepositoryLink`, `codestar-connections:GetRepositoryLink`

Request (`GetRepositoryLinkInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RepositoryLinkId` | string | yes | pattern `^[0-9a-fA-F]{8}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{12}$` | The ID of the repository link to get. |

Response (`GetRepositoryLinkOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RepositoryLinkInfo` | [RepositoryLinkInfo](shapes-1.md#repositorylinkinfo) |  | The information returned for a specified repository link. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetRepositorySyncStatus`

- Returns details about the sync status for a repository. A repository sync uses Git sync to push and pull changes from your remote repository.
- HTTP: `POST /` with `X-Amz-Target: CodeConnections_20231201.GetRepositorySyncStatus`
- CLI: `aws codeconnections get-repository-sync-status`
- boto3: `get_repository_sync_status` (client `codeconnections`)
- IAM actions: `codeconnections:GetRepositorySyncStatus`, `codestar-connections:GetRepositorySyncStatus`

Request (`GetRepositorySyncStatusInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Branch` | string | yes | length 1..255; pattern `^.*$` | The branch of the repository link for the requested repository sync status. |
| `RepositoryLinkId` | string | yes | pattern `^[0-9a-fA-F]{8}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{12}$` | The repository link ID for the requested repository sync status. |
| `SyncType` | [SyncConfigurationType](shapes-1.md#syncconfigurationtype) | yes |  | The sync type of the requested sync status. |

Response (`GetRepositorySyncStatusOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LatestSync` | [RepositorySyncAttempt](shapes-1.md#repositorysyncattempt) |  | The status of the latest sync returned for a specified repository and branch. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetResourceSyncStatus`

- Returns the status of the sync with the Git repository for a specific Amazon Web Services resource.
- HTTP: `POST /` with `X-Amz-Target: CodeConnections_20231201.GetResourceSyncStatus`
- CLI: `aws codeconnections get-resource-sync-status`
- boto3: `get_resource_sync_status` (client `codeconnections`)
- IAM actions: `codeconnections:GetResourceSyncStatus`, `codestar-connections:GetResourceSyncStatus`

Request (`GetResourceSyncStatusInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\\-]*$` | The name of the Amazon Web Services resource for the sync status with the Git repository. |
| `SyncType` | [SyncConfigurationType](shapes-1.md#syncconfigurationtype) | yes |  | The sync type for the sync status with the Git repository. |

Response (`GetResourceSyncStatusOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DesiredState` | [Revision](shapes-1.md#revision) |  | The desired state of the Amazon Web Services resource for the sync status with the Git repository. |
| `LatestSuccessfulSync` | [ResourceSyncAttempt](shapes-1.md#resourcesyncattempt) |  | The latest successful sync for the sync status with the Git repository. |
| `LatestSync` | [ResourceSyncAttempt](shapes-1.md#resourcesyncattempt) |  | The latest sync for the sync status with the Git repository, whether successful or not. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetSyncBlockerSummary`

- Returns a list of the most recent sync blockers.
- HTTP: `POST /` with `X-Amz-Target: CodeConnections_20231201.GetSyncBlockerSummary`
- CLI: `aws codeconnections get-sync-blocker-summary`
- boto3: `get_sync_blocker_summary` (client `codeconnections`)
- IAM actions: `codeconnections:GetSyncBlockerSummary`, `codestar-connections:GetSyncBlockerSummary`

Request (`GetSyncBlockerSummaryInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SyncType` | [SyncConfigurationType](shapes-1.md#syncconfigurationtype) | yes |  | The sync type for the sync blocker summary. |
| `ResourceName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\\-]*$` | The name of the Amazon Web Services resource currently blocked from automatically being synced from a Git repository. |

Response (`GetSyncBlockerSummaryOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SyncBlockerSummary` | [SyncBlockerSummary](shapes-1.md#syncblockersummary) |  | The list of sync blockers for a specified resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetSyncConfiguration`

- Returns details about a sync configuration, including the sync type and resource name. A sync configuration allows the configuration to sync (push and pull) changes from the remote repository for a specified branch in a Git repository.
- HTTP: `POST /` with `X-Amz-Target: CodeConnections_20231201.GetSyncConfiguration`
- CLI: `aws codeconnections get-sync-configuration`
- boto3: `get_sync_configuration` (client `codeconnections`)
- IAM actions: `codeconnections:GetSyncConfiguration`, `codestar-connections:GetSyncConfiguration`

Request (`GetSyncConfigurationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SyncType` | [SyncConfigurationType](shapes-1.md#syncconfigurationtype) | yes |  | The sync type for the sync configuration for which you want to retrieve information. |
| `ResourceName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\\-]*$` | The name of the Amazon Web Services resource for the sync configuration for which you want to retrieve information. |

Response (`GetSyncConfigurationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SyncConfiguration` | [SyncConfiguration](shapes-1.md#syncconfiguration) |  | The details about the sync configuration for which you want to retrieve information. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListConnections`

- Lists the connections associated with your account.
- HTTP: `POST /` with `X-Amz-Target: CodeConnections_20231201.ListConnections`
- CLI: `aws codeconnections list-connections`
- boto3: `list_connections` (client `codeconnections`)
- IAM actions: `codeconnections:ListConnections`, `codestar-connections:ListConnections`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListConnectionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HostArnFilter` | string | no | length 0..256; pattern `^arn:aws(-[\w]+)*:(codestar-connections\|codeconnections):.+:[0-9]{12}:host\/.+$` | Filters the list of connections to those associated with a specified host. |
| `ProviderTypeFilter` | [ProviderType](shapes-1.md#providertype) | no |  | Filters the list of connections to those associated with a specified provider, such as Bitbucket. |
| `MaxResults` | integer | no | range 0..100; model default `0` | The maximum number of results to return in a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no | length 1..2048; pattern `^.*$` | The token that was returned from the previous `ListConnections` call, which can be used to return the next set of connections in the list. |

Response (`ListConnectionsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Connections` | list<[Connection](shapes-1.md#connection)> |  | A list of connections and the details for each connection, such as status, owner, and provider type. |
| `NextToken` | string | length 1..2048; pattern `^.*$` | A token that can be used in the next `ListConnections` call. To view all items in the list, continue to call this operation with each subsequent token until no more `nextToken` values are returned. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `ListHosts`

- Lists the hosts associated with your account.
- HTTP: `POST /` with `X-Amz-Target: CodeConnections_20231201.ListHosts`
- CLI: `aws codeconnections list-hosts`
- boto3: `list_hosts` (client `codeconnections`)
- IAM actions: `codeconnections:ListHosts`, `codestar-connections:ListHosts`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListHostsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 0..100; model default `0` | The maximum number of results to return in a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `NextToken` | string | no | length 1..2048; pattern `^.*$` | The token that was returned from the previous `ListHosts` call, which can be used to return the next set of hosts in the list. |

Response (`ListHostsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Hosts` | list<[Host](shapes-1.md#host)> |  | A list of hosts and the details for each host, such as status, endpoint, and provider type. |
| `NextToken` | string | length 1..2048; pattern `^.*$` | A token that can be used in the next `ListHosts` call. To view all items in the list, continue to call this operation with each subsequent token until no more `nextToken` values are returned. |

### `ListRepositoryLinks`

- Lists the repository links created for connections in your account.
- HTTP: `POST /` with `X-Amz-Target: CodeConnections_20231201.ListRepositoryLinks`
- CLI: `aws codeconnections list-repository-links`
- boto3: `list_repository_links` (client `codeconnections`)
- IAM actions: `codeconnections:ListRepositoryLinks`, `codestar-connections:ListRepositoryLinks`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListRepositoryLinksInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 0..100; model default `0` | A non-zero, non-negative integer used to limit the number of returned results. |
| `NextToken` | string | no | length 1..2048; pattern `^.*$` | An enumeration token that, when provided in a request, returns the next batch of the results. |

Response (`ListRepositoryLinksOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RepositoryLinks` | list<[RepositoryLinkInfo](shapes-1.md#repositorylinkinfo)> |  | Lists the repository links called by the list repository links operation. |
| `NextToken` | string | length 1..2048; pattern `^.*$` | An enumeration token that allows the operation to batch the results of the operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListRepositorySyncDefinitions`

- Lists the repository sync definitions for repository links in your account.
- HTTP: `POST /` with `X-Amz-Target: CodeConnections_20231201.ListRepositorySyncDefinitions`
- CLI: `aws codeconnections list-repository-sync-definitions`
- boto3: `list_repository_sync_definitions` (client `codeconnections`)
- IAM actions: `codeconnections:ListRepositorySyncDefinitions`, `codestar-connections:ListRepositorySyncDefinitions`

Request (`ListRepositorySyncDefinitionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RepositoryLinkId` | string | yes | pattern `^[0-9a-fA-F]{8}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{12}$` | The ID of the repository link for the sync definition for which you want to retrieve information. |
| `SyncType` | [SyncConfigurationType](shapes-1.md#syncconfigurationtype) | yes |  | The sync type of the repository link for the the sync definition for which you want to retrieve information. |

Response (`ListRepositorySyncDefinitionsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RepositorySyncDefinitions` | list<[RepositorySyncDefinition](shapes-1.md#repositorysyncdefinition)> |  | The list of repository sync definitions returned by the request. A `RepositorySyncDefinition` is a mapping from a repository branch to all the Amazon Web Services resources that are being synced from that branch. |
| `NextToken` | string | length 1..2048; pattern `^.*$` | An enumeration token that, when provided in a request, returns the next batch of the results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListSyncConfigurations`

- Returns a list of sync configurations for a specified repository.
- HTTP: `POST /` with `X-Amz-Target: CodeConnections_20231201.ListSyncConfigurations`
- CLI: `aws codeconnections list-sync-configurations`
- boto3: `list_sync_configurations` (client `codeconnections`)
- IAM actions: `codeconnections:ListSyncConfigurations`, `codestar-connections:ListSyncConfigurations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListSyncConfigurationsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxResults` | integer | no | range 0..100; model default `0` | A non-zero, non-negative integer used to limit the number of returned results. |
| `NextToken` | string | no | length 1..2048; pattern `^.*$` | An enumeration token that allows the operation to batch the results of the operation. |
| `RepositoryLinkId` | string | yes | pattern `^[0-9a-fA-F]{8}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{12}$` | The ID of the repository link for the requested list of sync configurations. |
| `SyncType` | [SyncConfigurationType](shapes-1.md#syncconfigurationtype) | yes |  | The sync type for the requested list of sync configurations. |

Response (`ListSyncConfigurationsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SyncConfigurations` | list<[SyncConfiguration](shapes-1.md#syncconfiguration)> |  | The list of repository sync definitions returned by the request. |
| `NextToken` | string | length 1..2048; pattern `^.*$` | An enumeration token that allows the operation to batch the next results of the operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListTagsForResource`

- Gets the set of key-value pairs (metadata) that are used to manage the resource.
- HTTP: `POST /` with `X-Amz-Target: CodeConnections_20231201.ListTagsForResource`
- CLI: `aws codeconnections list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `codeconnections`)
- IAM actions: `codeconnections:ListTagsForResource`, `codestar-connections:ListTagsForResource`

Request (`ListTagsForResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1011; pattern `^arn:aws(-[\w]+)*:.+:.+:[0-9]{12}:.+$` | The Amazon Resource Name (ARN) of the resource for which you want to get information about tags, if any. |

Response (`ListTagsForResourceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> | length 0..200 | A list of tag key and value pairs associated with the specified resource. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `TagResource`

- Adds to or modifies the tags of the given resource. Tags are metadata that can be used to manage a resource.
- HTTP: `POST /` with `X-Amz-Target: CodeConnections_20231201.TagResource`
- CLI: `aws codeconnections tag-resource`
- boto3: `tag_resource` (client `codeconnections`)
- IAM actions: `codeconnections:TagResource`, `codestar-connections:TagResource`

Request (`TagResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1011; pattern `^arn:aws(-[\w]+)*:.+:.+:[0-9]{12}:.+$` | The Amazon Resource Name (ARN) of the resource to which you want to add or update tags. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..200 | The tags you want to modify or add to the resource. |

Response (`TagResourceOutput`):

(no members)

Errors: [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UntagResource`

- Removes tags from an Amazon Web Services resource.
- HTTP: `POST /` with `X-Amz-Target: CodeConnections_20231201.UntagResource`
- CLI: `aws codeconnections untag-resource`
- boto3: `untag_resource` (client `codeconnections`)
- IAM actions: `codeconnections:UntagResource`, `codestar-connections:UntagResource`

Request (`UntagResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 1..1011; pattern `^arn:aws(-[\w]+)*:.+:.+:[0-9]{12}:.+$` | The Amazon Resource Name (ARN) of the resource to remove tags from. |
| `TagKeys` | list<string> | yes | length 0..200 | The list of keys for the tags to be removed from the resource. |

Response (`UntagResourceOutput`):

(no members)

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateHost`

- Updates a specified host with the provided configurations.
- HTTP: `POST /` with `X-Amz-Target: CodeConnections_20231201.UpdateHost`
- CLI: `aws codeconnections update-host`
- boto3: `update_host` (client `codeconnections`)
- IAM actions: `codeconnections:UpdateHost`, `codestar-connections:UpdateHost`

Request (`UpdateHostInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HostArn` | string | yes | length 0..256; pattern `^arn:aws(-[\w]+)*:(codestar-connections\|codeconnections):.+:[0-9]{12}:host\/.+$` | The Amazon Resource Name (ARN) of the host to be updated. |
| `ProviderEndpoint` | string | no | length 1..512; pattern `.*` | The URL or endpoint of the host to be updated. |
| `VpcConfiguration` | [VpcConfiguration](shapes-1.md#vpcconfiguration) | no |  | The VPC configuration of the host to be updated. A VPC must be configured and the infrastructure to be represented by the host must already be connected to the VPC. |

Response (`UpdateHostOutput`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-1.md#resourceunavailableexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `UpdateRepositoryLink`

- Updates the association between your connection and a specified external Git repository. A repository link allows Git sync to monitor and sync changes to files in a specified Git repository.
- HTTP: `POST /` with `X-Amz-Target: CodeConnections_20231201.UpdateRepositoryLink`
- CLI: `aws codeconnections update-repository-link`
- boto3: `update_repository_link` (client `codeconnections`)
- IAM actions: `codeconnections:PassConnection`, `codeconnections:UpdateRepositoryLink`, `codeconnections:UseConnection`, `codestar-connections:PassConnection`, `codestar-connections:UpdateRepositoryLink`, `codestar-connections:UseConnection`

Request (`UpdateRepositoryLinkInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectionArn` | string | no | length 0..256; pattern `^arn:aws(-[\w]+)*:(codestar-connections\|codeconnections):[a-z0-9\-]+:[0-9]{12}:connection\/[\w\-]+$` | The Amazon Resource Name (ARN) of the connection for the repository link to be updated. The updated connection ARN must have the same providerType (such as GitHub) as the original connection ARN for the repo link. |
| `EncryptionKeyArn` | string | no | length 1..1024; pattern `^arn:aws(-[\w]+)*:kms:[a-z\-0-9]+:\d{12}:key/[a-zA-Z0-9\-]+$` | The Amazon Resource Name (ARN) of the encryption key for the repository link to be updated. |
| `RepositoryLinkId` | string | yes | pattern `^[0-9a-fA-F]{8}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{12}$` | The ID of the repository link to be updated. |

Response (`UpdateRepositoryLinkOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RepositoryLinkInfo` | [RepositoryLinkInfo](shapes-1.md#repositorylinkinfo) |  | Information about the repository link to be updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConditionalCheckFailedException`](shapes-1.md#conditionalcheckfailedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UpdateOutOfSyncException`](shapes-1.md#updateoutofsyncexception)

### `UpdateSyncBlocker`

- Allows you to update the status of a sync blocker, resolving the blocker and allowing syncing to continue.
- HTTP: `POST /` with `X-Amz-Target: CodeConnections_20231201.UpdateSyncBlocker`
- CLI: `aws codeconnections update-sync-blocker`
- boto3: `update_sync_blocker` (client `codeconnections`)
- IAM actions: `codeconnections:UpdateSyncBlocker`, `codestar-connections:UpdateSyncBlocker`

Request (`UpdateSyncBlockerInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..50 | The ID of the sync blocker to be updated. |
| `SyncType` | [SyncConfigurationType](shapes-1.md#syncconfigurationtype) | yes |  | The sync type of the sync blocker to be updated. |
| `ResourceName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\\-]*$` | The name of the resource for the sync blocker to be updated. |
| `ResolvedReason` | string | yes | length 1..250 | The reason for resolving the sync blocker. |

Response (`UpdateSyncBlockerOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourceName` | string | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\\-]*$` | The resource name for the sync blocker. |
| `ParentResourceName` | string | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\\-]*$` | The parent resource name for the sync blocker. |
| `SyncBlocker` | [SyncBlocker](shapes-1.md#syncblocker) |  | Information about the sync blocker to be updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`RetryLatestCommitFailedException`](shapes-1.md#retrylatestcommitfailedexception), [`SyncBlockerDoesNotExistException`](shapes-1.md#syncblockerdoesnotexistexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `UpdateSyncConfiguration`

- Updates the sync configuration for your connection and a specified external Git repository.
- HTTP: `POST /` with `X-Amz-Target: CodeConnections_20231201.UpdateSyncConfiguration`
- CLI: `aws codeconnections update-sync-configuration`
- boto3: `update_sync_configuration` (client `codeconnections`)
- IAM actions: `codeconnections:PassRepository`, `codeconnections:UpdateSyncConfiguration`, `codestar-connections:PassRepository`, `codestar-connections:UpdateSyncConfiguration`, `iam:PassRole`

Request (`UpdateSyncConfigurationInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Branch` | string | no | length 1..255; pattern `^.*$` | The branch for the sync configuration to be updated. |
| `ConfigFile` | string | no |  | The configuration file for the sync configuration to be updated. |
| `RepositoryLinkId` | string | no | pattern `^[0-9a-fA-F]{8}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{12}$` | The ID of the repository link for the sync configuration to be updated. |
| `ResourceName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\\-]*$` | The name of the Amazon Web Services resource for the sync configuration to be updated. |
| `RoleArn` | string | no | length 1..1024; pattern `^arn:aws(-[\w]+)*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM role for the sync configuration to be updated. |
| `SyncType` | [SyncConfigurationType](shapes-1.md#syncconfigurationtype) | yes |  | The sync type for the sync configuration to be updated. |
| `PublishDeploymentStatus` | [PublishDeploymentStatus](shapes-1.md#publishdeploymentstatus) | no |  | Whether to enable or disable publishing of deployment status to source providers. |
| `TriggerResourceUpdateOn` | [TriggerResourceUpdateOn](shapes-1.md#triggerresourceupdateon) | no |  | When to trigger Git sync to begin the stack update. |
| `PullRequestComment` | [PullRequestComment](shapes-1.md#pullrequestcomment) | no |  | TA toggle that specifies whether to enable or disable pull request comments for the sync configuration to be updated. |

Response (`UpdateSyncConfigurationOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SyncConfiguration` | [SyncConfiguration](shapes-1.md#syncconfiguration) |  | The information returned for the sync configuration to be updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UpdateOutOfSyncException`](shapes-1.md#updateoutofsyncexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codeconnections/service/2023-12-01/codeconnections-2023-12-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codeconnections.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/codeconnections/2023-12-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/codeconnections/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
