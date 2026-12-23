---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/amplifygen3/service/2025-09-18/amplifygen3-2025-09-18.json
---

# AWS Amplify Gen 3 data types (amplifygen3) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `amplifygen3`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/amplifygen3/service/2025-09-18/amplifygen3-2025-09-18.json#L6568-L6581 (shape `EnvironmentWebConfigSummary`, lines 6568-6581 of the model file, verbatim):

```json
    "com.amazonaws.amplifygen3#EnvironmentWebConfigSummary": {
      "type": "structure",
      "members": {
        "AccessLogConfig": {
          "target": "com.amazonaws.amplifygen3#AccessLogConfig",
          "traits": {
            "smithy.api#documentation": "<p>The access log delivery settings.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Summary of the web hosting settings for an environment.</p>"
      }
    },
```

## Options / Props

### AccessLogConfig

- Kind: structure
- The access log delivery settings for an environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchLogsConfig` | [CloudWatchLogsDeliveryConfig](shapes-1.md#cloudwatchlogsdeliveryconfig) | no |  | The Amazon CloudWatch Logs delivery settings. |
| `S3Config` | [S3DeliveryConfig](shapes-2.md#s3deliveryconfig) | no |  | The Amazon S3 delivery settings. |

### AccessLogConfigRequest

- Kind: structure
- The access log delivery settings to apply to an environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchLogsConfig` | [CloudWatchLogsDeliveryConfigRequest](shapes-1.md#cloudwatchlogsdeliveryconfigrequest) | no |  | The Amazon CloudWatch Logs delivery settings. |
| `S3Config` | [S3DeliveryConfigRequest](shapes-2.md#s3deliveryconfigrequest) | no |  | The Amazon S3 delivery settings. |

### AliasSummary

- Kind: structure
- Summary information for an alias.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AliasName` | string | yes | length 2..128; pattern `^[a-z0-9][a-z0-9-]*[a-z0-9]$` | The name of the alias. |
| `AliasArn` | string | yes | length 1..512 | The Amazon Resource Name (ARN) of the alias. |
| `Type` | [AliasType](shapes-1.md#aliastype) | yes |  | The type of the alias. |
| `Url` | string | no | length 1..2048 | The URL of the alias. |
| `RoutingConfig` | list<[RoutingConfigEntry](shapes-2.md#routingconfigentry)> | no | length 1..1 | The traffic routing configuration. |
| `CreatedAt` | timestamp | yes |  | The time at which the alias was created. The value is in ISO-8601 format. |
| `UpdatedAt` | timestamp | no |  | The time at which the alias was last updated. The value is in ISO-8601 format. |

### BranchSummary

- Kind: structure
- Summary information about a branch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BranchName` | string | yes | length 1..128; pattern `^[a-z0-9]([a-z0-9-]*[a-z0-9])?$` | The name of the branch. |
| `BranchArn` | string | yes | length 1..512; pattern `^arn:(aws\|aws-cn\|aws-us-gov):amplifygen3:[a-z0-9-]+:[0-9]{12}:app/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/environment/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/branch/[a-z0-9]([a-z0-9-]*[a-z0-9])?$` | The Amazon Resource Name (ARN) of the branch. |
| `GitBranchName` | string | no | length 1..1024 | The name of the Git branch that the branch was created for. Present only for a branch that was created for a Git branch. |
| `CreatedAt` | timestamp | yes |  | The time at which the branch was created. The value is in ISO-8601 format. |
| `SourceBranch` | [RestoreSourceBranch](shapes-2.md#restoresourcebranch) | no |  | The branch that this branch was restored from. Present only for a branch that was created by RestoreBranch. |

### DeploymentManualUploadSource

- Kind: structure
- The manually uploaded source information for a deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceUploadId` | string | yes | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The ID of the source upload. |
| `SourceType` | [SourceType](shapes-2.md#sourcetype) | yes |  | The type of source, such as source code or a prebuilt artifact. If you use PREBUILT_ARTIFACT, Amplify Gen 3 uploads your source as-is; however, when you deploy your app, Amplify Gen 3 still optimizes artifacts for performance. |

### DeploymentManualUploadSourceRequest

- Kind: structure
- The manually uploaded source information to use for a deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceUploadId` | string | yes | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The ID of the source upload. |
| `SourceType` | [SourceType](shapes-2.md#sourcetype) | yes |  | The type of source, such as source code or a prebuilt artifact. |

### DeploymentSourceConfig

- Kind: union
- The source configuration for a deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GitSource` | [DeploymentGitSource](shapes-1.md#deploymentgitsource) | no |  | The Git source information. |
| `ManualUploadSource` | [DeploymentManualUploadSource](shapes-2.md#deploymentmanualuploadsource) | no |  | The manually uploaded source information. |

### DeploymentSourceConfigRequest

- Kind: union
- The source configuration to use for a deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GitSource` | [DeploymentGitSourceRequest](shapes-1.md#deploymentgitsourcerequest) | no |  | The Git source information. |
| `ManualUploadSource` | [DeploymentManualUploadSourceRequest](shapes-2.md#deploymentmanualuploadsourcerequest) | no |  | The manually uploaded source information. |

### DeploymentSummary

- Kind: structure
- Summary information for a deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AppName` | string | no | length 1..40 | The name of the app. |
| `DeploymentId` | string | yes | length 10..10; pattern `^[a-z0-9]{10}$` | The ID of the deployment. |
| `DeploymentArn` | string | yes | length 1..512 | The Amazon Resource Name (ARN) of the deployment. |
| `EnvironmentName` | string | yes | length 1..40 | The name of the environment. |
| `Status` | [DeploymentStatus](shapes-1.md#deploymentstatus) | yes |  | The status of the deployment. |
| `SourceConfig` | [DeploymentSourceConfig](shapes-2.md#deploymentsourceconfig) | no |  | The source configuration for the deployment. |
| `Description` | string | no | length 0..256 | The description of the deployment. |
| `DomainName` | string | no | length 1..256 | The fully qualified domain name. |
| `CreatedAt` | timestamp | yes |  | The time at which the deployment was created. The value is in ISO-8601 format. |
| `StartedAt` | timestamp | no |  | The time at which processing started. The value is in ISO-8601 format. |
| `EndedAt` | timestamp | no |  | The time at which processing ended. The value is in ISO-8601 format. |
| `ExpiredAt` | timestamp | no |  | The time at which the deployment expired. The value is in ISO-8601 format. |
| `StatusReason` | string | no | length ..1000 | The reason for the status. |
| `StatusReasonCode` | [DeploymentStatusReasonCode](shapes-1.md#deploymentstatusreasoncode) | no |  | A code that identifies the reason for the status. |
| `BranchName` | string | no | length 1..128; pattern `^[a-z0-9]([a-z0-9-]*[a-z0-9])?$` | The name of the branch that the deployment ran against. |
| `BranchArn` | string | no | length 1..512; pattern `^arn:(aws\|aws-cn\|aws-us-gov):amplifygen3:[a-z0-9-]+:[0-9]{12}:app/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/environment/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/branch/[a-z0-9]([a-z0-9-]*[a-z0-9])?$` | The Amazon Resource Name (ARN) of the branch that the deployment ran against. |

### DomainAssociationAccountSummary

- Kind: structure
- Summary information for a domain association, including the app it belongs to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 4..64; pattern `^([a-z0-9]([a-z0-9-]*[a-z0-9])?\.){1,31}[a-z]{2,}$` | The fully qualified domain name. |
| `AppName` | string | yes | length 1..40 | The name of the app. |
| `DomainStatus` | [DomainAssociationStatus](shapes-1.md#domainassociationstatus) | yes |  | The status of the domain association. |
| `Routing` | [Routing](shapes-2.md#routing) | yes |  | The routing configuration for the domain. |

### DomainAssociationSummary

- Kind: structure
- Summary information for a domain association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainAssociationArn` | string | yes | length 1..512 | The Amazon Resource Name (ARN) of the domain association. |
| `DomainName` | string | yes | length 4..64; pattern `^([a-z0-9]([a-z0-9-]*[a-z0-9])?\.){1,31}[a-z]{2,}$` | The fully qualified domain name. |
| `DomainStatus` | [DomainAssociationStatus](shapes-1.md#domainassociationstatus) | yes |  | The status of the domain association. |
| `Routing` | [Routing](shapes-2.md#routing) | yes |  | The routing configuration for the domain. |

### EnvironmentSummary

- Kind: structure
- Summary information for an environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AppName` | string | yes | length 1..40 | The name of the app. |
| `EnvironmentName` | string | yes | length 1..40 | The name of the environment. |
| `EnvironmentArn` | string | yes | length 1..512 | The Amazon Resource Name (ARN) of the environment. |
| `Type` | [EnvironmentType](shapes-1.md#environmenttype) | yes |  | The type of the environment. |
| `SourceConfig` | [EnvironmentSourceConfig](shapes-1.md#environmentsourceconfig) | no |  | The source configuration for the environment. |
| `WafLogConfigs` | list<[WafLogConfig](shapes-2.md#waflogconfig)> | no | length 1..1 | A list of the environment's AWS WAF log configurations. Omitted when the environment has no WAF log configuration. |
| `Web` | [EnvironmentWebConfigSummary](shapes-2.md#environmentwebconfigsummary) | no |  | The web hosting settings for the environment. |
| `Backend` | [EnvironmentBackendSummary](shapes-1.md#environmentbackendsummary) | no |  | The backend log settings for the environment. Present only when the app has a backend. |
| `CreatedAt` | timestamp | yes |  | The time at which the environment was created. The value is in ISO-8601 format. |
| `UpdatedAt` | timestamp | no |  | The time at which the environment was last updated. The value is in ISO-8601 format. |

### EnvironmentUpdateWebConfigRequest

- Kind: structure
- The web hosting settings to update for an environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessLogConfig` | [AccessLogConfigRequest](shapes-2.md#accesslogconfigrequest) | no |  | The access log delivery settings. |
| `EnvironmentAliasConfig` | [EnvironmentAliasConfig](shapes-1.md#environmentaliasconfig) | no |  | The alias routing settings for the environment. |
| `SkewProtectionConfig` | [SkewProtectionConfig](shapes-2.md#skewprotectionconfig) | no |  | The version skew protection settings. |

### EnvironmentWebConfig

- Kind: structure
- The web hosting settings for an environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessLogConfig` | [AccessLogConfig](shapes-2.md#accesslogconfig) | no |  | The access log delivery settings. |
| `EnvironmentAliasConfig` | [EnvironmentAliasConfig](shapes-1.md#environmentaliasconfig) | no |  | The alias routing settings for the environment. |
| `SkewProtectionConfig` | [SkewProtectionConfig](shapes-2.md#skewprotectionconfig) | no |  | The version skew protection settings. |

### EnvironmentWebConfigRequest

- Kind: structure
- The web hosting settings to apply to an environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnvironmentAliasConfig` | [EnvironmentAliasConfig](shapes-1.md#environmentaliasconfig) | no |  | The alias routing settings for the environment. |
| `SkewProtectionConfig` | [SkewProtectionConfig](shapes-2.md#skewprotectionconfig) | no |  | The version skew protection settings. |

### EnvironmentWebConfigSummary

- Kind: structure
- Summary of the web hosting settings for an environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessLogConfig` | [AccessLogConfig](shapes-2.md#accesslogconfig) | no |  | The access log delivery settings. |

### GradualRolloutConfig

- Kind: union
- The settings for a gradual rollout.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PresetConfig` | [PresetConfig](shapes-2.md#presetconfig) | no |  | The predefined gradual rollout schedule. |

### GradualRolloutState

- Kind: structure
- The current state of a gradual rollout.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [GradualRolloutStatus](shapes-1.md#gradualrolloutstatus) | yes |  | The status of the resource. |
| `SourceRoutingConfig` | list<[RoutingConfigEntry](shapes-2.md#routingconfigentry)> | yes | length 1..1 | The traffic routing at the start of the gradual rollout. |
| `TargetRoutingConfig` | list<[RoutingConfigEntry](shapes-2.md#routingconfigentry)> | yes | length 1..1 | The traffic routing at the end of the gradual rollout. |
| `Schedule` | list<[RolloutStage](shapes-2.md#rolloutstage)> | yes | length 1..20 | The stages of the gradual rollout. |
| `CurrentStageIndex` | integer | yes | range 0..19 | The index of the current gradual rollout stage. |
| `StartedAt` | timestamp | yes |  | The time at which processing started. The value is in ISO-8601 format. |
| `EndedAt` | timestamp | no |  | The time at which processing ended. The value is in ISO-8601 format. |

### IntegrationConfigurationSummary

- Kind: structure
- Summary information for an integration configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IntegrationName` | string | yes | length 1..140; pattern `^[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?$` | The name of the integration. |
| `IntegrationArn` | string | yes | length 1..2048 | The Amazon Resource Name (ARN) of the integration. |
| `IntegrationTypeId` | string | yes | length 1..256 | The ID of the integration type. |
| `ResourceConfiguration` | [ResourceConfiguration](shapes-2.md#resourceconfiguration) | no |  | The resource configuration for the integration. |
| `CreatedAt` | timestamp | yes |  | The time at which the integration configuration was created. The value is in ISO-8601 format. |
| `UpdatedAt` | timestamp | no |  | The time at which the integration configuration was last updated. The value is in ISO-8601 format. |
| `EnvironmentVariables` | list<[IntegrationEnvironmentVariable](shapes-1.md#integrationenvironmentvariable)> | yes |  | The environment variables. |

### PlanViolation

- Kind: structure
- One reason an account's resources do not fit a target plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [ViolationCode](shapes-2.md#violationcode) | yes |  | The code that identifies the type of violation. |
| `Message` | string | no | length 1..500 | A human-readable description of the violation. |
| `RegionLimits` | list<[RegionLimit](shapes-1.md#regionlimit)> | no | length ..50 | The per-Region breakdown for a limit that the account exceeds under the target plan. |
| `AppLimits` | list<[AppLimit](shapes-1.md#applimit)> | no | length ..200 | The per-app breakdown for a per-app limit that apps exceed under the target plan. |
| `Resources` | list<[ViolationResource](shapes-2.md#violationresource)> | no | length ..200 | The resources the target plan does not support. |

### PresetConfig

- Kind: structure
- A predefined gradual rollout schedule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Preset` | [RolloutPreset](shapes-2.md#rolloutpreset) | yes |  | The predefined gradual rollout schedule to use. |

### RepositorySummary

- Kind: structure
- A repository that a Git connection can access.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Provider` | [GitProvider](shapes-1.md#gitprovider) | yes |  | The Git provider. |
| `Owner` | string | yes |  | The account that the Git connection is for. The value depends on the provider:<br>- For GitHub, this is the user or organization name.<br>- For GitLab, this is the user name. |
| `Name` | string | yes |  | The name of the repository. |
| `DefaultBranch` | string | yes |  | The repository's default branch, such as main. |
| `RepositoryPath` | string | yes |  | The full path of the repository in the Git provider, for example my-org/my-app. GitLab paths can include subgroups, for example my-group/subgroup/my-app. |
| `UpdatedAt` | timestamp | no |  | The time when the repository last changed in the Git provider. |
| `CloneUrl` | string | no |  | The HTTPS URL for cloning the repository with Git. |

### ResourceConfiguration

- Kind: union
- The resource configuration for an integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3` | [S3Configuration](shapes-2.md#s3configuration) | no |  | The Amazon S3 integration resource configuration. |
| `Dsql` | [DsqlConfiguration](shapes-1.md#dsqlconfiguration) | no |  | The Amazon Aurora DSQL integration resource configuration. |
| `Bedrock` | [BedrockConfiguration](shapes-1.md#bedrockconfiguration) | no |  | The Amazon Bedrock integration resource configuration. |
| `Custom` | [CustomConfiguration](shapes-1.md#customconfiguration) | no |  | The custom integration resource configuration. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The requested resource was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A message that describes the error. |

### RestoreSourceBranch

- Kind: structure
- The branch that a restored branch was restored from, and the point in time it was restored to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BranchName` | string | yes | length 1..128; pattern `^[a-z0-9]([a-z0-9-]*[a-z0-9])?$` | The name of the branch that the data was restored from. |
| `BranchArn` | string | yes | length 1..512; pattern `^arn:(aws\|aws-cn\|aws-us-gov):amplifygen3:[a-z0-9-]+:[0-9]{12}:app/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/environment/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/branch/[a-z0-9]([a-z0-9-]*[a-z0-9])?$` | The Amazon Resource Name (ARN) of the branch that the data was restored from. |
| `RestoreToTime` | timestamp | yes |  | The point in time that the data was restored to. |

### RoleNotAssumableException

- Kind: structure (error, client, HTTP 409)
- The specified IAM role cannot be assumed. Verify the role and its trust policy, and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A message that describes the error. |

### RolloutPreset

- Kind: enum

| Value | Description |
|---|---|
| `ALL_AT_ONCE` |  |
| `CANARY_10_PERCENT_5_MINUTES` |  |
| `CANARY_10_PERCENT_15_MINUTES` |  |
| `CANARY_10_PERCENT_30_MINUTES` |  |
| `LINEAR_10_PERCENT_EVERY_1_MINUTE` |  |
| `LINEAR_10_PERCENT_EVERY_3_MINUTES` |  |
| `LINEAR_10_PERCENT_EVERY_10_MINUTES` |  |

### RolloutStage

- Kind: structure
- A stage in a gradual rollout schedule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Weight` | integer | yes | range 0..100 | The percentage of traffic shifted to the new deployment at this stage. |
| `EffectiveAt` | timestamp | no |  | The time at which this rollout stage takes effect. The value is in ISO-8601 format. |

### Routing

- Kind: union
- The routing configuration for a domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `alias` | [AliasRouting](shapes-1.md#aliasrouting) | no |  | Routes traffic for the domain to an alias. |
| `redirect` | [RedirectRouting](shapes-1.md#redirectrouting) | no |  | Redirects traffic for the domain to another URL. |

### RoutingConfigEntry

- Kind: structure
- An entry that maps a portion of traffic to a deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeploymentId` | string | yes | length 10..10; pattern `^[a-z0-9]{10}$` | The ID of the deployment that receives the traffic. |
| `Weight` | integer | yes | range 0..100 | The percentage of traffic to route to the deployment. |

### S3Configuration

- Kind: structure
- The configuration for an Amazon S3 integration resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketArn` | string | yes | length 1..2048 | The Amazon Resource Name (ARN) of the Amazon S3 bucket. |

### S3DeliveryConfig

- Kind: structure
- The Amazon S3 delivery settings for access logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [S3DeliveryStatus](shapes-2.md#s3deliverystatus) | yes |  | The status of the resource. |
| `SamplingRate` | integer | no | range 0..100 | The percentage of requests to log. |
| `BucketArn` | string | no | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):s3:::[a-z0-9][a-z0-9.-]*$` | The Amazon Resource Name (ARN) of the Amazon S3 bucket. |

### S3DeliveryConfigRequest

- Kind: structure
- The Amazon S3 delivery settings to apply for access logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [S3DeliveryStatus](shapes-2.md#s3deliverystatus) | yes |  | The status of the resource. |
| `SamplingRate` | integer | no | range 0..100 | The percentage of requests to log. |
| `BucketArn` | string | no | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):s3:::[a-z0-9][a-z0-9.-]*$` | The Amazon Resource Name (ARN) of the Amazon S3 bucket. If you specify a different bucket while S3 delivery is enabled, delivery moves to that bucket. Logs written during the move may be lost. |

### S3DeliveryStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request would exceed a service quota for your account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A message that describes the error. |
| `quotaCode` | string | no |  | The code of the service quota that was exceeded. |
| `serviceCode` | string | no |  | The code of the service that the quota belongs to. |

### SkewProtectionConfig

- Kind: structure
- The version skew protection settings for an environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [SkewProtectionStatus](shapes-2.md#skewprotectionstatus) | no |  | The status of the resource. |
| `CookieMaxAgeSeconds` | integer | no | range 0..604800 | The maximum age, in seconds, of the version skew protection cookie. |

### SkewProtectionStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### SourceType

- Kind: enum

| Value | Description |
|---|---|
| `SOURCE_CODE` |  |
| `PREBUILT_ARTIFACT` |  |

### SourceUploadSummary

- Kind: structure
- Summary information for a source upload.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceUploadId` | string | yes | length 1..128; pattern `^[a-zA-Z0-9-]+$` | The ID of the source upload. |
| `CreatedAt` | timestamp | yes |  | The time at which the source upload was created. The value is in ISO-8601 format. |
| `UploadExpiresAt` | timestamp | yes |  | The time at which the upload expires. The value is in ISO-8601 format. |
| `SizeInBytes` | long | yes | range 0.. | The size of the source upload, in bytes. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied because the request rate exceeds the allowed limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A message that describes the error. |
| `quotaCode` | string | no |  | The code of the service quota that caused the throttling. |
| `serviceCode` | string | no |  | The code of the service that the quota belongs to. |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before you retry the request. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request contains invalid parameters or is otherwise malformed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A message that describes the error. |

### ViolationCode

- Kind: enum

| Value | Description |
|---|---|
| `APP_LIMIT` |  |
| `ENVIRONMENT_LIMIT` |  |
| `BACKEND_LIMIT` |  |
| `BRANCH_LIMIT` |  |
| `BRANCH_STORAGE_LIMIT` |  |
| `DATABASE_MAX_CAPACITY_LIMIT` |  |
| `DATABASE_BACKUP_RETENTION_LIMIT` |  |
| `GRADUAL_DEPLOY` |  |
| `VPC_BINDING` |  |
| `OIDC` |  |

### ViolationResource

- Kind: structure
- A resource the target plan does not support.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 1..1011 | The Amazon Resource Name (ARN) of the resource. |

### WafCloudWatchLogsDeliveryConfig

- Kind: structure
- The Amazon CloudWatch Logs delivery settings for AWS WAF logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [WafCloudWatchLogsDeliveryStatus](shapes-2.md#wafcloudwatchlogsdeliverystatus) | yes |  | The status of the resource. |
| `SamplingRate` | integer | no | range 0..100 | The percentage of requests to log. |
| `Scope` | [WafLogScope](shapes-2.md#waflogscope) | no |  | The scope that the setting applies to. |
| `LogGroupArn` | string | no | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):logs:[a-z0-9-]+:[0-9]{12}:log-group:.+$` | The Amazon Resource Name (ARN) of the Amazon CloudWatch Logs log group. |

### WafCloudWatchLogsDeliveryConfigRequest

- Kind: structure
- The Amazon CloudWatch Logs delivery settings to apply for AWS WAF logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [WafCloudWatchLogsDeliveryStatus](shapes-2.md#wafcloudwatchlogsdeliverystatus) | yes |  | The status of the resource. |
| `SamplingRate` | integer | no | range 0..100 | The percentage of requests to log. |
| `Scope` | [WafLogScope](shapes-2.md#waflogscope) | no |  | The scope that the setting applies to. |

### WafCloudWatchLogsDeliveryStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### WafConfig

- Kind: structure
- The AWS WAF web ACL association settings for a Gen 3 app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WebAclArn` | string | no | length 20..2048; pattern `^arn:aws(-[\w-]+)?:wafv2:.*` | The Amazon Resource Name (ARN) of the AWS WAF web ACL. |
| `WafStatus` | [WafStatus](shapes-2.md#wafstatus) | no |  | The status of the AWS WAF web ACL association. |
| `StatusReason` | string | no | length 0..1024 | A human-readable explanation of the status. Present when WafStatus is ASSOCIATION_FAILED or DISASSOCIATION_FAILED. |
| `StatusReasonCode` | [WafStatusReasonCode](shapes-2.md#wafstatusreasoncode) | no |  | A code that identifies the reason for the status. Present when WafStatus is ASSOCIATION_FAILED or DISASSOCIATION_FAILED. |

### WafLogConfig

- Kind: structure
- The AWS WAF log delivery settings for an environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchLogsConfig` | [WafCloudWatchLogsDeliveryConfig](shapes-2.md#wafcloudwatchlogsdeliveryconfig) | no |  | The Amazon CloudWatch Logs delivery settings. |
| `S3Config` | [WafS3DeliveryConfig](shapes-2.md#wafs3deliveryconfig) | no |  | The Amazon S3 delivery settings. |

### WafLogConfigRequest

- Kind: structure
- The AWS WAF log delivery settings to apply to an environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchLogsConfig` | [WafCloudWatchLogsDeliveryConfigRequest](shapes-2.md#wafcloudwatchlogsdeliveryconfigrequest) | no |  | The Amazon CloudWatch Logs delivery settings. |
| `S3Config` | [WafS3DeliveryConfigRequest](shapes-2.md#wafs3deliveryconfigrequest) | no |  | The Amazon S3 delivery settings. |

### WafLogScope

- Kind: enum

| Value | Description |
|---|---|
| `ALL_REQUESTS` |  |
| `BLOCKED_ONLY` |  |

### WafS3DeliveryConfig

- Kind: structure
- The Amazon S3 delivery settings for AWS WAF logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [WafS3DeliveryStatus](shapes-2.md#wafs3deliverystatus) | yes |  | The status of the resource. |
| `SamplingRate` | integer | no | range 0..100 | The percentage of requests to log. |
| `Scope` | [WafLogScope](shapes-2.md#waflogscope) | no |  | The scope that the setting applies to. |
| `BucketArn` | string | no | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):s3:::[a-z0-9][a-z0-9.-]*$` | The Amazon Resource Name (ARN) of the Amazon S3 bucket. |

### WafS3DeliveryConfigRequest

- Kind: structure
- The Amazon S3 delivery settings to apply for AWS WAF logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [WafS3DeliveryStatus](shapes-2.md#wafs3deliverystatus) | yes |  | The status of the resource. |
| `SamplingRate` | integer | no | range 0..100 | The percentage of requests to log. |
| `Scope` | [WafLogScope](shapes-2.md#waflogscope) | no |  | The scope that the setting applies to. |
| `BucketArn` | string | no | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):s3:::[a-z0-9][a-z0-9.-]*$` | The Amazon Resource Name (ARN) of the Amazon S3 bucket. If you specify a different bucket while S3 delivery is enabled, delivery moves to that bucket. Logs written during the move may be lost. |

### WafS3DeliveryStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### WafStatus

- Kind: enum

| Value | Description |
|---|---|
| `ASSOCIATING` |  |
| `ASSOCIATED` |  |
| `ASSOCIATION_FAILED` |  |
| `DISASSOCIATING` |  |
| `DISASSOCIATION_FAILED` |  |

### WafStatusReasonCode

- Kind: enum

| Value | Description |
|---|---|
| `WEBACL_NOT_FOUND` |  |
| `ASSOCIATION_LIMIT_EXCEEDED` |  |
| `FIREWALL_UPDATE_TIMEOUT` |  |
| `FIREWALL_UPDATE_FAILED` |  |
| `INTERNAL_ERROR` |  |

### ZipUpload

- Kind: structure
- The .zip file upload information for a source upload.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Digest` | string | yes | length 1..256 | The digest of the uploaded .zip file. |
| `UploadUrl` | string | yes | length 1..2048; sensitive | The presigned URL to upload the .zip file to. |
| `UrlExpiresAt` | timestamp | yes |  | The time at which the URL expires. The value is in ISO-8601 format. |

### ZipUploadRequest

- Kind: structure
- The .zip file upload information to use for a source upload.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Digest` | string | yes | length 1..256 | The digest of the uploaded .zip file. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/amplifygen3/service/2025-09-18/amplifygen3-2025-09-18.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
