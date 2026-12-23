---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/amplifygen3/service/2025-09-18/amplifygen3-2025-09-18.json
---

# AWS Amplify Gen 3 data types (amplifygen3) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `amplifygen3`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/amplifygen3/service/2025-09-18/amplifygen3-2025-09-18.json#L11989-L11995 (shape `NoSource`, lines 11989-11995 of the model file, verbatim):

```json
    "com.amazonaws.amplifygen3#NoSource": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>Indicates that no source repository is configured.</p>"
      }
    },
```

## Options / Props

### AccessControlGrantType

- Kind: enum

| Value | Description |
|---|---|
| `CODE` |  |
| `CODE_WITH_PKCE` |  |

### AccessControlRule

- Kind: union
- A rule that determines which authenticated users can access deployments that require sign-in.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AnyAuthenticatedUser` | unit | no |  | Admits any user who signs in successfully. |
| `UserClaims` | list<[AccessRuleCondition](shapes-1.md#accessrulecondition)> | no | length 1..25 | Admits users whose token claims match the specified conditions. |

### AccessControlScope

- Kind: enum

| Value | Description |
|---|---|
| `ALL_DEPLOYMENTS` |  |
| `NON_ACTIVE_DEPLOYMENTS` |  |

### AccessControlStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLING` |  |
| `ENABLED` |  |
| `ENABLE_FAILED` |  |
| `UPDATING` |  |
| `UPDATE_FAILED` |  |
| `DISABLING` |  |
| `DISABLED` |  |
| `DISABLE_FAILED` |  |

### AccessControlSummary

