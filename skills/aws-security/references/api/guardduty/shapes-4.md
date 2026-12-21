---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/guardduty/service/2017-11-28/guardduty-2017-11-28.json
---

# Amazon GuardDuty data types (guardduty) (part 4/5)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `guardduty`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/guardduty/service/2017-11-28/guardduty-2017-11-28.json#L8601-L8615 (shape `Evidence`, lines 8601-8615 of the model file, verbatim):

```json
    "com.amazonaws.guardduty#Evidence": {
      "type": "structure",
      "members": {
        "ThreatIntelligenceDetails": {
          "target": "com.amazonaws.guardduty#ThreatIntelligenceDetails",
          "traits": {
            "smithy.api#documentation": "<p>A list of threat intelligence details related to the evidence.</p>",
            "smithy.api#jsonName": "threatIntelligenceDetails"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Contains information about the reason that the finding was generated.</p>"
      }
    },
```

## Options / Props

### AccountAnalysis

- Kind: structure
- Contains an analysis of the findings in an Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FindingsSummary` | [FindingsSummary](shapes-4.md#findingssummary) | no |  | A summary of the findings in the account. |
| `TacticCoverage` | list<[TacticCoverage](shapes-4.md#tacticcoverage)> | no | length ..20 | The findings in the account, mapped to MITRE ATT&CK tactics and techniques. |
| `AffectedResources` | list<[AccountAffectedResource](shapes-2.md#accountaffectedresource)> | no | length ..50 | The resources in the account that are associated with findings. |

### Actor

- Kind: structure
- Information about the actors involved in an attack sequence.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes |  | ID of the threat actor. |
| `User` | [User](shapes-4.md#user) | no |  | Contains information about the user credentials used by the threat actor. |
| `Session` | [Session](shapes-4.md#session) | no |  | Contains information about the user session where the activity initiated. |
| `Process` | [ActorProcess](shapes-1.md#actorprocess) | no |  | Contains information about the process associated with the threat actor. This includes details such as process name, path, execution time, and unique identifiers that help track the actor's activities within the system. |

### AnalysisRecord

- Kind: structure
- Contains an assessment that GuardDuty derived from the data during an investigation, such as a threat assessment, a comparison against normal behavior, or a process lineage. The record contains at most one of the payload members, the one that corresponds to `AnalysisType`. `Indicators` can accompany any analysis type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AnalysisType` | [AnalysisType](shapes-1.md#analysistype) | yes |  | The kind of analysis. The value identifies the payload member that can be set: `REPUTATION`, `THREAT_ASSESSMENT`, and `RDS_THREAT_ASSESSMENT` (`ThreatAssessment`); `KUBERNETES_POLICY_VIOLATION` (`KubernetesPolicyViolation`); `S3_EXPOSURE`, `S3_ACTOR_CONTEXT`, and `S3_PEN_TEST` (`S3Analysis`); `PROCESS_LINEAGE` (`Processes`); and `TREND` and `BASELINE` (`AccountAnalysis`). |
| `ThreatAssessment` | [InvestigationThreatAssessment](shapes-4.md#investigationthreatassessment) | no |  | A threat assessment. Set when `AnalysisType` is `REPUTATION`, `THREAT_ASSESSMENT`, or `RDS_THREAT_ASSESSMENT`. |
| `KubernetesPolicyViolation` | [KubernetesPolicyViolation](shapes-2.md#kubernetespolicyviolation) | no |  | An assessment of a Kubernetes policy violation. Set when `AnalysisType` is `KUBERNETES_POLICY_VIOLATION`. |
| `S3Analysis` | [S3Analysis](shapes-3.md#s3analysis) | no |  | An analysis of Amazon S3 activity or exposure. Set when `AnalysisType` is `S3_EXPOSURE`, `S3_ACTOR_CONTEXT`, or `S3_PEN_TEST`. |
| `Processes` | list<[Process](shapes-3.md#process)> | no | length 0..100 | The processes in a process lineage. Set when `AnalysisType` is `PROCESS_LINEAGE`. |
| `AccountAnalysis` | [InvestigationAccountAnalysis](shapes-4.md#investigationaccountanalysis) | no |  | An analysis of the findings in an account over time. Set when `AnalysisType` is `TREND` or `BASELINE`. |
| `Indicators` | list<[InvestigationIndicator](shapes-2.md#investigationindicator)> | no | length 0..20 | The threat indicators associated with the analysis, such as an IP address, a domain, or a file hash. |

### Attack

- Kind: structure
- Contains a MITRE ATT&CK tactic and technique observed during an attack, with the findings that are associated with them.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Tactic` | [ThreatReference](shapes-4.md#threatreference) | no |  | The MITRE ATT&CK tactic. |
| `Technique` | [ThreatReference](shapes-4.md#threatreference) | no |  | The MITRE ATT&CK technique. |
| `Findings` | list<[FindingReference](shapes-1.md#findingreference)> | no | length ..100 | The findings associated with the tactic and technique. |
| `Version` | string | no |  | The version of the attack framework that the tactic and technique classification uses. |

### AttackPhase

- Kind: structure
- Contains information about one phase of an attack.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Phase` | [AttackPhaseName](shapes-1.md#attackphasename) | no |  | The MITRE ATT&CK tactic of the phase. Possible values are `Reconnaissance`, `Resource Development`, `Initial Access`, `Execution`, `Persistence`, `Privilege Escalation`, `Defense Evasion`, `Credential Access`, `Discovery`, `Lateral Movement`, `Collection`, `Command and Control`, `Exfiltration`, and `Impact`. |
| `Description` | string | no |  | A description of the activity in this phase. |
| `Attacks` | list<[Attack](shapes-4.md#attack)> | no | length ..25 | The MITRE ATT&CK tactics and techniques observed in this phase, with the findings that are associated with them. |

### Container

- Kind: structure
- Details of a container.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContainerRuntime` | string | no |  | The container runtime (such as, Docker or containerd) used to run the container. |
| `Id` | string | no |  | Container ID. |
| `Name` | string | no |  | Container name. |
| `Image` | string | no |  | Container image. |
| `ImagePrefix` | string | no |  | Part of the image name before the last slash. For example, imagePrefix for public.ecr.aws/amazonlinux/amazonlinux:latest would be public.ecr.aws/amazonlinux. If the image name is relative and does not have a slash, this field is empty. |
| `VolumeMounts` | list<[VolumeMount](shapes-4.md#volumemount)> | no |  | Container volume mounts. |
| `SecurityContext` | [SecurityContext](shapes-4.md#securitycontext) | no |  | Container security context. |

### CorrelatedFinding

- Kind: structure
- Contains information about a group of correlated findings that have the same finding type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FindingType` | string | no | length 1..100 | The finding type of the group. |
| `Count` | long | no | range 0.. | The number of correlated findings of this type. This value can be greater than the number of IDs in `FindingIds`. |
| `SeverityMax` | double | no | range 0..10 | The highest severity score among the findings in the group, from 0 to 10. |
| `CorrelationReasons` | list<[CorrelationReason](shapes-1.md#correlationreason)> | no | length 0..10 | The reasons why GuardDuty correlated the findings. Possible values are `HIGH_SEVERITY`, `SAME_RESOURCE`, and `SAME_BEHAVIOR`. A value can appear more than once. |
| `FindingIds` | list<string> | no | length 0..50 | A sample of the IDs of the findings in the group. |
| `SharedResources` | list<[SharedResource](shapes-4.md#sharedresource)> | no | length 0..20 | The resources that the findings in the group share with the investigated activity. |
| `SharedBehaviors` | list<[SharedBehavior](shapes-4.md#sharedbehavior)> | no | length 0..20 | The behaviors that the findings in the group share with the investigated activity. |

### Detection

- Kind: structure
- Contains information about the detected behavior.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Anomaly` | [Anomaly](shapes-3.md#anomaly) | no |  | The details about the anomalous activity that caused GuardDuty to generate the finding. |
| `Sequence` | [Sequence](shapes-4.md#sequence) | no |  | The details about the attack sequence. |

### Distribution

- Kind: structure
- Contains a breakdown of findings along a dimension, such as severity or finding type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Dimension` | [DistributionDimension](shapes-1.md#distributiondimension) | yes |  | The dimension of the breakdown. The value identifies the breakdown that the record describes: `SEVERITY` (`SeverityBreakdown`), `TYPE` (`FindingTypes` or `TopFindingTypes`), `RESOURCE` (`Resources`), `ATTACK_VECTOR` (`AttackVectors`), and `ARCHIVE` (`Archive`). |
| `TotalFindings` | long | no | range 0.. | The total number of findings in the breakdown. |
| `SeverityBreakdown` | [SeverityBreakdown](shapes-4.md#severitybreakdown) | no |  | The number of findings at each severity level. |
| `FindingTypes` | list<[TypeDistribution](shapes-4.md#typedistribution)> | no | length 0..50 | The findings broken down by finding type, with counts and percentages. |
| `TopFindingTypes` | list<[FindingTypeCount](shapes-2.md#findingtypecount)> | no | length ..50 | The finding types that have the most findings, with counts. |
| `Resources` | list<[ResourceDistribution](shapes-3.md#resourcedistribution)> | no | length 0..50 | The findings broken down by affected resource. |
| `AttackVectors` | list<[TacticCoverage](shapes-4.md#tacticcoverage)> | no | length ..20 | The findings broken down by MITRE ATT&CK tactic. |
| `Archive` | [ArchiveDistribution](shapes-1.md#archivedistribution) | no |  | The number and percentage of archived and unarchived findings. |

### EbsVolumeDetails

- Kind: structure
- Contains list of scanned and skipped EBS volumes with details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScannedVolumeDetails` | list<[VolumeDetail](shapes-4.md#volumedetail)> | no |  | List of EBS volumes that were scanned. |
| `SkippedVolumeDetails` | list<[VolumeDetail](shapes-4.md#volumedetail)> | no |  | List of EBS volumes that were skipped from the malware scan. |

### EbsVolumeScanDetails

- Kind: structure
- Contains details from the malware scan that created a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScanId` | string | no |  | Unique Id of the malware scan that generated the finding. |
| `ScanStartedAt` | timestamp | no |  | Returns the start date and time of the malware scan. |
| `ScanCompletedAt` | timestamp | no |  | Returns the completion date and time of the malware scan. |
| `TriggerFindingId` | string | no |  | GuardDuty finding ID that triggered a malware scan. |
| `Sources` | list<string> | no |  | Contains list of threat intelligence sources used to detect threats. |
| `ScanDetections` | [ScanDetections](shapes-4.md#scandetections) | no |  | Contains a complete view providing malware scan result details. |
| `ScanType` | [ScanType](shapes-4.md#scantype) | no |  | Specifies the scan type that invoked the malware scan. |

### Ec2NetworkInterface

- Kind: structure
- Contains information about the elastic network interface of the Amazon EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv6Addresses` | list<string> | no |  | A list of IPv6 addresses for the Amazon EC2 instance. |
| `PrivateIpAddresses` | list<[PrivateIpAddressDetails](shapes-3.md#privateipaddressdetails)> | no |  | Other private IP address information of the Amazon EC2 instance. |
| `PublicIp` | string | no |  | The public IP address of the Amazon EC2 instance. |
| `SecurityGroups` | list<[SecurityGroup](shapes-4.md#securitygroup)> | no |  | The security groups associated with the Amazon EC2 instance. |
| `SubNetId` | string | no |  | The subnet ID of the Amazon EC2 instance. |
| `VpcId` | string | no |  | The VPC ID of the Amazon EC2 instance. |

### EcsClusterDetails

- Kind: structure
- Contains information about the details of the ECS Cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the ECS Cluster. |
| `Arn` | string | no |  | The Amazon Resource Name (ARN) that identifies the cluster. |
| `Status` | string | no |  | The status of the ECS cluster. |
| `ActiveServicesCount` | integer | no |  | The number of services that are running on the cluster in an ACTIVE state. |
| `RegisteredContainerInstancesCount` | integer | no |  | The number of container instances registered into the cluster. |
| `RunningTasksCount` | integer | no |  | The number of tasks in the cluster that are in the RUNNING state. |
| `Tags` | list<[Tag](shapes-4.md#tag)> | no |  | The tags of the ECS Cluster. |
| `TaskDetails` | [EcsTaskDetails](shapes-4.md#ecstaskdetails) | no |  | Contains information about the details of the ECS Task. |

### EcsTaskDetails

- Kind: structure
- Contains information about the task in an ECS cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the task. |
| `DefinitionArn` | string | no |  | The ARN of the task definition that creates the task. |
| `Version` | string | no |  | The version counter for the task. |
| `TaskCreatedAt` | timestamp | no |  | The Unix timestamp for the time when the task was created. |
| `StartedAt` | timestamp | no |  | The Unix timestamp for the time when the task started. |
| `StartedBy` | string | no |  | Contains the tag specified when a task is started. |
| `Tags` | list<[Tag](shapes-4.md#tag)> | no |  | The tags of the ECS Task. |
| `Volumes` | list<[Volume](shapes-4.md#volume)> | no |  | The list of data volume definitions for the task. |
| `Containers` | list<[Container](shapes-4.md#container)> | no |  | The containers that's associated with the task. |
| `Group` | string | no |  | The name of the task group that's associated with the task. |
| `LaunchType` | string | no |  | A capacity on which the task is running. For example, `Fargate` and `EC2`. |

### EksClusterDetails

- Kind: structure
- Details about the EKS cluster involved in a Kubernetes finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | EKS cluster name. |
| `Arn` | string | no |  | EKS cluster ARN. |
| `VpcId` | string | no |  | The VPC ID to which the EKS cluster is attached. |
| `Status` | string | no |  | The EKS cluster status. |
| `Tags` | list<[Tag](shapes-4.md#tag)> | no |  | The EKS cluster tags. |
| `CreatedAt` | timestamp | no |  | The timestamp when the EKS cluster was created. |

### Evidence

- Kind: structure
- Contains information about the reason that the finding was generated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ThreatIntelligenceDetails` | list<[ThreatIntelligenceDetail](shapes-4.md#threatintelligencedetail)> | no |  | A list of threat intelligence details related to the evidence. |

### FindingStatistics

- Kind: structure
- Contains information about finding statistics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CountBySeverity` | map<string, integer> | no | deprecated: This parameter is deprecated. Please set GroupBy to 'SEVERITY' to return GroupedBySeverity instead. | Represents a list of map of severity to count statistics for a set of findings. |
| `GroupedByAccount` | list<[AccountStatistics](shapes-1.md#accountstatistics)> | no |  | Represents a list of map of accounts with a findings count associated with each account. |
| `GroupedByDate` | list<[DateStatistics](shapes-1.md#datestatistics)> | no |  | Represents a list of map of dates with a count of total findings generated on each date per severity level. |
| `GroupedByFindingType` | list<[FindingTypeStatistics](shapes-2.md#findingtypestatistics)> | no |  | Represents a list of map of finding types with a count of total findings generated for each type.<br>Based on the `orderBy` parameter, this request returns either the most occurring finding types or the least occurring finding types. If the `orderBy` parameter is `ASC`, this will represent the least occurring finding types in your account; otherwise, this will represent the most occurring finding types. The default value of `orderBy` is `DESC`. |
| `GroupedByResource` | list<[ResourceStatistics](shapes-3.md#resourcestatistics)> | no |  | Represents a list of map of top resources with a count of total findings. |
| `GroupedBySeverity` | list<[SeverityStatistics](shapes-4.md#severitystatistics)> | no |  | Represents a list of map of total findings for each severity level. |

### FindingsSummary

- Kind: structure
- Contains a summary of findings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TotalFindings` | integer | no |  | The total number of findings. |
| `SeverityBreakdown` | [SeverityBreakdown](shapes-4.md#severitybreakdown) | no |  | The number of findings at each severity level. |
| `TopFindingTypes` | list<[FindingTypeCount](shapes-2.md#findingtypecount)> | no | length ..50 | The finding types that have the most findings, with counts. |
| `ByTimeWindow` | list<[TimeWindowGroup](shapes-4.md#timewindowgroup)> | no | length ..100 | The number of findings in each time window. |

### GetMalwareScanResultDetails

- Kind: structure
- Contains information about the results of the malware scan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScanResultStatus` | [ScanResultStatus](shapes-3.md#scanresultstatus) | no |  | Status indicating whether threats were found for a completed scan. |
| `SkippedFileCount` | long | no | range 0.. | The total number of files that were skipped during the scan. |
| `FailedFileCount` | long | no | range 0.. | The total number of files that failed to be scanned. |
| `ThreatFoundFileCount` | long | no | range 0.. | The total number of files in which threats were detected. |
| `TotalFileCount` | long | no | range 0.. | The total number of files that were processed during the scan. |
| `TotalBytes` | long | no | range 0.. | The total number of bytes that were scanned. |
| `UniqueThreatCount` | long | no | range 0.. | The total number of unique threats that were detected during the scan. |
| `Threats` | list<[ScanResultThreat](shapes-3.md#scanresultthreat)> | no |  | The threats that were detected during the malware scan. |

### InstanceDetails

- Kind: structure
- Contains information about the details of an instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZone` | string | no |  | The Availability Zone of the EC2 instance. |
| `IamInstanceProfile` | [IamInstanceProfile](shapes-2.md#iaminstanceprofile) | no |  | The profile information of the EC2 instance. |
| `ImageDescription` | string | no |  | The image description of the EC2 instance. |
| `ImageId` | string | no |  | The image ID of the EC2 instance. |
| `InstanceId` | string | no |  | The ID of the EC2 instance. |
| `InstanceState` | string | no |  | The state of the EC2 instance. |
| `InstanceType` | string | no |  | The type of the EC2 instance. |
| `OutpostArn` | string | no |  | The Amazon Resource Name (ARN) of the Amazon Web Services Outpost. Only applicable to Amazon Web Services Outposts instances. |
| `LaunchTime` | string | no |  | The launch time of the EC2 instance. |
| `NetworkInterfaces` | list<[NetworkInterface](shapes-4.md#networkinterface)> | no |  | The elastic network interface information of the EC2 instance. |
| `Platform` | string | no |  | The platform of the EC2 instance. |
| `ProductCodes` | list<[ProductCode](shapes-3.md#productcode)> | no |  | The product code of the EC2 instance. |
| `Tags` | list<[Tag](shapes-4.md#tag)> | no |  | The tags of the EC2 instance. |

### Investigation

- Kind: structure
- Contains the details and results of a GuardDuty investigation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InvestigationId` | string | yes | length 1..64; pattern `^[a-fA-F0-9\-]+$` | The unique identifier of the investigation. |
| `Status` | [InvestigationStatus](shapes-2.md#investigationstatus) | yes | length 1..300 | The current status of the investigation. Possible values are `RUNNING`, `COMPLETED`, and `FAILED`. |
| `TriggerPrompt` | string | yes | length 1..2048 | The natural-language prompt that initiated this investigation. |
| `TriggeredBy` | string | yes | length 0..256 | The account that initiated the investigation. |
| `Metadata` | [InvestigationMetadata](shapes-3.md#investigationmetadata) | no |  | Metadata about the product and version that produced the investigation. |
| `Cloud` | [CloudDetails](shapes-1.md#clouddetails) | no |  | Details about the cloud environment in which the investigation was performed, including the provider, region, and account. |
| `RiskLevel` | [RiskLevel](shapes-3.md#risklevel) | no | length 1..300 | The assessed risk level of the investigated threat. Possible values are `Info`, `Low`, `Medium`, `High`, and `Critical`. |
| `Risk` | string | no | length 0..1024 | A human-readable description of the assessed risk. |
| `Confidence` | [Confidence](shapes-1.md#confidence) | no | length 1..50 | The confidence level of the investigation's assessment. Possible values are `Unknown`, `Low`, `Medium`, and `High`. |
| `Summary` | string | no | length 0..262144 | A summary of the investigation results as text, up to 262,144 characters. Returned only when the investigation status is `COMPLETED`. When you set `SummaryFormat` to `STRUCTURED`, the summary is returned in `SummaryData` instead, unless it isn't available in a structured form, in which case it's returned in this field. |
| `SummaryData` | [InvestigationSummaryData](shapes-4.md#investigationsummarydata) | no |  | A structured summary of the investigation results. GuardDuty returns this field only when you set `SummaryFormat` to `STRUCTURED`, the investigation status is `COMPLETED`, and the summary is available in a structured form. When this field is returned, `Summary` isn't returned. |
| `Scope` | [InvestigationScope](shapes-3.md#investigationscope) | no |  | Information about what the investigation analyzed, including the investigation type, the finding, account, or organization that was analyzed, and, for `ACCOUNT` and `ORGANIZATION` investigations, the time window over which the investigation queried data. Returned only when the investigation status is `COMPLETED`. |
| `StartTime` | timestamp | no |  | The timestamp at which the investigation started. |
| `EndTime` | timestamp | no |  | The timestamp at which the investigation completed. |
| `Error` | string | no | length 0..2048 | Details about the error if the investigation status is `FAILED`. |

### InvestigationAccountAnalysis

- Kind: structure
- Contains an analysis of the findings in an account. Either `Trend` or `Baseline` is set, depending on the `AnalysisType` of the record.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Trend` | [Trend](shapes-4.md#trend) | no |  | The trend of findings over time. Set when `AnalysisType` is `TREND`. |
| `Baseline` | [Baseline](shapes-2.md#baseline) | no |  | A comparison of findings against normal behavior. Set when `AnalysisType` is `BASELINE`. |

### InvestigationRecord

- Kind: structure
- Contains information about one step in the reasoning that GuardDuty followed during an investigation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecordId` | string | yes | length 1..64 | The unique identifier of the record. |
| `Type` | [RecordType](shapes-3.md#recordtype) | yes |  | The type of the record. Possible values:<br>- `UPDATE` – A progress milestone, such as the request that started the investigation or a response from GuardDuty.<br>- `FETCH` – Data that GuardDuty retrieved for the investigation, such as a finding, a detector configuration, or a list of your member accounts. The record includes what GuardDuty requested and what it received.<br>- `OBSERVATION` – A fact that GuardDuty noted about your environment, such as the affected resource, the activity on that resource, or your detection coverage.<br>- `ANALYSIS` – An assessment that GuardDuty derived from the data, such as a threat assessment, a comparison against normal behavior, or a process lineage.<br>- `METADATA` – Operational details about the investigation itself, such as how long the investigation took. |
| `Title` | string | yes | length 0..1024 | A short title that describes the step. |
| `Narrative` | string | no | length 0..4096 | A plain-text explanation of the step. A narrative can span several paragraphs. Not every record includes a narrative. |
| `CreatedAt` | timestamp | yes |  | The timestamp at which GuardDuty created the record. |
| `SupportingData` | [SupportingData](shapes-4.md#supportingdata) | no |  | The structured details for the step. The member that is set matches the record type. `UPDATE` records never include supporting data, and records of other types don't always include it. |

### InvestigationSummaryData

- Kind: structure
- Contains the structured summary of a GuardDuty investigation. The fields that are present depend on the investigation type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FindingType` | string | no |  | For a `FINDING` investigation, the type of the finding that the investigation analyzed. |
| `ThreatAssessment` | [ThreatAssessment](shapes-4.md#threatassessment) | no |  | For a `FINDING` investigation, an assessment of the threat, including how the attack progressed. |
| `Countermeasures` | list<[Countermeasure](shapes-2.md#countermeasure)> | no | length ..20 | For a `FINDING` investigation, actions that you can take to respond to the threat, grouped by defensive tactic. |
| `AccountAnalysis` | [AccountAnalysis](shapes-4.md#accountanalysis) | no |  | For an `ACCOUNT` investigation, an analysis of the findings in the investigated account. |
| `OrganizationAnalysis` | [OrganizationAnalysis](shapes-4.md#organizationanalysis) | no |  | For an `ORGANIZATION` investigation, an analysis of the findings across the organization. |
| `KeyObservations` | [KeyObservations](shapes-2.md#keyobservations) | no |  | The key observations of the investigation. |
| `Recommendations` | list<[Recommendation](shapes-3.md#recommendation)> | no | length ..25 | For an `ACCOUNT` or `ORGANIZATION` investigation, the recommended actions. |

### InvestigationThreatAssessment

- Kind: structure
- Contains a threat assessment. The members that are set depend on the `AnalysisType` of the record.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Reputation` | [Reputation](shapes-3.md#reputation) | no |  | Reputation information about a threat indicator. Set when `AnalysisType` is `REPUTATION`. |
| `ThreatConfidence` | [ThreatConfidence](shapes-4.md#threatconfidence) | no |  | The confidence in the threat assessment. Possible values are `VERY_HIGH`, `HIGH`, `MEDIUM`, and `LOW`. |
| `Classification` | string | no | length 0..4096 | The classification of the threat. |
| `Assessment` | string | no | length 0..4096 | The assessment of the threat. |
| `AuthenticationContext` | string | no | length 0..4096 | Context about how the identity involved in the activity authenticated. |
| `RdsControlPlaneActivity` | string | no | length 0..4096 | An assessment of Amazon RDS control plane activity that is related to the threat. |
| `IpAccountActivity` | string | no | length 0..4096 | An assessment of the activity from the IP address in the account. |
| `CredentialCompromise` | string | no | length 0..4096 | An assessment of whether credentials were compromised. |

### KubernetesDetails

- Kind: structure
- Details about Kubernetes resources such as a Kubernetes user or workload resource involved in a Kubernetes finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KubernetesUserDetails` | [KubernetesUserDetails](shapes-2.md#kubernetesuserdetails) | no |  | Details about the Kubernetes user involved in a Kubernetes finding. |
| `KubernetesWorkloadDetails` | [KubernetesWorkloadDetails](shapes-4.md#kubernetesworkloaddetails) | no |  | Details about the Kubernetes workload involved in a Kubernetes finding. |

### KubernetesWorkloadDetails

- Kind: structure
- Details about the Kubernetes workload involved in a Kubernetes finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | Kubernetes workload name. |
| `Type` | string | no |  | Kubernetes workload type (e.g. Pod, Deployment, etc.). |
| `Uid` | string | no |  | Kubernetes workload ID. |
| `Namespace` | string | no |  | Kubernetes namespace that the workload is part of. |
| `HostNetwork` | boolean | no |  | Whether the hostNetwork flag is enabled for the pods included in the workload. |
| `ServiceAccountName` | string | no |  | The service account name that is associated with a Kubernetes workload. |
| `Containers` | list<[Container](shapes-4.md#container)> | no |  | Containers running as part of the Kubernetes workload. |
| `Volumes` | list<[Volume](shapes-4.md#volume)> | no |  | Volumes used by the Kubernetes workload. |
| `HostIPC` | boolean | no |  | Whether the host IPC flag is enabled for the pods in the workload. |
| `HostPID` | boolean | no |  | Whether the host PID flag is enabled for the pods in the workload. |

### MalwareProtectionFindingsScanConfiguration

- Kind: structure
- Contains finding configuration details about the malware scan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TriggerType` | [TriggerType](shapes-4.md#triggertype) | no |  | The event that triggered the malware scan. |
| `IncrementalScanDetails` | [IncrementalScanDetails](shapes-2.md#incrementalscandetails) | no |  |  |

### MalwareScanDetails

- Kind: structure
- Information about the malware scan that generated a GuardDuty finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Threats` | list<[Threat](shapes-4.md#threat)> | no |  | Information about the detected threats associated with the generated GuardDuty finding. |
| `ScanId` | string | no |  | The unique identifier for the malware scan. |
| `ScanType` | [MalwareProtectionScanType](shapes-2.md#malwareprotectionscantype) | no |  | The type of malware scan performed. |
| `ScanCategory` | [ScanCategory](shapes-3.md#scancategory) | no |  | The category of the malware scan. |
| `ScanConfiguration` | [MalwareProtectionFindingsScanConfiguration](shapes-4.md#malwareprotectionfindingsscanconfiguration) | no |  | The configuration settings used for the malware scan. |
| `UniqueThreatCount` | integer | no |  | The number of unique malware threats detected during the scan. |

### NetworkInterface

- Kind: structure
- Contains information about the elastic network interface of the EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Ipv6Addresses` | list<string> | no |  | A list of IPv6 addresses for the EC2 instance. |
| `NetworkInterfaceId` | string | no |  | The ID of the network interface. |
| `PrivateDnsName` | string | no |  | The private DNS name of the EC2 instance. |
| `PrivateIpAddress` | string | no | sensitive | The private IP address of the EC2 instance. |
| `PrivateIpAddresses` | list<[PrivateIpAddressDetails](shapes-3.md#privateipaddressdetails)> | no |  | Other private IP address information of the EC2 instance. |
| `PublicDnsName` | string | no |  | The public DNS name of the EC2 instance. |
| `PublicIp` | string | no |  | The public IP address of the EC2 instance. |
| `SecurityGroups` | list<[SecurityGroup](shapes-4.md#securitygroup)> | no |  | The security groups associated with the EC2 instance. |
| `SubnetId` | string | no |  | The subnet ID of the EC2 instance. |
| `VpcId` | string | no |  | The VPC ID of the EC2 instance. |

### ObservationRecord

- Kind: structure
- Contains a fact that GuardDuty noted about your environment during an investigation, such as the affected resource, the activity on that resource, or your detection coverage. The record contains at most one of the payload members, the one that matches `ObservationType`. `Indicators` can accompany any observation type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObservationType` | [ObservationType](shapes-2.md#observationtype) | yes |  | The kind of observation. The value identifies the payload member that can be set: `FINDING_DETAIL` (`FindingDetail`), `RESOURCE` (`Resource`), `NETWORK_ACTIVITY` (`NetworkActivity`), `RDS_LOGIN_ACTIVITY` (`RdsLoginActivity`), `S3_ACTIVITY` (`S3Activity`), `KUBERNETES_ACTIVITY` (`KubernetesActivity`), `MALWARE_SCAN` (`MalwareScan`), `RELATED_FINDINGS` (`RelatedFindings`), `DETECTION_COVERAGE` (`DetectionCoverage`), `ACCOUNT_OVERVIEW` (`AccountOverview`), `RECOMMENDATION` (`Recommendations`), `RUNTIME_SIGNALS` (`RuntimeSignals`), `DISTRIBUTION` (`Distribution`), and `REPRESENTATIVE_RESOURCE` (`RepresentativeResources`). |
| `FindingDetail` | [FindingDetail](shapes-1.md#findingdetail) | no |  | Details about a GuardDuty finding. Set when `ObservationType` is `FINDING_DETAIL`. |
| `Resource` | [InvestigationResource](shapes-3.md#investigationresource) | no |  | Details about an affected resource. Set when `ObservationType` is `RESOURCE`. |
| `NetworkActivity` | [NetworkActivity](shapes-2.md#networkactivity) | no |  | Details about network activity. Set when `ObservationType` is `NETWORK_ACTIVITY`. |
| `RdsLoginActivity` | [RdsLoginActivity](shapes-3.md#rdsloginactivity) | no |  | Details about login activity on an Amazon RDS database. Set when `ObservationType` is `RDS_LOGIN_ACTIVITY`. |
| `S3Activity` | [S3Activity](shapes-3.md#s3activity) | no |  | Details about Amazon S3 activity. Set when `ObservationType` is `S3_ACTIVITY`. |
| `KubernetesActivity` | [KubernetesActivity](shapes-2.md#kubernetesactivity) | no |  | Details about Kubernetes activity. Set when `ObservationType` is `KUBERNETES_ACTIVITY`. |
| `MalwareScan` | [InvestigationMalwareScan](shapes-3.md#investigationmalwarescan) | no |  | Details about a malware scan. Set when `ObservationType` is `MALWARE_SCAN`. |
| `RelatedFindings` | [RelatedFindings](shapes-4.md#relatedfindings) | no |  | Details about findings that are related to the investigated activity. Set when `ObservationType` is `RELATED_FINDINGS`. |
| `DetectionCoverage` | [DetectionCoverage](shapes-3.md#detectioncoverage) | no |  | Details about your detection coverage. Set when `ObservationType` is `DETECTION_COVERAGE`. |
| `AccountOverview` | [AccountOverview](shapes-3.md#accountoverview) | no |  | Overview information about an account. Set when `ObservationType` is `ACCOUNT_OVERVIEW`. |
| `Recommendations` | list<[Recommendation](shapes-3.md#recommendation)> | no | length ..25 | Recommended actions. Set when `ObservationType` is `RECOMMENDATION`. |
| `RuntimeSignals` | [RuntimeSignals](shapes-4.md#runtimesignals) | no |  | A summary of runtime signals. Set when `ObservationType` is `RUNTIME_SIGNALS`. |
| `Distribution` | [Distribution](shapes-4.md#distribution) | no |  | A breakdown of findings along one dimension. Set when `ObservationType` is `DISTRIBUTION`. |
| `RepresentativeResources` | list<[RepresentativeFinding](shapes-3.md#representativefinding)> | no | length 0..20 | Representative findings for the affected resources, one finding for each resource. Set when `ObservationType` is `REPRESENTATIVE_RESOURCE`. |
| `Indicators` | list<[InvestigationIndicator](shapes-2.md#investigationindicator)> | no | length 0..20 | The threat indicators associated with the observation, such as an IP address, a domain, or a file hash. |

### ObservedFindingType

- Kind: structure
- Contains information about a finding type that GuardDuty observed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FindingType` | string | no | length 1..100 | The finding type. |
| `Count` | long | no | range 0.. | The number of findings of this type. |
| `SeverityMax` | double | no | range 0..10 | The highest severity score among the findings of this type, from 0 to 10. |
| `SharedResources` | list<[SharedResource](shapes-4.md#sharedresource)> | no | length 0..20 | The resources that the findings of this type share with the investigated activity. |

### OrganizationAnalysis

- Kind: structure
- Contains an analysis of the findings across an organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FindingsSummary` | [OrganizationFindingsSummary](shapes-4.md#organizationfindingssummary) | no |  | A summary of the findings across the organization. |
| `AccountBreakdown` | list<[AccountSummary](shapes-1.md#accountsummary)> | no | length ..20 | The accounts in the organization that have findings, with the number of findings in each. |

### OrganizationFindingsSummary

- Kind: structure
- Contains a summary of findings across an organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TotalFindings` | integer | no |  | The total number of findings across the organization. |
| `SeverityBreakdown` | [SeverityBreakdown](shapes-4.md#severitybreakdown) | no |  | The number of findings at each severity level across the organization. |
| `TopFindingTypes` | list<[FindingTypeCount](shapes-2.md#findingtypecount)> | no | length ..50 | The finding types that have the most findings, with counts. |
| `ByTimeWindow` | list<[TimeWindowGroup](shapes-4.md#timewindowgroup)> | no | length ..100 | The number of findings in each time window. |
| `TotalAccountCount` | integer | no |  | The total number of accounts in the organization. |
| `AffectedAccountCount` | integer | no |  | The number of accounts that have findings. |

### RdsDbInstanceDetails

- Kind: structure
- Contains information about the resource type `RDSDBInstance` involved in a GuardDuty finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DbInstanceIdentifier` | string | no |  | The identifier associated to the database instance that was involved in the finding. |
| `Engine` | string | no |  | The database engine of the database instance involved in the finding. |
| `EngineVersion` | string | no |  | The version of the database engine that was involved in the finding. |
| `DbClusterIdentifier` | string | no |  | The identifier of the database cluster that contains the database instance ID involved in the finding. |
| `DbInstanceArn` | string | no |  | The Amazon Resource Name (ARN) that identifies the database instance involved in the finding. |
| `DbiResourceId` | string | no |  | The unique ID of the database resource involved in the activity that prompted GuardDuty to generate the finding. |
| `Tags` | list<[Tag](shapes-4.md#tag)> | no |  | Information about the tag key-value pairs. |

### RdsLimitlessDbDetails

- Kind: structure
- Contains information about the resource type `RDSLimitlessDB` that is involved in a GuardDuty finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DbShardGroupIdentifier` | string | no |  | The name associated with the Limitless DB shard group. |
| `DbShardGroupResourceId` | string | no |  | The resource identifier of the DB shard group within the Limitless Database. |
| `DbShardGroupArn` | string | no |  | The Amazon Resource Name (ARN) that identifies the DB shard group. |
| `Engine` | string | no |  | The database engine of the database instance involved in the finding. |
| `EngineVersion` | string | no |  | The version of the database engine. |
| `DbClusterIdentifier` | string | no |  | The name of the database cluster that is a part of the Limitless Database. |
| `Tags` | list<[Tag](shapes-4.md#tag)> | no |  | Information about the tag key-value pair. |

### RelatedFindings

- Kind: structure
- Contains information about findings that are related to the investigated activity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Correlated` | list<[CorrelatedFinding](shapes-4.md#correlatedfinding)> | no | length 0..8 | The findings that GuardDuty correlated with the investigated activity, grouped by finding type. |
| `Observed` | list<[ObservedFindingType](shapes-4.md#observedfindingtype)> | no | length 0..50 | Other finding types that GuardDuty observed, with counts. These entries don't include finding IDs. |

### ResourceData

- Kind: structure
- Contains information about the Amazon Web Services resource that is associated with the activity that prompted GuardDuty to generate a finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Bucket` | [S3Bucket](shapes-3.md#s3bucket) | no |  | Contains information about the Amazon S3 bucket. |
| `Ec2Instance` | [Ec2Instance](shapes-3.md#ec2instance) | no |  | Contains information about the Amazon EC2 instance. |
| `AccessKey` | [AccessKey](shapes-1.md#accesskey) | no |  | Contains information about the IAM access key details of a user that involved in the GuardDuty finding. |
| `Ec2NetworkInterface` | [Ec2NetworkInterface](shapes-4.md#ec2networkinterface) | no |  | Contains information about the elastic network interface of the Amazon EC2 instance. |
| `S3Object` | [S3Object](shapes-3.md#s3object) | no |  | Contains information about the Amazon S3 object. |
| `EksCluster` | [EksCluster](shapes-1.md#ekscluster) | no |  | Contains detailed information about the Amazon EKS cluster associated with the activity that prompted GuardDuty to generate a finding. |
| `KubernetesWorkload` | [KubernetesWorkload](shapes-2.md#kubernetesworkload) | no |  | Contains detailed information about the Kubernetes workload associated with the activity that prompted GuardDuty to generate a finding. |
| `Container` | [ContainerFindingResource](shapes-1.md#containerfindingresource) | no |  | Contains detailed information about the container associated with the activity that prompted GuardDuty to generate a finding. |
| `EcsCluster` | [EcsCluster](shapes-1.md#ecscluster) | no |  | Contains detailed information about the Amazon ECS cluster associated with the activity that prompted GuardDuty to generate a finding. |
| `EcsTask` | [EcsTask](shapes-1.md#ecstask) | no |  | Contains detailed information about the Amazon ECS task associated with the activity that prompted GuardDuty to generate a finding. |
| `IamInstanceProfile` | [IamInstanceProfileV2](shapes-2.md#iaminstanceprofilev2) | no |  | Contains detailed information about the IAM instance profile associated with the activity that prompted GuardDuty to generate a finding. |
| `AutoscalingAutoScalingGroup` | [AutoscalingAutoScalingGroup](shapes-1.md#autoscalingautoscalinggroup) | no |  | Contains detailed information about the Auto Scaling Group associated with the activity that prompted GuardDuty to generate a finding. |
| `Ec2LaunchTemplate` | [Ec2LaunchTemplate](shapes-1.md#ec2launchtemplate) | no |  | Contains detailed information about the EC2 launch template associated with the activity that prompted GuardDuty to generate a finding. |
| `Ec2Vpc` | [Ec2Vpc](shapes-1.md#ec2vpc) | no |  | Contains detailed information about the EC2 VPC associated with the activity that prompted GuardDuty to generate a finding. |
| `Ec2Image` | [Ec2Image](shapes-1.md#ec2image) | no |  | Contains detailed information about the EC2 Image associated with the activity that prompted GuardDuty to generate a finding. |
| `CloudformationStack` | [CloudformationStack](shapes-1.md#cloudformationstack) | no |  | Contains detailed information about the CloudFormation stack associated with the activity that prompted GuardDuty to generate a finding. |
| `BedrockGuardrail` | [BedrockGuardrailResource](shapes-2.md#bedrockguardrailresource) | no |  | Contains detailed information about the Amazon Bedrock guardrail associated with the activity that prompted GuardDuty to generate a finding. |

### ResourceV2

- Kind: structure
- Contains information about the Amazon Web Services resource that is associated with the GuardDuty finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Uid` | string | yes |  | The unique identifier of the resource. |
| `Name` | string | no |  | The name of the resource. |
| `AccountId` | string | no |  | The Amazon Web Services account ID to which the resource belongs. |
| `ResourceType` | [FindingResourceType](shapes-1.md#findingresourcetype) | yes |  | The type of the Amazon Web Services resource. |
| `Region` | string | no |  | The Amazon Web Services Region where the resource belongs. |
| `Service` | string | no |  | The Amazon Web Services service of the resource. |
| `CloudPartition` | string | no |  | The cloud partition within the Amazon Web Services Region to which the resource belongs. |
| `Tags` | list<[Tag](shapes-4.md#tag)> | no |  | Contains information about the tags associated with the resource. |
| `Data` | [ResourceData](shapes-4.md#resourcedata) | no |  | Contains information about the Amazon Web Services resource associated with the activity that prompted GuardDuty to generate a finding. |

### RuntimeSignals

- Kind: structure
- Contains a summary of runtime signals.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SignalGroups` | list<[SignalGroup](shapes-4.md#signalgroup)> | no | length 0..50 | The runtime signals, grouped by finding type. |
| `KeyObservation` | string | no | length 0..4096 | A key observation about the runtime signals. |

### S3BucketDetail

- Kind: structure
- Contains information on the S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the S3 bucket. |
| `Name` | string | no |  | The name of the S3 bucket. |
| `Type` | string | no |  | Describes whether the bucket is a source or destination bucket. |
| `CreatedAt` | timestamp | no |  | The date and time the bucket was created at. |
| `Owner` | [Owner](shapes-3.md#owner) | no |  | The owner of the S3 bucket. |
| `Tags` | list<[Tag](shapes-4.md#tag)> | no |  | All tags attached to the S3 bucket |
| `DefaultServerSideEncryption` | [DefaultServerSideEncryption](shapes-1.md#defaultserversideencryption) | no |  | Describes the server side encryption method used in the S3 bucket. |
| `PublicAccess` | [PublicAccess](shapes-3.md#publicaccess) | no |  | Describes the public access policies that apply to the S3 bucket. |
| `S3ObjectDetails` | list<[S3ObjectDetail](shapes-3.md#s3objectdetail)> | no |  | Information about the S3 object that was scanned. |

### Scan

- Kind: structure
- Contains information about malware scans associated with GuardDuty Malware Protection for EC2.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DetectorId` | string | no | length 1..300 | The unique ID of the detector that is associated with the request.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `AdminDetectorId` | string | no | length 1..300 | The unique detector ID of the administrator account that the request is associated with. If the account is an administrator, the `AdminDetectorId` will be the same as the one used for `DetectorId`.<br>To find the `detectorId` in the current Region, see the Settings page in the GuardDuty console, or run the [ListDetectors](https://docs.aws.amazon.com/guardduty/latest/APIReference/API_ListDetectors.html) API. |
| `ScanId` | string | no | length 1..200 | The unique scan ID associated with a scan entry. |
| `ScanStatus` | [ScanStatus](shapes-4.md#scanstatus) | no |  | An enum value representing possible scan statuses. |
| `FailureReason` | string | no | length 1..200 | Represents the reason for `FAILED` scan status. |
| `ScanStartTime` | timestamp | no |  | The timestamp of when the scan was triggered. |
| `ScanEndTime` | timestamp | no |  | The timestamp of when the scan was finished. |
| `TriggerDetails` | [TriggerDetails](shapes-4.md#triggerdetails) | no |  | Specifies the reason why the scan was initiated. |
| `ResourceDetails` | [ResourceDetails](shapes-3.md#resourcedetails) | no |  | Represents the resources that were scanned in the scan entry. |
| `ScanResultDetails` | [ScanResultDetails](shapes-3.md#scanresultdetails) | no |  | Represents the result of the scan. |
| `AccountId` | string | no | length 12..12 | The ID for the account that belongs to the scan. |
| `TotalBytes` | long | no | range 0.. | Represents total bytes that were scanned. |
| `FileCount` | long | no | range 0.. | Represents the number of files that were scanned. |
| `AttachedVolumes` | list<[VolumeDetail](shapes-4.md#volumedetail)> | no |  | List of volumes that were attached to the original instance to be scanned. |
| `ScanType` | [ScanType](shapes-4.md#scantype) | no |  | Specifies the scan type that invoked the malware scan. |

### ScanConfiguration

- Kind: structure
- Contains information about the configuration used for the malware scan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Role` | string | no | length 1..200 | Amazon Resource Name (ARN) of the IAM role that should contain the required permissions for the scan. |
| `TriggerDetails` | [TriggerDetails](shapes-4.md#triggerdetails) | no |  | Information about the entity that triggered the malware scan. |
| `IncrementalScanDetails` | [IncrementalScanDetails](shapes-2.md#incrementalscandetails) | no |  | Information about the incremental scan configuration, if applicable. |
| `RecoveryPoint` | [ScanConfigurationRecoveryPoint](shapes-3.md#scanconfigurationrecoverypoint) | no |  | Information about the recovery point configuration used for the scan, if applicable. |

### ScanDetections

- Kind: structure
- Contains a complete view providing malware scan result details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScannedItemCount` | [ScannedItemCount](shapes-4.md#scanneditemcount) | no |  | Total number of scanned files. |
| `ThreatsDetectedItemCount` | [ThreatsDetectedItemCount](shapes-4.md#threatsdetecteditemcount) | no |  | Total number of infected files. |
| `HighestSeverityThreatDetails` | [HighestSeverityThreatDetails](shapes-2.md#highestseveritythreatdetails) | no |  | Details of the highest severity threat detected during malware scan and number of infected files. |
| `ThreatDetectedByName` | [ThreatDetectedByName](shapes-4.md#threatdetectedbyname) | no |  | Contains details about identified threats organized by threat name. |

### ScanStatus

- Kind: enum

| Value | Description |
|---|---|
| `RUNNING` |  |
| `COMPLETED` |  |
| `FAILED` |  |
| `SKIPPED` |  |

### ScanStatusReason

- Kind: enum

| Value | Description |
|---|---|
| `ACCESS_DENIED` |  |
| `RESOURCE_NOT_FOUND` |  |
| `SNAPSHOT_SIZE_LIMIT_EXCEEDED` |  |
| `RESOURCE_UNAVAILABLE` |  |
| `INCONSISTENT_SOURCE` |  |
| `INCREMENTAL_NO_DIFFERENCE` |  |
| `NO_EBS_VOLUMES_FOUND` |  |
| `UNSUPPORTED_PRODUCT_CODE_TYPE` |  |
| `AMI_SNAPSHOT_LIMIT_EXCEEDED` |  |
| `UNRELATED_RESOURCES` |  |
| `BASE_RESOURCE_NOT_SCANNED` |  |
| `BASE_CREATED_AFTER_TARGET` |  |
| `UNSUPPORTED_FOR_INCREMENTAL` |  |
| `UNSUPPORTED_AMI` |  |
| `UNSUPPORTED_SNAPSHOT` |  |
| `UNSUPPORTED_COMPOSITE_RECOVERY_POINT` |  |
| `ALL_FILES_SKIPPED_OR_FAILED` |  |

### ScanThreatName

- Kind: structure
- Contains files infected with the given threat providing details of malware name and severity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the identified threat. |
| `Severity` | string | no |  | Severity of threat identified as part of the malware scan. |
| `ItemCount` | integer | no |  | Total number of files infected with given threat. |
| `FilePaths` | list<[ScanFilePath](shapes-3.md#scanfilepath)> | no |  | List of infected files in EBS volume with details. |

### ScanType

- Kind: enum

| Value | Description |
|---|---|
| `GUARDDUTY_INITIATED` |  |
| `ON_DEMAND` |  |

### ScannedItemCount

- Kind: structure
- Total number of scanned files.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TotalGb` | integer | no |  | Total GB of files scanned for malware. |
| `Files` | integer | no |  | Number of files scanned. |
| `Volumes` | integer | no |  | Total number of scanned volumes. |

### ScannedResource

- Kind: structure
- Contains information about a resource that was scanned as part of the malware scan operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ScannedResourceArn` | string | no | length 1..200 | Amazon Resource Name (ARN) of the scanned resource. |
| `ScannedResourceType` | [MalwareProtectionResourceType](shapes-2.md#malwareprotectionresourcetype) | no |  | The resource type of the scanned resource. |
| `ScannedResourceStatus` | [MalwareProtectionScanStatus](shapes-2.md#malwareprotectionscanstatus) | no |  | The status of the scanned resource. |
| `ScanStatusReason` | [ScanStatusReason](shapes-4.md#scanstatusreason) | no |  | The reason for the scan status of this particular resource, if applicable. |
| `ResourceDetails` | [ScannedResourceDetails](shapes-4.md#scannedresourcedetails) | no |  | Information about the scanned resource. |

### ScannedResourceDetails

- Kind: structure
- Contains additional information about a resource that was scanned.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EbsVolume` | [VolumeDetail](shapes-4.md#volumedetail) | no |  | Contains information about the EBS volume that was scanned. |
| `EbsSnapshot` | [EbsSnapshot](shapes-1.md#ebssnapshot) | no |  | Contains information about the EBS snapshot that was scanned. |

### SecurityContext

- Kind: structure
- Container security context.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Privileged` | boolean | no |  | Whether the container is privileged. |
| `AllowPrivilegeEscalation` | boolean | no |  | Whether or not a container or a Kubernetes pod is allowed to gain more privileges than its parent process. |

### SecurityGroup

- Kind: structure
- Contains information about the security groups associated with the EC2 instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GroupId` | string | no |  | The security group ID of the EC2 instance. |
| `GroupName` | string | no |  | The security group name of the EC2 instance. |

### Sequence

- Kind: structure
- Contains information about the GuardDuty attack sequence finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Uid` | string | yes |  | Unique identifier of the attack sequence. |
| `Description` | string | yes | length 0..4096 | Description of the attack sequence. |
| `Actors` | list<[Actor](shapes-4.md#actor)> | no | length 0..400 | Contains information about the actors involved in the attack sequence. |
| `Resources` | list<[ResourceV2](shapes-4.md#resourcev2)> | no | length 0..400 | Contains information about the resources involved in the attack sequence. |
| `Endpoints` | list<[NetworkEndpoint](shapes-2.md#networkendpoint)> | no | length 0..400 | Contains information about the network endpoints that were used in the attack sequence. |
| `Signals` | list<[Signal](shapes-4.md#signal)> | yes | length 1..100 | Contains information about the signals involved in the attack sequence. |
| `SequenceIndicators` | list<[Indicator](shapes-2.md#indicator)> | no | length 0..400 | Contains information about the indicators observed in the attack sequence. |
| `AdditionalSequenceTypes` | list<string> | no |  | Additional types of sequences that may be associated with the attack sequence finding, providing further context about the nature of the detected threat. |

### Service

- Kind: structure
- Contains additional information about the generated finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [Action](shapes-3.md#action) | no |  | Information about the activity that is described in a finding. |
| `Evidence` | [Evidence](shapes-4.md#evidence) | no |  | An evidence object associated with the service. |
| `Archived` | boolean | no |  | Indicates whether this finding is archived. |
| `Count` | integer | no |  | The total count of the occurrences of this finding type. |
| `DetectorId` | string | no | length 1..300 | The detector ID for the GuardDuty service. |
| `EventFirstSeen` | string | no |  | The first-seen timestamp of the activity that prompted GuardDuty to generate this finding. |
| `EventLastSeen` | string | no |  | The last-seen timestamp of the activity that prompted GuardDuty to generate this finding. |
| `ResourceRole` | string | no |  | The resource role information for this finding. |
| `ServiceName` | string | no |  | The name of the Amazon Web Services service (GuardDuty) that generated a finding. |
| `UserFeedback` | string | no |  | Feedback that was submitted about the finding. |
| `AdditionalInfo` | [ServiceAdditionalInfo](shapes-4.md#serviceadditionalinfo) | no |  | Contains additional information about the generated finding. |
| `FeatureName` | string | no |  | The name of the feature that generated a finding. |
| `EbsVolumeScanDetails` | [EbsVolumeScanDetails](shapes-4.md#ebsvolumescandetails) | no |  | Returns details from the malware scan that created a finding. |
| `RuntimeDetails` | [RuntimeDetails](shapes-3.md#runtimedetails) | no |  | Information about the process and any required context values for a specific finding |
| `Detection` | [Detection](shapes-4.md#detection) | no |  | Contains information about the detected unusual behavior. |
| `MalwareScanDetails` | [MalwareScanDetails](shapes-4.md#malwarescandetails) | no |  | Returns details from the malware scan that generated a GuardDuty finding. |

### ServiceAdditionalInfo

- Kind: structure
- Additional information about the generated finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | no |  | This field specifies the value of the additional information. |
| `Type` | string | no |  | Describes the type of the additional information. |

### Session

- Kind: structure
- Contains information about the authenticated session.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Uid` | string | no |  | The unique identifier of the session. |
| `MfaStatus` | [MfaStatus](shapes-2.md#mfastatus) | no |  | Indicates whether or not multi-factor authencation (MFA) was used during authentication.<br>In Amazon Web Services CloudTrail, you can find this value as `userIdentity.sessionContext.attributes.mfaAuthenticated`. |
| `CreatedTime` | timestamp | no |  | The timestamp for when the session was created.<br>In Amazon Web Services CloudTrail, you can find this value as `userIdentity.sessionContext.attributes.creationDate`. |
| `Issuer` | string | no |  | Identifier of the session issuer.<br>In Amazon Web Services CloudTrail, you can find this value as `userIdentity.sessionContext.sessionIssuer.arn`. |

### SeverityBreakdown

- Kind: structure
- Contains the number of findings at each severity level.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Critical` | integer | no |  | The number of findings that have Critical severity. |
| `High` | integer | no |  | The number of findings that have High severity. |
| `Medium` | integer | no |  | The number of findings that have Medium severity. |
| `Low` | integer | no |  | The number of findings that have Low severity. |
| `Info` | integer | no |  | The number of findings that have Info severity. |

### SeverityStatistics

- Kind: structure
- Information about severity level for each finding type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LastGeneratedAt` | timestamp | no |  | The timestamp at which a finding type for a specific severity was last generated. |
| `Severity` | double | no |  | The severity level associated with each finding type. |
| `TotalFindings` | integer | no |  | The total number of findings associated with this severity. |

### SharedBehavior

- Kind: structure
- Contains information about a behavior that related findings share.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Path` | string | no |  | The JSON path of the finding attribute that matched. |
| `Value` | string | no |  | The value that matched. |

### SharedResource

- Kind: structure
- Contains information about a resource that related findings share.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | string | no |  | The type of the resource. This value isn't limited to the resource types of `InvestigationResource`. |
| `Identifier` | string | no |  | The identifier of the resource. |

### Signal

- Kind: structure
- Contains information about the signals involved in the attack sequence.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Uid` | string | yes |  | The unique identifier of the signal. |
| `Type` | [SignalType](shapes-4.md#signaltype) | yes |  | The type of the signal used to identify an attack sequence.<br>Signals can be GuardDuty findings or activities observed in data sources that GuardDuty monitors. For more information, see [Foundational data sources](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_data-sources.html) in the Amazon GuardDuty User Guide.<br>A signal type can be one of the valid values listed in this API. Here are the related descriptions:<br>- `FINDING` - Individually generated GuardDuty finding.<br>- `CLOUD_TRAIL` - Activity observed from CloudTrail logs<br>- `S3_DATA_EVENTS` - Activity observed from CloudTrail data events for S3. Activities associated with this type will show up only when you have enabled GuardDuty S3 Protection feature in your account. For more information about S3 Protection and steps to enable it, see [S3 Protection](https://docs.aws.amazon.com/guardduty/latest/ug/s3-protection.html) in the Amazon GuardDuty User Guide. |
| `Description` | string | no | length 0..2000 | The description of the signal. |
| `Name` | string | yes |  | The name of the signal. For example, when signal type is `FINDING`, the signal name is the name of the finding. |
| `CreatedAt` | timestamp | yes |  | The timestamp when the first finding or activity related to this signal was observed. |
| `UpdatedAt` | timestamp | yes |  | The timestamp when this signal was last observed. |
| `FirstSeenAt` | timestamp | yes |  | The timestamp when the first finding or activity related to this signal was observed. |
| `LastSeenAt` | timestamp | yes |  | The timestamp when the last finding or activity related to this signal was observed. |
| `Severity` | double | no |  | The severity associated with the signal. For more information about severity, see [Findings severity levels](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_findings-severity.html) in the Amazon GuardDuty User Guide. |
| `Count` | integer | yes |  | The number of times this signal was observed. |
| `ResourceUids` | list<string> | no | length 0..400 | Information about the unique identifiers of the resources involved in the signal. |
| `ActorIds` | list<string> | no | length 0..400 | Information about the IDs of the threat actors involved in the signal. |
| `EndpointIds` | list<string> | no | length 0..400 | Information about the endpoint IDs associated with this signal. |
| `SignalIndicators` | list<[Indicator](shapes-2.md#indicator)> | no | length 0..400 | Contains information about the indicators associated with the signals. |
| `Activities` | list<[Activity](shapes-1.md#activity)> | no | length 0..100 | Contains information about the activities, such as API calls, that were observed for this signal. |

### SignalGroup

- Kind: structure
- Contains information about a group of runtime signals that have the same finding type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FindingType` | string | no | length 1..100 | The finding type of the group. |
| `Severity` | double | no | range 0..10 | The severity score of the signals in the group, from 0 to 10. |
| `Count` | long | no | range 0.. | The number of signals in the group. |

### SignalType

- Kind: enum

| Value | Description |
|---|---|
| `FINDING` |  |
| `CLOUD_TRAIL` |  |
| `S3_DATA_EVENTS` |  |
| `EKS_AUDIT_LOGS` |  |
| `FLOW_LOGS` |  |
| `DNS_LOGS` |  |
| `RUNTIME_MONITORING` |  |

### SortCriteria

- Kind: structure
- Contains information about the criteria used for sorting findings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttributeName` | string | no |  | Represents the finding attribute, such as `accountId`, that sorts the findings. |
| `OrderBy` | [OrderBy](shapes-2.md#orderby) | no |  | The order by which the sorted findings are to be displayed. |

### StartMalwareScanConfiguration

- Kind: structure
- Contains information about the configuration to be used for the malware scan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Role` | string | yes | length 1..200 | Amazon Resource Name (ARN) of the IAM role that is used for scanning the resource. |
| `IncrementalScanDetails` | [IncrementalScanDetails](shapes-2.md#incrementalscandetails) | no |  | Contains information about the incremental scan configuration. When specified, the scan will only process changes since the baseline resource. |
| `RecoveryPoint` | [RecoveryPoint](shapes-3.md#recoverypoint) | no |  | Contains information about the recovery point configuration for the requested scan. |

### SummaryFormat

- Kind: enum

| Value | Description |
|---|---|
| `STRING` |  |
| `STRUCTURED` |  |

### SupportingData

- Kind: union
- Contains the structured details for an investigation record. Only the member that matches the record type is set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Fetch` | [FetchRecord](shapes-2.md#fetchrecord) | no |  | Details about data that GuardDuty retrieved. Set for `FETCH` records. |
| `Analysis` | [AnalysisRecord](shapes-4.md#analysisrecord) | no |  | Details about an assessment that GuardDuty derived from the data. Set for `ANALYSIS` records. |
| `Observation` | [ObservationRecord](shapes-4.md#observationrecord) | no |  | Details about a fact that GuardDuty noted about your environment. Set for `OBSERVATION` records. |
| `Metadata` | [MetadataRecord](shapes-2.md#metadatarecord) | no |  | Operational details about the investigation. Set for `METADATA` records. |

### TacticCoverage

- Kind: structure
- Contains information about the findings associated with a MITRE ATT&CK tactic.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Phase` | [AttackPhaseName](shapes-1.md#attackphasename) | no |  | The name of the tactic. Possible values are `Reconnaissance`, `Resource Development`, `Initial Access`, `Execution`, `Persistence`, `Privilege Escalation`, `Defense Evasion`, `Credential Access`, `Discovery`, `Lateral Movement`, `Collection`, `Command and Control`, `Exfiltration`, and `Impact`. |
| `FindingCount` | integer | no |  | The number of findings associated with the tactic. |
| `FindingTypes` | list<string> | no | length ..50 | The finding types associated with the tactic. |
| `Techniques` | list<[TechniqueCoverage](shapes-4.md#techniquecoverage)> | no | length ..50 | The MITRE ATT&CK techniques within the tactic that are associated with findings. |

### Tag

- Kind: structure
- Contains information about a tag key-value pair.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no |  | Describes the key associated with the tag. |
| `Value` | string | no |  | Describes the value associated with the tag key. |

### TechniqueCoverage

- Kind: structure
- Contains information about the findings associated with a MITRE ATT&CK technique.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Technique` | [ThreatReference](shapes-4.md#threatreference) | no |  | The technique. |
| `FindingCount` | integer | no |  | The number of findings associated with the technique. |
| `FindingTypes` | list<string> | no | length ..50 | The finding types associated with the technique. |

### Threat

- Kind: structure
- Information about the detected threats associated with the generated finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | Name of the detected threat that caused GuardDuty to generate this finding. |
| `Source` | string | no |  | Source of the threat that generated this finding. |
| `ItemPaths` | list<[ItemPath](shapes-2.md#itempath)> | no |  | Information about the nested item path and hash of the protected resource. |
| `Count` | long | no |  | The number of occurrences of this specific threat detected during the scan. |
| `Hash` | string | no |  | The hash identifier of the detected malware threat. |
| `ItemDetails` | list<[ItemDetails](shapes-2.md#itemdetails)> | no |  | Detailed information about the detected malware threat. |

### ThreatAssessment

- Kind: structure
- Contains an assessment of the threat that a `FINDING` investigation identified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AttackProgression` | list<[AttackPhase](shapes-4.md#attackphase)> | no | length ..20 | The phases of the attack, in terms of MITRE ATT&CK tactics. |
| `ThreatActorProfile` | string | no |  | A description of the likely threat actor. |

### ThreatConfidence

- Kind: enum

| Value | Description |
|---|---|
| `VERY_HIGH` |  |
| `HIGH` |  |
| `MEDIUM` |  |
| `LOW` |  |

### ThreatDetectedByName

- Kind: structure
- Contains details about identified threats organized by threat name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ItemCount` | integer | no |  | Total number of infected files identified. |
| `UniqueThreatNameCount` | integer | no |  | Total number of unique threats by name identified, as part of the malware scan. |
| `Shortened` | boolean | no |  | Flag to determine if the finding contains every single infected file-path and/or every threat. |
| `ThreatNames` | list<[ScanThreatName](shapes-4.md#scanthreatname)> | no |  | List of identified threats with details, organized by threat name. |

### ThreatEntitySetFormat

- Kind: enum

| Value | Description |
|---|---|
| `TXT` |  |
| `STIX` |  |
| `OTX_CSV` |  |
| `ALIEN_VAULT` |  |
| `PROOF_POINT` |  |
| `FIRE_EYE` |  |

### ThreatEntitySetStatus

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

### ThreatIntelSetFormat

- Kind: enum

| Value | Description |
|---|---|
| `TXT` |  |
| `STIX` |  |
| `OTX_CSV` |  |
| `ALIEN_VAULT` |  |
| `PROOF_POINT` |  |
| `FIRE_EYE` |  |

### ThreatIntelSetStatus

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

### ThreatIntelligenceDetail

- Kind: structure
- An instance of a threat intelligence detail that constitutes evidence for the finding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ThreatListName` | string | no |  | The name of the threat intelligence list that triggered the finding. |
| `ThreatNames` | list<string> | no |  | A list of names of the threats in the threat intelligence list that triggered the finding. |
| `ThreatFileSha256` | string | no |  | SHA256 of the file that generated the finding. |

### ThreatReference

- Kind: structure
- Contains a reference to a MITRE ATT&CK tactic or technique.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | The name of the tactic or technique. |
| `Uid` | string | no | pattern `^(TA\|T)\d{4}(\.\d{3})?$` | The MITRE ATT&CK identifier of the tactic or technique, such as `TA0002` or `T1059.004`. |

### ThreatsDetectedItemCount

- Kind: structure
- Contains total number of infected files.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Files` | integer | no |  | Total number of infected files. |

### TimeGranularity

- Kind: enum

| Value | Description |
|---|---|
| `DAY` |  |
| `WEEK` |  |
| `MONTH` |  |

### TimeWindowGroup

- Kind: structure
- Contains the number of findings in a time window.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | timestamp | no |  | The timestamp at which the time window starts. |
| `EndTime` | timestamp | no |  | The timestamp at which the time window ends. |
| `FindingCount` | integer | no |  | The number of findings in the time window. |

### Total

- Kind: structure
- Contains the total usage with the corresponding currency unit for that value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Amount` | string | no |  | The total usage. |
| `Unit` | string | no |  | The currency unit that the amount is given in. |

### Trend

- Kind: structure
- Contains information about the number of findings over time.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Granularity` | [TimeGranularity](shapes-4.md#timegranularity) | no |  | The length of each time window in the trend. Possible values are `DAY`, `WEEK`, and `MONTH`. |
| `StartedAt` | timestamp | no |  | The timestamp at which the period of the trend starts. |
| `EndedAt` | timestamp | no |  | The timestamp at which the period of the trend ends. |
| `TotalFindings` | long | no | range 0.. | The total number of findings in the period. |
| `ByTimeWindow` | list<[TimeWindowGroup](shapes-4.md#timewindowgroup)> | no | length ..100 | The number of findings in each time window. |

### TriggerDetails

- Kind: structure
- Represents the reason the scan was triggered.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GuardDutyFindingId` | string | no | length 1..200 | The ID of the GuardDuty finding that triggered the malware scan. |
| `Description` | string | no | length 1..200 | The description of the scan trigger. |
| `TriggerType` | [TriggerType](shapes-4.md#triggertype) | no |  | Specifies the trigger type that started the malware scan. |

### TriggerType

- Kind: enum

| Value | Description |
|---|---|
| `BACKUP` |  |
| `GUARDDUTY` |  |

### TrustedEntitySetFormat

- Kind: enum

| Value | Description |
|---|---|
| `TXT` |  |
| `STIX` |  |
| `OTX_CSV` |  |
| `ALIEN_VAULT` |  |
| `PROOF_POINT` |  |
| `FIRE_EYE` |  |

### TrustedEntitySetStatus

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

### TypeDistribution

- Kind: structure
- Contains the number and percentage of findings of a finding type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FindingType` | string | no | length 1..100 | The finding type. |
| `Count` | long | no | range 0.. | The number of findings of this type. |
| `Percentage` | double | no | range 0..100 | The percentage of findings that are of this type, from 0 to 100. |
| `DominantSeverity` | string | no |  | The most common severity among findings of this type. |

### UnprocessedAccount

- Kind: structure
- Contains information about the accounts that weren't processed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 12..12 | The Amazon Web Services account ID. |
| `Result` | string | yes |  | A reason why the account hasn't been processed. |

### UpdateProtectedResource

- Kind: structure
- Information about the protected resource that is associated with the created Malware Protection plan. Presently, `S3Bucket` is the only supported protected resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Bucket` | [UpdateS3BucketResource](shapes-4.md#updates3bucketresource) | no |  | Information about the protected S3 bucket resource. |

### UpdateS3BucketResource

- Kind: structure
- Information about the protected S3 bucket resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObjectPrefixes` | list<string> | no | length 0..5 | Information about the specified object prefixes. The S3 object will be scanned only if it belongs to any of the specified object prefixes. |

### UsageAccountResult

- Kind: structure
- Contains information on the total of usage based on account IDs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | length 12..12 | The Account ID that generated usage. |
| `Total` | [Total](shapes-4.md#total) | no |  | Represents the total of usage for the Account ID. |

### UsageCriteria

- Kind: structure
- Contains information about the criteria used to query usage statistics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountIds` | list<string> | no | length 1..50 | The account IDs to aggregate usage statistics from. |
| `DataSources` | list<[DataSource](shapes-1.md#datasource)> | no | deprecated: This parameter is deprecated, use Features instead | The data sources to aggregate usage statistics from. |
| `Resources` | list<string> | no |  | The resources to aggregate usage statistics from. Only accepts exact resource names. |
| `Features` | list<[UsageFeature](shapes-4.md#usagefeature)> | no |  | The features to aggregate usage statistics from. |

### UsageDataSourceResult

- Kind: structure
- Contains information on the result of usage based on data source type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSource` | [DataSource](shapes-1.md#datasource) | no |  | The data source type that generated usage. |
| `Total` | [Total](shapes-4.md#total) | no |  | Represents the total of usage for the specified data source. |

### UsageFeature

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
| `RDS_DBI_PROTECTION_PROVISIONED` |  |
| `RDS_DBI_PROTECTION_SERVERLESS` |  |
| `RDS_DBI_PROTECTION_LIMITLESS` | Usage attributed to RDS Protection database infrastructure monitoring for Amazon Aurora DSQL Limitless databases. |
| `RDS_DATA_ACTIVITY_DBI_PROTECTION_PROVISIONED` | Usage attributed to RDS Data Activity Monitoring for provisioned Amazon RDS databases. |
| `RDS_DATA_ACTIVITY_DBI_PROTECTION_SERVERLESS` | Usage attributed to RDS Data Activity Monitoring for Amazon Aurora Serverless databases. |
| `RDS_DATA_ACTIVITY_DBI_PROTECTION_LIMITLESS` | Usage attributed to RDS Data Activity Monitoring for Amazon Aurora DSQL Limitless databases. |
| `AI_PROTECTION` |  |

### UsageFeatureResult

- Kind: structure
- Contains information about the result of the total usage based on the feature.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Feature` | [UsageFeature](shapes-4.md#usagefeature) | no |  | The feature that generated the usage cost. |
| `Total` | [Total](shapes-4.md#total) | no |  |  |

### UsageResourceResult

- Kind: structure
- Contains information on the sum of usage based on an Amazon Web Services resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Resource` | string | no |  | The Amazon Web Services resource that generated usage. |
| `Total` | [Total](shapes-4.md#total) | no |  | Represents the sum total of usage for the specified resource type. |

### UsageStatisticType

- Kind: enum

| Value | Description |
|---|---|
| `SUM_BY_ACCOUNT` |  |
| `SUM_BY_DATA_SOURCE` |  |
| `SUM_BY_RESOURCE` |  |
| `TOP_RESOURCES` |  |
| `SUM_BY_FEATURES` |  |
| `TOP_ACCOUNTS_BY_FEATURE` |  |

### UsageStatistics

- Kind: structure
- Contains the result of GuardDuty usage. If a UsageStatisticType is provided the result for other types will be null.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SumByAccount` | list<[UsageAccountResult](shapes-4.md#usageaccountresult)> | no |  | The usage statistic sum organized by account ID. |
| `TopAccountsByFeature` | list<[UsageTopAccountsResult](shapes-4.md#usagetopaccountsresult)> | no |  | Lists the top 50 accounts by feature that have generated the most GuardDuty usage, in the order from most to least expensive.<br>Currently, this doesn't support `RDS_LOGIN_EVENTS`. |
| `SumByDataSource` | list<[UsageDataSourceResult](shapes-4.md#usagedatasourceresult)> | no |  | The usage statistic sum organized by on data source. |
| `SumByResource` | list<[UsageResourceResult](shapes-4.md#usageresourceresult)> | no |  | The usage statistic sum organized by resource. |
| `TopResources` | list<[UsageResourceResult](shapes-4.md#usageresourceresult)> | no |  | Lists the top 50 resources that have generated the most GuardDuty usage, in order from most to least expensive. |
| `SumByFeature` | list<[UsageFeatureResult](shapes-4.md#usagefeatureresult)> | no |  | The usage statistic sum organized by feature. |

### UsageTopAccountResult

- Kind: structure
- Contains information on the total of usage based on the topmost 50 account IDs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | no | length 12..12 | The unique account ID. |
| `Total` | [Total](shapes-4.md#total) | no |  |  |

### UsageTopAccountsResult

- Kind: structure
- Information about the usage statistics, calculated by top accounts by feature.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Feature` | [UsageFeature](shapes-4.md#usagefeature) | no |  | Features by which you can generate the usage statistics.<br>`RDS_LOGIN_EVENTS` is currently not supported with `topAccountsByFeature`. |
| `Accounts` | list<[UsageTopAccountResult](shapes-4.md#usagetopaccountresult)> | no |  | The accounts that contributed to the total usage cost. |

### User

- Kind: structure
- Contains information about the user involved in the attack sequence.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | The name of the user. |
| `Uid` | string | yes |  | The unique identifier of the user. |
| `Type` | string | yes |  | The type of the user. |
| `CredentialUid` | string | no |  | The credentials of the user ID. |
| `Account` | [Account](shapes-1.md#account) | no |  | Contains information about the Amazon Web Services account within which the activity took place. This is not necessarily the account that owns the user identity. |

### Volume

- Kind: structure
- Volume used by the Kubernetes workload.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | Volume name. |
| `HostPath` | [HostPath](shapes-2.md#hostpath) | no |  | Represents a pre-existing file or directory on the host machine that the volume maps to. |

### VolumeDetail

- Kind: structure
- Contains EBS volume details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VolumeArn` | string | no |  | EBS volume ARN information. |
| `VolumeType` | string | no |  | The EBS volume type. |
| `DeviceName` | string | no |  | The device name for the EBS volume. |
| `VolumeSizeInGB` | integer | no |  | EBS volume size in GB. |
| `EncryptionType` | string | no |  | EBS volume encryption type. |
| `SnapshotArn` | string | no |  | Snapshot ARN of the EBS volume. |
| `KmsKeyArn` | string | no |  | KMS key ARN used to encrypt the EBS volume. |

### VolumeMount

- Kind: structure
- Container volume mount.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no |  | Volume mount name. |
| `MountPath` | string | no |  | Volume mount path. |

### VpcConfig

- Kind: structure
- Amazon Virtual Private Cloud configuration details associated with your Lambda function.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetIds` | list<string> | no |  | The identifiers of the subnets that are associated with your Lambda function. |
| `VpcId` | string | no |  | The identifier of the Amazon Virtual Private Cloud. |
| `SecurityGroups` | list<[SecurityGroup](shapes-4.md#securitygroup)> | no |  | The identifier of the security group attached to the Lambda function. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/guardduty/service/2017-11-28/guardduty-2017-11-28.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Deprecated: members of the data type `FindingStatistics`: `CountBySeverity` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This parameter is deprecated. Please set GroupBy to 'SEVERITY' to return GroupedBySeverity instead.").
- Deprecated: members of the data type `UsageCriteria`: `DataSources` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This parameter is deprecated, use Features instead").

## Related

- [README](README.md)
