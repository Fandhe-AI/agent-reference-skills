---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/backup-external/service/2026-01-01/backup-external-2026-01-01.json
---

# AWS Backup External operations (backup-external)

## Signature / Usage

Operations of `backup-external` (sdkId `Backup External`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociateDisk`, built from the `smithy.api#http` trait; no values or body.

```http
POST /appliances/appliance/{ApplianceArn}/node/{NodeArn}/associate-disk HTTP/1.1
```

## Options / Props

### `AssociateDisk`

- Associates a disk with the specified appliance node for data or metadata storage.
- HTTP: `POST /appliances/appliance/{ApplianceArn}/node/{NodeArn}/associate-disk` (success 201)
- CLI: `aws backup-external associate-disk`
- boto3: `associate_disk` (client `backup-external`)
- IAM actions: not listed in the Service Authorization Reference

Request (`AssociateDiskInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplianceArn` | string | uri | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the appliance. |
| `NodeArn` | string | uri | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance-node:[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the appliance node. |
| `DiskIdentifier` | string | body | yes |  | The identifier of the disk attached to the appliance node. |
| `DiskType` | [DiskType](shapes-1.md#disktype) | body | yes |  | The type of storage provided by the disk. |

Response (`AssociateDiskOutput`):

(no members)

### `CreateAppliance`

- Creates an appliance with the specified network configuration and returns its activation information.
- HTTP: `POST /appliances/appliance` (success 201)
- CLI: `aws backup-external create-appliance`
- boto3: `create_appliance` (client `backup-external`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`CreateApplianceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplianceName` | string | body | yes |  | The name of the appliance. |
| `EnvironmentType` | [ApplianceEnvironmentType](shapes-1.md#applianceenvironmenttype) | body | yes |  | The environment in which the appliance runs. |
| `ApplianceIamRoleArn` | string | body | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:iam::[0-9]{12}:role/[a-zA-Z0-9+=,.@_/-]+$` | The Amazon Resource Name (ARN) of the AWS Identity and Access Management (IAM) role used by the appliance. |
| `NodeFaultTolerance` | integer | body | yes |  | The number of node failures that the appliance can tolerate. |
| `NetworkConfiguration` | [ApplianceNetworkConfigurationForCreate](shapes-1.md#appliancenetworkconfigurationforcreate) | body | yes |  | The network configuration of the appliance. |
| `ClientToken` | string | body | no | length 1..64; pattern `^[!-~]+$` | A unique, case-sensitive identifier that you provide to ensure that the request is idempotent. |
| `Tags` | map<string, string> | body | no | length ..200 | The tags to associate with the appliance. |

Response (`CreateApplianceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApplianceArn` | string | body | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the appliance. |
| `CreatedAt` | timestamp | body |  | The date and time that the appliance was created. |
| `Image` | string | body | sensitive | The appliance image to deploy: the Amazon Machine Image (AMI) ID for an `EC2` appliance, or the URL to download the Open Virtual Appliance (OVA) image for a `VMWARE` appliance. |
| `AwsOvaImageRootCertificateDownloadUrl` | string | body | sensitive | The URL to download the root certificate for the appliance's Open Virtual Appliance (OVA) image. |
| `ActivationToken` | string | body | sensitive | The token used to activate the appliance. |
| `ActivationTokenExpiresAt` | timestamp | body |  | The date and time that the activation token expires. |

Errors: [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception)

### `CreateResourceProvider`

- Creates a resource provider on the specified appliance with configuration for the provider and its resource targets.
- HTTP: `POST /resources/providers` (success 201)
- CLI: `aws backup-external create-resource-provider`
- boto3: `create_resource_provider` (client `backup-external`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`CreateResourceProviderInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplianceArn` | string | body | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the appliance. |
| `ClientToken` | string | body | no | length 1..64; pattern `^[!-~]+$` | A unique, case-sensitive identifier that you provide to ensure that the request is idempotent. |
| `Name` | string | body | no | length 0..64; pattern `^[\p{L}\p{Z}\p{N}_.:/=+\-@]*$` | The name of the resource provider. |
| `ProviderConfiguration` | [ResourceProviderConfiguration](shapes-1.md#resourceproviderconfiguration) | body | yes |  | The configuration of the resource provider. |
| `ProviderType` | [ResourceProviderType](shapes-1.md#resourceprovidertype) | body | yes |  | The type of resource provider. |
| `SecretConfigurationArn` | string | body | no | length 1..1024; pattern `^arn:aws[a-z0-9-]{0,30}:secretsmanager:[a-z0-9-]{1,30}:[0-9]{12}:secret:[a-zA-Z0-9/_+=.@-]{1,512}$` | The Amazon Resource Name (ARN) of the AWS Secrets Manager secret used to access the resource provider. |
| `Tags` | map<string, string> | body | no | length ..200 | The tags to associate with the resource provider. |
| `TargetConfiguration` | [ResourceTargetConfigurations](shapes-1.md#resourcetargetconfigurations) | body | yes |  | The default backup configurations for the resource provider's resource targets, by target type. |
| `TargetTagsOnCreate` | map<string, string> | body | no | length ..10 | The tags to apply when the resource provider's resource targets are created. |
| `TargetTagKeysToSync` | list<string> | body | no | length ..10 | The tag keys whose values are synchronized from external resources to their resource targets. |
| `AutoDeleteNotFoundTargetsAfterDays` | integer | body | no | range 0.. | The number of days after which resource targets with a status of `NOT_FOUND` are automatically deleted. |

Response (`CreateResourceProviderOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:resource-provider:[a-z0-9-]{1,30}/[a-z0-9]{1,36}$` | The Amazon Resource Name (ARN) of the resource provider. |

Errors: [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception)

### `DeleteAppliance`

- Deletes the specified appliance.
- HTTP: `DELETE /appliances/appliance/{ApplianceArn}` (success 200)
- CLI: `aws backup-external delete-appliance`
- boto3: `delete_appliance` (client `backup-external`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`DeleteApplianceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplianceArn` | string | uri | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the appliance. |
| `Force` | boolean | query `force` | no |  | Specifies whether to delete the appliance without waiting for the appliance to confirm the deletion. You can force deletion only when the appliance management status is `DISCONNECTED` or `DELETE_FAILED`. |

Response (`DeleteApplianceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApplianceArn` | string | body | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the appliance. |
| `ApplianceManagementStatus` | [ApplianceManagementStatus](shapes-1.md#appliancemanagementstatus) | body |  | The management status of the appliance. |

### `DeleteNode`

- Deletes the specified node from an appliance.
- HTTP: `DELETE /appliances/appliance/{ApplianceArn}/node/{NodeArn}` (success 200)
- CLI: `aws backup-external delete-node`
- boto3: `delete_node` (client `backup-external`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`DeleteNodeInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplianceArn` | string | uri | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the appliance. |
| `NodeArn` | string | uri | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance-node:[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the appliance node. |

Response (`DeleteNodeOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApplianceArn` | string | body | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the appliance. |
| `NodeArn` | string | body | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance-node:[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the appliance node. |
| `NodeManagementStatus` | [NodeManagementStatus](shapes-1.md#nodemanagementstatus) | body |  | The management status of the appliance node. |

### `DeleteResourceProvider`

- Deletes the specified resource provider.
- HTTP: `DELETE /resources/providers/{Arn}` (success 200)
- CLI: `aws backup-external delete-resource-provider`
- boto3: `delete_resource_provider` (client `backup-external`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`DeleteResourceProviderInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | uri | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:resource-provider:[a-z0-9-]{1,30}/[a-z0-9]{1,36}$` | The Amazon Resource Name (ARN) of the resource provider. |

Response (`DeleteResourceProviderOutput`):

(no members)

### `DeleteResourceTarget`

- Deletes the specified resource target.
- HTTP: `DELETE /resources/targets/{Arn}` (success 200)
- CLI: `aws backup-external delete-resource-target`
- boto3: `delete_resource_target` (client `backup-external`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`DeleteResourceTargetInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | uri | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:resource-target:[a-z0-9-]{1,30}/[a-z0-9]{1,36}$` | The Amazon Resource Name (ARN) of the resource target. |

Response (`DeleteResourceTargetOutput`):

(no members)

### `GetActivationCredentials`

- Returns activation credentials and image information for the specified appliance.
- HTTP: `GET /appliances/activation-credentials/{ApplianceArn}` (success 200)
- CLI: `aws backup-external get-activation-credentials`
- boto3: `get_activation_credentials` (client `backup-external`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`GetActivationCredentialsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplianceArn` | string | uri | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the appliance. |

Response (`GetActivationCredentialsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Image` | string | body | sensitive | The appliance image to deploy: the Amazon Machine Image (AMI) ID for an `EC2` appliance, or the URL to download the Open Virtual Appliance (OVA) image for a `VMWARE` appliance. |
| `AwsOvaImageRootCertificateDownloadUrl` | string | body | sensitive | The URL to download the root certificate for the appliance's Open Virtual Appliance (OVA) image. |
| `ActivationTokenExpiresAt` | timestamp | body |  | The date and time that the activation token expires. |
| `ActivationToken` | string | body | sensitive | The token used to activate the appliance. |

### `GetAgentDownload`

- Returns the agent installer download URL and version for the specified appliance and platform.
- HTTP: `GET /appliances/appliance/{ApplianceArn}/agent` (success 200)
- CLI: `aws backup-external get-agent-download`
- boto3: `get_agent_download` (client `backup-external`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`GetAgentDownloadInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplianceArn` | string | uri | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the appliance. |
| `Platform` | [AgentPlatform](shapes-1.md#agentplatform) | query `platform` | yes |  | The platform and installation format for the agent download. |

Response (`GetAgentDownloadOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AgentDownloadUrl` | string | body | sensitive | The URL to download the agent installer. |
| `AgentVersion` | string | body |  | The version of the agent available for download. |
| `SigningCertificateDownloadUrl` | string | body | sensitive | Public URL of the certificate that signed the installer. |
| `AgentCertificateBundleDownloadUrl` | string | body | sensitive | Presigned URL for this appliance's agent certificate bundle, passed to the agent installer. Valid for 15 minutes. |

### `GetAgentUpgradeSettings`

- Retrieves the current auto-upgrade settings for an appliance.
- HTTP: `GET /appliances/appliance/{ApplianceArn}/agent-upgrade-settings` (success 200)
- CLI: `aws backup-external get-agent-upgrade-settings`
- boto3: `get_agent_upgrade_settings` (client `backup-external`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`GetAgentUpgradeSettingsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplianceArn` | string | uri | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the appliance. |

Response (`GetAgentUpgradeSettingsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `EnableAutoUpgrade` | boolean | body |  | Specifies whether automatic agent upgrades are enabled for the appliance. |
| `StartHourUtc` | integer | body | range 0..23 |  |
| `EndHourUtc` | integer | body | range 0..23 |  |

### `GetAppliance`

- Returns the configuration and status of the specified appliance. To retrieve the nodes belonging to the appliance, use ListNodes.
- HTTP: `GET /appliances/appliance/{ApplianceArn}` (success 200)
- CLI: `aws backup-external get-appliance`
- boto3: `get_appliance` (client `backup-external`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`GetApplianceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplianceArn` | string | uri | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the appliance. |

Response (`GetApplianceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApplianceArn` | string | body | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the appliance. |
| `ApplianceName` | string | body |  | The name of the appliance. |
| `EnvironmentType` | [ApplianceEnvironmentType](shapes-1.md#applianceenvironmenttype) | body |  | The environment in which the appliance runs. |
| `ApplianceIamRoleArn` | string | body | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:iam::[0-9]{12}:role/[a-zA-Z0-9+=,.@_/-]+$` | The Amazon Resource Name (ARN) of the AWS Identity and Access Management (IAM) role used by the appliance. |
| `NodeFaultTolerance` | integer | body |  | The number of node failures that the appliance can tolerate. |
| `NetworkConfiguration` | [ApplianceNetworkConfigurationForGetAppliance](shapes-1.md#appliancenetworkconfigurationforgetappliance) | body |  | The network configuration of the appliance. |
| `ApplianceManagementStatus` | [ApplianceManagementStatus](shapes-1.md#appliancemanagementstatus) | body |  | The management status of the appliance. |
| `ApplianceOperationMode` | [ApplianceOperationMode](shapes-1.md#applianceoperationmode) | body |  | The operation mode of the appliance. |
| `HealthStatus` | [ApplianceHealthStatus](shapes-1.md#appliancehealthstatus) | body |  | The health status of the appliance. |
| `Notifications` | list<[Notification](shapes-1.md#notification)> | body | length ..50 | The notifications for the appliance. |
| `CreatedAt` | timestamp | body |  | The date and time that the appliance was created. |
| `DeletedAt` | timestamp | body |  | The date and time that the appliance was deleted. |
| `PatchedAt` | timestamp | body |  | The date and time that the appliance was last patched. |
| `SoftwareVersion` | string | body |  | The software version of the appliance. |
| `Tags` | map<string, string> | body | length ..200 | The tags associated with the resource. |

### `GetApplianceSizingRecommendation`

- Returns appliance sizing recommendations for the specified workloads and projection period.
- HTTP: `POST /appliances/sizing-recommendation` (success 200)
- CLI: `aws backup-external get-appliance-sizing-recommendation`
- boto3: `get_appliance_sizing_recommendation` (client `backup-external`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`GetApplianceSizingRecommendationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Workloads` | list<[SizingWorkload](shapes-1.md#sizingworkload)> | body | yes | length 1..500 | The workloads for which to calculate appliance sizing recommendations. |
| `ProjectionYears` | integer | body | yes | range 1..5 | The number of years for which to calculate appliance sizing projections. |
| `NodeFaultTolerance` | integer | body | no | range 1..2 | The number of node failures that the appliance can tolerate. |
| `NodeType` | [SizingNodeType](shapes-1.md#sizingnodetype) | body | yes |  | The type of appliance node to use in the sizing calculation. |

Response (`GetApplianceSizingRecommendationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Projections` | list<[SizingProjection](shapes-1.md#sizingprojection)> | body | length 1..5 | The yearly appliance sizing projections for the specified workloads. |

### `GetNode`

- Returns information about the specified appliance node.
- HTTP: `GET /appliances/appliance/{ApplianceArn}/node/{NodeArn}` (success 200)
- CLI: `aws backup-external get-node`
- boto3: `get_node` (client `backup-external`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`GetNodeInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplianceArn` | string | uri | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the appliance. |
| `NodeArn` | string | uri | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance-node:[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the appliance node. |

Response (`GetNodeOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApplianceArn` | string | body | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the appliance. |
| `NodeArn` | string | body | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance-node:[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the appliance node. |
| `IpAddress` | string | body |  | The IP address of the appliance node. |
| `EnvironmentType` | [ApplianceEnvironmentType](shapes-1.md#applianceenvironmenttype) | body |  | The environment in which the appliance runs. |
| `NodeManagementStatus` | [NodeManagementStatus](shapes-1.md#nodemanagementstatus) | body |  | The management status of the appliance node. |
| `HealthStatus` | [NodeHealthStatus](shapes-1.md#nodehealthstatus) | body |  | The health status of the appliance node. |
| `Notifications` | list<[Notification](shapes-1.md#notification)> | body | length ..50 | The notifications for the appliance node. |
| `CreatedAt` | timestamp | body |  | The date and time that the appliance node was created. |
| `DeletedAt` | timestamp | body |  | The date and time that the appliance node was deleted. |
| `SoftwareVersion` | string | body |  | The software version of the appliance node. |
| `Tags` | map<string, string> | body | length ..200 | The tags associated with the resource. |

### `GetResourceProvider`

- Returns configuration, metadata, and status information for the specified resource provider.
- HTTP: `GET /resources/providers/{Arn}` (success 200)
- CLI: `aws backup-external get-resource-provider`
- boto3: `get_resource_provider` (client `backup-external`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`GetResourceProviderInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | uri | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:resource-provider:[a-z0-9-]{1,30}/[a-z0-9]{1,36}$` | The Amazon Resource Name (ARN) of the resource provider. |

Response (`GetResourceProviderOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AgentComplianceStatus` | [ResourceProviderAgentComplianceStatus](shapes-1.md#resourceprovideragentcompliancestatus) | body |  | The compliance status of the resource provider's agent version. |
| `AgentUpgradeStatus` | [ResourceProviderAgentUpgradeStatus](shapes-1.md#resourceprovideragentupgradestatus) | body |  | The status of the resource provider's agent upgrade. |
| `AgentUpgradeStatusMessage` | string | body |  | The message describing the status of the resource provider's agent upgrade. |
| `AgentVersionCurrent` | string | body |  | The current version of the resource provider's agent. |
| `AgentVersionLatest` | string | body |  | The latest version of the agent available for the resource provider. |
| `ApplianceArn` | string | body | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the appliance. |
| `Arn` | string | body | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:resource-provider:[a-z0-9-]{1,30}/[a-z0-9]{1,36}$` | The Amazon Resource Name (ARN) of the resource provider. |
| `CreatedAt` | timestamp | body |  | The date and time that the resource provider was created. |
| `LastSyncStartedAt` | timestamp | body |  | The date and time that the resource provider's most recent synchronization started. |
| `LastSyncCompletedAt` | timestamp | body |  | The date and time that the resource provider's most recent synchronization completed. |
| `Name` | string | body | length 0..64; pattern `^[\p{L}\p{Z}\p{N}_.:/=+\-@]*$` | The name of the resource provider. |
| `ProviderConfiguration` | [ResourceProviderConfiguration](shapes-1.md#resourceproviderconfiguration) | body |  | The configuration of the resource provider. |
| `ProviderMetadata` | [ResourceProviderMetadata](shapes-1.md#resourceprovidermetadata) | body |  | The metadata describing the resource provider. |
| `ProviderType` | [ResourceProviderType](shapes-1.md#resourceprovidertype) | body |  | The type of resource provider. |
| `SecretConfigurationArn` | string | body | length 1..1024; pattern `^arn:aws[a-z0-9-]{0,30}:secretsmanager:[a-z0-9-]{1,30}:[0-9]{12}:secret:[a-zA-Z0-9/_+=.@-]{1,512}$` | The Amazon Resource Name (ARN) of the AWS Secrets Manager secret used to access the resource provider. |
| `Status` | [ResourceProviderStatus](shapes-1.md#resourceproviderstatus) | body |  | The status of the resource provider. |
| `StatusMessage` | string | body |  | The message describing the status of the resource provider. |
| `TargetConfiguration` | [ResourceTargetConfigurations](shapes-1.md#resourcetargetconfigurations) | body |  | The default backup configurations for the resource provider's resource targets, by target type. |
| `TargetTagsOnCreate` | map<string, string> | body | length ..10 | The tags to apply when the resource provider's resource targets are created. |
| `TargetTagKeysToSync` | list<string> | body | length ..10 | The tag keys whose values are synchronized from external resources to their resource targets. |
| `AutoDeleteNotFoundTargetsAfterDays` | integer | body |  | The number of days after which resource targets with a status of `NOT_FOUND` are automatically deleted. |
| `UpdatedAt` | timestamp | body |  | The date and time that the resource provider was last updated. |

### `GetResourceTarget`

- Returns configuration, metadata, and status information for the specified resource target.
- HTTP: `GET /resources/targets/{Arn}` (success 200)
- CLI: `aws backup-external get-resource-target`
- boto3: `get_resource_target` (client `backup-external`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`GetResourceTargetInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | uri | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:resource-target:[a-z0-9-]{1,30}/[a-z0-9]{1,36}$` | The Amazon Resource Name (ARN) of the resource target. |

Response (`GetResourceTargetOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | body | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:resource-target:[a-z0-9-]{1,30}/[a-z0-9]{1,36}$` | The Amazon Resource Name (ARN) of the resource target. |
| `CreatedAt` | timestamp | body |  | The date and time that the resource target was created. |
| `ExternalIdentifier` | string | body |  | The identifier of the resource target in the external system. |
| `ExternalName` | string | body |  | The name of the resource target in the external system. |
| `LastSyncedAt` | timestamp | body |  | The date and time that the resource target was last synchronized with its resource provider. |
| `Name` | string | body |  | The name of the resource target. |
| `ProviderArn` | string | body | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:resource-provider:[a-z0-9-]{1,30}/[a-z0-9]{1,36}$` | The Amazon Resource Name (ARN) of the resource target's provider. |
| `ProviderType` | [ResourceProviderType](shapes-1.md#resourceprovidertype) | body |  | The type of resource provider. |
| `Status` | [ResourceTargetStatus](shapes-1.md#resourcetargetstatus) | body |  | The status of the resource target. |
| `StatusMessage` | string | body |  | The message describing the status of the resource target. |
| `TargetConfiguration` | [ResourceTargetConfiguration](shapes-1.md#resourcetargetconfiguration) | body |  | The backup configuration for the resource target. |
| `TargetConfigurationSource` | [ResourceTargetConfigurationSource](shapes-1.md#resourcetargetconfigurationsource) | body |  | The source of the resource target's backup configuration. |
| `TargetMetadata` | [ResourceTargetMetadata](shapes-1.md#resourcetargetmetadata) | body |  | The metadata describing the resource target. |
| `TargetType` | [ResourceTargetType](shapes-1.md#resourcetargettype) | body |  | The type of resource target. |
| `UpdatedAt` | timestamp | body |  | The date and time that the resource target was last updated. |

### `ListAppliances`

- Returns a list of appliances. Use the pagination token to retrieve additional results.
- HTTP: `GET /appliances/appliance` (success 200)
- CLI: `aws backup-external list-appliances`
- boto3: `list_appliances` (client `backup-external`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Appliances`
- Read-only

Request (`ListAppliancesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single response. |
| `NextToken` | string | query `nextToken` | no | length 1..5000; pattern `^[!-~]+$` | The token returned by a previous call to retrieve the next page of results. |

Response (`ListAppliancesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Appliances` | list<[ApplianceListMember](shapes-1.md#appliancelistmember)> | body |  | The list of appliance summaries. |
| `NextToken` | string | body |  | The token to use to retrieve the next page of results. If there are no additional results, this value is not returned. |

### `ListDisks`

- Returns a list of disks attached to the specified appliance node. Use the pagination token to retrieve additional results.
- HTTP: `GET /appliances/appliance/{ApplianceArn}/node/{NodeArn}/disks` (success 200)
- CLI: `aws backup-external list-disks`
- boto3: `list_disks` (client `backup-external`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Disks`
- Read-only

Request (`ListDisksInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplianceArn` | string | uri | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the appliance. |
| `NodeArn` | string | uri | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance-node:[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the appliance node. |
| `MaxResults` | integer | query `maxResults` | no |  | The maximum number of results to return in a single response. |
| `NextToken` | string | query `nextToken` | no | length 1..5000; pattern `^[!-~]+$` | The token returned by a previous call to retrieve the next page of results. |

Response (`ListDisksOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Disks` | list<[ListDisksDiskSummary](shapes-1.md#listdisksdisksummary)> | body |  | The list of disks attached to the appliance node. |
| `NextToken` | string | body |  | The token to use to retrieve the next page of results. If there are no additional results, this value is not returned. |

### `ListNodes`

- Returns a list of nodes belonging to the specified appliance. Use the pagination token to retrieve additional results.
- HTTP: `GET /appliances/appliance/{ApplianceArn}/nodes` (success 200)
- CLI: `aws backup-external list-nodes`
- boto3: `list_nodes` (client `backup-external`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Nodes`
- Read-only

Request (`ListNodesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplianceArn` | string | uri | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the appliance. |
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single response. |
| `NextToken` | string | query `nextToken` | no | length 1..5000; pattern `^[!-~]+$` | The token returned by a previous call to retrieve the next page of results. |

Response (`ListNodesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Nodes` | list<[ApplianceNodeListMember](shapes-1.md#appliancenodelistmember)> | body |  | The list of nodes belonging to the appliance. |
| `NextToken` | string | body |  | The token to use to retrieve the next page of results. If there are no additional results, this value is not returned. |

### `ListResourceProviders`

- Returns a list of resource providers, optionally filtered by appliance or provider type. Use the pagination token to retrieve additional results.
- HTTP: `GET /resources/providers` (success 200)
- CLI: `aws backup-external list-resource-providers`
- boto3: `list_resource_providers` (client `backup-external`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Items`
- Read-only

Request (`ListResourceProvidersInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplianceArn` | string | query `applianceArn` | no | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the appliance by which to filter the results. |
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single response. |
| `NextToken` | string | query `nextToken` | no | length 1..5000; pattern `^[!-~]+$` | The token returned by a previous call to retrieve the next page of results. |
| `ResourceProviderType` | [ResourceProviderType](shapes-1.md#resourceprovidertype) | query `resourceProviderType` | no |  | The resource provider type by which to filter the results. |

Response (`ListResourceProvidersOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | The token to use to retrieve the next page of results. If there are no additional results, this value is not returned. |
| `Items` | list<[ResourceProviderListItem](shapes-1.md#resourceproviderlistitem)> | body |  | The list of resource provider summaries. |

### `ListResourceTargets`

- Returns a list of resource targets, optionally filtered by resource provider or target type. Use the pagination token to retrieve additional results.
- HTTP: `GET /resources/targets` (success 200)
- CLI: `aws backup-external list-resource-targets`
- boto3: `list_resource_targets` (client `backup-external`)
- IAM actions: not listed in the Service Authorization Reference
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`, items `Items`
- Read-only

Request (`ListResourceTargetsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single response. |
| `NextToken` | string | query `nextToken` | no | length 1..5000; pattern `^[!-~]+$` | The token returned by a previous call to retrieve the next page of results. |
| `ResourceProviderArn` | string | query `resourceProviderArn` | no | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:resource-provider:[a-z0-9-]{1,30}/[a-z0-9]{1,36}$` | The Amazon Resource Name (ARN) of the resource provider by which to filter the results. |
| `ResourceTargetType` | [ResourceTargetType](shapes-1.md#resourcetargettype) | query `resourceTargetType` | no |  | The resource target type by which to filter the results. |

Response (`ListResourceTargetsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[ResourceTargetListItem](shapes-1.md#resourcetargetlistitem)> | body |  | The list of resource target summaries. |
| `NextToken` | string | body |  | The token to use to retrieve the next page of results. If there are no additional results, this value is not returned. |

### `ListTags`

- Returns the tags associated with the specified resource.
- HTTP: `GET /tags/{ResourceArn}` (success 200)
- CLI: `aws backup-external list-tags`
- boto3: `list_tags` (client `backup-external`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`ListTagsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:[a-zA-Z0-9-]{1,32}[:/][a-zA-Z0-9_.:/-]{1,128}$` | The Amazon Resource Name (ARN) of the resource. |

Response (`ListTagsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body | length ..200 | The tags associated with the resource. |

### `PutAgentUpgradeSettings`

- Configures per-appliance daily auto-upgrade settings. When `EnableAutoUpgrade` is true, `StartHourUtc` and `EndHourUtc` are required and define the daily UTC window during which the appliance may be upgraded automatically. The upgrade fires once daily at a random time within the configured window. Validation rules: - If EnableAutoUpgrade=true, StartHourUtc and EndHourUtc MUST both be provided. - If EnableAutoUpgrade=false, StartHourUtc and EndHourUtc are ignored. - Wrap-around is supported (e.g., StartHourUtc=22, EndHourUtc=4 means 10pm-4am UTC). - Window must be ≥1 hour (StartHourUtc != EndHourUtc).
- HTTP: `PUT /appliances/appliance/{ApplianceArn}/agent-upgrade-settings` (success 200)
- CLI: `aws backup-external put-agent-upgrade-settings`
- boto3: `put_agent_upgrade_settings` (client `backup-external`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`PutAgentUpgradeSettingsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplianceArn` | string | uri | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the appliance. |
| `EnableAutoUpgrade` | boolean | body | yes |  | Specifies whether automatic agent upgrades are enabled for the appliance. |
| `StartHourUtc` | integer | body | no | range 0..23 |  |
| `EndHourUtc` | integer | body | no | range 0..23 |  |

Response (`PutAgentUpgradeSettingsOutput`):

(no members)

### `StartResourceProviderAgentUpgrade`

- Starts an agent upgrade for the specified resource provider. Returns the date and time that the upgrade started.
- HTTP: `PUT /resources/providers/{Arn}/agent-upgrade` (success 200)
- CLI: `aws backup-external start-resource-provider-agent-upgrade`
- boto3: `start_resource_provider_agent_upgrade` (client `backup-external`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`StartResourceProviderAgentUpgradeInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | uri | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:resource-provider:[a-z0-9-]{1,30}/[a-z0-9]{1,36}$` | The Amazon Resource Name (ARN) of the resource provider. |

Response (`StartResourceProviderAgentUpgradeOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `UpgradeStartedAt` | timestamp | body |  | The date and time that the resource provider's agent upgrade started. |

### `StartResourceProviderMigration`

- Starts migration of the specified resource provider to another appliance. Returns the date and time that migration started.
- HTTP: `PUT /resources/providers/{Arn}/migrate` (success 200)
- CLI: `aws backup-external start-resource-provider-migration`
- boto3: `start_resource_provider_migration` (client `backup-external`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`StartResourceProviderMigrationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | uri | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:resource-provider:[a-z0-9-]{1,30}/[a-z0-9]{1,36}$` | The Amazon Resource Name (ARN) of the resource provider. |
| `DestinationApplianceArn` | string | body | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the appliance to which the resource provider is migrated. |

Response (`StartResourceProviderMigrationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `MigrationStartedAt` | timestamp | body |  | The date and time that migration of the resource provider started. |

### `StartResourceProviderSync`

- Starts synchronization of the resource targets for the specified resource provider. Returns the date and time that synchronization started.
- HTTP: `PUT /resources/providers/{Arn}/sync` (success 200)
- CLI: `aws backup-external start-resource-provider-sync`
- boto3: `start_resource_provider_sync` (client `backup-external`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`StartResourceProviderSyncInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | uri | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:resource-provider:[a-z0-9-]{1,30}/[a-z0-9]{1,36}$` | The Amazon Resource Name (ARN) of the resource provider. |

Response (`StartResourceProviderSyncOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SyncStartedAt` | timestamp | body |  | The date and time that synchronization of the resource provider's resource targets started. |

### `TagResource`

- Adds or updates tags on the specified resource.
- HTTP: `POST /tags/{ResourceArn}/add` (success 200)
- CLI: `aws backup-external tag-resource`
- boto3: `tag_resource` (client `backup-external`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`TagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:[a-zA-Z0-9-]{1,32}[:/][a-zA-Z0-9_.:/-]{1,128}$` | The Amazon Resource Name (ARN) of the resource. |
| `Tags` | map<string, string> | body | yes | length ..200 | The tags to add or update on the resource. |

Response (`TagResourceOutput`):

(no members)

Errors: [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception)

### `UntagResource`

- Removes the specified tags from a resource.
- HTTP: `POST /tags/{ResourceArn}/remove` (success 200)
- CLI: `aws backup-external untag-resource`
- boto3: `untag_resource` (client `backup-external`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`UntagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ResourceArn` | string | uri | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:[a-zA-Z0-9-]{1,32}[:/][a-zA-Z0-9_.:/-]{1,128}$` | The Amazon Resource Name (ARN) of the resource. |
| `TagKeys` | list<string> | body | yes | length ..200 | The keys of the tags to remove from the resource. |

Response (`UntagResourceOutput`):

(no members)

### `UpdateAppliance`

- Updates the name, configuration, or operation mode of the specified appliance.
- HTTP: `PATCH /appliances/appliance/{ApplianceArn}` (success 200)
- CLI: `aws backup-external update-appliance`
- boto3: `update_appliance` (client `backup-external`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`UpdateApplianceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplianceArn` | string | uri | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the appliance. |
| `ApplianceName` | string | body | no |  | The name of the appliance. |
| `ApplianceIamRoleArn` | string | body | no | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:iam::[0-9]{12}:role/[a-zA-Z0-9+=,.@_/-]+$` | The Amazon Resource Name (ARN) of the AWS Identity and Access Management (IAM) role used by the appliance. |
| `NodeFaultTolerance` | integer | body | no |  | The number of node failures that the appliance can tolerate. |
| `NetworkConfiguration` | [ApplianceNetworkConfigurationForUpdate](shapes-1.md#appliancenetworkconfigurationforupdate) | body | no |  | The network configuration of the appliance. |
| `ApplianceOperationMode` | [ApplianceOperationModeForUpdate](shapes-1.md#applianceoperationmodeforupdate) | body | no |  | The operation mode of the appliance. |

Response (`UpdateApplianceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ApplianceArn` | string | body | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the appliance. |
| `ApplianceName` | string | body |  | The name of the appliance. |
| `ApplianceOperationMode` | [ApplianceOperationMode](shapes-1.md#applianceoperationmode) | body |  | The operation mode of the appliance. |

### `UpdateResourceProvider`

- Updates the configuration of the specified resource provider.
- HTTP: `PATCH /resources/providers/{Arn}` (success 200)
- CLI: `aws backup-external update-resource-provider`
- boto3: `update_resource_provider` (client `backup-external`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`UpdateResourceProviderInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | uri | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:resource-provider:[a-z0-9-]{1,30}/[a-z0-9]{1,36}$` | The Amazon Resource Name (ARN) of the resource provider. |
| `Name` | string | body | no | length 0..64; pattern `^[\p{L}\p{Z}\p{N}_.:/=+\-@]*$` | The name of the resource provider. |
| `ProviderConfiguration` | [ResourceProviderConfiguration](shapes-1.md#resourceproviderconfiguration) | body | no |  | The configuration of the resource provider. |
| `SecretConfigurationArn` | string | body | no | length 1..1024; pattern `^arn:aws[a-z0-9-]{0,30}:secretsmanager:[a-z0-9-]{1,30}:[0-9]{12}:secret:[a-zA-Z0-9/_+=.@-]{1,512}$` | The Amazon Resource Name (ARN) of the AWS Secrets Manager secret used to access the resource provider. |
| `TargetConfiguration` | [ResourceTargetConfigurations](shapes-1.md#resourcetargetconfigurations) | body | no |  | The default backup configurations for the resource provider's resource targets, by target type. |
| `TargetTagsOnCreate` | map<string, string> | body | no | length ..10 | The tags to apply when the resource provider's resource targets are created. |
| `TargetTagKeysToSync` | list<string> | body | no | length ..10 | The tag keys whose values are synchronized from external resources to their resource targets. |
| `AutoDeleteNotFoundTargetsAfterDays` | integer | body | no | range -1.. | The number of days after which resource targets with a status of `NOT_FOUND` are automatically deleted. Specify `-1` to disable automatic deletion. |

Response (`UpdateResourceProviderOutput`):

(no members)

### `UpdateResourceTarget`

- Updates the name or backup configuration of the specified resource target.
- HTTP: `PATCH /resources/targets/{Arn}` (success 200)
- CLI: `aws backup-external update-resource-target`
- boto3: `update_resource_target` (client `backup-external`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`UpdateResourceTargetInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Arn` | string | uri | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:resource-target:[a-z0-9-]{1,30}/[a-z0-9]{1,36}$` | The Amazon Resource Name (ARN) of the resource target. |
| `Name` | string | body | no | length 0..64; pattern `^[\p{L}\p{Z}\p{N}_.:/=+\-@]*$` | The name of the resource target. |
| `TargetConfiguration` | [ResourceTargetConfiguration](shapes-1.md#resourcetargetconfiguration) | body | no |  | The backup configuration for the resource target. |
| `TargetConfigurationSource` | [ResourceTargetConfigurationSource](shapes-1.md#resourcetargetconfigurationsource) | body | no |  | The source of the resource target's backup configuration. |

Response (`UpdateResourceTargetOutput`):

(no members)

### `VerifyNodes`

- Verifies the specified nodes, which must have a status of `PENDING_VERIFICATION`, so that they can be added to the appliance. Returns the updated management status of each node.
- HTTP: `POST /appliances/node/verify-nodes` (success 200)
- CLI: `aws backup-external verify-nodes`
- boto3: `verify_nodes` (client `backup-external`)
- IAM actions: not listed in the Service Authorization Reference

Request (`VerifyNodesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplianceArn` | string | body | yes | length ..256; pattern `^arn:aws[a-z0-9-]{0,30}:backup-external:[a-z0-9-]{1,30}:[0-9]{12}:appliance:[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the appliance. |
| `NodeArns` | list<string> | body | yes |  | The Amazon Resource Names (ARNs) of the appliance nodes to verify. |

Response (`VerifyNodesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `VerifiedNodes` | list<[VerifiedApplianceNodeListMember](shapes-1.md#verifiedappliancenodelistmember)> | body |  | The verification results for the specified appliance nodes. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/backup-external/service/2026-01-01/backup-external-2026-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/reference_policies_actions-resources-contextkeys.html (no section maps operations of this service) (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/backup-external/2026-01-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 23 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"); lists 35 action(s) for the IAM prefix `backup-external`, which the documentation does not list yet. The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- Source: https://docs.aws.amazon.com/cli/latest/reference/backup-external/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
