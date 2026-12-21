---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/guardduty/service/2017-11-28/guardduty-2017-11-28.json
---

# Amazon GuardDuty data types (guardduty) (part 2/5)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `guardduty`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/guardduty/service/2017-11-28/guardduty-2017-11-28.json#L19762-L19772 (shape `ManagedBy`, lines 19762-19772 of the model file, verbatim):

```json
    "com.amazonaws.guardduty#ManagedBy": {
      "type": "enum",
      "members": {
        "GUARDDUTY_POLICY": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "GUARDDUTY_POLICY"
          }
        }
      }
    },
```

## Options / Props

### AccountAffectedResource

- Kind: structure
- Contains the number of findings associated with a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | no |  | The identifier of the resource. |
| `Type` | [InvestigationResourceType](shapes-2.md#investigationresourcetype) | no |  | The type of the resource. Possible values are `EC2_INSTANCE`, `EBS_VOLUME`, `S3_BUCKET`, `IAM_ROLE`, `IAM_USER`, `IAM_ACCESS_KEY`, `LAMBDA_FUNCTION`, `EKS_CLUSTER`, `ECS_CLUSTER`, `KUBERNETES_WORKLOAD`, `RDS_INSTANCE`, `RDS_DB_USER`, and `EC2_SECURITY_GROUP`. |
| `FindingCount` | integer | no |  | The number of findings associated with the resource. |

### AccountFreeTrialInfo

- Kind: structure
- Provides details of the GuardDuty member account that uses a free trial service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no |  | The account identifier of the GuardDuty member account. |
| `DataSources` | [DataSourcesFreeTrial](shapes-2.md#datasourcesfreetrial) | no | deprecated: This parameter is deprecated, use Features instead | Describes the data source enabled for the GuardDuty member account. |
| `Features` | list<[FreeTrialFeatureConfigurationResult](shapes-2.md#freetrialfeatureconfigurationresult)> | no |  | A list of features enabled for the GuardDuty account. |

### AffectedResource

- Kind: structure
- Contains information about a resource that an action applies to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | no |  | The identifier of the resource. |
| `Type` | [InvestigationResourceType](shapes-2.md#investigationresourcetype) | no |  | The type of the resource. Possible values are `EC2_INSTANCE`, `EBS_VOLUME`, `S3_BUCKET`, `IAM_ROLE`, `IAM_USER`, `IAM_ACCESS_KEY`, `LAMBDA_FUNCTION`, `EKS_CLUSTER`, `ECS_CLUSTER`, `KUBERNETES_WORKLOAD`, `RDS_INSTANCE`, `RDS_DB_USER`, and `EC2_SECURITY_GROUP`. |
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the resource. |

### Baseline

- Kind: structure
- Contains a comparison of findings against the normal behavior of an account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TotalFindings` | long | no | range 0.. | The total number of findings. |
| `BaselineFindings` | list<[FindingTypeClassification](shapes-1.md#findingtypeclassification)> | no | length 0..50 | The finding types that are consistent with normal behavior. |
| `AnomalousFindings` | list<[FindingTypeClassification](shapes-1.md#findingtypeclassification)> | no | length 0..50 | The finding types that deviate from normal behavior. |

### BedrockGuardrailDetails

- Kind: structure
- Contains information about the Bedrock guardrail that was involved in a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GuardrailArn` | string | no | length 0..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:guardrail/[a-z0-9]+$`; deprecated: Use guardrails list instead | The ARN of the Bedrock guardrail. This field is deprecated. Use the `guardrails` list instead. |
| `GuardrailVersion` | string | no | length 1..8; pattern `^(([1-9][0-9]{0,7})\|(DRAFT))$`; deprecated: Use guardrails list instead | The version of the Bedrock guardrail. This field is deprecated. Use the `guardrails` list instead. |
| `Guardrails` | list<[BedrockGuardrail](shapes-1.md#bedrockguardrail)> | no | length ..10 | The list of Bedrock guardrails associated with the finding. |
| `GuardrailAction` | [GuardrailAction](shapes-2.md#guardrailaction) | no |  | Indicates whether the guardrail intervened or not. |
| `GuardrailSource` | [GuardrailSource](shapes-2.md#guardrailsource) | no |  | Indicates whether the guardrail was applied on the input or output of the model invocation. |
| `ContentPolicyFilters` | list<[ContentPolicyFilter](shapes-1.md#contentpolicyfilter)> | no | length ..10 | The list of content policy filters that matched during the guardrail evaluation. |

### BedrockGuardrailResource

- Kind: structure
- Contains details about an Amazon Bedrock guardrail evaluated during a model invocation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Version` | string | no | length 1..8; pattern `^(([1-9][0-9]{0,7})\|(DRAFT)\|(ENFORCED))$` | The version of the Amazon Bedrock guardrail. Valid values are a numeric version, `DRAFT`, or `ENFORCED`. |
| `GuardrailAction` | [GuardrailAction](shapes-2.md#guardrailaction) | no |  | Indicates whether the guardrail intervened during the model invocation. |
| `GuardrailSource` | [GuardrailSource](shapes-2.md#guardrailsource) | no |  | Indicates whether the guardrail was applied on the input or output of the model invocation. |

### Countermeasure

- Kind: structure
- Contains the actions that you can take for one defensive tactic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DefenseTactic` | [DefenseTactic](shapes-1.md#defensetactic) | no |  | The defensive tactic. Possible values are `Isolate`, `Evict`, `Restore`, `Harden`, and `Detect`. |
| `Actions` | list<[CountermeasureAction](shapes-2.md#countermeasureaction)> | no | length ..25 | The actions for the defensive tactic. |
| `Description` | string | no |  | A description of the countermeasure. |

### CountermeasureAction

- Kind: structure
- Contains an action that you can take to respond to a threat.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Title` | string | no |  | A short title for the action. |
| `Description` | string | no |  | A description of the action. |
| `Priority` | [ActionPriority](shapes-1.md#actionpriority) | no |  | The priority of the action. Possible values are `IMMEDIATE`, `SHORT_TERM`, and `STRATEGIC`. |
| `DefenseTechnique` | string | no |  | The defensive technique that the action applies. |
| `Mitigates` | list<string> | no | length ..20 | The MITRE ATT&CK technique IDs that the action mitigates, such as `T1059.004`. |
| `CliCommands` | list<string> | no | length ..20 | CLI commands that you can run to carry out the action. |
| `DispositionId` | integer | no |  | The numeric identifier of the action's disposition. |
| `Disposition` | [Disposition](shapes-1.md#disposition) | no |  | The outcome of the action. Possible values are `Isolated`, `Blocked`, `Deleted`, `Access Revoked`, and `Logged`. |
| `AffectedResources` | list<[AffectedResource](shapes-2.md#affectedresource)> | no | length ..50 | The resources that the action applies to. |

### CoverageEc2InstanceDetails

- Kind: structure
- Contains information about the Amazon EC2 instance runtime coverage details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | no |  | The Amazon EC2 instance ID. |
| `InstanceType` | string | no |  | The instance type of the Amazon EC2 instance. |
| `ClusterArn` | string | no |  | The cluster ARN of the Amazon ECS cluster running on the Amazon EC2 instance. |
| `AgentDetails` | [AgentDetails](shapes-1.md#agentdetails) | no |  | Information about the installed security agent. |
| `ManagementType` | [ManagementType](shapes-2.md#managementtype) | no |  | Indicates how the GuardDuty security agent is managed for this resource.<br>- `AUTO_MANAGED` indicates that GuardDuty deploys and manages updates for this resource.<br>- `MANUAL` indicates that you are responsible to deploy, update, and manage the GuardDuty security agent updates for this resource.<br>Note:<br>The `DISABLED` status doesn't apply to Amazon EC2 instances and Amazon EKS clusters. |

### CoverageEcsClusterDetails

- Kind: structure
- Contains information about Amazon ECS cluster runtime coverage details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterName` | string | no |  | The name of the Amazon ECS cluster. |
| `FargateDetails` | [FargateDetails](shapes-2.md#fargatedetails) | no |  | Information about the Fargate details associated with the Amazon ECS cluster. |
| `ContainerInstanceDetails` | [ContainerInstanceDetails](shapes-1.md#containerinstancedetails) | no |  | Information about the Amazon ECS container running on Amazon EC2 instance. |

### CoverageEksClusterDetails

- Kind: structure
- Information about the EKS cluster that has a coverage status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterName` | string | no |  | Name of the EKS cluster. |
| `CoveredNodes` | long | no |  | Represents the nodes within the EKS cluster that have a `HEALTHY` coverage status. |
| `CompatibleNodes` | long | no |  | Represents all the nodes within the EKS cluster in your account. |
| `AddonDetails` | [AddonDetails](shapes-1.md#addondetails) | no |  | Information about the installed EKS add-on. |
| `ManagementType` | [ManagementType](shapes-2.md#managementtype) | no |  | Indicates how the Amazon EKS add-on GuardDuty agent is managed for this EKS cluster.<br>`AUTO_MANAGED` indicates GuardDuty deploys and manages updates for this resource.<br>`MANUAL` indicates that you are responsible to deploy, update, and manage the Amazon EKS add-on GuardDuty agent for this resource. |

### CoverageSortCriteria

- Kind: structure
- Information about the sorting criteria used in the coverage statistics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeName` | [CoverageSortKey](shapes-1.md#coveragesortkey) | no |  | Represents the field name used to sort the coverage details.<br>Note:<br>Replace the enum value `CLUSTER_NAME` with `EKS_CLUSTER_NAME`. `CLUSTER_NAME` has been deprecated. |
| `OrderBy` | [OrderBy](shapes-2.md#orderby) | no |  | The order in which the sorted findings are to be displayed. |

### DataSourcesFreeTrial

- Kind: structure
- Contains information about which data sources are enabled for the GuardDuty member account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudTrail` | [DataSourceFreeTrial](shapes-1.md#datasourcefreetrial) | no |  | Describes whether any Amazon Web Services CloudTrail management event logs are enabled as data sources. |
| `DnsLogs` | [DataSourceFreeTrial](shapes-1.md#datasourcefreetrial) | no |  | Describes whether any DNS logs are enabled as data sources. |
| `FlowLogs` | [DataSourceFreeTrial](shapes-1.md#datasourcefreetrial) | no |  | Describes whether any VPC Flow logs are enabled as data sources. |
| `S3Logs` | [DataSourceFreeTrial](shapes-1.md#datasourcefreetrial) | no |  | Describes whether any S3 data event logs are enabled as data sources. |
| `Kubernetes` | [KubernetesDataSourceFreeTrial](shapes-2.md#kubernetesdatasourcefreetrial) | no |  | Describes whether any Kubernetes logs are enabled as data sources. |
| `MalwareProtection` | [MalwareProtectionDataSourceFreeTrial](shapes-2.md#malwareprotectiondatasourcefreetrial) | no |  | Describes whether Malware Protection is enabled as a data source. |

### DetectorAdditionalConfigurationResult

- Kind: structure
- Information about the additional configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [FeatureAdditionalConfiguration](shapes-1.md#featureadditionalconfiguration) | no |  | Name of the additional configuration. |
| `Status` | [FeatureStatus](shapes-1.md#featurestatus) | no |  | Status of the additional configuration. |
| `UpdatedAt` | timestamp | no |  | The timestamp at which the additional configuration was last updated. This is in UTC format. |
| `ManagedBy` | [ManagedBy](shapes-2.md#managedby) | no |  | Indicates what manages the additional configuration. A value of `GUARDDUTY_POLICY` means a GuardDuty policy manages the additional configuration. |

### DetectorFeatureConfigurationResult

- Kind: structure
- Contains information about a GuardDuty feature.<br>Specifying both EKS Runtime Monitoring (`EKS_RUNTIME_MONITORING`) and Runtime Monitoring (`RUNTIME_MONITORING`) will cause an error. You can add only one of these two features because Runtime Monitoring already includes the threat detection for Amazon EKS resources. For more information, see [Runtime Monitoring](https://docs.aws.amazon.com/guardduty/latest/ug/runtime-monitoring.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [DetectorFeatureResult](shapes-1.md#detectorfeatureresult) | no |  | Indicates the name of the feature that can be enabled for the detector. |
| `Status` | [FeatureStatus](shapes-1.md#featurestatus) | no |  | Indicates the status of the feature that is enabled for the detector. |
| `UpdatedAt` | timestamp | no |  | The timestamp at which the feature object was updated. |
| `AdditionalConfiguration` | list<[DetectorAdditionalConfigurationResult](shapes-2.md#detectoradditionalconfigurationresult)> | no |  | Additional configuration for a resource. |
| `ManagedBy` | [ManagedBy](shapes-2.md#managedby) | no |  | Indicates what manages the feature. A value of `GUARDDUTY_POLICY` means a GuardDuty policy manages the feature. |

### FargateDetails

- Kind: structure
- Contains information about Amazon Web Services Fargate details associated with an Amazon ECS cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Issues` | list<string> | no | length 0..50 | Runtime coverage issues identified for the resource running on Amazon Web Services Fargate. |
| `ManagementType` | [ManagementType](shapes-2.md#managementtype) | no |  | Indicates how the GuardDuty security agent is managed for this resource.<br>- `AUTO_MANAGED` indicates that GuardDuty deploys and manages updates for this resource.<br>- `DISABLED` indicates that the deployment of the GuardDuty security agent is disabled for this resource.<br>Note:<br>The `MANUAL` status doesn't apply to the Amazon Web Services Fargate (Amazon ECS only) woprkloads. |

### FetchQuery

- Kind: structure
- Contains the parameters of a request that GuardDuty made to retrieve data during an investigation. The members that are set depend on the `FetchType` of the record.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Criteria` | list<[FetchCriterion](shapes-1.md#fetchcriterion)> | no | length 0..20 | The filter criteria that GuardDuty applied to the request. |
| `TimeWindow` | [FetchTimeWindow](shapes-1.md#fetchtimewindow) | no |  | The time range of the data that GuardDuty requested. |
| `RowLimit` | integer | no | range 1..1000 | The maximum number of rows that GuardDuty requested. Valid values are 1 to 1,000. |
| `AccountId` | string | no |  | The Amazon Web Services account ID that the request was made for. |
| `Indicator` | string | no | length 1..1024; sensitive | The threat indicator that GuardDuty looked up, such as an IP address, a domain, or a file hash. |
| `IndicatorType` | [InvestigationIndicatorType](shapes-2.md#investigationindicatortype) | no |  | The type of the threat indicator. Possible values are `IP`, `DOMAIN`, and `FILE`. |
| `FindingType` | string | no | length 1..100 | The finding type whose documentation GuardDuty retrieved. |
| `FindingId` | string | no | length 1..300 | The ID of the finding that GuardDuty retrieved. |

### FetchRecord

- Kind: structure
- Contains information about data that GuardDuty retrieved during an investigation, including what GuardDuty requested and what it received.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FetchType` | [FetchType](shapes-1.md#fetchtype) | yes |  | The kind of data that GuardDuty retrieved. The value determines which members of `Query` and `Result` can be set. Possible values:<br>- `FINDINGS` – GuardDuty findings.<br>- `DETECTOR` – The configuration of a GuardDuty detector.<br>- `REPUTATION` – Reputation information about a threat indicator, such as an IP address, a domain, or a file hash.<br>- `FINDING_TYPE_DOCUMENTATION` – The documentation for a finding type.<br>- `CLOUD_TRAIL_RAW_EVENTS` – Amazon Web Services CloudTrail events.<br>- `RUNTIME_SIGNALS` – Runtime signals.<br>- `MEMBER_ACCOUNTS` – A list of member accounts. |
| `Query` | [FetchQuery](shapes-2.md#fetchquery) | no |  | The request that GuardDuty made. Not every record includes a query. |
| `Result` | [FetchResult](shapes-2.md#fetchresult) | no |  | The data that GuardDuty received in response to the request. Not every record includes a result. |

### FetchResult

- Kind: structure
- Contains the data that GuardDuty received in response to a request during an investigation. The members that are set depend on the `FetchType` of the record.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ItemIds` | list<string> | no | length 0..50 | The identifiers of the items that were returned, such as finding IDs, event IDs, signal IDs, or account IDs, depending on `FetchType`. The list contains at most 50 identifiers; `TotalCount` can be larger. |
| `TotalCount` | long | no | range 0.. | The total number of items that were returned. This value can be greater than the number of identifiers in `ItemIds`. |
| `Features` | list<[InvestigationDetectorFeatureConfiguration](shapes-2.md#investigationdetectorfeatureconfiguration)> | no | length 0..50 | The configuration of the detector features that GuardDuty retrieved. |
| `Verdict` | [FetchVerdict](shapes-1.md#fetchverdict) | no |  | The reputation verdict for the threat indicator. Possible values are `THREAT`, `BENIGN`, and `NEUTRAL`. If the lookup returned more than one result, the verdict describes the first result. |
| `Documentation` | [FindingTypeDocumentation](shapes-2.md#findingtypedocumentation) | no |  | The documentation for the finding type that GuardDuty retrieved. |

### FindingTypeCount

- Kind: structure
- Contains the number of findings of a finding type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FindingType` | string | no |  | The finding type. |
| `Count` | integer | no |  | The number of findings of this type. |

### FindingTypeDocumentation

- Kind: structure
- Contains information about a finding type from the GuardDuty documentation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Description` | string | no | length 0..4096 | A short description of the finding type. |
| `Severity` | string | no |  | The severity of the finding type, as stated in the documentation. |
| `Feature` | string | no |  | The label that the documentation uses for the GuardDuty capability associated with the finding type. This value isn't a detector feature name. |
| `FullDescription` | string | no | length 0..4096 | The full description of the finding type. |
| `Remediation` | string | no | length 0..4096 | The recommended steps to remediate the finding type. |
| `LearnMoreLinks` | list<string> | no | length 0..10 | Links to more information about the finding type. |

### FindingTypeStatistics

- Kind: structure
- Information about each finding type associated with the `groupedByFindingType` statistics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FindingType` | string | no |  | Name of the finding type. |
| `LastGeneratedAt` | timestamp | no |  | The timestamp at which this finding type was last generated in your environment. |
| `TotalFindings` | integer | no |  | The total number of findings associated with generated for each distinct finding type. |

### FlowLogsConfigurationResult

- Kind: structure
- Contains information on the status of VPC flow logs as a data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [DataSourceStatus](shapes-1.md#datasourcestatus) | yes | length 1..300 | Denotes whether VPC flow logs is enabled as a data source. |

### FreeTrialFeatureConfigurationResult

- Kind: structure
- Contains information about the free trial period for a feature.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [FreeTrialFeatureResult](shapes-2.md#freetrialfeatureresult) | no |  | The name of the feature for which the free trial is configured. |
| `FreeTrialDaysRemaining` | integer | no |  | The number of the remaining free trial days for the feature. |

### FreeTrialFeatureResult

- Kind: enum

| Value | Description |
|---|---|
| `FLOW_LOGS` |  |
| `CLOUD_TRAIL` |  |
| `DNS_LOGS` |  |
| `S3_DATA_EVENTS` |  |
| `EKS_AUDIT_LOGS` |  |
| `EBS_MALWARE_PROTECTION` |  |
| `RDS_LOGIN_EVENTS` |  |
| `LAMBDA_NETWORK_LOGS` |  |
| `EKS_RUNTIME_MONITORING` |  |
| `EC2_RUNTIME_MONITORING` |  |
| `FARGATE_RUNTIME_MONITORING` |  |
| `AI_PROTECTION` |  |

### GeoLocation

- Kind: structure
- Contains information about the location of the remote IP address. By default, GuardDuty returns `Geolocation` with `Lat` and `Lon` as `0.0`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Lat` | double | no |  | The latitude information of the remote IP address. |
| `Lon` | double | no |  | The longitude information of the remote IP address. |

### GroupByType

- Kind: enum

| Value | Description |
|---|---|
| `ACCOUNT` |  |
| `DATE` |  |
| `FINDING_TYPE` |  |
| `RESOURCE` |  |
| `SEVERITY` |  |

### GuardrailAction

- Kind: enum

| Value | Description |
|---|---|
| `GUARDRAIL_INTERVENED` |  |
| `NONE` |  |

### GuardrailSource

- Kind: enum

| Value | Description |
|---|---|
| `INPUT` |  |
| `OUTPUT` |  |

### HighestSeverityThreatDetails

- Kind: structure
- Contains details of the highest severity threat detected during scan and number of infected files.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Severity` | string | no |  | Severity level of the highest severity threat detected. |
| `ThreatName` | string | no |  | Threat name of the highest severity threat detected as part of the malware scan. |
| `Count` | integer | no |  | Total number of infected files with the highest severity threat detected. |

### HostPath

- Kind: structure
- Represents a pre-existing file or directory on the host machine that the volume maps to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Path` | string | no |  | Path of the file or directory on the host that the volume maps to. |

### IamInstanceProfile

- Kind: structure
- Contains information about the EC2 instance profile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The profile ARN of the EC2 instance. |
| `Id` | string | no |  | The profile ID of the EC2 instance. |

### IamInstanceProfileV2

- Kind: structure
- Contains information about the IAM instance profile involved in a GuardDuty finding, including unique identifiers of the Amazon EC2 instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ec2InstanceUids` | list<string> | no | length 0..25 | A list of unique identifiers for the compromised Amazon EC2 instances that share the same IAM instance profile. |

### ImpersonatedUser

- Kind: structure
- Contains information about the impersonated user.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Username` | string | no |  | Information about the `username` that was being impersonated. |
| `Groups` | list<string> | no |  | The `group` to which the user name belongs. |

### IncrementalScanDetails

- Kind: structure
- Contains information about the incremental scan configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BaselineResourceArn` | string | yes | length 1..200 | Amazon Resource Name (ARN) of the baseline resource used for incremental scanning. The scan will only process changes since this baseline resource was created. |

### Indicator

- Kind: structure
- Contains information about the indicators that include a set of signals observed in an attack sequence.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | [IndicatorType](shapes-2.md#indicatortype) | yes |  | Specific indicator keys observed in the attack sequence. For description of the valid values for key, see [Attack sequence finding details](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_findings-summary.html#guardduty-extended-threat-detection-attack-sequence-finding-details) in the Amazon GuardDuty User Guide. |
| `Values` | list<string> | no | length 1..400 | Values associated with each indicator key. For example, if the indicator key is `SUSPICIOUS_NETWORK`, then the value will be the name of the network. If the indicator key is `ATTACK_TACTIC`, then the value will be one of the MITRE tactics. |
| `Title` | string | no | length 1..256 | Title describing the indicator. |

### IndicatorType

- Kind: enum

| Value | Description |
|---|---|
| `SUSPICIOUS_USER_AGENT` |  |
| `SUSPICIOUS_NETWORK` |  |
| `MALICIOUS_IP` |  |
| `TOR_IP` |  |
| `ATTACK_TACTIC` |  |
| `HIGH_RISK_API` |  |
| `ATTACK_TECHNIQUE` |  |
| `UNUSUAL_API_FOR_ACCOUNT` |  |
| `UNUSUAL_ASN_FOR_ACCOUNT` |  |
| `UNUSUAL_ASN_FOR_USER` |  |
| `SUSPICIOUS_PROCESS` |  |
| `MALICIOUS_DOMAIN` |  |
| `MALICIOUS_PROCESS` |  |
| `CRYPTOMINING_IP` |  |
| `CRYPTOMINING_DOMAIN` |  |
| `CRYPTOMINING_PROCESS` |  |
| `MALICIOUS_FILE` |  |
| `VULNERABILITY` |  |
| `MALICIOUS_PACKAGE` |  |
| `MISCONFIGURATION` |  |
| `REACHABILITY` |  |
| `SENSITIVE_DATA` |  |

### InternalServerErrorException

- Kind: structure (error, server, HTTP 500)
- An internal server error exception object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | The error message. |
| `Type` | string | no |  | The error type. |

### InvestigationActor

- Kind: structure
- Contains information about the identity that performed an activity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessKeyId` | string | no |  | The access key ID that the identity used. |
| `PrincipalId` | string | no |  | The ID of the principal. |
| `UserName` | string | no |  | The name of the user. |
| `UserType` | string | no |  | The type of the identity, such as `IAMUser`, `AssumedRole`, or `Root`. |
| `UserAgent` | string | no |  | The user agent that the identity used. |

### InvestigationDetectorFeature

- Kind: enum

| Value | Description |
|---|---|
| `CLOUD_TRAIL` |  |
| `DNS_LOGS` |  |
| `FLOW_LOGS` |  |
| `S3_DATA_EVENTS` |  |
| `EKS_AUDIT_LOGS` |  |
| `EBS_MALWARE_PROTECTION` |  |
| `RDS_LOGIN_EVENTS` |  |
| `EKS_RUNTIME_MONITORING` |  |
| `EKS_ADDON_MANAGEMENT` |  |
| `LAMBDA_NETWORK_LOGS` |  |
| `RUNTIME_MONITORING` |  |
| `ECS_FARGATE_AGENT_MANAGEMENT` |  |
| `EC2_AGENT_MANAGEMENT` |  |

### InvestigationDetectorFeatureConfiguration

- Kind: structure
- Contains information about the configuration of a detector feature. Each member is optional.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [InvestigationDetectorFeature](shapes-2.md#investigationdetectorfeature) | no |  | The name of the feature. Possible values are `CLOUD_TRAIL`, `DNS_LOGS`, `FLOW_LOGS`, `S3_DATA_EVENTS`, `EKS_AUDIT_LOGS`, `EBS_MALWARE_PROTECTION`, `RDS_LOGIN_EVENTS`, `EKS_RUNTIME_MONITORING`, `EKS_ADDON_MANAGEMENT`, `LAMBDA_NETWORK_LOGS`, `RUNTIME_MONITORING`, `ECS_FARGATE_AGENT_MANAGEMENT`, and `EC2_AGENT_MANAGEMENT`. |
| `Status` | [FeatureStatus](shapes-1.md#featurestatus) | no |  | The status of the feature. Possible values are `ENABLED` and `DISABLED`. |
| `UpdatedAt` | timestamp | no |  | The timestamp at which the feature configuration was last updated. |

### InvestigationEc2Instance

- Kind: structure
- Contains details about an Amazon EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | no |  | The ID of the instance. |
| `InstanceType` | string | no |  | The instance type. |
| `InstanceState` | string | no |  | The state of the instance. |
| `AvailabilityZone` | string | no |  | The Availability Zone of the instance. |
| `PrivateIpAddress` | string | no | sensitive | The private IP address of the instance. |
| `PublicIp` | string | no |  | The public IP address of the instance. |
| `VpcId` | string | no |  | The ID of the VPC in which the instance runs. |
| `SubnetId` | string | no |  | The ID of the subnet in which the instance runs. |
| `ImageId` | string | no |  | The ID of the Amazon Machine Image (AMI) that was used to launch the instance. |
| `LaunchedAt` | timestamp | no |  | The timestamp at which the instance was launched. |

### InvestigationEcsCluster

- Kind: structure
- Contains details about an Amazon ECS cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the cluster. |
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the cluster. |
| `Status` | string | no |  | The status of the cluster. |

### InvestigationEksCluster

- Kind: structure
- Contains details about an Amazon EKS cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the cluster. |
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the cluster. |
| `Status` | string | no |  | The status of the cluster. |
| `VpcId` | string | no |  | The ID of the VPC that is associated with the cluster. |

### InvestigationFilterCondition

- Kind: structure
- Contains the values that an investigation attribute must match. Specify `Equals`, `NotEquals`, or both, each with at least one value. If you specify both, an investigation must match both conditions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Equals` | list<string> | no |  | The values to match. An investigation matches if its attribute value equals any of the specified values. |
| `NotEquals` | list<string> | no |  | The values to exclude. An investigation matches only if its attribute value doesn't equal any of the specified values. An investigation that has no value for the attribute also matches. |

### InvestigationFilterCriteria

- Kind: structure
- Contains the criteria used to filter investigations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Criterion` | map<[InvestigationFilterCriterionKey](shapes-2.md#investigationfiltercriterionkey), [InvestigationFilterCondition](shapes-2.md#investigationfiltercondition)> | no |  | A map of investigation attributes to the conditions that they must match. When you specify more than one attribute, an investigation must match the conditions for every attribute. Valid attributes and values:<br>- `STATUS` – `RUNNING`, `COMPLETED`, and `FAILED`.<br>- `RISK_LEVEL` – `Info`, `Low`, `Medium`, `High`, and `Critical`.<br>- `CONFIDENCE` – `Unknown`, `Low`, `Medium`, and `High`.<br>- `FINDING_ID` – A finding ID, which is 32 lowercase hexadecimal characters.<br>- `INVESTIGATION_TYPE` – `FINDING`, `ACCOUNT`, and `ORGANIZATION`.<br>Values are case sensitive. GuardDuty sets the risk level, confidence, and investigation type of an investigation only when the investigation completes. |

### InvestigationFilterCriterionKey

- Kind: enum

| Value | Description |
|---|---|
| `STATUS` |  |
| `RISK_LEVEL` |  |
| `CONFIDENCE` |  |
| `FINDING_ID` |  |
| `INVESTIGATION_TYPE` |  |

### InvestigationIndicator

- Kind: structure
- Contains a threat indicator, such as an IP address, a domain, or a file hash.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | yes | length 1..1024; sensitive | The value of the indicator. |
| `Type` | [InvestigationIndicatorType](shapes-2.md#investigationindicatortype) | no |  | The type of the indicator. Possible values are `IP`, `DOMAIN`, and `FILE`. |

### InvestigationIndicatorType

- Kind: enum

| Value | Description |
|---|---|
| `IP` |  |
| `DOMAIN` |  |
| `FILE` |  |

### InvestigationKubernetesWorkload

- Kind: structure
- Contains details about a Kubernetes workload.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkloadType` | string | no |  | The type of the workload. |
| `WorkloadName` | string | no |  | The name of the workload. |
| `Containers` | string | no |  | The containers in the workload. |
| `Volumes` | string | no |  | The volumes of the workload. |
| `SecurityContext` | string | no |  | The security context of the workload. |

### InvestigationResourceType

- Kind: enum

| Value | Description |
|---|---|
| `EC2_INSTANCE` |  |
| `EBS_VOLUME` |  |
| `S3_BUCKET` |  |
| `IAM_ROLE` |  |
| `IAM_USER` |  |
| `IAM_ACCESS_KEY` |  |
| `LAMBDA_FUNCTION` |  |
| `EKS_CLUSTER` |  |
| `ECS_CLUSTER` |  |
| `KUBERNETES_WORKLOAD` |  |
| `RDS_INSTANCE` |  |
| `RDS_DB_USER` |  |
| `EC2_SECURITY_GROUP` |  |

### InvestigationSortCriteria

- Kind: structure
- Contains information about the criteria used for sorting investigations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeName` | [InvestigationSortField](shapes-2.md#investigationsortfield) | no |  | The attribute by which to sort investigations. |
| `OrderBy` | [OrderBy](shapes-2.md#orderby) | no |  | The order in which the sorted results are to be displayed. |

### InvestigationSortField

- Kind: enum

| Value | Description |
|---|---|
| `START_TIME` |  |
| `END_TIME` |  |
| `STATUS` |  |
| `RISK_LEVEL` |  |
| `CONFIDENCE` |  |

### InvestigationStatus

- Kind: enum

| Value | Description |
|---|---|
| `RUNNING` |  |
| `COMPLETED` |  |
| `FAILED` |  |

### InvestigationType

- Kind: enum

| Value | Description |
|---|---|
| `FINDING` |  |
| `ACCOUNT` |  |
| `ORGANIZATION` |  |

### Invitation

- Kind: structure
- Contains information about the invitation to become a member account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | length 12..12 | The ID of the account that the invitation was sent from. |
| `InvitationId` | string | no |  | The ID of the invitation. This value is used to validate the inviter account to the member account. |
| `RelationshipStatus` | string | no |  | The status of the relationship between the inviter and invitee accounts. |
| `InvitedAt` | string | no |  | The timestamp when the invitation was sent. |

### IpSetFormat

- Kind: enum

| Value | Description |
|---|---|
| `TXT` |  |
| `STIX` |  |
| `OTX_CSV` |  |
| `ALIEN_VAULT` |  |
| `PROOF_POINT` |  |
| `FIRE_EYE` |  |

### IpSetStatus

- Kind: enum

| Value | Description |
|---|---|
| `INACTIVE` |  |
| `ACTIVATING` |  |
| `ACTIVE` |  |
| `DEACTIVATING` |  |
| `ERROR` |  |
| `DELETE_PENDING` |  |
| `DELETED` |  |

### ItemDetails

- Kind: structure
- Contains detailed information about where a threat was detected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | no | length 1..200 | Amazon Resource Name (ARN) of the resource where the threat was detected. |
| `ItemPath` | string | no | length 1..200 | The path where the threat was detected. |
| `Hash` | string | no |  | The hash value of the infected item. |
| `AdditionalInfo` | [AdditionalInfo](shapes-1.md#additionalinfo) | no |  | Additional information about the detected threat item. |

### ItemPath

- Kind: structure
- Information about the nested item path and hash of the protected resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NestedItemPath` | string | no |  | The nested item path where the infected file was found. |
| `Hash` | string | no |  | The hash value of the infected resource. |

### KeyObservations

- Kind: structure
- Contains the key observations of an investigation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Title` | string | no |  | A short title for the key observations. |
| `Narrative` | string | no |  | A narrative explanation of the key observations. |
| `Observations` | list<string> | no | length ..25 | The individual key observations. |

### KubernetesActivity

- Kind: structure
- Contains details about Kubernetes activity. A record contains either `ApiCall` and `Enrichment`, or `Anomaly` and `Workload`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ApiCall` | [KubernetesApiCall](shapes-2.md#kubernetesapicall) | no |  | Details about a Kubernetes API call. |
| `Anomaly` | [KubernetesAnomaly](shapes-2.md#kubernetesanomaly) | no |  | Details about anomalous Kubernetes behavior. |
| `Workload` | [InvestigationKubernetesWorkload](shapes-2.md#investigationkubernetesworkload) | no |  | The Kubernetes workload that is associated with the anomaly. |
| `Enrichment` | [Enrichment](shapes-1.md#enrichment) | no |  | Additional context about the API call, such as geolocation information. |

### KubernetesAnomaly

- Kind: structure
- Contains details about anomalous Kubernetes behavior.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UnusualBehavior` | string | no | length 0..4096 | A description of the unusual behavior. |
| `BaselineContext` | string | no | length 0..4096 | A description of the normal behavior that the activity was compared against. |
| `AnomalyScore` | string | no |  | The anomaly score of the behavior. |
| `TrainingPeriod` | string | no |  | The period over which the normal behavior was established. |

### KubernetesApiCall

- Kind: structure
- Contains details about a Kubernetes API call.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterName` | string | no |  | The name of the cluster. |
| `Username` | string | no |  | The Kubernetes user name of the caller. |
| `UserGroups` | string | no |  | The Kubernetes groups of the caller. |
| `UserId` | string | no |  | The ID of the caller. |
| `Verb` | string | no |  | The Kubernetes API verb, such as `get` or `create`. |
| `ResourceType` | string | no |  | The type of the Kubernetes resource. |
| `ResourceName` | string | no |  | The name of the Kubernetes resource. |
| `Namespace` | string | no |  | The Kubernetes namespace of the resource. |
| `RequestUri` | string | no |  | The URI of the request. |
| `StatusCode` | integer | no |  | The status code of the API call. |
| `SourceIps` | string | no |  | The source IP addresses of the API call. |
| `UserAgent` | string | no |  | The user agent of the caller. |
| `EventCount` | long | no | range 0.. | The number of matching API calls. |

### KubernetesAuditLogsConfiguration

- Kind: structure
- Describes whether Kubernetes audit logs are enabled as a data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enable` | boolean | yes |  | The status of Kubernetes audit logs as a data source. |

### KubernetesAuditLogsConfigurationResult

- Kind: structure
- Describes whether Kubernetes audit logs are enabled as a data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [DataSourceStatus](shapes-1.md#datasourcestatus) | yes | length 1..300 | A value that describes whether Kubernetes audit logs are enabled as a data source. |

### KubernetesConfiguration

- Kind: structure
- Describes whether any Kubernetes data sources are enabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuditLogs` | [KubernetesAuditLogsConfiguration](shapes-2.md#kubernetesauditlogsconfiguration) | yes |  | The status of Kubernetes audit logs as a data source. |

### KubernetesConfigurationResult

- Kind: structure
- Describes whether any Kubernetes logs will be enabled as a data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuditLogs` | [KubernetesAuditLogsConfigurationResult](shapes-2.md#kubernetesauditlogsconfigurationresult) | yes |  | Describes whether Kubernetes audit logs are enabled as a data source. |

### KubernetesDataSourceFreeTrial

- Kind: structure
- Provides details about the Kubernetes resources when it is enabled as a data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuditLogs` | [DataSourceFreeTrial](shapes-1.md#datasourcefreetrial) | no |  | Describes whether Kubernetes audit logs are enabled as a data source. |

### KubernetesPermissionCheckedDetails

- Kind: structure
- Information about the Kubernetes API for which you check if you have permission to call.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Verb` | string | no |  | The verb component of the Kubernetes API call. For example, when you check whether or not you have the permission to call the `CreatePod` API, the verb component will be `Create`. |
| `Resource` | string | no |  | The Kubernetes resource with which your Kubernetes API call will interact. |
| `Namespace` | string | no |  | The namespace where the Kubernetes API action will take place. |
| `Allowed` | boolean | no |  | Information whether the user has the permission to call the Kubernetes API. |

### KubernetesPolicyViolation

- Kind: structure
- Contains an assessment of a Kubernetes policy violation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ViolationType` | string | no |  | The type of the violation. |
| `AffectedResource` | string | no |  | The Kubernetes resource that the violation affects. |
| `Subject` | string | no |  | The Kubernetes subject, such as a user, a group, or a service account, that the violation involves. |
| `GrantedAccess` | string | no |  | The access that the violation grants. |
| `ExposureVector` | string | no | length 0..4096 | How the misconfiguration exposes the resource. |
| `MisconfigurationImpact` | string | no | length 0..4096 | The potential impact of the misconfiguration. |

### KubernetesResourcesTypes

- Kind: enum

| Value | Description |
|---|---|
| `PODS` |  |
| `JOBS` |  |
| `CRONJOBS` |  |
| `DEPLOYMENTS` |  |
| `DAEMONSETS` |  |
| `STATEFULSETS` |  |
| `REPLICASETS` |  |
| `REPLICATIONCONTROLLERS` |  |

### KubernetesRoleBindingDetails

- Kind: structure
- Contains information about the role binding that grants the permission defined in a Kubernetes role.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Kind` | string | no |  | The kind of the role. For role binding, this value will be `RoleBinding`. |
| `Name` | string | no |  | The name of the `RoleBinding`. |
| `Uid` | string | no |  | The unique identifier of the role binding. |
| `RoleRefName` | string | no |  | The name of the role being referenced. This must match the name of the `Role` or `ClusterRole` that you want to bind to. |
| `RoleRefKind` | string | no |  | The type of the role being referenced. This could be either `Role` or `ClusterRole`. |

### KubernetesRoleDetails

- Kind: structure
- Information about the Kubernetes role name and role type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Kind` | string | no |  | The kind of role. For this API, the value of `kind` will be `Role`. |
| `Name` | string | no |  | The name of the Kubernetes role. |
| `Uid` | string | no |  | The unique identifier of the Kubernetes role name. |

### KubernetesUserDetails

- Kind: structure
- Details about the Kubernetes user involved in a Kubernetes finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Username` | string | no |  | The username of the user who called the Kubernetes API. |
| `Uid` | string | no |  | The user ID of the user who called the Kubernetes API. |
| `Groups` | list<string> | no |  | The groups that include the user who called the Kubernetes API. |
| `SessionName` | list<string> | no |  | Entity that assumes the IAM role when Kubernetes RBAC permissions are assigned to that role. |
| `ImpersonatedUser` | [ImpersonatedUser](shapes-2.md#impersonateduser) | no |  | Information about the impersonated user. |

### KubernetesWorkload

- Kind: structure
- Contains information about Kubernetes workloads involved in a GuardDuty finding, including pods, deployments, and other Kubernetes resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContainerUids` | list<string> | no |  | A list of unique identifiers for the containers that are part of the Kubernetes workload. |
| `Namespace` | string | no |  | The Kubernetes namespace in which the workload is running, providing logical isolation within the cluster. |
| `KubernetesResourcesTypes` | [KubernetesResourcesTypes](shapes-2.md#kubernetesresourcestypes) | no |  | The types of Kubernetes resources involved in the workload. |

### LambdaFunction

- Kind: structure
- Contains details about an Lambda function.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FunctionName` | string | no |  | The name of the function. |
| `FunctionArn` | string | no |  | The Amazon Resource Name (ARN) of the function. |
| `FunctionVersion` | string | no |  | The version of the function. |
| `Role` | string | no |  | The execution role of the function. |
| `Description` | string | no |  | The description of the function. |
| `RevisionId` | string | no |  | The revision ID of the function version. |
| `UpdatedAt` | timestamp | no |  | The timestamp at which the function was last updated. |
| `VpcConfigurationSummary` | string | no |  | A summary of the VPC configuration of the function, as a single string. |

### LineageObject

- Kind: structure
- Information about the runtime process details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | timestamp | no |  | The time when the process started. This is in UTC format. |
| `NamespacePid` | integer | no |  | The process ID of the child process. |
| `UserId` | integer | no |  | The user ID of the user that executed the process. |
| `Name` | string | no |  | The name of the process. |
| `Pid` | integer | no |  | The ID of the process. |
| `Uuid` | string | no |  | The unique ID assigned to the process by GuardDuty. |
| `ExecutablePath` | string | no |  | The absolute path of the process executable file. |
| `Euid` | integer | no |  | The effective user ID that was used to execute the process. |
| `ParentUuid` | string | no |  | The unique ID of the parent process. This ID is assigned to the parent process by GuardDuty. |

### ListMalwareScansCriterionKey

- Kind: enum

| Value | Description |
|---|---|
| `RESOURCE_ARN` |  |
| `SCAN_ID` |  |
| `ACCOUNT_ID` |  |
| `GUARDDUTY_FINDING_ID` |  |
| `RESOURCE_TYPE` |  |
| `SCAN_START_TIME` |  |
| `SCAN_STATUS` |  |
| `SCAN_TYPE` |  |

### ListMalwareScansFilterCriteria

- Kind: structure
- Represents the criteria used to filter the malware scan entries.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ListMalwareScansFilterCriterion` | list<[ListMalwareScansFilterCriterion](shapes-2.md#listmalwarescansfiltercriterion)> | no | length 0..1 | Represents a condition that when matched will be added to the response of the operation. |

### ListMalwareScansFilterCriterion

- Kind: structure
- Represents a condition that when matched will be added to the response of the operation. Irrespective of using any filter criteria, an administrator account can view the scan entries for all of its member accounts. However, each member account can view the scan entries only for their own account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ListMalwareScansCriterionKey` | [ListMalwareScansCriterionKey](shapes-2.md#listmalwarescanscriterionkey) | no |  | An enum value representing possible scan properties to match with given scan entries. |
| `FilterCondition` | [FilterCondition](shapes-1.md#filtercondition) | no |  | Contains information about the condition. |

### LocalIpDetails

- Kind: structure
- Contains information about the local IP address of the connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IpAddressV4` | string | no | sensitive | The IPv4 local address of the connection. |
| `IpAddressV6` | string | no | sensitive | The IPv6 local address of the connection. |

### LocalPortDetails

- Kind: structure
- Contains information about the port for the local connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Port` | integer | no |  | The port number of the local connection. |
| `PortName` | string | no |  | The port name of the local connection. |

### LoginAttribute

- Kind: structure
- Information about the login attempts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `User` | string | no |  | Indicates the user name which attempted to log in. |
| `Application` | string | no |  | Indicates the application name used to attempt log in. |
| `FailedLoginAttempts` | integer | no |  | Represents the sum of failed (unsuccessful) login attempts made to establish a connection to the database instance. |
| `SuccessfulLoginAttempts` | integer | no |  | Represents the sum of successful connections (a correct combination of login attributes) made to the database instance by the actor. |

### MalwareProtectionDataSourceFreeTrial

- Kind: structure
- Provides details about Malware Protection when it is enabled as a data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScanEc2InstanceWithFindings` | [DataSourceFreeTrial](shapes-1.md#datasourcefreetrial) | no |  | Describes whether Malware Protection for EC2 instances with findings is enabled as a data source. |

### MalwareProtectionPlanActions

- Kind: structure
- Information about whether the tags will be added to the S3 object after scanning.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Tagging` | [MalwareProtectionPlanTaggingAction](shapes-2.md#malwareprotectionplantaggingaction) | no |  | Indicates whether the scanned S3 object will have tags about the scan result. |

### MalwareProtectionPlanStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `WARNING` |  |
| `ERROR` |  |

### MalwareProtectionPlanStatusReason

- Kind: structure
- Information about the issue code and message associated to the status of your Malware Protection plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  | Issue code. |
| `Message` | string | no |  | Issue message that specifies the reason. For information about potential troubleshooting steps, see [Troubleshooting Malware Protection for S3 status issues](https://docs.aws.amazon.com/guardduty/latest/ug/troubleshoot-s3-malware-protection-status-errors.html) in the Amazon GuardDuty User Guide. |

### MalwareProtectionPlanSummary

- Kind: structure
- Information about the Malware Protection plan resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MalwareProtectionPlanId` | string | no |  | A unique identifier associated with Malware Protection plan. |

### MalwareProtectionPlanTaggingAction

- Kind: structure
- Information about adding tags to the scanned S3 object after the scan result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [MalwareProtectionPlanTaggingActionStatus](shapes-2.md#malwareprotectionplantaggingactionstatus) | no |  | Indicates whether or not the tags will added. |

### MalwareProtectionPlanTaggingActionStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### MalwareProtectionResourceType

- Kind: enum

| Value | Description |
|---|---|
| `EBS_RECOVERY_POINT` |  |
| `EBS_SNAPSHOT` |  |
| `EBS_VOLUME` |  |
| `EC2_AMI` |  |
| `EC2_INSTANCE` |  |
| `EC2_RECOVERY_POINT` |  |
| `S3_RECOVERY_POINT` |  |
| `S3_BUCKET` |  |
| `S3_POINT_IN_TIME_RECOVERY` |  |

### MalwareProtectionScanStatus

- Kind: enum

| Value | Description |
|---|---|
| `RUNNING` |  |
| `COMPLETED` |  |
| `COMPLETED_WITH_ISSUES` |  |
| `FAILED` |  |
| `SKIPPED` |  |

### MalwareProtectionScanType

- Kind: enum

| Value | Description |
|---|---|
| `BACKUP_INITIATED` |  |
| `ON_DEMAND` |  |
| `GUARDDUTY_INITIATED` |  |

### MalwareThreat

- Kind: structure
- Contains information about a threat that a malware scan detected.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the threat. |
| `Severity` | string | no |  | The severity of the threat. |
| `InfectedFileCount` | long | no | range 0.. | The number of files that the threat infected. |
| `SampleFiles` | string | no |  | Examples of files that the threat infected. |

### ManagedBy

- Kind: enum

| Value | Description |
|---|---|
| `GUARDDUTY_POLICY` |  |

### ManagementType

- Kind: enum

| Value | Description |
|---|---|
| `AUTO_MANAGED` |  |
| `MANUAL` |  |
| `DISABLED` |  |

### Master

- Kind: structure
- Contains information about the administrator account and invitation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | length 12..12 | The ID of the account used as the administrator account. |
| `InvitationId` | string | no |  | The value used to validate the administrator account to the member account. |
| `RelationshipStatus` | string | no |  | The status of the relationship between the administrator and member accounts. |
| `InvitedAt` | string | no |  | The timestamp when the invitation was sent. |

### Member

- Kind: structure
- Contains information about the member account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 12..12 | The ID of the member account. |
| `DetectorId` | string | no | length 1..300 | The detector ID of the member account. |
| `MasterId` | string | yes |  | The administrator account ID. |
| `Email` | string | yes | length 1..64; sensitive | The email address of the member account. |
| `RelationshipStatus` | string | yes |  | The status of the relationship between the member and the administrator. |
| `InvitedAt` | string | no |  | The timestamp when the invitation was sent. |
| `UpdatedAt` | string | yes |  | The last-updated timestamp of the member. |
| `AdministratorId` | string | no |  | The administrator account ID. |

### MemberAdditionalConfiguration

- Kind: structure
- Information about the additional configuration for the member account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [OrgFeatureAdditionalConfiguration](shapes-2.md#orgfeatureadditionalconfiguration) | no |  | Name of the additional configuration. |
| `Status` | [FeatureStatus](shapes-1.md#featurestatus) | no |  | Status of the additional configuration. |

### MemberAdditionalConfigurationResult

- Kind: structure
- Information about the additional configuration for the member account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [OrgFeatureAdditionalConfiguration](shapes-2.md#orgfeatureadditionalconfiguration) | no |  | Indicates the name of the additional configuration that is set for the member account. |
| `Status` | [FeatureStatus](shapes-1.md#featurestatus) | no |  | Indicates the status of the additional configuration that is set for the member account. |
| `UpdatedAt` | timestamp | no |  | The timestamp at which the additional configuration was set for the member account. This is in UTC format. |
| `ManagedBy` | [ManagedBy](shapes-2.md#managedby) | no |  | Indicates what manages the additional configuration. A value of `GUARDDUTY_POLICY` means a GuardDuty policy manages the additional configuration. |

### MemberFeaturesConfiguration

- Kind: structure
- Contains information about the features for the member account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [OrgFeature](shapes-2.md#orgfeature) | no |  | The name of the feature. |
| `Status` | [FeatureStatus](shapes-1.md#featurestatus) | no |  | The status of the feature. |
| `AdditionalConfiguration` | list<[MemberAdditionalConfiguration](shapes-2.md#memberadditionalconfiguration)> | no |  | Additional configuration of the feature for the member account. |

### MemberFeaturesConfigurationResult

- Kind: structure
- Contains information about the features for the member account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [OrgFeature](shapes-2.md#orgfeature) | no |  | Indicates the name of the feature that is enabled for the detector. |
| `Status` | [FeatureStatus](shapes-1.md#featurestatus) | no |  | Indicates the status of the feature that is enabled for the detector. |
| `UpdatedAt` | timestamp | no |  | The timestamp at which the feature object was updated. |
| `AdditionalConfiguration` | list<[MemberAdditionalConfigurationResult](shapes-2.md#memberadditionalconfigurationresult)> | no |  | Indicates the additional configuration of the feature that is configured for the member account. |
| `ManagedBy` | [ManagedBy](shapes-2.md#managedby) | no |  | Indicates what manages the feature. A value of `GUARDDUTY_POLICY` means a GuardDuty policy manages the feature. |

### MetadataRecord

- Kind: structure
- Contains operational details about an investigation, such as how long it took.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TotalTimeMilliseconds` | long | no | range 0.. | The total time that the investigation took, in milliseconds. |

### MfaStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### ModelDetail

- Kind: structure
- Contains information about the AI model involved in a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelId` | string | no | length 1..2048 | The identifier of the AI model. |

### NetworkActivity

- Kind: structure
- Contains details about network activity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Protocol` | string | no |  | The network protocol of the activity. |
| `Direction` | string | no |  | The direction of the network connection, such as inbound or outbound. |
| `Method` | string | no |  | The method that the network activity used. |
| `Blocked` | string | no |  | Indicates whether the network connection was blocked. |
| `Platform` | string | no |  | The platform on which the network activity was observed. |
| `Ports` | [NetworkPorts](shapes-2.md#networkports) | no |  | The ports that the network activity involved. |
| `Traffic` | [NetworkTraffic](shapes-2.md#networktraffic) | no |  | The amount of data that the network activity transferred. |
| `Anomaly` | [NetworkAnomaly](shapes-2.md#networkanomaly) | no |  | Details about how the network activity deviates from normal behavior. |
| `Dns` | [DnsContext](shapes-1.md#dnscontext) | no |  | DNS details about the network activity. |
| `Counts` | [NetworkCounts](shapes-2.md#networkcounts) | no |  | Counts that describe the network activity, such as the number of requests or connection attempts. |
| `Enrichment` | [Enrichment](shapes-1.md#enrichment) | no |  | Additional context about the network activity, such as geolocation and threat intelligence information. |

### NetworkAnomaly

- Kind: structure
- Contains information about how network activity deviates from normal behavior.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BaselineBytes` | string | no |  | The amount of data that is typical for the normal behavior. |
| `Deviation` | string | no |  | How much the activity deviates from normal behavior. |
| `ProfileAgeDays` | integer | no |  | The number of days of activity that the normal behavior is based on. |
| `RemoteService` | string | no |  | The remote service that the activity involved. |
| `RemoteRegion` | string | no |  | The Region of the remote endpoint. |
| `Duration` | string | no |  | The duration of the activity. |
| `ResetRatio` | string | no |  | The ratio of connection attempts that were reset. |
| `TargetHostCount` | long | no | range 0.. | The number of target hosts. |

### NetworkConnection

- Kind: structure
- Contains information about the network connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Direction` | [NetworkDirection](shapes-2.md#networkdirection) | yes |  | The direction in which the network traffic is flowing. |

### NetworkCounts

- Kind: structure
- Contains counts that describe network activity, such as the number of requests or connection attempts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RequestCount` | long | no | range 0.. | The number of requests. |
| `TotalAttempts` | long | no | range 0.. | The total number of connection attempts. |
| `SuspiciousAttempts` | long | no | range 0.. | The number of connection attempts that were suspicious. |
| `ResetAttempts` | long | no | range 0.. | The number of connection attempts that were reset. |

### NetworkDirection

- Kind: enum

| Value | Description |
|---|---|
| `INBOUND` |  |
| `OUTBOUND` |  |

### NetworkEndpoint

- Kind: structure
- Contains information about network endpoints that were observed in the attack sequence.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | The ID of the network endpoint. |
| `Ip` | string | no |  | The IP address associated with the network endpoint. |
| `Domain` | string | no |  | The domain information for the network endpoint. |
| `Port` | integer | no |  | The port number associated with the network endpoint. |
| `Location` | [NetworkGeoLocation](shapes-2.md#networkgeolocation) | no |  | Information about the location of the network endpoint. |
| `AutonomousSystem` | [AutonomousSystem](shapes-1.md#autonomoussystem) | no |  | The Autonomous System (AS) of the network endpoint. |
| `Connection` | [NetworkConnection](shapes-2.md#networkconnection) | no |  | Information about the network connection. |

### NetworkGeoLocation

- Kind: structure
- Contains information about network endpoint location.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `City` | string | yes |  | The name of the city. |
| `Country` | string | yes |  | The name of the country. |
| `Latitude` | double | yes |  | The latitude information of the endpoint location. |
| `Longitude` | double | yes |  | The longitude information of the endpoint location. |

### NetworkPorts

- Kind: structure
- Contains information about the ports that network activity involved. A port value can be a single port, a range such as `51000-51010`, or a comma-separated list such as `443,8080`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetPort` | string | no |  | The port on the target of the activity. |
| `RemotePort` | string | no |  | The port on the remote host. |
| `ResolverPort` | string | no |  | The port of the DNS resolver. |
| `Ports` | string | no |  | The ports that the activity involved. |
| `PortsUsed` | string | no |  | The ports that the activity used. |
| `PortCount` | long | no | range 0.. | The number of ports that the activity involved. |

### NetworkTraffic

- Kind: structure
- Contains the amount of data that network activity transferred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BytesSent` | long | no | range 0.. | The number of bytes sent. |
| `BytesReceived` | long | no | range 0.. | The number of bytes received. |

### ObservationType

- Kind: enum

| Value | Description |
|---|---|
| `FINDING_DETAIL` |  |
| `RESOURCE` |  |
| `NETWORK_ACTIVITY` |  |
| `RDS_LOGIN_ACTIVITY` |  |
| `S3_ACTIVITY` |  |
| `KUBERNETES_ACTIVITY` |  |
| `MALWARE_SCAN` |  |
| `RELATED_FINDINGS` |  |
| `DETECTION_COVERAGE` |  |
| `ACCOUNT_OVERVIEW` |  |
| `RECOMMENDATION` |  |
| `RUNTIME_SIGNALS` |  |
| `DISTRIBUTION` |  |
| `REPRESENTATIVE_RESOURCE` |  |

### Observations

- Kind: structure
- Contains information about the observed behavior.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Text` | list<string> | no |  | The text that was unusual. |
| `Number` | list<long> | no |  | The numeric values that were unusual. |

### OrderBy

- Kind: enum

| Value | Description |
|---|---|
| `ASC` |  |
| `DESC` |  |

### OrgFeature

- Kind: enum

| Value | Description |
|---|---|
| `S3_DATA_EVENTS` |  |
| `EKS_AUDIT_LOGS` |  |
| `EBS_MALWARE_PROTECTION` |  |
| `RDS_LOGIN_EVENTS` |  |
| `LAMBDA_NETWORK_LOGS` |  |
| `EKS_RUNTIME_MONITORING` |  |
| `RUNTIME_MONITORING` |  |
| `AI_PROTECTION` |  |

### OrgFeatureAdditionalConfiguration

- Kind: enum

| Value | Description |
|---|---|
| `EKS_ADDON_MANAGEMENT` |  |
| `ECS_FARGATE_AGENT_MANAGEMENT` |  |
| `EC2_AGENT_MANAGEMENT` |  |
| `RDS_DATA_RISK` | RDS Data Activity Monitoring, which monitors data activity on supported Amazon RDS database engines to detect potentially unauthorized access to your data. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/guardduty/service/2017-11-28/guardduty-2017-11-28.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: members of the data type `AccountFreeTrialInfo`: `DataSources` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This parameter is deprecated, use Features instead").
- Deprecated: members of the data type `BedrockGuardrailDetails`: `GuardrailArn` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use guardrails list instead", since "2026-07-13"); `GuardrailVersion` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use guardrails list instead", since "2026-07-13").
- Mentions deprecation: members of the data type `CoverageSortCriteria`: the model description of `AttributeName` says "Replace the enum value CLUSTER_NAME with EKS_CLUSTER_NAME. CLUSTER_NAME has been deprecated." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).

## Related

- [README](README.md)
