---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/drs/service/2020-02-26/drs-2020-02-26.json
---

# Elastic Disaster Recovery Service data types (drs)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `drs`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/drs/service/2020-02-26/drs-2020-02-26.json#L30-L43 (shape `Account`, lines 30-43 of the model file, verbatim):

```json
    "com.amazonaws.drs#Account": {
      "type": "structure",
      "members": {
        "accountID": {
          "target": "com.amazonaws.drs#AccountID",
          "traits": {
            "smithy.api#documentation": "<p>Account ID of AWS account.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>AWS account.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..65536 |  |
| `code` | string | no | length 0..65536 |  |

### Account

- Kind: structure
- AWS account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountID` | string | no | length 12..12; pattern `[0-9]{12,}` | Account ID of AWS account. |

### CPU

- Kind: structure
- Information about a server's CPU.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `cores` | long | no | range 0..; model default `0` | The number of CPU cores. |
| `modelName` | string | no | length 0..256 | The model name of the CPU. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request could not be completed due to a conflict with the current state of the target resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..65536 |  |
| `code` | string | no | length 0..65536 |  |
| `resourceId` | string | no | length 0..65536 | The ID of the resource. |
| `resourceType` | string | no | length 0..65536 | The type of the resource. |

### ConversionProperties

- Kind: structure
- Properties of a conversion job

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `volumeToConversionMap` | map<string, map<string, string>> | no |  | A mapping between the volumes being converted and the converted snapshot ids |
| `rootVolumeName` | string | no | length 0..65536 | The root volume name of a conversion job |
| `forceUefi` | boolean | no |  | Whether the volume being converted uses UEFI or not |
| `dataTimestamp` | string | no | length 0..65536 | The timestamp of when the snapshot being converted was taken |
| `volumeToVolumeSize` | map<string, long> | no |  | A mapping between the volumes and their sizes |
| `volumeToProductCodes` | map<string, list<[ProductCode](shapes-1.md#productcode)>> | no |  | A mapping between the volumes being converted and the product codes associated with them |

### DataReplicationError

- Kind: structure
- Error in data replication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | string | no |  | Error in data replication. |
| `rawError` | string | no | length 0..65536 | Error in data replication. |

### DataReplicationInfo

- Kind: structure
- Information about Data Replication

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lagDuration` | string | no | length 1..64 | Data replication lag duration. |
| `etaDateTime` | string | no | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | An estimate of when the data replication will be completed. |
| `replicatedDisks` | list<[DataReplicationInfoReplicatedDisk](shapes-1.md#datareplicationinforeplicateddisk)> | no | length 0..60 | The disks that should be replicated. |
| `dataReplicationState` | string | no |  | The state of the data replication. |
| `dataReplicationInitiation` | [DataReplicationInitiation](shapes-1.md#datareplicationinitiation) | no |  | Information about whether the data replication has been initiated. |
| `dataReplicationError` | [DataReplicationError](shapes-1.md#datareplicationerror) | no |  | Error in data replication. |
| `stagingAvailabilityZone` | string | no | length 0..255; pattern `^(us(-gov)?\|ap\|ca\|cn\|eu\|eusc\|sa\|af\|me\|mx\|il)-([a-z]{2}-)?(central\|north\|(north(?:east\|west))\|south\|south(?:east\|west)\|east\|west)-[0-9](-[a-z]{3}-[0-9]+)?[a-z]$` | AWS Availability zone into which data is being replicated. |
| `stagingOutpostArn` | string | no | length 20..255; pattern `^arn:aws([a-z-]+)?:outposts:[a-z\d-]+:\d{12}:outpost/op-[a-f0-9]{17}$` | The ARN of the staging Outpost |

### DataReplicationInfoReplicatedDisk

- Kind: structure
- A disk that should be replicated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deviceName` | string | no | length 0..256 | The name of the device. |
| `totalStorageBytes` | long | no | range 0..; model default `0` | The total amount of data to be replicated in bytes. |
| `replicatedStorageBytes` | long | no | range 0..; model default `0` | The amount of data replicated so far in bytes. |
| `rescannedStorageBytes` | long | no | range 0..; model default `0` | The amount of data to be rescanned in bytes. |
| `backloggedStorageBytes` | long | no | range 0..; model default `0` | The size of the replication backlog in bytes. |
| `volumeStatus` | string | no |  | The status of the volume. |

### DataReplicationInitiation

- Kind: structure
- Data replication initiation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startDateTime` | string | no | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | The date and time of the current attempt to initiate data replication. |
| `nextAttemptDateTime` | string | no | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | The date and time of the next attempt to initiate data replication. |
| `steps` | list<[DataReplicationInitiationStep](shapes-1.md#datareplicationinitiationstep)> | no |  | The steps of the current attempt to initiate data replication. |

### DataReplicationInitiationStep

- Kind: structure
- Data replication initiation step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the step. |
| `status` | string | no |  | The status of the step. |

### DescribeJobsRequestFilters

- Kind: structure
- A set of filters by which to return Jobs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobIDs` | list<string> | no | length 0..1000 | An array of Job IDs that should be returned. An empty array means all jobs. |
| `fromDate` | string | no | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | The start date in a date range query. |
| `toDate` | string | no | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | The end date in a date range query. |

### DescribeRecoveryInstancesRequestFilters

- Kind: structure
- A set of filters by which to return Recovery Instances.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recoveryInstanceIDs` | list<string> | no | length 0..200 | An array of Recovery Instance IDs that should be returned. An empty array means all Recovery Instances. |
| `sourceServerIDs` | list<string> | no |  | An array of Source Server IDs for which associated Recovery Instances should be returned. |

### DescribeRecoverySnapshotsRequestFilters

- Kind: structure
- A set of filters by which to return Recovery Snapshots.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fromDateTime` | string | no | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | The start date in a date range query. |
| `toDateTime` | string | no | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | The end date in a date range query. |

### DescribeSourceNetworksRequestFilters

- Kind: structure
- A set of filters by which to return Source Networks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceNetworkIDs` | list<string> | no | length 0..100 | An array of Source Network IDs that should be returned. An empty array means all Source Networks. |
| `originAccountID` | string | no | length 12..12; pattern `[0-9]{12,}` | Filter Source Networks by account ID containing the protected VPCs. |
| `originRegion` | string | no | length 0..255; pattern `^(us(-gov)?\|ap\|ca\|cn\|eu\|eusc\|sa\|af\|me\|mx\|il)-([a-z]{2}-)?(central\|north\|(north(?:east\|west))\|south\|south(?:east\|west)\|east\|west)-[0-9]$` | Filter Source Networks by the region containing the protected VPCs. |

### DescribeSourceServersRequestFilters

- Kind: structure
- A set of filters by which to return Source Servers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceServerIDs` | list<string> | no | length 0..200 | An array of Source Servers IDs that should be returned. An empty array means all Source Servers. |
| `hardwareId` | string | no | length 0..256 | An ID that describes the hardware of the Source Server. This is either an EC2 instance id, a VMware uuid or a mac address. |
| `stagingAccountIDs` | list<string> | no | length 0..200 | An array of staging account IDs that extended source servers belong to. An empty array means all source servers will be shown. |

### Disk

- Kind: structure
- An object representing a data storage device on a server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deviceName` | string | no | length 0..256 | The disk or device name. |
| `bytes` | long | no | range 0..; model default `0` | The amount of storage on the disk in bytes. |

### ErrorDetail

- Kind: structure
- Error details for a failed operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | The error message. |
| `code` | string | yes |  | The error code. |

### EventResourceData

- Kind: union
- Properties of resource related to a job event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceNetworkData` | [SourceNetworkData](shapes-1.md#sourcenetworkdata) | no |  | Source Network properties. |

### ExecutionServerStepConfiguration

- Kind: structure
- Configuration for a `SERVER` type execution step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `servers` | list<[RecoveryPlanExecutionServer](shapes-1.md#recoveryplanexecutionserver)> | yes | length 1..100 | The list of servers in this execution step. |

### IdentificationHints

- Kind: structure
- Hints used to uniquely identify a machine.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fqdn` | string | no | length 0..256 | Fully Qualified Domain Name identification hint. |
| `hostname` | string | no | length 0..256 | Hostname identification hint. |
| `vmWareUuid` | string | no | length 0..256 | vCenter VM path identification hint. |
| `awsInstanceID` | string | no | length 0..255; pattern `^i-[0-9a-fA-F]{8,}$` | AWS Instance ID identification hint. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The request processing has failed because of an unknown error, exception or failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..65536 |  |
| `retryAfterSeconds` | long | no | range 0..; model default `0` | The number of seconds after which the request should be safe to retry. |

### Job

- Kind: structure
- A job is an asynchronous workflow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobID` | string | yes | length 24..24; pattern `^drsjob-[0-9a-zA-Z]{17}$` | The ID of the Job. |
| `arn` | string | no | length 20..2048; pattern `^arn:.{16,2044}$` | The ARN of a Job. |
| `type` | string | no |  | The type of the Job. |
| `initiatedBy` | string | no |  | A string representing who initiated the Job. |
| `creationDateTime` | string | no | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | The date and time of when the Job was created. |
| `endDateTime` | string | no | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | The date and time of when the Job ended. |
| `status` | string | no |  | The status of the Job. |
| `participatingServers` | list<[ParticipatingServer](shapes-1.md#participatingserver)> | no |  | A list of servers that the Job is acting upon. |
| `tags` | map<string, string> | no | sensitive | A list of tags associated with the Job. |
| `participatingResources` | list<[ParticipatingResource](shapes-1.md#participatingresource)> | no |  | A list of resources that the Job is acting upon. |

### JobLog

- Kind: structure
- A log outputted by a Job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logDateTime` | string | no | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | The date and time the log was taken. |
| `event` | string | no |  | The event represents the type of a log. |
| `eventData` | [JobLogEventData](shapes-1.md#joblogeventdata) | no |  | Metadata associated with a Job log. |

### JobLogEventData

- Kind: structure
- Metadata associated with a Job log.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceServerID` | string | no | length 19..19; pattern `^s-[0-9a-zA-Z]{17}$` | The ID of a Source Server. |
| `conversionServerID` | string | no | length 0..255; pattern `^i-[0-9a-fA-F]{8,}$` | The ID of a conversion server. |
| `targetInstanceID` | string | no | length 0..255; pattern `^i-[0-9a-fA-F]{8,}$` | The ID of a Recovery Instance. |
| `rawError` | string | no | length 0..65536 | A string representing a job error. |
| `conversionProperties` | [ConversionProperties](shapes-1.md#conversionproperties) | no |  | Properties of a conversion job |
| `eventResourceData` | [EventResourceData](shapes-1.md#eventresourcedata) | no |  | Properties of resource related to a job event. |
| `attemptCount` | long | no | range 0..9; model default `0` | Retries for this operation. |
| `maxAttemptsCount` | long | no | range 0..9; model default `0` | The maximum number of retries that will be attempted if this operation failed. |

### LaunchAction

- Kind: structure
- Launch action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actionId` | string | no | length 1..64; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` |  |
| `actionCode` | string | no | length 1..1011; pattern `^([A-Za-z0-9-/:])+$` | Launch action code. |
| `type` | string | no |  | Launch action type. |
| `name` | string | no | length 1..256; pattern `^[A-Za-z0-9][A-Za-z0-9 /_-]*$` |  |
| `active` | boolean | no |  | Whether the launch action is active. |
| `order` | integer | no | range 2..10000 |  |
| `actionVersion` | string | no | length 1..10; pattern `^(\$DEFAULT\|\$LATEST\|[0-9]+)$` |  |
| `optional` | boolean | no |  | Whether the launch will not be marked as failed if this action fails. |
| `parameters` | map<string, [LaunchActionParameter](shapes-1.md#launchactionparameter)> | no | length 0..20 |  |
| `description` | string | no | length 0..1024; pattern `^[0-9a-zA-Z ():/.,'-_#*;\n]*$` |  |
| `category` | string | no |  |  |

### LaunchActionParameter

- Kind: structure
- Launch action parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | string | no | length 1..1011; pattern `^[A-Za-z0-9.-]+$` | Value. |
| `type` | string | no |  | Type. |

### LaunchActionRun

- Kind: structure
- Launch action run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `action` | [LaunchAction](shapes-1.md#launchaction) | no |  | Action. |
| `runId` | string | no | length 1..64; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | Run Id. |
| `status` | string | no |  | Run status. |
| `failureReason` | string | no | length 0..256; pattern `^[0-9a-zA-Z ():/.,'-_#*;]*$` | Failure reason. |

### LaunchActionsRequestFilters

- Kind: structure
- Resource launch actions filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actionIds` | list<string> | no | length 0..100 | Launch actions Ids. |

### LaunchActionsStatus

- Kind: structure
- Launch actions status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ssmAgentDiscoveryDatetime` | string | no | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | Time where the AWS Systems Manager was detected as running on the launched instance. |
| `runs` | list<[LaunchActionRun](shapes-1.md#launchactionrun)> | no |  | List of post launch action status. |

### LaunchConfigurationTemplate

- Kind: structure
- Account level Launch Configuration Template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `launchConfigurationTemplateID` | string | no | length 21..21; pattern `^lct-[0-9a-zA-Z]{17}$` | ID of the Launch Configuration Template. |
| `arn` | string | no | length 20..2048; pattern `^arn:.{16,2044}$` | ARN of the Launch Configuration Template. |
| `tags` | map<string, string> | no | sensitive | Tags of the Launch Configuration Template. |
| `launchDisposition` | string | no |  | Launch disposition. |
| `targetInstanceTypeRightSizingMethod` | string | no |  | Target instance type right-sizing method. |
| `copyPrivateIp` | boolean | no |  | Copy private IP. |
| `copyTags` | boolean | no |  | Copy tags. |
| `licensing` | [Licensing](shapes-1.md#licensing) | no |  | Licensing. |
| `exportBucketArn` | string | no | length 20..2048; pattern `^arn:.{16,2044}$` | S3 bucket ARN to export Source Network templates. |
| `postLaunchEnabled` | boolean | no |  | Post-launch actions activated. |
| `launchIntoSourceInstance` | boolean | no |  | DRS will set the 'launch into instance ID' of any source server when performing a drill, recovery or failback to the previous region or availability zone, using the instance ID of the source instance. |
| `recoveryMode` | string | no |  | Recovery mode. |

### LaunchIntoInstanceProperties

- Kind: structure
- Launch into existing instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `launchIntoEC2InstanceID` | string | no | length 0..255; pattern `^i-[0-9a-fA-F]{8,}$` | Optionally holds EC2 instance ID of an instance to launch into, instead of launching a new instance during drill, recovery or failback. |

### Licensing

- Kind: structure
- Configuration of a machine's license.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `osByol` | boolean | no |  | Whether to enable "Bring your own license" or not. |

### LifeCycle

- Kind: structure
- An object representing the Source Server Lifecycle.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `addedToServiceDateTime` | string | no | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | The date and time of when the Source Server was added to the service. |
| `firstByteDateTime` | string | no | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | The date and time of the first byte that was replicated from the Source Server. |
| `elapsedReplicationDuration` | string | no | length 1..64 | The amount of time that the Source Server has been replicating for. |
| `lastSeenByServiceDateTime` | string | no | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | The date and time this Source Server was last seen by the service. |
| `lastLaunch` | [LifeCycleLastLaunch](shapes-1.md#lifecyclelastlaunch) | no |  | An object containing information regarding the last launch of the Source Server. |

### LifeCycleLastLaunch

- Kind: structure
- An object containing information regarding the last launch of a Source Server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `initiated` | [LifeCycleLastLaunchInitiated](shapes-1.md#lifecyclelastlaunchinitiated) | no |  | An object containing information regarding the initiation of the last launch of a Source Server. |
| `status` | string | no |  | Status of Source Server's last launch. |

### LifeCycleLastLaunchInitiated

- Kind: structure
- An object containing information regarding the initiation of the last launch of a Source Server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `apiCallDateTime` | string | no | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | The date and time the last Source Server launch was initiated. |
| `jobID` | string | no | length 24..24; pattern `^drsjob-[0-9a-zA-Z]{17}$` | The ID of the Job that was used to last launch the Source Server. |
| `type` | string | no |  | The Job type that was used to last launch the Source Server. |

### ListRecoveryPlanExecutionStepsFilter

- Kind: structure
- Filters for listing Recovery Plan execution steps.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | string | no |  | Filter by execution step status. |

### NetworkInterface

- Kind: structure
- Network interface.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `macAddress` | string | no | length 0..256 | The MAC address of the network interface. |
| `ips` | list<string> | no |  | Network interface IPs. |
| `isPrimary` | boolean | no |  | Whether this is the primary network interface. |

### OS

- Kind: structure
- Operating System.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fullString` | string | no | length 0..256 | The long name of the Operating System. |

### PITPolicyRule

- Kind: structure
- A rule in the Point in Time (PIT) policy representing when to take snapshots and how long to retain them for.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ruleID` | long | no | range 0..; model default `0` | The ID of the rule. |
| `units` | string | yes |  | The units used to measure the interval and retentionDuration. |
| `interval` | integer | yes | range 1.. | How often, in the chosen units, a snapshot should be taken. |
| `retentionDuration` | integer | yes | range 1.. | The duration to retain a snapshot for, in the chosen units. |
| `enabled` | boolean | no |  | Whether this rule is enabled or not. |

### ParticipatingResource

- Kind: structure
- Represents a resource participating in an asynchronous Job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `participatingResourceID` | [ParticipatingResourceID](shapes-1.md#participatingresourceid) | no |  | The ID of a participating resource. |
| `launchStatus` | string | no |  | The launch status of a participating resource. |

### ParticipatingResourceID

- Kind: union
- ID of a resource participating in an asynchronous Job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceNetworkID` | string | no | length 20..20; pattern `^sn-[0-9a-zA-Z]{17}$` | Source Network ID. |

### ParticipatingServer

- Kind: structure
- Represents a server participating in an asynchronous Job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceServerID` | string | no | length 19..19; pattern `^s-[0-9a-zA-Z]{17}$` | The Source Server ID of a participating server. |
| `recoveryInstanceID` | string | no | length 10..19; pattern `^i-[0-9a-fA-F]{8,}$` | The Recovery Instance ID of a participating server. |
| `launchStatus` | string | no |  | The launch status of a participating server. |
| `launchActionsStatus` | [LaunchActionsStatus](shapes-1.md#launchactionsstatus) | no |  | The post-launch action runs of a participating server. |

### ProductCode

- Kind: structure
- Properties of a product code associated with a volume.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `productCodeId` | string | no | length 25..25; pattern `^([A-Za-z0-9])+$` | Id of a product code associated with a volume. |
| `productCodeMode` | string | no |  | Mode of a product code associated with a volume. |

### RecoveryInstance

- Kind: structure
- A Recovery Instance is a replica of a Source Server running on EC2.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ec2InstanceID` | string | no | length 0..255; pattern `^i-[0-9a-fA-F]{8,}$` | The EC2 instance ID of the Recovery Instance. |
| `ec2InstanceState` | string | no |  | The state of the EC2 instance for this Recovery Instance. |
| `jobID` | string | no | length 24..24; pattern `^drsjob-[0-9a-zA-Z]{17}$` | The ID of the Job that created the Recovery Instance. |
| `recoveryInstanceID` | string | no | length 10..19; pattern `^i-[0-9a-fA-F]{8,}$` | The ID of the Recovery Instance. |
| `sourceServerID` | string | no | length 19..19; pattern `^s-[0-9a-zA-Z]{17}$` | The Source Server ID that this Recovery Instance is associated with. |
| `arn` | string | no | length 20..2048; pattern `^arn:.{16,2044}$` | The ARN of the Recovery Instance. |
| `tags` | map<string, string> | no | sensitive | An array of tags that are associated with the Recovery Instance. |
| `failback` | [RecoveryInstanceFailback](shapes-1.md#recoveryinstancefailback) | no |  | An object representing failback related information of the Recovery Instance. |
| `dataReplicationInfo` | [RecoveryInstanceDataReplicationInfo](shapes-1.md#recoveryinstancedatareplicationinfo) | no |  | The Data Replication Info of the Recovery Instance. |
| `recoveryInstanceProperties` | [RecoveryInstanceProperties](shapes-1.md#recoveryinstanceproperties) | no |  | Properties of the Recovery Instance machine. |
| `pointInTimeSnapshotDateTime` | string | no | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | The date and time of the Point in Time (PIT) snapshot that this Recovery Instance was launched from. |
| `isDrill` | boolean | no |  | Whether this Recovery Instance was created for a drill or for an actual Recovery event. |
| `originEnvironment` | string | no |  | Environment (On Premises / AWS) of the instance that the recovery instance originated from. |
| `originAvailabilityZone` | string | no | length 0..255; pattern `^(us(-gov)?\|ap\|ca\|cn\|eu\|eusc\|sa\|af\|me\|mx\|il)-([a-z]{2}-)?(central\|north\|(north(?:east\|west))\|south\|south(?:east\|west)\|east\|west)-[0-9](-[a-z]{3}-[0-9]+)?[a-z]$` | AWS availability zone associated with the recovery instance. |
| `agentVersion` | string | no | pattern `^[0-9]{1,5}.[0-9]{1,5}.[0-9]{1,5}(.[0-9]{4}.[0-9]{3}.[0-9]{4})?$` | The version of the DRS agent installed on the recovery instance |
| `sourceOutpostArn` | string | no | length 20..255; pattern `^arn:aws([a-z-]+)?:outposts:[a-z\d-]+:\d{12}:outpost/op-[a-f0-9]{17}$` | The ARN of the source Outpost |

### RecoveryInstanceDataReplicationError

- Kind: structure
- Error in data replication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `error` | string | no |  | Error in data replication. |
| `rawError` | string | no | length 0..65536 | Error in data replication. |

### RecoveryInstanceDataReplicationInfo

- Kind: structure
- Information about Data Replication

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lagDuration` | string | no | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | Data replication lag duration. |
| `etaDateTime` | string | no | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | An estimate of when the data replication will be completed. |
| `replicatedDisks` | list<[RecoveryInstanceDataReplicationInfoReplicatedDisk](shapes-1.md#recoveryinstancedatareplicationinforeplicateddisk)> | no | length 0..60 | The disks that should be replicated. |
| `dataReplicationState` | string | no |  | The state of the data replication. |
| `dataReplicationInitiation` | [RecoveryInstanceDataReplicationInitiation](shapes-1.md#recoveryinstancedatareplicationinitiation) | no |  | Information about whether the data replication has been initiated. |
| `dataReplicationError` | [RecoveryInstanceDataReplicationError](shapes-1.md#recoveryinstancedatareplicationerror) | no |  | Information about Data Replication |
| `stagingAvailabilityZone` | string | no | length 0..255; pattern `^(us(-gov)?\|ap\|ca\|cn\|eu\|eusc\|sa\|af\|me\|mx\|il)-([a-z]{2}-)?(central\|north\|(north(?:east\|west))\|south\|south(?:east\|west)\|east\|west)-[0-9](-[a-z]{3}-[0-9]+)?[a-z]$` | AWS Availability zone into which data is being replicated. |
| `stagingOutpostArn` | string | no | length 20..255; pattern `^arn:aws([a-z-]+)?:outposts:[a-z\d-]+:\d{12}:outpost/op-[a-f0-9]{17}$` | The ARN of the staging Outpost |

### RecoveryInstanceDataReplicationInfoReplicatedDisk

- Kind: structure
- A disk that should be replicated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deviceName` | string | no | length 0..256 | The name of the device. |
| `totalStorageBytes` | long | no | range 0..; model default `0` | The total amount of data to be replicated in bytes. |
| `replicatedStorageBytes` | long | no | range 0..; model default `0` | The amount of data replicated so far in bytes. |
| `rescannedStorageBytes` | long | no | range 0..; model default `0` | The amount of data to be rescanned in bytes. |
| `backloggedStorageBytes` | long | no | range 0..; model default `0` | The size of the replication backlog in bytes. |

### RecoveryInstanceDataReplicationInitiation

- Kind: structure
- Data replication initiation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startDateTime` | string | no | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | The date and time of the current attempt to initiate data replication. |
| `steps` | list<[RecoveryInstanceDataReplicationInitiationStep](shapes-1.md#recoveryinstancedatareplicationinitiationstep)> | no |  | The steps of the current attempt to initiate data replication. |

### RecoveryInstanceDataReplicationInitiationStep

- Kind: structure
- Data replication initiation step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the step. |
| `status` | string | no |  | The status of the step. |

### RecoveryInstanceDisk

- Kind: structure
- An object representing a block storage device on the Recovery Instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `internalDeviceName` | string | no | length 0..256 | The internal device name of this disk. This is the name that is visible on the machine itself and not from the EC2 console. |
| `bytes` | long | no | range 0..; model default `0` | The amount of storage on the disk in bytes. |
| `ebsVolumeID` | string | no | length 12..21; pattern `^vol-([0-9a-fA-F]{8}\|[0-9a-fA-F]{17})$` | The EBS Volume ID of this disk. |

### RecoveryInstanceFailback

- Kind: structure
- An object representing failback related information of the Recovery Instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `failbackClientID` | string | no | length 0..256 | The ID of the failback client that this Recovery Instance is associated with. |
| `failbackJobID` | string | no | length 24..24; pattern `^drsjob-[0-9a-zA-Z]{17}$` | The Job ID of the last failback log for this Recovery Instance. |
| `failbackInitiationTime` | string | no | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | The date and time that the failback initiation started. |
| `state` | string | no |  | The state of the failback process that this Recovery Instance is in. |
| `agentLastSeenByServiceDateTime` | string | no | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | The date and time the agent on the Recovery Instance was last seen by the service. |
| `failbackClientLastSeenByServiceDateTime` | string | no | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | The date and time that the failback client was last seen by the service. |
| `failbackToOriginalServer` | boolean | no |  | Whether we are failing back to the original Source Server for this Recovery Instance. |
| `firstByteDateTime` | string | no | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | The date and time of the first byte that was replicated from the Recovery Instance. |
| `elapsedReplicationDuration` | string | no | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | The amount of time that the Recovery Instance has been replicating for. |
| `failbackLaunchType` | string | no |  | The launch type (Recovery / Drill) of the last launch for the failback replication of this recovery instance. |

### RecoveryInstanceProperties

- Kind: structure
- Properties of the Recovery Instance machine.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lastUpdatedDateTime` | string | no | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | The date and time the Recovery Instance properties were last updated on. |
| `identificationHints` | [IdentificationHints](shapes-1.md#identificationhints) | no |  | Hints used to uniquely identify a machine. |
| `networkInterfaces` | list<[NetworkInterface](shapes-1.md#networkinterface)> | no | length 0..32 | An array of network interfaces. |
| `disks` | list<[RecoveryInstanceDisk](shapes-1.md#recoveryinstancedisk)> | no | length 0..1000 | An array of disks. |
| `cpus` | list<[CPU](shapes-1.md#cpu)> | no | length 0..256 | An array of CPUs. |
| `ramBytes` | long | no | range 0..; model default `0` | The amount of RAM in bytes. |
| `os` | [OS](shapes-1.md#os) | no |  | Operating system. |

### RecoveryLifeCycle

- Kind: structure
- An object representing the Source Network recovery Lifecycle.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `apiCallDateTime` | timestamp | no |  | The date and time the last Source Network recovery was initiated. |
| `jobID` | string | no | length 24..24; pattern `^drsjob-[0-9a-zA-Z]{17}$` | The ID of the Job that was used to last recover the Source Network. |
| `lastRecoveryResult` | string | no |  | The status of the last recovery status of this Source Network. |

### RecoveryPlan

- Kind: structure
- A Recovery Plan resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recoveryPlanArn` | string | yes | length 20..2048; pattern `^arn:aws(-[a-z0-9]+)*:drs:[a-z0-9-]+:[0-9]{12}:[a-zA-Z0-9_/.-]+$` | The ARN of the Recovery Plan. |
| `name` | string | yes | length 1..256; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _-]*$` |  |
| `description` | string | no | length 0..1024 |  |
| `status` | string | yes |  | The status of the Recovery Plan. |
| `createdAt` | string | yes | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | The timestamp when the Recovery Plan was created. |
| `updatedAt` | string | yes | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | The timestamp when the Recovery Plan was last updated. |
| `tags` | map<string, string> | no | sensitive | The tags associated with the Recovery Plan. |

### RecoveryPlanExecution

- Kind: structure
- A Recovery Plan execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recoveryPlanExecutionArn` | string | yes | length 20..2048; pattern `^arn:aws(-[a-z0-9]+)*:drs:[a-z0-9-]+:[0-9]{12}:[a-zA-Z0-9_/.-]+$` | The ARN of the Recovery Plan execution. |
| `recoveryPlanArn` | string | yes | length 20..2048; pattern `^arn:aws(-[a-z0-9]+)*:drs:[a-z0-9-]+:[0-9]{12}:[a-zA-Z0-9_/.-]+$` | The ARN of the Recovery Plan being executed. |
| `mode` | string | yes |  | The execution mode. |
| `status` | string | yes |  | The execution status. |
| `startedAt` | string | yes | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | The timestamp when the execution started. |
| `completedAt` | string | no | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | The timestamp when the execution completed. |
| `errorDetail` | [ErrorDetail](shapes-1.md#errordetail) | no |  | Error details if the execution failed. |
| `tags` | map<string, string> | no | sensitive | The tags associated with the Recovery Plan execution. |

### RecoveryPlanExecutionServer

- Kind: structure
- A server within a recovery plan execution step, enriched with execution state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serverArn` | string | yes | length 20..2048; pattern `^arn:(?:[0-9a-zA-Z_-]+:){3}([0-9]{12,}):source-server/(s-[0-9a-zA-Z]{17})$` | The ARN of the source server. |
| `impactLevel` | string | no |  | Defaults to CRITICAL if not specified. |
| `jobID` | string | no | length 24..24; pattern `^drsjob-[0-9a-zA-Z]{17}$` | The DRS recovery job ID. Populated when recovery is initiated for this server. |

### RecoveryPlanExecutionSourceServer

- Kind: structure
- A source server with a specific recovery snapshot for plan execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceServerID` | string | yes | length 19..19; pattern `^s-[0-9a-zA-Z]{17}$` | The ID of the source server. |
| `recoverySnapshotID` | string | yes | length 21..21; pattern `^pit-[0-9a-zA-Z]{17}$` | The ID of the recovery snapshot to use. |

### RecoveryPlanExecutionStep

- Kind: structure
- A Recovery Plan Execution Step resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recoveryPlanExecutionStepArn` | string | yes | length 20..2048; pattern `^arn:aws(-[a-z0-9]+)*:drs:[a-z0-9-]+:[0-9]{12}:[a-zA-Z0-9_/.-]+$` | The ARN of the execution step. |
| `stepIndex` | integer | yes | range 1..20 |  |
| `status` | string | yes |  | The status of the execution step. |
| `stepName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _-]*$` |  |
| `configuration` | [RecoveryPlanExecutionStepConfiguration](shapes-1.md#recoveryplanexecutionstepconfiguration) | yes |  |  |
| `errorDetail` | [ErrorDetail](shapes-1.md#errordetail) | no |  | Error details if the step failed. |
| `attempt` | integer | yes | range 1.. | The number of times this step has been attempted. |
| `createdAt` | string | yes | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | The timestamp when the execution step was created. |
| `updatedAt` | string | yes | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | The timestamp when the execution step was last updated. |

### RecoveryPlanExecutionStepConfiguration

- Kind: union
- Type-specific configuration for an execution step response. Mirrors RecoveryPlanStepConfiguration but uses execution-enriched server shapes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `executionServerStepConfiguration` | [ExecutionServerStepConfiguration](shapes-1.md#executionserverstepconfiguration) | no |  | Configuration for a SERVER type step (with execution state like jobID). |
| `waitStepConfiguration` | [WaitStepConfiguration](shapes-1.md#waitstepconfiguration) | no |  | Configuration for a WAIT type step. |

### RecoveryPlanExecutionStepSummary

- Kind: structure
- Summary information about a Recovery Plan execution step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recoveryPlanExecutionStepArn` | string | yes | length 20..2048; pattern `^arn:aws(-[a-z0-9]+)*:drs:[a-z0-9-]+:[0-9]{12}:[a-zA-Z0-9_/.-]+$` | The ARN of the execution step. |
| `stepName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _-]*$` |  |
| `stepIndex` | integer | yes | range 1..20 |  |
| `status` | string | yes |  | The status of the execution step. |
| `configuration` | [RecoveryPlanExecutionStepConfiguration](shapes-1.md#recoveryplanexecutionstepconfiguration) | yes |  |  |
| `errorDetail` | [ErrorDetail](shapes-1.md#errordetail) | no |  | Error details if the step failed. |

### RecoveryPlanExecutionSummary

- Kind: structure
- Summary information about a Recovery Plan execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recoveryPlanExecutionArn` | string | yes | length 20..2048; pattern `^arn:aws(-[a-z0-9]+)*:drs:[a-z0-9-]+:[0-9]{12}:[a-zA-Z0-9_/.-]+$` | The ARN of the Recovery Plan execution. |
| `recoveryPlanArn` | string | yes | length 20..2048; pattern `^arn:aws(-[a-z0-9]+)*:drs:[a-z0-9-]+:[0-9]{12}:[a-zA-Z0-9_/.-]+$` | The ARN of the Recovery Plan. |
| `mode` | string | yes |  | The execution mode. |
| `status` | string | yes |  | The execution status. |
| `startedAt` | string | yes | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | The timestamp when the execution started. |
| `errorDetail` | [ErrorDetail](shapes-1.md#errordetail) | no |  | Error details if the execution failed. |

### RecoveryPlanServer

- Kind: structure
- A server associated with a Recovery Plan Step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serverArn` | string | yes | length 20..2048; pattern `^arn:(?:[0-9a-zA-Z_-]+:){3}([0-9]{12,}):source-server/(s-[0-9a-zA-Z]{17})$` | The ARN of the source server. |
| `impactLevel` | string | no |  | Defaults to CRITICAL if not specified. |

### RecoveryPlanStep

- Kind: structure
- A Recovery Plan Step resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recoveryPlanStepArn` | string | yes | length 20..2048; pattern `^arn:aws(-[a-z0-9]+)*:drs:[a-z0-9-]+:[0-9]{12}:[a-zA-Z0-9_/.-]+$` | The ARN of the Recovery Plan step. |
| `stepOrder` | integer | yes | range 1..20 |  |
| `stepName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _-]*$` |  |
| `configuration` | [RecoveryPlanStepConfiguration](shapes-1.md#recoveryplanstepconfiguration) | yes |  |  |
| `createdAt` | string | yes | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | The timestamp when the step was created. |
| `updatedAt` | string | yes | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | The timestamp when the step was last updated. |

### RecoveryPlanStepConfiguration

- Kind: union
- Type-specific configuration for a recovery plan step. Exactly one member must be set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serverStepConfiguration` | [ServerStepConfiguration](shapes-1.md#serverstepconfiguration) | no |  | Configuration for a SERVER type step. |
| `waitStepConfiguration` | [WaitStepConfiguration](shapes-1.md#waitstepconfiguration) | no |  | Configuration for a WAIT type step. |

### RecoveryPlanSummary

- Kind: structure
- Summary information about a Recovery Plan.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recoveryPlanArn` | string | yes | length 20..2048; pattern `^arn:aws(-[a-z0-9]+)*:drs:[a-z0-9-]+:[0-9]{12}:[a-zA-Z0-9_/.-]+$` | The ARN of the Recovery Plan. |
| `name` | string | yes | length 1..256; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _-]*$` |  |
| `status` | string | yes |  | The status of the Recovery Plan. |
| `createdAt` | string | yes | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | The timestamp when the Recovery Plan was created. |
| `updatedAt` | string | yes | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | The timestamp when the Recovery Plan was last updated. |

### RecoverySnapshot

- Kind: structure
- A snapshot of a Source Server used during recovery.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `snapshotID` | string | yes | length 21..21; pattern `^pit-[0-9a-zA-Z]{17}$` | The ID of the Recovery Snapshot. |
| `sourceServerID` | string | yes | length 19..19; pattern `^s-[0-9a-zA-Z]{17}$` | The ID of the Source Server that the snapshot was taken for. |
| `expectedTimestamp` | string | yes | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | The timestamp of when we expect the snapshot to be taken. |
| `timestamp` | string | no | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | The actual timestamp that the snapshot was taken. |
| `ebsSnapshots` | list<string> | no |  | A list of EBS snapshots. |

### ReplicationConfigurationReplicatedDisk

- Kind: structure
- The configuration of a disk of the Source Server to be replicated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `deviceName` | string | no | length 0..256 | The name of the device. |
| `isBootDisk` | boolean | no |  | Whether to boot from this disk or not. |
| `stagingDiskType` | string | no |  | The Staging Disk EBS volume type to be used during replication. |
| `iops` | long | no | range 0..; model default `0` | The requested number of I/O operations per second (IOPS). |
| `throughput` | long | no | range 0..; model default `0` | The throughput to use for the EBS volume in MiB/s. This parameter is valid only for gp3 volumes. |
| `optimizedStagingDiskType` | string | no |  | The Staging Disk EBS volume type to be used during replication when `stagingDiskType` is set to Auto. This is a read-only field. |

### ReplicationConfigurationTemplate

- Kind: structure

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `replicationConfigurationTemplateID` | string | yes | length 21..21; pattern `^rct-[0-9a-zA-Z]{17}$` | The Replication Configuration Template ID. |
| `arn` | string | no | length 20..2048; pattern `^arn:.{16,2044}$` | The Replication Configuration Template ARN. |
| `stagingAreaSubnetId` | string | no | length 0..255; pattern `^subnet-[0-9a-fA-F]{8,}$` | The subnet to be used by the replication staging area. |
| `associateDefaultSecurityGroup` | boolean | no |  | Whether to associate the default Elastic Disaster Recovery Security group with the Replication Configuration Template. |
| `replicationServersSecurityGroupsIDs` | list<string> | no | length 0..32 | The security group IDs that will be used by the replication server. |
| `replicationServerInstanceType` | string | no | length 0..255 | The instance type to be used for the replication server. |
| `useDedicatedReplicationServer` | boolean | no |  | Whether to use a dedicated Replication Server in the replication staging area. |
| `defaultLargeStagingDiskType` | string | no |  | The Staging Disk EBS volume type to be used during replication. |
| `ebsEncryption` | string | no |  | The type of EBS encryption to be used during replication. |
| `ebsEncryptionKeyArn` | string | no | length 20..2048; pattern `^arn:.{16,2044}$` | The ARN of the EBS encryption key to be used during replication. |
| `bandwidthThrottling` | long | no | range 0..; model default `0` | Configure bandwidth throttling for the outbound data transfer rate of the Source Server in Mbps. |
| `dataPlaneRouting` | string | no |  | The data plane routing mechanism that will be used for replication. |
| `createPublicIP` | boolean | no |  | Whether to create a Public IP for the Recovery Instance by default. |
| `stagingAreaTags` | map<string, string> | no | sensitive | A set of tags to be associated with all resources created in the replication staging area: EC2 replication server, EBS volumes, EBS snapshots, etc. |
| `tags` | map<string, string> | no | sensitive | A set of tags to be associated with the Replication Configuration Template resource. |
| `pitPolicy` | list<[PITPolicyRule](shapes-1.md#pitpolicyrule)> | no | length 3..3 | The Point in time (PIT) policy to manage snapshots taken during replication. |
| `autoReplicateNewDisks` | boolean | no |  | Whether to allow the AWS replication agent to automatically replicate newly added disks. |
| `internetProtocol` | string | no |  | Which version of the Internet Protocol to use for replication of data. (IPv4 or IPv6) |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource for this operation was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..65536 |  |
| `code` | string | no | length 0..65536 |  |
| `resourceId` | string | no | length 0..65536 | The ID of the resource. |
| `resourceType` | string | no | length 0..65536 | The type of the resource. |

### ServerStepConfiguration

- Kind: structure
- Configuration for a `SERVER` type step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `servers` | list<[RecoveryPlanServer](shapes-1.md#recoveryplanserver)> | yes | length 1..100 | The list of servers to recover in this step. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request could not be completed because its exceeded the service quota.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..65536 |  |
| `code` | string | no | length 0..65536 |  |
| `resourceId` | string | no | length 0..65536 | The ID of the resource. |
| `resourceType` | string | no | length 0..65536 | The type of the resource. |
| `serviceCode` | string | no | length 0..65536 | Service code. |
| `quotaCode` | string | no | length 0..65536 | Quota code. |

### SourceCloudProperties

- Kind: structure
- Properties of the cloud environment where this Source Server originated from.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `originAccountID` | string | no | length 12..12; pattern `[0-9]{12,}` | AWS Account ID for an EC2-originated Source Server. |
| `originRegion` | string | no | length 0..255; pattern `^(us(-gov)?\|ap\|ca\|cn\|eu\|eusc\|sa\|af\|me\|mx\|il)-([a-z]{2}-)?(central\|north\|(north(?:east\|west))\|south\|south(?:east\|west)\|east\|west)-[0-9]$` | AWS Region for an EC2-originated Source Server. |
| `originAvailabilityZone` | string | no | length 0..255; pattern `^(us(-gov)?\|ap\|ca\|cn\|eu\|eusc\|sa\|af\|me\|mx\|il)-([a-z]{2}-)?(central\|north\|(north(?:east\|west))\|south\|south(?:east\|west)\|east\|west)-[0-9](-[a-z]{3}-[0-9]+)?[a-z]$` | AWS Availability Zone for an EC2-originated Source Server. |
| `sourceOutpostArn` | string | no | length 20..255; pattern `^arn:aws([a-z-]+)?:outposts:[a-z\d-]+:\d{12}:outpost/op-[a-f0-9]{17}$` | The ARN of the source Outpost |

### SourceNetwork

- Kind: structure
- The ARN of the Source Network.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceNetworkID` | string | no | length 20..20; pattern `^sn-[0-9a-zA-Z]{17}$` | Source Network ID. |
| `sourceVpcID` | string | no | length 12..21; pattern `^vpc-[0-9a-fA-F]{8,}$` | VPC ID protected by the Source Network. |
| `arn` | string | no | length 20..2048; pattern `^arn:.{16,2044}$` | The ARN of the Source Network. |
| `tags` | map<string, string> | no | sensitive | A list of tags associated with the Source Network. |
| `replicationStatus` | string | no |  | Status of Source Network Replication. Possible values: (a) STOPPED - Source Network is not replicating. (b) IN_PROGRESS - Source Network is being replicated. (c) PROTECTED - Source Network was replicated successfully and is being synchronized for changes. (d) ERROR - Source Network replication has failed |
| `replicationStatusDetails` | string | no | length 0..256; sensitive | Error details in case Source Network replication status is ERROR. |
| `cfnStackName` | string | no | length 1..128; pattern `^[a-zA-Z][-a-zA-Z0-9]*$`; sensitive | CloudFormation stack name that was deployed for recovering the Source Network. |
| `sourceRegion` | string | no | length 0..255; pattern `^(us(-gov)?\|ap\|ca\|cn\|eu\|eusc\|sa\|af\|me\|mx\|il)-([a-z]{2}-)?(central\|north\|(north(?:east\|west))\|south\|south(?:east\|west)\|east\|west)-[0-9]$` | Region containing the VPC protected by the Source Network. |
| `sourceAccountID` | string | no | length 12..12; pattern `[0-9]{12,}` | Account ID containing the VPC protected by the Source Network. |
| `lastRecovery` | [RecoveryLifeCycle](shapes-1.md#recoverylifecycle) | no |  | An object containing information regarding the last recovery of the Source Network. |
| `launchedVpcID` | string | no | length 12..21; pattern `^vpc-[0-9a-fA-F]{8,}$` | ID of the recovered VPC following Source Network recovery. |

### SourceNetworkData

- Kind: structure
- Properties of Source Network related to a job event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceNetworkID` | string | no | length 20..20; pattern `^sn-[0-9a-zA-Z]{17}$` | Source Network ID. |
| `sourceVpc` | string | no | length 12..21; pattern `^vpc-[0-9a-fA-F]{8,}$` | VPC ID protected by the Source Network. |
| `targetVpc` | string | no | length 12..21; pattern `^vpc-[0-9a-fA-F]{8,}$` | ID of the recovered VPC following Source Network recovery. |
| `stackName` | string | no | length 0..65536 | CloudFormation stack name that was deployed for recovering the Source Network. |

### SourceProperties

- Kind: structure
- Properties of the Source Server machine.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lastUpdatedDateTime` | string | no | length 19..32; pattern `^[1-9][0-9]*-(0[1-9]\|1[0-2])-(0[1-9]\|[12][0-9]\|3[01])T([0-1][0-9]\|2[0-3]):[0-5][0-9]:[0-5][0-9](\.[0-9]+)?Z$` | The date and time the Source Properties were last updated on. |
| `recommendedInstanceType` | string | no | length 0..255 | The recommended EC2 instance type that will be used when recovering the Source Server. |
| `identificationHints` | [IdentificationHints](shapes-1.md#identificationhints) | no |  | Hints used to uniquely identify a machine. |
| `networkInterfaces` | list<[NetworkInterface](shapes-1.md#networkinterface)> | no | length 0..32 | An array of network interfaces. |
| `disks` | list<[Disk](shapes-1.md#disk)> | no | length 0..1000 | An array of disks. |
| `cpus` | list<[CPU](shapes-1.md#cpu)> | no | length 0..256 | An array of CPUs. |
| `ramBytes` | long | no | range 0..; model default `0` | The amount of RAM in bytes. |
| `os` | [OS](shapes-1.md#os) | no |  | Operating system. |
| `supportsNitroInstances` | boolean | no |  | Are EC2 nitro instance types supported when recovering the Source Server. |
| `architecture` | string | no |  | The architecture of the Source Server. |

### SourceServer

- Kind: structure

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceServerID` | string | no | length 19..19; pattern `^s-[0-9a-zA-Z]{17}$` | The ID of the Source Server. |
| `arn` | string | no | length 20..2048; pattern `^arn:.{16,2044}$` | The ARN of the Source Server. |
| `tags` | map<string, string> | no | sensitive | The tags associated with the Source Server. |
| `recoveryInstanceId` | string | no | length 10..19; pattern `^i-[0-9a-fA-F]{8,}$` | The ID of the Recovery Instance associated with this Source Server. |
| `lastLaunchResult` | string | no |  | The status of the last recovery launch of this Source Server. |
| `dataReplicationInfo` | [DataReplicationInfo](shapes-1.md#datareplicationinfo) | no |  | The Data Replication Info of the Source Server. |
| `lifeCycle` | [LifeCycle](shapes-1.md#lifecycle) | no |  | The lifecycle information of this Source Server. |
| `sourceProperties` | [SourceProperties](shapes-1.md#sourceproperties) | no |  | The source properties of the Source Server. |
| `stagingArea` | [StagingArea](shapes-1.md#stagingarea) | no |  | The staging area of the source server. |
| `sourceCloudProperties` | [SourceCloudProperties](shapes-1.md#sourcecloudproperties) | no |  | Source cloud properties of the Source Server. |
| `replicationDirection` | string | no |  | Replication direction of the Source Server. |
| `reversedDirectionSourceServerArn` | string | no | length 20..2048; pattern `^arn:(?:[0-9a-zA-Z_-]+:){3}([0-9]{12,}):source-server/(s-[0-9a-zA-Z]{17})$` | For EC2-originated Source Servers which have been failed over and then failed back, this value will mean the ARN of the Source Server on the opposite replication direction. |
| `sourceNetworkID` | string | no | length 20..20; pattern `^sn-[0-9a-zA-Z]{17}$` | ID of the Source Network which is protecting this Source Server's network. |
| `agentVersion` | string | no | pattern `^[0-9]{1,5}.[0-9]{1,5}.[0-9]{1,5}(.[0-9]{4}.[0-9]{3}.[0-9]{4})?$` | The version of the DRS agent installed on the source server |
| `multiAzEnabledType` | string | no |  | Specifies whether Multi-AZ is enabled for the source server. |

### StagingArea

- Kind: structure
- Staging information related to source server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | string | no |  | Status of Source server extension. Possible values: (a) NOT_EXTENDED - This is a source server that is replicating in the current account. (b) EXTENDED - Source server is extended from a staging source server. In this case, the value of stagingSourceServerArn is pointing to the Arn of the source server in the staging account. (c) EXTENSION_ERROR - Some issue occurred when accessing staging source server. In this case, errorMessage field will contain an error message that explains what happened. |
| `stagingAccountID` | string | no | length 12..12; pattern `[0-9]{12,}` | Account ID of the account to which source server belongs. If this source server is extended - shows Account ID of staging source server. |
| `stagingSourceServerArn` | string | no | length 20..2048; pattern `^arn:.{16,2044}$` | Arn of the staging source server if this source server is extended |
| `errorMessage` | string | no | length 0..65536 | Shows an error message that occurred when DRS tried to access the staging source server. In this case StagingArea$status will have value EXTENSION_ERROR |

### StagingSourceServer

- Kind: structure
- Source server in staging account that extended source server connected to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `hostname` | string | no | length 0..256 | Hostname of staging source server. |
| `arn` | string | no | length 20..2048; pattern `^arn:(?:[0-9a-zA-Z_-]+:){3}([0-9]{12,}):source-server/(s-[0-9a-zA-Z]{17})$` | The ARN of the source server. |
| `tags` | map<string, string> | no | sensitive | A list of tags associated with the staging source server. |

### StartRecoveryRequestSourceServer

- Kind: structure
- An object representing the Source Server to recover.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceServerID` | string | yes | length 19..19; pattern `^s-[0-9a-zA-Z]{17}$` | The ID of the Source Server you want to recover. |
| `recoverySnapshotID` | string | no | length 21..21; pattern `^pit-[0-9a-zA-Z]{17}$` | The ID of a Recovery Snapshot we want to recover from. Omit this field to launch from the latest data by taking an on-demand snapshot. |

### StartSourceNetworkRecoveryRequestNetworkEntry

- Kind: structure
- An object representing the Source Network to recover.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sourceNetworkID` | string | yes | length 20..20; pattern `^sn-[0-9a-zA-Z]{17}$` | The ID of the Source Network you want to recover. |
| `cfnStackName` | string | no | length 1..128; pattern `^[a-zA-Z][-a-zA-Z0-9]*$`; sensitive | CloudFormation stack name to be used for recovering the network. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes | length 0..65536 |  |
| `serviceCode` | string | no | length 0..65536 | Service code. |
| `quotaCode` | string | no | length 0..65536 | Quota code. |
| `retryAfterSeconds` | string | no | length 0..65536 | The number of seconds after which the request should be safe to retry. |

### UninitializedAccountException

- Kind: structure (error, client, HTTP 400)
- The account performing the request has not been initialized.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..65536 |  |
| `code` | string | no | length 0..65536 |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints specified by the AWS service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | length 0..65536 |  |
| `code` | string | no | length 0..65536 |  |
| `reason` | string | no |  | Validation exception reason. |
| `fieldList` | list<[ValidationExceptionField](shapes-1.md#validationexceptionfield)> | no |  | A list of fields that failed validation. |

### ValidationExceptionField

- Kind: structure
- Validate exception field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 0..65536 | Validate exception field name. |
| `message` | string | no | length 0..65536 | Validate exception field message. |

### WaitStepConfiguration

- Kind: structure
- Configuration for a `WAIT` type step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `waitDurationMinutes` | integer | yes | range 1..120 |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/drs/service/2020-02-26/drs-2020-02-26.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
