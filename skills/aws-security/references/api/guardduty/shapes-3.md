---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/guardduty/service/2017-11-28/guardduty-2017-11-28.json
---

# Amazon GuardDuty data types (guardduty) (part 3/5)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `guardduty`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/guardduty/service/2017-11-28/guardduty-2017-11-28.json#L24145-L24155 (shape `RuleLanguage`, lines 24145-24155 of the model file, verbatim):

```json
    "com.amazonaws.guardduty#RuleLanguage": {
      "type": "enum",
      "members": {
        "SQL": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "SQL"
          }
        }
      }
    },
```

## Options / Props

### AccountOverview

- Kind: structure
- Contains overview information about an account, including its findings and, for an organization, its member accounts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no |  | The Amazon Web Services account ID. |
| `AccountStatus` | string | no |  | The status of the account. |
| `DetectorId` | string | no | length 1..300 | The ID of the detector of the account. |
| `Region` | string | no |  | The Amazon Web Services Region of the detector. |
| `DelegatedAdminAccountId` | string | no |  | The account ID of the GuardDuty delegated administrator account. |
| `TotalMemberAccounts` | long | no | range 0.. | The total number of member accounts. |
| `TotalFindings` | long | no | range 0.. | The total number of findings. |
| `AffectedAccountCount` | long | no | range 0.. | The number of accounts that have findings. |
| `AccountRankings` | list<[MemberAccountRanking](shapes-3.md#memberaccountranking)> | no | length 0..10 | A ranking of member accounts. |

### Action

- Kind: structure
- Contains information about actions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActionType` | string | no |  | The GuardDuty finding activity type. |
| `AwsApiCallAction` | [AwsApiCallAction](shapes-3.md#awsapicallaction) | no |  | Information about the AWS_API_CALL action described in this finding. |
| `DnsRequestAction` | [DnsRequestAction](shapes-1.md#dnsrequestaction) | no |  | Information about the DNS_REQUEST action described in this finding. |
| `NetworkConnectionAction` | [NetworkConnectionAction](shapes-3.md#networkconnectionaction) | no |  | Information about the NETWORK_CONNECTION action described in this finding. |
| `PortProbeAction` | [PortProbeAction](shapes-3.md#portprobeaction) | no |  | Information about the PORT_PROBE action described in this finding. |
| `KubernetesApiCallAction` | [KubernetesApiCallAction](shapes-3.md#kubernetesapicallaction) | no |  | Information about the Kubernetes API call action described in this finding. |
| `KubernetesPermissionCheckedDetails` | [KubernetesPermissionCheckedDetails](shapes-2.md#kubernetespermissioncheckeddetails) | no |  | Information whether the user has the permission to use a specific Kubernetes API. |
| `KubernetesRoleBindingDetails` | [KubernetesRoleBindingDetails](shapes-2.md#kubernetesrolebindingdetails) | no |  | Information about the role binding that grants the permission defined in a Kubernetes role. |
| `KubernetesRoleDetails` | [KubernetesRoleDetails](shapes-2.md#kubernetesroledetails) | no |  | Information about the Kubernetes role name and role type. |
| `RdsLoginAttemptAction` | [RdsLoginAttemptAction](shapes-3.md#rdsloginattemptaction) | no |  | Information about `RDS_LOGIN_ATTEMPT` action described in this finding. |

### Anomaly

- Kind: structure
- Contains information about the anomalies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Profiles` | map<string, map<string, list<[AnomalyObject](shapes-3.md#anomalyobject)>>> | no |  | Information about the types of profiles. |
| `Unusual` | [AnomalyUnusual](shapes-3.md#anomalyunusual) | no |  | Information about the behavior of the anomalies. |

### AnomalyObject

- Kind: structure
- Contains information about the unusual anomalies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProfileType` | [ProfileType](shapes-3.md#profiletype) | no |  | The type of behavior of the profile. |
| `ProfileSubtype` | [ProfileSubtype](shapes-3.md#profilesubtype) | no |  | The frequency of the anomaly. |
| `Observations` | [Observations](shapes-2.md#observations) | no |  | The recorded value. |

### AnomalyUnusual

- Kind: structure
- Contains information about the behavior of the anomaly that is new to GuardDuty.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Behavior` | map<string, map<string, [AnomalyObject](shapes-3.md#anomalyobject)>> | no |  | The behavior of the anomalous activity that caused GuardDuty to generate the finding. |

### AwsApiCallAction

- Kind: structure
- Contains information about the API action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Api` | string | no |  | The Amazon Web Services API name. |
| `CallerType` | string | no |  | The Amazon Web Services API caller type. |
| `DomainDetails` | [DomainDetails](shapes-1.md#domaindetails) | no |  | The domain information for the Amazon Web Services API call. |
| `ErrorCode` | string | no |  | The error code of the failed Amazon Web Services API action. |
| `UserAgent` | string | no |  | The agent through which the API request was made. |
| `RemoteIpDetails` | [RemoteIpDetails](shapes-3.md#remoteipdetails) | no |  | The remote IP information of the connection that initiated the Amazon Web Services API call. |
| `ServiceName` | string | no |  | The Amazon Web Services service name whose API was invoked. |
| `RemoteAccountDetails` | [RemoteAccountDetails](shapes-3.md#remoteaccountdetails) | no |  | The details of the Amazon Web Services account that made the API call. This field appears if the call was made from outside your account. |
| `AffectedResources` | map<string, string> | no |  | The details of the Amazon Web Services account that made the API call. This field identifies the resources that were affected by this API call. |

### CoverageResource

- Kind: structure
- Information about the resource of the GuardDuty account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | no |  | The unique ID of the resource. |
| `DetectorId` | string | no | length 1..300 | The unique ID of the GuardDuty detector associated with the resource. |
| `AccountId` | string | no | length 12..12 | The unique ID of the Amazon Web Services account. |
| `ResourceDetails` | [CoverageResourceDetails](shapes-3.md#coverageresourcedetails) | no |  | Information about the resource for which the coverage statistics are retrieved. |
| `CoverageStatus` | [CoverageStatus](shapes-1.md#coveragestatus) | no |  | Represents the status of the EKS cluster coverage. |
| `Issue` | string | no |  | Represents the reason why a coverage status was `UNHEALTHY` for the EKS cluster. |
| `UpdatedAt` | timestamp | no |  | The timestamp at which the coverage details for the resource were last updated. This is in UTC format. |

### CoverageResourceDetails

- Kind: structure
- Information about the resource for each individual EKS cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EksClusterDetails` | [CoverageEksClusterDetails](shapes-2.md#coverageeksclusterdetails) | no |  | EKS cluster details involved in the coverage statistics. |
| `EcsClusterDetails` | [CoverageEcsClusterDetails](shapes-2.md#coverageecsclusterdetails) | no |  | Information about the Amazon ECS cluster that is assessed for runtime coverage. |
| `Ec2InstanceDetails` | [CoverageEc2InstanceDetails](shapes-2.md#coverageec2instancedetails) | no |  | Information about the Amazon EC2 instance assessed for runtime coverage. |
| `ResourceType` | [ResourceType](shapes-3.md#resourcetype) | no |  | The type of Amazon Web Services resource. |

### CoverageStatistics

- Kind: structure
- Information about the coverage statistics for a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CountByResourceType` | map<[ResourceType](shapes-3.md#resourcetype), long> | no |  | Represents coverage statistics for EKS clusters aggregated by resource type. |
| `CountByCoverageStatus` | map<[CoverageStatus](shapes-1.md#coveragestatus), long> | no |  | Represents coverage statistics for EKS clusters aggregated by coverage status. |

### DataSourceConfigurations

- Kind: structure
- Contains information about which data sources are enabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Logs` | [S3LogsConfiguration](shapes-3.md#s3logsconfiguration) | no |  | Describes whether S3 data event logs are enabled as a data source. |
| `Kubernetes` | [KubernetesConfiguration](shapes-2.md#kubernetesconfiguration) | no |  | Describes whether any Kubernetes logs are enabled as data sources. |
| `MalwareProtection` | [MalwareProtectionConfiguration](shapes-3.md#malwareprotectionconfiguration) | no |  | Describes whether Malware Protection is enabled as a data source. |

### DataSourceConfigurationsResult

- Kind: structure
- Contains information on the status of data sources for the detector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudTrail` | [CloudTrailConfigurationResult](shapes-1.md#cloudtrailconfigurationresult) | yes |  | An object that contains information on the status of CloudTrail as a data source. |
| `DNSLogs` | [DNSLogsConfigurationResult](shapes-1.md#dnslogsconfigurationresult) | yes |  | An object that contains information on the status of DNS logs as a data source. |
| `FlowLogs` | [FlowLogsConfigurationResult](shapes-2.md#flowlogsconfigurationresult) | yes |  | An object that contains information on the status of VPC flow logs as a data source. |
| `S3Logs` | [S3LogsConfigurationResult](shapes-3.md#s3logsconfigurationresult) | yes |  | An object that contains information on the status of S3 Data event logs as a data source. |
| `Kubernetes` | [KubernetesConfigurationResult](shapes-2.md#kubernetesconfigurationresult) | no |  | An object that contains information on the status of all Kubernetes data sources. |
| `MalwareProtection` | [MalwareProtectionConfigurationResult](shapes-3.md#malwareprotectionconfigurationresult) | no |  | Describes the configuration of Malware Protection data sources. |

### Destination

- Kind: structure
- Contains information about the publishing destination, including the ID, type, and status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationId` | string | yes |  | The unique ID of the publishing destination. |
| `DestinationType` | [DestinationType](shapes-1.md#destinationtype) | yes | length 1..300 | The type of resource used for the publishing destination. Currently, only Amazon S3 buckets are supported. |
| `Status` | [PublishingStatus](shapes-3.md#publishingstatus) | yes | length 1..300 | The status of the publishing destination. |

### DetectionCoverage

- Kind: structure
- Contains information about your detection coverage, such as the status of protection plans and foundational data sources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProtectionPlans` | list<[ProtectionPlan](shapes-3.md#protectionplan)> | no | length 0..20 | The protection plans and their status. |
| `FoundationalDataSources` | list<[InvestigationDetectorFeature](shapes-2.md#investigationdetectorfeature)> | no | length 0..20 | The foundational data sources, such as `CLOUD_TRAIL`, `DNS_LOGS`, and `FLOW_LOGS`. |
| `CoverageGaps` | string | no | length 0..4096 | A description of the gaps in detection coverage. A record doesn't include both `CoverageGaps` and `KeyObservation`. |
| `KeyObservation` | string | no | length 0..4096 | A key observation about detection coverage. |

### Ec2Instance

- Kind: structure
- Details about the potentially impacted Amazon EC2 instance resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZone` | string | no |  | The availability zone of the Amazon EC2 instance. For more information, see [Availability zones](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-regions-availability-zones.html#concepts-availability-zones) in the Amazon EC2 User Guide. |
| `ImageDescription` | string | no |  | The image description of the Amazon EC2 instance. |
| `InstanceState` | string | no |  | The state of the Amazon EC2 instance. For more information, see [Amazon EC2 instance state changes](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-lifecycle.html) in the Amazon EC2 User Guide. |
| `IamInstanceProfile` | [IamInstanceProfile](shapes-2.md#iaminstanceprofile) | no |  |  |
| `InstanceType` | string | no |  | Type of the Amazon EC2 instance. |
| `OutpostArn` | string | no |  | The Amazon Resource Name (ARN) of the Amazon Web Services Outpost. This shows applicable Amazon Web Services Outposts instances. |
| `Platform` | string | no |  | The platform of the Amazon EC2 instance. |
| `ProductCodes` | list<[ProductCode](shapes-3.md#productcode)> | no |  | The product code of the Amazon EC2 instance. |
| `Ec2NetworkInterfaceUids` | list<string> | no |  | The ID of the network interface. |

### InvestigationMalwareScan

- Kind: structure
- Contains details about a malware scan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScanId` | string | no |  | The ID of the scan. |
| `ScanType` | [MalwareProtectionScanType](shapes-2.md#malwareprotectionscantype) | no |  | The type of the scan. Possible values are `BACKUP_INITIATED`, `ON_DEMAND`, and `GUARDDUTY_INITIATED`. |
| `ScanCategory` | [ScanCategory](shapes-3.md#scancategory) | no |  | The category of the scan. Possible values are `FULL_SCAN` and `INCREMENTAL_SCAN`. |
| `TriggerFindingId` | string | no | length 1..300 | The ID of the finding that initiated the scan. |
| `EngineSources` | string | no |  | The scan engines that the scan used. |
| `ScanStartedAt` | timestamp | no |  | The timestamp at which the scan started. |
| `ScanCompletedAt` | timestamp | no |  | The timestamp at which the scan completed. |
| `FilesScanned` | long | no | range 0.. | The number of files that the scan scanned. |
| `GigabytesScanned` | double | no |  | The amount of data that the scan scanned, in GB. |
| `VolumesScanned` | long | no | range 0.. | The number of volumes that the scan scanned. |
| `InfectedFileCount` | long | no | range 0.. | The number of infected files. |
| `ResourceType` | string | no |  | The type of the scanned resource. |
| `ResourceIdentifier` | string | no |  | The identifier of the scanned resource. |
| `HighestSeverity` | string | no |  | The highest severity among the threats that the scan detected. |
| `HighestSeverityThreatName` | string | no |  | The name of the threat that has the highest severity. |
| `UniqueThreatCount` | long | no | range 0.. | The number of unique threats that the scan detected. |
| `TotalInfectedItems` | long | no | range 0.. | The total number of infected items. |
| `Threats` | list<[MalwareThreat](shapes-2.md#malwarethreat)> | no | length 0..50 | The threats that the scan detected. |

### InvestigationMetadata

- Kind: structure
- Contains metadata about the product and version that produced an investigation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Version` | string | yes |  | The version of the investigation engine that produced the results. |
| `Product` | [Product](shapes-3.md#product) | yes |  | Information about the product that produced the investigation. |

### InvestigationResource

- Kind: structure
- Contains information about an Amazon Web Services resource that is relevant to an investigation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Uid` | string | yes |  | The unique identifier of the resource. This is the Amazon Resource Name (ARN) of the resource when it's available. Otherwise, it's the name or ID of the resource. |
| `Name` | string | no |  | The name of the resource. |
| `ResourceType` | [InvestigationResourceType](shapes-2.md#investigationresourcetype) | yes |  | The type of the resource. Possible values are `EC2_INSTANCE`, `EBS_VOLUME`, `S3_BUCKET`, `IAM_ROLE`, `IAM_USER`, `IAM_ACCESS_KEY`, `LAMBDA_FUNCTION`, `EKS_CLUSTER`, `ECS_CLUSTER`, `KUBERNETES_WORKLOAD`, `RDS_INSTANCE`, `RDS_DB_USER`, and `EC2_SECURITY_GROUP`. |
| `Data` | [InvestigationResourceData](shapes-3.md#investigationresourcedata) | no |  | Details that are specific to the type of the resource. |

### InvestigationResourceData

- Kind: structure
- Contains details that are specific to the type of a resource. The member that is set matches the `ResourceType` of the resource, except that `RdsDbInstance` and `RdsDbUser` can be set together.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ec2Instance` | [InvestigationEc2Instance](shapes-2.md#investigationec2instance) | no |  | Details about an Amazon EC2 instance. |
| `LambdaFunction` | [LambdaFunction](shapes-2.md#lambdafunction) | no |  | Details about an Lambda function. |
| `RdsDbInstance` | [RdsDbInstance](shapes-3.md#rdsdbinstance) | no |  | Details about an Amazon RDS database instance. |
| `RdsDbUser` | [RdsDbUser](shapes-3.md#rdsdbuser) | no |  | Details about the user that logged in to an Amazon RDS database instance. |
| `EksCluster` | [InvestigationEksCluster](shapes-2.md#investigationekscluster) | no |  | Details about an Amazon EKS cluster. |
| `EcsCluster` | [InvestigationEcsCluster](shapes-2.md#investigationecscluster) | no |  | Details about an Amazon ECS cluster. |

### InvestigationScope

- Kind: structure
- Contains information about what an investigation analyzed. Only the identifier that matches `InvestigationType` is set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvestigationType` | [InvestigationType](shapes-2.md#investigationtype) | no |  | The type of investigation. Possible values:<br>- `FINDING` – An investigation of a specific GuardDuty finding.<br>- `ACCOUNT` – An investigation of the threat posture of an Amazon Web Services account.<br>- `ORGANIZATION` – An investigation of your organization's threat posture. |
| `FindingId` | string | no | length 1..300 | The ID of the finding that the investigation analyzed. Set only when `InvestigationType` is `FINDING`. |
| `AccountId` | string | no | length 12..12 | The ID of the Amazon Web Services account that the investigation analyzed. Set only when `InvestigationType` is `ACCOUNT`. |
| `AdminAccountId` | string | no | length 12..12 | The ID of the administrator account of the organization that the investigation analyzed. Set only when `InvestigationType` is `ORGANIZATION`. |
| `QueryTimeWindow` | [QueryTimeWindow](shapes-3.md#querytimewindow) | no |  | The time window over which the investigation queried data, set only when `InvestigationType` is `ACCOUNT` or `ORGANIZATION`. |

### InvestigationSummary

- Kind: structure
- Contains summary information about a GuardDuty investigation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvestigationId` | string | no | length 1..64; pattern `^[a-fA-F0-9\-]+$` | The unique identifier of the investigation. |
| `Status` | [InvestigationStatus](shapes-2.md#investigationstatus) | no | length 1..300 | The current status of the investigation. |
| `TriggerPrompt` | string | no | length 1..2048 | The natural-language prompt that initiated this investigation. |
| `RiskLevel` | [RiskLevel](shapes-3.md#risklevel) | no | length 1..300 | The assessed risk level of the investigated threat. |
| `Confidence` | [Confidence](shapes-1.md#confidence) | no | length 1..50 | The confidence level of the investigation's assessment. |
| `Title` | string | no | length 0..1024 | A short title summarizing the investigation. |
| `InvestigationType` | [InvestigationType](shapes-2.md#investigationtype) | no |  | The type of investigation. Possible values are `FINDING`, `ACCOUNT`, and `ORGANIZATION`. GuardDuty sets this field when the investigation completes. |
| `FindingId` | string | no | length 1..300 | For a `FINDING` investigation, the ID of the finding that the investigation analyzed. GuardDuty sets this field when the investigation completes. |
| `AccountId` | string | no |  | The Amazon Web Services account ID associated with the investigation. |
| `AdminAccountId` | string | no |  | For an `ORGANIZATION` investigation, the ID of the administrator account of the organization that the investigation analyzed. GuardDuty sets this field when the investigation completes. |
| `StartTime` | timestamp | no |  | The timestamp at which the investigation started. |
| `EndTime` | timestamp | no |  | The timestamp at which the investigation completed. |

### KubernetesApiCallAction

- Kind: structure
- Information about the Kubernetes API call action described in this finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RequestUri` | string | no |  | The Kubernetes API request URI. |
| `Verb` | string | no |  | The Kubernetes API request HTTP verb. |
| `Resource` | string | no |  | The resource component in the Kubernetes API call action. |
| `Subresource` | string | no |  | The name of the sub-resource in the Kubernetes API call action. |
| `Namespace` | string | no |  | The name of the namespace where the Kubernetes API call action takes place. |
| `ResourceName` | string | no |  | The name of the resource in the Kubernetes API call action. |
| `SourceIps` | list<string> | no |  | The IP of the Kubernetes API caller and the IPs of any proxies or load balancers between the caller and the API endpoint. |
| `UserAgent` | string | no |  | The user agent of the caller of the Kubernetes API. |
| `RemoteIpDetails` | [RemoteIpDetails](shapes-3.md#remoteipdetails) | no |  |  |
| `StatusCode` | integer | no |  | The resulting HTTP response code of the Kubernetes API call action. |
| `Parameters` | string | no |  | Parameters related to the Kubernetes API call action. |

### MalwareProtectionConfiguration

- Kind: structure
- Describes whether Malware Protection will be enabled as a data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScanEc2InstanceWithFindings` | [ScanEc2InstanceWithFindings](shapes-3.md#scanec2instancewithfindings) | no |  | Describes the configuration of Malware Protection for EC2 instances with findings. |

### MalwareProtectionConfigurationResult

- Kind: structure
- An object that contains information on the status of all Malware Protection data sources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScanEc2InstanceWithFindings` | [ScanEc2InstanceWithFindingsResult](shapes-3.md#scanec2instancewithfindingsresult) | no |  | Describes the configuration of Malware Protection for EC2 instances with findings. |
| `ServiceRole` | string | no |  | The GuardDuty Malware Protection service role. |

### MalwareScan

- Kind: structure
- Contains information about a particular malware scan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | no | length 1..200 | Amazon Resource Name (ARN) of the resource for the given malware scan. |
| `ResourceType` | [MalwareProtectionResourceType](shapes-2.md#malwareprotectionresourcetype) | no |  | The type of resource that was scanned for malware. |
| `ScanId` | string | no | length 1..200 | A unique identifier that gets generated when you invoke the API without any error. Each malware scan has a corresponding scan ID. Using this scan ID, you can monitor the status of your malware scan. |
| `ScanStatus` | [MalwareProtectionScanStatus](shapes-2.md#malwareprotectionscanstatus) | no |  | An enum value representing the current status of the malware scan. |
| `ScanResultStatus` | [ScanResultStatus](shapes-3.md#scanresultstatus) | no |  | An enum value representing the result of the malware scan. |
| `ScanType` | [MalwareProtectionScanType](shapes-2.md#malwareprotectionscantype) | no |  | An enum value representing the type of scan that was initiated. |
| `ScanStartedAt` | timestamp | no |  | The timestamp representing when the malware scan was started. |
| `ScanCompletedAt` | timestamp | no |  | The timestamp representing when the malware scan was completed. |

### MemberAccountRanking

- Kind: structure
- Contains information about the position of a member account in a ranking.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Rank` | integer | no |  | The position of the account in the ranking. |
| `AccountId` | string | no |  | The Amazon Web Services account ID of the member account. |
| `FindingCount` | long | no | range 0.. | The number of findings in the account. |
| `RiskLevel` | [RiskLevel](shapes-3.md#risklevel) | no | length 1..300 | The assessed risk level of the account. Possible values are `Info`, `Low`, `Medium`, `High`, and `Critical`. |
| `RiskRationale` | string | no | length 0..4096 | The reason for the assessed risk level. |

### MemberDataSourceConfiguration

- Kind: structure
- Contains information on which data sources are enabled for a member account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 12..12 | The account ID for the member account. |
| `DataSources` | [DataSourceConfigurationsResult](shapes-3.md#datasourceconfigurationsresult) | yes | deprecated: This parameter is deprecated, use Features instead | Contains information on the status of data sources for the account. |
| `Features` | list<[MemberFeaturesConfigurationResult](shapes-2.md#memberfeaturesconfigurationresult)> | no |  | Contains information about the status of the features for the member account. |

### NetworkConnectionAction

- Kind: structure
- Contains information about the NETWORK_CONNECTION action described in the finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Blocked` | boolean | no |  | Indicates whether EC2 blocked the network connection to your instance. |
| `ConnectionDirection` | string | no |  | The network connection direction. |
| `LocalPortDetails` | [LocalPortDetails](shapes-2.md#localportdetails) | no |  | The local port information of the connection. |
| `Protocol` | string | no |  | The network connection protocol. |
| `LocalIpDetails` | [LocalIpDetails](shapes-2.md#localipdetails) | no |  | The local IP information of the connection. |
| `LocalNetworkInterface` | string | no |  | The EC2 instance's local elastic network interface utilized for the connection. |
| `RemoteIpDetails` | [RemoteIpDetails](shapes-3.md#remoteipdetails) | no |  | The remote IP information of the connection. |
| `RemotePortDetails` | [RemotePortDetails](shapes-3.md#remoteportdetails) | no |  | The remote port information of the connection. |

### OrgFeatureStatus

- Kind: enum

| Value | Description |
|---|---|
| `NEW` |  |
| `NONE` |  |
| `ALL` |  |

### Organization

- Kind: structure
- Contains information about the ISP organization of the remote IP address.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Asn` | string | no |  | The Autonomous System Number (ASN) of the internet provider of the remote IP address. |
| `AsnOrg` | string | no |  | The organization that registered this ASN. |
| `Isp` | string | no |  | The ISP information for the internet provider. |
| `Org` | string | no |  | The name of the internet provider. |

### OrganizationAdditionalConfiguration

- Kind: structure
- A list of additional configurations which will be configured for the organization.<br>Additional configuration applies to only GuardDuty Runtime Monitoring protection plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [OrgFeatureAdditionalConfiguration](shapes-2.md#orgfeatureadditionalconfiguration) | no |  | The name of the additional configuration that will be configured for the organization. These values are applicable to only Runtime Monitoring protection plan. |
| `AutoEnable` | [OrgFeatureStatus](shapes-3.md#orgfeaturestatus) | no |  | The status of the additional configuration that will be configured for the organization. Use one of the following values to configure the feature status for the entire organization:<br>- `NEW`: Indicates that when a new account joins the organization, they will have the additional configuration enabled automatically.<br>- `ALL`: Indicates that all accounts in the organization have the additional configuration enabled automatically. This includes `NEW` accounts that join the organization and accounts that may have been suspended or removed from the organization in GuardDuty.<br>It may take up to 24 hours to update the configuration for all the member accounts.<br>- `NONE`: Indicates that the additional configuration will not be automatically enabled for any account in the organization. The administrator must manage the additional configuration for each account individually. |

### OrganizationAdditionalConfigurationResult

- Kind: structure
- A list of additional configuration which will be configured for the organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [OrgFeatureAdditionalConfiguration](shapes-2.md#orgfeatureadditionalconfiguration) | no |  | The name of the additional configuration that is configured for the member accounts within the organization. These values are applicable to only Runtime Monitoring protection plan. |
| `AutoEnable` | [OrgFeatureStatus](shapes-3.md#orgfeaturestatus) | no |  | Describes the status of the additional configuration that is configured for the member accounts within the organization. One of the following values is the status for the entire organization:<br>- `NEW`: Indicates that when a new account joins the organization, they will have the additional configuration enabled automatically.<br>- `ALL`: Indicates that all accounts in the organization have the additional configuration enabled automatically. This includes `NEW` accounts that join the organization and accounts that may have been suspended or removed from the organization in GuardDuty.<br>It may take up to 24 hours to update the configuration for all the member accounts.<br>- `NONE`: Indicates that the additional configuration will not be automatically enabled for any account in the organization. The administrator must manage the additional configuration for each account individually. |

### OrganizationDataSourceConfigurations

- Kind: structure
- An object that contains information on which data sources will be configured to be automatically enabled for new members within the organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Logs` | [OrganizationS3LogsConfiguration](shapes-3.md#organizations3logsconfiguration) | no |  | Describes whether S3 data event logs are enabled for new members of the organization. |
| `Kubernetes` | [OrganizationKubernetesConfiguration](shapes-3.md#organizationkubernetesconfiguration) | no |  | Describes the configuration of Kubernetes data sources for new members of the organization. |
| `MalwareProtection` | [OrganizationMalwareProtectionConfiguration](shapes-3.md#organizationmalwareprotectionconfiguration) | no |  | Describes the configuration of Malware Protection for new members of the organization. |

### OrganizationDataSourceConfigurationsResult

- Kind: structure
- An object that contains information on which data sources are automatically enabled for new members within the organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Logs` | [OrganizationS3LogsConfigurationResult](shapes-3.md#organizations3logsconfigurationresult) | yes |  | Describes whether S3 data event logs are enabled as a data source. |
| `Kubernetes` | [OrganizationKubernetesConfigurationResult](shapes-3.md#organizationkubernetesconfigurationresult) | no |  | Describes the configuration of Kubernetes data sources. |
| `MalwareProtection` | [OrganizationMalwareProtectionConfigurationResult](shapes-3.md#organizationmalwareprotectionconfigurationresult) | no |  | Describes the configuration of Malware Protection data source for an organization. |

### OrganizationDetails

- Kind: structure
- Information about GuardDuty coverage statistics for members in your Amazon Web Services organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UpdatedAt` | timestamp | no |  | The timestamp at which the organization statistics was last updated. This is in UTC format. |
| `OrganizationStatistics` | [OrganizationStatistics](shapes-3.md#organizationstatistics) | no |  | Information about the GuardDuty coverage statistics for members in your Amazon Web Services organization. |

### OrganizationEbsVolumes

- Kind: structure
- Organization-wide EBS volumes scan configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoEnable` | boolean | no |  | Whether scanning EBS volumes should be auto-enabled for new members joining the organization. |

### OrganizationEbsVolumesResult

- Kind: structure
- An object that contains information on the status of whether EBS volumes scanning will be enabled as a data source for an organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoEnable` | boolean | no |  | An object that contains the status of whether scanning EBS volumes should be auto-enabled for new members joining the organization. |

### OrganizationFeatureConfiguration

- Kind: structure
- A list of features which will be configured for the organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [OrgFeature](shapes-2.md#orgfeature) | no |  | The name of the feature that will be configured for the organization. |
| `AutoEnable` | [OrgFeatureStatus](shapes-3.md#orgfeaturestatus) | no |  | Describes the status of the feature that is configured for the member accounts within the organization. One of the following values is the status for the entire organization:<br>- `NEW`: Indicates that when a new account joins the organization, they will have the feature enabled automatically.<br>- `ALL`: Indicates that all accounts in the organization have the feature enabled automatically. This includes `NEW` accounts that join the organization and accounts that may have been suspended or removed from the organization in GuardDuty.<br>It may take up to 24 hours to update the configuration for all the member accounts.<br>- `NONE`: Indicates that the feature will not be automatically enabled for any account in the organization. The administrator must manage the feature for each account individually. |
| `AdditionalConfiguration` | list<[OrganizationAdditionalConfiguration](shapes-3.md#organizationadditionalconfiguration)> | no |  | The additional information that will be configured for the organization. |

### OrganizationFeatureConfigurationResult

- Kind: structure
- A list of features which will be configured for the organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [OrgFeature](shapes-2.md#orgfeature) | no |  | The name of the feature that is configured for the member accounts within the organization. |
| `AutoEnable` | [OrgFeatureStatus](shapes-3.md#orgfeaturestatus) | no |  | Describes the status of the feature that is configured for the member accounts within the organization.<br>- `NEW`: Indicates that when a new account joins the organization, they will have the feature enabled automatically.<br>- `ALL`: Indicates that all accounts in the organization have the feature enabled automatically. This includes `NEW` accounts that join the organization and accounts that may have been suspended or removed from the organization in GuardDuty.<br>- `NONE`: Indicates that the feature will not be automatically enabled for any account in the organization. In this case, each account will be managed individually by the administrator. |
| `AdditionalConfiguration` | list<[OrganizationAdditionalConfigurationResult](shapes-3.md#organizationadditionalconfigurationresult)> | no |  | The additional configuration that is configured for the member accounts within the organization. |

### OrganizationFeatureStatistics

- Kind: structure
- Information about the number of accounts that have enabled a specific feature.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [OrgFeature](shapes-2.md#orgfeature) | no |  | Name of the feature. |
| `EnabledAccountsCount` | integer | no |  | Total number of accounts that have enabled a specific feature. |
| `AdditionalConfiguration` | list<[OrganizationFeatureStatisticsAdditionalConfiguration](shapes-3.md#organizationfeaturestatisticsadditionalconfiguration)> | no |  | Name of the additional configuration. |

### OrganizationFeatureStatisticsAdditionalConfiguration

- Kind: structure
- Information about the coverage statistic for the additional configuration of the feature.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [OrgFeatureAdditionalConfiguration](shapes-2.md#orgfeatureadditionalconfiguration) | no |  | Name of the additional configuration within a feature. |
| `EnabledAccountsCount` | integer | no |  | Total number of accounts that have enabled the additional configuration. |

### OrganizationKubernetesAuditLogsConfiguration

- Kind: structure
- Organization-wide Kubernetes audit logs configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoEnable` | boolean | yes |  | A value that contains information on whether Kubernetes audit logs should be enabled automatically as a data source for the organization. |

### OrganizationKubernetesAuditLogsConfigurationResult

- Kind: structure
- The current configuration of Kubernetes audit logs as a data source for the organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoEnable` | boolean | yes |  | Whether Kubernetes audit logs data source should be auto-enabled for new members joining the organization. |

### OrganizationKubernetesConfiguration

- Kind: structure
- Organization-wide Kubernetes data sources configurations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuditLogs` | [OrganizationKubernetesAuditLogsConfiguration](shapes-3.md#organizationkubernetesauditlogsconfiguration) | yes |  | Whether Kubernetes audit logs data source should be auto-enabled for new members joining the organization. |

### OrganizationKubernetesConfigurationResult

- Kind: structure
- The current configuration of all Kubernetes data sources for the organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AuditLogs` | [OrganizationKubernetesAuditLogsConfigurationResult](shapes-3.md#organizationkubernetesauditlogsconfigurationresult) | yes |  | The current configuration of Kubernetes audit logs as a data source for the organization. |

### OrganizationMalwareProtectionConfiguration

- Kind: structure
- Organization-wide Malware Protection configurations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScanEc2InstanceWithFindings` | [OrganizationScanEc2InstanceWithFindings](shapes-3.md#organizationscanec2instancewithfindings) | no |  | Whether Malware Protection for EC2 instances with findings should be auto-enabled for new members joining the organization. |

### OrganizationMalwareProtectionConfigurationResult

- Kind: structure
- An object that contains information on the status of all Malware Protection data source for an organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScanEc2InstanceWithFindings` | [OrganizationScanEc2InstanceWithFindingsResult](shapes-3.md#organizationscanec2instancewithfindingsresult) | no |  | Describes the configuration for scanning EC2 instances with findings for an organization. |

### OrganizationS3LogsConfiguration

- Kind: structure
- Describes whether S3 data event logs will be automatically enabled for new members of the organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoEnable` | boolean | yes |  | A value that contains information on whether S3 data event logs will be enabled automatically as a data source for the organization. |

### OrganizationS3LogsConfigurationResult

- Kind: structure
- The current configuration of S3 data event logs as a data source for the organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoEnable` | boolean | yes |  | A value that describes whether S3 data event logs are automatically enabled for new members of the organization. |

### OrganizationScanEc2InstanceWithFindings

- Kind: structure
- Organization-wide EC2 instances with findings scan configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EbsVolumes` | [OrganizationEbsVolumes](shapes-3.md#organizationebsvolumes) | no |  | Whether scanning EBS volumes should be auto-enabled for new members joining the organization. |

### OrganizationScanEc2InstanceWithFindingsResult

- Kind: structure
- An object that contains information on the status of scanning EC2 instances with findings for an organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EbsVolumes` | [OrganizationEbsVolumesResult](shapes-3.md#organizationebsvolumesresult) | no |  | Describes the configuration for scanning EBS volumes for an organization. |

### OrganizationStatistics

- Kind: structure
- Information about the coverage statistics of the features for the entire Amazon Web Services organization.<br>When you create a new Amazon Web Services organization, it might take up to 24 hours to generate the statistics summary for this organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TotalAccountsCount` | integer | no |  | Total number of accounts in your Amazon Web Services organization. |
| `MemberAccountsCount` | integer | no |  | Total number of accounts in your Amazon Web Services organization that are associated with GuardDuty. |
| `ActiveAccountsCount` | integer | no |  | Total number of active accounts in your Amazon Web Services organization that are associated with GuardDuty. |
| `EnabledAccountsCount` | integer | no |  | Total number of accounts that have enabled GuardDuty. |
| `CountByFeature` | list<[OrganizationFeatureStatistics](shapes-3.md#organizationfeaturestatistics)> | no |  | Retrieves the coverage statistics for each feature. |

### Owner

- Kind: structure
- Contains information on the owner of the bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no |  | The canonical user ID of the bucket owner. For information about locating your canonical user ID see [Finding Your Account Canonical User ID.](https://docs.aws.amazon.com/general/latest/gr/acct-identifiers.html#FindingCanonicalId) |

### PermissionConfiguration

- Kind: structure
- Contains information about how permissions are configured for the S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketLevelPermissions` | [BucketLevelPermissions](shapes-1.md#bucketlevelpermissions) | no |  | Contains information about the bucket level permissions for the S3 bucket. |
| `AccountLevelPermissions` | [AccountLevelPermissions](shapes-1.md#accountlevelpermissions) | no |  | Contains information about the account level permissions on the S3 bucket. |

### PortProbeAction

- Kind: structure
- Contains information about the PORT_PROBE action described in the finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Blocked` | boolean | no |  | Indicates whether EC2 blocked the port probe to the instance, such as with an ACL. |
| `PortProbeDetails` | list<[PortProbeDetail](shapes-3.md#portprobedetail)> | no |  | A list of objects related to port probe details. |

### PortProbeDetail

- Kind: structure
- Contains information about the port probe details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LocalPortDetails` | [LocalPortDetails](shapes-2.md#localportdetails) | no |  | The local port information of the connection. |
| `LocalIpDetails` | [LocalIpDetails](shapes-2.md#localipdetails) | no |  | The local IP information of the connection. |
| `RemoteIpDetails` | [RemoteIpDetails](shapes-3.md#remoteipdetails) | no |  | The remote IP information of the connection. |

### PrivateIpAddressDetails

- Kind: structure
- Contains other private IP address information of the EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrivateDnsName` | string | no |  | The private DNS name of the EC2 instance. |
| `PrivateIpAddress` | string | no | sensitive | The private IP address of the EC2 instance. |

### Process

- Kind: structure
- Contains information about a process in a process lineage. `ParentUuid` links each process to its parent process.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Uuid` | string | yes |  | The unique identifier of the process. |
| `Name` | string | no |  | The name of the process. |
| `Path` | string | no |  | The path of the process executable. |
| `ParentUuid` | string | no |  | The unique identifier of the parent process. Not set for the root process. |
| `Findings` | list<[FindingReference](shapes-1.md#findingreference)> | no | length ..100 | The findings associated with this process. |

### ProcessDetails

- Kind: structure
- Information about the observed process.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the process. |
| `ExecutablePath` | string | no |  | The absolute path of the process executable file. |
| `ExecutableSha256` | string | no |  | The `SHA256` hash of the process executable. |
| `NamespacePid` | integer | no |  | The ID of the child process. |
| `Pwd` | string | no |  | The present working directory of the process. |
| `Pid` | integer | no |  | The ID of the process. |
| `StartTime` | timestamp | no |  | The time when the process started. This is in UTC format. |
| `Uuid` | string | no |  | The unique ID assigned to the process by GuardDuty. |
| `ParentUuid` | string | no |  | The unique ID of the parent process. This ID is assigned to the parent process by GuardDuty. |
| `User` | string | no |  | The user that executed the process. |
| `UserId` | integer | no |  | The unique ID of the user that executed the process. |
| `Euid` | integer | no |  | The effective user ID of the user that executed the process. |
| `Lineage` | list<[LineageObject](shapes-2.md#lineageobject)> | no |  | Information about the process's lineage. |

### Product

- Kind: structure
- Contains information about the product that produced an investigation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | The name of the product. |
| `Feature` | string | no |  | The specific feature within the product that produced the investigation. |

### ProductCode

- Kind: structure
- Contains information about the product code for the EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  | The product code information. |
| `ProductType` | string | no |  | The product code type. |

### ProfileSubtype

- Kind: enum

| Value | Description |
|---|---|
| `FREQUENT` |  |
| `INFREQUENT` |  |
| `UNSEEN` |  |
| `RARE` |  |
| `COUNT` |  |
| `AVERAGE` |  |

### ProfileType

- Kind: enum

| Value | Description |
|---|---|
| `FREQUENCY` |  |
| `VOLUME` |  |

### ProtectionPlan

- Kind: structure
- Contains information about the status of a protection plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [InvestigationDetectorFeature](shapes-2.md#investigationdetectorfeature) | no |  | The name of the protection plan. Possible values are `CLOUD_TRAIL`, `DNS_LOGS`, `FLOW_LOGS`, `S3_DATA_EVENTS`, `EKS_AUDIT_LOGS`, `EBS_MALWARE_PROTECTION`, `RDS_LOGIN_EVENTS`, `EKS_RUNTIME_MONITORING`, `EKS_ADDON_MANAGEMENT`, `LAMBDA_NETWORK_LOGS`, `RUNTIME_MONITORING`, `ECS_FARGATE_AGENT_MANAGEMENT`, and `EC2_AGENT_MANAGEMENT`. |
| `Status` | [FeatureStatus](shapes-1.md#featurestatus) | no |  | The status of the protection plan. Possible values are `ENABLED` and `DISABLED`. |

### PublicAccess

- Kind: structure
- Describes the public access policies that apply to the S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PermissionConfiguration` | [PermissionConfiguration](shapes-3.md#permissionconfiguration) | no |  | Contains information about how permissions are configured for the S3 bucket. |
| `EffectivePermission` | string | no |  | Describes the effective permission on this bucket after factoring all attached policies. |

### PublicAccessConfiguration

- Kind: structure
- Describes public access policies that apply to the Amazon S3 bucket.<br>For information about each of the following settings, see [Blocking public access to your Amazon S3 storage](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html) in the Amazon S3 User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PublicAclAccess` | [PublicAccessStatus](shapes-3.md#publicaccessstatus) | no |  | Indicates whether or not there is a setting that allows public access to the Amazon S3 buckets through access control lists (ACLs). |
| `PublicPolicyAccess` | [PublicAccessStatus](shapes-3.md#publicaccessstatus) | no |  | Indicates whether or not there is a setting that allows public access to the Amazon S3 bucket policy. |
| `PublicAclIgnoreBehavior` | [PublicAclIgnoreBehavior](shapes-3.md#publicaclignorebehavior) | no |  | Indicates whether or not there is a setting that ignores all public access control lists (ACLs) on the Amazon S3 bucket and the objects that it contains. |
| `PublicBucketRestrictBehavior` | [PublicBucketRestrictBehavior](shapes-3.md#publicbucketrestrictbehavior) | no |  | Indicates whether or not there is a setting that restricts access to the bucket with specified policies. |

### PublicAccessStatus

- Kind: enum

| Value | Description |
|---|---|
| `BLOCKED` |  |
| `ALLOWED` |  |

### PublicAclIgnoreBehavior

- Kind: enum

| Value | Description |
|---|---|
| `IGNORED` |  |
| `NOT_IGNORED` |  |

### PublicBucketRestrictBehavior

- Kind: enum

| Value | Description |
|---|---|
| `RESTRICTED` |  |
| `NOT_RESTRICTED` |  |

### PublishingStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING_VERIFICATION` |  |
| `PUBLISHING` |  |
| `UNABLE_TO_PUBLISH_FIX_DESTINATION_PROPERTY` |  |
| `STOPPED` |  |

### QueryTimeWindow

- Kind: structure
- Contains the start and end of a time window.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | timestamp | no |  | The timestamp at which the time window starts. |
| `EndTime` | timestamp | no |  | The timestamp at which the time window ends. |

### RdsDbInstance

- Kind: structure
- Contains details about an Amazon RDS database instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DbInstanceIdentifier` | string | no |  | The identifier of the database instance. |
| `DbClusterIdentifier` | string | no |  | The identifier of the database cluster that contains the instance. |
| `DbInstanceArn` | string | no |  | The Amazon Resource Name (ARN) of the database instance. |
| `DbiResourceId` | string | no |  | The unique resource ID of the database instance. |
| `Engine` | string | no |  | The database engine of the instance. |
| `EngineVersion` | string | no |  | The version of the database engine. |

### RdsDbUser

- Kind: structure
- Contains details about the user that logged in to an Amazon RDS database instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `User` | string | no |  | The user name that was used to log in. |
| `Application` | string | no |  | The name of the application that was used to log in. |
| `Database` | string | no |  | The name of the database that the user logged in to. |
| `AuthMethod` | string | no |  | The authentication method that the user used. |
| `Ssl` | string | no |  | The version of Secure Sockets Layer (SSL) that the connection used. |

### RdsDbUserDetails

- Kind: structure
- Contains information about the user and authentication details for a database instance involved in the finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `User` | string | no |  | The user name used in the anomalous login attempt. |
| `Application` | string | no |  | The application name used in the anomalous login attempt. |
| `Database` | string | no |  | The name of the database instance involved in the anomalous login attempt. |
| `Ssl` | string | no |  | The version of the Secure Socket Layer (SSL) used for the network. |
| `AuthMethod` | string | no |  | The authentication method used by the user involved in the finding. |

### RdsLoginActivity

- Kind: structure
- Contains details about login activity on an Amazon RDS database.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Outcome` | string | no |  | The outcome of the login attempts. |
| `Rate` | string | no |  | The rate of the login attempts. |
| `AnomalyContext` | string | no | length 0..4096 | An explanation of how the login activity deviates from normal behavior. |
| `LoginCount` | long | no | range 0.. | The number of login attempts. |
| `ActivityWindow` | [ActivityWindow](shapes-1.md#activitywindow) | no |  | The time range of the login activity. |
| `Enrichment` | [Enrichment](shapes-1.md#enrichment) | no |  | Additional context about the login activity, such as geolocation information. |

### RdsLoginAttemptAction

- Kind: structure
- Indicates that a login attempt was made to the potentially compromised database from a remote IP address.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RemoteIpDetails` | [RemoteIpDetails](shapes-3.md#remoteipdetails) | no |  |  |
| `LoginAttributes` | list<[LoginAttribute](shapes-2.md#loginattribute)> | no |  | Indicates the login attributes used in the login attempt. |

### Recommendation

- Kind: structure
- Contains a recommended action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Title` | string | no |  | A short title for the recommendation. |
| `Rationale` | string | no |  | The reason for the recommendation. |
| `Category` | [RecommendationCategory](shapes-3.md#recommendationcategory) | no |  | The category of the recommendation. Possible values are `ENABLE_PROTECTION`, `FURTHER_INVESTIGATION`, `SUPPRESSION_RULE`, `HARDENING`, and `MONITORING`. |
| `Priority` | [ActionPriority](shapes-1.md#actionpriority) | no |  | The priority of the recommendation. Possible values are `IMMEDIATE`, `SHORT_TERM`, and `STRATEGIC`. |
| `CliCommands` | list<string> | no | length ..20 | CLI commands that you can run to carry out the recommendation. |

### RecommendationCategory

- Kind: enum

| Value | Description |
|---|---|
| `ENABLE_PROTECTION` |  |
| `FURTHER_INVESTIGATION` |  |
| `SUPPRESSION_RULE` |  |
| `HARDENING` |  |
| `MONITORING` |  |

### RecordType

- Kind: enum

| Value | Description |
|---|---|
| `OBSERVATION` |  |
| `ANALYSIS` |  |
| `UPDATE` |  |
| `FETCH` |  |
| `METADATA` |  |

### RecoveryPoint

- Kind: structure
- Contains information about the recovery point configuration for scanning backup data from Amazon Web Services Backup.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupVaultName` | string | yes |  | The name of the Amazon Web Services Backup vault that contains the name of the recovery point to be scanned. |
| `ContinuousScanDetails` | [ContinuousScanDetails](shapes-1.md#continuousscandetails) | no |  | Contains information about the time range within the continuous backup in Amazon Web Services Backup to scan. |

### RecoveryPointDetails

- Kind: structure
- Contains details about the backup recovery point.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecoveryPointArn` | string | no |  | The Amazon Resource Name (ARN) of the recovery point. |
| `BackupVaultName` | string | no |  | The name of the backup vault containing the recovery point. |
| `ContinuousScanDetails` | [ScanConfigurationContinuousScanDetails](shapes-3.md#scanconfigurationcontinuousscandetails) | no |  |  |

### RemoteAccountDetails

- Kind: structure
- Contains details about the remote Amazon Web Services account that made the API call.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no |  | The Amazon Web Services account ID of the remote API caller. |
| `Affiliated` | boolean | no |  | Details on whether the Amazon Web Services account of the remote API caller is related to your GuardDuty environment. If this value is `True` the API caller is affiliated to your account in some way. If it is `False` the API caller is from outside your environment. |
| `AwsServiceName` | string | no |  | If the remote account belongs to an Amazon Web Services service, this field indicates which service the remote account belongs to. |

### RemoteIpDetails

- Kind: structure
- Contains information about the remote IP address of the connection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `City` | [City](shapes-1.md#city) | no |  | The city information of the remote IP address. |
| `Country` | [Country](shapes-1.md#country) | no |  | The country code of the remote IP address. |
| `GeoLocation` | [GeoLocation](shapes-2.md#geolocation) | no |  | The location information of the remote IP address. |
| `IpAddressV4` | string | no | sensitive | The IPv4 remote address of the connection. |
| `IpAddressV6` | string | no | sensitive | The IPv6 remote address of the connection. |
| `Organization` | [Organization](shapes-3.md#organization) | no |  | The ISP organization information of the remote IP address. |

### RemotePortDetails

- Kind: structure
- Contains information about the remote port.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Port` | integer | no |  | The port number of the remote connection. |
| `PortName` | string | no |  | The port name of the remote connection. |

### RepresentativeFinding

- Kind: structure
- Contains a representative finding for an affected resource. GuardDuty selects one finding for each affected resource, based on severity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | string | no |  | The type of the affected resource. |
| `Identifier` | string | no |  | The identifier of the affected resource. |
| `FindingId` | string | no | length 1..300 | The ID of the representative finding. |
| `FindingCount` | long | no | range 0.. | The number of findings for the resource. |
| `RiskLevel` | [RiskLevel](shapes-3.md#risklevel) | no | length 1..300 | The assessed risk level of the resource. Possible values are `Info`, `Low`, `Medium`, `High`, and `Critical`. |
| `RiskRationale` | string | no | length 0..4096 | The reason for the assessed risk level. |

### Reputation

- Kind: structure
- Contains reputation information about a threat indicator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FindingTimeDisposition` | string | no |  | The reputation of the indicator at the time of the finding. |
| `CurrentDisposition` | string | no |  | The current reputation of the indicator. |
| `ReputationComparison` | string | no |  | A comparison of the reputation at the time of the finding with the current reputation. |

### ResourceDetails

- Kind: structure
- Represents the resources that were scanned in the scan entry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceArn` | string | no | pattern `^arn:(aws\|aws-cn\|aws-us-gov):[a-z]+:[a-z]+(-[0-9]+\|-[a-z]+)+:([0-9]{12}):[a-z\-]+\/[a-zA-Z0-9]*$` | Instance ARN that was scanned in the scan entry. |

### ResourceDistribution

- Kind: structure
- Contains the number of findings for a resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | string | no |  | The display name of the resource type, such as `Instance`. |
| `Identifier` | string | no |  | The identifier of the resource. |
| `Count` | long | no | range 0.. | The number of findings for the resource. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The requested resource can't be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | The error message. |
| `Type` | string | no |  | The error type. |

### ResourceStatistics

- Kind: structure
- Information about each resource type associated with the `groupedByResource` statistics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no |  | The ID of the Amazon Web Services account. |
| `LastGeneratedAt` | timestamp | no |  | The timestamp at which the statistics for this resource was last generated. |
| `ResourceId` | string | no |  | ID associated with each resource. The following list provides the mapping of the resource type and resource ID.<br>Mapping of resource and resource ID<br>- AccessKey - `resource.accessKeyDetails.accessKeyId`<br>- Container - `resource.containerDetails.id`<br>- ECSCluster - `resource.ecsClusterDetails.name`<br>- EKSCluster - `resource.eksClusterDetails.name`<br>- Instance - `resource.instanceDetails.instanceId`<br>- KubernetesCluster - `resource.kubernetesDetails.kubernetesWorkloadDetails.name`<br>- Lambda - `resource.lambdaDetails.functionName`<br>- RDSDBInstance - `resource.rdsDbInstanceDetails.dbInstanceIdentifier`<br>- S3Bucket - `resource.s3BucketDetails.name`<br>- S3Object - `resource.s3BucketDetails.name` |
| `ResourceType` | string | no |  | The type of resource. |
| `TotalFindings` | integer | no |  | The total number of findings associated with this resource. |

### ResourceType

- Kind: enum

| Value | Description |
|---|---|
| `EKS` |  |
| `ECS` |  |
| `EC2` |  |

### RiskLevel

- Kind: enum

| Value | Description |
|---|---|
| `Info` |  |
| `Low` |  |
| `Medium` |  |
| `High` |  |
| `Critical` |  |

### RuleDefinition

- Kind: structure
- Contains the detection logic for a custom detection rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Expression` | string | yes | length 1..4096 | The detection logic expression for the rule. |

### RuleDetail

- Kind: structure
- Contains the full details of a custom detection rule, including its detection logic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleId` | string | yes | length 1..100; pattern `^[a-z0-9]+(-[a-z0-9]+)*$` | The unique identifier for the rule. |
| `Arn` | string | yes | length 1..1024; pattern `^arn:[a-zA-Z0-9\-]+:[a-zA-Z0-9\-]+:[a-zA-Z0-9\-]*:([0-9]*\|aws):.+$` | The Amazon Resource Name (ARN) of the rule. |
| `Name` | string | yes | length 1..255 | The display name of the rule. |
| `Description` | string | yes | length 1..1024 | A description of what the rule detects. |
| `Severity` | [DetectionRuleSeverity](shapes-1.md#detectionruleseverity) | yes |  | The severity level assigned to findings generated by this rule. |
| `DataSource` | [DetectionRuleDataSource](shapes-1.md#detectionruledatasource) | yes |  | The data source that the rule analyzes. |
| `Tactic` | string | yes | length 1..255 | The MITRE ATT&CK tactic associated with the rule. |
| `Technique` | string | yes | length 1..255 | The MITRE ATT&CK technique associated with the rule. |
| `Service` | string | yes | length 1..128 | The Amazon Web Services service associated with the rule. |
| `Definition` | [RuleDefinition](shapes-3.md#ruledefinition) | yes |  | The detection logic definition for the rule. |
| `Language` | [RuleLanguage](shapes-3.md#rulelanguage) | no |  | The language used for the detection logic expression. |
| `Schema` | [RuleSchema](shapes-3.md#ruleschema) | no |  | The schema version used by the rule definition. |
| `RuntimeMonitoringDetails` | [DetectionRuleRuntimeMonitoringDetails](shapes-1.md#detectionruleruntimemonitoringdetails) | no |  | Runtime Monitoring-specific details for the rule, including the platforms on which the rule can run and the minimum GuardDuty agent version required on each. |
| `CreatedAt` | timestamp | yes |  | The timestamp when the rule was created. |
| `UpdatedAt` | timestamp | no |  | The timestamp when the rule was last updated. |

### RuleLanguage

- Kind: enum

| Value | Description |
|---|---|
| `SQL` |  |

### RuleSchema

- Kind: enum

| Value | Description |
|---|---|
| `CloudTrail` |  |

### RuleSummary

- Kind: structure
- Contains summary information about a custom detection rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleId` | string | yes | length 1..100; pattern `^[a-z0-9]+(-[a-z0-9]+)*$` | The unique identifier for the rule. |
| `Arn` | string | yes | length 1..1024; pattern `^arn:[a-zA-Z0-9\-]+:[a-zA-Z0-9\-]+:[a-zA-Z0-9\-]*:([0-9]*\|aws):.+$` | The Amazon Resource Name (ARN) of the rule. |
| `Name` | string | yes | length 1..255 | The display name of the rule. |
| `Description` | string | yes | length 1..1024 | A description of what the rule detects. |
| `Severity` | [DetectionRuleSeverity](shapes-1.md#detectionruleseverity) | yes |  | The severity level assigned to findings generated by this rule. |
| `DataSource` | [DetectionRuleDataSource](shapes-1.md#detectionruledatasource) | yes |  | The data source that the rule analyzes. |
| `Tactic` | string | yes | length 1..255 | The MITRE ATT&CK tactic associated with the rule. |
| `Technique` | string | yes | length 1..255 | The MITRE ATT&CK technique associated with the rule. |
| `Service` | string | yes | length 1..128 | The Amazon Web Services service associated with the rule. |
| `Language` | [RuleLanguage](shapes-3.md#rulelanguage) | no |  | The language used for the detection logic expression. |
| `Schema` | [RuleSchema](shapes-3.md#ruleschema) | no |  | The schema version used by the rule definition. |
| `CreatedAt` | timestamp | yes |  | The timestamp when the rule was created. |
| `UpdatedAt` | timestamp | no |  | The timestamp when the rule was last updated. |

### RuntimeContext

- Kind: structure
- Additional information about the suspicious activity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModifyingProcess` | [ProcessDetails](shapes-3.md#processdetails) | no |  | Information about the process that modified the current process. This is available for multiple finding types. |
| `ModifiedAt` | timestamp | no |  | The timestamp at which the process modified the current process. The timestamp is in UTC date string format. |
| `ScriptPath` | string | no |  | The path to the script that was executed. |
| `LibraryPath` | string | no |  | The path to the new library that was loaded. |
| `LdPreloadValue` | string | no |  | The value of the LD_PRELOAD environment variable. |
| `SocketPath` | string | no |  | The path to the docket socket that was accessed. |
| `RuncBinaryPath` | string | no |  | The path to the leveraged `runc` implementation. |
| `ReleaseAgentPath` | string | no |  | The path in the container that modified the release agent file. |
| `MountSource` | string | no |  | The path on the host that is mounted by the container. |
| `MountTarget` | string | no |  | The path in the container that is mapped to the host directory. |
| `FileSystemType` | string | no |  | Represents the type of mounted fileSystem. |
| `Flags` | list<string> | no |  | Represents options that control the behavior of a runtime operation or action. For example, a filesystem mount operation may contain a read-only flag. |
| `ModuleName` | string | no |  | The name of the module loaded into the kernel. |
| `ModuleFilePath` | string | no |  | The path to the module loaded into the kernel. |
| `ModuleSha256` | string | no |  | The `SHA256` hash of the module. |
| `ShellHistoryFilePath` | string | no |  | The path to the modified shell history file. |
| `TargetProcess` | [ProcessDetails](shapes-3.md#processdetails) | no |  | Information about the process that had its memory overwritten by the current process. |
| `AddressFamily` | string | no |  | Represents the communication protocol associated with the address. For example, the address family `AF_INET` is used for IP version of 4 protocol. |
| `IanaProtocolNumber` | integer | no |  | Specifies a particular protocol within the address family. Usually there is a single protocol in address families. For example, the address family `AF_INET` only has the IP protocol. |
| `MemoryRegions` | list<string> | no |  | Specifies the Region of a process's address space such as stack and heap. |
| `ToolName` | string | no |  | Name of the potentially suspicious tool. |
| `ToolCategory` | string | no |  | Category that the tool belongs to. Some of the examples are Backdoor Tool, Pentest Tool, Network Scanner, and Network Sniffer. |
| `ServiceName` | string | no |  | Name of the security service that has been potentially disabled. |
| `CommandLineExample` | string | no |  | Example of the command line involved in the suspicious activity. |
| `ThreatFilePath` | string | no |  | The suspicious file path for which the threat intelligence details were found. |
| `FileOperation` | string | no |  | Represents the type of file operation that triggered the finding, such as Write, Delete, Rename, Link, or Symlink. |
| `FilePath` | string | no |  | The path of the sensitive file that was modified. Modification includes write, delete, rename, link, or symlink operations. This field is indexed for filtering. |
| `RelatedFilePaths` | list<string> | no | length 1..25 | All file paths modified by the same process that triggered the finding, up to a maximum of 25 paths. |

### RuntimeDetails

- Kind: structure
- Information about the process and any required context values for a specific finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Process` | [ProcessDetails](shapes-3.md#processdetails) | no |  | Information about the observed process. |
| `Context` | [RuntimeContext](shapes-3.md#runtimecontext) | no |  | Additional information about the suspicious activity. |

### S3Activity

- Kind: structure
- Contains details about Amazon S3 activity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Api` | string | no |  | The Amazon S3 API operation that was called. |
| `AffectedBucket` | string | no |  | The name of the affected bucket, or `account-wide` if the activity isn't limited to one bucket. |
| `OtherS3Activity` | string | no |  | Other Amazon S3 activity that is related to the observation. |
| `NonS3Activity` | string | no |  | Related activity on Amazon Web Services services other than Amazon S3. |
| `SessionAssessment` | string | no | length 0..4096 | An assessment of the session in which the activity occurred. |
| `EventCount` | long | no | range 0.. | The number of events. |
| `Actor` | [InvestigationActor](shapes-2.md#investigationactor) | no |  | The identity that performed the activity. |
| `SourceIp` | string | no |  | The source address of the activity, or a description of the source. |
| `Enrichment` | [Enrichment](shapes-1.md#enrichment) | no |  | Additional context about the activity, such as geolocation information. |
| `ActivityWindow` | [ActivityWindow](shapes-1.md#activitywindow) | no |  | The time range of the activity. |

### S3Analysis

- Kind: structure
- Contains an analysis of Amazon S3 activity or exposure. The members that can be set depend on `AnalysisType`: `S3_EXPOSURE` (`FindingSubtype`, `EffectivePermission`, `BlockPublicAccessSettings`, and `Exposure`), `S3_ACTOR_CONTEXT` (`UserAgent`, `UserAgentClassification`, `SourceIp`, `IpReputation`, and `ActorAssessment`), and `S3_PEN_TEST` (`UserAgent`, `S3ApiActivity`, `SourceContext`, and `AuthorizationAssessment`).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FindingSubtype` | string | no |  | The subtype of the finding. |
| `EffectivePermission` | string | no |  | The effective permission of the Amazon S3 resource. |
| `BlockPublicAccessSettings` | string | no | length 0..4096 | A description of the Amazon S3 Block Public Access settings. |
| `Exposure` | string | no | length 0..4096 | An assessment of the exposure of the Amazon S3 resource. |
| `UserAgent` | string | no |  | The user agent of the caller. |
| `UserAgentClassification` | string | no |  | The classification of the user agent. |
| `SourceIp` | string | no |  | The source address of the activity, or a description of the source. |
| `IpReputation` | string | no |  | The reputation of the source IP address. |
| `ActorAssessment` | string | no | length 0..4096 | An assessment of the identity that performed the activity. |
| `S3ApiActivity` | string | no | length 0..4096 | A description of the Amazon S3 API activity. |
| `SourceContext` | string | no | length 0..4096 | Context about the source of the activity. |
| `AuthorizationAssessment` | string | no | length 0..4096 | An assessment of whether the activity was authorized. |

### S3Bucket

- Kind: structure
- Contains information about the Amazon S3 bucket policies and encryption.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OwnerId` | string | no |  | The owner ID of the associated S3Amazon S3bucket. |
| `CreatedAt` | timestamp | no |  | The timestamp at which the Amazon S3 bucket was created. |
| `EncryptionType` | string | no |  | The type of encryption used for the Amazon S3 buckets and its objects. For more information, see [Protecting data with server-side encryption](https://docs.aws.amazon.com/AmazonS3/latest/userguide/serv-side-encryption.html) in the Amazon S3 User Guide. |
| `EncryptionKeyArn` | string | no |  | The Amazon Resource Name (ARN) of the encryption key that is used to encrypt the Amazon S3 bucket and its objects. |
| `EffectivePermission` | string | no |  | Describes the effective permissions on this S3 bucket, after factoring all the attached policies. |
| `PublicReadAccess` | [PublicAccessStatus](shapes-3.md#publicaccessstatus) | no |  | Indicates whether or not the public read access is allowed for an Amazon S3 bucket. |
| `PublicWriteAccess` | [PublicAccessStatus](shapes-3.md#publicaccessstatus) | no |  | Indicates whether or not the public write access is allowed for an Amazon S3 bucket. |
| `AccountPublicAccess` | [PublicAccessConfiguration](shapes-3.md#publicaccessconfiguration) | no |  | Contains information about the public access policies that apply to the Amazon S3 bucket at the account level. |
| `BucketPublicAccess` | [PublicAccessConfiguration](shapes-3.md#publicaccessconfiguration) | no |  | Contains information about public access policies that apply to the Amazon S3 bucket. |
| `S3ObjectUids` | list<string> | no |  | Represents a list of Amazon S3 object identifiers. |

### S3LogsConfiguration

- Kind: structure
- Describes whether S3 data event logs will be enabled as a data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enable` | boolean | yes |  | The status of S3 data event logs as a data source. |

### S3LogsConfigurationResult

- Kind: structure
- Describes whether S3 data event logs will be enabled as a data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [DataSourceStatus](shapes-1.md#datasourcestatus) | yes | length 1..300 | A value that describes whether S3 data event logs are automatically enabled for new members of the organization. |

### S3Object

- Kind: structure
- Contains information about the Amazon S3 object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ETag` | string | no |  | The entity tag is a hash of the Amazon S3 object. The ETag reflects changes only to the contents of an object, and not its metadata. |
| `Key` | string | no |  | The key of the Amazon S3 object. |
| `VersionId` | string | no |  | The version Id of the Amazon S3 object. |

### S3ObjectDetail

- Kind: structure
- Information about the S3 object that was scanned

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObjectArn` | string | no |  | Amazon Resource Name (ARN) of the S3 object. |
| `Key` | string | no |  | Key of the S3 object. |
| `ETag` | string | no |  | The entity tag is a hash of the S3 object. The ETag reflects changes only to the contents of an object, and not its metadata. |
| `Hash` | string | no |  | Hash of the threat detected in this finding. |
| `VersionId` | string | no |  | Version ID of the object. |

### S3ObjectForSendObjectMalwareScan

- Kind: structure
- The S3 object path to initiate a scan, including bucket name, object key, and optional version ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | no |  | The name of the S3 bucket containing the object to scan. The bucket must have GuardDuty Malware Protection enabled. |
| `Key` | string | no |  | The key (name) of the S3 object to scan for malware. This must be the full key path of the object within the bucket. |
| `VersionId` | string | no |  | The version ID of the S3 object to scan. If not specified, the latest version of the object is scanned. |

### ScanCategory

- Kind: enum

| Value | Description |
|---|---|
| `FULL_SCAN` |  |
| `INCREMENTAL_SCAN` |  |

### ScanCondition

- Kind: structure
- Contains information about the condition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MapEquals` | list<[ScanConditionPair](shapes-3.md#scanconditionpair)> | yes |  | Represents an mapEqual condition to be applied to a single field when triggering for malware scan. |

### ScanConditionPair

- Kind: structure
- Represents the `key:value` pair to be matched against given resource property.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^(?!aws:)[a-zA-Z+-=._:/]+$` | Represents the key in the map condition. |
| `Value` | string | no | length 0..256 | Represents optional value in the map condition. If not specified, only the key will be matched. |

### ScanConfigurationContinuousScanDetails

- Kind: structure
- Contains information about the time range within the continuous backup in Amazon Web Services Backup that was scanned for a point-in-time recovery resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | timestamp | no |  | The timestamp representing the start of the time range that was scanned. |
| `EndTime` | timestamp | yes |  | The timestamp representing the end of the time range that was scanned. |

### ScanConfigurationRecoveryPoint

- Kind: structure
- Contains information about the recovery point configuration used in the scan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupVaultName` | string | no | length 1..200 | The name of the Amazon Web Services Backup vault that contains the recovery point for the scanned. |
| `ContinuousScanDetails` | [ScanConfigurationContinuousScanDetails](shapes-3.md#scanconfigurationcontinuousscandetails) | no |  | The time range within the continuous backup in Amazon Web Services Backup that was scanned for a point-in-time recovery resource. |

### ScanCriterionKey

- Kind: enum
- An enum value representing possible resource properties to match with given scan condition.

| Value | Description |
|---|---|
| `EC2_INSTANCE_TAG` |  |

### ScanEc2InstanceWithFindings

- Kind: structure
- Describes whether Malware Protection for EC2 instances with findings will be enabled as a data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EbsVolumes` | boolean | no |  | Describes the configuration for scanning EBS volumes as data source. |

### ScanEc2InstanceWithFindingsResult

- Kind: structure
- An object that contains information on the status of whether Malware Protection for EC2 instances with findings will be enabled as a data source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EbsVolumes` | [EbsVolumesResult](shapes-1.md#ebsvolumesresult) | no |  | Describes the configuration of scanning EBS volumes as a data source. |

### ScanFilePath

- Kind: structure
- Contains details of infected file including name, file path and hash.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilePath` | string | no |  | The file path of the infected file. |
| `VolumeArn` | string | no |  | EBS volume ARN details of the infected file. |
| `Hash` | string | no |  | The hash value of the infected file. |
| `FileName` | string | no |  | File name of the infected file. |

### ScanResourceCriteria

- Kind: structure
- Contains information about criteria used to filter resources before triggering malware scan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Include` | map<[ScanCriterionKey](shapes-3.md#scancriterionkey), [ScanCondition](shapes-3.md#scancondition)> | no |  | Represents condition that when matched will allow a malware scan for a certain resource. |
| `Exclude` | map<[ScanCriterionKey](shapes-3.md#scancriterionkey), [ScanCondition](shapes-3.md#scancondition)> | no |  | Represents condition that when matched will prevent a malware scan for a certain resource. |

### ScanResult

- Kind: enum

| Value | Description |
|---|---|
| `CLEAN` |  |
| `INFECTED` |  |

### ScanResultDetails

- Kind: structure
- Represents the result of the scan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScanResult` | [ScanResult](shapes-3.md#scanresult) | no |  | An enum value representing possible scan results. |

### ScanResultStatus

- Kind: enum

| Value | Description |
|---|---|
| `NO_THREATS_FOUND` |  |
| `THREATS_FOUND` |  |

### ScanResultThreat

- Kind: structure
- Contains information about a specific threat that was detected during the malware scan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..200 | The name of the detected threat. |
| `Source` | [DetectionSource](shapes-1.md#detectionsource) | no |  | The source that detected this threat. |
| `Count` | long | no | range 0.. | The number of instances of this threat that were detected. |
| `Hash` | string | no | length 1..200 | The hash value associated with the detected threat. |
| `ItemDetails` | list<[ItemDetails](shapes-2.md#itemdetails)> | no |  | Additional information about where this threat was detected. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/guardduty/service/2017-11-28/guardduty-2017-11-28.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: members of the data type `MemberDataSourceConfiguration`: `DataSources` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This parameter is deprecated, use Features instead").

## Related

- [README](README.md)
