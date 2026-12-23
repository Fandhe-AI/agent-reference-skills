---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/inspector2/service/2020-06-08/inspector2-2020-06-08.json
---

# Inspector2 data types (inspector2) (part 1/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `inspector2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/inspector2/service/2020-06-08/inspector2-2020-06-08.json#L1167-L1177 (shape `AwsConfigConnectorArnComparison`, lines 1167-1177 of the model file, verbatim):

```json
    "com.amazonaws.inspector2#AwsConfigConnectorArnComparison": {
      "type": "enum",
      "members": {
        "EQUALS": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "EQUALS"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action.<br>For `Enable`, you receive this error if you attempt to use a feature in an unsupported Amazon Web Services Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### AccountAggregation

- Kind: structure
- An object that contains details about an aggregation response based on Amazon Web Services accounts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `findingType` | string | no |  | The type of finding. |
| `resourceType` | string | no |  | The type of resource. For Google Cloud Platform (GCP) resources, the resource type is `compute.googleapis.com/Instance`, `cloudfunctions.googleapis.com/Function`, or `artifactregistry.googleapis.com/DockerImage`. |
| `sortOrder` | string | no |  | The sort order (ascending or descending). |
| `sortBy` | string | no |  | The value to sort by. |

### AmiConfiguration

- Kind: structure
- The configuration that controls how Amazon Machine Images (AMIs) are scanned for an account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lastLaunchedWithin` | string | no |  | Restricts scanning to AMIs that were last launched within the specified duration. |
| `createdWithin` | string | no |  | Restricts scanning to AMIs that were created within the specified duration. |
| `scanModeConfiguration` | [AmiScanModeConfiguration](shapes-1.md#amiscanmodeconfiguration) | yes |  | The scan mode configuration that determines which AMIs are scanned. |

### AmiConfigurationState

- Kind: structure
- The current state of the Amazon Machine Image (AMI) scan configuration for an account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lastLaunchedWithin` | string | no |  | Restricts scanning to AMIs that were last launched within the specified duration. |
| `createdWithin` | string | no |  | Restricts scanning to AMIs that were created within the specified duration. |
| `scanModeConfiguration` | [AmiScanModeConfiguration](shapes-1.md#amiscanmodeconfiguration) | no |  | The scan mode configuration that determines which AMIs are scanned. |
| `status` | string | no |  | The status of the AMI scan configuration. |
| `updatedAt` | timestamp | no |  | The date and time when the AMI scan configuration was last updated. |

### AmiScanModeConfiguration

- Kind: structure
- The scan mode configuration that determines which Amazon Machine Images (AMIs) are scanned.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scanMode` | string | yes |  | The scan mode that determines whether all AMIs are scanned or only those matching the specified tags. |
| `tags` | list<[AmiTagFilter](shapes-1.md#amitagfilter)> | no | length ..1 | The tag filters used to select which AMIs are scanned when using targeted scanning. |
| `excludeCopiedAmis` | boolean | no |  | Whether to exclude AMIs that are copies of other AMIs from scanning. |
| `excludeBackupDlmAmis` | boolean | no |  | Whether to exclude AMIs created by Amazon Data Lifecycle Manager (DLM) backups from scanning. |

### AmiTagFilter

- Kind: structure
- A filter that matches Amazon Machine Images (AMIs) by tag key and, optionally, tag value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes | length 1..128 | The tag key to match against an AMI's tags. |
| `value` | string | no | length ..256 | The tag value to match against an AMI's tags. If omitted, the filter matches on the tag key alone. |

### AssociateConfigurationRequest

- Kind: structure
- Contains details about a request to associate a code repository with a scan configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scanConfigurationArn` | string | yes | pattern `^arn:(aws[a-zA-Z-]*)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:owner/(\d{12}\|o-[a-z0-9]{10,32})/codesecurity-configuration/[a-f0-9-]{36}$` | The Amazon Resource Name (ARN) of the scan configuration. |
| `resource` | [CodeSecurityResource](shapes-1.md#codesecurityresource) | yes |  |  |

### AssociationResultStatusCode

- Kind: enum

| Value | Description |
|---|---|
| `INTERNAL_ERROR` |  |
| `ACCESS_DENIED` |  |
| `SCAN_CONFIGURATION_NOT_FOUND` |  |
| `INVALID_INPUT` |  |
| `RESOURCE_NOT_FOUND` |  |
| `QUOTA_EXCEEDED` |  |

### AtigData

- Kind: structure
- The Amazon Web Services Threat Intel Group (ATIG) details for a specific vulnerability.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `firstSeen` | timestamp | no |  | The date and time this vulnerability was first observed. |
| `lastSeen` | timestamp | no |  | The date and time this vulnerability was last observed. |
| `targets` | list<string> | no | length 0.. | The commercial sectors this vulnerability targets. |
| `ttps` | list<string> | no | length 0.. | The [MITRE ATT&CK](https://attack.mitre.org/) tactics, techniques, and procedures (TTPs) associated with vulnerability. |

### AutoEnable

- Kind: structure
- Represents which scan types are automatically enabled for new members of your Amazon Inspector organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ec2` | boolean | yes |  | Represents whether Amazon EC2 scans are automatically enabled for new members of your Amazon Inspector organization. |
| `ecr` | boolean | yes |  | Represents whether Amazon ECR scans are automatically enabled for new members of your Amazon Inspector organization. |
| `lambda` | boolean | no |  | Represents whether Amazon Web Services Lambda standard scans are automatically enabled for new members of your Amazon Inspector organization. |
| `lambdaCode` | boolean | no |  | Represents whether Lambda code scans are automatically enabled for new members of your Amazon Inspector organization. |
| `codeRepository` | boolean | no |  | Represents whether code repository scans are automatically enabled for new members of your Amazon Inspector organization. |
| `ami` | boolean | no |  | Represents whether Amazon Machine Image (AMI) scans are automatically enabled for new members of your Amazon Inspector organization. |

### AwsConfigConnectorArnComparison

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS` |  |

### AwsConfigConnectorArnFilter

- Kind: structure
- A filter that matches connectors by the ARN of the associated Amazon Web Services Config connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `comparison` | [AwsConfigConnectorArnComparison](shapes-1.md#awsconfigconnectorarncomparison) | yes |  | The comparison operator for the Amazon Web Services Config connector ARN filter. |
| `value` | string | yes | length 1..512; pattern `^arn:([^:]+):config:([^:]+):([^:]+):connector/([^/]+)/([^/]+)/([^/:\s]+)$` | The Amazon Web Services Config connector ARN value to filter by. |

### AwsEc2InstanceDetails

- Kind: structure
- Details of the Amazon EC2 instance involved in a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | no | length 1.. | The type of the Amazon EC2 instance. |
| `imageId` | string | no | length 1.. | The image ID of the Amazon EC2 instance. |
| `ipV4Addresses` | list<string> | no |  | The IPv4 addresses of the Amazon EC2 instance. |
| `ipV6Addresses` | list<string> | no |  | The IPv6 addresses of the Amazon EC2 instance. |
| `keyName` | string | no | length 1.. | The name of the key pair used to launch the Amazon EC2 instance. |
| `iamInstanceProfileArn` | string | no | length 1.. | The IAM instance profile ARN of the Amazon EC2 instance. |
| `vpcId` | string | no | length 1.. | The VPC ID of the Amazon EC2 instance. |
| `subnetId` | string | no | length 1.. | The subnet ID of the Amazon EC2 instance. |
| `launchedAt` | timestamp | no |  | The date and time the Amazon EC2 instance was launched at. |
| `platform` | string | no | length 1..1024 | The platform of the Amazon EC2 instance. |

### AwsEcrContainerImageDetails

- Kind: structure
- The image details of the Amazon ECR container image.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1.. | The name of the repository the Amazon ECR container image resides in. |
| `imageTags` | list<string> | no |  | The image tags attached to the Amazon ECR container image. |
| `pushedAt` | timestamp | no |  | The date and time the Amazon ECR container image was pushed. |
| `author` | string | no |  | The image author of the Amazon ECR container image. |
| `architecture` | string | no | length 1.. | The architecture of the Amazon ECR container image. |
| `imageHash` | string | yes | length 71..71; pattern `^sha256:[a-z0-9]{64}$` | The image hash of the Amazon ECR container image. |
| `registry` | string | yes | length 1.. | The registry for the Amazon ECR container image. |
| `platform` | string | no | length 1..1024 | The platform of the Amazon ECR container image. |
| `lastInUseAt` | timestamp | no |  | The last time an Amazon ECR image was used in an Amazon ECS task or Amazon EKS pod. |
| `inUseCount` | long | no |  | The number of Amazon ECS tasks or Amazon EKS pods where the Amazon ECR container image is in use. |

### AwsEcsMetadataDetails

- Kind: structure
- Metadata about tasks where an image was in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detailsGroup` | string | yes | length 1..256 | The details group information for a task in a cluster. |
| `taskDefinitionArn` | string | yes | length 1..2048 | The task definition ARN. |

### AwsEksMetadataDetails

- Kind: structure
- The metadata for an Amazon EKS pod where an Amazon ECR image is in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namespace` | string | no | length 1..256 | The namespace for an Amazon EKS cluster. |
| `workloadInfoList` | list<[AwsEksWorkloadInfo](shapes-1.md#awseksworkloadinfo)> | no | length ..100 | The list of workloads. |

### AwsEksWorkloadInfo

- Kind: structure
- Information about the workload.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..256 | The name of the workload. |
| `type` | string | yes | length 1..256 | The workload type. |

### BadRequestException

- Kind: structure (error, client, HTTP 400)
- One or more tags submitted as part of the request is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### CisDateFilter

- Kind: structure
- The CIS date filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `earliestScanStartTime` | timestamp | no |  | The CIS date filter's earliest scan start time. |
| `latestScanStartTime` | timestamp | no |  | The CIS date filter's latest scan start time. |

### CisFindingStatus

- Kind: enum

| Value | Description |
|---|---|
| `PASSED` |  |
| `FAILED` |  |
| `SKIPPED` |  |

### CisFindingStatusComparison

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS` |  |

### CisFindingStatusFilter

- Kind: structure
- The CIS finding status filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `comparison` | [CisFindingStatusComparison](shapes-1.md#cisfindingstatuscomparison) | yes |  | The comparison value of the CIS finding status filter. |
| `value` | [CisFindingStatus](shapes-1.md#cisfindingstatus) | yes |  | The value of the CIS finding status filter. |

### CisNumberFilter

- Kind: structure
- The CIS number filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `upperInclusive` | integer | no |  | The CIS number filter's upper inclusive. |
| `lowerInclusive` | integer | no |  | The CIS number filter's lower inclusive. |

### CisReportFormat

- Kind: enum

| Value | Description |
|---|---|
| `PDF` |  |
| `CSV` |  |

### CisReportStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUCCEEDED` |  |
| `FAILED` |  |
| `IN_PROGRESS` |  |

### CisResultStatus

- Kind: enum

| Value | Description |
|---|---|
| `PASSED` |  |
| `FAILED` |  |
| `SKIPPED` |  |

### CisResultStatusComparison

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS` |  |

### CisResultStatusFilter

- Kind: structure
- The CIS result status filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `comparison` | [CisResultStatusComparison](shapes-1.md#cisresultstatuscomparison) | yes |  | The comparison value of the CIS result status filter. |
| `value` | [CisResultStatus](shapes-1.md#cisresultstatus) | yes |  | The value of the CIS result status filter. |

### CisRuleStatus

- Kind: enum

| Value | Description |
|---|---|
| `FAILED` |  |
| `PASSED` |  |
| `NOT_EVALUATED` |  |
| `INFORMATIONAL` |  |
| `UNKNOWN` |  |
| `NOT_APPLICABLE` |  |
| `ERROR` |  |

### CisScan

- Kind: structure
- The CIS scan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scanArn` | string | yes | pattern `^arn:aws(-us-gov\|-cn)?:inspector2:[-.a-z0-9]{0,20}:\d{12}:owner/(\d{12}\|o-[a-z0-9]{10,32})/cis-scan/[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The CIS scan's ARN. |
| `scanConfigurationArn` | string | yes | pattern `^arn:aws(-us-gov\|-cn)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-[0-9]{1}:[0-9]{12}:owner/(o-[a-z0-9]+\|[0-9]{12})/cis-configuration/[0-9a-fA-F-]+$` | The CIS scan's configuration ARN. |
| `status` | [CisScanStatus](shapes-1.md#cisscanstatus) | no |  | The CIS scan's status. |
| `scanName` | string | no | length 1..128 | The the name of the scan configuration that's associated with this scan. |
| `scanDate` | timestamp | no |  | The CIS scan's date. |
| `failedChecks` | integer | no |  | The CIS scan's failed checks. |
| `totalChecks` | integer | no |  | The CIS scan's total checks. |
| `targets` | [CisTargets](shapes-1.md#cistargets) | no |  | The CIS scan's targets. |
| `scheduledBy` | string | no |  | The account or organization that schedules the CIS scan. |
| `securityLevel` | [CisSecurityLevel](shapes-1.md#cissecuritylevel) | no |  | The security level for the CIS scan. Security level refers to the Benchmark levels that CIS assigns to a profile. |

### CisScanConfigurationsSortBy

- Kind: enum

| Value | Description |
|---|---|
| `SCAN_NAME` |  |
| `SCAN_CONFIGURATION_ARN` |  |

### CisScanResultDetails

- Kind: structure
- The CIS scan result details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scanArn` | string | yes | pattern `^arn:aws(-us-gov\|-cn)?:inspector2:[-.a-z0-9]{0,20}:\d{12}:owner/(\d{12}\|o-[a-z0-9]{10,32})/cis-scan/[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The CIS scan result details' scan ARN. |
| `accountId` | string | no | length 12..12; pattern `^\d{12}$` | The CIS scan result details' account ID. |
| `targetResourceId` | string | no | length 10..1024; pattern `(^arn:.*:ecr:.*:\d{12}:repository\/[a-zA-Z0-9._\/-]+(\/sha256:[a-z0-9]{64})?$)\|(^i-([a-z0-9]{8}\|[a-z0-9]{17}\|\\*)$\|(^arn:(aws[a-zA-Z-]*)?:lambda:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_\.]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$)\|(^arn:(aws[a-zA-Z-]*)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:codesecurity-integration\/[a-f0-9-]{36}\/project-[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$))\|(^\/subscriptions\/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}\/resourcegroups\/[a-z0-9_\-\.()]+\/providers\/(microsoft\.compute\/virtualmachines\/[a-z0-9_\-]+\|microsoft\.web\/sites\/[a-z0-9_\-]+\|microsoft\.containerregistry\/registries\/[a-z0-9_\-]+(\/repositories\/[a-z0-9_\-\/]+\/images?\/sha256:[a-f0-9]{64})?)$)` | The CIS scan result details' target resource ID. |
| `platform` | string | no |  | The CIS scan result details' platform. |
| `status` | [CisFindingStatus](shapes-1.md#cisfindingstatus) | no |  | The CIS scan result details' status. |
| `statusReason` | string | no |  | The CIS scan result details' status reason. |
| `checkId` | string | no |  | The CIS scan result details' check ID. |
| `title` | string | no |  | The CIS scan result details' title. |
| `checkDescription` | string | no |  | The account ID that's associated with the CIS scan result details. |
| `remediation` | string | no |  | The CIS scan result details' remediation. |
| `level` | [CisSecurityLevel](shapes-1.md#cissecuritylevel) | no |  | The CIS scan result details' level. |
| `findingArn` | string | no | pattern `^arn:aws(-gov\|-cn)?:inspector2:[-.a-z0-9]{0,20}:\d{12}:owner/\d{12}/cis-finding/[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The CIS scan result details' finding ARN. |

### CisScanResultDetailsFilterCriteria

- Kind: structure
- The CIS scan result details filter criteria.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `findingStatusFilters` | list<[CisFindingStatusFilter](shapes-1.md#cisfindingstatusfilter)> | no | length 1..10 | The criteria's finding status filters. |
| `checkIdFilters` | list<[CisStringFilter](shapes-1.md#cisstringfilter)> | no | length 1..10 | The criteria's check ID filters. |
| `titleFilters` | list<[CisStringFilter](shapes-1.md#cisstringfilter)> | no | length 1..10 | The criteria's title filters. |
| `securityLevelFilters` | list<[CisSecurityLevelFilter](shapes-1.md#cissecuritylevelfilter)> | no | length 1..10 | The criteria's security level filters. . Security level refers to the Benchmark levels that CIS assigns to a profile. |
| `findingArnFilters` | list<[CisStringFilter](shapes-1.md#cisstringfilter)> | no | length 1..10 | The criteria's finding ARN filters. |

### CisScanResultDetailsSortBy

- Kind: enum

| Value | Description |
|---|---|
| `CHECK_ID` |  |
| `STATUS` |  |

### CisScanResultsAggregatedByChecksFilterCriteria

- Kind: structure
- The scan results aggregated by checks filter criteria.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountIdFilters` | list<[CisStringFilter](shapes-1.md#cisstringfilter)> | no | length 1..1 | The criteria's account ID filters. |
| `checkIdFilters` | list<[CisStringFilter](shapes-1.md#cisstringfilter)> | no | length 1..10 | The criteria's check ID filters. |
| `titleFilters` | list<[CisStringFilter](shapes-1.md#cisstringfilter)> | no | length 1..10 | The criteria's title filters. |
| `platformFilters` | list<[CisStringFilter](shapes-1.md#cisstringfilter)> | no | length 1..10 | The criteria's platform filters. |
| `failedResourcesFilters` | list<[CisNumberFilter](shapes-1.md#cisnumberfilter)> | no | length 1..10 | The criteria's failed resources filters. |
| `securityLevelFilters` | list<[CisSecurityLevelFilter](shapes-1.md#cissecuritylevelfilter)> | no | length 1..10 | The criteria's security level filters. |

### CisScanResultsAggregatedByChecksSortBy

- Kind: enum

| Value | Description |
|---|---|
| `CHECK_ID` |  |
| `TITLE` |  |
| `PLATFORM` |  |
| `FAILED_COUNTS` |  |
| `SECURITY_LEVEL` |  |

### CisScanResultsAggregatedByTargetResourceSortBy

- Kind: enum

| Value | Description |
|---|---|
| `RESOURCE_ID` |  |
| `FAILED_COUNTS` |  |
| `ACCOUNT_ID` |  |
| `PLATFORM` |  |
| `TARGET_STATUS` |  |
| `TARGET_STATUS_REASON` |  |

### CisScanStatus

- Kind: enum

| Value | Description |
|---|---|
| `FAILED` |  |
| `COMPLETED` |  |
| `CANCELLED` |  |
| `IN_PROGRESS` |  |

### CisScanStatusComparison

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS` |  |

### CisScanStatusFilter

- Kind: structure
- The CIS scan status filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `comparison` | [CisScanStatusComparison](shapes-1.md#cisscanstatuscomparison) | yes |  | The filter comparison value. |
| `value` | [CisScanStatus](shapes-1.md#cisscanstatus) | yes |  | The filter value. |

### CisSecurityLevel

- Kind: enum

| Value | Description |
|---|---|
| `LEVEL_1` |  |
| `LEVEL_2` |  |

### CisSecurityLevelComparison

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS` |  |

### CisSecurityLevelFilter

- Kind: structure
- The CIS security level filter. Security level refers to the Benchmark levels that CIS assigns to a profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `comparison` | [CisSecurityLevelComparison](shapes-1.md#cissecuritylevelcomparison) | yes |  | The CIS security filter comparison value. |
| `value` | [CisSecurityLevel](shapes-1.md#cissecuritylevel) | yes |  | The CIS security filter value. |

### CisSessionMessage

- Kind: structure
- The CIS session message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ruleId` | string | yes | length 1..500 | The rule ID for the CIS session message. |
| `status` | [CisRuleStatus](shapes-1.md#cisrulestatus) | yes |  | The status of the CIS session message. |
| `cisRuleDetails` | blob | yes | length 0..1000 | The CIS rule details for the CIS session message. |

### CisSortOrder

- Kind: enum

| Value | Description |
|---|---|
| `ASC` |  |
| `DESC` |  |

### CisStringComparison

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS` |  |
| `PREFIX` |  |
| `NOT_EQUALS` |  |

### CisStringFilter

- Kind: structure
- The CIS string filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `comparison` | [CisStringComparison](shapes-1.md#cisstringcomparison) | yes |  | The comparison value of the CIS string filter. |
| `value` | string | yes |  | The value of the CIS string filter. |

### CisTargetStatus

- Kind: enum

| Value | Description |
|---|---|
| `TIMED_OUT` |  |
| `CANCELLED` |  |
| `COMPLETED` |  |

### CisTargetStatusComparison

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS` |  |

### CisTargetStatusFilter

- Kind: structure
- The CIS target status filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `comparison` | [CisTargetStatusComparison](shapes-1.md#cistargetstatuscomparison) | yes |  | The comparison value of the CIS target status filter. |
| `value` | [CisTargetStatus](shapes-1.md#cistargetstatus) | yes |  | The value of the CIS target status filter. |

### CisTargetStatusReason

- Kind: enum

| Value | Description |
|---|---|
| `SCAN_IN_PROGRESS` |  |
| `UNSUPPORTED_OS` |  |
| `SSM_UNMANAGED` |  |

### CisTargetStatusReasonFilter

- Kind: structure
- The CIS target status reason filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `comparison` | [CisTargetStatusComparison](shapes-1.md#cistargetstatuscomparison) | yes |  | The comparison value of the CIS target status reason filter. |
| `value` | [CisTargetStatusReason](shapes-1.md#cistargetstatusreason) | yes |  | The value of the CIS target status reason filter. |

### CisTargets

- Kind: structure
- The CIS targets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountIds` | list<string> | no | length 1..10000 | The CIS target account ids. |
| `targetResourceTags` | map<string, list<string>> | no | length 1..5 | The CIS target resource tags. |

### CisaData

- Kind: structure
- The Cybersecurity and Infrastructure Security Agency (CISA) details for a specific vulnerability.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dateAdded` | timestamp | no |  | The date and time CISA added this vulnerability to their catalogue. |
| `dateDue` | timestamp | no |  | The date and time CISA expects a fix to have been provided vulnerability. |
| `action` | string | no | length 0.. | The remediation action recommended by CISA for this vulnerability. |

### ClusterDetails

- Kind: structure
- Details about the task or pod in the cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lastInUse` | timestamp | yes |  | The last timestamp when Amazon Inspector recorded the image in use in the task or pod in the cluster. |
| `runningUnitCount` | long | no |  | The number of tasks or pods where an image was running on the cluster. |
| `stoppedUnitCount` | long | no |  | The number of tasks or pods where an image was stopped on the cluster in the last 24 hours. |
| `clusterMetadata` | [ClusterMetadata](shapes-1.md#clustermetadata) | yes |  |  |

### ClusterForImageFilterCriteria

- Kind: structure
- The filter criteria to be used.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceId` | string | yes | pattern `^arn:.*:ecr:.*:\d{12}:repository\/[a-zA-Z0-9._\/-]+(\/sha256:[a-z0-9]{64})?$` | The resource Id to be used in the filter criteria. |

### ClusterInformation

- Kind: structure
- Information about the cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `clusterArn` | string | yes | length 1..2048; pattern `^arn:aws(?:-[a-z0-9-]+)?:(?:ecs\|eks):[a-z0-9-]+:[0-9]{12}:cluster/[a-zA-Z0-9_-]+$` | The cluster ARN. |
| `clusterDetails` | list<[ClusterDetails](shapes-1.md#clusterdetails)> | no | length 1..100 | Details about the cluster. |

### ClusterMetadata

- Kind: union
- The metadata for a cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `awsEcsMetadataDetails` | [AwsEcsMetadataDetails](shapes-1.md#awsecsmetadatadetails) | no |  | The details for an Amazon ECS cluster in the cluster metadata. |
| `awsEksMetadataDetails` | [AwsEksMetadataDetails](shapes-1.md#awseksmetadatadetails) | no |  | The details for an Amazon EKS cluster in the cluster metadata. |

### CodeFilePath

- Kind: structure
- Contains information on where a code vulnerability is located in your Lambda function.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fileName` | string | yes | length 1.. | The name of the file the code vulnerability was found in. |
| `filePath` | string | yes | length 1.. | The file path to the code that a vulnerability was found in. |
| `startLine` | integer | yes |  | The line number of the first line of code that a vulnerability was found in. |
| `endLine` | integer | yes |  | The line number of the last line of code that a vulnerability was found in. |

### CodeLine

- Kind: structure
- Contains information on the lines of code associated with a code snippet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `content` | string | yes | length 0..240 | The content of a line of code |
| `lineNumber` | integer | yes |  | The line number that a section of code is located at. |

### CodeRepositoryDetails

- Kind: structure
- Contains details about a code repository associated with a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `projectName` | string | no | length 1..512 | The name of the project in the code repository. |
| `integrationArn` | string | no | pattern `^arn:(aws[a-zA-Z-]*)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:codesecurity-integration\/[a-f0-9-]{36}$` | The Amazon Resource Name (ARN) of the code security integration associated with the repository. |
| `providerType` | string | no |  | The type of repository provider (such as GitHub, GitLab, etc.). |

### CodeScanStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `SUCCESSFUL` |  |
| `FAILED` |  |
| `SKIPPED` |  |

### CodeSecurityIntegrationVpcConfiguration

- Kind: structure
- The VPC configuration that Amazon Inspector uses to connect to a source code repository provider that is hosted in a private network.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vpcId` | string | yes | pattern `^vpc-([a-z0-9]{8}\|[a-z0-9]{17}\|\*)$` | The ID of the VPC that Amazon Inspector connects through to reach the repository provider. |
| `vpcEndpointId` | string | yes | pattern `^vpce-[0-9a-f]{8}([0-9a-f]{9})?$` | The ID of the VPC endpoint used for the connection. |
| `codeConnectionsHostArn` | string | no | pattern `^arn:aws(-[\w]+)*:(codestar-connections\|codeconnections):.+:[0-9]{12}:host\/.+$` | The Amazon Resource Name (ARN) of the AWS CodeConnections host used for the connection. |
| `subnetIds` | list<string> | no | length ..16 | The IDs of the subnets used for the connection. |
| `securityGroups` | list<string> | no | length ..5 | The IDs of the security groups used for the connection. |
| `tlsCertificate` | string | no | length 1..16384; pattern `^[\s\S]*$`; sensitive | The TLS certificate used to establish a trusted connection to the repository provider. |

### CodeSecurityResource

- Kind: union
- Identifies a specific resource in a code repository that will be scanned.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `projectId` | string | no | pattern `^project-[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier of the project in the code repository. |

### CodeSecurityScanConfigurationAssociationSummary

- Kind: structure
- A summary of an association between a code repository and a scan configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resource` | [CodeSecurityResource](shapes-1.md#codesecurityresource) | no |  |  |

### CodeSnippetError

- Kind: structure
- Contains information about any errors encountered while trying to retrieve a code snippet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `findingArn` | string | yes | length 1..100; pattern `^arn:(aws[a-zA-Z-]*)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:finding/[a-f0-9]{32}$` | The ARN of the finding that a code snippet couldn't be retrieved for. |
| `errorCode` | string | yes |  | The error code for the error that prevented a code snippet from being retrieved. |
| `errorMessage` | string | yes | length 1.. | The error message received when Amazon Inspector failed to retrieve a code snippet. |

### CodeVulnerabilityDetails

- Kind: structure
- Contains information on the code vulnerability identified in your Lambda function.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filePath` | [CodeFilePath](shapes-1.md#codefilepath) | yes |  | Contains information on where the code vulnerability is located in your code. |
| `detectorTags` | list<string> | no | length 1..10 | The detector tag associated with the vulnerability. Detector tags group related vulnerabilities by common themes or tactics. For a list of available tags by programming language, see [Java tags](https://docs.aws.amazon.com/codeguru/detector-library/java/tags/), or [Python tags](https://docs.aws.amazon.com/codeguru/detector-library/python/tags/). |
| `referenceUrls` | list<string> | no | length 1..10 | A URL containing supporting documentation about the code vulnerability detected. |
| `ruleId` | string | no | length 1.. | The identifier for a rule that was used to detect the code vulnerability. |
| `sourceLambdaLayerArn` | string | no | pattern `^arn:[a-zA-Z0-9-]+:lambda:[a-zA-Z0-9-]+:\d{12}:layer:[a-zA-Z0-9-_]+:[0-9]+$` | The Amazon Resource Name (ARN) of the Lambda layer that the code vulnerability was detected in. |
| `detectorId` | string | yes | length 1.. | The ID for the Amazon CodeGuru detector associated with the finding. For more information on detectors see [Amazon CodeGuru Detector Library](https://docs.aws.amazon.com/codeguru/detector-library). |
| `detectorName` | string | yes | length 1.. | The name of the detector used to identify the code vulnerability. For more information on detectors see [CodeGuru Detector Library](https://docs.aws.amazon.com/codeguru/detector-library). |
| `cwes` | list<string> | yes | length 1..10 | The Common Weakness Enumeration (CWE) item associated with the detected vulnerability. |

### ComputePlatform

- Kind: structure
- A compute platform.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vendor` | string | no | length ..16 | The compute platform vendor. |
| `product` | string | no | length ..32 | The compute platform product. |
| `version` | string | no | length ..8 | The compute platform version. |

### ConfigurationLevel

- Kind: enum

| Value | Description |
|---|---|
| `ORGANIZATION` |  |
| `ACCOUNT` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- A conflict occurred. This exception occurs when the same resource is being modified by concurrent requests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceId` | string | yes |  | The ID of the conflicting resource. |
| `resourceType` | string | yes |  | The type of the conflicting resource. |

### ConnectorArnComparison

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS` |  |

### ConnectorArnFilter

- Kind: structure
- A filter that matches connectors by connector ARN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `comparison` | [ConnectorArnComparison](shapes-1.md#connectorarncomparison) | yes |  | The comparison operator for the connector ARN filter. |
| `value` | string | yes | length 1..256; pattern `^arn:aws(-[a-z]+)*:inspector2:[a-z0-9-]+:[0-9]{12}:connector/([a-f0-9-]+\|aws-service-connector/.+/[a-f0-9-]+)$` | The connector ARN value to filter by. |

### ConnectorCloudProvider

- Kind: enum

| Value | Description |
|---|---|
| `AZURE` |  |
| `GCP` |  |

### ConnectorContainerImageScanConfiguration

- Kind: structure
- The container image scanning settings for a connector, including how long pushed and pulled images continue to be rescanned for vulnerabilities.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pushDuration` | string | no |  | The amount of time after a container image is pushed to a repository during which Amazon Inspector continues to rescan the image for vulnerabilities. Valid values are `LIFETIME`, `DAYS_3`, `DAYS_7`, `DAYS_14`, `DAYS_30`, `DAYS_60`, `DAYS_90`, and `DAYS_180`. |
| `pullDuration` | string | no |  | The amount of time after a container image is last pulled from a repository during which Amazon Inspector continues to rescan the image for vulnerabilities. Valid values are `DAYS_3`, `DAYS_7`, `DAYS_14`, `DAYS_30`, `DAYS_60`, `DAYS_90`, and `DAYS_180`. |

### ConnectorHealth

- Kind: structure
- The health and connectivity status of a connector, including the last time the status was checked and any diagnostic message. Returned as part of the `Connector` structure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `connectorStatus` | [ConnectorHealthStatus](shapes-1.md#connectorhealthstatus) | yes |  | The health status of the connector. |
| `lastCheckedAt` | timestamp | yes |  | The date and time when the connector health was last checked. |
| `message` | string | no |  | A message providing additional details about the connector health status. |

### ConnectorHealthStatus

- Kind: enum

| Value | Description |
|---|---|
| `CONNECTED` |  |
| `DEGRADED` |  |
| `FAILED_TO_CONNECT` |  |
| `PENDING_AUTHORIZATION` |  |
| `PENDING_CONFIGURATION` |  |
| `UNKNOWN` |  |

### ConnectorScanConfiguration

- Kind: structure
- The scan settings that Amazon Inspector applies to resources discovered through a connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `containerImageScanning` | [ConnectorContainerImageScanConfiguration](shapes-1.md#connectorcontainerimagescanconfiguration) | no |  | The container image scanning configuration, including push and pull duration settings. |

### ConnectorScanConfigurationItem

- Kind: structure
- Represents a scan configuration and the connectors it applies to. Returned in the results of a `ListConnectorScanConfigurations` request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `awsConfigConnectorArn` | string | yes | length 1..512; pattern `^arn:([^:]+):config:([^:]+):([^:]+):connector/([^/]+)/([^/]+)/([^/:\s]+)$` | The ARN of the Amazon Web Services Config connector. |
| `connectorArns` | list<string> | yes |  | The list of connector ARNs associated with this Amazon Web Services Config connector. |
| `scanConfiguration` | [ConnectorScanConfiguration](shapes-1.md#connectorscanconfiguration) | yes |  | The scan configuration settings. |

### ConnectorType

- Kind: enum

| Value | Description |
|---|---|
| `CUSTOMER_MANAGED` |  |
| `SERVICE_LINKED` |  |

### ConnectorTypeComparison

- Kind: enum

| Value | Description |
|---|---|
| `EQUALS` |  |

### ConnectorTypeFilter

- Kind: structure
- A filter that matches connectors by connector type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `comparison` | [ConnectorTypeComparison](shapes-1.md#connectortypecomparison) | yes |  | The comparison operator for the connector type filter. |
| `value` | [ConnectorType](shapes-1.md#connectortype) | yes |  | The connector type value to filter by. |

### ContainerImageMetadata

- Kind: structure
- Contains metadata about a container image associated with a covered resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `imageTags` | list<string> | no |  | The tags attached to the container image. |
| `imagePulledAt` | timestamp | no |  | The date and time the container image was pulled. |
| `lastInUseAt` | timestamp | no |  | The last time the container image was in use. |
| `inUseCount` | long | no |  | The number of times the container image is in use. |

### ContainerRegistryMetadata

- Kind: structure
- Contains metadata about a container registry associated with a covered resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the container registry. |

### ContainerRepositoryMetadata

- Kind: structure
- Contains metadata about a container repository associated with a covered resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the container repository. |
| `scanFrequency` | string | no |  | The scan frequency for the container repository. |

### ContinuousIntegrationScanConfiguration

- Kind: structure
- Configuration settings for continuous integration scans that run automatically when code changes are made.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `supportedEvents` | list<[ContinuousIntegrationScanEvent](shapes-1.md#continuousintegrationscanevent)> | yes | length 1..2 | The repository events that trigger continuous integration scans, such as pull requests or commits. |

### ContinuousIntegrationScanEvent

- Kind: enum

| Value | Description |
|---|---|
| `PULL_REQUEST` |  |
| `PUSH` |  |

### Counts

- Kind: structure
- a structure that contains information on the count of resources within a group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `count` | long | no | model default `0` | The number of resources. |
| `groupKey` | string | no |  | The key associated with this group |

### CoverageDateFilter

- Kind: structure
- Contains details of a coverage date filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startInclusive` | timestamp | no |  | A timestamp representing the start of the time period to filter results by. |
| `endInclusive` | timestamp | no |  | A timestamp representing the end of the time period to filter results by. |

### CoverageFilterCriteria

- Kind: structure
- A structure that identifies filter criteria for `GetCoverageStatistics`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scanStatusCode` | list<[CoverageStringFilter](shapes-1.md#coveragestringfilter)> | no | length 1..10 | The scan status code to filter on. Valid values are: `ValidationException`, `InternalServerException`, `ResourceNotFoundException`, `BadRequestException`, and `ThrottlingException`. |
| `scanStatusReason` | list<[CoverageStringFilter](shapes-1.md#coveragestringfilter)> | no | length 1..10 | The scan status reason to filter on. |
| `accountId` | list<[CoverageStringFilter](shapes-1.md#coveragestringfilter)> | no | length 1..10 | An array of Amazon Web Services account IDs to return coverage statistics for. |
| `resourceId` | list<[CoverageStringFilter](shapes-1.md#coveragestringfilter)> | no | length 1..10 | An array of Amazon Web Services resource IDs to return coverage statistics for. |
| `resourceType` | list<[CoverageStringFilter](shapes-1.md#coveragestringfilter)> | no | length 1..10 | An array of resource types to return coverage statistics for. Valid values:<br>- Amazon Web Services – `AWS_EC2_INSTANCE`, `AWS_LAMBDA_FUNCTION`, `AWS_ECR_CONTAINER_IMAGE`, `AWS_ECR_REPOSITORY`, `MACHINE_IMAGE`, `CODE_REPOSITORY`, or `AWS_ACCOUNT`.<br>- Microsoft Azure – `Microsoft.Compute/virtualMachines`, `Microsoft.ContainerRegistry/registries`, `Microsoft.ContainerRegistry/registry/containerRepository`, `Microsoft.ContainerRegistry/registry/containerImage`, or `Microsoft.Web/sites`.<br>- Google Cloud Platform (GCP) – `compute.googleapis.com/Instance`, `cloudfunctions.googleapis.com/Function`, `artifactregistry.googleapis.com/Repository`, or `artifactregistry.googleapis.com/DockerImage`. |
| `scanType` | list<[CoverageStringFilter](shapes-1.md#coveragestringfilter)> | no | length 1..10 | An array of Amazon Inspector scan types to return coverage statistics for. |
| `ecrRepositoryName` | list<[CoverageStringFilter](shapes-1.md#coveragestringfilter)> | no | length 1..10 | The Amazon ECR repository name to filter on. |
| `ecrImageTags` | list<[CoverageStringFilter](shapes-1.md#coveragestringfilter)> | no | length 1..10 | The Amazon ECR image tags to filter on. |
| `ec2InstanceTags` | list<[CoverageMapFilter](shapes-1.md#coveragemapfilter)> | no | length 1..10 | The Amazon EC2 instance tags to filter on. |
| `lambdaFunctionName` | list<[CoverageStringFilter](shapes-1.md#coveragestringfilter)> | no | length 1..10 | Returns coverage statistics for Amazon Web Services Lambda functions filtered by function names. |
| `lambdaFunctionTags` | list<[CoverageMapFilter](shapes-1.md#coveragemapfilter)> | no | length 1..10 | Returns coverage statistics for Amazon Web Services Lambda functions filtered by tag. |
| `lambdaFunctionRuntime` | list<[CoverageStringFilter](shapes-1.md#coveragestringfilter)> | no | length 1..10 | Returns coverage statistics for Amazon Web Services Lambda functions filtered by runtime. |
| `machineImageTags` | list<[CoverageMapFilter](shapes-1.md#coveragemapfilter)> | no | length 1..10 | The machine image tags to filter coverage results by. |
| `lastScannedAt` | list<[CoverageDateFilter](shapes-1.md#coveragedatefilter)> | no | length 1..10 | Filters Amazon Web Services resources based on whether Amazon Inspector has checked them for vulnerabilities within the specified time range. |
| `scanMode` | list<[CoverageStringFilter](shapes-1.md#coveragestringfilter)> | no | length 1..10 | The filter to search for Amazon EC2 instance coverage by scan mode. Valid values are `EC2_SSM_AGENT_BASED`, `EC2_AGENTLESS`, and `EC2_INSPECTOR_AGENT_BASED`. |
| `imagePulledAt` | list<[CoverageDateFilter](shapes-1.md#coveragedatefilter)> | no | length 1..10 | The date an image was last pulled at. |
| `ecrImageLastInUseAt` | list<[CoverageDateFilter](shapes-1.md#coveragedatefilter)> | no | length 1..10 | The Amazon ECR image that was last in use. |
| `ecrImageInUseCount` | list<[CoverageNumberFilter](shapes-1.md#coveragenumberfilter)> | no | length 1..10 | The number of Amazon ECR images in use. |
| `codeRepositoryProjectName` | list<[CoverageStringFilter](shapes-1.md#coveragestringfilter)> | no | length 1..10 | Filter criteria for code repositories based on project name. |
| `codeRepositoryProviderType` | list<[CoverageStringFilter](shapes-1.md#coveragestringfilter)> | no | length 1..10 | Filter criteria for code repositories based on provider type (such as GitHub, GitLab, etc.). |
| `codeRepositoryProviderTypeVisibility` | list<[CoverageStringFilter](shapes-1.md#coveragestringfilter)> | no | length 1..10 | Filter criteria for code repositories based on visibility setting (public or private). |
| `lastScannedCommitId` | list<[CoverageStringFilter](shapes-1.md#coveragestringfilter)> | no | length 1..10 | Filter criteria for code repositories based on the ID of the last scanned commit. |
| `cloudProvider` | list<[CoverageStringFilter](shapes-1.md#coveragestringfilter)> | no | length 1..10 | The cloud provider to filter coverage results by. Valid values:<br>- `AWS` – Amazon Web Services resources.<br>- `AZURE` – Microsoft Azure resources.<br>- `GCP` – Google Cloud Platform (GCP) resources. |
| `cloudProviderAccountId` | list<[CoverageStringFilter](shapes-1.md#coveragestringfilter)> | no | length 1..10 | The cloud provider account ID to filter coverage results by. The value format depends on the cloud provider:<br>- An Amazon Web Services account ID.<br>- An Azure subscription ID.<br>- A Google Cloud Platform (GCP) project ID, such as `my-project`. |
| `cloudProviderRegion` | list<[CoverageStringFilter](shapes-1.md#coveragestringfilter)> | no | length 1..10 | The cloud provider region to filter coverage results by. The value format depends on the cloud provider:<br>- An Amazon Web Services Region, such as `us-east-1`.<br>- An Azure region, such as `eastus`.<br>- A Google Cloud Platform (GCP) location, such as the region `us-central1` or the zone `us-central1-a`. |
| `cloudVmInstanceTags` | list<[CoverageMapFilter](shapes-1.md#coveragemapfilter)> | no | length 1..10 | The cloud VM instance tags to filter coverage results by. |
| `cloudContainerImageTags` | list<[CoverageStringFilter](shapes-1.md#coveragestringfilter)> | no | length 1..10 | The cloud container image tags to filter coverage results by. |
| `cloudContainerRepositoryName` | list<[CoverageStringFilter](shapes-1.md#coveragestringfilter)> | no | length 1..10 | The cloud container repository name to filter coverage results by. |
| `cloudContainerRegistryName` | list<[CoverageStringFilter](shapes-1.md#coveragestringfilter)> | no | length 1..10 | The cloud container registry name to filter coverage results by. |
| `cloudServerlessFunctionName` | list<[CoverageStringFilter](shapes-1.md#coveragestringfilter)> | no | length 1..10 | The cloud serverless function name to filter coverage results by. |
| `cloudServerlessFunctionRuntime` | list<[CoverageStringFilter](shapes-1.md#coveragestringfilter)> | no | length 1..10 | The cloud serverless function runtime to filter coverage results by. |
| `cloudServerlessFunctionTags` | list<[CoverageMapFilter](shapes-1.md#coveragemapfilter)> | no | length 1..10 | The cloud serverless function tags to filter coverage results by. |
| `cloudProviderOrgId` | list<[CoverageStringFilter](shapes-1.md#coveragestringfilter)> | no | length 1..10 | The cloud provider organization ID to filter coverage results by. The value format depends on the cloud provider:<br>- An Amazon Web Services Organizations organization ID.<br>- An Azure tenant ID.<br>- A numeric Google Cloud Platform (GCP) organization ID. |

### CoverageMapFilter

- Kind: structure
- Contains details of a coverage map filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `comparison` | string | yes |  | The operator to compare coverage on. |
| `key` | string | yes | length 1.. | The tag key associated with the coverage map filter. |
| `value` | string | no | length 1.. | The tag value associated with the coverage map filter. |

### CoverageNumberFilter

- Kind: structure
- The coverage number to be used in the filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `upperInclusive` | long | no |  | The upper inclusive for the coverage number.> |
| `lowerInclusive` | long | no |  | The lower inclusive for the coverage number. |

### CoverageStringFilter

- Kind: structure
- Contains details of a coverage string filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `comparison` | string | yes |  | The operator to compare strings on. |
| `value` | string | yes | length 1..1024 | The value to compare strings on. |

### CreateCisTargets

- Kind: structure
- Creates CIS targets.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountIds` | list<string> | yes | length 1..10000 | The CIS target account ids. |
| `targetResourceTags` | map<string, list<string>> | yes | length 1..5 | The CIS target resource tags. |

### CreateGitHubEnterpriseIntegrationDetail

- Kind: structure
- Contains the details required to create an integration with a GitHub Enterprise Server instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceUrl` | string | yes | pattern `^https://[-a-zA-Z0-9()@:%_+.~#?&//=]{1,1024}$`; sensitive | The URL of the GitHub Enterprise Server instance. |
| `vpcConfiguration` | [CodeSecurityIntegrationVpcConfiguration](shapes-1.md#codesecurityintegrationvpcconfiguration) | no |  | The VPC configuration used to connect to the GitHub Enterprise Server instance in a private network. For publicly accessible instances, omit this field. |

### CreateGitLabSelfManagedIntegrationDetail

- Kind: structure
- Contains details required to create an integration with a self-managed GitLab instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `instanceUrl` | string | yes | pattern `^https://[-a-zA-Z0-9()@:%_+.~#?&//=]{1,1024}$`; sensitive | The URL of the self-managed GitLab instance. |
| `accessToken` | string | yes | sensitive | The personal access token used to authenticate with the self-managed GitLab instance. |
| `vpcConfiguration` | [CodeSecurityIntegrationVpcConfiguration](shapes-1.md#codesecurityintegrationvpcconfiguration) | no |  | The VPC configuration used to connect to the self-managed GitLab instance in a private network. For publicly accessible instances, omit this field. |

### CreateIntegrationDetail

- Kind: union
- Contains details required to create a code security integration with a specific repository provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `gitlabSelfManaged` | [CreateGitLabSelfManagedIntegrationDetail](shapes-1.md#creategitlabselfmanagedintegrationdetail) | no |  | Details specific to creating an integration with a self-managed GitLab instance. |
| `githubEnterprise` | [CreateGitHubEnterpriseIntegrationDetail](shapes-1.md#creategithubenterpriseintegrationdetail) | no |  | Details specific to creating an integration with a GitHub Enterprise Server instance. |

### Cvss2

- Kind: structure
- The Common Vulnerability Scoring System (CVSS) version 2 details for the vulnerability.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `baseScore` | double | no | model default `0` | The CVSS v2 base score for the vulnerability. |
| `scoringVector` | string | no | length 0.. | The scoring vector associated with the CVSS v2 score. |

### Cvss3

- Kind: structure
- The Common Vulnerability Scoring System (CVSS) version 3 details for the vulnerability.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `baseScore` | double | no | model default `0` | The CVSS v3 base score for the vulnerability. |
| `scoringVector` | string | no | length 0.. | The scoring vector associated with the CVSS v3 score. |

### Cvss4

- Kind: structure
- The Common Vulnerability Scoring System (CVSS) version 4 details for the vulnerability.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `baseScore` | double | no | model default `0` | The base CVSS v4 score for the vulnerability finding, which rates the severity of the vulnerability on a scale from 0 to 10. |
| `scoringVector` | string | no | length 0.. | The CVSS v4 scoring vector, which contains the metrics and measurements that were used to calculate the base score. |

### CvssScore

- Kind: structure
- The CVSS score for a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `baseScore` | double | yes |  | The base CVSS score used for the finding. |
| `scoringVector` | string | yes | length 1.. | The vector string of the CVSS score. |
| `version` | string | yes | length 1.. | The version of CVSS used for the score. |
| `source` | string | yes | length 1.. | The source of the CVSS score. |

### CvssScoreAdjustment

- Kind: structure
- Details on adjustments Amazon Inspector made to the CVSS score for a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metric` | string | yes | length 1.. | The metric used to adjust the CVSS score. |
| `reason` | string | yes | length 1.. | The reason the CVSS score has been adjustment. |

### CvssScoreDetails

- Kind: structure
- Information about the CVSS score.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scoreSource` | string | yes | length 1.. | The source for the CVSS score. |
| `cvssSource` | string | no | length 1.. | The source of the CVSS data. |
| `version` | string | yes | length 1.. | The CVSS version used in scoring. |
| `score` | double | yes |  | The CVSS score. |
| `scoringVector` | string | yes | length 1.. | The vector for the CVSS score. |
| `adjustments` | list<[CvssScoreAdjustment](shapes-1.md#cvssscoreadjustment)> | no |  | An object that contains details about adjustment Amazon Inspector made to the CVSS score. |

### DateFilter

- Kind: structure
- Contains details on the time range used to filter findings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startInclusive` | timestamp | no |  | A timestamp representing the start of the time period filtered on. |
| `endInclusive` | timestamp | no |  | A timestamp representing the end of the time period filtered on. |

### Day

- Kind: enum

| Value | Description |
|---|---|
| `SUN` |  |
| `MON` |  |
| `TUE` |  |
| `WED` |  |
| `THU` |  |
| `FRI` |  |
| `SAT` |  |

### DelegatedAdmin

- Kind: structure
- Details of the Amazon Inspector delegated administrator for your organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID of the Amazon Inspector delegated administrator for your organization. |
| `relationshipStatus` | string | no |  | The status of the Amazon Inspector delegated administrator. |

### DelegatedAdminAccount

- Kind: structure
- Details of the Amazon Inspector delegated administrator for your organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID of the Amazon Inspector delegated administrator for your organization. |
| `status` | string | no |  | The status of the Amazon Inspector delegated administrator. |

### Destination

- Kind: structure
- Contains details of the Amazon S3 bucket and KMS key used to export findings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bucketName` | string | yes |  | The name of the Amazon S3 bucket to export findings to. |
| `keyPrefix` | string | no |  | The prefix that the findings will be written under. |
| `kmsKeyArn` | string | yes |  | The ARN of the KMS key used to encrypt data when exporting findings. |
| `expectedBucketOwner` | string | no | length 12..12; pattern `^\d{12}$` | The Amazon Web Services account ID of the expected owner of the Amazon S3 bucket. If the actual bucket owner does not match, the export request fails. |

### DisassociateConfigurationRequest

- Kind: structure
- Contains details about a request to disassociate a code repository from a scan configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scanConfigurationArn` | string | yes | pattern `^arn:(aws[a-zA-Z-]*)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:owner/(\d{12}\|o-[a-z0-9]{10,32})/codesecurity-configuration/[a-f0-9-]{36}$` | The Amazon Resource Name (ARN) of the scan configuration to disassociate from a code repository. |
| `resource` | [CodeSecurityResource](shapes-1.md#codesecurityresource) | yes |  |  |

### Ec2Configuration

- Kind: structure
- Enables agent-based scanning, which scans instances that are not managed by SSM.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scanMode` | string | yes |  | The scan method that is applied to the instance. |
| `activateVMScanner` | boolean | no |  | Whether to activate Amazon Inspector VM scanner for Amazon EC2 scanning. |

### Ec2Metadata

- Kind: structure
- Meta data details of an Amazon EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | no |  | The tags attached to the instance. |
| `amiId` | string | no | pattern `^ami-([a-z0-9]{8}\|[a-z0-9]{17}\|\*)$` | The ID of the Amazon Machine Image (AMI) used to launch the instance. |
| `platform` | string | no |  | The platform of the instance. |

### Ec2ScanModeState

- Kind: structure
- The state of your Amazon EC2 scan mode configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scanMode` | string | no |  | The scan method that is applied to the instance. |
| `scanModeStatus` | string | no |  | The status of the Amazon EC2 scan mode setting. |

### EcrConfiguration

- Kind: structure
- Details about the ECR automated re-scan duration setting for your environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rescanDuration` | string | yes |  | The rescan duration configured for image push date. |
| `pullDateRescanDuration` | string | no |  | The rescan duration configured for image pull date. |
| `pullDateRescanMode` | string | no |  | The pull date for the re-scan mode. |

### EcrConfigurationState

- Kind: structure
- Details about the state of the ECR scans for your environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rescanDurationState` | [EcrRescanDurationState](shapes-1.md#ecrrescandurationstate) | no |  | An object that contains details about the state of the ECR re-scan settings. |

### EcrContainerImageMetadata

- Kind: structure
- Information on the Amazon ECR image metadata associated with a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tags` | list<string> | no |  | Tags associated with the Amazon ECR image metadata. |
| `imagePulledAt` | timestamp | no |  | The date an image was last pulled at. |
| `lastInUseAt` | timestamp | no |  | The last time an Amazon ECR image was used in an Amazon ECS task or Amazon EKS pod. |
| `inUseCount` | long | no |  | The number of Amazon ECS tasks or Amazon EKS pods where the Amazon ECR container image is in use. |

### EcrRepositoryMetadata

- Kind: structure
- Information on the Amazon ECR repository metadata associated with a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the Amazon ECR repository. |
| `scanFrequency` | string | no |  | The frequency of scans. |

### EcrRescanDurationState

- Kind: structure
- Details about the state of your ECR re-scan duration settings. The ECR re-scan duration defines how long an ECR image will be actively scanned by Amazon Inspector. When the number of days since an image was last pushed exceeds the duration configured for image pull date, and the duration configured for image pull date, the monitoring state of that image becomes `inactive` and all associated findings are scheduled for closure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rescanDuration` | string | no |  | The rescan duration configured for image push date. |
| `status` | string | no |  | The status of changes to the ECR automated re-scan duration. |
| `updatedAt` | timestamp | no |  | A timestamp representing when the last time the ECR scan duration setting was changed. |
| `pullDateRescanDuration` | string | no |  | The rescan duration configured for image pull date. |
| `pullDateRescanMode` | string | no |  | The pull date for the re-scan mode. |

### EnablementStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `PENDING_ENABLEMENT` |  |
| `FAILED_TO_ENABLE` |  |
| `PENDING_UPDATE` |  |
| `FAILED_TO_UPDATE` |  |
| `PENDING_DELETION` |  |
| `DELETED` |  |
| `FAILED_TO_DELETE` |  |

### Epss

- Kind: structure
- Details about the Exploit Prediction Scoring System (EPSS) score.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `score` | double | no | model default `0` | The Exploit Prediction Scoring System (EPSS) score. |

### EpssDetails

- Kind: structure
- Details about the Exploit Prediction Scoring System (EPSS) score for a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `score` | double | no | range 0.0..1.0; model default `0` | The EPSS score. |

### Evidence

- Kind: structure
- Details of the evidence for a vulnerability identified in a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `evidenceRule` | string | no | length 0.. | The evidence rule. |
| `evidenceDetail` | string | no | length 0.. | The evidence details. |
| `severity` | string | no | length 0.. | The evidence severity. |

### ExploitObserved

- Kind: structure
- Contains information on when this exploit was observed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lastSeen` | timestamp | no |  | The date an time when the exploit was last seen. |
| `firstSeen` | timestamp | no |  | The date an time when the exploit was first seen. |

### ExploitabilityDetails

- Kind: structure
- The details of an exploit available for a finding discovered in your environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lastKnownExploitAt` | timestamp | no |  | The date and time of the last exploit associated with a finding discovered in your environment. |

### FailedAssociationResult

- Kind: structure
- Details about a failed attempt to associate or disassociate a code repository with a scan configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scanConfigurationArn` | string | no | pattern `^arn:(aws[a-zA-Z-]*)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:owner/(\d{12}\|o-[a-z0-9]{10,32})/codesecurity-configuration/[a-f0-9-]{36}$` | The Amazon Resource Name (ARN) of the scan configuration that failed to be associated or disassociated. |
| `resource` | [CodeSecurityResource](shapes-1.md#codesecurityresource) | no |  |  |
| `statusCode` | [AssociationResultStatusCode](shapes-1.md#associationresultstatuscode) | no |  | The status code indicating why the association or disassociation failed. |
| `statusMessage` | string | no | length 1.. | A message explaining why the association or disassociation failed. |

### FailedMemberAccountEc2DeepInspectionStatusState

- Kind: structure
- An object that contains details about a member account in your organization that failed to activate Amazon Inspector deep inspection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | length 12..12; pattern `^\d{12}$` | The unique identifier for the Amazon Web Services account of the organization member that failed to activate Amazon Inspector deep inspection. |
| `ec2ScanStatus` | string | no |  | The status of EC2 scanning in the account that failed to activate Amazon Inspector deep inspection. |
| `errorMessage` | string | no | length 1.. | The error message explaining why the account failed to activate Amazon Inspector deep inspection. |

### FindingDetail

- Kind: structure
- Details of the vulnerability identified in a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `findingArn` | string | no | length 1..100; pattern `^arn:(aws[a-zA-Z-]*)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:finding/[a-f0-9]{32}$` | The finding ARN that the vulnerability details are associated with. |
| `cisaData` | [CisaData](shapes-1.md#cisadata) | no |  | The Cybersecurity and Infrastructure Security Agency (CISA) details for a specific vulnerability. |
| `riskScore` | integer | no |  | The risk score of the vulnerability. |
| `evidences` | list<[Evidence](shapes-1.md#evidence)> | no |  | Information on the evidence of the vulnerability. |
| `ttps` | list<string> | no | length 0.. | The MITRE adversary tactics, techniques, or procedures (TTPs) associated with the vulnerability. |
| `tools` | list<string> | no |  | The known malware tools or kits that can exploit the vulnerability. |
| `exploitObserved` | [ExploitObserved](shapes-1.md#exploitobserved) | no |  | Contains information on when this exploit was observed. |
| `referenceUrls` | list<string> | no | length 0..100 | The reference URLs for the vulnerability data. |
| `cwes` | list<string> | no | length 0.. | The Common Weakness Enumerations (CWEs) associated with the vulnerability. |
| `epssScore` | double | no |  | The Exploit Prediction Scoring System (EPSS) score of the vulnerability. |

### FindingDetailsError

- Kind: structure
- Details about an error encountered when trying to return vulnerability data for a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `findingArn` | string | yes | length 1..100; pattern `^arn:(aws[a-zA-Z-]*)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:finding/[a-f0-9]{32}$` | The finding ARN that returned an error. |
| `errorCode` | string | yes |  | The error code. |
| `errorMessage` | string | yes | length 1.. | The error message. |

### FindingTypeAggregation

- Kind: structure
- The details that define an aggregation based on finding type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `findingType` | string | no |  | The finding type to aggregate. |
| `resourceType` | string | no |  | The resource type to aggregate. For Google Cloud Platform (GCP) resources, the resource type is `compute.googleapis.com/Instance`, `cloudfunctions.googleapis.com/Function`, or `artifactregistry.googleapis.com/DockerImage`. |
| `sortOrder` | string | no |  | The order to sort results by. |
| `sortBy` | string | no |  | The value to sort results by. |

### FreeTrialAccountInfo

- Kind: structure
- Information about the Amazon Inspector free trial for an account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | pattern `[0-9]{12}` | The account associated with the Amazon Inspector free trial information. |
| `freeTrialInfo` | list<[FreeTrialInfo](shapes-1.md#freetrialinfo)> | yes |  | Contains information about the Amazon Inspector free trial for an account. |

### FreeTrialInfo

- Kind: structure
- An object that contains information about the Amazon Inspector free trial for an account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | yes |  | The type of scan covered by the Amazon Inspector free trail. |
| `start` | timestamp | yes |  | The date and time that the Amazon Inspector free trail started for a given account. |
| `end` | timestamp | yes |  | The date and time that the Amazon Inspector free trail ends for a given account. |
| `status` | string | yes |  | The order to sort results by. |
| `cloudProvider` | string | no |  | The cloud provider associated with the free trial information. Valid values:<br>- `AWS` – Amazon Web Services resources.<br>- `AZURE` – Microsoft Azure resources.<br>- `GCP` – Google Cloud Platform (GCP) resources. |

### FreeTrialInfoError

- Kind: structure
- Information about an error received while accessing free trail data for an account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | pattern `[0-9]{12}` | The account associated with the Amazon Inspector free trial information. |
| `code` | string | yes |  | The error code. |
| `message` | string | yes |  | The error message returned. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/inspector2/service/2020-06-08/inspector2-2020-06-08.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
