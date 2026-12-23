---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/drs/service/2020-02-26/drs-2020-02-26.json
---

# Elastic Disaster Recovery Service operations (drs) (part 2/2)

## Signature / Usage

Operations of `drs` (sdkId `drs`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `StopFailback`, built from the `smithy.api#http` trait; no values or body.

```http
POST /StopFailback HTTP/1.1
```

## Options / Props

### `StopFailback`

- Stops the failback process for a specified Recovery Instance. This changes the Failback State of the Recovery Instance back to FAILBACK_NOT_STARTED.
- HTTP: `POST /StopFailback` (success 200)
- CLI: `aws drs stop-failback`
- boto3: `stop_failback` (client `drs`)
- IAM actions: `drs:StopFailback`

Request (`StopFailbackRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recoveryInstanceID` | string | body | yes | length 10..19; pattern `^i-[0-9a-fA-F]{8,}$` | The ID of the Recovery Instance we want to stop failback for. |

Response: none

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception)

### `StopReplication`

- Stops replication for a Source Server. This action would make the Source Server unprotected, delete its existing snapshots and stop billing for it.
- HTTP: `POST /StopReplication` (success 200)
- CLI: `aws drs stop-replication`
- boto3: `stop_replication` (client `drs`)
- IAM actions: `drs:StopReplication`

Request (`StopReplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sourceServerID` | string | body | yes | length 19..19; pattern `^s-[0-9a-zA-Z]{17}$` | The ID of the Source Server to stop replication for. |

Response (`StopReplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sourceServer` | [SourceServer](shapes-1.md#sourceserver) | body |  | The Source Server that this action was targeted on. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception)

### `StopSourceNetworkReplication`

- Stops replication for a Source Network. This action would make the Source Network unprotected.
- HTTP: `POST /StopSourceNetworkReplication` (success 200)
- CLI: `aws drs stop-source-network-replication`
- boto3: `stop_source_network_replication` (client `drs`)
- IAM actions: `drs:StopSourceNetworkReplication`

Request (`StopSourceNetworkReplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sourceNetworkID` | string | body | yes | length 20..20; pattern `^sn-[0-9a-zA-Z]{17}$` | ID of the Source Network to stop replication. |

Response (`StopSourceNetworkReplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sourceNetwork` | [SourceNetwork](shapes-1.md#sourcenetwork) | body |  | Source Network which was requested to stop replication. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Adds or overwrites only the specified tags for the specified Elastic Disaster Recovery resource or resources. When you specify an existing tag key, the value is overwritten with the new value. Each resource can have a maximum of 50 tags. Each tag consists of a key and optional value.
- HTTP: `POST /tags/{resourceArn}`
- CLI: `aws drs tag-resource`
- boto3: `tag_resource` (client `drs`)
- IAM actions: `drs:TagResource`
- Idempotent

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..2048; pattern `^arn:.{16,2044}$` | ARN of the resource for which tags are to be added or updated. |
| `tags` | map<string, string> | body | yes | sensitive | Array of tags to be added or updated. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TerminateRecoveryInstances`

- Initiates a Job for terminating the EC2 resources associated with the specified Recovery Instances, and then will delete the Recovery Instances from the Elastic Disaster Recovery service.
- HTTP: `POST /TerminateRecoveryInstances` (success 200)
- CLI: `aws drs terminate-recovery-instances`
- boto3: `terminate_recovery_instances` (client `drs`)
- IAM actions: `drs:TerminateRecoveryInstances`

Request (`TerminateRecoveryInstancesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recoveryInstanceIDs` | list<string> | body | yes | length 1..200 | The IDs of the Recovery Instances that should be terminated. |

Response (`TerminateRecoveryInstancesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `job` | [Job](shapes-1.md#job) | body |  | The Job for terminating the Recovery Instances. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception)

### `UntagResource`

- Deletes the specified set of tags from the specified set of Elastic Disaster Recovery resources.
- HTTP: `DELETE /tags/{resourceArn}`
- CLI: `aws drs untag-resource`
- boto3: `untag_resource` (client `drs`)
- IAM actions: `drs:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..2048; pattern `^arn:.{16,2044}$` | ARN of the resource for which tags are to be removed. |
| `tagKeys` | list<string> | query `tagKeys` | yes | sensitive | Array of tags to be removed. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateFailbackReplicationConfiguration`

- Allows you to update the failback replication configuration of a Recovery Instance by ID.
- HTTP: `POST /UpdateFailbackReplicationConfiguration` (success 200)
- CLI: `aws drs update-failback-replication-configuration`
- boto3: `update_failback_replication_configuration` (client `drs`)
- IAM actions: `drs:UpdateFailbackReplicationConfiguration`

Request (`UpdateFailbackReplicationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recoveryInstanceID` | string | body | yes | length 10..19; pattern `^i-[0-9a-fA-F]{8,}$` | The ID of the Recovery Instance. |
| `name` | string | body | no | length 0..256 | The name of the Failback Replication Configuration. |
| `bandwidthThrottling` | long | body | no | range 0..; model default `0` | Configure bandwidth throttling for the outbound data transfer rate of the Recovery Instance in Mbps. |
| `usePrivateIP` | boolean | body | no |  | Whether to use Private IP for the failback replication of the Recovery Instance. |
| `internetProtocol` | string | body | no |  | Which version of the Internet Protocol to use for replication of data. (IPv4 or IPv6) |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception)

### `UpdateLaunchConfiguration`

- Updates a LaunchConfiguration by Source Server ID.
- HTTP: `POST /UpdateLaunchConfiguration` (success 200)
- CLI: `aws drs update-launch-configuration`
- boto3: `update_launch_configuration` (client `drs`)
- IAM actions: `drs:UpdateLaunchConfiguration`
- Idempotent

Request (`UpdateLaunchConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sourceServerID` | string | body | yes | length 19..19; pattern `^s-[0-9a-zA-Z]{17}$` | The ID of the Source Server that we want to retrieve a Launch Configuration for. |
| `name` | string | body | no | length 0..128 | The name of the launch configuration. |
| `launchDisposition` | string | body | no |  | The state of the Recovery Instance in EC2 after the recovery operation. |
| `targetInstanceTypeRightSizingMethod` | string | body | no |  | Whether Elastic Disaster Recovery should try to automatically choose the instance type that best matches the OS, CPU, and RAM of your Source Server. |
| `copyPrivateIp` | boolean | body | no |  | Whether we should copy the Private IP of the Source Server to the Recovery Instance. |
| `copyTags` | boolean | body | no |  | Whether we want to copy the tags of the Source Server to the EC2 machine of the Recovery Instance. |
| `licensing` | [Licensing](shapes-1.md#licensing) | body | no |  | The licensing configuration to be used for this launch configuration. |
| `postLaunchEnabled` | boolean | body | no |  | Whether we want to enable post-launch actions for the Source Server. |
| `launchIntoInstanceProperties` | [LaunchIntoInstanceProperties](shapes-1.md#launchintoinstanceproperties) | body | no |  | Launch into existing instance properties. |
| `recoveryMode` | string | body | no |  | Recovery mode. |

Response (`LaunchConfiguration`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sourceServerID` | string | body | length 19..19; pattern `^s-[0-9a-zA-Z]{17}$` | The ID of the Source Server for this launch configuration. |
| `name` | string | body | length 0..128 | The name of the launch configuration. |
| `ec2LaunchTemplateID` | string | body | length 0..256 | The EC2 launch template ID of this launch configuration. |
| `launchDisposition` | string | body |  | The state of the Recovery Instance in EC2 after the recovery operation. |
| `targetInstanceTypeRightSizingMethod` | string | body |  | Whether Elastic Disaster Recovery should try to automatically choose the instance type that best matches the OS, CPU, and RAM of your Source Server. |
| `copyPrivateIp` | boolean | body |  | Whether we should copy the Private IP of the Source Server to the Recovery Instance. |
| `copyTags` | boolean | body |  | Whether we want to copy the tags of the Source Server to the EC2 machine of the Recovery Instance. |
| `licensing` | [Licensing](shapes-1.md#licensing) | body |  | The licensing configuration to be used for this launch configuration. |
| `postLaunchEnabled` | boolean | body |  | Whether we want to activate post-launch actions for the Source Server. |
| `launchIntoInstanceProperties` | [LaunchIntoInstanceProperties](shapes-1.md#launchintoinstanceproperties) | body |  | Launch into existing instance properties. |
| `recoveryMode` | string | body |  | Recovery mode. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateLaunchConfigurationTemplate`

- Updates an existing Launch Configuration Template by ID.
- HTTP: `POST /UpdateLaunchConfigurationTemplate` (success 200)
- CLI: `aws drs update-launch-configuration-template`
- boto3: `update_launch_configuration_template` (client `drs`)
- IAM actions: `drs:UpdateLaunchConfigurationTemplate`

Request (`UpdateLaunchConfigurationTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `launchConfigurationTemplateID` | string | body | yes | length 21..21; pattern `^lct-[0-9a-zA-Z]{17}$` | Launch Configuration Template ID. |
| `launchDisposition` | string | body | no |  | Launch disposition. |
| `targetInstanceTypeRightSizingMethod` | string | body | no |  | Target instance type right-sizing method. |
| `copyPrivateIp` | boolean | body | no |  | Copy private IP. |
| `copyTags` | boolean | body | no |  | Copy tags. |
| `licensing` | [Licensing](shapes-1.md#licensing) | body | no |  | Licensing. |
| `exportBucketArn` | string | body | no | length 20..2048; pattern `^arn:.{16,2044}$` | S3 bucket ARN to export Source Network templates. |
| `postLaunchEnabled` | boolean | body | no |  | Whether we want to activate post-launch actions. |
| `launchIntoSourceInstance` | boolean | body | no |  | DRS will set the 'launch into instance ID' of any source server when performing a drill, recovery or failback to the previous region or availability zone, using the instance ID of the source instance. |
| `recoveryMode` | string | body | no |  | Recovery mode. |

Response (`UpdateLaunchConfigurationTemplateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `launchConfigurationTemplate` | [LaunchConfigurationTemplate](shapes-1.md#launchconfigurationtemplate) | body |  | Updated Launch Configuration Template. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateRecoveryPlan`

- Updates a Recovery Plan's name or description.
- HTTP: `POST /UpdateRecoveryPlan` (success 200)
- CLI: `aws drs update-recovery-plan`
- boto3: `update_recovery_plan` (client `drs`)
- IAM actions: `drs:UpdateRecoveryPlan`

Request (`UpdateRecoveryPlanRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recoveryPlanArn` | string | body | yes | length 20..2048; pattern `^arn:aws(-[a-z0-9]+)*:drs:[a-z0-9-]+:[0-9]{12}:[a-zA-Z0-9_/.-]+$` | The ARN of the Recovery Plan to update. |
| `name` | string | body | no | length 1..256; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _-]*$` |  |
| `description` | string | body | no | length 0..1024 |  |

Response (`UpdateRecoveryPlanResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `recoveryPlan` | [RecoveryPlan](shapes-1.md#recoveryplan) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateRecoveryPlanExecutionStep`

- Updates an execution step. Supports two actions: (1) skip a step that is in `NOT_STARTED` or `FAILED` status; (2) update the wait duration of a `WAIT` type step that is in `NOT_STARTED` status.
- HTTP: `POST /UpdateRecoveryPlanExecutionStep` (success 200)
- CLI: `aws drs update-recovery-plan-execution-step`
- boto3: `update_recovery_plan_execution_step` (client `drs`)
- IAM actions: `drs:UpdateRecoveryPlanExecutionStep`

Request (`UpdateRecoveryPlanExecutionStepRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recoveryPlanExecutionStepArn` | string | body | yes | length 20..2048; pattern `^arn:aws(-[a-z0-9]+)*:drs:[a-z0-9-]+:[0-9]{12}:[a-zA-Z0-9_/.-]+$` | The ARN of the execution step to update. |
| `status` | string | body | no |  | Only SKIPPED is accepted. Step must be in NOT_STARTED or FAILED status. |
| `servers` | list<[RecoveryPlanServer](shapes-1.md#recoveryplanserver)> | body | no | length 1..100 | Full replacement of the server list. Only allowed when the step is in NOT_STARTED status (Server type steps only). |
| `waitDurationMinutes` | integer | body | no | range 1..120 | Updated wait duration. Only allowed when the step is in NOT_STARTED status (Wait type steps only). |

Response (`UpdateRecoveryPlanExecutionStepResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `recoveryPlanExecutionStep` | [RecoveryPlanExecutionStep](shapes-1.md#recoveryplanexecutionstep) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateRecoveryPlanStep`

- Updates a Recovery Plan step's name or configuration. Step type is immutable.
- HTTP: `POST /UpdateRecoveryPlanStep` (success 200)
- CLI: `aws drs update-recovery-plan-step`
- boto3: `update_recovery_plan_step` (client `drs`)
- IAM actions: `drs:UpdateRecoveryPlanStep`

Request (`UpdateRecoveryPlanStepRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recoveryPlanStepArn` | string | body | yes | length 20..2048; pattern `^arn:aws(-[a-z0-9]+)*:drs:[a-z0-9-]+:[0-9]{12}:[a-zA-Z0-9_/.-]+$` | The ARN of the Recovery Plan step to update. |
| `stepName` | string | body | no | length 1..256; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _-]*$` |  |
| `configuration` | [RecoveryPlanStepConfiguration](shapes-1.md#recoveryplanstepconfiguration) | body | no |  |  |

Response (`UpdateRecoveryPlanStepResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `recoveryPlanStep` | [RecoveryPlanStep](shapes-1.md#recoveryplanstep) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateReplicationConfiguration`

- Allows you to update a ReplicationConfiguration by Source Server ID.
- HTTP: `POST /UpdateReplicationConfiguration` (success 200)
- CLI: `aws drs update-replication-configuration`
- boto3: `update_replication_configuration` (client `drs`)
- IAM actions: `drs:UpdateReplicationConfiguration`
- Idempotent

Request (`UpdateReplicationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sourceServerID` | string | body | yes | length 19..19; pattern `^s-[0-9a-zA-Z]{17}$` | The ID of the Source Server for this Replication Configuration. |
| `name` | string | body | no | length 0..128 | The name of the Replication Configuration. |
| `stagingAreaSubnetId` | string | body | no | length 0..255; pattern `^subnet-[0-9a-fA-F]{8,}$` | The subnet to be used by the replication staging area. |
| `associateDefaultSecurityGroup` | boolean | body | no |  | Whether to associate the default Elastic Disaster Recovery Security group with the Replication Configuration. |
| `replicationServersSecurityGroupsIDs` | list<string> | body | no | length 0..32 | The security group IDs that will be used by the replication server. |
| `replicationServerInstanceType` | string | body | no | length 0..255 | The instance type to be used for the replication server. |
| `useDedicatedReplicationServer` | boolean | body | no |  | Whether to use a dedicated Replication Server in the replication staging area. |
| `defaultLargeStagingDiskType` | string | body | no |  | The Staging Disk EBS volume type to be used during replication. |
| `replicatedDisks` | list<[ReplicationConfigurationReplicatedDisk](shapes-1.md#replicationconfigurationreplicateddisk)> | body | no | length 0..60 | The configuration of the disks of the Source Server to be replicated. |
| `ebsEncryption` | string | body | no |  | The type of EBS encryption to be used during replication. |
| `ebsEncryptionKeyArn` | string | body | no | length 20..2048; pattern `^arn:.{16,2044}$` | The ARN of the EBS encryption key to be used during replication. |
| `bandwidthThrottling` | long | body | no | range 0..; model default `0` | Configure bandwidth throttling for the outbound data transfer rate of the Source Server in Mbps. |
| `dataPlaneRouting` | string | body | no |  | The data plane routing mechanism that will be used for replication. |
| `createPublicIP` | boolean | body | no |  | Whether to create a Public IP for the Recovery Instance by default. |
| `stagingAreaTags` | map<string, string> | body | no | sensitive | A set of tags to be associated with all resources created in the replication staging area: EC2 replication server, EBS volumes, EBS snapshots, etc. |
| `pitPolicy` | list<[PITPolicyRule](shapes-1.md#pitpolicyrule)> | body | no | length 3..3 | The Point in time (PIT) policy to manage snapshots taken during replication. |
| `autoReplicateNewDisks` | boolean | body | no |  | Whether to allow the AWS replication agent to automatically replicate newly added disks. |
| `internetProtocol` | string | body | no |  | Which version of the Internet Protocol to use for replication of data. (IPv4 or IPv6) |

Response (`ReplicationConfiguration`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sourceServerID` | string | body | length 19..19; pattern `^s-[0-9a-zA-Z]{17}$` | The ID of the Source Server for this Replication Configuration. |
| `name` | string | body | length 0..128 | The name of the Replication Configuration. |
| `stagingAreaSubnetId` | string | body | length 0..255; pattern `^subnet-[0-9a-fA-F]{8,}$` | The subnet to be used by the replication staging area. |
| `associateDefaultSecurityGroup` | boolean | body |  | Whether to associate the default Elastic Disaster Recovery Security group with the Replication Configuration. |
| `replicationServersSecurityGroupsIDs` | list<string> | body | length 0..32 | The security group IDs that will be used by the replication server. |
| `replicationServerInstanceType` | string | body | length 0..255 | The instance type to be used for the replication server. |
| `useDedicatedReplicationServer` | boolean | body |  | Whether to use a dedicated Replication Server in the replication staging area. |
| `defaultLargeStagingDiskType` | string | body |  | The Staging Disk EBS volume type to be used during replication. |
| `replicatedDisks` | list<[ReplicationConfigurationReplicatedDisk](shapes-1.md#replicationconfigurationreplicateddisk)> | body | length 0..60 | The configuration of the disks of the Source Server to be replicated. |
| `ebsEncryption` | string | body |  | The type of EBS encryption to be used during replication. |
| `ebsEncryptionKeyArn` | string | body | length 20..2048; pattern `^arn:.{16,2044}$` | The ARN of the EBS encryption key to be used during replication. |
| `bandwidthThrottling` | long | body | range 0..; model default `0` | Configure bandwidth throttling for the outbound data transfer rate of the Source Server in Mbps. |
| `dataPlaneRouting` | string | body |  | The data plane routing mechanism that will be used for replication. |
| `createPublicIP` | boolean | body |  | Whether to create a Public IP for the Recovery Instance by default. |
| `stagingAreaTags` | map<string, string> | body | sensitive | A set of tags to be associated with all resources created in the replication staging area: EC2 replication server, EBS volumes, EBS snapshots, etc. |
| `pitPolicy` | list<[PITPolicyRule](shapes-1.md#pitpolicyrule)> | body | length 3..3 | The Point in time (PIT) policy to manage snapshots taken during replication. |
| `autoReplicateNewDisks` | boolean | body |  | Whether to allow the AWS replication agent to automatically replicate newly added disks. |
| `internetProtocol` | string | body |  | Which version of the Internet Protocol to use for replication of data. (IPv4 or IPv6) |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateReplicationConfigurationTemplate`

- Updates a ReplicationConfigurationTemplate by ID.
- HTTP: `POST /UpdateReplicationConfigurationTemplate` (success 200)
- CLI: `aws drs update-replication-configuration-template`
- boto3: `update_replication_configuration_template` (client `drs`)
- IAM actions: `drs:UpdateReplicationConfigurationTemplate`

Request (`UpdateReplicationConfigurationTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `replicationConfigurationTemplateID` | string | body | yes | length 21..21; pattern `^rct-[0-9a-zA-Z]{17}$` | The Replication Configuration Template ID. |
| `arn` | string | body | no | length 20..2048; pattern `^arn:.{16,2044}$` | The Replication Configuration Template ARN. |
| `stagingAreaSubnetId` | string | body | no | length 0..255; pattern `^subnet-[0-9a-fA-F]{8,}$` | The subnet to be used by the replication staging area. |
| `associateDefaultSecurityGroup` | boolean | body | no |  | Whether to associate the default Elastic Disaster Recovery Security group with the Replication Configuration Template. |
| `replicationServersSecurityGroupsIDs` | list<string> | body | no | length 0..32 | The security group IDs that will be used by the replication server. |
| `replicationServerInstanceType` | string | body | no | length 0..255 | The instance type to be used for the replication server. |
| `useDedicatedReplicationServer` | boolean | body | no |  | Whether to use a dedicated Replication Server in the replication staging area. |
| `defaultLargeStagingDiskType` | string | body | no |  | The Staging Disk EBS volume type to be used during replication. |
| `ebsEncryption` | string | body | no |  | The type of EBS encryption to be used during replication. |
| `ebsEncryptionKeyArn` | string | body | no | length 20..2048; pattern `^arn:.{16,2044}$` | The ARN of the EBS encryption key to be used during replication. |
| `bandwidthThrottling` | long | body | no | range 0..; model default `0` | Configure bandwidth throttling for the outbound data transfer rate of the Source Server in Mbps. |
| `dataPlaneRouting` | string | body | no |  | The data plane routing mechanism that will be used for replication. |
| `createPublicIP` | boolean | body | no |  | Whether to create a Public IP for the Recovery Instance by default. |
| `stagingAreaTags` | map<string, string> | body | no | sensitive | A set of tags to be associated with all resources created in the replication staging area: EC2 replication server, EBS volumes, EBS snapshots, etc. |
| `pitPolicy` | list<[PITPolicyRule](shapes-1.md#pitpolicyrule)> | body | no | length 3..3 | The Point in time (PIT) policy to manage snapshots taken during replication. |
| `autoReplicateNewDisks` | boolean | body | no |  | Whether to allow the AWS replication agent to automatically replicate newly added disks. |
| `internetProtocol` | string | body | no |  | Which version of the Internet Protocol to use for replication of data. (IPv4 or IPv6) |

Response (`ReplicationConfigurationTemplate`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `replicationConfigurationTemplateID` | string | body | length 21..21; pattern `^rct-[0-9a-zA-Z]{17}$` | The Replication Configuration Template ID. |
| `arn` | string | body | length 20..2048; pattern `^arn:.{16,2044}$` | The Replication Configuration Template ARN. |
| `stagingAreaSubnetId` | string | body | length 0..255; pattern `^subnet-[0-9a-fA-F]{8,}$` | The subnet to be used by the replication staging area. |
| `associateDefaultSecurityGroup` | boolean | body |  | Whether to associate the default Elastic Disaster Recovery Security group with the Replication Configuration Template. |
| `replicationServersSecurityGroupsIDs` | list<string> | body | length 0..32 | The security group IDs that will be used by the replication server. |
| `replicationServerInstanceType` | string | body | length 0..255 | The instance type to be used for the replication server. |
| `useDedicatedReplicationServer` | boolean | body |  | Whether to use a dedicated Replication Server in the replication staging area. |
| `defaultLargeStagingDiskType` | string | body |  | The Staging Disk EBS volume type to be used during replication. |
| `ebsEncryption` | string | body |  | The type of EBS encryption to be used during replication. |
| `ebsEncryptionKeyArn` | string | body | length 20..2048; pattern `^arn:.{16,2044}$` | The ARN of the EBS encryption key to be used during replication. |
| `bandwidthThrottling` | long | body | range 0..; model default `0` | Configure bandwidth throttling for the outbound data transfer rate of the Source Server in Mbps. |
| `dataPlaneRouting` | string | body |  | The data plane routing mechanism that will be used for replication. |
| `createPublicIP` | boolean | body |  | Whether to create a Public IP for the Recovery Instance by default. |
| `stagingAreaTags` | map<string, string> | body | sensitive | A set of tags to be associated with all resources created in the replication staging area: EC2 replication server, EBS volumes, EBS snapshots, etc. |
| `tags` | map<string, string> | body | sensitive | A set of tags to be associated with the Replication Configuration Template resource. |
| `pitPolicy` | list<[PITPolicyRule](shapes-1.md#pitpolicyrule)> | body | length 3..3 | The Point in time (PIT) policy to manage snapshots taken during replication. |
| `autoReplicateNewDisks` | boolean | body |  | Whether to allow the AWS replication agent to automatically replicate newly added disks. |
| `internetProtocol` | string | body |  | Which version of the Internet Protocol to use for replication of data. (IPv4 or IPv6) |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/drs/service/2020-02-26/drs-2020-02-26.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_drs.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `UpdateRecoveryPlanExecutionStep`: `drs:UpdateRecoveryPlanExecutionStep` (linked to https://docs.aws.amazon.com/drs/latest/APIReference/API_UpdateRecoveryPlanExecutionStep.html).
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/drs/2020-02-26/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/drs/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
