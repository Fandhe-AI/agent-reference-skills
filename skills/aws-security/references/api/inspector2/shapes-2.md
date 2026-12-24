---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/inspector2/service/2020-06-08/inspector2-2020-06-08.json
---

# Inspector2 data types (inspector2) (part 2/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `inspector2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/inspector2/service/2020-06-08/inspector2-2020-06-08.json#L17354-L17360 (shape `OneTimeSchedule`, lines 17354-17360 of the model file, verbatim):

```json
    "com.amazonaws.inspector2#OneTimeSchedule": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>A one time schedule.</p>"
      }
    },
```

## Options / Props

### Account

- Kind: structure
- An Amazon Web Services account within your environment that Amazon Inspector has been enabled for.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | length 12..12; pattern `^\d{12}$` | The ID of the Amazon Web Services account. |
| `status` | string | yes |  | The status of Amazon Inspector for the account. |
| `resourceStatus` | [ResourceStatus](shapes-2.md#resourcestatus) | yes |  | Details of the status of Amazon Inspector scans by resource type. |

### AccountAggregationResponse

- Kind: structure
- An aggregation of findings by Amazon Web Services account ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID. |
| `severityCounts` | [SeverityCounts](shapes-2.md#severitycounts) | no |  | The number of findings by severity. |
| `exploitAvailableCount` | long | no |  | The number of findings that have an exploit available. |
| `fixAvailableCount` | long | no |  | Details about the number of fixes. |

### AccountState

- Kind: structure
- An object with details the status of an Amazon Web Services account within your Amazon Inspector environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID. |
| `state` | [State](shapes-2.md#state) | yes |  | An object detailing the status of Amazon Inspector for the account. |
| `resourceState` | [ResourceState](shapes-2.md#resourcestate) | yes |  | An object detailing which resources Amazon Inspector is enabled to scan for the account. |

### AmiAggregation

- Kind: structure
- The details that define an aggregation based on Amazon machine images (AMIs).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `amis` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The IDs of AMIs to aggregate findings for. |
| `sortOrder` | string | no |  | The order to sort results by. |
| `sortBy` | string | no |  | The value to sort results by. |
| `scanSources` | list<string> | no | length 1..2 | The scan sources to filter the aggregation results by. |

### AmiAggregationResponse

- Kind: structure
- A response that contains the results of a finding aggregation by AMI.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ami` | string | yes | pattern `^ami-([a-z0-9]{8}\|[a-z0-9]{17}\|\*)$` | The ID of the AMI that findings were aggregated for. |
| `accountId` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID for the AMI. |
| `cloudProvider` | string | no |  | The cloud service provider associated with this Amazon Machine Image (AMI) aggregation. Valid values:<br>- `AWS` – Findings from Amazon Web Services resources.<br>- `AZURE` – Findings from Microsoft Azure resources.<br>- `GCP` – Findings from Google Cloud Platform (GCP) resources. |
| `cloudPartition` | string | no | length 1..64; pattern `^(aws(-[a-z]+)*\|Azure[A-Za-z]+)$` | The cloud infrastructure partition associated with this AMI aggregation. Valid values:<br>- `aws` – Amazon Web Services commercial Regions.<br>- `aws-cn` – Amazon Web Services China Regions.<br>- `aws-us-gov` – Amazon Web Services GovCloud (US) Regions.<br>- `AzureCloud` – Azure commercial Regions. |
| `cloudRegion` | string | no | length 1..64; pattern `^([a-z]{2}(-[a-z]+)+-\d+\|[a-z][a-z0-9]+\|[a-z]+-[a-z]+[0-9]+(-[a-z])?)$` | The cloud Region associated with this AMI aggregation. The value format depends on the cloud provider:<br>- An Amazon Web Services Region, such as `us-east-1`.<br>- An Azure region, such as `eastus`.<br>- A Google Cloud Platform (GCP) location, such as the region `us-central1` or the zone `us-central1-a`. |
| `cloudOrgId` | string | no | length 6..36; pattern `^(o-[a-z0-9]{10,32}\|[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\|[0-9]{6,30})$` | The cloud organization ID for the AMI aggregation. |
| `cloudAccountId` | string | no | length 6..36; pattern `^(\d{12}\|[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\|[a-z][a-z0-9-]{4,28}[a-z0-9])$` | The cloud account ID for the AMI aggregation. |
| `severityCounts` | [SeverityCounts](shapes-2.md#severitycounts) | no |  | An object that contains the count of matched findings per severity. |
| `affectedInstances` | long | no |  | The IDs of Amazon EC2 instances using this AMI. |
| `scanSource` | string | no |  | The source of the scan that generated the findings for the Amazon Machine Image (AMI). |

### AwsEcrContainerAggregation

- Kind: structure
- An aggregation of information about Amazon ECR containers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceIds` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The container resource IDs. |
| `imageShas` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The image SHA values. |
| `repositories` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The container repositories. |
| `architectures` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The architecture of the containers. |
| `imageTags` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The image tags. |
| `sortOrder` | string | no |  | The sort order (ascending or descending). |
| `sortBy` | string | no |  | The value to sort by. |
| `lastInUseAt` | list<[DateFilter](shapes-1.md#datefilter)> | no | length 1..10 | The last time an Amazon ECR image was used in an Amazon ECS task or Amazon EKS pod. |
| `inUseCount` | list<[NumberFilter](shapes-2.md#numberfilter)> | no | length 1..10 | The number of Amazon ECS tasks or Amazon EKS pods where the Amazon ECR container image is in use. |

### AwsEcrContainerAggregationResponse

- Kind: structure
- An aggregation of information about Amazon ECR containers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceId` | string | yes | length 1.. | The resource ID of the container. |
| `imageSha` | string | no |  | The SHA value of the container image. |
| `repository` | string | no |  | The container repository. |
| `architecture` | string | no |  | The architecture of the container. |
| `imageTags` | list<string> | no |  | The container image stags. |
| `accountId` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID of the account that owns the container. |
| `severityCounts` | [SeverityCounts](shapes-2.md#severitycounts) | no |  | The number of finding by severity. |
| `lastInUseAt` | timestamp | no |  | The last time an Amazon ECR image was used in an Amazon ECS task or Amazon EKS pod. |
| `inUseCount` | long | no |  | The number of Amazon ECS tasks or Amazon EKS pods where the Amazon ECR container image is in use. |

### AwsLambdaFunctionDetails

- Kind: structure
- A summary of information about the Amazon Web Services Lambda function.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `functionName` | string | yes | pattern `^[a-zA-Z0-9-_\.]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$` | The name of the Amazon Web Services Lambda function. |
| `runtime` | string | yes |  | The runtime environment for the Amazon Web Services Lambda function. |
| `codeSha256` | string | yes | length 1.. | The SHA256 hash of the Amazon Web Services Lambda function's deployment package. |
| `version` | string | yes | pattern `^(\$LATEST\|[0-9]+)$` | The version of the Amazon Web Services Lambda function. |
| `executionRoleArn` | string | yes | pattern `^arn:(aws[a-zA-Z-]*)?:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Web Services Lambda function's execution role. |
| `layers` | list<string> | no | length 1..5 | The Amazon Web Services Lambda function's [layers](https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html). A Lambda function can have up to five layers. |
| `vpcConfig` | [LambdaVpcConfig](shapes-2.md#lambdavpcconfig) | no |  | The Amazon Web Services Lambda function's networking configuration. |
| `packageType` | string | no |  | The type of deployment package. Set to `Image` for container image and set `Zip` for .zip file archive. |
| `architectures` | list<string> | no | length 1..1 | The instruction set architecture that the Amazon Web Services Lambda function supports. Architecture is a string array with one of the valid values. The default architecture value is `x86_64`. |
| `lastModifiedAt` | timestamp | no |  | The date and time that a user last updated the configuration, in [ISO 8601 format](https://www.iso.org/iso-8601-date-and-time-format.html) |

### AzureProviderDetailCreate

- Kind: structure
- The Azure-specific configuration details for creating a connector, including the Amazon Web Services Config connector association, scan scope, and regions to scan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `awsConfigConnectorArn` | string | yes | length 1..512; pattern `^arn:([^:]+):config:([^:]+):([^:]+):connector/([^/]+)/([^/]+)/([^/:\s]+)$` | The ARN of the Amazon Web Services Config connector to associate with this connector. |
| `scopeConfiguration` | [AzureScopeConfigurationInput](shapes-2.md#azurescopeconfigurationinput) | yes |  | The scope configuration that defines which Azure resources to scan. |
| `azureRegions` | list<string> | yes | length 1..100 | The Azure regions to scan. |
| `autoInstallVMScanner` | boolean | no | model default `true` | Specifies whether to automatically install the VM scanner on connected Azure resources. Defaults to `true`. |

### AzureProviderDetailUpdate

- Kind: structure
- The Azure-specific configuration details for updating a connector, including the scan scope and regions to scan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `azureRegions` | list<string> | no | length 1..100 | The updated Azure regions to scan. |
| `scopeConfiguration` | [AzureScopeConfigurationInput](shapes-2.md#azurescopeconfigurationinput) | no |  | The updated scope configuration that defines which Azure resources to scan. |
| `autoInstallVMScanner` | boolean | no |  | Specifies whether to automatically install the VM scanner on connected Azure resources. |

### AzureScopeConfiguration

- Kind: structure
- The scope of Azure resources that Amazon Inspector scans, defined separately for VM, container image, and serverless scanning. Returned as part of a connector's configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vmScanning` | [ScopeConfiguration](shapes-2.md#scopeconfiguration) | no |  | The scope configuration for VM scanning. |
| `containerImageScanning` | [ScopeConfiguration](shapes-2.md#scopeconfiguration) | no |  | The scope configuration for container image scanning. |
| `serverlessScanning` | [ScopeConfiguration](shapes-2.md#scopeconfiguration) | no |  | The scope configuration for serverless scanning. |

### AzureScopeConfigurationInput

- Kind: structure
- The scope of Azure resources to scan, defined separately for VM, container image, and serverless scanning. Provide this when you create or update an Azure connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vmScanning` | [ScopeConfigurationInput](shapes-2.md#scopeconfigurationinput) | no |  | The scope configuration input for VM scanning. |
| `containerImageScanning` | [ScopeConfigurationInput](shapes-2.md#scopeconfigurationinput) | no |  | The scope configuration input for container image scanning. |
| `serverlessScanning` | [ScopeConfigurationInput](shapes-2.md#scopeconfigurationinput) | no |  | The scope configuration input for serverless scanning. |

### CisCheckAggregation

- Kind: structure
- A CIS check.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scanArn` | string | yes | pattern `^arn:aws(-us-gov\|-cn)?:inspector2:[-.a-z0-9]{0,20}:\d{12}:owner/(\d{12}\|o-[a-z0-9]{10,32})/cis-scan/[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The scan ARN for the CIS check scan ARN. |
| `checkId` | string | no |  | The check ID for the CIS check. |
| `title` | string | no |  | The CIS check title. |
| `checkDescription` | string | no |  | The description for the CIS check. |
| `level` | [CisSecurityLevel](shapes-1.md#cissecuritylevel) | no |  | The CIS check level. |
| `accountId` | string | no | length 12..12; pattern `^\d{12}$` | The account ID for the CIS check. |
| `statusCounts` | [StatusCounts](shapes-2.md#statuscounts) | no |  | The CIS check status counts. |
| `platform` | string | no |  | The CIS check platform. |

### CisTargetResourceAggregation

- Kind: structure
- The CIS target resource aggregation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scanArn` | string | yes | pattern `^arn:aws(-us-gov\|-cn)?:inspector2:[-.a-z0-9]{0,20}:\d{12}:owner/(\d{12}\|o-[a-z0-9]{10,32})/cis-scan/[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The scan ARN for the CIS target resource. |
| `targetResourceId` | string | no | length 10..1024; pattern `(^arn:.*:ecr:.*:\d{12}:repository\/[a-zA-Z0-9._\/-]+(\/sha256:[a-z0-9]{64})?$)\|(^i-([a-z0-9]{8}\|[a-z0-9]{17}\|\\*)$\|(^arn:(aws[a-zA-Z-]*)?:lambda:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_\.]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$)\|(^arn:(aws[a-zA-Z-]*)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:codesecurity-integration\/[a-f0-9-]{36}\/project-[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$))\|(^\/subscriptions\/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}\/resourcegroups\/[a-z0-9_\-\.()]+\/providers\/(microsoft\.compute\/virtualmachines\/[a-z0-9_\-]+\|microsoft\.web\/sites\/[a-z0-9_\-]+\|microsoft\.containerregistry\/registries\/[a-z0-9_\-]+(\/repositories\/[a-z0-9_\-\/]+\/images?\/sha256:[a-f0-9]{64})?)$)` | The ID of the target resource. |
| `accountId` | string | no | length 12..12; pattern `^\d{12}$` | The account ID for the CIS target resource. |
| `targetResourceTags` | map<string, list<string>> | no | length 1..5 | The tag for the target resource. |
| `statusCounts` | [StatusCounts](shapes-2.md#statuscounts) | no |  | The target resource status counts. |
| `platform` | string | no |  | The platform for the CIS target resource. |
| `targetStatus` | [CisTargetStatus](shapes-1.md#cistargetstatus) | no |  | The status of the target resource. |
| `targetStatusReason` | [CisTargetStatusReason](shapes-1.md#cistargetstatusreason) | no |  | The reason for the target resource. |

### CodeRepositoryAggregation

- Kind: structure
- The details that define an aggregation based on code repositories.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `projectNames` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The project names to include in the aggregation results. |
| `providerTypes` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The repository provider types to include in the aggregation results. |
| `sortOrder` | string | no |  | The order to sort results by (ascending or descending) in the code repository aggregation. |
| `sortBy` | string | no |  | The value to sort results by in the code repository aggregation. |
| `resourceIds` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The resource IDs to include in the aggregation results. |

### CodeRepositoryAggregationResponse

- Kind: structure
- A response that contains the results of a finding aggregation by code repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `projectNames` | string | yes |  | The names of the projects associated with the code repository. |
| `providerType` | string | no |  | The type of repository provider for the code repository. |
| `severityCounts` | [SeverityCounts](shapes-2.md#severitycounts) | no |  |  |
| `exploitAvailableActiveFindingsCount` | long | no |  | The number of active findings that have an exploit available for the code repository. |
| `fixAvailableActiveFindingsCount` | long | no |  | The number of active findings that have a fix available for the code repository. |
| `accountId` | string | no |  | The Amazon Web Services account ID associated with the code repository. |
| `resourceId` | string | no |  | The resource ID of the code repository. |

### CodeRepositoryMetadata

- Kind: structure
- Contains metadata information about a code repository that is being scanned by Amazon Inspector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `projectName` | string | yes | length 1..300 | The name of the project in the code repository. |
| `integrationArn` | string | no | pattern `^arn:(aws[a-zA-Z-]*)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:codesecurity-integration\/[a-f0-9-]{36}$` | The Amazon Resource Name (ARN) of the code security integration associated with the repository. |
| `providerType` | string | yes | length 1..300 | The type of repository provider (such as GitHub, GitLab, etc.). |
| `providerTypeVisibility` | string | yes | length 1..300 | The visibility setting of the repository (public or private). |
| `lastScannedCommitId` | string | no | length ..40; pattern `^([a-f0-9]{40})$` | The ID of the last commit that was scanned in the repository. |
| `scanConfiguration` | [ProjectCodeSecurityScanConfiguration](shapes-2.md#projectcodesecurityscanconfiguration) | no |  | The scan configuration settings applied to the code repository. |
| `onDemandScan` | [CodeRepositoryOnDemandScan](shapes-2.md#coderepositoryondemandscan) | no |  | Information about on-demand scans performed on the repository. |

### CodeRepositoryOnDemandScan

- Kind: structure
- Contains information about on-demand scans performed on a code repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lastScannedCommitId` | string | no | length ..40; pattern `^([a-f0-9]{40})$` | The ID of the last commit that was scanned during an on-demand scan. |
| `lastScanAt` | timestamp | no |  | The timestamp when the last on-demand scan was performed. |
| `scanStatus` | [ScanStatus](shapes-2.md#scanstatus) | no |  |  |

### CodeSecurityIntegrationSummary

- Kind: structure
- A summary of information about a code security integration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `integrationArn` | string | yes | pattern `^arn:(aws[a-zA-Z-]*)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:codesecurity-integration/[a-f0-9-]{36}$` | The Amazon Resource Name (ARN) of the code security integration. |
| `name` | string | yes | length 1..60; pattern `^[a-zA-Z0-9-_$:.]*$` | The name of the code security integration. |
| `type` | [IntegrationType](shapes-2.md#integrationtype) | yes |  | The type of repository provider for the integration. |
| `status` | [IntegrationStatus](shapes-2.md#integrationstatus) | yes |  | The current status of the code security integration. |
| `statusReason` | string | yes |  | The reason for the current status of the code security integration. |
| `createdOn` | timestamp | yes |  | The timestamp when the code security integration was created. |
| `lastUpdateOn` | timestamp | yes |  | The timestamp when the code security integration was last updated. |

### CodeSecurityScanConfiguration

- Kind: structure
- Contains the configuration settings for code security scans.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `periodicScanConfiguration` | [PeriodicScanConfiguration](shapes-2.md#periodicscanconfiguration) | no |  | Configuration settings for periodic scans that run on a scheduled basis. |
| `continuousIntegrationScanConfiguration` | [ContinuousIntegrationScanConfiguration](shapes-1.md#continuousintegrationscanconfiguration) | no |  | Configuration settings for continuous integration scans that run automatically when code changes are made. |
| `ruleSetCategories` | list<[RuleSetCategory](shapes-2.md#rulesetcategory)> | yes | length 1..3 | The categories of security rules to be applied during the scan. |

### CodeSecurityScanConfigurationSummary

- Kind: structure
- A summary of information about a code security scan configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scanConfigurationArn` | string | yes | pattern `^arn:(aws[a-zA-Z-]*)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:owner/(\d{12}\|o-[a-z0-9]{10,32})/codesecurity-configuration/[a-f0-9-]{36}$` | The Amazon Resource Name (ARN) of the scan configuration. |
| `name` | string | yes | length 1..60; pattern `^[a-zA-Z0-9-_$:.]*$` | The name of the scan configuration. |
| `ownerAccountId` | string | yes | length 12..34; pattern `(^\d{12}$)\|(^o-[a-z0-9]{10,32}$)` | The Amazon Web Services account ID that owns the scan configuration. |
| `periodicScanFrequency` | [PeriodicScanFrequency](shapes-2.md#periodicscanfrequency) | no |  | The frequency at which periodic scans are performed. |
| `frequencyExpression` | string | no | length 1..256 | The schedule expression for periodic scans, in cron format. |
| `continuousIntegrationScanSupportedEvents` | list<[ContinuousIntegrationScanEvent](shapes-1.md#continuousintegrationscanevent)> | no | length 1..2 | The repository events that trigger continuous integration scans. |
| `ruleSetCategories` | list<[RuleSetCategory](shapes-2.md#rulesetcategory)> | yes | length 1..3 | The categories of security rules applied during the scan. |
| `scopeSettings` | [ScopeSettings](shapes-2.md#scopesettings) | no |  | The scope settings that define which repositories will be scanned. If the `ScopeSetting` parameter is `ALL` the scan configuration applies to all existing and future projects imported into Amazon Inspector. |

### Connector

- Kind: structure
- Describes a connector that links an external cloud provider to Amazon Inspector for vulnerability scanning.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectorArn` | string | yes | length 1..256; pattern `^arn:aws(-[a-z]+)*:inspector2:[a-z0-9-]+:[0-9]{12}:connector/([a-f0-9-]+\|aws-service-connector/.+/[a-f0-9-]+)$` | The Amazon Resource Name (ARN) of the connector. |
| `name` | string | no | length 1..50; pattern `^[\p{L}\p{N}_-]+$` | The name of the connector. |
| `description` | string | no | length 0..200; pattern `^[^\p{C}]*$` | A description of the connector. |
| `provider` | [ConnectorCloudProvider](shapes-1.md#connectorcloudprovider) | yes |  | The cloud provider for the connector. |
| `enablementStatus` | [EnablementStatus](shapes-1.md#enablementstatus) | no |  | The enablement status of the connector, which indicates whether the connector is active and scanning resources. |
| `enablementStatusReason` | string | no |  | Additional information about the current enablement status of the connector. |
| `health` | [ConnectorHealth](shapes-1.md#connectorhealth) | no |  | The health of the connector, which indicates whether Amazon Inspector can reach and scan the connected resources. |
| `createdAt` | timestamp | yes |  | The date and time when the connector was created. |
| `updatedAt` | timestamp | yes |  | The date and time when the connector was last updated. |
| `azureRegions` | list<string> | no | length 1..100 | The Azure regions configured for the connector. |
| `awsConfigConnectorArn` | string | no | length 1..512; pattern `^arn:([^:]+):config:([^:]+):([^:]+):connector/([^/]+)/([^/]+)/([^/:\s]+)$` | The ARN of the Amazon Web Services Config connector associated with this connector. |
| `scopeConfiguration` | [AzureScopeConfiguration](shapes-2.md#azurescopeconfiguration) | no |  | The Azure scope configuration for the connector. |
| `tags` | map<string, string> | no | length ..50 | The tags associated with the connector. |
| `autoInstallVMScanner` | boolean | no |  | Specifies whether the VM scanner is automatically installed on connected resources. |
| `gcpRegions` | list<string> | no | length 1..256 | The Google Cloud Platform (GCP) locations configured for the connector. |
| `gcpScopeConfiguration` | [GcpScopeConfiguration](shapes-2.md#gcpscopeconfiguration) | no |  | The Google Cloud Platform (GCP) scope configuration for the connector. |

### ConnectorFilterCriteria

- Kind: structure
- Contains the filter criteria for narrowing the results returned by a `ListConnectors` request. You can filter by connector ARN, Amazon Web Services account ID, Amazon Web Services Config connector ARN, connector type, or cloud provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectorArns` | list<[ConnectorArnFilter](shapes-1.md#connectorarnfilter)> | no | length ..25 | Filter by connector ARNs. |
| `accounts` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Filter by Amazon Web Services account IDs. |
| `awsConfigConnectorArns` | list<[AwsConfigConnectorArnFilter](shapes-1.md#awsconfigconnectorarnfilter)> | no | length ..1 | Filter by Amazon Web Services Config connector ARNs. |
| `connectorType` | list<[ConnectorTypeFilter](shapes-1.md#connectortypefilter)> | no | length ..1 | Filter by connector type. |
| `provider` | list<[ProviderFilter](shapes-2.md#providerfilter)> | no | length ..1 | Filter by cloud provider. |

### ContainerImageAggregation

- Kind: structure
- An aggregation of information about container images.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceIds` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The resource IDs to aggregate findings for. |
| `imageDigests` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The image digests to aggregate findings for. |
| `repositories` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The image repositories to aggregate findings for. |
| `registries` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The image registries to aggregate findings for. |
| `architectures` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The image architectures to aggregate findings for. |
| `imageTags` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The image tags to aggregate findings for. |
| `cloudProviders` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The cloud providers to aggregate findings for. Valid values:<br>- `AWS` – Findings from Amazon Web Services resources.<br>- `AZURE` – Findings from Microsoft Azure resources.<br>- `GCP` – Findings from Google Cloud Platform (GCP) resources. |
| `cloudPartitions` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The cloud partitions to aggregate findings for. Valid values:<br>- `aws` – Amazon Web Services commercial Regions.<br>- `aws-cn` – Amazon Web Services China Regions.<br>- `aws-us-gov` – Amazon Web Services GovCloud (US) Regions.<br>- `AzureCloud` – Azure commercial Regions. |
| `cloudRegions` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The cloud regions to aggregate findings for. The value format depends on the cloud provider:<br>- An Amazon Web Services Region, such as `us-east-1`.<br>- An Azure region, such as `eastus`.<br>- A Google Cloud Platform (GCP) location, such as the region `us-central1` or the zone `us-central1-a`. |
| `cloudOrgIds` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The cloud organization IDs to aggregate findings for. |
| `cloudAccountIds` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The cloud account IDs to aggregate findings for. |
| `lastInUseAt` | list<[DateFilter](shapes-1.md#datefilter)> | no | length 1..10 | The last in-use timestamps to aggregate findings for. |
| `inUseCount` | list<[NumberFilter](shapes-2.md#numberfilter)> | no | length 1..10 | The in-use counts to aggregate findings for. |
| `sortOrder` | string | no |  | The order to sort results by. Valid values are `ASC` and `DESC`. |
| `sortBy` | string | no |  | The value to sort results by. Specify a field name from the aggregation response, such as `CRITICAL`, `HIGH`, or `ALL`. |

### ContainerImageAggregationResponse

- Kind: structure
- A response that contains the results of a container image aggregation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceId` | string | yes | length 1.. | The resource ID for the container image. |
| `cloudProvider` | string | no |  | The cloud service provider associated with this container image aggregation. Valid values:<br>- `AWS` – Findings from Amazon Web Services resources.<br>- `AZURE` – Findings from Microsoft Azure resources.<br>- `GCP` – Findings from Google Cloud Platform (GCP) resources. |
| `cloudAccountId` | string | no | length 6..36; pattern `^(\d{12}\|[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\|[a-z][a-z0-9-]{4,28}[a-z0-9])$` | The cloud account ID for the container image aggregation. |
| `cloudPartition` | string | no | length 1..64; pattern `^(aws(-[a-z]+)*\|Azure[A-Za-z]+)$` | The cloud infrastructure partition associated with this container image aggregation. Valid values:<br>- `aws` – Amazon Web Services commercial Regions.<br>- `aws-cn` – Amazon Web Services China Regions.<br>- `aws-us-gov` – Amazon Web Services GovCloud (US) Regions.<br>- `AzureCloud` – Azure commercial Regions. |
| `cloudRegion` | string | no | length 1..64; pattern `^([a-z]{2}(-[a-z]+)+-\d+\|[a-z][a-z0-9]+\|[a-z]+-[a-z]+[0-9]+(-[a-z])?)$` | The cloud Region associated with this container image aggregation. The value format depends on the cloud provider:<br>- An Amazon Web Services Region, such as `us-east-1`.<br>- An Azure region, such as `eastus`.<br>- A Google Cloud Platform (GCP) location, such as the region `us-central1` or the zone `us-central1-a`. |
| `cloudOrgId` | string | no | length 6..36; pattern `^(o-[a-z0-9]{10,32}\|[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\|[0-9]{6,30})$` | The cloud organization ID for the container image aggregation. |
| `imageDigest` | string | no |  | The image digest for the container image. |
| `repository` | string | no |  | The repository for the container image. |
| `registry` | string | no |  | The registry for the container image. |
| `architecture` | string | no |  | The architecture of the container image. |
| `imageTags` | list<string> | no |  | The image tags attached to the container image. |
| `accountId` | string | no |  | The account ID associated with the container image. |
| `severityCounts` | [SeverityCounts](shapes-2.md#severitycounts) | no |  |  |
| `lastInUseAt` | timestamp | no |  | The last time the container image was in use. |
| `inUseCount` | long | no |  | The number of times the container image is in use. |
| `exploitAvailableActiveFindingsCount` | long | no |  | The number of active findings with an exploit available for the container image. |
| `fixAvailableActiveFindingsCount` | long | no |  | The number of active findings with a fix available for the container image. |

### Ec2InstanceAggregation

- Kind: structure
- The details that define an aggregation based on Amazon EC2 instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `amis` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The AMI IDs associated with the Amazon EC2 instances to aggregate findings for. |
| `operatingSystems` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The operating system types to aggregate findings for. Valid values must be uppercase and underscore separated, examples are `ORACLE_LINUX_7` and `ALPINE_LINUX_3_8`. |
| `instanceIds` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The Amazon EC2 instance IDs to aggregate findings for. |
| `instanceTags` | list<[MapFilter](shapes-2.md#mapfilter)> | no | length 1..10 | The Amazon EC2 instance tags to aggregate findings for. |
| `sortOrder` | string | no |  | The order to sort results by. |
| `sortBy` | string | no |  | The value to sort results by. |

### Ec2InstanceAggregationResponse

- Kind: structure
- A response that contains the results of a finding aggregation by Amazon EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceId` | string | yes | length 1.. | The Amazon EC2 instance ID. |
| `ami` | string | no | pattern `^ami-([a-z0-9]{8}\|[a-z0-9]{17}\|\*)$` | The Amazon Machine Image (AMI) of the Amazon EC2 instance. |
| `operatingSystem` | string | no |  | The operating system of the Amazon EC2 instance. |
| `instanceTags` | map<string, string> | no |  | The tags attached to the instance. |
| `accountId` | string | no |  | The Amazon Web Services account for the Amazon EC2 instance. |
| `severityCounts` | [SeverityCounts](shapes-2.md#severitycounts) | no |  | An object that contains the count of matched findings per severity. |
| `networkFindings` | long | no |  | The number of network findings for the Amazon EC2 instance. |

### FailedAccount

- Kind: structure
- An object with details on why an account failed to enable Amazon Inspector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID. |
| `status` | string | no |  | The status of Amazon Inspector for the account. |
| `resourceStatus` | [ResourceStatus](shapes-2.md#resourcestatus) | no |  | An object detailing which resources Amazon Inspector is enabled to scan for the account. |
| `errorCode` | string | yes |  | The error code explaining why the account failed to enable Amazon Inspector. |
| `errorMessage` | string | yes | length 1.. | The error message received when the account failed to enable Amazon Inspector. |

### FindingTypeAggregationResponse

- Kind: structure
- A response that contains the results of a finding type aggregation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no | length 12..12; pattern `^\d{12}$` | The ID of the Amazon Web Services account associated with the findings. |
| `severityCounts` | [SeverityCounts](shapes-2.md#severitycounts) | no |  | The value to sort results by. |
| `exploitAvailableCount` | long | no |  | The number of findings that have an exploit available. |
| `fixAvailableCount` | long | no |  | Details about the number of fixes. |
| `cloudProvider` | string | no |  | The cloud service provider associated with this finding type aggregation. Valid values:<br>- `AWS` – Findings from Amazon Web Services resources.<br>- `AZURE` – Findings from Microsoft Azure resources.<br>- `GCP` – Findings from Google Cloud Platform (GCP) resources. |
| `cloudAccountId` | string | no |  | The cloud account ID for the finding type aggregation. |
| `cloudOrgId` | string | no |  | The cloud organization ID for the finding type aggregation. |
| `cloudRegion` | string | no |  | The cloud Region associated with this finding type aggregation. The value format depends on the cloud provider:<br>- An Amazon Web Services Region, such as `us-east-1`.<br>- An Azure region, such as `eastus`.<br>- A Google Cloud Platform (GCP) location, such as the region `us-central1` or the zone `us-central1-a`. |
| `cloudPartition` | string | no |  | The cloud infrastructure partition associated with this finding type aggregation. Valid values:<br>- `aws` – Amazon Web Services commercial Regions.<br>- `aws-cn` – Amazon Web Services China Regions.<br>- `aws-us-gov` – Amazon Web Services GovCloud (US) Regions.<br>- `AzureCloud` – Azure commercial Regions. |

### GcpCapabilityScope

- Kind: structure
- The scope of Google Cloud Platform (GCP) resources that Amazon Inspector scans for a single scanning type, including the scope level, the targeted resources, and the current state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scopeType` | [ScopeType](shapes-2.md#scopetype) | yes |  | The type of scope: `ORGANIZATION`, which scans all projects in the GCP organization, or `PROJECT`, which scans only the specified GCP projects. |
| `scopeValues` | list<string> | no | length ..100 | The GCP project IDs to scan when `scopeType` is `PROJECT`. Not used when `scopeType` is `ORGANIZATION`. Amazon Inspector scans the organization of the Amazon Web Services Config connector. |
| `state` | [ScopeState](shapes-2.md#scopestate) | no |  | The current state of the scope configuration. |
| `stateReason` | string | no |  | The reason for the current state of the scope configuration. |

### GcpCapabilityScopeInput

- Kind: structure
- The scope of Google Cloud Platform (GCP) resources to scan for a single scanning type. Provide this as part of a `GcpScopeConfigurationInput` when you create or update a connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scopeType` | [ScopeType](shapes-2.md#scopetype) | yes |  | The type of scope: `ORGANIZATION`, which scans all projects in the GCP organization, or `PROJECT`, which scans only the specified GCP projects. |
| `scopeValues` | list<string> | no | length ..100 | The GCP project IDs to scan. Required when `scopeType` is `PROJECT`. Don't specify scope values when `scopeType` is `ORGANIZATION`. Amazon Inspector scans the organization of the Amazon Web Services Config connector. |

### GcpProviderDetailCreate

- Kind: structure
- The configuration details specific to Google Cloud Platform (GCP) for creating a connector, including the Amazon Web Services Config connector association, scan scope, and locations to scan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `awsConfigConnectorArn` | string | yes | length 1..512; pattern `^arn:([^:]+):config:([^:]+):([^:]+):connector/([^/]+)/([^/]+)/([^/:\s]+)$` | The ARN of the Amazon Web Services Config connector to associate with this connector. |
| `scopeConfiguration` | [GcpScopeConfigurationInput](shapes-2.md#gcpscopeconfigurationinput) | yes |  | The scope configuration that defines which GCP resources to scan. |
| `gcpRegions` | list<string> | yes | length 1..256 | The GCP locations to scan, such as regions, zones, multi-regions, or dual-regions. Specify `ALL` to scan all locations. |
| `autoInstallVMScanner` | boolean | no | model default `true` | Specifies whether to automatically install the VM scanner on connected GCP resources. Defaults to `true`. |

### GcpProviderDetailUpdate

- Kind: structure
- The configuration details specific to Google Cloud Platform (GCP) for updating a connector, including the scan scope and locations to scan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `gcpRegions` | list<string> | no | length 1..256 | The updated GCP locations to scan, such as regions, zones, multi-regions, or dual-regions. Specify `ALL` to scan all locations. |
| `scopeConfiguration` | [GcpScopeConfigurationInput](shapes-2.md#gcpscopeconfigurationinput) | no |  | The updated scope configuration that defines which GCP resources to scan. |
| `autoInstallVMScanner` | boolean | no |  | Specifies whether to automatically install the VM scanner on connected GCP resources. |

### GcpScopeConfiguration

- Kind: structure
- The scope of Google Cloud Platform (GCP) resources that Amazon Inspector scans, defined separately for VM, container image, and serverless scanning. Returned as part of a connector's configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vmScanning` | [GcpCapabilityScope](shapes-2.md#gcpcapabilityscope) | no |  | The scope configuration for VM scanning. |
| `containerImageScanning` | [GcpCapabilityScope](shapes-2.md#gcpcapabilityscope) | no |  | The scope configuration for container image scanning. |
| `serverlessScanning` | [GcpCapabilityScope](shapes-2.md#gcpcapabilityscope) | no |  | The scope configuration for serverless scanning. |

### GcpScopeConfigurationInput

- Kind: structure
- The scope of Google Cloud Platform (GCP) resources to scan, defined separately for VM, container image, and serverless scanning. Provide this when you create or update a GCP connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vmScanning` | [GcpCapabilityScopeInput](shapes-2.md#gcpcapabilityscopeinput) | no |  | The scope configuration input for VM scanning. |
| `containerImageScanning` | [GcpCapabilityScopeInput](shapes-2.md#gcpcapabilityscopeinput) | no |  | The scope configuration input for container image scanning. |
| `serverlessScanning` | [GcpCapabilityScopeInput](shapes-2.md#gcpcapabilityscopeinput) | no |  | The scope configuration input for serverless scanning. |

### GitHubEnterpriseServerAppRegistrationDetail

- Kind: structure
- Contains the details required to register the GitHub App on the GitHub Enterprise Server instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `manifestCode` | string | yes | length 1..1024; pattern `^[a-zA-Z0-9._~+/-]+$`; sensitive | The manifest code used to register the GitHub App on the GitHub Enterprise Server instance. |

### Image

- Kind: structure
- Contains details about a container image involved in a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | no | length 1.. | The name of the repository the container image resides in. |
| `registry` | string | no | length 1.. | The registry for the container image. |
| `imageTags` | list<string> | no |  | The image tags attached to the container image. |
| `imageDigest` | string | no | length 1.. | The image digest of the container image. |
| `pushedAt` | timestamp | no |  | The date and time the container image was pushed. |
| `architecture` | string | no | length 1.. | The architecture of the container image. |
| `author` | string | no |  | The author of the container image. |
| `inUseCount` | long | no | range 0.. | The number of times the container image is in use. |
| `lastInUseAt` | timestamp | no |  | The last time the container image was in use. |
| `platform` | string | no | length 1..1024 | The platform of the container image. |

### ImageLayerAggregation

- Kind: structure
- The details that define an aggregation based on container image layers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositories` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The repository associated with the container image hosting the layers. |
| `resourceIds` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The ID of the container image layer. |
| `layerHashes` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The hashes associated with the layers. |
| `cloudProviders` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The cloud providers to aggregate findings for. Valid values:<br>- `AWS` – Findings from Amazon Web Services resources.<br>- `AZURE` – Findings from Microsoft Azure resources.<br>- `GCP` – Findings from Google Cloud Platform (GCP) resources. |
| `cloudAccountIds` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The cloud account IDs to aggregate findings for. |
| `cloudOrgIds` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The cloud organization IDs to aggregate findings for. |
| `cloudRegions` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The cloud regions to aggregate findings for. The value format depends on the cloud provider:<br>- An Amazon Web Services Region, such as `us-east-1`.<br>- An Azure region, such as `eastus`.<br>- A Google Cloud Platform (GCP) location, such as the region `us-central1` or the zone `us-central1-a`. |
| `cloudPartitions` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The cloud partitions to aggregate findings for. Valid values:<br>- `aws` – Amazon Web Services commercial Regions.<br>- `aws-cn` – Amazon Web Services China Regions.<br>- `aws-us-gov` – Amazon Web Services GovCloud (US) Regions.<br>- `AzureCloud` – Azure commercial Regions. |
| `sortOrder` | string | no |  | The order to sort results by. |
| `sortBy` | string | no |  | The value to sort results by. |

### ImageLayerAggregationResponse

- Kind: structure
- A response that contains the results of a finding aggregation by image layer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repository` | string | yes | length 1.. | The repository the layer resides in. |
| `resourceId` | string | yes | length 1.. | The resource ID of the container image layer. |
| `layerHash` | string | yes | length 1.. | The layer hash. |
| `accountId` | string | yes | length 12..12; pattern `^\d{12}$` | The ID of the Amazon Web Services account that owns the container image hosting the layer image. |
| `cloudProvider` | string | no |  | The cloud service provider associated with this image layer aggregation. Valid values:<br>- `AWS` – Findings from Amazon Web Services resources.<br>- `AZURE` – Findings from Microsoft Azure resources.<br>- `GCP` – Findings from Google Cloud Platform (GCP) resources. |
| `cloudAccountId` | string | no |  | The cloud account ID for the image layer aggregation. |
| `cloudOrgId` | string | no |  | The cloud organization ID for the image layer aggregation. |
| `cloudRegion` | string | no |  | The cloud Region associated with this image layer aggregation. The value format depends on the cloud provider:<br>- An Amazon Web Services Region, such as `us-east-1`.<br>- An Azure region, such as `eastus`.<br>- A Google Cloud Platform (GCP) location, such as the region `us-central1` or the zone `us-central1-a`. |
| `cloudPartition` | string | no |  | The cloud infrastructure partition associated with this image layer aggregation. Valid values:<br>- `aws` – Amazon Web Services commercial Regions.<br>- `aws-cn` – Amazon Web Services China Regions.<br>- `aws-us-gov` – Amazon Web Services GovCloud (US) Regions.<br>- `AzureCloud` – Azure commercial Regions. |
| `severityCounts` | [SeverityCounts](shapes-2.md#severitycounts) | no |  | An object that represents the count of matched findings per severity. |

### InspectorScoreDetails

- Kind: structure
- Information about the Amazon Inspector score given to a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `adjustedCvss` | [CvssScoreDetails](shapes-1.md#cvssscoredetails) | no |  | An object that contains details about the CVSS score given to a finding. |

### IntegrationStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `IN_PROGRESS` |  |
| `ACTIVE` |  |
| `INACTIVE` |  |
| `DISABLING` |  |
| `ESTABLISHING_CONNECTION_IN_PROGRESS` |  |
| `ESTABLISHING_CONNECTION_COMPLETED` |  |
| `ESTABLISHING_CONNECTION_FAILED` |  |
| `PENDING_MANIFEST_CODE` |  |
| `DELETE_IN_PROGRESS` |  |
| `DELETE_FAILED` |  |

### IntegrationType

- Kind: enum

| Value | Description |
|---|---|
| `GITLAB_SELF_MANAGED` |  |
| `GITHUB` |  |
| `GITHUB_ENTERPRISE_SERVER` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The request has failed due to an internal failure of the Amazon Inspector service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before retrying the request. |

### LambdaFunctionAggregation

- Kind: structure
- The details that define a findings aggregation based on Amazon Web Services Lambda functions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceIds` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The resource IDs to include in the aggregation results. |
| `functionNames` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The Amazon Web Services Lambda function names to include in the aggregation results. |
| `runtimes` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | Returns findings aggregated by Amazon Web Services Lambda function runtime environments. |
| `functionTags` | list<[MapFilter](shapes-2.md#mapfilter)> | no | length 1..10 | The tags to include in the aggregation results. |
| `sortOrder` | string | no |  | The order to use for sorting the results. |
| `sortBy` | string | no |  | The finding severity to use for sorting the results. |

### LambdaFunctionAggregationResponse

- Kind: structure
- A response that contains the results of an Amazon Web Services Lambda function finding aggregation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceId` | string | yes | length 1.. | The resource IDs included in the aggregation results. |
| `functionName` | string | no |  | The Amazon Web Services Lambda function names included in the aggregation results. |
| `runtime` | string | no |  | The runtimes included in the aggregation results. |
| `lambdaTags` | map<string, string> | no |  | The tags included in the aggregation results. |
| `accountId` | string | no | length 12..12; pattern `^\d{12}$` | The ID of the Amazon Web Services account that owns the Amazon Web Services Lambda function. |
| `severityCounts` | [SeverityCounts](shapes-2.md#severitycounts) | no |  | An object that contains the counts of aggregated finding per severity. |
| `lastModifiedAt` | timestamp | no |  | The date that the Amazon Web Services Lambda function included in the aggregation results was last changed. |

### LambdaFunctionMetadata

- Kind: structure
- The Amazon Web Services Lambda function metadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `functionTags` | map<string, string> | no |  | The resource tags on an Amazon Web Services Lambda function. |
| `layers` | list<string> | no | length 0..5 | The layers for an Amazon Web Services Lambda function. A Lambda function can have up to five layers. |
| `functionName` | string | no |  | The name of a function. |
| `runtime` | string | no |  | An Amazon Web Services Lambda function's runtime. |

### LambdaLayerAggregation

- Kind: structure
- The details that define a findings aggregation based on an Amazon Web Services Lambda function's layers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `functionNames` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The names of the Amazon Web Services Lambda functions associated with the layers. |
| `resourceIds` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The resource IDs for the Amazon Web Services Lambda function layers. |
| `layerArns` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The Amazon Resource Name (ARN) of the Amazon Web Services Lambda function layer. |
| `sortOrder` | string | no |  | The order to use for sorting the results. |
| `sortBy` | string | no |  | The finding severity to use for sorting the results. |

### LambdaLayerAggregationResponse

- Kind: structure
- A response that contains the results of an Amazon Web Services Lambda function layer finding aggregation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `functionName` | string | yes | length 1.. | The names of the Amazon Web Services Lambda functions associated with the layers. |
| `resourceId` | string | yes | length 1.. | The Resource ID of the Amazon Web Services Lambda function layer. |
| `layerArn` | string | yes | length 1.. | The Amazon Resource Name (ARN) of the Amazon Web Services Lambda function layer. |
| `accountId` | string | yes | length 12..12; pattern `^\d{12}$` | The account ID of the Amazon Web Services Lambda function layer. |
| `severityCounts` | [SeverityCounts](shapes-2.md#severitycounts) | no |  | An object that contains the counts of aggregated finding per severity. |

### LambdaVpcConfig

- Kind: structure
- The VPC security groups and subnets that are attached to an Amazon Web Services Lambda function. For more information, see [VPC Settings](https://docs.aws.amazon.com/lambda/latest/dg/configuration-vpc.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `subnetIds` | list<string> | no | length ..16 | A list of VPC subnet IDs. |
| `securityGroupIds` | list<string> | no | length ..5 | The VPC security groups and subnets that are attached to an Amazon Web Services Lambda function. For more information, see [VPC Settings](https://docs.aws.amazon.com/lambda/latest/dg/configuration-vpc.html). |
| `vpcId` | string | no | pattern `^vpc-([a-z0-9]{8}\|[a-z0-9]{17}\|\*)$` | The ID of the VPC. |

### ListCisScansDetailLevel

- Kind: enum

| Value | Description |
|---|---|
| `ORGANIZATION` |  |
| `MEMBER` |  |

### ListCisScansSortBy

- Kind: enum

| Value | Description |
|---|---|
| `STATUS` |  |
| `SCHEDULED_BY` |  |
| `SCAN_START_DATE` |  |
| `FAILED_CHECKS` |  |

### MachineImageDetails

- Kind: structure
- Contains details about an Amazon Machine Image (AMI) that Amazon Inspector scanned directly.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `machineImageId` | string | yes | pattern `^ami-[0-9a-f]{8,17}$`; length 1.. | The ID of the machine image, for example `ami-0abcdef1234567890`. |
| `name` | string | no | length 1.. | The name of the machine image. |
| `ownerAccountId` | string | no | length 6..36; pattern `^(\d{12}\|[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\|[a-z][a-z0-9-]{4,28}[a-z0-9])$` | The ID of the account that owns the machine image. |
| `platform` | string | no | length 1..1024 | The operating system platform of the machine image. |
| `architecture` | string | no |  | The CPU architecture of the machine image, for example `x86_64` or `arm64`. |
| `creationDate` | timestamp | no |  | The date and time that the machine image was created. |
| `state` | string | no | length 1.. | The state of the machine image, for example `available`, `pending`, or `deregistered`. |
| `isPublic` | boolean | no |  | Indicates whether the machine image is shared publicly. |
| `rootDeviceType` | string | no | length 1.. | The root device type of the machine image, either `ebs` or `instance-store`. |
| `virtualizationType` | string | no | length 1.. | The virtualization type of the machine image, either `hvm` or `paravirtual`. |
| `sourceResourceId` | string | no | pattern `^i-[0-9a-f]{8,17}$`; length 1.. | The ID of the Amazon EC2 instance that the machine image was created from, if available. |

### MachineImageMetadata

- Kind: structure
- Contains metadata about a machine image associated with a covered resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | no |  | The tags associated with the machine image. |
| `platform` | string | no |  | The platform of the machine image. |

### MapFilter

- Kind: structure
- An object that describes details of a map filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `comparison` | string | yes |  | The operator to use when comparing values in the filter. |
| `key` | string | yes | length 1..128 | The tag key used in the filter. |
| `value` | string | no | length ..256 | The tag value used in the filter. |

### Member

- Kind: structure
- Details on a member account in your organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID of the member account. |
| `relationshipStatus` | string | no |  | The status of the member account. |
| `delegatedAdminAccountId` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID of the Amazon Inspector delegated administrator for this member account. |
| `updatedAt` | timestamp | no |  | A timestamp showing when the status of this member was last updated. |

### MemberAccountEc2DeepInspectionStatus

- Kind: structure
- An object that contains details about the status of Amazon Inspector deep inspection for a member account in your organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | length 12..12; pattern `^\d{12}$` | The unique identifier for the Amazon Web Services account of the organization member. |
| `activateDeepInspection` | boolean | yes |  | Whether Amazon Inspector deep inspection is active in the account. If `TRUE` Amazon Inspector deep inspection is active, if `FALSE` it is not active. |

### MemberAccountEc2DeepInspectionStatusState

- Kind: structure
- An object that contains details about the state of Amazon Inspector deep inspection for a member account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | length 12..12; pattern `^\d{12}$` | The unique identifier for the Amazon Web Services account of the organization member |
| `status` | string | no |  | The state of Amazon Inspector deep inspection in the member account. |
| `errorMessage` | string | no | length 1.. | The error message explaining why the account failed to activate Amazon Inspector deep inspection. |

### NetworkPath

- Kind: structure
- Information on the network path associated with a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `steps` | list<[Step](shapes-2.md#step)> | no | length 1..30 | The details on the steps in the network path. |

### NetworkReachabilityDetails

- Kind: structure
- Contains the details of a network reachability finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `openPortRange` | [PortRange](shapes-2.md#portrange) | yes |  | An object that contains details about the open port range associated with a finding. |
| `protocol` | string | yes |  | The protocol associated with a finding. |
| `networkPath` | [NetworkPath](shapes-2.md#networkpath) | yes |  | An object that contains details about a network path associated with a finding. |

### NumberFilter

- Kind: structure
- An object that describes the details of a number filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `upperInclusive` | double | no |  | The highest number to be included in the filter. |
| `lowerInclusive` | double | no |  | The lowest number to be included in the filter. |

### OnDemandResourceType

- Kind: enum

| Value | Description |
|---|---|
| `AMI` |  |

### OnDemandScan

- Kind: structure
- Details of a single on-demand scan of a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scanId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the on-demand scan. |
| `resourceId` | string | yes | length 10..1024; pattern `(^arn:.*:ecr:.*:\d{12}:repository\/[a-zA-Z0-9._\/-]+(\/sha256:[a-z0-9]{64})?$)\|(^i-([a-z0-9]{8}\|[a-z0-9]{17}\|\\*)$\|(^arn:(aws[a-zA-Z-]*)?:lambda:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_\.]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$)\|(^arn:(aws[a-zA-Z-]*)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:codesecurity-integration\/[a-f0-9-]{36}\/project-[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$))\|(^\/subscriptions\/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}\/resourcegroups\/[a-z0-9_\-\.()]+\/providers\/(microsoft\.compute\/virtualmachines\/[a-z0-9_\-]+\|microsoft\.web\/sites\/[a-z0-9_\-]+\|microsoft\.containerregistry\/registries\/[a-z0-9_\-]+(\/repositories\/[a-z0-9_\-\/]+\/images?\/sha256:[a-f0-9]{64})?)$)` | The ID of the resource that was scanned. |
| `resourceType` | [OnDemandResourceType](shapes-2.md#ondemandresourcetype) | yes |  | The type of the resource that was scanned. |
| `scanStatus` | [OnDemandScanStatus](shapes-2.md#ondemandscanstatus) | yes |  | The current status of the on-demand scan. |
| `scanStatusReason` | [OnDemandScanStatusReason](shapes-2.md#ondemandscanstatusreason) | no |  | The reason associated with the current on-demand scan status. |
| `startedAt` | timestamp | yes |  | The date and time, in ISO 8601 format, when the on-demand scan started. |
| `completedAt` | timestamp | no |  | The date and time, in ISO 8601 format, when the on-demand scan completed. This field is absent if the scan has not completed. |

### OnDemandScanStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `SUCCESSFUL` |  |
| `FAILED` |  |

### OnDemandScanStatusReason

- Kind: enum

| Value | Description |
|---|---|
| `ACCESS_DENIED` |  |
| `INTERNAL_ERROR` |  |
| `STORAGE_LIMIT_EXCEEDED` |  |
| `EXTRACTION_COLLECTION_TIME_LIMIT_EXCEEDED` |  |
| `UNSUPPORTED_OS` |  |
| `RESOURCE_TERMINATED` |  |

### OneTimeSchedule

- Kind: structure
- A one time schedule.

(no members)

### PackageAggregation

- Kind: structure
- The details that define an aggregation based on operating system package type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `packageNames` | list<[StringFilter](shapes-2.md#stringfilter)> | no | length 1..10 | The names of packages to aggregate findings on. |
| `sortOrder` | string | no |  | The order to sort results by. |
| `sortBy` | string | no |  | The value to sort results by. |

### PackageAggregationResponse

- Kind: structure
- A response that contains the results of a finding aggregation by image layer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `packageName` | string | yes | length 1.. | The name of the operating system package. |
| `accountId` | string | no | length 12..12; pattern `^\d{12}$` | The ID of the Amazon Web Services account associated with the findings. |
| `severityCounts` | [SeverityCounts](shapes-2.md#severitycounts) | no |  | An object that contains the count of matched findings per severity. |

### PeriodicScanConfiguration

- Kind: structure
- Configuration settings for periodic scans that run on a scheduled basis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `frequency` | [PeriodicScanFrequency](shapes-2.md#periodicscanfrequency) | no |  | The frequency at which periodic scans are performed (such as weekly or monthly).<br>If you don't provide the `frequencyExpression` Amazon Inspector chooses day for the scan to run. If you provide the `frequencyExpression`, the schedule must match the specified `frequency`. |
| `frequencyExpression` | string | no | length 1..256 | The schedule expression for periodic scans, in cron format. |

### PeriodicScanFrequency

- Kind: enum

| Value | Description |
|---|---|
| `WEEKLY` |  |
| `MONTHLY` |  |
| `NEVER` |  |

### Permission

- Kind: structure
- Contains information on the permissions an account has within Amazon Inspector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `service` | string | yes |  | The services that the permissions allow an account to perform the given operations for. |
| `operation` | string | yes |  | The operations that can be performed with the given permissions. |

### PortRange

- Kind: structure
- Details about the port range associated with a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `begin` | integer | yes | range 0..65535 | The beginning port in a port range. |
| `end` | integer | yes | range 0..65535 | The ending port in a port range. |

### PortRangeFilter

- Kind: structure
- An object that describes the details of a port range filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `beginInclusive` | integer | no | range 0..65535 | The port number the port range begins at. |
| `endInclusive` | integer | no | range 0..65535 | The port number the port range ends at. |

### ProjectCodeSecurityScanConfiguration

- Kind: structure
- Contains the scan configuration settings applied to a specific project in a code repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `periodicScanConfigurations` | list<[ProjectPeriodicScanConfiguration](shapes-2.md#projectperiodicscanconfiguration)> | no |  | The periodic scan configurations applied to the project. |
| `continuousIntegrationScanConfigurations` | list<[ProjectContinuousIntegrationScanConfiguration](shapes-2.md#projectcontinuousintegrationscanconfiguration)> | no |  | The continuous integration scan configurations applied to the project. |

### ProjectContinuousIntegrationScanConfiguration

- Kind: structure
- Contains the continuous integration scan configuration settings applied to a specific project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `supportedEvent` | [ContinuousIntegrationScanEvent](shapes-1.md#continuousintegrationscanevent) | no |  | The repository event that triggers continuous integration scans for the project. |
| `ruleSetCategories` | list<[RuleSetCategory](shapes-2.md#rulesetcategory)> | no | length 1..3 | The categories of security rules applied during continuous integration scans for the project. |

### ProjectPeriodicScanConfiguration

- Kind: structure
- Contains the periodic scan configuration settings applied to a specific project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `frequencyExpression` | string | no | length 1..256 | The schedule expression for periodic scans, in cron format, applied to the project. |
| `ruleSetCategories` | list<[RuleSetCategory](shapes-2.md#rulesetcategory)> | no | length 1..3 | The categories of security rules applied during periodic scans for the project. |

### ProjectSelectionScope

- Kind: enum

| Value | Description |
|---|---|
| `ALL` |  |

### ProviderComparison

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS` |  |

### ProviderDetailCreate

- Kind: union
- The provider-specific configuration details for creating a connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `azure` | [AzureProviderDetailCreate](shapes-2.md#azureproviderdetailcreate) | no |  | The Azure-specific details for creating a connector. |
| `gcp` | [GcpProviderDetailCreate](shapes-2.md#gcpproviderdetailcreate) | no |  | The details specific to Google Cloud Platform (GCP) for creating a connector. |

### ProviderDetailUpdate

- Kind: union
- The provider-specific configuration details for updating a connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `azure` | [AzureProviderDetailUpdate](shapes-2.md#azureproviderdetailupdate) | no |  | The Azure-specific details for updating a connector. |
| `gcp` | [GcpProviderDetailUpdate](shapes-2.md#gcpproviderdetailupdate) | no |  | The details specific to Google Cloud Platform (GCP) for updating a connector. |

### ProviderFilter

- Kind: structure
- A filter that matches connectors by cloud provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `comparison` | [ProviderComparison](shapes-2.md#providercomparison) | yes |  | The comparison operator for the provider filter. |
| `value` | [ConnectorCloudProvider](shapes-1.md#connectorcloudprovider) | yes |  | The cloud provider value to filter by. |

### PurlQualifierFilter

- Kind: structure
- An object that describes the details of a package URL (purl) qualifier filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `comparison` | string | yes |  | The operator to use when comparing values in the filter. |
| `key` | string | yes |  | The package URL (purl) qualifier key to filter on. |
| `value` | string | no | length ..256 | The package URL (purl) qualifier value to filter on. |

### Recommendation

- Kind: structure
- Details about the recommended course of action to remediate the finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no | length 1.. | The recommended course of action to remediate the finding. |
| `Url` | string | no | length 1.. | The URL address to the CVE remediation recommendations. |

### Remediation

- Kind: structure
- Information on how to remediate a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recommendation` | [Recommendation](shapes-2.md#recommendation) | no |  | An object that contains information about the recommended course of action to remediate the finding. |

### RepositoryAggregationResponse

- Kind: structure
- A response that contains details on the results of a finding aggregation by repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repository` | string | yes | length 1.. | The name of the repository associated with the findings. |
| `accountId` | string | no | length 12..12; pattern `^\d{12}$` | The ID of the Amazon Web Services account associated with the findings. |
| `cloudProvider` | string | no |  | The cloud service provider associated with this repository aggregation. Valid values:<br>- `AWS` – Findings from Amazon Web Services resources.<br>- `AZURE` – Findings from Microsoft Azure resources.<br>- `GCP` – Findings from Google Cloud Platform (GCP) resources. |
| `cloudPartition` | string | no | length 1..64; pattern `^(aws(-[a-z]+)*\|Azure[A-Za-z]+)$` | The cloud infrastructure partition associated with this repository aggregation. Valid values:<br>- `aws` – Amazon Web Services commercial Regions.<br>- `aws-cn` – Amazon Web Services China Regions.<br>- `aws-us-gov` – Amazon Web Services GovCloud (US) Regions.<br>- `AzureCloud` – Azure commercial Regions. |
| `cloudRegion` | string | no | length 1..64; pattern `^([a-z]{2}(-[a-z]+)+-\d+\|[a-z][a-z0-9]+\|[a-z]+-[a-z]+[0-9]+(-[a-z])?)$` | The cloud Region associated with this repository aggregation. The value format depends on the cloud provider:<br>- An Amazon Web Services Region, such as `us-east-1`.<br>- An Azure region, such as `eastus`.<br>- A Google Cloud Platform (GCP) location, such as the region `us-central1` or the zone `us-central1-a`. |
| `cloudOrgId` | string | no | length 6..36; pattern `^(o-[a-z0-9]{10,32}\|[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\|[0-9]{6,30})$` | The cloud organization ID for the repository aggregation. |
| `cloudAccountId` | string | no | length 6..36; pattern `^(\d{12}\|[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\|[a-z][a-z0-9-]{4,28}[a-z0-9])$` | The cloud account ID for the repository aggregation. |
| `severityCounts` | [SeverityCounts](shapes-2.md#severitycounts) | no |  | An object that represent the count of matched findings per severity. |
| `affectedImages` | long | no |  | The number of container images impacted by the findings. |

### ResourceFilterCriteria

- Kind: structure
- The resource filter criteria for a Software bill of materials (SBOM) report.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | list<[ResourceStringFilter](shapes-2.md#resourcestringfilter)> | no | length 1..10 | The account IDs used as resource filter criteria. |
| `resourceId` | list<[ResourceStringFilter](shapes-2.md#resourcestringfilter)> | no | length 1..10 | The resource IDs used as resource filter criteria. |
| `resourceType` | list<[ResourceStringFilter](shapes-2.md#resourcestringfilter)> | no | length 1..10 | The resource types used as resource filter criteria. Valid values:<br>- Amazon Web Services – `AWS_EC2_INSTANCE`, `AWS_ECR_CONTAINER_IMAGE`, `AWS_LAMBDA_FUNCTION`, or `MACHINE_IMAGE`.<br>- Microsoft Azure – `Microsoft.Compute/virtualMachines`, `Microsoft.ContainerRegistry/registry/containerImage`, or `Microsoft.Web/sites`.<br>- Google Cloud Platform (GCP) – `compute.googleapis.com/Instance`, `cloudfunctions.googleapis.com/Function`, or `artifactregistry.googleapis.com/DockerImage`. |
| `ecrRepositoryName` | list<[ResourceStringFilter](shapes-2.md#resourcestringfilter)> | no | length 1..10 | The ECR repository names used as resource filter criteria. |
| `lambdaFunctionName` | list<[ResourceStringFilter](shapes-2.md#resourcestringfilter)> | no | length 1..10 | The Amazon Web Services Lambda function name used as resource filter criteria. |
| `ecrImageTags` | list<[ResourceStringFilter](shapes-2.md#resourcestringfilter)> | no | length 1..10 | The ECR image tags used as resource filter criteria. |
| `ec2InstanceTags` | list<[ResourceMapFilter](shapes-2.md#resourcemapfilter)> | no | length 1..10 | The EC2 instance tags used as resource filter criteria. |
| `lambdaFunctionTags` | list<[ResourceMapFilter](shapes-2.md#resourcemapfilter)> | no | length 1..10 | The Amazon Web Services Lambda function tags used as resource filter criteria. |
| `cloudProvider` | list<[ResourceStringFilter](shapes-2.md#resourcestringfilter)> | no | length 1..10 | The cloud providers used as resource filter criteria. Valid values:<br>- `AWS` – Amazon Web Services resources.<br>- `AZURE` – Microsoft Azure resources.<br>- `GCP` – Google Cloud Platform (GCP) resources. |
| `cloudProviderAccountId` | list<[ResourceStringFilter](shapes-2.md#resourcestringfilter)> | no | length 1..10 | The cloud provider account IDs used as resource filter criteria. The value format depends on the cloud provider:<br>- An Amazon Web Services account ID.<br>- An Azure subscription ID.<br>- A Google Cloud Platform (GCP) project ID. |
| `cloudProviderOrgId` | list<[ResourceStringFilter](shapes-2.md#resourcestringfilter)> | no | length 1..10 | The cloud provider organization IDs used as resource filter criteria. The value format depends on the cloud provider:<br>- An Amazon Web Services Organizations organization ID.<br>- An Azure tenant ID.<br>- A Google Cloud Platform (GCP) organization ID. |
| `cloudProviderRegion` | list<[ResourceStringFilter](shapes-2.md#resourcestringfilter)> | no | length 1..10 | The cloud provider regions used as resource filter criteria. The value format depends on the cloud provider:<br>- An Amazon Web Services Region, such as `us-east-1`.<br>- An Azure region, such as `eastus`.<br>- A Google Cloud Platform (GCP) location, such as the region `us-central1` or the zone `us-central1-a`. |
| `cloudVmInstanceTags` | list<[ResourceMapFilter](shapes-2.md#resourcemapfilter)> | no | length 1..10 | The cloud VM instance tags used as resource filter criteria. |
| `cloudContainerImageTags` | list<[ResourceStringFilter](shapes-2.md#resourcestringfilter)> | no | length 1..10 | The cloud container image tags used as resource filter criteria. |
| `cloudContainerRepositoryName` | list<[ResourceStringFilter](shapes-2.md#resourcestringfilter)> | no | length 1..10 | The cloud container repository names used as resource filter criteria. |
| `cloudContainerRegistryName` | list<[ResourceStringFilter](shapes-2.md#resourcestringfilter)> | no | length 1..10 | The cloud container registry names used as resource filter criteria. |
| `cloudServerlessFunctionName` | list<[ResourceStringFilter](shapes-2.md#resourcestringfilter)> | no | length 1..10 | The cloud serverless function names used as resource filter criteria. |
| `cloudServerlessFunctionRuntime` | list<[ResourceStringFilter](shapes-2.md#resourcestringfilter)> | no | length 1..10 | The cloud serverless function runtimes used as resource filter criteria. |
| `cloudServerlessFunctionTags` | list<[ResourceMapFilter](shapes-2.md#resourcemapfilter)> | no | length 1..10 | The cloud serverless function tags used as resource filter criteria. |

### ResourceMapFilter

- Kind: structure
- A resource map filter for a software bill of material report.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `comparison` | string | yes |  | The filter's comparison. |
| `key` | string | yes | length 1.. | The filter's key. |
| `value` | string | no | length 1.. | The filter's value. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The operation tried to access an invalid resource. Make sure the resource is specified correctly.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ResourceState

- Kind: structure
- Details the state of Amazon Inspector for each resource type Amazon Inspector scans.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ec2` | [State](shapes-2.md#state) | yes |  | An object detailing the state of Amazon Inspector scanning for Amazon EC2 resources. |
| `ecr` | [State](shapes-2.md#state) | yes |  | An object detailing the state of Amazon Inspector scanning for Amazon ECR resources. |
| `lambda` | [State](shapes-2.md#state) | no |  | An object that described the state of Amazon Inspector scans for an account. |
| `lambdaCode` | [State](shapes-2.md#state) | no |  | An object that described the state of Amazon Inspector scans for an account. |
| `codeRepository` | [State](shapes-2.md#state) | no |  |  |
| `ami` | [State](shapes-2.md#state) | no |  |  |

### ResourceStatus

- Kind: structure
- Details the status of Amazon Inspector for each resource type Amazon Inspector scans.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ec2` | string | yes |  | The status of Amazon Inspector scanning for Amazon EC2 resources. |
| `ecr` | string | yes |  | The status of Amazon Inspector scanning for Amazon ECR resources. |
| `lambda` | string | no |  | The status of Amazon Inspector scanning for Amazon Web Services Lambda function. |
| `lambdaCode` | string | no |  | The status of Amazon Inspector scanning for custom application code for Amazon Web Services Lambda functions. |
| `codeRepository` | string | no |  | The status of Amazon Inspector scanning for code repositories. |
| `ami` | string | no |  | The status of Amazon Machine Image (AMI) scanning for the account. |

### ResourceStringFilter

- Kind: structure
- A resource string filter for a software bill of materials report.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `comparison` | string | yes |  | The filter's comparison. |
| `value` | string | yes | length 1..1024 | The filter's value. |

### RuleSetCategory

- Kind: enum

| Value | Description |
|---|---|
| `SAST` |  |
| `IAC` |  |
| `SCA` |  |

### RuntimeReachabilityFilter

- Kind: structure
- An object that describes the details of a runtime reachability filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `comparison` | string | yes |  | The operator to use when comparing values in the filter. |
| `value` | string | yes |  | The runtime reachability status to filter on. |

### RuntimeReachabilityReasonFilter

- Kind: structure
- An object that describes the details of a runtime reachability reason filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `comparison` | string | yes |  | The operator to use when comparing values in the filter. |
| `value` | string | yes |  | The runtime reachability reason to filter on. |

### ScanStatus

- Kind: structure
- The status of the scan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `statusCode` | string | yes |  | The status code of the scan. |
| `reason` | string | yes |  | The scan status. Possible return values and descriptions are:<br>`ACCESS_DENIED` - Resource access policy restricting Amazon Inspector access. Please update the IAM policy.<br>`ACCESS_DENIED_TO_ENCRYPTION_KEY` - The KMS key policy doesn't allow Amazon Inspector access. Update the key policy.<br>`DEEP_INSPECTION_COLLECTION_TIME_LIMIT_EXCEEDED` - Amazon Inspector failed to extract the package inventory because the package collection time exceeding the maximum threshold of 15 minutes.<br>`DEEP_INSPECTION_DAILY_SSM_INVENTORY_LIMIT_EXCEEDED` - The SSM agent couldn't send inventory to Amazon Inspector because the SSM quota for Inventory data collected per instance per day has already been reached for this instance.<br>`DEEP_INSPECTION_NO_INVENTORY` - The Amazon Inspector plugin hasn't yet been able to collect an inventory of packages for this instance. This is usually the result of a pending scan, however, if this status persists after 6 hours, use SSM to ensure that the required Amazon Inspector associations exist and are running for the instance.<br>`DEEP_INSPECTION_PACKAGE_COLLECTION_LIMIT_EXCEEDED` - The instance has exceeded the 5000 package limit for Amazon Inspector Deep inspection. To resume Deep inspection for this instance you can try to adjust the custom paths associated with the account.<br>`EC2_INSTANCE_STOPPED` - This EC2 instance is in a stopped state, therefore, Amazon Inspector will pause scanning. The existing findings will continue to exist until the instance is terminated. Once the instance is re-started, Inspector will automatically start scanning the instance again. Please note that you will not be charged for this instance while it's in a stopped state.<br>`EXCLUDED_BY_TAG` - This resource was not scanned because it has been excluded by a tag.<br>`IMAGE_SIZE_EXCEEDED` - Reserved for future use.<br>`INTEGRATION_CONNNECTION_LOST` - Amazon Inspector couldn't communicate with the source code management platform.<br>`INTERNAL_ERROR` - Amazon Inspector has encountered an internal error for this resource. Amazon Inspector service will automatically resolve the issue and resume the scanning. No action required from the user.<br>`INVALID_ARTIFACT` - Amazon Inspector couldn't scan this resource because its artifact is malformed and couldn't be safely extracted.<br>`NO_INVENTORY` - Amazon Inspector couldn't find software application inventory to scan for vulnerabilities. This might be caused due to required Amazon Inspector associations being deleted or failing to run on your resource. Please verify the status of `InspectorInventoryCollection-do-not-delete` association in the SSM console for the resource. Additionally, you can verify the instance's inventory in the SSM Fleet Manager console.<br>`NO_RESOURCES_FOUND` - Reserved for future use.<br>`NO_SCAN_CONFIGURATION_ASSOCIATED` - The code repository resource doesn't have an associated scan configuration.<br>`PENDING_DISABLE` - This resource is pending cleanup during disablement. The customer will not be billed while a resource is in the pending disable status.<br>`PENDING_INITIAL_SCAN` - This resource has been identified for scanning, results will be available soon.<br>`RESOURCE_TERMINATED` - This resource has been terminated. The findings and coverage associated with this resource are in the process of being cleaned up.<br>`SCAN_ELIGIBILITY_EXPIRED` - The configured scan duration has lapsed for this image.<br>`SCAN_FREQUENCY_MANUAL` - This image will not be covered by Amazon Inspector due to the repository scan frequency configuration.<br>`SCAN_FREQUENCY_SCAN_ON_PUSH` - This image will be scanned one time and will not new findings because of the scan frequency configuration.<br>`SCAN_IN_PROGRESS` - The resource is currently being scanned.<br>`STALE_INVENTORY` - Amazon Inspector wasn't able to collect an updated software application inventory in the last 7 days. Please confirm the required Amazon Inspector associations still exist and you can still see an updated inventory in the SSM console.<br>`SUCCESSFUL` - The scan was successful.<br>`UNMANAGED_EC2_INSTANCE` - The EC2 instance is not managed by SSM, please use the following SSM automation to remediate the issue: [https://docs.aws.amazon.com/systems-manager-automation-runbooks/latest/userguide/automation-awssupport-troubleshoot-managed-instance.html](https://docs.aws.amazon.com/systems-manager-automation-runbooks/latest/userguide/automation-awssupport-troubleshoot-managed-instance.html). Once the instance becomes managed by SSM, Inspector will automatically begin scanning this instance.<br>`UNSUPPORTED_CODE_ARTIFACTS` - The function was not scanned because it has an unsupported code artifacts.<br>`UNSUPPORTED_CONFIG_FILE` - Reserved for future use.<br>`UNSUPPORTED_LANGUAGE` - The scan was unsuccessful because the repository contains files in an unsupported programming language.<br>`UNSUPPORTED_MEDIA_TYPE`- The ECR image has an unsupported media type.<br>`UNSUPPORTED_OS` - Amazon Inspector does not support this OS, architecture, or image manifest type at this time. To see a complete list of supported operating systems see: https://docs.aws.amazon.com/inspector/latest/user/supported.html.<br>`UNSUPPORTED_RUNTIME` - The function was not scanned because it has an unsupported runtime. To see a complete list of supported runtimes see: https://docs.aws.amazon.com/inspector/latest/user/supported.html.<br>`IMAGE_ARCHIVED` - This image has been archived in Amazon ECR and is no longer available for scanning in Amazon Inspector. |

### ScopeConfiguration

- Kind: structure
- The scope of resources that Amazon Inspector scans for a single scanning type, including the scope level, the targeted resources, and the current state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scopeType` | [ScopeType](shapes-2.md#scopetype) | yes |  | The type of scope. Valid values are `TENANT`, which scans all resources in the Azure tenant, and `SUBSCRIPTION`, which scans only the resources in the specified Azure subscriptions. |
| `scopeValues` | list<string> | no | length ..100 | The list of scope values. For subscription-level scope, these are Azure subscription IDs. |
| `state` | [ScopeState](shapes-2.md#scopestate) | no |  | The current state of the scope configuration. |
| `stateReason` | string | no |  | The reason for the current state of the scope configuration. |

### ScopeConfigurationInput

- Kind: structure
- The scope of resources to scan for a single scanning type. Provide this as part of an `AzureScopeConfigurationInput` when you create or update a connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scopeType` | [ScopeType](shapes-2.md#scopetype) | yes |  | The type of scope: `TENANT`, which scans all resources in the Azure tenant, or `SUBSCRIPTION`, which scans only the resources in the specified Azure subscriptions. |
| `scopeValues` | list<string> | no | length ..100 | The list of scope values. For subscription-level scope, these are Azure subscription IDs. |

### ScopeSettings

- Kind: structure
- Defines the scope of repositories to be included in code security scans.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `projectSelectionScope` | [ProjectSelectionScope](shapes-2.md#projectselectionscope) | no |  | The scope of projects to be selected for scanning within the integrated repositories. Setting the value to `ALL` applies the scope settings to all existing and future projects imported into Amazon Inspector. |

### ScopeState

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `PENDING` |  |
| `ERROR` |  |
| `DISABLED` |  |

### ScopeType

- Kind: enum

| Value | Description |
|---|---|
| `TENANT` |  |
| `SUBSCRIPTION` |  |
| `ORGANIZATION` |  |
| `PROJECT` |  |

### SearchVulnerabilitiesFilterCriteria

- Kind: structure
- Details on the criteria used to define the filter for a vulnerability search.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vulnerabilityIds` | list<string> | yes | length 1..1 | The IDs for specific vulnerabilities. |

### ServerlessFunction

- Kind: structure
- Contains details about a serverless function involved in a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serverlessFunctionName` | string | no | length 1.. | The name of the serverless function. |
| `runtime` | string | no | length 1.. | The runtime of the serverless function. |
| `version` | string | no | length 1.. | The version of the serverless function. |
| `codeDigest` | string | no | length 1.. | The code digest of the serverless function. |
| `lastModifiedAt` | timestamp | no |  | The date and time the serverless function was last modified. |
| `networkId` | string | no | length 1.. | The network ID associated with the serverless function. |
| `subnetIds` | list<string> | no | length ..16 | The subnet IDs associated with the serverless function. |
| `securityGroupIds` | list<string> | no | length ..5 | The security group IDs associated with the serverless function. |
| `executionRole` | string | no | length 1.. | The execution role of the serverless function. |
| `packageType` | string | no |  | The package type of the serverless function. |
| `architectures` | list<string> | no | length 1..1 | The architectures of the serverless function. |
| `layers` | list<string> | no |  | The layers of the serverless function. |

### ServerlessFunctionAggregationResponse

- Kind: structure
- A response that contains the results of a serverless function aggregation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceId` | string | yes | length 1.. | The resource ID for the serverless function. |
| `cloudProvider` | string | no |  | The cloud service provider associated with this serverless function aggregation. Valid values:<br>- `AWS` – Findings from Amazon Web Services resources.<br>- `AZURE` – Findings from Microsoft Azure resources.<br>- `GCP` – Findings from Google Cloud Platform (GCP) resources. |
| `cloudAccountId` | string | no | length 6..36; pattern `^(\d{12}\|[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\|[a-z][a-z0-9-]{4,28}[a-z0-9])$` | The cloud account ID for the serverless function aggregation. |
| `cloudPartition` | string | no | length 1..64; pattern `^(aws(-[a-z]+)*\|Azure[A-Za-z]+)$` | The cloud infrastructure partition associated with this serverless function aggregation. Valid values:<br>- `aws` – Amazon Web Services commercial Regions.<br>- `aws-cn` – Amazon Web Services China Regions.<br>- `aws-us-gov` – Amazon Web Services GovCloud (US) Regions.<br>- `AzureCloud` – Azure commercial Regions. |
| `cloudRegion` | string | no | length 1..64; pattern `^([a-z]{2}(-[a-z]+)+-\d+\|[a-z][a-z0-9]+\|[a-z]+-[a-z]+[0-9]+(-[a-z])?)$` | The cloud Region associated with this serverless function aggregation. The value format depends on the cloud provider:<br>- An Amazon Web Services Region, such as `us-east-1`.<br>- An Azure region, such as `eastus`.<br>- A Google Cloud Platform (GCP) location, such as the region `us-central1` or the zone `us-central1-a`. |
| `cloudOrgId` | string | no | length 6..36; pattern `^(o-[a-z0-9]{10,32}\|[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\|[0-9]{6,30})$` | The cloud organization ID for the serverless function aggregation. |
| `functionName` | string | no |  | The name of the serverless function. |
| `runtime` | string | no |  | The runtime of the serverless function. |
| `tags` | map<string, string> | no |  | The tags attached to the serverless function. |
| `accountId` | string | no |  | The account ID associated with the serverless function. |
| `severityCounts` | [SeverityCounts](shapes-2.md#severitycounts) | no |  |  |
| `lastModifiedAt` | timestamp | no |  | The date and time the serverless function was last modified. |
| `exploitAvailableActiveFindingsCount` | long | no |  | The number of active findings with an exploit available for the serverless function. |
| `fixAvailableActiveFindingsCount` | long | no |  | The number of active findings with a fix available for the serverless function. |

### ServerlessFunctionMetadata

- Kind: structure
- Contains metadata about a serverless function associated with a covered resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serverlessFunctionName` | string | no |  | The name of the serverless function. |
| `runtime` | string | no |  | The runtime of the serverless function. |
| `functionTags` | map<string, string> | no |  | The tags associated with the serverless function. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- You have exceeded your service quota. To perform the requested action, remove some of the relevant resources, or use Service Quotas to request a service quota increase.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | The ID of the resource that exceeds a service quota. |

### SeverityCounts

- Kind: structure
- An object that contains the counts of aggregated finding per severity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `all` | long | no |  | The total count of findings from all severities. |
| `medium` | long | no |  | The total count of medium severity findings. |
| `high` | long | no |  | The total count of high severity findings. |
| `critical` | long | no |  | The total count of critical severity findings. |
| `low` | long | no |  | The total count of low severity findings. |
| `informational` | long | no |  | The total count of informational severity findings. |
| `untriaged` | long | no |  | The total count of untriaged findings. |

### SortCriteria

- Kind: structure
- Details about the criteria used to sort finding results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `field` | string | yes |  | The finding detail field by which results are sorted. |
| `sortOrder` | string | yes |  | The order by which findings are sorted. |

### StartCisSessionMessage

- Kind: structure
- The start CIS session message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionToken` | string | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique token that identifies the CIS session. |

### State

- Kind: structure
- An object that described the state of Amazon Inspector scans for an account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | string | yes |  | The status of Amazon Inspector for the account. |
| `errorCode` | string | yes |  | The error code explaining why the account failed to enable Amazon Inspector. |
| `errorMessage` | string | yes | length 1.. | The error message received when the account failed to enable Amazon Inspector. |

### StatusCounts

- Kind: structure
- The status counts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `failed` | integer | no |  | The number of checks that failed. |
| `skipped` | integer | no |  | The number of checks that were skipped. |
| `passed` | integer | no |  | The number of checks that passed. |

### Step

- Kind: structure
- Details about the step associated with a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `componentId` | string | yes |  | The component ID. |
| `componentType` | string | yes |  | The component type. |
| `componentArn` | string | no |  | The component ARN. The ARN can be null and is not displayed in the Amazon Web Services console. |

### StopCisMessageProgress

- Kind: structure
- The stop CIS message progress.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `totalChecks` | integer | no | range 0..65536; model default `0` | The progress' total checks. |
| `successfulChecks` | integer | no | range 0..65536; model default `0` | The progress' successful checks. |
| `failedChecks` | integer | no | range 0..65536; model default `0` | The progress' failed checks. |
| `notEvaluatedChecks` | integer | no | range 0..65536; model default `0` | The progress' not evaluated checks. |
| `unknownChecks` | integer | no | range 0..65536; model default `0` | The progress' unknown checks. |
| `notApplicableChecks` | integer | no | range 0..65536; model default `0` | The progress' not applicable checks. |
| `informationalChecks` | integer | no | range 0..65536; model default `0` | The progress' informational checks. |
| `errorChecks` | integer | no | range 0..65536; model default `0` | The progress' error checks. |

### StopCisSessionMessage

- Kind: structure
- The stop CIS session message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [StopCisSessionStatus](shapes-2.md#stopcissessionstatus) | yes |  | The status of the message. |
| `reason` | string | no | length ..1024 | The reason for the message. |
| `progress` | [StopCisMessageProgress](shapes-2.md#stopcismessageprogress) | yes |  | The progress of the message. |
| `computePlatform` | [ComputePlatform](shapes-1.md#computeplatform) | no |  | The message compute platform. |
| `benchmarkVersion` | string | no | length ..8 | The message benchmark version. |
| `benchmarkProfile` | string | no | length ..128 | The message benchmark profile. |

### StopCisSessionStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUCCESS` |  |
| `FAILED` |  |
| `INTERRUPTED` |  |
| `UNSUPPORTED_OS` |  |

### StringFilter

- Kind: structure
- An object that describes the details of a string filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `comparison` | string | yes |  | The operator to use when comparing values in the filter. |
| `value` | string | yes | length 1..1024 | The value to filter on. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/inspector2/service/2020-06-08/inspector2-2020-06-08.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
