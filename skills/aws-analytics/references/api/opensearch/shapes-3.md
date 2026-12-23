---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/opensearch/service/2021-01-01/opensearch-2021-01-01.json
---

# Amazon OpenSearch Service data types (opensearch) (part 3/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `opensearch`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/opensearch/service/2021-01-01/opensearch-2021-01-01.json#L10376-L10389 (shape `EnvironmentInfo`, lines 10376-10389 of the model file, verbatim):

```json
    "com.amazonaws.opensearch#EnvironmentInfo": {
      "type": "structure",
      "members": {
        "AvailabilityZoneInformation": {
          "target": "com.amazonaws.opensearch#AvailabilityZoneInfoList",
          "traits": {
            "smithy.api#documentation": "<p> A list of <code>AvailabilityZoneInfo</code> for the domain.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Information about the active domain environment.</p>"
      }
    },
```

## Options / Props

### AvailabilityZoneInfo

- Kind: structure
- Information about an Availability Zone on a domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZoneName` | string | no | length 1..15 | The name of the Availability Zone. |
| `ZoneStatus` | [ZoneStatus](shapes-3.md#zonestatus) | no |  | The current state of the Availability Zone. Current options are `Active` and `StandBy`.<br>- `Active` - Data nodes in the Availability Zone are in use.<br>- `StandBy` - Data nodes in the Availability Zone are in a standby state.<br>- `NotAvailable` - Unable to retrieve information. |
| `ConfiguredDataNodeCount` | string | no | pattern `^((\d+)\|(NotAvailable))$` | The total number of data nodes configured in the Availability Zone. |
| `AvailableDataNodeCount` | string | no | pattern `^((\d+)\|(NotAvailable))$` | The number of data nodes active in the Availability Zone. |
| `TotalShards` | string | no | pattern `^((\d+)\|(NotAvailable))$` | The total number of primary and replica shards in the Availability Zone. |
| `TotalUnAssignedShards` | string | no | pattern `^((\d+)\|(NotAvailable))$` | The total number of primary and replica shards that aren't allocated to any of the nodes in the Availability Zone. |

### ChangeProgressStatusDetails

- Kind: structure
- The progress details of a specific domain configuration change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChangeId` | string | no | length 36..36; pattern `^\p{XDigit}{8}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{12}$` | The unique change identifier associated with a specific domain configuration change. |
| `StartTime` | timestamp | no |  | The time at which the configuration change is made on the domain. |
| `Status` | [OverallChangeStatus](shapes-2.md#overallchangestatus) | no |  | The overall status of the domain configuration change. |
| `PendingProperties` | list<string> | no |  | The list of properties in the domain configuration change that are still pending. |
| `CompletedProperties` | list<string> | no |  | The list of properties in the domain configuration change that have completed. |
| `TotalNumberOfStages` | integer | no | model default `0` | The total number of stages required for the configuration change. |
| `ChangeProgressStages` | list<[ChangeProgressStage](shapes-1.md#changeprogressstage)> | no |  | The specific stages that the domain is going through to perform the configuration change. |
| `LastUpdatedTime` | timestamp | no |  | The last time that the status of the configuration change was updated. |
| `ConfigChangeStatus` | [ConfigChangeStatus](shapes-1.md#configchangestatus) | no |  | The current status of the configuration change. |
| `InitiatedBy` | [InitiatedBy](shapes-1.md#initiatedby) | no |  | The IAM principal who initiated the configuration change. |
| `ClonedBlueGreenUpgradeDetails` | [ClonedBlueGreenUpgradeDetails](shapes-3.md#clonedbluegreenupgradedetails) | no |  | Details about a cloned blue/green upgrade, when the change is one. |
| `ValidationFailures` | list<[ValidationFailure](shapes-3.md#validationfailure)> | no |  | The validation failures that occurred as a result of the configuration change. |
| `AcceptedWarnings` | list<string> | no | length 0..25 | The list of advisory warning codes that were accepted for the configuration change. |

### ClonedBlueGreenUpgradeDetails

- Kind: structure
- The state of a cloned blue/green upgrade. Members that don't apply are omitted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrafficSplit` | [TrafficPercents](shapes-3.md#trafficpercents) | no |  | The current split of search traffic between the primary and cloned clusters. |
| `ScheduledAction` | [ClonedBlueGreenScheduledAction](shapes-1.md#clonedbluegreenscheduledaction) | no |  | The action that the service takes automatically if you don't act before the scheduled time. |
| `RetentionInHours` | integer | no |  | The retention period, in hours, for the cluster that you cut over from. |

### ClusterConfig

- Kind: structure
- Container for the cluster configuration of an OpenSearch Service domain. For more information, see [Creating and managing Amazon OpenSearch Service domains](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/createupdatedomains.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | [OpenSearchPartitionInstanceType](shapes-2.md#opensearchpartitioninstancetype) | no |  | Instance type of data nodes in the cluster. |
| `InstanceCount` | integer | no |  | Number of data nodes in the cluster. This number must be greater than 1, otherwise you receive a validation exception. |
| `DedicatedMasterEnabled` | boolean | no |  | Indicates whether dedicated master nodes are enabled for the cluster.`True` if the cluster will use a dedicated master node.`False` if the cluster will not. |
| `ZoneAwarenessEnabled` | boolean | no |  | Indicates whether multiple Availability Zones are enabled. For more information, see [Configuring a multi-AZ domain in Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/managedomains-multiaz.html). |
| `ZoneAwarenessConfig` | [ZoneAwarenessConfig](shapes-3.md#zoneawarenessconfig) | no |  | Container for zone awareness configuration options. Only required if `ZoneAwarenessEnabled` is `true`. |
| `DedicatedMasterType` | [OpenSearchPartitionInstanceType](shapes-2.md#opensearchpartitioninstancetype) | no |  | OpenSearch Service instance type of the dedicated master nodes in the cluster. |
| `DedicatedMasterCount` | integer | no |  | Number of dedicated master nodes in the cluster. This number must be greater than 2 and not 4, otherwise you receive a validation exception. |
| `WarmEnabled` | boolean | no |  | Whether to enable warm storage for the cluster. |
| `WarmType` | [OpenSearchWarmPartitionInstanceType](shapes-2.md#opensearchwarmpartitioninstancetype) | no |  | The instance type for the cluster's warm nodes. |
| `WarmCount` | integer | no |  | The number of warm nodes in the cluster. |
| `ColdStorageOptions` | [ColdStorageOptions](shapes-1.md#coldstorageoptions) | no |  | Container for cold storage configuration options. |
| `MultiAZWithStandbyEnabled` | boolean | no |  | A boolean that indicates whether a multi-AZ domain is turned on with a standby AZ. For more information, see [Configuring a multi-AZ domain in Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/managedomains-multiaz.html). |
| `NodeOptions` | list<[NodeOption](shapes-2.md#nodeoption)> | no |  | List of node options for the domain. |

### ClusterConfigStatus

- Kind: structure
- The cluster configuration status for a domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [ClusterConfig](shapes-3.md#clusterconfig) | yes |  | Cluster configuration options for the specified domain. |
| `Status` | [OptionStatus](shapes-2.md#optionstatus) | yes |  | The status of cluster configuration options for the specified domain. |

### DomainConfig

- Kind: structure
- Container for the configuration of an OpenSearch Service domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EngineVersion` | [VersionStatus](shapes-3.md#versionstatus) | no |  | The OpenSearch or Elasticsearch version that the domain is running. |
| `ClusterConfig` | [ClusterConfigStatus](shapes-3.md#clusterconfigstatus) | no |  | Container for the cluster configuration of a the domain. |
| `EBSOptions` | [EBSOptionsStatus](shapes-3.md#ebsoptionsstatus) | no |  | Container for EBS options configured for the domain. |
| `AccessPolicies` | [AccessPoliciesStatus](shapes-2.md#accesspoliciesstatus) | no |  | Specifies the access policies for the domain. |
| `IPAddressType` | [IPAddressTypeStatus](shapes-2.md#ipaddresstypestatus) | no |  | Choose either dual stack or IPv4 as your IP address type. Dual stack allows you to share domain resources across IPv4 and IPv6 address types, and is the recommended option. If you set your IP address type to dual stack, you can't change your address type later. |
| `SnapshotOptions` | [SnapshotOptionsStatus](shapes-2.md#snapshotoptionsstatus) | no |  | DEPRECATED. Container for parameters required to configure automated snapshots of domain indexes. |
| `VPCOptions` | [VPCDerivedInfoStatus](shapes-3.md#vpcderivedinfostatus) | no |  | The current VPC options for the domain and the status of any updates to their configuration. |
| `CognitoOptions` | [CognitoOptionsStatus](shapes-2.md#cognitooptionsstatus) | no |  | Container for Amazon Cognito options for the domain. |
| `EncryptionAtRestOptions` | [EncryptionAtRestOptionsStatus](shapes-2.md#encryptionatrestoptionsstatus) | no |  | Key-value pairs to enable encryption at rest. |
| `NodeToNodeEncryptionOptions` | [NodeToNodeEncryptionOptionsStatus](shapes-2.md#nodetonodeencryptionoptionsstatus) | no |  | Whether node-to-node encryption is enabled or disabled. |
| `AdvancedOptions` | [AdvancedOptionsStatus](shapes-2.md#advancedoptionsstatus) | no |  | Key-value pairs to specify advanced configuration options. For more information, see [Advanced options](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/createupdatedomains.html#createdomain-configure-advanced-options). |
| `LogPublishingOptions` | [LogPublishingOptionsStatus](shapes-2.md#logpublishingoptionsstatus) | no |  | Key-value pairs to configure log publishing. |
| `CatalogOptions` | [CatalogOptionsStatus](shapes-2.md#catalogoptionsstatus) | no |  | The catalog options configured for the domain and their current status. |
| `DomainEndpointOptions` | [DomainEndpointOptionsStatus](shapes-2.md#domainendpointoptionsstatus) | no |  | Additional options for the domain endpoint, such as whether to require HTTPS for all traffic. |
| `AdvancedSecurityOptions` | [AdvancedSecurityOptionsStatus](shapes-2.md#advancedsecurityoptionsstatus) | no |  | Container for fine-grained access control settings for the domain. |
| `IdentityCenterOptions` | [IdentityCenterOptionsStatus](shapes-2.md#identitycenteroptionsstatus) | no |  | Configuration options for enabling and managing IAM Identity Center integration within a domain. |
| `AutoTuneOptions` | [AutoTuneOptionsStatus](shapes-2.md#autotuneoptionsstatus) | no |  | Container for Auto-Tune settings for the domain. |
| `ChangeProgressDetails` | [ChangeProgressDetails](shapes-1.md#changeprogressdetails) | no |  | Container for information about the progress of an existing configuration change. |
| `OffPeakWindowOptions` | [OffPeakWindowOptionsStatus](shapes-3.md#offpeakwindowoptionsstatus) | no |  | Container for off-peak window options for the domain. |
| `SoftwareUpdateOptions` | [SoftwareUpdateOptionsStatus](shapes-2.md#softwareupdateoptionsstatus) | no |  | Software update options for the domain. |
| `ModifyingProperties` | list<[ModifyingProperties](shapes-2.md#modifyingproperties)> | no |  | Information about the domain properties that are currently being modified. |
| `AIMLOptions` | [AIMLOptionsStatus](shapes-2.md#aimloptionsstatus) | no |  | Container for parameters required to enable all machine learning features. |
| `DeploymentStrategyOptions` | [DeploymentStrategyOptionsStatus](shapes-2.md#deploymentstrategyoptionsstatus) | no |  | Specifies `DeploymentStrategyOptions` for the domain. |
| `AutomatedSnapshotPauseOptions` | [AutomatedSnapshotPauseOptionsStatus](shapes-2.md#automatedsnapshotpauseoptionsstatus) | no |  | Specifies `AutomatedSnapshotPauseOptions` for the domain. |
| `UseCase` | [UseCaseStatus](shapes-3.md#usecasestatus) | no |  | The use case configured for the domain. |
| `EngineMode` | [EngineModeStatus](shapes-2.md#enginemodestatus) | no |  | The engine mode configured for the domain. |

### DomainNodesStatus

- Kind: structure
- Container for information about nodes on the domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NodeId` | string | no | length 10..40 | The ID of the node. |
| `NodeType` | [NodeType](shapes-1.md#nodetype) | no |  | Indicates whether the nodes is a data, master, or UltraWarm node. |
| `AvailabilityZone` | string | no | length 1..15 | The Availability Zone of the node. |
| `InstanceType` | [OpenSearchPartitionInstanceType](shapes-2.md#opensearchpartitioninstancetype) | no |  | The instance type information of the node. |
| `NodeStatus` | [NodeStatus](shapes-1.md#nodestatus) | no |  | Indicates if the node is active or in standby. |
| `StorageType` | string | no |  | Indicates if the node has EBS or instance storage. |
| `StorageVolumeType` | [VolumeType](shapes-3.md#volumetype) | no |  | If the nodes has EBS storage, indicates if the volume type is gp2 or gp3. Only applicable for data nodes. |
| `StorageSize` | string | no |  | The storage size of the node, in GiB. |

### DomainStatus

- Kind: structure
- The current status of an OpenSearch Service domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainId` | string | yes | length 1..64 | Unique identifier for the domain. |
| `DomainName` | string | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | Name of the domain. Domain names are unique across all domains owned by the same account within an Amazon Web Services Region. |
| `ARN` | string | yes | length 20..2048; pattern `.*` | The Amazon Resource Name (ARN) of the domain. For more information, see [IAM identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_identifiers.html) in the Amazon Web Services Identity and Access Management User Guide. |
| `Created` | boolean | no |  | Creation status of an OpenSearch Service domain. True if domain creation is complete. False if domain creation is still in progress. |
| `Deleted` | boolean | no |  | Deletion status of an OpenSearch Service domain. True if domain deletion is complete. False if domain deletion is still in progress. Once deletion is complete, the status of the domain is no longer returned. |
| `Endpoint` | string | no |  | Domain-specific endpoint used to submit index, search, and data upload requests to the domain. |
| `EndpointV2` | string | no |  | If `IPAddressType` to set to `dualstack`, a version 2 domain endpoint is provisioned. This endpoint functions like a normal endpoint, except that it works with both IPv4 and IPv6 IP addresses. Normal endpoints work only with IPv4 IP addresses. |
| `Endpoints` | map<string, string> | no |  | The key-value pair that exists if the OpenSearch Service domain uses VPC endpoints. For example:<br>- IPv4 IP addresses - `'vpc','vpc-endpoint-h2dsd34efgyghrtguk5gt6j2foh4.us-east-1.es.amazonaws.com'`<br>- Dual stack IP addresses - `'vpcv2':'vpc-endpoint-h2dsd34efgyghrtguk5gt6j2foh4.aos.us-east-1.on.aws'` |
| `DomainEndpointV2HostedZoneId` | string | no |  | The dual stack hosted zone ID for the domain. |
| `Processing` | boolean | no |  | The status of the domain configuration. True if OpenSearch Service is processing configuration changes. False if the configuration is active. |
| `UpgradeProcessing` | boolean | no |  | The status of a domain version upgrade to a new version of OpenSearch or Elasticsearch. True if OpenSearch Service is in the process of a version upgrade. False if the configuration is active. |
| `EngineVersion` | string | no | length 14..18; pattern `^Elasticsearch_[0-9]{1}\.[0-9]{1,2}$\|^OpenSearch_[0-9]{1,2}\.[0-9]{1,2}$` | Version of OpenSearch or Elasticsearch that the domain is running, in the format `Elasticsearch_X.Y` or `OpenSearch_X.Y`. |
| `ClusterConfig` | [ClusterConfig](shapes-3.md#clusterconfig) | yes |  | Container for the cluster configuration of the domain. |
| `EBSOptions` | [EBSOptions](shapes-3.md#ebsoptions) | no |  | Container for EBS-based storage settings for the domain. |
| `AccessPolicies` | string | no | length 0..102400; pattern `.*` | Identity and Access Management (IAM) policy document specifying the access policies for the domain. |
| `IPAddressType` | [IPAddressType](shapes-1.md#ipaddresstype) | no |  | The type of IP addresses supported by the endpoint for the domain. |
| `SnapshotOptions` | [SnapshotOptions](shapes-2.md#snapshotoptions) | no |  | DEPRECATED. Container for parameters required to configure automated snapshots of domain indexes. |
| `VPCOptions` | [VPCDerivedInfo](shapes-3.md#vpcderivedinfo) | no |  | The VPC configuration for the domain. |
| `CognitoOptions` | [CognitoOptions](shapes-1.md#cognitooptions) | no |  | Key-value pairs to configure Amazon Cognito authentication for OpenSearch Dashboards. |
| `EncryptionAtRestOptions` | [EncryptionAtRestOptions](shapes-1.md#encryptionatrestoptions) | no |  | Encryption at rest settings for the domain. |
| `NodeToNodeEncryptionOptions` | [NodeToNodeEncryptionOptions](shapes-1.md#nodetonodeencryptionoptions) | no |  | Whether node-to-node encryption is enabled or disabled. |
| `AdvancedOptions` | map<string, string> | no |  | Key-value pairs that specify advanced configuration options. |
| `LogPublishingOptions` | map<[LogType](shapes-1.md#logtype), [LogPublishingOption](shapes-1.md#logpublishingoption)> | no |  | Log publishing options for the domain. |
| `CatalogOptions` | [CatalogOptions](shapes-2.md#catalogoptions) | no |  | The catalog options for the domain. |
| `ServiceSoftwareOptions` | [ServiceSoftwareOptions](shapes-2.md#servicesoftwareoptions) | no |  | The current status of the domain's service software. |
| `DomainEndpointOptions` | [DomainEndpointOptions](shapes-2.md#domainendpointoptions) | no |  | Additional options for the domain endpoint, such as whether to require HTTPS for all traffic. |
| `AdvancedSecurityOptions` | [AdvancedSecurityOptions](shapes-2.md#advancedsecurityoptions) | no |  | Settings for fine-grained access control. |
| `IdentityCenterOptions` | [IdentityCenterOptions](shapes-2.md#identitycenteroptions) | no |  | Configuration options for controlling IAM Identity Center integration within a domain. |
| `AutoTuneOptions` | [AutoTuneOptionsOutput](shapes-1.md#autotuneoptionsoutput) | no |  | Auto-Tune settings for the domain. |
| `ChangeProgressDetails` | [ChangeProgressDetails](shapes-1.md#changeprogressdetails) | no |  | Information about a configuration change happening on the domain. |
| `OffPeakWindowOptions` | [OffPeakWindowOptions](shapes-3.md#offpeakwindowoptions) | no |  | Options that specify a custom 10-hour window during which OpenSearch Service can perform configuration changes on the domain. |
| `SoftwareUpdateOptions` | [SoftwareUpdateOptions](shapes-2.md#softwareupdateoptions) | no |  | Service software update options for the domain. |
| `DomainProcessingStatus` | [DomainProcessingStatusType](shapes-1.md#domainprocessingstatustype) | no |  | The status of any changes that are currently in progress for the domain. |
| `ModifyingProperties` | list<[ModifyingProperties](shapes-2.md#modifyingproperties)> | no |  | Information about the domain properties that are currently being modified. |
| `AIMLOptions` | [AIMLOptionsOutput](shapes-2.md#aimloptionsoutput) | no |  | Container for parameters required to enable all machine learning features. |
| `DeploymentStrategyOptions` | [DeploymentStrategyOptions](shapes-1.md#deploymentstrategyoptions) | no |  | The current status of the domain's deployment strategy options. |
| `AutomatedSnapshotPauseOptions` | [AutomatedSnapshotPauseOptions](shapes-2.md#automatedsnapshotpauseoptions) | no |  | The current status of the domain's automated snapshot pause options. |
| `UseCase` | [DomainUseCase](shapes-1.md#domainusecase) | no |  | The primary use case for the domain. |
| `EngineMode` | [EngineMode](shapes-1.md#enginemode) | no |  | The engine mode for the domain. |

### DryRunProgressStatus

- Kind: structure
- Information about the progress of a pre-upgrade dry run analysis.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DryRunId` | string | yes | length 36..36; pattern `^\p{XDigit}{8}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{12}$` | The unique identifier of the dry run. |
| `DryRunStatus` | string | yes |  | The current status of the dry run. |
| `CreationDate` | string | yes |  | The timestamp when the dry run was initiated. |
| `UpdateDate` | string | yes |  | The timestamp when the dry run was last updated. |
| `ValidationFailures` | list<[ValidationFailure](shapes-3.md#validationfailure)> | no |  | The validation failures that occurred as a result of the dry run. |
| `AcceptedWarnings` | list<string> | no | length 0..25 | The list of advisory warning codes that were accepted for the configuration change. |

### EBSOptions

- Kind: structure
- Container for the parameters required to enable EBS-based storage for an OpenSearch Service domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EBSEnabled` | boolean | no |  | Indicates whether EBS volumes are attached to data nodes in an OpenSearch Service domain. |
| `VolumeType` | [VolumeType](shapes-3.md#volumetype) | no |  | Specifies the type of EBS volumes attached to data nodes. |
| `VolumeSize` | integer | no |  | Specifies the size (in GiB) of EBS volumes attached to data nodes. |
| `Iops` | integer | no |  | Specifies the baseline input/output (I/O) performance of EBS volumes attached to data nodes. Applicable only for the `gp3` and provisioned IOPS EBS volume types. |
| `Throughput` | integer | no |  | Specifies the throughput (in MiB/s) of the EBS volumes attached to data nodes. Applicable only for the `gp3` volume type. |

### EBSOptionsStatus

- Kind: structure
- The status of the EBS options for the specified OpenSearch Service domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [EBSOptions](shapes-3.md#ebsoptions) | yes |  | The configured EBS options for the specified domain. |
| `Status` | [OptionStatus](shapes-2.md#optionstatus) | yes |  | The status of the EBS options for the specified domain. |

### EnvironmentInfo

- Kind: structure
- Information about the active domain environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZoneInformation` | list<[AvailabilityZoneInfo](shapes-3.md#availabilityzoneinfo)> | no |  | A list of `AvailabilityZoneInfo` for the domain. |

### IngestionInitialScan

- Kind: enum
- Specifies whether an ingestion stream scans the objects that already exist in an Amazon S3 bucket before it begins processing Amazon S3 event notifications.

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### IngestionIssue

- Kind: structure
- An issue that affects an ingestion job or ingestion stream. An issue is either a reason that the ingestion reached a terminal failure state or an active alert about an operational problem.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | [IngestionIssueCode](shapes-3.md#ingestionissuecode) | no |  | The code that identifies the issue. |
| `Message` | string | no |  | A description of the issue. |

### IngestionIssueCode

- Kind: enum
- The code that identifies an ingestion issue.

| Value | Description |
|---|---|
| `SOURCE_ACCESS_DENIED` |  |
| `SOURCE_RESOURCE_NOT_FOUND` |  |
| `DESTINATION_ACCESS_DENIED` |  |
| `DESTINATION_RESOURCE_NOT_FOUND` |  |
| `INTERNAL_SERVER_ERROR` |  |

### IngestionJobDetail

- Kind: structure
- Details about an ingestion job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IngestionJobId` | string | no | length 20..64; pattern `^[a-z0-9]+$` | The unique identifier of the ingestion job. |
| `Arn` | string | no | length 20..2048; pattern `^arn:aws[a-z-]*:es:[a-z0-9-]+:[0-9]{12}:domain/[a-z][a-z0-9-]{2,27}/ingestion-job/[a-z0-9]{20,64}$` | The Amazon Resource Name (ARN) of the ingestion job. |
| `DomainArn` | string | no | length 1..512; pattern `^arn:aws[a-z\-]*:[a-z]+:[a-z0-9\-]+:[0-9]+:domain\/[a-z0-9\-]+$` | The Amazon Resource Name (ARN) of the domain that the ingestion job belongs to. |
| `DomainName` | string | no | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain that the ingestion job belongs to. |
| `IngestionJobName` | string | no | length 3..32; pattern `^[a-z][a-z0-9-]*$` | The name of the ingestion job. |
| `IndexName` | string | no | length 1..255; pattern `^([a-z0-9][a-z0-9._-]*\|\.[a-z0-9_-][a-z0-9._-]*\|\.\.[a-z0-9._-]+)$` | The name of the index that documents are ingested into. |
| `FailureIndexName` | string | no | length 1..255; pattern `^([a-z0-9][a-z0-9._-]*\|\.[a-z0-9_-][a-z0-9._-]*\|\.\.[a-z0-9._-]+)$` | The name of the index where documents that fail to be ingested are recorded. |
| `Source` | [IngestionJobSource](shapes-3.md#ingestionjobsource) | no |  | The Amazon S3 source that the ingestion job ingests data from. |
| `Status` | [IngestionJobStatus](shapes-3.md#ingestionjobstatus) | no |  | The current lifecycle status of the ingestion job can be one of the following values:<br>- `CREATING` - The ingestion job is being created.<br>- `ACTIVE` - The ingestion job is running.<br>- `COMPLETED` - The ingestion job finished processing the source.<br>- `CANCELLING` - The ingestion job is being cancelled.<br>- `CANCELLED` - The ingestion job was cancelled.<br>- `FAILED` - The ingestion job stopped because of an error. For details, see `FailureReasons`.<br>- `CREATE_FAILED` - The ingestion job could not be created.<br>- `CANCEL_FAILED` - The ingestion job could not be cancelled. |
| `CreatedAt` | timestamp | no |  | The date and time when the ingestion job was created. |
| `UpdatedAt` | timestamp | no |  | The date and time when the ingestion job was last updated. |
| `State` | [IngestionState](shapes-3.md#ingestionstate) | no |  | The current processing state of the ingestion job can be one of the following values:<br>- `STARTING` - The ingestion job is preparing to process the source.<br>- `SCANNING` - The ingestion job is listing objects in the Amazon S3 source.<br>- `INGESTION_IN_PROGRESS` - The ingestion job is indexing documents.<br>- `INGESTION_COMPLETE` - The ingestion job finished indexing all discovered objects.<br>- `STOPPED` - Processing stopped, for example because the job was cancelled.<br>- `FAILED` - Processing stopped because of an error. |
| `Statistics` | [IngestionStatistics](shapes-3.md#ingestionstatistics) | no |  | Processing statistics for the ingestion job, such as the number of Amazon S3 objects discovered, ingested, and failed. |
| `FailureReasons` | list<[IngestionIssue](shapes-3.md#ingestionissue)> | no | length 0..10 | The reasons that the ingestion job reached a terminal failure state, if applicable. |
| `ActiveAlerts` | list<[IngestionIssue](shapes-3.md#ingestionissue)> | no | length 0..10 | Active alerts about operational issues that currently affect the ingestion job. Alerts are cleared when the issue is resolved. |

### IngestionJobS3Source

- Kind: structure
- The Amazon S3 source configuration for an ingestion job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | yes | length 3..2048; pattern `^(arn:[a-z0-9\-]+:s3:::[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]\|[a-z0-9][a-z0-9.-]{1,61}[a-z0-9])$` | The name or Amazon Resource Name (ARN) of the Amazon S3 bucket to ingest data from. |
| `BucketOwnerAccountId` | string | no | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID that owns the Amazon S3 bucket. |
| `KeyPrefix` | string | no | length 0..1024 | A key prefix that limits ingestion to objects in the Amazon S3 bucket whose keys begin with the prefix. |

### IngestionJobSource

- Kind: structure
- The source that an ingestion job ingests data from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3` | [IngestionJobS3Source](shapes-3.md#ingestionjobs3source) | yes |  | The Amazon S3 source configuration for the ingestion job. |

### IngestionJobStatus

- Kind: enum
- The lifecycle status of an ingestion job.

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `COMPLETED` |  |
| `CANCELLING` |  |
| `CANCELLED` |  |
| `FAILED` |  |
| `CREATE_FAILED` |  |
| `CANCEL_FAILED` |  |

### IngestionJobSummary

- Kind: structure
- Summary information about an ingestion job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IngestionJobId` | string | no | length 20..64; pattern `^[a-z0-9]+$` | The unique identifier of the ingestion job. |
| `Arn` | string | no | length 20..2048; pattern `^arn:aws[a-z-]*:es:[a-z0-9-]+:[0-9]{12}:domain/[a-z][a-z0-9-]{2,27}/ingestion-job/[a-z0-9]{20,64}$` | The Amazon Resource Name (ARN) of the ingestion job. |
| `IngestionJobName` | string | no | length 3..32; pattern `^[a-z][a-z0-9-]*$` | The name of the ingestion job. |
| `IndexName` | string | no | length 1..255; pattern `^([a-z0-9][a-z0-9._-]*\|\.[a-z0-9_-][a-z0-9._-]*\|\.\.[a-z0-9._-]+)$` | The name of the index that documents are ingested into. |
| `Status` | [IngestionJobStatus](shapes-3.md#ingestionjobstatus) | no |  | The current lifecycle status of the ingestion job. |
| `CreatedAt` | timestamp | no |  | The date and time when the ingestion job was created. |
| `UpdatedAt` | timestamp | no |  | The date and time when the ingestion job was last updated. |

### IngestionS3Statistics

- Kind: structure
- Processing statistics for the Amazon S3 objects in an ingestion source.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ObjectsDiscovered` | long | no |  | The number of Amazon S3 objects discovered for ingestion. |
| `ObjectsIngested` | long | no |  | The number of Amazon S3 objects successfully ingested. |
| `ObjectsFailed` | long | no |  | The number of Amazon S3 objects that failed to be ingested. |

### IngestionState

- Kind: enum
- The processing state of an ingestion job or ingestion stream.

| Value | Description |
|---|---|
| `STARTING` |  |
| `SCANNING` |  |
| `INGESTION_IN_PROGRESS` |  |
| `INGESTION_COMPLETE` |  |
| `STOPPED` |  |
| `FAILED` |  |

### IngestionStatistics

- Kind: structure
- Processing statistics for an ingestion job or ingestion stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3` | [IngestionS3Statistics](shapes-3.md#ingestions3statistics) | no |  | Processing statistics for the Amazon S3 source. |

### IngestionStreamBucketConfig

- Kind: structure
- The configuration for an Amazon S3 bucket that an ingestion stream ingests data from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | yes | length 3..2048; pattern `^(arn:[a-z0-9\-]+:s3:::[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]\|[a-z0-9][a-z0-9.-]{1,61}[a-z0-9])$` | The name or Amazon Resource Name (ARN) of the Amazon S3 bucket to ingest data from. |
| `BucketOwnerAccountId` | string | no | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID that owns the Amazon S3 bucket. If omitted, the bucket is assumed to be owned by the same account as the one in `SqsArn`. For cross-account buckets, you must set this value to the account ID of the bucket owner. |
| `InitialScan` | [IngestionInitialScan](shapes-3.md#ingestioninitialscan) | no |  | Specifies whether to perform a one-time scan of the objects that already exist in the bucket before the stream begins processing Amazon S3 event notifications. If `DISABLED`, only new objects are ingested. |

### IngestionStreamDetail

- Kind: structure
- Details about an ingestion stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IngestionStreamId` | string | no | length 20..64; pattern `^[a-z0-9]+$` | The unique identifier of the ingestion stream. |
| `Arn` | string | no | length 20..2048; pattern `^arn:aws[a-z-]*:es:[a-z0-9-]+:[0-9]{12}:domain/[a-z][a-z0-9-]{2,27}/ingestion-stream/[a-z0-9]{20,64}$` | The Amazon Resource Name (ARN) of the ingestion stream. |
| `DomainArn` | string | no | length 1..512; pattern `^arn:aws[a-z\-]*:[a-z]+:[a-z0-9\-]+:[0-9]+:domain\/[a-z0-9\-]+$` | The Amazon Resource Name (ARN) of the domain that the ingestion stream belongs to. |
| `DomainName` | string | no | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of the domain that the ingestion stream belongs to. |
| `IngestionStreamName` | string | no | length 3..32; pattern `^[a-z][a-z0-9-]*$` | The name of the ingestion stream. |
| `IndexName` | string | no | length 1..255; pattern `^([a-z0-9][a-z0-9._-]*\|\.[a-z0-9_-][a-z0-9._-]*\|\.\.[a-z0-9._-]+)$` | The name of the index that documents are ingested into. |
| `FailureIndexName` | string | no | length 1..255; pattern `^([a-z0-9][a-z0-9._-]*\|\.[a-z0-9_-][a-z0-9._-]*\|\.\.[a-z0-9._-]+)$` | The name of the index where documents that fail to be ingested are recorded. |
| `Source` | [IngestionStreamSource](shapes-3.md#ingestionstreamsource) | no |  | The Amazon S3 source that the ingestion stream ingests data from. |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:aws[a-z-]*:iam::\d{12}:role/.+$` | The Amazon Resource Name (ARN) of the IAM role that OpenSearch Service assumes to read data from the source. |
| `Status` | [IngestionStreamStatus](shapes-3.md#ingestionstreamstatus) | no |  | The current lifecycle status of the ingestion stream can be one of the following values:<br>- `CREATING` - The ingestion stream is being created.<br>- `ACTIVE` - The ingestion stream is running.<br>- `DELETING` - The ingestion stream is being deleted.<br>- `DELETED` - The ingestion stream was deleted.<br>- `CREATE_FAILED` - The ingestion stream could not be created.<br>- `DELETE_FAILED` - The ingestion stream could not be deleted. |
| `CreatedAt` | timestamp | no |  | The date and time when the ingestion stream was created. |
| `UpdatedAt` | timestamp | no |  | The date and time when the ingestion stream was last updated. |
| `State` | [IngestionState](shapes-3.md#ingestionstate) | no |  | The current processing state of the ingestion stream can be one of the following values:<br>- `STARTING` - The ingestion stream is preparing to process the source.<br>- `SCANNING` - The ingestion stream is scanning existing objects in a bucket that has `InitialScan` enabled.<br>- `INGESTION_IN_PROGRESS` - The ingestion stream is indexing documents.<br>- `INGESTION_COMPLETE` - The ingestion stream finished indexing all objects received so far.<br>- `STOPPED` - Processing stopped, for example because the stream was deleted.<br>- `FAILED` - Processing stopped because of an error. |
| `Statistics` | [IngestionStatistics](shapes-3.md#ingestionstatistics) | no |  | Processing statistics for the ingestion stream, such as the number of Amazon S3 objects discovered, ingested, and failed. |
| `FailureReasons` | list<[IngestionIssue](shapes-3.md#ingestionissue)> | no | length 0..10 | The reasons that the ingestion stream reached a terminal failure state, if applicable. |
| `ActiveAlerts` | list<[IngestionIssue](shapes-3.md#ingestionissue)> | no | length 0..10 | Active alerts about operational issues that currently affect the ingestion stream. Alerts are cleared when the issue is resolved. |

### IngestionStreamS3Source

- Kind: structure
- The Amazon S3 source configuration for an ingestion stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SqsArn` | string | yes | length 1..2048; pattern `^arn:aws[a-z-]*:sqs:[a-z0-9-]+:\d{12}:.+$` | The Amazon Resource Name (ARN) of the Amazon SQS queue that receives Amazon S3 event notifications for the source buckets. |
| `Buckets` | list<[IngestionStreamBucketConfig](shapes-3.md#ingestionstreambucketconfig)> | no | length 0..5 | The configuration for each Amazon S3 bucket that the ingestion stream ingests data from. You can specify up to 5 buckets. |

### IngestionStreamSource

- Kind: structure
- The source that an ingestion stream ingests data from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3` | [IngestionStreamS3Source](shapes-3.md#ingestionstreams3source) | yes |  | The Amazon S3 source configuration for the ingestion stream. |

### IngestionStreamStatus

- Kind: enum
- The lifecycle status of an ingestion stream.

| Value | Description |
|---|---|
| `CREATING` |  |
| `ACTIVE` |  |
| `DELETING` |  |
| `DELETED` |  |
| `CREATE_FAILED` |  |
| `DELETE_FAILED` |  |

### IngestionStreamSummary

- Kind: structure
- Summary information about an ingestion stream.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IngestionStreamId` | string | no | length 20..64; pattern `^[a-z0-9]+$` | The unique identifier of the ingestion stream. |
| `Arn` | string | no | length 20..2048; pattern `^arn:aws[a-z-]*:es:[a-z0-9-]+:[0-9]{12}:domain/[a-z][a-z0-9-]{2,27}/ingestion-stream/[a-z0-9]{20,64}$` | The Amazon Resource Name (ARN) of the ingestion stream. |
| `IngestionStreamName` | string | no | length 3..32; pattern `^[a-z][a-z0-9-]*$` | The name of the ingestion stream. |
| `IndexName` | string | no | length 1..255; pattern `^([a-z0-9][a-z0-9._-]*\|\.[a-z0-9_-][a-z0-9._-]*\|\.\.[a-z0-9._-]+)$` | The name of the index that documents are ingested into. |
| `Status` | [IngestionStreamStatus](shapes-3.md#ingestionstreamstatus) | no |  | The current lifecycle status of the ingestion stream. |
| `CreatedAt` | timestamp | no |  | The date and time when the ingestion stream was created. |
| `UpdatedAt` | timestamp | no |  | The date and time when the ingestion stream was last updated. |

### OffPeakWindow

- Kind: structure
- A custom 10-hour, low-traffic window during which OpenSearch Service can perform mandatory configuration changes on the domain. These actions can include scheduled service software updates and blue/green Auto-Tune enhancements. OpenSearch Service will schedule these actions during the window that you specify.<br>If you don't specify a window start time, it defaults to 10:00 P.M. local time.<br>For more information, see [Defining off-peak maintenance windows for Amazon OpenSearch Service](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/off-peak.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WindowStartTime` | [WindowStartTime](shapes-3.md#windowstarttime) | no |  | A custom start time for the off-peak window, in Coordinated Universal Time (UTC). The window length will always be 10 hours, so you can't specify an end time. For example, if you specify 11:00 P.M. UTC as a start time, the end time will automatically be set to 9:00 A.M. |

### OffPeakWindowOptions

- Kind: structure
- Options for a domain's [off-peak window](https://docs.aws.amazon.com/opensearch-service/latest/APIReference/API_OffPeakWindow.html), during which OpenSearch Service can perform mandatory configuration changes on the domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Enabled` | boolean | no |  | Whether to enable an off-peak window.<br>This option is only available when modifying a domain created prior to February 16, 2023, not when creating a new domain. All domains created after this date have the off-peak window enabled by default. You can't disable the off-peak window after it's enabled for a domain. |
| `OffPeakWindow` | [OffPeakWindow](shapes-3.md#offpeakwindow) | no |  | Off-peak window settings for the domain. |

### OffPeakWindowOptionsStatus

- Kind: structure
- The status of [off-peak window](https://docs.aws.amazon.com/opensearch-service/latest/APIReference/API_OffPeakWindow.html) options for a domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [OffPeakWindowOptions](shapes-3.md#offpeakwindowoptions) | no |  | The domain's off-peak window configuration. |
| `Status` | [OptionStatus](shapes-2.md#optionstatus) | no |  | The current status of off-peak window options. |

### TrafficPercents

- Kind: structure
- The split of search traffic between the primary and cloned clusters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrimaryReadTrafficPercent` | integer | yes | range 0..100; model default `0` | The percentage of search traffic sent to the primary cluster. |
| `CloneReadTrafficPercent` | integer | yes | range 0..100; model default `0` | The percentage of search traffic sent to the cloned cluster. |

### TrafficSplitOptions

- Kind: structure
- The traffic split and status for a cloned blue/green upgrade.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Current` | [TrafficPercents](shapes-3.md#trafficpercents) | yes |  | The traffic split currently in effect. |
| `Target` | [TrafficPercents](shapes-3.md#trafficpercents) | yes |  | The requested traffic split. |
| `Status` | [TrafficSplitStatus](shapes-3.md#trafficsplitstatus) | yes |  | The status of the traffic shift. |

### TrafficSplitRequestOptions

- Kind: structure
- The traffic shift to perform for a cloned blue/green upgrade.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Strategy` | [TrafficStrategy](shapes-3.md#trafficstrategy) | yes |  | The traffic shifting strategy. The only valid value is `ShiftReadTrafficPercent`. |
| `CloneReadTrafficPercent` | integer | yes | range 0..100; model default `0` | The percentage of search traffic, from 0 to 100, to send to the cloned cluster. The rest goes to the primary cluster. |

### TrafficSplitStatus

- Kind: enum
- The status of a traffic shift.

| Value | Description |
|---|---|
| `InProgress` |  |
| `Completed` |  |
| `Failed` |  |

### TrafficStrategy

- Kind: enum
- The strategy used to shift traffic between the primary and cloned clusters.

| Value | Description |
|---|---|
| `ShiftReadTrafficPercent` |  |

### UpgradeHistory

- Kind: structure
- History of the last 10 upgrades and upgrade eligibility checks for an Amazon OpenSearch Service domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UpgradeName` | string | no |  | A string that describes the upgrade. |
| `StartTimestamp` | timestamp | no |  | UTC timestamp at which the upgrade API call was made, in the format `yyyy-MM-ddTHH:mm:ssZ`. |
| `UpgradeStatus` | [UpgradeStatus](shapes-3.md#upgradestatus) | no |  | The current status of the upgrade. The status can take one of the following values:<br>- In Progress<br>- Succeeded<br>- Succeeded with Issues<br>- Failed |
| `StepsList` | list<[UpgradeStepItem](shapes-3.md#upgradestepitem)> | no |  | A list of each step performed as part of a specific upgrade or upgrade eligibility check. |

### UpgradeStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_PROGRESS` |  |
| `SUCCEEDED` |  |
| `SUCCEEDED_WITH_ISSUES` |  |
| `FAILED` |  |

### UpgradeStep

- Kind: enum

| Value | Description |
|---|---|
| `PRE_UPGRADE_CHECK` |  |
| `SNAPSHOT` |  |
| `UPGRADE` |  |

### UpgradeStepItem

- Kind: structure
- Represents a single step of an upgrade or upgrade eligibility check workflow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UpgradeStep` | [UpgradeStep](shapes-3.md#upgradestep) | no |  | One of three steps that an upgrade or upgrade eligibility check goes through:<br>- PreUpgradeCheck<br>- Snapshot<br>- Upgrade |
| `UpgradeStepStatus` | [UpgradeStatus](shapes-3.md#upgradestatus) | no |  | The current status of the upgrade. The status can take one of the following values:<br>- In Progress<br>- Succeeded<br>- Succeeded with Issues<br>- Failed |
| `Issues` | list<string> | no |  | A list of strings containing detailed information about the errors encountered in a particular step. |
| `ProgressPercent` | double | no |  | The floating point value representing the progress percentage of a particular step. |

### UseCaseStatus

- Kind: structure
- The status of the use case for the domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [DomainUseCase](shapes-1.md#domainusecase) | yes |  | The use case configured for the domain. |
| `Status` | [OptionStatus](shapes-2.md#optionstatus) | yes |  | The current status of the use case for the domain. |

### VPCDerivedInfo

- Kind: structure
- Information about the subnets and security groups for an Amazon OpenSearch Service domain provisioned within a virtual private cloud (VPC). For more information, see [Launching your Amazon OpenSearch Service domains using a VPC](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/vpc.html). This information only exists if the domain was created with `VPCOptions`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VPCId` | string | no |  | The ID for your VPC. Amazon VPC generates this value when you create a VPC. |
| `SubnetIds` | list<string> | no |  | A list of subnet IDs associated with the VPC endpoints for the domain. |
| `AvailabilityZones` | list<string> | no |  | The list of Availability Zones associated with the VPC subnets. |
| `SecurityGroupIds` | list<string> | no |  | The list of security group IDs associated with the VPC endpoints for the domain. |
| `EgressEnabled` | boolean | no |  | Indicates whether egress traffic from the domain is routed through the customer VPC. When `true`, outbound traffic flows through the VPC. When `false`, outbound traffic goes through the public internet. |

### VPCDerivedInfoStatus

- Kind: structure
- Status of the VPC options for a specified domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [VPCDerivedInfo](shapes-3.md#vpcderivedinfo) | yes |  | The VPC options for the specified domain. |
| `Status` | [OptionStatus](shapes-2.md#optionstatus) | yes |  | The status of the VPC options for the specified domain. |

### VPCOptions

- Kind: structure
- Options to specify the subnets and security groups for an Amazon OpenSearch Service VPC endpoint. For more information, see [Launching your Amazon OpenSearch Service domains using a VPC](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/vpc.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetIds` | list<string> | no |  | A list of subnet IDs associated with the VPC endpoints for the domain. If your domain uses multiple Availability Zones, you need to provide two subnet IDs, one per zone. Otherwise, provide only one. |
| `SecurityGroupIds` | list<string> | no |  | The list of security group IDs associated with the VPC endpoints for the domain. If you do not provide a security group ID, OpenSearch Service uses the default security group for the VPC. |
| `EgressEnabled` | boolean | no |  | Controls whether egress traffic from the domain is routed through the customer VPC. When `true`, outbound traffic flows through the VPC. When `false`, outbound traffic goes through the public internet. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- An exception for accessing or deleting a resource that doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A description of the error. |

### ValidationFailure

- Kind: structure
- A validation failure that occurred as the result of a pre-update validation check (verbose dry run) on a domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Code` | string | no |  | The error code of the failure. |
| `Message` | string | no |  | A message corresponding to the failure. |
| `Severity` | [ValidationFailureSeverity](shapes-3.md#validationfailureseverity) | no |  | The severity of the validation failure. |

### ValidationFailureSeverity

- Kind: enum

| Value | Description |
|---|---|
| `Critical` |  |
| `Warning` |  |

### VersionStatus

- Kind: structure
- The status of the the OpenSearch or Elasticsearch version options for the specified Amazon OpenSearch Service domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | string | yes | length 14..18; pattern `^Elasticsearch_[0-9]{1}\.[0-9]{1,2}$\|^OpenSearch_[0-9]{1,2}\.[0-9]{1,2}$` | The OpenSearch or Elasticsearch version for the specified domain. |
| `Status` | [OptionStatus](shapes-2.md#optionstatus) | yes |  | The status of the version options for the specified domain. |

### VolumeType

- Kind: enum
- The type of EBS volume that a domain uses. For more information, see [Configuring EBS-based storage](https://docs.aws.amazon.com/opensearch-service/latest/developerguide/opensearch-createupdatedomains.html#opensearch-createdomain-configure-ebs).

| Value | Description |
|---|---|
| `standard` |  |
| `gp2` |  |
| `io1` |  |
| `gp3` |  |

### VpcEndpoint

- Kind: structure
- The connection endpoint for connecting to an Amazon OpenSearch Service domain through a proxy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcEndpointId` | string | no | length 5..256; pattern `^aos-[a-zA-Z0-9]*$` | The unique identifier of the endpoint. |
| `VpcEndpointOwner` | string | no | pattern `^[0-9]+$` | The creator of the endpoint. |
| `DomainArn` | string | no | length 1..512; pattern `^arn:aws[a-z\-]*:[a-z]+:[a-z0-9\-]+:[0-9]+:domain\/[a-z0-9\-]+$` | The Amazon Resource Name (ARN) of the domain associated with the endpoint. |
| `VpcOptions` | [VPCDerivedInfo](shapes-3.md#vpcderivedinfo) | no |  | Options to specify the subnets and security groups for an Amazon OpenSearch Service VPC endpoint. |
| `Status` | [VpcEndpointStatus](shapes-3.md#vpcendpointstatus) | no |  | The current status of the endpoint. |
| `Endpoint` | string | no | pattern `^[A-Za-z0-9\-\.]+$` | The connection endpoint ID for connecting to the domain. |

### VpcEndpointError

- Kind: structure
- Error information when attempting to describe an Amazon OpenSearch Service-managed VPC endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcEndpointId` | string | no | length 5..256; pattern `^aos-[a-zA-Z0-9]*$` | The unique identifier of the endpoint. |
| `ErrorCode` | [VpcEndpointErrorCode](shapes-3.md#vpcendpointerrorcode) | no |  | The code associated with the error. |
| `ErrorMessage` | string | no |  | A message describing the error. |

### VpcEndpointErrorCode

- Kind: enum

| Value | Description |
|---|---|
| `ENDPOINT_NOT_FOUND` |  |
| `SERVER_ERROR` |  |

### VpcEndpointStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATING` |  |
| `CREATE_FAILED` |  |
| `ACTIVE` |  |
| `UPDATING` |  |
| `UPDATE_FAILED` |  |
| `DELETING` |  |
| `DELETE_FAILED` |  |

### VpcEndpointSummary

- Kind: structure
- Summary information for an Amazon OpenSearch Service-managed VPC endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcEndpointId` | string | no | length 5..256; pattern `^aos-[a-zA-Z0-9]*$` | The unique identifier of the endpoint. |
| `VpcEndpointOwner` | string | no |  | The creator of the endpoint. |
| `DomainArn` | string | no | length 1..512; pattern `^arn:aws[a-z\-]*:[a-z]+:[a-z0-9\-]+:[0-9]+:domain\/[a-z0-9\-]+$` | The Amazon Resource Name (ARN) of the domain associated with the endpoint. |
| `Status` | [VpcEndpointStatus](shapes-3.md#vpcendpointstatus) | no |  | The current status of the endpoint. |

### WindowStartTime

- Kind: structure
- The desired start time for an [off-peak maintenance window](https://docs.aws.amazon.com/opensearch-service/latest/APIReference/API_OffPeakWindow.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Hours` | long | yes | range 0..23; model default `0` | The start hour of the window in Coordinated Universal Time (UTC), using 24-hour time. For example, `17` refers to 5:00 P.M. UTC. |
| `Minutes` | long | yes | range 0..59; model default `0` | The start minute of the window, in UTC. |

### WorkspaceConfigurationInput

- Kind: structure
- Configuration for creating a new workspace when attaching a data source to an OpenSearch application. The workspace is created after the data source is successfully attached.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the workspace to create. Must be between 1 and 40 characters and can contain alphanumeric characters, parentheses, brackets, hyphens, underscores, and spaces. |
| `workspaceType` | string | yes |  | The type of workspace to create, which determines the use-case features enabled for the workspace. Valid values are `OBSERVABILITY`, `SECURITY_ANALYTICS`, and `SEARCH`. |

### ZoneAwarenessConfig

- Kind: structure
- The zone awareness configuration for an Amazon OpenSearch Service domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZoneCount` | integer | no |  | If you enabled multiple Availability Zones, this value is the number of zones that you want the domain to use. Valid values are `2` and `3`. If your domain is provisioned within a VPC, this value be equal to number of subnets. |

### ZoneStatus

- Kind: enum

| Value | Description |
|---|---|
| `Active` |  |
| `StandBy` |  |
| `NotAvailable` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/opensearch/service/2021-01-01/opensearch-2021-01-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: members of the data type `DomainConfig`: the model description of `SnapshotOptions` says "DEPRECATED. Container for parameters required to configure automated snapshots of domain indexes.".
- Deprecated: members of the data type `DomainStatus`: the model description of `SnapshotOptions` says "DEPRECATED. Container for parameters required to configure automated snapshots of domain indexes.".

## Related

- [README](README.md)