- Kind: structure
- Summary information for an environment's access control configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnvironmentName` | string | yes | length 1..40 | The name of the environment. |
| `ProviderType` | [ProviderType](shapes-1.md#providertype) | no |  | The type of identity provider. |
| `Scope` | [AccessControlScope](shapes-1.md#accesscontrolscope) | no |  | The scope that the access control configuration applies to. |
| `Rule` | [AccessControlRule](shapes-1.md#accesscontrolrule) | no |  | The rule that determines which users are granted access. |
| `Status` | [AccessControlStatus](shapes-1.md#accesscontrolstatus) | yes |  | The status of the access control configuration. |
| `EnabledAt` | timestamp | no |  | The time at which access control was enabled for the environment. |

### AccessControlTokenType

- Kind: enum

| Value | Description |
|---|---|
| `ID` |  |
| `ACCESS` |  |

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient permissions to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A message that describes the error. |

### AccessRuleCondition

- Kind: structure
- A condition that a user's claims must satisfy to be granted access.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128 | The name of the user claim to evaluate. |
| `Operator` | [AccessRuleOperator](shapes-1.md#accessruleoperator) | no |  | The operator used to compare the claim value. |
| `Value` | string | yes | length 1..1024 | The value to compare the claim against. |

### AccessRuleOperator

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS` |  |
| `CONTAINS` |  |
| `BEGINS_WITH` |  |
| `ENDS_WITH` |  |

### AliasRouting

- Kind: structure
- The routing settings for an alias.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AliasArn` | string | yes | length 1..512 | The Amazon Resource Name (ARN) of the alias. |

### AliasType

- Kind: enum

| Value | Description |
|---|---|
| `ENVIRONMENT` |  |
| `BRANCH` |  |
| `PULL_REQUEST` |  |

### ApiKeyStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `INACTIVE` |  |

### ApiKeySummary

- Kind: structure
- Summary information about an API key. The summary doesn't include the key value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApiKeyId` | string | yes | length 1..64 | The ID of the API key. |
| `Status` | [ApiKeyStatus](shapes-1.md#apikeystatus) | yes |  | The status of the API key. |
| `CreatedAt` | timestamp | yes |  | The time at which the API key was created. The value is in ISO-8601 format. |
| `UpdatedAt` | timestamp | yes |  | The time at which the API key was last updated. The value is in ISO-8601 format. For a key that was never updated, this is the same as the creation time. |

### AppBackend

- Kind: structure
- The backend settings for an app, with defaults applied.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MigrationsDirectory` | string | no | length 1..256 | The directory that contains the migration files, relative to the root of the source. |
| `Status` | [BackendStatus](shapes-1.md#backendstatus) | no |  | The status of the app's backend. The backend is created asynchronously, so wait until the status is READY before you deploy. Absent when the status can't be read. An absent status doesn't indicate a failure. |
| `DatabaseUsage` | [BackendDatabaseUsage](shapes-1.md#backenddatabaseusage) | no |  | The usage of the backend's databases. Absent when the usage can't be read. |

### AppBackendRequest

- Kind: structure
- The backend settings for an app. To add a backend with the default settings, specify an empty structure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MigrationsDirectory` | string | no | length 0..256 | The directory that contains the migration files, relative to the root of the source. The default is migrations. Specify an empty string to reset to the default. |

### AppBuildConfig

- Kind: structure
- The build settings for a Gen 3 app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstallCommand` | string | yes | length 1..1024 | The command that installs dependencies during the build. |
| `BuildCommand` | string | yes | length 1..1024 | The command that builds the application. |
| `RootDirectory` | string | no | length 1..256 | The directory in the repository that contains the application source. |
| `OutputDirectory` | string | yes | length 1..256 | The directory that contains the build output to deploy. |

### AppBuildConfigRequest

- Kind: structure
- The build settings to apply to a Gen 3 app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstallCommand` | string | no | length 1..1024 | The command that installs dependencies during the build. |
| `BuildCommand` | string | no | length 1..1024 | The command that builds the application. |
| `RootDirectory` | string | no | length 1..256 | The directory in the repository that contains the application source. |
| `OutputDirectory` | string | no | length 1..256 | The directory that contains the build output to deploy. |

### AppEnvironmentType

- Kind: enum

| Value | Description |
|---|---|
| `PRODUCTION` |  |
| `PREVIEW` |  |

### AppGitHubSource

- Kind: structure
- The GitHub source repository settings for a Gen 3 app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RepositoryUrl` | string | yes | length 1..2048 | The URL of the source repository. |

### AppGitHubSourceRequest

- Kind: structure
- The GitHub source repository settings to apply to a Gen 3 app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RepositoryUrl` | string | yes | length 1..2048 | The URL of the source repository. |
| `ProductionBranch` | string | yes | length 1..256 | The name of the production branch. CreateApp uses this only to set the branch patterns of the Production and Preview environments that it creates. The app doesn't store it. To change the branches that an environment tracks, use UpdateEnvironment. |

### AppGitLabSource

- Kind: structure
- The GitLab source repository settings for a Gen 3 app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RepositoryUrl` | string | yes | length 1..2048 | The URL of the source repository. |
| `Owner` | string | yes | length 1..256; pattern `^[a-zA-Z0-9._-]+$` | The owner of the repository in the Git provider. |

### AppGitLabSourceRequest

- Kind: structure
- The GitLab source repository settings to apply to a Gen 3 app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RepositoryUrl` | string | yes | length 1..2048 | The URL of the source repository. |
| `Owner` | string | yes | length 1..256; pattern `^[a-zA-Z0-9._-]+$` | The owner of the repository in the Git provider. |
| `ProductionBranch` | string | yes | length 1..256 | The name of the production branch. CreateApp uses this only to set the branch patterns of the Production and Preview environments that it creates. The app doesn't store it. To change the branches that an environment tracks, use UpdateEnvironment. |

### AppLimit

- Kind: structure
- An app whose usage of a per-app limit exceeds the target plan's limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 1..1011 | The Amazon Resource Name (ARN) of the app. |
| `Region` | string | yes |  | The AWS Region of the app. |
| `Current` | integer | yes |  | The app's current usage. |
| `TargetLimit` | integer | yes |  | The target plan's limit for each app. |

### AppSourceConfig

- Kind: union
- The source repository configuration for a Gen 3 app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GitHubSource` | [AppGitHubSource](shapes-1.md#appgithubsource) | no |  | The GitHub source repository settings. |
| `GitLabSource` | [AppGitLabSource](shapes-1.md#appgitlabsource) | no |  | The GitLab source repository settings. |

### AppSourceConfigRequest

- Kind: union
- The source repository configuration to apply to a Gen 3 app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GitHubSource` | [AppGitHubSourceRequest](shapes-1.md#appgithubsourcerequest) | no |  | The GitHub source repository settings. |
| `GitLabSource` | [AppGitLabSourceRequest](shapes-1.md#appgitlabsourcerequest) | no |  | The GitLab source repository settings. |

### AppSummary

- Kind: structure
- Summary information for a Gen 3 app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AppName` | string | yes | length 1..40 | The name of the app. |
| `AppArn` | string | yes | length 1..512 | The Amazon Resource Name (ARN) of the app. |
| `SourceConfig` | [AppSourceConfig](shapes-1.md#appsourceconfig) | no |  | The source configuration for the app. |
| `CreatedAt` | timestamp | yes |  | The time at which the app was created. The value is in ISO-8601 format. |
| `UpdatedAt` | timestamp | no |  | The time at which the app was last updated. The value is in ISO-8601 format. |

### AppUpdateBuildConfigRequest

- Kind: structure
- The build settings to update for a Gen 3 app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstallCommand` | string | no | length 1..1024 | The command that installs dependencies during the build. |
| `BuildCommand` | string | no | length 1..1024 | The command that builds the application. |
| `RootDirectory` | string | no | length 0..256 | The directory in the repository that contains the application source. |
| `OutputDirectory` | string | no | length 1..256 | The directory that contains the build output to deploy. |

### AppUpdateGitHubSourceRequest

- Kind: structure
- The GitHub source repository settings to update for a Gen 3 app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RepositoryUrl` | string | yes | length 1..2048 | The URL of the source repository. |

### AppUpdateGitLabSourceRequest

- Kind: structure
- The GitLab source repository settings to update for a Gen 3 app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RepositoryUrl` | string | yes | length 1..2048 | The URL of the source repository. |
| `Owner` | string | yes | length 1..256; pattern `^[a-zA-Z0-9._-]+$` | The owner of the repository in the Git provider. |

### AppUpdateSourceConfigRequest

- Kind: union
- The source repository configuration to update for a Gen 3 app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GitHubSource` | [AppUpdateGitHubSourceRequest](shapes-1.md#appupdategithubsourcerequest) | no |  | The GitHub source repository settings. |
| `GitLabSource` | [AppUpdateGitLabSourceRequest](shapes-1.md#appupdategitlabsourcerequest) | no |  | The GitLab source repository settings. |
| `NoSource` | [NoSource](shapes-1.md#nosource) | no |  | Removes the configured source repository. |

### AppUpdateWebConfigRequest

- Kind: structure
- The web hosting settings to update for a Gen 3 app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BuildConfig` | [AppUpdateBuildConfigRequest](shapes-1.md#appupdatebuildconfigrequest) | no |  | The build settings. |

### AppWebConfig

- Kind: structure
- The web hosting settings for a Gen 3 app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BuildConfig` | [AppBuildConfig](shapes-1.md#appbuildconfig) | yes |  | The build settings. |

### AppWebConfigRequest

- Kind: structure
- The web hosting settings to apply to a Gen 3 app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BuildConfig` | [AppBuildConfigRequest](shapes-1.md#appbuildconfigrequest) | no |  | The build settings. |

### BackendDatabaseUsage

- Kind: structure
- The usage across all of a backend's branch databases, including branches that were deleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LastUsedAt` | timestamp | no |  | The time at which any of the backend's databases was last used, either by a new connection or by load on an existing connection. An open idle connection doesn't count as use. The value lags by a few minutes and is in ISO-8601 format. Absent when it isn't reported. |
| `MonthlyBackendCapacityUnitHours` | double | no |  | The backend capacity unit hours (BCU-hours) that the backend's databases used in the current calendar month (UTC), across all branches. The value is 0 when the databases used none this month, resets to 0 at 00:00 UTC on the first day of each month, and lags actual use by about one hour. Only the Basic plan has a per-backend allowance that this value is compared with. |

### BackendStatus

- Kind: enum

| Value | Description |
|---|---|
| `READY` |  |
| `CREATING` |  |
| `DELETING` |  |
| `PAUSING` |  |
| `PAUSED` |  |
| `RESUMING` |  |

### BedrockConfiguration

- Kind: structure
- The configuration for an Amazon Bedrock integration resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegionName` | string | yes | length 1..64; pattern `^[a-z]{2}(-[a-z]+)+-\d$` | The AWS Region of the resource. |
| `ModelId` | string | no | length 1..2048 | The ID of the Amazon Bedrock model. |

### BranchBackend

- Kind: structure
- The backend of a branch. Every member except Url is read from the backend each time you call GetBranch. If the backend can't be read, GetBranch fails with a ThrottlingException when the request is throttled, or with a server error otherwise.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Url` | string | no | length 1..2048 | The URL of the branch's backend. |
| `Status` | [BranchStatus](shapes-1.md#branchstatus) | no |  | The lifecycle status of the branch. Absent only when the status isn't one that this API recognizes. |
| `DatabaseConfig` | [BranchDatabaseConfiguration](shapes-1.md#branchdatabaseconfiguration) | no |  | The database settings that are in effect on the branch's database cluster. These are the settings that the most recent deployment applied, or the cluster's defaults if no deployment has set any. A deployment that changes them completes only after they are applied. They can differ from the environment's Backend.Database settings, which take effect at the next deployment. Absent before the branch has its own database cluster. |
| `Auth` | string | no | length 2..32768 | The authentication settings of the branch's live deployment, as a JSON document. These can differ from the environment's Backend.Auth settings, which take effect at the next deployment. Absent when the live deployment's configuration has no authentication settings, or when no deployment with backend settings has gone live. |
| `DatabaseUsage` | [BranchDatabaseUsage](shapes-1.md#branchdatabaseusage) | no |  | The latest usage sample of the branch's database. Absent before the first sample, or for a branch that was created by RestoreBranch. |
| `DatabaseConnection` | [BranchDatabaseConnection](shapes-1.md#branchdatabaseconnection) | no |  | The connection details for the branch's database. Absent when connections aren't available for the branch, or before the branch has a database. |

### BranchDatabaseConfiguration

- Kind: structure
- The database settings that are in effect on a branch. A member is absent when its value isn't available.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxBackendCapacityUnits` | integer | no |  | The maximum number of backend capacity units that the branch's database can scale to. |
| `BackupRetentionDays` | integer | no |  | The number of days that automated backups are kept. |

### BranchDatabaseConnection

- Kind: structure
- The connection details for a branch's database. To get the password, generate an authentication token with your own credentials. None of these values is a credential.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Host` | string | yes |  | The host name to connect to. Connect to this name, not to an IP address, because the TLS server name routes the session. |
| `Port` | integer | yes |  | The port to connect to. |
| `Username` | string | yes |  | The user name to connect as. |
| `DatabaseName` | string | yes |  | The name of the database to connect to. |

### BranchDatabaseUsage

- Kind: structure
- The usage of a branch's database, sampled once per sampling window of a few minutes. Sampling stops while the backend is paused. A member is absent when its value isn't reported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StorageBytes` | long | no |  | The size of the database, in bytes. The database's storage limit applies to this size. |
| `Connections` | integer | no |  | The number of sessions, including idle sessions, that were connected to the database at the time of SampledAt. |
| `LastUsedAt` | timestamp | no |  | The end of the most recent sampling window in which the database was used, either by a new connection or by load on an existing connection. The value is in ISO-8601 format. |
| `SampledAt` | timestamp | no |  | The end of the most recent sampling window in which one of these values changed. For a branch with steady usage, this time can be old even though the values are current. The value is in ISO-8601 format. |
| `MonthlyBackendCapacityUnitHours` | double | no |  | The backend capacity unit hours (BCU-hours) that the branch's database used in the current calendar month (UTC). This value is the branch's share of the backend's MonthlyBackendCapacityUnitHours and is counted the same way. The value is 0 when the database used none this month, resets to 0 at 00:00 UTC on the first day of each month, and lags actual use by about one hour. It is absent when the value can't be read. |

### BranchStatus

- Kind: enum

| Value | Description |
|---|---|
| `READY` |  |
| `CREATING` |  |
| `DELETING` |  |
| `FAILED_TO_CREATE` |  |
| `PAUSING` |  |
| `PAUSED` |  |
| `RESUMING` |  |

### BuildStep

- Kind: structure
- The build step of a deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [DeploymentStepStatus](shapes-1.md#deploymentstepstatus) | yes |  | The status of the step. |
| `StartedAt` | timestamp | no |  | The time at which the step started. |
| `EndedAt` | timestamp | no |  | The time at which the step ended. |

### CertificateStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING_VERIFICATION` |  |
| `ISSUED` |  |
| `FAILED` |  |

### CloudWatchLogsDeliveryConfig

- Kind: structure
- The Amazon CloudWatch Logs delivery settings for access logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [CloudWatchLogsDeliveryStatus](shapes-1.md#cloudwatchlogsdeliverystatus) | yes |  | The status of the resource. |
| `SamplingRate` | integer | no | range 0..100 | The percentage of requests to log. |
| `LogGroupArn` | string | no | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):logs:[a-z0-9-]+:[0-9]{12}:log-group:.+$` | The Amazon Resource Name (ARN) of the Amazon CloudWatch Logs log group. |

### CloudWatchLogsDeliveryConfigRequest

- Kind: structure
- The Amazon CloudWatch Logs delivery settings to apply for access logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [CloudWatchLogsDeliveryStatus](shapes-1.md#cloudwatchlogsdeliverystatus) | yes |  | The status of the resource. |
| `SamplingRate` | integer | no | range 0..100 | The percentage of requests to log. |

### CloudWatchLogsDeliveryStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request conflicts with the current state of the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A message that describes the error. |

### ConnectionType

- Kind: enum

| Value | Description |
|---|---|
| `BUILD` |  |
| `COMPUTE` |  |

### ConnectorReferenceSummary

- Kind: structure
- Summary information for an environment that uses a network connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnvironmentName` | string | yes | length 1..40 | The name of the environment. |
| `EnvironmentArn` | string | yes | length 1..512 | The Amazon Resource Name (ARN) of the environment. |
| `AppName` | string | yes | length 1..40 | The name of the app. |
| `AppArn` | string | yes | length 1..512 | The Amazon Resource Name (ARN) of the app. |
| `ConnectionTypes` | list<[ConnectionType](shapes-1.md#connectiontype)> | yes | length 1..2 | The connection types used by the environment. |

### CustomConfiguration

- Kind: structure
- The configuration for a custom integration resource that you bring to the integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | no | length 1..2048 | The Amazon Resource Name (ARN) of the resource. |

### DatabaseCloudWatchLogsDeliveryConfig

- Kind: structure
- The Amazon CloudWatch Logs delivery settings for database logs. Amplify delivers the logs to a log group that it creates in your account, named /aws/amplifygen3/app-name/environment-name/database-logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [DatabaseCloudWatchLogsDeliveryStatus](shapes-1.md#databasecloudwatchlogsdeliverystatus) | yes |  | Specifies whether database logs are delivered to CloudWatch Logs. |
| `SamplingRate` | integer | no | range 0..100 | The percentage of database log lines that are delivered to CloudWatch Logs, from 0 to 100. Absent when no rate is stored, in which case 100% of the lines are delivered. |
| `LogGroupArn` | string | no | length 1..1011; pattern `^arn:aws:logs:[a-z0-9-]+:[0-9]{12}:log-group:.+$` | The Amazon Resource Name (ARN) of the Amazon CloudWatch Logs log group that receives the database logs. Present while delivery is ENABLED. |

### DatabaseCloudWatchLogsDeliveryConfigRequest

- Kind: structure
- The Amazon CloudWatch Logs delivery settings to apply to database logs. Amplify delivers the logs to a log group that it creates in your account, named /aws/amplifygen3/app-name/environment-name/database-logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [DatabaseCloudWatchLogsDeliveryStatus](shapes-1.md#databasecloudwatchlogsdeliverystatus) | yes |  | Specifies whether to deliver database logs to CloudWatch Logs. |
| `SamplingRate` | integer | no | range 0..100 | The percentage of database log lines to deliver to CloudWatch Logs. When Status is ENABLED, specify a value from 1 to 100. When Status is DISABLED, omit this or specify 0. If you omit this, the stored rate is used, or 100 if no rate is stored. |

### DatabaseCloudWatchLogsDeliveryStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### DatabaseConfig

- Kind: structure
- The database settings for an environment. An absent member uses the plan's default.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxBackendCapacityUnits` | integer | no |  | The maximum number of backend capacity units that the environment's database can scale to. |
| `BackupRetentionDays` | integer | no |  | The number of days that automated backups are kept. This is also how far back the environment's database can be restored. |

### DatabaseConfigRequest

- Kind: structure
- The database settings to apply to an environment. A member that you omit uses the plan's default. A value above your plan's limit causes the next deployment to fail.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxBackendCapacityUnits` | integer | no | range 1..256 | The maximum number of backend capacity units that the environment's database can scale to. |
| `BackupRetentionDays` | integer | no | range 1..35 | The number of days to keep automated backups. This is also how far back the environment's database can be restored. |

### DatabaseLogConfig

- Kind: structure
- The delivery settings for an environment's database logs. Database logs contain the error, warning, and migration messages from the databases of every branch of the environment. Each destination has its own status and sampling rate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchLogsConfig` | [DatabaseCloudWatchLogsDeliveryConfig](shapes-1.md#databasecloudwatchlogsdeliveryconfig) | no |  | The Amazon CloudWatch Logs delivery settings. |
| `S3Config` | [DatabaseS3DeliveryConfig](shapes-1.md#databases3deliveryconfig) | no |  | The Amazon S3 delivery settings. |

### DatabaseLogConfigRequest

- Kind: structure
- The delivery settings to apply to an environment's database logs. If you omit a destination, its stored settings are unchanged. For an environment of an app with a backend, delivery to CloudWatch Logs is enabled at 100% by default, and delivery to Amazon S3 isn't set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudWatchLogsConfig` | [DatabaseCloudWatchLogsDeliveryConfigRequest](shapes-1.md#databasecloudwatchlogsdeliveryconfigrequest) | no |  | The Amazon CloudWatch Logs delivery settings. |
| `S3Config` | [DatabaseS3DeliveryConfigRequest](shapes-1.md#databases3deliveryconfigrequest) | no |  | The Amazon S3 delivery settings. |

### DatabaseS3DeliveryConfig

- Kind: structure
- The Amazon S3 delivery settings for database logs. Amplify delivers the logs to an S3 bucket in your account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [DatabaseS3DeliveryStatus](shapes-1.md#databases3deliverystatus) | yes |  | Specifies whether database logs are delivered to Amazon S3. |
| `SamplingRate` | integer | no | range 0..100 | The percentage of database log lines that are delivered to Amazon S3, from 0 to 100. Absent when no rate is stored, in which case 100% of the lines are delivered. |
| `BucketArn` | string | no | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):s3:::[a-z0-9][a-z0-9.-]*$` | The Amazon Resource Name (ARN) of the S3 bucket that receives the database logs. The bucket is kept while delivery is DISABLED. |

### DatabaseS3DeliveryConfigRequest

- Kind: structure
- The Amazon S3 delivery settings to apply to database logs. Amplify delivers the logs to an S3 bucket in your account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [DatabaseS3DeliveryStatus](shapes-1.md#databases3deliverystatus) | yes |  | Specifies whether to deliver database logs to Amazon S3. |
| `SamplingRate` | integer | no | range 0..100 | The percentage of database log lines to deliver to Amazon S3. When Status is ENABLED, specify a value from 1 to 100. When Status is DISABLED, omit this or specify 0. If you omit this, the stored rate is used, or 100 if no rate is stored. |
| `BucketArn` | string | no | length 1..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):s3:::[a-z0-9][a-z0-9.-]*$` | The Amazon Resource Name (ARN) of the S3 bucket to deliver the database logs to. Required when Status is ENABLED, unless a bucket is already stored. If you omit this, the stored bucket is used. If you specify a different bucket, delivery moves to that bucket. |

### DatabaseS3DeliveryStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### DefaultEnvironmentConfiguration

- Kind: structure
- The settings for one of the environments that Amplify creates with an app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnvironmentType` | [AppEnvironmentType](shapes-1.md#appenvironmenttype) | yes |  | The type of the environment that these settings apply to. |
| `EnvironmentPermissionsConfig` | [EnvironmentPermissionsConfigRequest](shapes-1.md#environmentpermissionsconfigrequest) | yes |  | The IAM role settings for the environment. |
| `EnvironmentNetworkConfig` | [EnvironmentNetworkConfigRequest](shapes-1.md#environmentnetworkconfigrequest) | no |  | The VPC network configuration for the environment's build and server-side rendering compute. |
| `Backend` | [EnvironmentBackendConfigRequest](shapes-1.md#environmentbackendconfigrequest) | no |  | The backend settings for the environment. You can specify this only when the app has a backend. |

### DeployStep

- Kind: structure
- The deploy step of a deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [DeploymentStepStatus](shapes-1.md#deploymentstepstatus) | yes |  | The status of the step. |
| `StartedAt` | timestamp | no |  | The time at which the step started. |
| `EndedAt` | timestamp | no |  | The time at which the step ended. |

### DeploymentBackend

- Kind: structure
- The backend settings that a deployment captured when it was created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MigrationsDirectory` | string | no | length 1..256 | The directory that contains the migration files, relative to the root of the source. |
| `Auth` | string | no | length 2..32768 | The authentication settings that the deployment sent to its branch, as a JSON document, whether or not the deployment succeeded. |
| `Database` | [DatabaseConfig](shapes-1.md#databaseconfig) | no |  | The database settings that the deployment sent to its branch, whether or not the deployment succeeded. |

### DeploymentBranch

- Kind: structure
- The branch that a deployment ran against.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BranchName` | string | yes | length 1..128; pattern `^[a-z0-9]([a-z0-9-]*[a-z0-9])?$` | The name of the branch. |
| `BranchArn` | string | yes | length 1..512; pattern `^arn:(aws\|aws-cn\|aws-us-gov):amplifygen3:[a-z0-9-]+:[0-9]{12}:app/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/environment/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?/branch/[a-z0-9]([a-z0-9-]*[a-z0-9])?$` | The Amazon Resource Name (ARN) of the branch. |
| `Backend` | [DeploymentBranchBackend](shapes-1.md#deploymentbranchbackend) | no |  | The backend settings of the branch when the deployment ran. |

### DeploymentBranchBackend

- Kind: structure
- The backend settings of a branch when a deployment ran.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Url` | string | no | length 1..2048 | The URL of the branch's backend when the deployment ran. |
| `PublishableKeyId` | string | no | length 1..64 | The ID of the publishable key that the deployment was built with. Use this ID with GetApiKey or RevokeApiKey. |

### DeploymentGitSource

- Kind: structure
- The Git source information for a deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GitRef` | string | yes |  | The Git reference to deploy, such as a branch or tag. |
| `RepositoryUrl` | string | yes |  | The URL of the source repository. |
| `CommitId` | string | no |  | The commit ID of the source. |
| `CommitMessage` | string | no |  | The commit message of the source. |
| `Author` | string | no |  | The author of the commit. |

### DeploymentGitSourceRequest

- Kind: structure
- The Git source information to use for a deployment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GitRef` | string | yes | length 1..256 | The Git reference to deploy, such as a branch or tag. |

### DeploymentStatus

- Kind: enum

| Value | Description |
|---|---|
| `QUEUED` |  |
| `IN_PROGRESS` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |
| `EXPIRED` |  |
| `CANCELLED` |  |

### DeploymentStatusReasonCode

- Kind: enum

| Value | Description |
|---|---|
| `INTERNAL_SERVICE_ERROR` |  |
| `BUILD_FAILED` |  |
| `BUILD_TIMEOUT` |  |
| `OUTPUT_DIRECTORY_NOT_FOUND` |  |
| `GIT_CLONE_FAILED` |  |
| `SOURCE_DOWNLOAD_FAILED` |  |
| `CONFIG_RETRIEVAL_FAILED` |  |
| `BINDING_RESOLUTION_FAILED` |  |
| `RESOURCE_DELETED` |  |
| `COLLAPSED` |  |
| `AT_ACCOUNT_CONCURRENCY_LIMIT` |  |
| `OTHER_DEPLOYMENT_IN_PROGRESS` |  |
| `MIGRATION_FAILED` |  |
| `BRANCH_LIMIT_EXCEEDED` |  |
| `PUBLISHABLE_KEY_LIMIT_EXCEEDED` |  |
| `ROLE_NOT_ASSUMABLE` |  |

### DeploymentStepStatus

- Kind: enum

| Value | Description |
|---|---|
| `NOT_STARTED` |  |
| `IN_PROGRESS` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |

### DeploymentSteps

- Kind: structure
- The steps of a deployment. A step that doesn't apply to the deployment is absent. For example, a frontend-only app has no migration step. A step that hasn't run has a status of NOT_STARTED.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Build` | [BuildStep](shapes-1.md#buildstep) | no |  | The build step. |
| `Migration` | [MigrationStep](shapes-1.md#migrationstep) | no |  | The database migration step. |
| `Deploy` | [DeployStep](shapes-1.md#deploystep) | no |  | The deploy step. |

### DeploymentTriggerEvent

- Kind: enum

| Value | Description |
|---|---|
| `PUSH` |  |
| `PULL_REQUEST` |  |
| `FORK_PULL_REQUEST` |  |

### DnsManagementType

- Kind: enum

| Value | Description |
|---|---|
| `ROUTE_53` |  |
| `MANUAL` |  |
| `NS_DELEGATION` |  |

### DnsRecord

- Kind: structure
- A DNS record that must be configured for a domain association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [DnsRecordType](shapes-1.md#dnsrecordtype) | yes |  | The type of the DNS record. |
| `Name` | string | yes |  | The name of the DNS record. |
| `Value` | string | yes |  | The value of the DNS record. |
| `Purpose` | [DnsRecordPurpose](shapes-1.md#dnsrecordpurpose) | yes |  | The purpose of the DNS record. |

### DnsRecordPurpose

- Kind: enum

| Value | Description |
|---|---|
| `CERTIFICATE_VALIDATION` |  |
| `OWNERSHIP_VERIFICATION` |  |
| `NAMESERVER_DELEGATION` |  |
| `DNS_VALIDATION` |  |

### DnsRecordType

- Kind: enum

| Value | Description |
|---|---|
| `CNAME` |  |
| `TXT` |  |
| `A` |  |
| `AAAA` |  |
| `NS` |  |

### DomainAssociationStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `PENDING_CERTIFICATE_VALIDATION` |  |
| `PENDING_OWNERSHIP_VALIDATION` |  |
| `PENDING_DNS_VALIDATION` |  |
| `PENDING_NS_DELEGATION` |  |
| `PROVISIONING` |  |
| `ACTIVE` |  |
| `UPDATING` |  |
| `DELETING` |  |
| `CREATE_FAILED` |  |
| `UPDATE_FAILED` |  |
| `DELETE_FAILED` |  |

### DomainConnectStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUPPORTED` |  |
| `UNSUPPORTED` |  |

### DomainStatusReasonCode

- Kind: enum

| Value | Description |
|---|---|
| `CERTIFICATE_VALIDATION_TIMEOUT` |  |
| `DNS_VALIDATION_TIMEOUT` |  |
| `OWNERSHIP_VALIDATION_TIMEOUT` |  |
| `NS_DELEGATION_TIMEOUT` |  |
| `CAA_RECORD_BLOCKED` |  |
| `ALIAS_NOT_FOUND` |  |
| `CLOUDFRONT_LIMIT_EXCEEDED` |  |
| `CERTIFICATE_ISSUANCE_FAILED` |  |
| `CLOUDFRONT_CONFIGURATION_FAILED` |  |
| `CLOUDFRONT_UPDATE_FAILED` |  |
| `CLOUDFRONT_CLEANUP_FAILED` |  |
| `INTERNAL_ERROR` |  |

### DsqlConfiguration

- Kind: structure
- The configuration for an Amazon Aurora DSQL integration resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterArn` | string | yes | length 1..2048 | The Amazon Resource Name (ARN) of the Amazon Aurora DSQL cluster. |
| `DatabaseUser` | string | yes | length 1..63 | The database user to connect as. |

### EnvironmentAliasConfig

- Kind: structure
- The alias routing settings for an environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoutingMode` | [EnvironmentAliasRoutingMode](shapes-1.md#environmentaliasroutingmode) | no |  | How the environment alias routes traffic to deployments. |

### EnvironmentAliasRoutingMode

- Kind: enum

| Value | Description |
|---|---|
| `AUTO_ROUTE_TO_LATEST` |  |
| `MANUAL` |  |

### EnvironmentBackend

- Kind: structure
- The backend settings for an environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Auth` | string | no | length 2..32768 | The authentication settings for the environment's backend, as a JSON document, from the most recent successful CreateEnvironment or UpdateEnvironment request. The settings take effect at the next deployment. |
| `Database` | [DatabaseConfig](shapes-1.md#databaseconfig) | no |  | The database settings for the environment, from the most recent successful CreateEnvironment or UpdateEnvironment request. The settings take effect at the next deployment. |
| `DatabaseLogConfig` | [DatabaseLogConfig](shapes-1.md#databaselogconfig) | no |  | The delivery settings for the environment's database logs. |

### EnvironmentBackendConfigRequest

- Kind: structure
- The backend settings to apply to an environment when you create it. You can specify these only when the app has a backend.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Auth` | string | no | length 2..32768 | The authentication settings for the environment's backend, as a JSON document. A secret value must be a reference to a BACKEND-scoped environment variable, in the form ${env:NAME}. If you omit this, the default settings are used. |
| `Database` | [DatabaseConfigRequest](shapes-1.md#databaseconfigrequest) | no |  | The database settings for the environment. If you omit this, the plan's defaults are used. A value above the limit of the account's plan causes the next deployment to fail, not this request, because the plan can change between the two. |

### EnvironmentBackendSummary

- Kind: structure
- Summary information about the backend settings for an environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatabaseLogConfig` | [DatabaseLogConfig](shapes-1.md#databaselogconfig) | no |  | The delivery settings for the environment's database logs. |

### EnvironmentGitSource

- Kind: structure
- The Git source settings for an environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BranchMatchPatterns` | list<string> | yes | length 1..50 | The branch name patterns that trigger a deployment. |
| `DeploymentTriggerEvents` | list<[DeploymentTriggerEvent](shapes-1.md#deploymenttriggerevent)> | no |  | The Git events that trigger a deployment. |

### EnvironmentGitSourceRequest

- Kind: structure
- The Git source settings to apply to an environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BranchMatchPatterns` | list<string> | yes | length 1..50 | The branch name patterns that trigger a deployment. |
| `DeploymentTriggerEvents` | list<[DeploymentTriggerEvent](shapes-1.md#deploymenttriggerevent)> | no |  | The Git events that trigger a deployment. |

### EnvironmentNetworkConfig

- Kind: structure
- The VPC network configuration for an environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BuildNetworkConnectorArn` | string | no | length 1..512; pattern `^arn:(aws\|aws-cn\|aws-us-gov):amplifygen3:[a-z0-9-]+:[0-9]{12}:network-connector/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?$` | The Amazon Resource Name (ARN) of the network connector used for VPC access during builds. |
| `ComputeNetworkConnectorArn` | string | no | length 1..512; pattern `^arn:(aws\|aws-cn\|aws-us-gov):amplifygen3:[a-z0-9-]+:[0-9]{12}:network-connector/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?$` | The Amazon Resource Name (ARN) of the network connector used for VPC access at runtime. |

### EnvironmentNetworkConfigRequest

- Kind: structure
- The VPC network configuration to set for an environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BuildNetworkConnectorArn` | string | no | length 1..512; pattern `^arn:(aws\|aws-cn\|aws-us-gov):amplifygen3:[a-z0-9-]+:[0-9]{12}:network-connector/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?$` | The Amazon Resource Name (ARN) of the network connector used for VPC access during builds. |
| `ComputeNetworkConnectorArn` | string | no | length 1..512; pattern `^arn:(aws\|aws-cn\|aws-us-gov):amplifygen3:[a-z0-9-]+:[0-9]{12}:network-connector/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?$` | The Amazon Resource Name (ARN) of the network connector used for VPC access at runtime. |

### EnvironmentPermissionsConfigRequest

- Kind: structure
- The IAM role settings for an environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExecutionRoleArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the IAM role for the environment. |
| `PermissionMode` | [EnvironmentRolePermissionMode](shapes-1.md#environmentrolepermissionmode) | no |  | The permission mode for the environment's IAM role. The default is SCOPED. |

### EnvironmentRolePermissionMode

- Kind: enum

| Value | Description |
|---|---|
| `SCOPED` |  |
| `FULL` |  |

### EnvironmentSourceConfig

- Kind: union
- The source configuration for an environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GitSource` | [EnvironmentGitSource](shapes-1.md#environmentgitsource) | no |  | The Git source information. |

### EnvironmentSourceConfigRequest

- Kind: union
- The source configuration to apply to an environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GitSource` | [EnvironmentGitSourceRequest](shapes-1.md#environmentgitsourcerequest) | no |  | The Git source information. |

### EnvironmentType

- Kind: enum

| Value | Description |
|---|---|
| `PRODUCTION` |  |
| `PREVIEW` |  |
| `CUSTOM` |  |

### EnvironmentUpdateBackendRequest

- Kind: structure
- The backend settings to update for an environment. If you omit a member, that setting is unchanged.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Auth` | string | no | length 2..32768 | The authentication settings for the environment's backend, as a JSON document. If you omit this, the stored settings are unchanged. Specify an empty JSON object ({}) to reset the settings to the defaults. |
| `Database` | [DatabaseConfigRequest](shapes-1.md#databaseconfigrequest) | no |  | The database settings for the environment. If you omit this, the stored settings are unchanged. If you specify this, it replaces the stored settings, so a member that you omit uses the plan's default. A value above the limit of the account's plan causes the next deployment to fail, not this request, because the plan can change between the two. |
| `DatabaseLogConfig` | [DatabaseLogConfigRequest](shapes-1.md#databaselogconfigrequest) | no |  | The delivery settings for the environment's database logs. If you omit this, the stored settings are unchanged. You can specify this only when the app has a backend, unless the request only turns off delivery destinations. |

### EnvironmentUpdateNetworkConfigRequest

- Kind: structure
- The VPC network configuration to update for an environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BuildNetworkConnectorArn` | string | no | length 0..512; pattern `^(arn:(aws\|aws-cn\|aws-us-gov):amplifygen3:[a-z0-9-]+:[0-9]{12}:network-connector/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?)?$` | The Amazon Resource Name (ARN) of the network connector used for VPC access during builds. Set an empty value to remove it. |
| `ComputeNetworkConnectorArn` | string | no | length 0..512; pattern `^(arn:(aws\|aws-cn\|aws-us-gov):amplifygen3:[a-z0-9-]+:[0-9]{12}:network-connector/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?)?$` | The Amazon Resource Name (ARN) of the network connector used for VPC access at runtime. Set an empty value to remove it. |

### EnvironmentUpdateSourceConfigRequest

- Kind: union
- The source configuration to update for an environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GitSource` | [EnvironmentGitSourceRequest](shapes-1.md#environmentgitsourcerequest) | no |  | The Git source information. |
| `NoSource` | [NoSource](shapes-1.md#nosource) | no |  | Removes the configured source repository. |

### EnvironmentVariableInput

- Kind: structure
- An environment variable to set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^[a-zA-Z]([a-zA-Z0-9_])*$` | The key of the environment variable. |
| `Value` | string | yes | length 1..4096; sensitive | The value of the environment variable. |
| `Type` | [EnvironmentVariableType](shapes-1.md#environmentvariabletype) | yes |  | The type of the environment. |
| `Comment` | string | no | length 0..1024 | An optional comment describing the environment variable. |
| `Scope` | [EnvironmentVariableScope](shapes-1.md#environmentvariablescope) | no |  | The scope where the environment variable is available. Valid values are BUILD, RUNTIME, BACKEND, and ALL. The default is ALL. |

### EnvironmentVariableOutput

- Kind: structure
- An environment variable for an environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^[a-zA-Z]([a-zA-Z0-9_])*$` | The key of the environment variable. |
| `Value` | string | no | length 1..4096; sensitive | The value of the environment variable. Omitted for secrets. |
| `Type` | [EnvironmentVariableType](shapes-1.md#environmentvariabletype) | yes |  | The type of the environment variable. |
| `Comment` | string | no | length 0..1024 | An optional comment describing the environment variable. |
| `SourceIntegrationArn` | string | no | length 1..2048; pattern `^arn:aws[a-zA-Z-]*:amplifygen3:[a-z0-9-]+:[0-9]{12}:integration-configuration/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?$` | The Amazon Resource Name (ARN) of the integration that provides this environment variable, if any. |
| `Scope` | [EnvironmentVariableScope](shapes-1.md#environmentvariablescope) | no |  | The scope where the environment variable is available. |

### EnvironmentVariableScope

- Kind: enum

| Value | Description |
|---|---|
| `BUILD` |  |
| `RUNTIME` |  |
| `ALL` |  |
| `BACKEND` |  |

### EnvironmentVariableType

- Kind: enum

| Value | Description |
|---|---|
| `PLAINTEXT` |  |
| `SENSITIVE` |  |

### FileReference

- Kind: structure
- A file in a repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AbsolutePath` | string | yes |  | The path from the root of the repository, for example src/app/index.ts. |
| `RelativePath` | string | yes |  | The name relative to the folder that was listed, for example index.ts. |

### FolderReference

- Kind: structure
- A folder in a repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AbsolutePath` | string | yes |  | The path from the root of the repository, for example src/app. |
| `RelativePath` | string | yes |  | The name relative to the folder that was listed, for example app. |

### ForkPullRequestAcceptanceOutcome

- Kind: enum

| Value | Description |
|---|---|
| `ACCEPTED` |  |
| `ALREADY_ACCEPTED` |  |

### GitBranchSummary

- Kind: structure
- A branch of a repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | The name of the branch. |

### GitConnectionDisconnectedException

- Kind: structure (error, client, HTTP 409)
- The Git connection doesn't exist, or the Git provider no longer accepts its access. For example, the app was uninstalled or access was revoked. Reconnect the Git provider account, and then try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A message that describes the error. |

### GitConnectionSummary

- Kind: structure
- A Git provider account that is connected to your AWS account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Provider` | [GitProvider](shapes-1.md#gitprovider) | yes |  | The Git provider. |
| `Owner` | string | yes |  | The account that the Git connection is for. The value depends on the provider:<br>- For GitHub, this is the user or organization name.<br>- For GitLab, this is the user name. |

### GitProvider

- Kind: enum
- The Git provider. Supported providers are GitHub and GitLab.

| Value | Description |
|---|---|
| `GITHUB` |  |
| `GITLAB` |  |

### GradualRolloutStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `COMPLETED` |  |
| `CANCELLED` |  |

### IamIdentityCenterConfig

- Kind: structure
- The IAM Identity Center settings for an identity provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM Identity Center instance. |
| `GroupId` | string | no |  | The ID of the IAM Identity Center group that is granted access. |

### IdentityProviderConfig

- Kind: union
- The identity provider configuration for a Gen 3 app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Oidc` | [OidcConfigOutput](shapes-1.md#oidcconfigoutput) | no |  | The OpenID Connect (OIDC) settings. |
| `IamIdentityCenter` | [IamIdentityCenterConfig](shapes-1.md#iamidentitycenterconfig) | no |  | The IAM Identity Center settings. |

### IdentityProviderConfigRequest

- Kind: union
- The identity provider configuration to apply to a Gen 3 app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Oidc` | [OidcConfig](shapes-1.md#oidcconfig) | no |  | The OpenID Connect (OIDC) settings. |
| `IamIdentityCenter` | [IamIdentityCenterConfig](shapes-1.md#iamidentitycenterconfig) | no |  | The IAM Identity Center settings. |

### IdentityProviderStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `UPDATING` |  |
| `ROLLED_BACK` |  |

### IntegrationConnectionSummary

- Kind: structure
- Summary information for an integration connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ConnectionId` | string | yes | length 1..64 | The ID of the integration connection. |
| `IntegrationName` | string | yes | length 1..140; pattern `^[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?$` | The name of the integration. |
| `IntegrationArn` | string | yes | length 1..2048 | The Amazon Resource Name (ARN) of the integration. |
| `EnvironmentArn` | string | yes | length 1..512 | The Amazon Resource Name (ARN) of the environment. |
| `CreatedAt` | timestamp | yes |  | The time at which the integration connection was created. The value is in ISO-8601 format. |
| `UpdatedAt` | timestamp | no |  | The time at which the integration connection was last updated. The value is in ISO-8601 format. |

### IntegrationEnvironmentVariable

- Kind: structure
- An environment variable provided by an integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^[a-zA-Z]([a-zA-Z0-9_])*$` | The key of the environment variable. |
| `KeyOverride` | string | no | length 1..128; pattern `^[a-zA-Z]([a-zA-Z0-9_])*$` | An alternate key to expose the environment variable under in your environment. |
| `Value` | string | no | length 1..4096; sensitive | The value of the environment variable. Omitted for secrets. |
| `Type` | [EnvironmentVariableType](shapes-1.md#environmentvariabletype) | no |  | The type of the environment variable. |

### IntegrationEnvironmentVariableDescriptor

- Kind: structure
- An environment variable declared by an integration type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^[a-zA-Z]([a-zA-Z0-9_])*$` | The key of the environment variable. |

### IntegrationEnvironmentVariableInput

- Kind: structure
- An environment variable to set for an integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^[a-zA-Z]([a-zA-Z0-9_])*$` | The key of the environment variable. |
| `KeyOverride` | string | no | length 1..128; pattern `^[a-zA-Z]([a-zA-Z0-9_])*$` | An alternate key to expose the environment variable under in your environment. |
| `Value` | string | no | length 1..4096; sensitive | The value of the environment variable. |
| `Type` | [EnvironmentVariableType](shapes-1.md#environmentvariabletype) | no |  | The type of the environment variable. |

### IntegrationType

- Kind: structure
- An available integration type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..256 | The ID of the integration. |
| `Name` | string | yes |  | The name of the resource. |
| `EnvironmentVariables` | list<[IntegrationEnvironmentVariableDescriptor](shapes-1.md#integrationenvironmentvariabledescriptor)> | yes |  | The environment variables. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An internal error occurred. Retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | A message that describes the error. |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before you retry the request. |

### MigrationStep

- Kind: structure
- The database migration step of a deployment. A step with no migrations to apply succeeds with an empty list of applied migrations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [DeploymentStepStatus](shapes-1.md#deploymentstepstatus) | yes |  | The status of the step. |
| `StartedAt` | timestamp | no |  | The time at which the step started. |
| `EndedAt` | timestamp | no |  | The time at which the step ended. |
| `AppliedMigrationNames` | list<string> | no | length ..200 | The names of the migrations that the step applied. |
| `SkippedMigrationNames` | list<string> | no | length ..200 | The names of the migrations that the step skipped. |

### NetworkConnectorStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `CREATE_FAILED` |  |
| `UPDATING` |  |
| `UPDATE_FAILED` |  |
| `DELETING` |  |
| `DELETE_FAILED` |  |

### NetworkConnectorSummary

- Kind: structure
- Summary information for a network connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkConnectorName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?$` | The name of the network connector. |
| `NetworkConnectorArn` | string | yes | length 1..512; pattern `^arn:(aws\|aws-cn\|aws-us-gov):amplifygen3:[a-z0-9-]+:[0-9]{12}:network-connector/[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?$` | The Amazon Resource Name (ARN) of the network connector. |
| `Status` | [NetworkConnectorStatus](shapes-1.md#networkconnectorstatus) | yes |  | The status of the network connector. |
| `StatusReason` | string | no |  | The reason for the status. |

### NoSource

- Kind: structure
- Indicates that no source repository is configured.

(no members)

### OidcConfig

- Kind: structure
- The OpenID Connect (OIDC) settings for an identity provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IssuerUrl` | string | yes | length 8..2048; pattern `^https://.*$` | The issuer URL for the OpenID Connect (OIDC) provider. |
| `ClientId` | string | yes | length 1..256 | The client ID for the identity provider. |
| `ClientSecret` | string | yes | length 1..4096; sensitive | The client secret for the identity provider. |
| `TokenType` | [AccessControlTokenType](shapes-1.md#accesscontroltokentype) | no |  | The type of token used to authorize requests. |
| `TokenValidations` | list<string> | no | length ..10 | The validations applied to tokens. |
| `AuthorizationEndpoint` | string | no | pattern `^https://.*$` | The authorization endpoint of the OpenID Connect (OIDC) provider. |
| `TokenEndpoint` | string | no | pattern `^https://.*$` | The token endpoint of the OpenID Connect (OIDC) provider. |
| `GrantType` | [AccessControlGrantType](shapes-1.md#accesscontrolgranttype) | no |  | The OAuth grant type used to obtain tokens. |
| `RefreshTokenStrategy` | [RefreshTokenStrategy](shapes-1.md#refreshtokenstrategy) | no |  | The strategy used to obtain refresh tokens. |
| `AuthorizeRequestParams` | map<string, string> | no | length ..20 | Additional parameters to include in the authorization request. |
| `TokenRequestParams` | map<string, string> | no | length ..20 | Additional parameters to include in the token request. |

### OidcConfigOutput

- Kind: structure
- The OpenID Connect (OIDC) settings for an identity provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IssuerUrl` | string | no |  | The issuer URL for the OpenID Connect (OIDC) provider. |
| `ClientId` | string | no |  | The client ID for the identity provider. |
| `TokenType` | [AccessControlTokenType](shapes-1.md#accesscontroltokentype) | no |  | The type of token used to authorize requests. |
| `TokenValidations` | list<string> | no | length ..10 | The validations applied to tokens. |
| `AuthorizationEndpoint` | string | no |  | The authorization endpoint of the OpenID Connect (OIDC) provider. |
| `TokenEndpoint` | string | no |  | The token endpoint of the OpenID Connect (OIDC) provider. |
| `GrantType` | [AccessControlGrantType](shapes-1.md#accesscontrolgranttype) | no |  | The OAuth grant type used to obtain tokens. |
| `RefreshTokenStrategy` | [RefreshTokenStrategy](shapes-1.md#refreshtokenstrategy) | no |  | The strategy used to obtain refresh tokens. |
| `AuthorizeRequestParams` | map<string, string> | no | length ..20 | Additional parameters to include in the authorization request. |
| `TokenRequestParams` | map<string, string> | no | length ..20 | Additional parameters to include in the token request. |

### OwnershipVerificationStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING_VERIFICATION` |  |
| `VERIFIED` |  |
| `FAILED` |  |

### PlanTier

- Kind: enum

| Value | Description |
|---|---|
| `BASIC` |  |
| `PRO` |  |

### ProviderType

- Kind: enum

| Value | Description |
|---|---|
| `OIDC` |  |
| `IAM_IDENTITY_CENTER` |  |

### PublishableKeyAction

- Kind: enum

| Value | Description |
|---|---|
| `REUSE` |  |
| `CREATE_NEW` |  |

### RedirectRouting

- Kind: structure
- The redirect settings for a domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetUrl` | string | yes | length 8..2048; pattern `^https://.*$` | The URL to redirect requests to. |
| `StatusCode` | [RedirectStatusCode](shapes-1.md#redirectstatuscode) | yes |  | The HTTP status code to return for the redirect. |

### RedirectStatusCode

- Kind: enum

| Value | Description |
|---|---|
| `HTTP_301` |  |
| `HTTP_302` |  |
| `HTTP_307` |  |
| `HTTP_308` |  |

### RefreshTokenStrategy

- Kind: enum

| Value | Description |
|---|---|
| `OFFLINE_ACCESS_SCOPE` |  |
| `NO_SCOPE` |  |

### RegionLimit

- Kind: structure
- A Region where the account's usage of a limit exceeds the target plan's limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Region` | string | yes |  | The AWS Region. |
| `Current` | integer | yes |  | The account's current usage in the Region. |
| `TargetLimit` | integer | yes |  | The target plan's limit for the Region. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/amplifygen3/service/2025-09-18/amplifygen3-2025-09-18.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
