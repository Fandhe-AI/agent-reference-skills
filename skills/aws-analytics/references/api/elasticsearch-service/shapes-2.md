---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elasticsearch-service/service/2015-01-01/elasticsearch-service-2015-01-01.json
---

# Amazon Elasticsearch Service data types (elasticsearch-service) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `elasticsearch-service`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elasticsearch-service/service/2015-01-01/elasticsearch-service-2015-01-01.json#L10065-L10078 (shape `TrafficStrategy`, lines 10065-10078 of the model file, verbatim):

```json
    "com.amazonaws.elasticsearchservice#TrafficStrategy": {
      "type": "enum",
      "members": {
        "SHIFT_READ_TRAFFIC_PERCENT": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "ShiftReadTrafficPercent"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The strategy used to shift traffic between the primary and cloned clusters.</p>"
      }
    },
```

## Options / Props

### ChangeProgressStatusDetails

- Kind: structure
- The progress details of a specific domain configuration change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChangeId` | string | no | pattern `^\p{XDigit}{8}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{4}-\p{XDigit}{12}$` | The unique change identifier associated with a specific domain configuration change. |
| `StartTime` | timestamp | no |  | The time at which the configuration change is made on the domain. |
| `Status` | [OverallChangeStatus](shapes-1.md#overallchangestatus) | no |  | The overall status of the domain configuration change. This field can take the following values: `PENDING`, `PROCESSING`, `COMPLETED` and `FAILED` |
| `PendingProperties` | list<string> | no |  | The list of properties involved in the domain configuration change that are still in pending. |
| `CompletedProperties` | list<string> | no |  | The list of properties involved in the domain configuration change that are completed. |
| `TotalNumberOfStages` | integer | no | model default `0` | The total number of stages required for the configuration change. |
| `ChangeProgressStages` | list<[ChangeProgressStage](shapes-1.md#changeprogressstage)> | no |  | The specific stages that the domain is going through to perform the configuration change. |
| `ConfigChangeStatus` | [ConfigChangeStatus](shapes-1.md#configchangestatus) | no |  | The current status of the configuration change. |
| `LastUpdatedTime` | timestamp | no |  | The last time that the status of the configuration change was updated. |
| `InitiatedBy` | [InitiatedBy](shapes-1.md#initiatedby) | no |  | The IAM principal who initiated the configuration change. |
| `ClonedBlueGreenUpgradeDetails` | [ClonedBlueGreenUpgradeDetails](shapes-2.md#clonedbluegreenupgradedetails) | no |  | Details about a cloned blue/green upgrade, when the change is one. |

### ClonedBlueGreenUpgradeDetails

- Kind: structure
- The state of a cloned blue/green upgrade. Members that don't apply are omitted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrafficSplit` | [TrafficPercents](shapes-2.md#trafficpercents) | no |  | The current split of search traffic between the primary and cloned clusters. |
| `ScheduledAction` | [ClonedBlueGreenScheduledAction](shapes-1.md#clonedbluegreenscheduledaction) | no |  | The action that the service takes automatically if you don't act before the scheduled time. |
| `RetentionInHours` | integer | no |  | The retention period, in hours, for the cluster that you cut over from. |

### EBSOptions

- Kind: structure
- Options to enable, disable, and specify the properties of EBS storage volumes. For more information, see [Configuring EBS-based Storage](http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-createupdatedomains.html#es-createdomain-configure-ebs).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EBSEnabled` | boolean | no |  | Specifies whether EBS-based storage is enabled. |
| `VolumeType` | [VolumeType](shapes-2.md#volumetype) | no |  | Specifies the volume type for EBS-based storage. |
| `VolumeSize` | integer | no |  | Integer to specify the size of an EBS volume. |
| `Iops` | integer | no |  | Specifies the IOPS for Provisioned IOPS And GP3 EBS volume (SSD). |
| `Throughput` | integer | no |  | Specifies the Throughput for GP3 EBS volume (SSD). |

### EBSOptionsStatus

- Kind: structure
- Status of the EBS options for the specified Elasticsearch domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [EBSOptions](shapes-2.md#ebsoptions) | yes |  | Specifies the EBS options for the specified Elasticsearch domain. |
| `Status` | [OptionStatus](shapes-1.md#optionstatus) | yes |  | Specifies the status of the EBS options for the specified Elasticsearch domain. |

### ElasticsearchClusterConfig

- Kind: structure
- Specifies the configuration for the domain cluster, such as the type and number of instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | [ESPartitionInstanceType](shapes-1.md#espartitioninstancetype) | no |  | The instance type for an Elasticsearch cluster. UltraWarm instance types are not supported for data instances. |
| `InstanceCount` | integer | no |  | The number of instances in the specified domain cluster. |
| `DedicatedMasterEnabled` | boolean | no |  | A boolean value to indicate whether a dedicated master node is enabled. See [About Dedicated Master Nodes](http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-managedomains.html#es-managedomains-dedicatedmasternodes) for more information. |
| `ZoneAwarenessEnabled` | boolean | no |  | A boolean value to indicate whether zone awareness is enabled. See [About Zone Awareness](http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-managedomains.html#es-managedomains-zoneawareness) for more information. |
| `ZoneAwarenessConfig` | [ZoneAwarenessConfig](shapes-2.md#zoneawarenessconfig) | no |  | Specifies the zone awareness configuration for a domain when zone awareness is enabled. |
| `DedicatedMasterType` | [ESPartitionInstanceType](shapes-1.md#espartitioninstancetype) | no |  | The instance type for a dedicated master node. |
| `DedicatedMasterCount` | integer | no |  | Total number of dedicated master nodes, active and on standby, for the cluster. |
| `WarmEnabled` | boolean | no |  | True to enable warm storage. |
| `WarmType` | [ESWarmPartitionInstanceType](shapes-1.md#eswarmpartitioninstancetype) | no |  | The instance type for the Elasticsearch cluster's warm nodes. |
| `WarmCount` | integer | no |  | The number of warm nodes in the cluster. |
| `ColdStorageOptions` | [ColdStorageOptions](shapes-1.md#coldstorageoptions) | no |  | Specifies the `ColdStorageOptions` config for Elasticsearch Domain |

### ElasticsearchClusterConfigStatus

- Kind: structure
- Specifies the configuration status for the specified Elasticsearch domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [ElasticsearchClusterConfig](shapes-2.md#elasticsearchclusterconfig) | yes |  | Specifies the cluster configuration for the specified Elasticsearch domain. |
| `Status` | [OptionStatus](shapes-1.md#optionstatus) | yes |  | Specifies the status of the configuration for the specified Elasticsearch domain. |

### ElasticsearchDomainConfig

- Kind: structure
- The configuration of an Elasticsearch domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ElasticsearchVersion` | [ElasticsearchVersionStatus](shapes-1.md#elasticsearchversionstatus) | no |  | String of format X.Y to specify version for the Elasticsearch domain. |
| `ElasticsearchClusterConfig` | [ElasticsearchClusterConfigStatus](shapes-2.md#elasticsearchclusterconfigstatus) | no |  | Specifies the `ElasticsearchClusterConfig` for the Elasticsearch domain. |
| `EBSOptions` | [EBSOptionsStatus](shapes-2.md#ebsoptionsstatus) | no |  | Specifies the `EBSOptions` for the Elasticsearch domain. |
| `AccessPolicies` | [AccessPoliciesStatus](shapes-1.md#accesspoliciesstatus) | no |  | IAM access policy as a JSON-formatted string. |
| `SnapshotOptions` | [SnapshotOptionsStatus](shapes-1.md#snapshotoptionsstatus) | no |  | Specifies the `SnapshotOptions` for the Elasticsearch domain. |
| `VPCOptions` | [VPCDerivedInfoStatus](shapes-2.md#vpcderivedinfostatus) | no |  | The `VPCOptions` for the specified domain. For more information, see [VPC Endpoints for Amazon Elasticsearch Service Domains](http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-vpc.html). |
| `CognitoOptions` | [CognitoOptionsStatus](shapes-1.md#cognitooptionsstatus) | no |  | The `CognitoOptions` for the specified domain. For more information, see [Amazon Cognito Authentication for Kibana](http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-cognito-auth.html). |
| `EncryptionAtRestOptions` | [EncryptionAtRestOptionsStatus](shapes-1.md#encryptionatrestoptionsstatus) | no |  | Specifies the `EncryptionAtRestOptions` for the Elasticsearch domain. |
| `NodeToNodeEncryptionOptions` | [NodeToNodeEncryptionOptionsStatus](shapes-1.md#nodetonodeencryptionoptionsstatus) | no |  | Specifies the `NodeToNodeEncryptionOptions` for the Elasticsearch domain. |
| `AdvancedOptions` | [AdvancedOptionsStatus](shapes-1.md#advancedoptionsstatus) | no |  | Specifies the `AdvancedOptions` for the domain. See [Configuring Advanced Options](http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-createupdatedomains.html#es-createdomain-configure-advanced-options) for more information. |
| `LogPublishingOptions` | [LogPublishingOptionsStatus](shapes-1.md#logpublishingoptionsstatus) | no |  | Log publishing options for the given domain. |
| `CatalogOptions` | [CatalogOptionsStatus](shapes-1.md#catalogoptionsstatus) | no |  | The catalog options configured for the given domain and their current status. |
| `DomainEndpointOptions` | [DomainEndpointOptionsStatus](shapes-1.md#domainendpointoptionsstatus) | no |  | Specifies the `DomainEndpointOptions` for the Elasticsearch domain. |
| `AdvancedSecurityOptions` | [AdvancedSecurityOptionsStatus](shapes-1.md#advancedsecurityoptionsstatus) | no |  | Specifies `AdvancedSecurityOptions` for the domain. |
| `AutoTuneOptions` | [AutoTuneOptionsStatus](shapes-1.md#autotuneoptionsstatus) | no |  | Specifies `AutoTuneOptions` for the domain. |
| `ChangeProgressDetails` | [ChangeProgressDetails](shapes-1.md#changeprogressdetails) | no |  | Specifies change details of the domain configuration change. |
| `ModifyingProperties` | list<[ModifyingProperties](shapes-1.md#modifyingproperties)> | no |  | Information about the domain properties that are currently being modified. |
| `DeploymentStrategyOptions` | [DeploymentStrategyOptionsStatus](shapes-1.md#deploymentstrategyoptionsstatus) | no |  | Specifies `DeploymentStrategyOptions` for the domain. |
| `AutomatedSnapshotPauseOptions` | [AutomatedSnapshotPauseOptionsStatus](shapes-1.md#automatedsnapshotpauseoptionsstatus) | no |  | Specifies `AutomatedSnapshotPauseOptions` for the domain. |
| `UseCase` | [UseCaseStatus](shapes-2.md#usecasestatus) | no |  | The use case configured for the domain. |
| `EngineMode` | [EngineModeStatus](shapes-1.md#enginemodestatus) | no |  | The engine mode configured for the domain. |

### ElasticsearchDomainStatus

- Kind: structure
- The current status of an Elasticsearch domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainId` | string | yes | length 1..64 | The unique identifier for the specified Elasticsearch domain. |
| `DomainName` | string | yes | length 3..28; pattern `^[a-z][a-z0-9\-]+$` | The name of an Elasticsearch domain. Domain names are unique across the domains owned by an account within an AWS region. Domain names start with a letter or number and can contain the following characters: a-z (lowercase), 0-9, and - (hyphen). |
| `ARN` | string | yes |  | The Amazon resource name (ARN) of an Elasticsearch domain. See [Identifiers for IAM Entities](http://docs.aws.amazon.com/IAM/latest/UserGuide/index.html?Using_Identifiers.html) in Using AWS Identity and Access Management for more information. |
| `Created` | boolean | no |  | The domain creation status. `True` if the creation of an Elasticsearch domain is complete. `False` if domain creation is still in progress. |
| `Deleted` | boolean | no |  | The domain deletion status. `True` if a delete request has been received for the domain but resource cleanup is still in progress. `False` if the domain has not been deleted. Once domain deletion is complete, the status of the domain is no longer returned. |
| `Endpoint` | string | no |  | The Elasticsearch domain endpoint that you use to submit index and search requests. |
| `Endpoints` | map<string, string> | no |  | Map containing the Elasticsearch domain endpoints used to submit index and search requests. Example `key, value`: `'vpc','vpc-endpoint-h2dsd34efgyghrtguk5gt6j2foh4.us-east-1.es.amazonaws.com'`. |
| `Processing` | boolean | no |  | The status of the Elasticsearch domain configuration. `True` if Amazon Elasticsearch Service is processing configuration changes. `False` if the configuration is active. |
| `UpgradeProcessing` | boolean | no |  | The status of an Elasticsearch domain version upgrade. `True` if Amazon Elasticsearch Service is undergoing a version upgrade. `False` if the configuration is active. |
| `ElasticsearchVersion` | string | no | pattern `^[0-9]{1}\.[0-9]{1,2}$\|^OpenSearch_[0-9]{1,2}\.[0-9]{1,2}$\|^OS_[0-9]{1,2}\.[0-9]{1,2}$` |  |
| `ElasticsearchClusterConfig` | [ElasticsearchClusterConfig](shapes-2.md#elasticsearchclusterconfig) | yes |  | The type and number of instances in the domain cluster. |
| `EBSOptions` | [EBSOptions](shapes-2.md#ebsoptions) | no |  | The `EBSOptions` for the specified domain. See [Configuring EBS-based Storage](http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-createupdatedomains.html#es-createdomain-configure-ebs) for more information. |
| `AccessPolicies` | string | no |  | IAM access policy as a JSON-formatted string. |
| `SnapshotOptions` | [SnapshotOptions](shapes-1.md#snapshotoptions) | no |  | Specifies the status of the `SnapshotOptions` |
| `VPCOptions` | [VPCDerivedInfo](shapes-2.md#vpcderivedinfo) | no |  | The `VPCOptions` for the specified domain. For more information, see [VPC Endpoints for Amazon Elasticsearch Service Domains](http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-vpc.html). |
| `CognitoOptions` | [CognitoOptions](shapes-1.md#cognitooptions) | no |  | The `CognitoOptions` for the specified domain. For more information, see [Amazon Cognito Authentication for Kibana](http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-cognito-auth.html). |
| `EncryptionAtRestOptions` | [EncryptionAtRestOptions](shapes-1.md#encryptionatrestoptions) | no |  | Specifies the status of the `EncryptionAtRestOptions`. |
| `NodeToNodeEncryptionOptions` | [NodeToNodeEncryptionOptions](shapes-1.md#nodetonodeencryptionoptions) | no |  | Specifies the status of the `NodeToNodeEncryptionOptions`. |
| `AdvancedOptions` | map<string, string> | no |  | Specifies the status of the `AdvancedOptions` |
| `LogPublishingOptions` | map<[LogType](shapes-1.md#logtype), [LogPublishingOption](shapes-1.md#logpublishingoption)> | no |  | Log publishing options for the given domain. |
| `CatalogOptions` | [CatalogOptions](shapes-1.md#catalogoptions) | no |  | The catalog options for the given domain. |
| `ServiceSoftwareOptions` | [ServiceSoftwareOptions](shapes-1.md#servicesoftwareoptions) | no |  | The current status of the Elasticsearch domain's service software. |
| `DomainEndpointOptions` | [DomainEndpointOptions](shapes-1.md#domainendpointoptions) | no |  | The current status of the Elasticsearch domain's endpoint options. |
| `AdvancedSecurityOptions` | [AdvancedSecurityOptions](shapes-1.md#advancedsecurityoptions) | no |  | The current status of the Elasticsearch domain's advanced security options. |
| `AutoTuneOptions` | [AutoTuneOptionsOutput](shapes-1.md#autotuneoptionsoutput) | no |  | The current status of the Elasticsearch domain's Auto-Tune options. |
| `ChangeProgressDetails` | [ChangeProgressDetails](shapes-1.md#changeprogressdetails) | no |  | Specifies change details of the domain configuration change. |
| `DomainProcessingStatus` | [DomainProcessingStatusType](shapes-1.md#domainprocessingstatustype) | no |  | The status of any changes that are currently in progress for the domain. |
| `ModifyingProperties` | list<[ModifyingProperties](shapes-1.md#modifyingproperties)> | no |  | Information about the domain properties that are currently being modified. |
| `DeploymentStrategyOptions` | [DeploymentStrategyOptions](shapes-1.md#deploymentstrategyoptions) | no |  | The current status of the Elasticsearch domain's deployment strategy options. |
| `AutomatedSnapshotPauseOptions` | [AutomatedSnapshotPauseOptions](shapes-1.md#automatedsnapshotpauseoptions) | no |  | The current status of the Elasticsearch domain's automated snapshot pause options. |
| `UseCase` | [DomainUseCase](shapes-1.md#domainusecase) | no |  | The primary use case for the domain. |
| `EngineMode` | [DomainEngineMode](shapes-1.md#domainenginemode) | no |  | The engine mode for the domain. |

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
| `Current` | [TrafficPercents](shapes-2.md#trafficpercents) | yes |  | The traffic split currently in effect. |
| `Target` | [TrafficPercents](shapes-2.md#trafficpercents) | yes |  | The requested traffic split. |
| `Status` | [TrafficSplitStatus](shapes-2.md#trafficsplitstatus) | yes |  | The status of the traffic shift. |

### TrafficSplitRequestOptions

- Kind: structure
- The traffic shift to perform for a cloned blue/green upgrade.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Strategy` | [TrafficStrategy](shapes-2.md#trafficstrategy) | yes |  | The traffic shifting strategy. The only valid value is `ShiftReadTrafficPercent`. |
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
- History of the last 10 Upgrades and Upgrade Eligibility Checks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UpgradeName` | string | no |  | A string that describes the update briefly |
| `StartTimestamp` | timestamp | no |  | UTC Timestamp at which the Upgrade API call was made in "yyyy-MM-ddTHH:mm:ssZ" format. |
| `UpgradeStatus` | [UpgradeStatus](shapes-2.md#upgradestatus) | no |  | The overall status of the update. The status can take one of the following values:<br>- In Progress<br>- Succeeded<br>- Succeeded with Issues<br>- Failed |
| `StepsList` | list<[UpgradeStepItem](shapes-2.md#upgradestepitem)> | no |  | A list of `UpgradeStepItem` s representing information about each step performed as pard of a specific Upgrade or Upgrade Eligibility Check. |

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
- Represents a single step of the Upgrade or Upgrade Eligibility Check workflow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UpgradeStep` | [UpgradeStep](shapes-2.md#upgradestep) | no |  | Represents one of 3 steps that an Upgrade or Upgrade Eligibility Check does through:<br>- PreUpgradeCheck<br>- Snapshot<br>- Upgrade |
| `UpgradeStepStatus` | [UpgradeStatus](shapes-2.md#upgradestatus) | no |  | The status of a particular step during an upgrade. The status can take one of the following values:<br>- In Progress<br>- Succeeded<br>- Succeeded with Issues<br>- Failed |
| `Issues` | list<string> | no |  | A list of strings containing detailed information about the errors encountered in a particular step. |
| `ProgressPercent` | double | no |  | The Floating point value representing progress percentage of a particular step. |

### UseCaseStatus

- Kind: structure
- The status of the use case for the domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [DomainUseCase](shapes-1.md#domainusecase) | yes |  | The use case configured for the domain. |
| `Status` | [OptionStatus](shapes-1.md#optionstatus) | yes |  | The current status of the use case for the domain. |

### VPCDerivedInfo

- Kind: structure
- Options to specify the subnets and security groups for VPC endpoint. For more information, see [VPC Endpoints for Amazon Elasticsearch Service Domains](http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-vpc.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VPCId` | string | no |  | The VPC Id for the Elasticsearch domain. Exists only if the domain was created with VPCOptions. |
| `SubnetIds` | list<string> | no |  | Specifies the subnets for VPC endpoint. |
| `AvailabilityZones` | list<string> | no |  | The availability zones for the Elasticsearch domain. Exists only if the domain was created with VPCOptions. |
| `SecurityGroupIds` | list<string> | no |  | Specifies the security groups for VPC endpoint. |

### VPCDerivedInfoStatus

- Kind: structure
- Status of the VPC options for the specified Elasticsearch domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Options` | [VPCDerivedInfo](shapes-2.md#vpcderivedinfo) | yes |  | Specifies the VPC options for the specified Elasticsearch domain. |
| `Status` | [OptionStatus](shapes-1.md#optionstatus) | yes |  | Specifies the status of the VPC options for the specified Elasticsearch domain. |

### VPCOptions

- Kind: structure
- Options to specify the subnets and security groups for VPC endpoint. For more information, see [VPC Endpoints for Amazon Elasticsearch Service Domains](http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-vpc.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetIds` | list<string> | no |  | Specifies the subnets for VPC endpoint. |
| `SecurityGroupIds` | list<string> | no |  | Specifies the security groups for VPC endpoint. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- An exception for missing / invalid input fields. Gives http status code of 400.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | A description of the error. |

### VolumeType

- Kind: enum
- The type of EBS volume, standard, gp2, gp3 or io1. See [Configuring EBS-based Storage](http://docs.aws.amazon.com/elasticsearch-service/latest/developerguide/es-createupdatedomains.html#es-createdomain-configure-ebs)for more information.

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
| `VpcOptions` | [VPCDerivedInfo](shapes-2.md#vpcderivedinfo) | no |  | Options to specify the subnets and security groups for an Amazon OpenSearch Service VPC endpoint. |
| `Status` | [VpcEndpointStatus](shapes-2.md#vpcendpointstatus) | no |  | The current status of the endpoint. |
| `Endpoint` | string | no | pattern `^[A-Za-z0-9\-\.]+$` | The connection endpoint ID for connecting to the domain. |

### VpcEndpointError

- Kind: structure
- Error information when attempting to describe an Amazon OpenSearch Service-managed VPC endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcEndpointId` | string | no | length 5..256; pattern `^aos-[a-zA-Z0-9]*$` | The unique identifier of the endpoint. |
| `ErrorCode` | [VpcEndpointErrorCode](shapes-2.md#vpcendpointerrorcode) | no |  | The code associated with the error. |
| `ErrorMessage` | string | no |  | A message describing the error. |

### VpcEndpointErrorCode

- Kind: enum
- Specifies the error code of the failure encountered while describing the VPC endpoint:<br>- ENDPOINT_NOT_FOUND: Indicates that the requested VPC endpoint does not exist.<br>- SERVER_ERROR: Indicates the describe endpoint operation failed due to an internal server error.

| Value | Description |
|---|---|
| `ENDPOINT_NOT_FOUND` |  |
| `SERVER_ERROR` |  |

### VpcEndpointStatus

- Kind: enum
- Specifies the current status of the VPC endpoint:<br>- CREATING: Indicates that the VPC endpoint is currently being created.<br>- CREATE_FAILED: Indicates that the VPC endpoint creation failed.<br>- ACTIVE: Indicates that the VPC endpoint is currently active.<br>- UPDATING: Indicates that the VPC endpoint is currently being updated.<br>- UPDATE_FAILED: Indicates that the VPC endpoint update failed.<br>- DELETING: Indicates that the VPC endpoint is currently being deleted.<br>- DELETE_FAILED: Indicates that the VPC endpoint deletion failed.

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
| `Status` | [VpcEndpointStatus](shapes-2.md#vpcendpointstatus) | no |  | The current status of the endpoint. |

### ZoneAwarenessConfig

- Kind: structure
- Specifies the zone awareness configuration for the domain cluster, such as the number of availability zones.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZoneCount` | integer | no |  | An integer value to indicate the number of availability zones for a domain when zone awareness is enabled. This should be equal to number of subnets if VPC endpoints is enabled |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elasticsearch-service/service/2015-01-01/elasticsearch-service-2015-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
