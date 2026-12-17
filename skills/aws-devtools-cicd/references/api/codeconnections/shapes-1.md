---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codeconnections/service/2023-12-01/codeconnections-2023-12-01.json
---

# AWS CodeConnections data types (codeconnections)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `codeconnections`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codeconnections/service/2023-12-01/codeconnections-2023-12-01.json#L82-L92 (shape `BlockerType`, lines 82-92 of the model file, verbatim):

```json
    "com.amazonaws.codeconnections#BlockerType": {
      "type": "enum",
      "members": {
        "AUTOMATED": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "AUTOMATED"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..600 |  |

### BlockerStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `RESOLVED` |  |

### BlockerType

- Kind: enum

| Value | Description |
|---|---|
| `AUTOMATED` |  |

### ConcurrentModificationException

- Kind: structure (error, client, HTTP 409)
- Exception thrown as a result of concurrent modification to an application. For example, two individuals attempting to edit the same application at the same time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..600 |  |

### ConditionalCheckFailedException

- Kind: structure (error, client, HTTP 409)
- The conditional check failed. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..600 |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- Two conflicting operations have been made on the same resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..600 |  |

### Connection

- Kind: structure
- A resource that is used to connect third-party source providers with services like CodePipeline.<br>Note: A connection created through CloudFormation, the CLI, or the SDK is in `PENDING` status by default. You can make its status `AVAILABLE` by updating the connection in the console.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectionName` | string | no | length 1..32; pattern `^[\s\S]*$` | The name of the connection. Connection names must be unique in an Amazon Web Services account. |
| `ConnectionArn` | string | no | length 0..256; pattern `^arn:aws(-[\w]+)*:(codestar-connections\|codeconnections):[a-z0-9\-]+:[0-9]{12}:connection\/[\w\-]+$` | The Amazon Resource Name (ARN) of the connection. The ARN is used as the connection reference when the connection is shared between Amazon Web Services services.<br>Note:<br>The ARN is never reused if the connection is deleted. |
| `ProviderType` | [ProviderType](shapes-1.md#providertype) | no |  | The name of the external provider where your third-party code repository is configured. |
| `OwnerAccountId` | string | no | length 12..12; pattern `^[0-9]{12}$` | The identifier of the external provider where your third-party code repository is configured. For Bitbucket, this is the account ID of the owner of the Bitbucket repository. |
| `ConnectionStatus` | [ConnectionStatus](shapes-1.md#connectionstatus) | no |  | The current status of the connection. |
| `HostArn` | string | no | length 0..256; pattern `^arn:aws(-[\w]+)*:(codestar-connections\|codeconnections):.+:[0-9]{12}:host\/.+$` | The Amazon Resource Name (ARN) of the host associated with the connection. |
| `ProviderEndpoint` | string | no | length 1..512; pattern `.*` | The endpoint of the ghe.com tenant where your organization resides. This value is populated only for a connection with a `ProviderType` of `GitHubEnterpriseCloudDataResidency`. It is empty for all other provider types. |

### ConnectionStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `AVAILABLE` |  |
| `ERROR` |  |

### Host

- Kind: structure
- A resource that represents the infrastructure where a third-party provider is installed. The host is used when you create connections to an installed third-party provider type, such as GitHub Enterprise Server. You create one host for all connections to that provider.<br>Note:<br>A host created through the CLI or the SDK is in `PENDING` status by default. You can make its status `AVAILABLE` by setting up the host in the console.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..64; pattern `.*` | The name of the host. |
| `HostArn` | string | no | length 0..256; pattern `^arn:aws(-[\w]+)*:(codestar-connections\|codeconnections):.+:[0-9]{12}:host\/.+$` | The Amazon Resource Name (ARN) of the host. |
| `ProviderType` | [ProviderType](shapes-1.md#providertype) | no |  | The name of the installed provider to be associated with your connection. The host resource represents the infrastructure where your provider type is installed. The valid provider type is GitHub Enterprise Server. |
| `ProviderEndpoint` | string | no | length 1..512; pattern `.*` | The endpoint of the infrastructure where your provider type is installed. |
| `VpcConfiguration` | [VpcConfiguration](shapes-1.md#vpcconfiguration) | no |  | The VPC configuration provisioned for the host. |
| `Status` | string | no | length 1..64; pattern `.*` | The status of the host, such as PENDING, AVAILABLE, VPC_CONFIG_DELETING, VPC_CONFIG_INITIALIZING, and VPC_CONFIG_FAILED_INITIALIZATION. |
| `StatusMessage` | string | no |  | The status description for the host. |

### InternalServerException

- Kind: structure (error, server, HTTP 503)
- Received an internal server exception. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..600 |  |

### InvalidInputException

- Kind: structure (error, client, HTTP 400)
- The input is not valid. Verify that the action is typed correctly.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..600 |  |

### LimitExceededException

- Kind: structure (error, client, HTTP 429)
- Exceeded the maximum limit for connections.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..600 |  |

### ProviderType

- Kind: enum

| Value | Description |
|---|---|
| `Bitbucket` |  |
| `GitHub` |  |
| `GitHubEnterpriseServer` |  |
| `GitLab` |  |
| `GitLabSelfManaged` |  |
| `AzureDevOps` |  |
| `GitHubEnterpriseCloudDataResidency` |  |

### PublishDeploymentStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### PullRequestComment

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### RepositoryLinkInfo

- Kind: structure
- Information about the repository link resource, such as the repository link ARN, the associated connection ARN, encryption key ARN, and owner ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectionArn` | string | yes | length 0..256; pattern `^arn:aws(-[\w]+)*:(codestar-connections\|codeconnections):[a-z0-9\-]+:[0-9]{12}:connection\/[\w\-]+$` | The Amazon Resource Name (ARN) of the connection associated with the repository link. |
| `EncryptionKeyArn` | string | no | length 1..1024; pattern `^arn:aws(-[\w]+)*:kms:[a-z\-0-9]+:\d{12}:key/[a-zA-Z0-9\-]+$` | The Amazon Resource Name (ARN) of the encryption key for the repository associated with the repository link. |
| `OwnerId` | string | yes | length 1..255; pattern `^.*$` | The owner ID for the repository associated with the repository link, such as the owner ID in GitHub. |
| `ProviderType` | [ProviderType](shapes-1.md#providertype) | yes |  | The provider type for the connection, such as GitHub, associated with the repository link. |
| `RepositoryLinkArn` | string | yes | pattern `^arn:aws(?:-[a-z]+)*:(codestar-connections\|codeconnections):[a-z\-0-9]+:\d{12}:repository-link\/[a-zA-Z0-9\-:/]+$` | The Amazon Resource Name (ARN) of the repository link. |
| `RepositoryLinkId` | string | yes | pattern `^[0-9a-fA-F]{8}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{12}$` | The ID of the repository link. |
| `RepositoryName` | string | yes | length 1..128; pattern `^.*$` | The name of the repository associated with the repository link. |

### RepositorySyncAttempt

- Kind: structure
- Information about a repository sync attempt for a repository with a sync configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartedAt` | timestamp | yes |  | The start time of a specific sync attempt. |
| `Status` | [RepositorySyncStatus](shapes-1.md#repositorysyncstatus) | yes |  | The status of a specific sync attempt. The following are valid statuses:<br>- INITIATED - A repository sync attempt has been created and will begin soon.<br>- IN_PROGRESS - A repository sync attempt has started and work is being done to reconcile the branch.<br>- SUCCEEDED - The repository sync attempt has completed successfully.<br>- FAILED - The repository sync attempt has failed.<br>- QUEUED - The repository sync attempt didn't execute and was queued. |
| `Events` | list<[RepositorySyncEvent](shapes-1.md#repositorysyncevent)> | yes |  | The events associated with a specific sync attempt. |

### RepositorySyncDefinition

- Kind: structure
- The definition for a repository with a sync configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Branch` | string | yes | length 1..255; pattern `^.*$` | The branch specified for a repository sync definition. |
| `Directory` | string | yes |  | The configuration file for a repository sync definition. This value comes from creating or updating the `config-file` field of a `sync-configuration`. |
| `Parent` | string | yes |  | The parent resource specified for a repository sync definition. |
| `Target` | string | yes |  | The target resource specified for a repository sync definition. In some cases, such as CFN_STACK_SYNC, the parent and target resource are the same. |

### RepositorySyncEvent

- Kind: structure
- Information about a repository sync event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Event` | string | yes |  | A description of a repository sync event. |
| `ExternalId` | string | no |  | The ID for a repository sync event. |
| `Time` | timestamp | yes |  | The time that a repository sync event occurred. |
| `Type` | string | yes |  | The event type for a repository sync event. |

### RepositorySyncStatus

- Kind: enum

| Value | Description |
|---|---|
| `FAILED` |  |
| `INITIATED` |  |
| `IN_PROGRESS` |  |
| `SUCCEEDED` |  |
| `QUEUED` |  |

### ResourceAlreadyExistsException

- Kind: structure (error, client, HTTP 409)
- Unable to create resource. Resource already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..600 |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- Resource not found. Verify the connection resource ARN and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..600 |  |

### ResourceSyncAttempt

- Kind: structure
- Information about a resource sync attempt.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Events` | list<[ResourceSyncEvent](shapes-1.md#resourcesyncevent)> | yes |  | The events related to a resource sync attempt. |
| `InitialRevision` | [Revision](shapes-1.md#revision) | yes |  | The current state of the resource as defined in the resource's `config-file` in the linked repository. |
| `StartedAt` | timestamp | yes |  | The start time for a resource sync attempt. |
| `Status` | [ResourceSyncStatus](shapes-1.md#resourcesyncstatus) | yes |  | The status for a resource sync attempt. The follow are valid statuses:<br>- SYNC-INITIATED - A resource sync attempt has been created and will begin soon.<br>- SYNCING - Syncing has started and work is being done to reconcile state.<br>- SYNCED - Syncing has completed successfully.<br>- SYNC_FAILED - A resource sync attempt has failed. |
| `TargetRevision` | [Revision](shapes-1.md#revision) | yes |  | The desired state of the resource as defined in the resource's `config-file` in the linked repository. Git sync attempts to update the resource to this state. |
| `Target` | string | yes |  | The name of the Amazon Web Services resource that is attempted to be synchronized. |

### ResourceSyncEvent

- Kind: structure
- Information about a resource sync event for the resource associated with a sync configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Event` | string | yes |  | The event for a resource sync event. |
| `ExternalId` | string | no |  | The ID for a resource sync event. |
| `Time` | timestamp | yes |  | The time that a resource sync event occurred. |
| `Type` | string | yes |  | The type of resource sync event. |

### ResourceSyncStatus

- Kind: enum

| Value | Description |
|---|---|
| `FAILED` |  |
| `INITIATED` |  |
| `IN_PROGRESS` |  |
| `SUCCEEDED` |  |

### ResourceUnavailableException

- Kind: structure (error, client, HTTP 400)
- Resource not found. Verify the ARN for the host resource and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..600 |  |

### RetryLatestCommitFailedException

- Kind: structure (error, server, HTTP 503)
- Retrying the latest commit failed. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..600 |  |

### Revision

- Kind: structure
- Information about the revision for a specific sync event, such as the branch, owner ID, and name of the repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Branch` | string | yes | length 1..255; pattern `^.*$` | The branch name for a specific revision. |
| `Directory` | string | yes |  | The directory, if any, for a specific revision. |
| `OwnerId` | string | yes | length 1..255; pattern `^.*$` | The owner ID for a specific revision, such as the GitHub owner ID for a GitHub repository. |
| `RepositoryName` | string | yes | length 1..128; pattern `^.*$` | The repository name for a specific revision. |
| `ProviderType` | [ProviderType](shapes-1.md#providertype) | yes |  | The provider type for a revision, such as GitHub. |
| `Sha` | string | yes | length 1..255 | The SHA, such as the commit ID, for a specific revision. |

### SyncBlocker

- Kind: structure
- Information about a blocker for a sync event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..50 | The ID for a specific sync blocker. |
| `Type` | [BlockerType](shapes-1.md#blockertype) | yes |  | The sync blocker type. |
| `Status` | [BlockerStatus](shapes-1.md#blockerstatus) | yes |  | The status for a specific sync blocker. |
| `CreatedReason` | string | yes |  | The provided reason for a specific sync blocker. |
| `CreatedAt` | timestamp | yes |  | The creation time for a specific sync blocker. |
| `Contexts` | list<[SyncBlockerContext](shapes-1.md#syncblockercontext)> | no |  | The contexts for a specific sync blocker. |
| `ResolvedReason` | string | no | length 1..250 | The resolved reason for a specific sync blocker. |
| `ResolvedAt` | timestamp | no |  | The time that a specific sync blocker was resolved. |

### SyncBlockerContext

- Kind: structure
- The context for a specific sync blocker.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes |  | The key provided for a context key-value pair for a specific sync blocker. |
| `Value` | string | yes |  | The value provided for a context key-value pair for a specific sync blocker. |

### SyncBlockerDoesNotExistException

- Kind: structure (error, client, HTTP 404)
- Unable to continue. The sync blocker does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..600 |  |

### SyncBlockerSummary

- Kind: structure
- A summary for sync blockers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\\-]*$` | The resource name for sync blocker summary. |
| `ParentResourceName` | string | no | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\\-]*$` | The parent resource name for a sync blocker summary. |
| `LatestBlockers` | list<[SyncBlocker](shapes-1.md#syncblocker)> | no |  | The latest events for a sync blocker summary. |

### SyncConfiguration

- Kind: structure
- Information, such as repository, branch, provider, and resource names for a specific sync configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Branch` | string | yes | length 1..255; pattern `^.*$` | The branch associated with a specific sync configuration. |
| `ConfigFile` | string | no |  | The file path to the configuration file associated with a specific sync configuration. The path should point to an actual file in the sync configurations linked repository. |
| `OwnerId` | string | yes | length 1..255; pattern `^.*$` | The owner ID for the repository associated with a specific sync configuration, such as the owner ID in GitHub. |
| `ProviderType` | [ProviderType](shapes-1.md#providertype) | yes |  | The connection provider type associated with a specific sync configuration, such as GitHub. |
| `RepositoryLinkId` | string | yes | pattern `^[0-9a-fA-F]{8}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{4}\b-[0-9a-fA-F]{12}$` | The ID of the repository link associated with a specific sync configuration. |
| `RepositoryName` | string | yes | length 1..128; pattern `^.*$` | The name of the repository associated with a specific sync configuration. |
| `ResourceName` | string | yes | length 1..100; pattern `^[0-9A-Za-z]+[0-9A-Za-z_\\-]*$` | The name of the connection resource associated with a specific sync configuration. |
| `RoleArn` | string | yes | length 1..1024; pattern `^arn:aws(-[\w]+)*:iam::\d{12}:role/[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role associated with a specific sync configuration. |
| `SyncType` | [SyncConfigurationType](shapes-1.md#syncconfigurationtype) | yes |  | The type of sync for a specific sync configuration. |
| `PublishDeploymentStatus` | [PublishDeploymentStatus](shapes-1.md#publishdeploymentstatus) | no |  | Whether to enable or disable publishing of deployment status to source providers. |
| `TriggerResourceUpdateOn` | [TriggerResourceUpdateOn](shapes-1.md#triggerresourceupdateon) | no |  | When to trigger Git sync to begin the stack update. |
| `PullRequestComment` | [PullRequestComment](shapes-1.md#pullrequestcomment) | no |  | A toggle that specifies whether to enable or disable pull request comments for the sync configuration to be created. |

### SyncConfigurationStillExistsException

- Kind: structure (error, client, HTTP 409)
- Unable to continue. The sync blocker still exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..600 |  |

### SyncConfigurationType

- Kind: enum

| Value | Description |
|---|---|
| `CFN_STACK_SYNC` |  |

### Tag

- Kind: structure
- A tag is a key-value pair that is used to manage the resource.<br>This tag is available for use by Amazon Web Services services that support tags.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `.*` | The tag's key. |
| `Value` | string | yes | length 0..256; pattern `.*` | The tag's value. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..600 |  |

### TriggerResourceUpdateOn

- Kind: enum

| Value | Description |
|---|---|
| `ANY_CHANGE` |  |
| `FILE_CHANGE` |  |

### UnsupportedOperationException

- Kind: structure (error, client, HTTP 400)
- The operation is not supported. Check the connection status and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..600 |  |

### UnsupportedProviderTypeException

- Kind: structure (error, client, HTTP 400)
- The specified provider type is not supported for connections.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..600 |  |

### UpdateOutOfSyncException

- Kind: structure (error, client, HTTP 409)
- The update is out of sync. Try syncing again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 0..600 |  |

### VpcConfiguration

- Kind: structure
- The VPC configuration provisioned for the host.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcId` | string | yes | length 12..21; pattern `^vpc-\w{8}(\w{9})?$` | The ID of the Amazon VPC connected to the infrastructure where your provider type is installed. |
| `SubnetIds` | list<string> | yes | length 1..10 | The ID of the subnet or subnets associated with the Amazon VPC connected to the infrastructure where your provider type is installed. |
| `SecurityGroupIds` | list<string> | yes | length 1..10 | The ID of the security group or security groups associated with the Amazon VPC connected to the infrastructure where your provider type is installed. |
| `TlsCertificate` | string | no | length 1..16384; pattern `^[\s\S]*$` | The value of the Transport Layer Security (TLS) certificate associated with the infrastructure where your provider type is installed. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codeconnections/service/2023-12-01/codeconnections-2023-12-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
