---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/drs/service/2020-02-26/drs-2020-02-26.json
---

# Elastic Disaster Recovery Service operations (drs) (part 1/2)

## Signature / Usage

Operations of `drs` (sdkId `drs`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociateSourceNetworkStack`, built from the `smithy.api#http` trait; no values or body.

```http
POST /AssociateSourceNetworkStack HTTP/1.1
```

## Options / Props

### `AssociateSourceNetworkStack`

- Associate a Source Network to an existing CloudFormation Stack and modify launch templates to use this network. Can be used for reverting to previously deployed CloudFormation stacks.
- HTTP: `POST /AssociateSourceNetworkStack` (success 202)
- CLI: `aws drs associate-source-network-stack`
- boto3: `associate_source_network_stack` (client `drs`)
- IAM actions: `drs:AssociateSourceNetworkStack`

Request (`AssociateSourceNetworkStackRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sourceNetworkID` | string | body | yes | length 20..20; pattern `^sn-[0-9a-zA-Z]{17}$` | The Source Network ID to associate with CloudFormation template. |
| `cfnStackName` | string | body | yes | length 1..128; pattern `^[a-zA-Z][-a-zA-Z0-9]*$`; sensitive | CloudFormation template to associate with a Source Network. |

Response (`AssociateSourceNetworkStackResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `job` | [Job](shapes-1.md#job) | body |  | The Source Network association Job. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `CancelRecoveryPlanExecution`

- Cancels an in-progress Recovery Plan execution. Remaining steps are skipped.
- HTTP: `POST /CancelRecoveryPlanExecution` (success 200)
- CLI: `aws drs cancel-recovery-plan-execution`
- boto3: `cancel_recovery_plan_execution` (client `drs`)
- IAM actions: `drs:CancelRecoveryPlanExecution`

Request (`CancelRecoveryPlanExecutionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recoveryPlanExecutionArn` | string | body | yes | length 20..2048; pattern `^arn:aws(-[a-z0-9]+)*:drs:[a-z0-9-]+:[0-9]{12}:[a-zA-Z0-9_/.-]+$` | The ARN of the Recovery Plan execution to cancel. |

Response (`CancelRecoveryPlanExecutionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `recoveryPlanExecution` | [RecoveryPlanExecution](shapes-1.md#recoveryplanexecution) | body |  | The cancelled Recovery Plan execution. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateExtendedSourceServer`

- Create an extended source server in the target Account based on the source server in staging account.
- HTTP: `POST /CreateExtendedSourceServer` (success 201)
- CLI: `aws drs create-extended-source-server`
- boto3: `create_extended_source_server` (client `drs`)
- IAM actions: `drs:CreateExtendedSourceServer`, `drs:TagResource`

Request (`CreateExtendedSourceServerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sourceServerArn` | string | body | yes | length 20..2048; pattern `^arn:(?:[0-9a-zA-Z_-]+:){3}([0-9]{12,}):source-server/(s-[0-9a-zA-Z]{17})$` | This defines the ARN of the source server in staging Account based on which you want to create an extended source server. |
| `tags` | map<string, string> | body | no | sensitive | A list of tags associated with the extended source server. |

Response (`CreateExtendedSourceServerResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sourceServer` | [SourceServer](shapes-1.md#sourceserver) | body |  | Created extended source server. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateLaunchConfigurationTemplate`

- Creates a new Launch Configuration Template.
- HTTP: `POST /CreateLaunchConfigurationTemplate` (success 201)
- CLI: `aws drs create-launch-configuration-template`
- boto3: `create_launch_configuration_template` (client `drs`)
- IAM actions: `drs:CreateLaunchConfigurationTemplate`, `drs:TagResource`

Request (`CreateLaunchConfigurationTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `tags` | map<string, string> | body | no | sensitive | Request to associate tags during creation of a Launch Configuration Template. |
| `launchDisposition` | string | body | no |  | Launch disposition. |
| `targetInstanceTypeRightSizingMethod` | string | body | no |  | Target instance type right-sizing method. |
| `copyPrivateIp` | boolean | body | no |  | Copy private IP. |
| `copyTags` | boolean | body | no |  | Copy tags. |
| `licensing` | [Licensing](shapes-1.md#licensing) | body | no |  | Licensing. |
| `exportBucketArn` | string | body | no | length 20..2048; pattern `^arn:.{16,2044}$` | S3 bucket ARN to export Source Network templates. |
| `postLaunchEnabled` | boolean | body | no |  | Whether we want to activate post-launch actions. |
| `launchIntoSourceInstance` | boolean | body | no |  | DRS will set the 'launch into instance ID' of any source server when performing a drill, recovery or failback to the previous region or availability zone, using the instance ID of the source instance. |
| `recoveryMode` | string | body | no |  | Recovery mode. |

Response (`CreateLaunchConfigurationTemplateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `launchConfigurationTemplate` | [LaunchConfigurationTemplate](shapes-1.md#launchconfigurationtemplate) | body |  | Created Launch Configuration Template. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateRecoveryPlan`

- Creates a Recovery Plan to orchestrate multi-server disaster recovery.
- HTTP: `POST /CreateRecoveryPlan` (success 201)
- CLI: `aws drs create-recovery-plan`
- boto3: `create_recovery_plan` (client `drs`)
- IAM actions: `drs:CreateRecoveryPlan`, `drs:TagResource`

Request (`CreateRecoveryPlanRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | length 1..256; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _-]*$` |  |
| `description` | string | body | no | length 0..1024 |  |
| `clientToken` | string | body | no | length 0..64 | A unique string provided to ensure request idempotency. |
| `tags` | map<string, string> | body | no | sensitive | The tags to apply to the Recovery Plan. |

Response (`CreateRecoveryPlanResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `recoveryPlan` | [RecoveryPlan](shapes-1.md#recoveryplan) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateRecoveryPlanStep`

- Creates a step in a Recovery Plan. A step is either `SERVER` type (servers to recover in parallel) or `WAIT` type (timed pause between steps).
- HTTP: `POST /CreateRecoveryPlanStep` (success 201)
- CLI: `aws drs create-recovery-plan-step`
- boto3: `create_recovery_plan_step` (client `drs`)
- IAM actions: `drs:CreateRecoveryPlanStep`

Request (`CreateRecoveryPlanStepRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recoveryPlanArn` | string | body | yes | length 20..2048; pattern `^arn:aws(-[a-z0-9]+)*:drs:[a-z0-9-]+:[0-9]{12}:[a-zA-Z0-9_/.-]+$` | The ARN of the Recovery Plan to add the step to. |
| `stepName` | string | body | yes | length 1..256; pattern `^[a-zA-Z0-9][a-zA-Z0-9 _-]*$` |  |
| `stepOrder` | integer | body | no | range 1..20 |  |
| `configuration` | [RecoveryPlanStepConfiguration](shapes-1.md#recoveryplanstepconfiguration) | body | yes |  |  |
| `clientToken` | string | body | no | length 0..64 | A unique string provided to ensure request idempotency. |

Response (`CreateRecoveryPlanStepResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `recoveryPlanStep` | [RecoveryPlanStep](shapes-1.md#recoveryplanstep) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateReplicationConfigurationTemplate`

- Creates a new ReplicationConfigurationTemplate.
- HTTP: `POST /CreateReplicationConfigurationTemplate` (success 201)
- CLI: `aws drs create-replication-configuration-template`
- boto3: `create_replication_configuration_template` (client `drs`)
- IAM actions: `drs:CreateReplicationConfigurationTemplate`, `drs:TagResource`

Request (`CreateReplicationConfigurationTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `stagingAreaSubnetId` | string | body | yes | length 0..255; pattern `^subnet-[0-9a-fA-F]{8,}$` | The subnet to be used by the replication staging area. |
| `associateDefaultSecurityGroup` | boolean | body | no |  | Whether to associate the default Elastic Disaster Recovery Security group with the Replication Configuration Template. |
| `replicationServersSecurityGroupsIDs` | list<string> | body | yes | length 0..32 | The security group IDs that will be used by the replication server. |
| `replicationServerInstanceType` | string | body | no | length 0..255 | The instance type to be used for the replication server. |
| `useDedicatedReplicationServer` | boolean | body | no |  | Whether to use a dedicated Replication Server in the replication staging area. |
| `defaultLargeStagingDiskType` | string | body | no |  | The Staging Disk EBS volume type to be used during replication. |
| `ebsEncryption` | string | body | yes |  | The type of EBS encryption to be used during replication. |
| `ebsEncryptionKeyArn` | string | body | no | length 20..2048; pattern `^arn:.{16,2044}$` | The ARN of the EBS encryption key to be used during replication. |
| `bandwidthThrottling` | long | body | yes | range 0..; model default `0` | Configure bandwidth throttling for the outbound data transfer rate of the Source Server in Mbps. |
| `dataPlaneRouting` | string | body | no |  | The data plane routing mechanism that will be used for replication. |
| `createPublicIP` | boolean | body | no |  | Whether to create a Public IP for the Recovery Instance by default. |
| `stagingAreaTags` | map<string, string> | body | yes | sensitive | A set of tags to be associated with all resources created in the replication staging area: EC2 replication server, EBS volumes, EBS snapshots, etc. |
| `pitPolicy` | list<[PITPolicyRule](shapes-1.md#pitpolicyrule)> | body | yes | length 3..3 | The Point in time (PIT) policy to manage snapshots taken during replication. |
| `tags` | map<string, string> | body | no | sensitive | A set of tags to be associated with the Replication Configuration Template resource. |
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

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateSourceNetwork`

- Create a new Source Network resource for a provided VPC ID.
- HTTP: `POST /CreateSourceNetwork` (success 201)
- CLI: `aws drs create-source-network`
- boto3: `create_source_network` (client `drs`)
- IAM actions: `drs:CreateSourceNetwork`, `drs:TagResource`

Request (`CreateSourceNetworkRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `vpcID` | string | body | yes | length 12..21; pattern `^vpc-[0-9a-fA-F]{8,}$` | Which VPC ID to protect. |
| `originAccountID` | string | body | yes | length 12..12; pattern `[0-9]{12,}` | Account containing the VPC to protect. |
| `originRegion` | string | body | yes | length 0..255; pattern `^(us(-gov)?\|ap\|ca\|cn\|eu\|eusc\|sa\|af\|me\|mx\|il)-([a-z]{2}-)?(central\|north\|(north(?:east\|west))\|south\|south(?:east\|west)\|east\|west)-[0-9]$` | Region containing the VPC to protect. |
| `tags` | map<string, string> | body | no | sensitive | A set of tags to be associated with the Source Network resource. |

Response (`CreateSourceNetworkResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sourceNetworkID` | string | body | length 20..20; pattern `^sn-[0-9a-zA-Z]{17}$` | ID of the created Source Network. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteJob`

- Deletes a single Job by ID.
- HTTP: `POST /DeleteJob` (success 204)
- CLI: `aws drs delete-job`
- boto3: `delete_job` (client `drs`)
- IAM actions: `drs:DeleteJob`
- Idempotent

Request (`DeleteJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobID` | string | body | yes | length 24..24; pattern `^drsjob-[0-9a-zA-Z]{17}$` | The ID of the Job to be deleted. |

Response (`DeleteJobResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception)

### `DeleteLaunchAction`

- Deletes a resource launch action.
- HTTP: `POST /DeleteLaunchAction` (success 204)
- CLI: `aws drs delete-launch-action`
- boto3: `delete_launch_action` (client `drs`)
- IAM actions: `drs:DeleteLaunchAction`

Request (`DeleteLaunchActionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceId` | string | body | yes | pattern `^(s-[0-9a-zA-Z]{17}$\|lct-[0-9a-zA-Z]{17})$` |  |
| `actionId` | string | body | yes | length 1..64; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` |  |

Response (`DeleteLaunchActionResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteLaunchConfigurationTemplate`

- Deletes a single Launch Configuration Template by ID.
- HTTP: `POST /DeleteLaunchConfigurationTemplate` (success 204)
- CLI: `aws drs delete-launch-configuration-template`
- boto3: `delete_launch_configuration_template` (client `drs`)
- IAM actions: `drs:DeleteLaunchConfigurationTemplate`
- Idempotent

Request (`DeleteLaunchConfigurationTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `launchConfigurationTemplateID` | string | body | yes | length 21..21; pattern `^lct-[0-9a-zA-Z]{17}$` | The ID of the Launch Configuration Template to be deleted. |

Response (`DeleteLaunchConfigurationTemplateResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception)

### `DeleteRecoveryInstance`

- Deletes a single Recovery Instance by ID. This deletes the Recovery Instance resource from Elastic Disaster Recovery. The Recovery Instance must be disconnected first in order to delete it.
- HTTP: `POST /DeleteRecoveryInstance` (success 200)
- CLI: `aws drs delete-recovery-instance`
- boto3: `delete_recovery_instance` (client `drs`)
- IAM actions: `drs:DeleteRecoveryInstance`

Request (`DeleteRecoveryInstanceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recoveryInstanceID` | string | body | yes | length 10..19; pattern `^i-[0-9a-fA-F]{8,}$` | The ID of the Recovery Instance to be deleted. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception)

### `DeleteRecoveryPlan`

- Deletes a Recovery Plan. Cannot delete a plan that has an execution in a non-terminal status (`CREATED`, `IN_PROGRESS`).
- HTTP: `POST /DeleteRecoveryPlan` (success 200)
- CLI: `aws drs delete-recovery-plan`
- boto3: `delete_recovery_plan` (client `drs`)
- IAM actions: `drs:DeleteRecoveryPlan`

Request (`DeleteRecoveryPlanRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recoveryPlanArn` | string | body | yes | length 20..2048; pattern `^arn:aws(-[a-z0-9]+)*:drs:[a-z0-9-]+:[0-9]{12}:[a-zA-Z0-9_/.-]+$` | The ARN of the Recovery Plan to delete. |

Response (`DeleteRecoveryPlanResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `recoveryPlanArn` | string | body | length 20..2048; pattern `^arn:aws(-[a-z0-9]+)*:drs:[a-z0-9-]+:[0-9]{12}:[a-zA-Z0-9_/.-]+$` | The ARN of the deleted Recovery Plan. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteRecoveryPlanExecution`

- Deletes a Recovery Plan execution record. Must be in a terminal status.
- HTTP: `POST /DeleteRecoveryPlanExecution` (success 200)
- CLI: `aws drs delete-recovery-plan-execution`
- boto3: `delete_recovery_plan_execution` (client `drs`)
- IAM actions: `drs:DeleteRecoveryPlanExecution`

Request (`DeleteRecoveryPlanExecutionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recoveryPlanExecutionArn` | string | body | yes | length 20..2048; pattern `^arn:aws(-[a-z0-9]+)*:drs:[a-z0-9-]+:[0-9]{12}:[a-zA-Z0-9_/.-]+$` | The ARN of the Recovery Plan execution to delete. |

Response (`DeleteRecoveryPlanExecutionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `recoveryPlanExecutionArn` | string | body | length 20..2048; pattern `^arn:aws(-[a-z0-9]+)*:drs:[a-z0-9-]+:[0-9]{12}:[a-zA-Z0-9_/.-]+$` | The ARN of the deleted Recovery Plan execution. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteRecoveryPlanStep`

- Deletes a step from a Recovery Plan.
- HTTP: `POST /DeleteRecoveryPlanStep` (success 200)
- CLI: `aws drs delete-recovery-plan-step`
- boto3: `delete_recovery_plan_step` (client `drs`)
- IAM actions: `drs:DeleteRecoveryPlanStep`

Request (`DeleteRecoveryPlanStepRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recoveryPlanStepArn` | string | body | yes | length 20..2048; pattern `^arn:aws(-[a-z0-9]+)*:drs:[a-z0-9-]+:[0-9]{12}:[a-zA-Z0-9_/.-]+$` | The ARN of the Recovery Plan step to delete. |

Response (`DeleteRecoveryPlanStepResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `recoveryPlanStepArn` | string | body | length 20..2048; pattern `^arn:aws(-[a-z0-9]+)*:drs:[a-z0-9-]+:[0-9]{12}:[a-zA-Z0-9_/.-]+$` | The ARN of the deleted Recovery Plan step. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteReplicationConfigurationTemplate`

- Deletes a single Replication Configuration Template by ID
- HTTP: `POST /DeleteReplicationConfigurationTemplate` (success 204)
- CLI: `aws drs delete-replication-configuration-template`
- boto3: `delete_replication_configuration_template` (client `drs`)
- IAM actions: `drs:DeleteReplicationConfigurationTemplate`
- Idempotent

Request (`DeleteReplicationConfigurationTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `replicationConfigurationTemplateID` | string | body | yes | length 21..21; pattern `^rct-[0-9a-zA-Z]{17}$` | The ID of the Replication Configuration Template to be deleted. |

Response (`DeleteReplicationConfigurationTemplateResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception)

### `DeleteSourceNetwork`

- Delete Source Network resource.
- HTTP: `POST /DeleteSourceNetwork` (success 204)
- CLI: `aws drs delete-source-network`
- boto3: `delete_source_network` (client `drs`)
- IAM actions: `drs:DeleteSourceNetwork`
- Idempotent

Request (`DeleteSourceNetworkRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sourceNetworkID` | string | body | yes | length 20..20; pattern `^sn-[0-9a-zA-Z]{17}$` | ID of the Source Network to delete. |

Response (`DeleteSourceNetworkResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception)

### `DeleteSourceServer`

- Deletes a single Source Server by ID. The Source Server must be disconnected first.
- HTTP: `POST /DeleteSourceServer` (success 204)
- CLI: `aws drs delete-source-server`
- boto3: `delete_source_server` (client `drs`)
- IAM actions: `drs:DeleteSourceServer`
- Idempotent

Request (`DeleteSourceServerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sourceServerID` | string | body | yes | length 19..19; pattern `^s-[0-9a-zA-Z]{17}$` | The ID of the Source Server to be deleted. |

Response (`DeleteSourceServerResponse`):

(no members)

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception)

### `DescribeJobLogItems`

- Retrieves a detailed Job log with pagination.
- HTTP: `POST /DescribeJobLogItems` (success 200)
- CLI: `aws drs describe-job-log-items`
- boto3: `describe_job_log_items` (client `drs`)
- IAM actions: `drs:DescribeJobLogItems`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`DescribeJobLogItemsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobID` | string | body | yes | length 24..24; pattern `^drsjob-[0-9a-zA-Z]{17}$` | The ID of the Job for which Job log items will be retrieved. |
| `maxResults` | integer | body | no | range 1.. | Maximum number of Job log items to retrieve. |
| `nextToken` | string | body | no | length 0..2048 | The token of the next Job log items to retrieve. |

Response (`DescribeJobLogItemsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[JobLog](shapes-1.md#joblog)> | body |  | An array of Job log items. |
| `nextToken` | string | body | length 0..2048 | The token of the next Job log items to retrieve. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeJobs`

- Returns a list of Jobs. Use the JobsID and fromDate and toDate filters to limit which jobs are returned. The response is sorted by creationDataTime - latest date first. Jobs are created by the StartRecovery, TerminateRecoveryInstances and StartFailbackLaunch APIs. Jobs are also created by DiagnosticLaunch and TerminateDiagnosticInstances, which are APIs available only to \*Support\* and only used in response to relevant support tickets.
- HTTP: `POST /DescribeJobs` (success 200)
- CLI: `aws drs describe-jobs`
- boto3: `describe_jobs` (client `drs`)
- IAM actions: `drs:DescribeJobs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`DescribeJobsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `filters` | [DescribeJobsRequestFilters](shapes-1.md#describejobsrequestfilters) | body | no |  | A set of filters by which to return Jobs. |
| `maxResults` | integer | body | no | range 1.. | Maximum number of Jobs to retrieve. |
| `nextToken` | string | body | no | length 0..2048 | The token of the next Job to retrieve. |

Response (`DescribeJobsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[Job](shapes-1.md#job)> | body |  | An array of Jobs. |
| `nextToken` | string | body | length 0..2048 | The token of the next Job to retrieve. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeLaunchConfigurationTemplates`

- Lists all Launch Configuration Templates, filtered by Launch Configuration Template IDs
- HTTP: `POST /DescribeLaunchConfigurationTemplates` (success 200)
- CLI: `aws drs describe-launch-configuration-templates`
- boto3: `describe_launch_configuration_templates` (client `drs`)
- IAM actions: `drs:DescribeLaunchConfigurationTemplates`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`DescribeLaunchConfigurationTemplatesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `launchConfigurationTemplateIDs` | list<string> | body | no | length 0..1 | Request to filter Launch Configuration Templates list by Launch Configuration Template ID. |
| `maxResults` | integer | body | no | range 1..1000 | Maximum results to be returned in DescribeLaunchConfigurationTemplates. |
| `nextToken` | string | body | no | length 0..2048 | The token of the next Launch Configuration Template to retrieve. |

Response (`DescribeLaunchConfigurationTemplatesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[LaunchConfigurationTemplate](shapes-1.md#launchconfigurationtemplate)> | body | length 0..200 | List of items returned by DescribeLaunchConfigurationTemplates. |
| `nextToken` | string | body | length 0..2048 | The token of the next Launch Configuration Template to retrieve. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeRecoveryInstances`

- Lists all Recovery Instances or multiple Recovery Instances by ID.
- HTTP: `POST /DescribeRecoveryInstances` (success 200)
- CLI: `aws drs describe-recovery-instances`
- boto3: `describe_recovery_instances` (client `drs`)
- IAM actions: `drs:DescribeRecoveryInstances`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`DescribeRecoveryInstancesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `filters` | [DescribeRecoveryInstancesRequestFilters](shapes-1.md#describerecoveryinstancesrequestfilters) | body | no |  | A set of filters by which to return Recovery Instances. |
| `maxResults` | integer | body | no | range 1.. | Maximum number of Recovery Instances to retrieve. |
| `nextToken` | string | body | no | length 0..2048 | The token of the next Recovery Instance to retrieve. |

Response (`DescribeRecoveryInstancesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 0..2048 | The token of the next Recovery Instance to retrieve. |
| `items` | list<[RecoveryInstance](shapes-1.md#recoveryinstance)> | body |  | An array of Recovery Instances. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception)

### `DescribeRecoverySnapshots`

- Lists all Recovery Snapshots for a single Source Server.
- HTTP: `POST /DescribeRecoverySnapshots` (success 200)
- CLI: `aws drs describe-recovery-snapshots`
- boto3: `describe_recovery_snapshots` (client `drs`)
- IAM actions: `drs:DescribeRecoverySnapshots`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`DescribeRecoverySnapshotsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sourceServerID` | string | body | yes | length 19..19; pattern `^s-[0-9a-zA-Z]{17}$` | Filter Recovery Snapshots by Source Server ID. |
| `filters` | [DescribeRecoverySnapshotsRequestFilters](shapes-1.md#describerecoverysnapshotsrequestfilters) | body | no |  | A set of filters by which to return Recovery Snapshots. |
| `order` | string | body | no |  | The sorted ordering by which to return Recovery Snapshots. |
| `maxResults` | integer | body | no | range 1.. | Maximum number of Recovery Snapshots to retrieve. |
| `nextToken` | string | body | no | length 0..2048 | The token of the next Recovery Snapshot to retrieve. |

Response (`DescribeRecoverySnapshotsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[RecoverySnapshot](shapes-1.md#recoverysnapshot)> | body |  | An array of Recovery Snapshots. |
| `nextToken` | string | body | length 0..2048 | The token of the next Recovery Snapshot to retrieve. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeReplicationConfigurationTemplates`

- Lists all ReplicationConfigurationTemplates, filtered by Source Server IDs.
- HTTP: `POST /DescribeReplicationConfigurationTemplates` (success 200)
- CLI: `aws drs describe-replication-configuration-templates`
- boto3: `describe_replication_configuration_templates` (client `drs`)
- IAM actions: `drs:DescribeReplicationConfigurationTemplates`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`DescribeReplicationConfigurationTemplatesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `replicationConfigurationTemplateIDs` | list<string> | body | no | length 0..200 | The IDs of the Replication Configuration Templates to retrieve. An empty list means all Replication Configuration Templates. |
| `maxResults` | integer | body | no | range 1.. | Maximum number of Replication Configuration Templates to retrieve. |
| `nextToken` | string | body | no | length 0..2048 | The token of the next Replication Configuration Template to retrieve. |

Response (`DescribeReplicationConfigurationTemplatesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[ReplicationConfigurationTemplate](shapes-1.md#replicationconfigurationtemplate)> | body |  | An array of Replication Configuration Templates. |
| `nextToken` | string | body | length 0..2048 | The token of the next Replication Configuration Template to retrieve. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeSourceNetworks`

- Lists all Source Networks or multiple Source Networks filtered by ID.
- HTTP: `POST /DescribeSourceNetworks` (success 200)
- CLI: `aws drs describe-source-networks`
- boto3: `describe_source_networks` (client `drs`)
- IAM actions: `drs:DescribeSourceNetworks`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`DescribeSourceNetworksRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `filters` | [DescribeSourceNetworksRequestFilters](shapes-1.md#describesourcenetworksrequestfilters) | body | no |  | A set of filters by which to return Source Networks. |
| `maxResults` | integer | body | no | range 1.. | Maximum number of Source Networks to retrieve. |
| `nextToken` | string | body | no | length 0..2048 | The token of the next Source Networks to retrieve. |

Response (`DescribeSourceNetworksResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[SourceNetwork](shapes-1.md#sourcenetwork)> | body |  | An array of Source Networks. |
| `nextToken` | string | body | length 0..2048 | The token of the next Source Networks to retrieve. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeSourceServers`

- Lists all Source Servers or multiple Source Servers filtered by ID.
- HTTP: `POST /DescribeSourceServers` (success 200)
- CLI: `aws drs describe-source-servers`
- boto3: `describe_source_servers` (client `drs`)
- IAM actions: `drs:DescribeSourceServers`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`DescribeSourceServersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `filters` | [DescribeSourceServersRequestFilters](shapes-1.md#describesourceserversrequestfilters) | body | no |  | A set of filters by which to return Source Servers. |
| `maxResults` | integer | body | no | range 1.. | Maximum number of Source Servers to retrieve. |
| `nextToken` | string | body | no | length 0..2048 | The token of the next Source Server to retrieve. |

Response (`DescribeSourceServersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[SourceServer](shapes-1.md#sourceserver)> | body |  | An array of Source Servers. |
| `nextToken` | string | body | length 0..2048 | The token of the next Source Server to retrieve. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `DisconnectRecoveryInstance`

- Disconnect a Recovery Instance from Elastic Disaster Recovery. Data replication is stopped immediately. All AWS resources created by Elastic Disaster Recovery for enabling the replication of the Recovery Instance will be terminated / deleted within 90 minutes. If the agent on the Recovery Instance has not been prevented from communicating with the Elastic Disaster Recovery service, then it will receive a command to uninstall itself (within approximately 10 minutes). The following properties of the Recovery Instance will be changed immediately: dataReplicationInfo.dataReplicationState will be set to DISCONNECTED; The totalStorageBytes property for each of dataReplicationInfo.replicatedDisks will be set to zero; dataReplicationInfo.lagDuration and dataReplicationInfo.lagDuration will be nullified.
- HTTP: `POST /DisconnectRecoveryInstance` (success 200)
- CLI: `aws drs disconnect-recovery-instance`
- boto3: `disconnect_recovery_instance` (client `drs`)
- IAM actions: `drs:DisconnectRecoveryInstance`

Request (`DisconnectRecoveryInstanceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recoveryInstanceID` | string | body | yes | length 10..19; pattern `^i-[0-9a-fA-F]{8,}$` | The ID of the Recovery Instance to disconnect. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception)

### `DisconnectSourceServer`

- Disconnects a specific Source Server from Elastic Disaster Recovery. Data replication is stopped immediately. All AWS resources created by Elastic Disaster Recovery for enabling the replication of the Source Server will be terminated / deleted within 90 minutes. You cannot disconnect a Source Server if it has a Recovery Instance. If the agent on the Source Server has not been prevented from communicating with the Elastic Disaster Recovery service, then it will receive a command to uninstall itself (within approximately 10 minutes). The following properties of the SourceServer will be changed immediately: dataReplicationInfo.dataReplicationState will be set to DISCONNECTED; The totalStorageBytes property for each of dataReplicationInfo.replicatedDisks will be set to zero; dataReplicationInfo.lagDuration and dataReplicationInfo.lagDuration will be nullified.
- HTTP: `POST /DisconnectSourceServer` (success 200)
- CLI: `aws drs disconnect-source-server`
- boto3: `disconnect_source_server` (client `drs`)
- IAM actions: `drs:DisconnectSourceServer`

Request (`DisconnectSourceServerRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sourceServerID` | string | body | yes | length 19..19; pattern `^s-[0-9a-zA-Z]{17}$` | The ID of the Source Server to disconnect. |

Response (`SourceServer`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sourceServerID` | string | body | length 19..19; pattern `^s-[0-9a-zA-Z]{17}$` | The ID of the Source Server. |
| `arn` | string | body | length 20..2048; pattern `^arn:.{16,2044}$` | The ARN of the Source Server. |
| `tags` | map<string, string> | body | sensitive | The tags associated with the Source Server. |
| `recoveryInstanceId` | string | body | length 10..19; pattern `^i-[0-9a-fA-F]{8,}$` | The ID of the Recovery Instance associated with this Source Server. |
| `lastLaunchResult` | string | body |  | The status of the last recovery launch of this Source Server. |
| `dataReplicationInfo` | [DataReplicationInfo](shapes-1.md#datareplicationinfo) | body |  | The Data Replication Info of the Source Server. |
| `lifeCycle` | [LifeCycle](shapes-1.md#lifecycle) | body |  | The lifecycle information of this Source Server. |
| `sourceProperties` | [SourceProperties](shapes-1.md#sourceproperties) | body |  | The source properties of the Source Server. |
| `stagingArea` | [StagingArea](shapes-1.md#stagingarea) | body |  | The staging area of the source server. |
| `sourceCloudProperties` | [SourceCloudProperties](shapes-1.md#sourcecloudproperties) | body |  | Source cloud properties of the Source Server. |
| `replicationDirection` | string | body |  | Replication direction of the Source Server. |
| `reversedDirectionSourceServerArn` | string | body | length 20..2048; pattern `^arn:(?:[0-9a-zA-Z_-]+:){3}([0-9]{12,}):source-server/(s-[0-9a-zA-Z]{17})$` | For EC2-originated Source Servers which have been failed over and then failed back, this value will mean the ARN of the Source Server on the opposite replication direction. |
| `sourceNetworkID` | string | body | length 20..20; pattern `^sn-[0-9a-zA-Z]{17}$` | ID of the Source Network which is protecting this Source Server's network. |
| `agentVersion` | string | body | pattern `^[0-9]{1,5}.[0-9]{1,5}.[0-9]{1,5}(.[0-9]{4}.[0-9]{3}.[0-9]{4})?$` | The version of the DRS agent installed on the source server |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception)

### `ExportSourceNetworkCfnTemplate`

- Export the Source Network CloudFormation template to an S3 bucket.
- HTTP: `POST /ExportSourceNetworkCfnTemplate` (success 200)
- CLI: `aws drs export-source-network-cfn-template`
- boto3: `export_source_network_cfn_template` (client `drs`)
- IAM actions: `drs:ExportSourceNetworkCfnTemplate`

Request (`ExportSourceNetworkCfnTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sourceNetworkID` | string | body | yes | length 20..20; pattern `^sn-[0-9a-zA-Z]{17}$` | The Source Network ID to export its CloudFormation template to an S3 bucket. |

Response (`ExportSourceNetworkCfnTemplateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `s3DestinationUrl` | string | body | length 0..65536 | S3 bucket URL where the Source Network CloudFormation template was exported to. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetFailbackReplicationConfiguration`

- Lists all Failback ReplicationConfigurations, filtered by Recovery Instance ID.
- HTTP: `POST /GetFailbackReplicationConfiguration` (success 200)
- CLI: `aws drs get-failback-replication-configuration`
- boto3: `get_failback_replication_configuration` (client `drs`)
- IAM actions: `drs:GetFailbackReplicationConfiguration`
- Read-only

Request (`GetFailbackReplicationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recoveryInstanceID` | string | body | yes | length 10..19; pattern `^i-[0-9a-fA-F]{8,}$` | The ID of the Recovery Instance whose failback replication configuration should be returned. |

Response (`GetFailbackReplicationConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `recoveryInstanceID` | string | body | length 10..19; pattern `^i-[0-9a-fA-F]{8,}$` | The ID of the Recovery Instance. |
| `name` | string | body | length 0..256 | The name of the Failback Replication Configuration. |
| `bandwidthThrottling` | long | body | range 0..; model default `0` | Configure bandwidth throttling for the outbound data transfer rate of the Recovery Instance in Mbps. |
| `usePrivateIP` | boolean | body |  | Whether to use Private IP for the failback replication of the Recovery Instance. |
| `internetProtocol` | string | body |  | Which version of the Internet Protocol to use for replication of data. (IPv4 or IPv6) |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception)

### `GetLaunchConfiguration`

- Gets a LaunchConfiguration, filtered by Source Server IDs.
- HTTP: `POST /GetLaunchConfiguration` (success 200)
- CLI: `aws drs get-launch-configuration`
- boto3: `get_launch_configuration` (client `drs`)
- IAM actions: `drs:GetLaunchConfiguration`
- Read-only

Request (`GetLaunchConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sourceServerID` | string | body | yes | length 19..19; pattern `^s-[0-9a-zA-Z]{17}$` | The ID of the Source Server that we want to retrieve a Launch Configuration for. |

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

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception)

### `GetRecoveryPlan`

- Gets a Recovery Plan by ARN.
- HTTP: `POST /GetRecoveryPlan` (success 200)
- CLI: `aws drs get-recovery-plan`
- boto3: `get_recovery_plan` (client `drs`)
- IAM actions: `drs:GetRecoveryPlan`
- Read-only

Request (`GetRecoveryPlanRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recoveryPlanArn` | string | body | yes | length 20..2048; pattern `^arn:aws(-[a-z0-9]+)*:drs:[a-z0-9-]+:[0-9]{12}:[a-zA-Z0-9_/.-]+$` | The ARN of the Recovery Plan to retrieve. |

Response (`GetRecoveryPlanResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `recoveryPlan` | [RecoveryPlan](shapes-1.md#recoveryplan) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetRecoveryPlanExecution`

- Gets the details of a Recovery Plan execution.
- HTTP: `POST /GetRecoveryPlanExecution` (success 200)
- CLI: `aws drs get-recovery-plan-execution`
- boto3: `get_recovery_plan_execution` (client `drs`)
- IAM actions: `drs:GetRecoveryPlanExecution`
- Read-only

Request (`GetRecoveryPlanExecutionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recoveryPlanExecutionArn` | string | body | yes | length 20..2048; pattern `^arn:aws(-[a-z0-9]+)*:drs:[a-z0-9-]+:[0-9]{12}:[a-zA-Z0-9_/.-]+$` | The ARN of the Recovery Plan execution. |

Response (`GetRecoveryPlanExecutionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `recoveryPlanExecution` | [RecoveryPlanExecution](shapes-1.md#recoveryplanexecution) | body |  | The Recovery Plan execution details. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetRecoveryPlanExecutionStep`

- Gets the details of a step within a Recovery Plan execution.
- HTTP: `POST /GetRecoveryPlanExecutionStep` (success 200)
- CLI: `aws drs get-recovery-plan-execution-step`
- boto3: `get_recovery_plan_execution_step` (client `drs`)
- IAM actions: `drs:GetRecoveryPlanExecutionStep`
- Read-only

Request (`GetRecoveryPlanExecutionStepRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recoveryPlanExecutionStepArn` | string | body | yes | length 20..2048; pattern `^arn:aws(-[a-z0-9]+)*:drs:[a-z0-9-]+:[0-9]{12}:[a-zA-Z0-9_/.-]+$` | The ARN of the execution step. |

Response (`GetRecoveryPlanExecutionStepResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `recoveryPlanExecutionStep` | [RecoveryPlanExecutionStep](shapes-1.md#recoveryplanexecutionstep) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetRecoveryPlanStep`

- Gets a Recovery Plan step by ARN.
- HTTP: `POST /GetRecoveryPlanStep` (success 200)
- CLI: `aws drs get-recovery-plan-step`
- boto3: `get_recovery_plan_step` (client `drs`)
- IAM actions: `drs:GetRecoveryPlanStep`
- Read-only

Request (`GetRecoveryPlanStepRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recoveryPlanStepArn` | string | body | yes | length 20..2048; pattern `^arn:aws(-[a-z0-9]+)*:drs:[a-z0-9-]+:[0-9]{12}:[a-zA-Z0-9_/.-]+$` | The ARN of the Recovery Plan step to retrieve. |

Response (`GetRecoveryPlanStepResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `recoveryPlanStep` | [RecoveryPlanStep](shapes-1.md#recoveryplanstep) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetReplicationConfiguration`

- Gets a ReplicationConfiguration, filtered by Source Server ID.
- HTTP: `POST /GetReplicationConfiguration` (success 200)
- CLI: `aws drs get-replication-configuration`
- boto3: `get_replication_configuration` (client `drs`)
- IAM actions: `drs:GetReplicationConfiguration`
- Read-only

Request (`GetReplicationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sourceServerID` | string | body | yes | length 19..19; pattern `^s-[0-9a-zA-Z]{17}$` | The ID of the Source Serve for this Replication Configuration.r |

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

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception)

### `InitializeService`

- Initialize Elastic Disaster Recovery.
- HTTP: `POST /InitializeService` (success 204)
- CLI: `aws drs initialize-service`
- boto3: `initialize_service` (client `drs`)
- IAM actions: `drs:InitializeService`

Request (`InitializeServiceRequest`):

(no members)

Response (`InitializeServiceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListExtensibleSourceServers`

- Returns a list of source servers on a staging account that are extensible, which means that: a. The source server is not already extended into this Account. b. The source server on the Account we’re reading from is not an extension of another source server.
- HTTP: `POST /ListExtensibleSourceServers` (success 200)
- CLI: `aws drs list-extensible-source-servers`
- boto3: `list_extensible_source_servers` (client `drs`)
- IAM actions: `drs:ListExtensibleSourceServers`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListExtensibleSourceServersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `stagingAccountID` | string | body | yes | length 12..12; pattern `[0-9]{12,}` | The Id of the staging Account to retrieve extensible source servers from. |
| `maxResults` | integer | body | no | range 1..300 | The maximum number of extensible source servers to retrieve. |
| `nextToken` | string | body | no | length 0..2048 | The token of the next extensible source server to retrieve. |

Response (`ListExtensibleSourceServersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[StagingSourceServer](shapes-1.md#stagingsourceserver)> | body |  | A list of source servers on a staging Account that are extensible. |
| `nextToken` | string | body | length 0..2048 | The token of the next extensible source server to retrieve. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListLaunchActions`

- Lists resource launch actions.
- HTTP: `POST /ListLaunchActions` (success 200)
- CLI: `aws drs list-launch-actions`
- boto3: `list_launch_actions` (client `drs`)
- IAM actions: `drs:ListLaunchActions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListLaunchActionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceId` | string | body | yes | pattern `^(s-[0-9a-zA-Z]{17}$\|lct-[0-9a-zA-Z]{17})$` |  |
| `filters` | [LaunchActionsRequestFilters](shapes-1.md#launchactionsrequestfilters) | body | no |  | Filters to apply when listing resource launch actions. |
| `maxResults` | integer | body | no | range 1..1000 | Maximum amount of items to return when listing resource launch actions. |
| `nextToken` | string | body | no | length 0..2048 | Next token to use when listing resource launch actions. |

Response (`ListLaunchActionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[LaunchAction](shapes-1.md#launchaction)> | body | length 0..200 | List of resource launch actions. |
| `nextToken` | string | body | length 0..2048 | Next token returned when listing resource launch actions. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception)

### `ListRecoveryPlanExecutionSteps`

- Lists all steps within a Recovery Plan execution.
- HTTP: `POST /ListRecoveryPlanExecutionSteps` (success 200)
- CLI: `aws drs list-recovery-plan-execution-steps`
- boto3: `list_recovery_plan_execution_steps` (client `drs`)
- IAM actions: `drs:ListRecoveryPlanExecutionSteps`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `recoveryPlanExecutionSteps`
- Read-only

Request (`ListRecoveryPlanExecutionStepsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recoveryPlanExecutionArn` | string | body | yes | length 20..2048; pattern `^arn:aws(-[a-z0-9]+)*:drs:[a-z0-9-]+:[0-9]{12}:[a-zA-Z0-9_/.-]+$` | The ARN of the Recovery Plan execution. |
| `filter` | [ListRecoveryPlanExecutionStepsFilter](shapes-1.md#listrecoveryplanexecutionstepsfilter) | body | no |  | Filters for listing execution steps. |
| `maxResults` | integer | body | no | range 1..1000 | Maximum number of results to return. |
| `nextToken` | string | body | no | length 0..2048 | The token for the next page of results. |

Response (`ListRecoveryPlanExecutionStepsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `recoveryPlanExecutionSteps` | list<[RecoveryPlanExecutionStepSummary](shapes-1.md#recoveryplanexecutionstepsummary)> | body |  | The list of execution steps. |
| `nextToken` | string | body | length 0..2048 | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRecoveryPlanExecutions`

- Lists executions of Recovery Plans, optionally filtered by plan or status.
- HTTP: `POST /ListRecoveryPlanExecutions` (success 200)
- CLI: `aws drs list-recovery-plan-executions`
- boto3: `list_recovery_plan_executions` (client `drs`)
- IAM actions: `drs:ListRecoveryPlanExecutions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `recoveryPlanExecutions`
- Read-only

Request (`ListRecoveryPlanExecutionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recoveryPlanArn` | string | body | no | length 20..2048; pattern `^arn:aws(-[a-z0-9]+)*:drs:[a-z0-9-]+:[0-9]{12}:[a-zA-Z0-9_/.-]+$` | Filter executions by Recovery Plan ARN. |
| `status` | string | body | no |  | Filter executions by status. |
| `maxResults` | integer | body | no | range 1..1000 | Maximum number of results to return. |
| `nextToken` | string | body | no | length 0..2048 | The token for the next page of results. |

Response (`ListRecoveryPlanExecutionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `recoveryPlanExecutions` | list<[RecoveryPlanExecutionSummary](shapes-1.md#recoveryplanexecutionsummary)> | body |  | The list of Recovery Plan executions. |
| `nextToken` | string | body | length 0..2048 | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRecoveryPlanSteps`

- Lists all steps in a Recovery Plan.
- HTTP: `POST /ListRecoveryPlanSteps` (success 200)
- CLI: `aws drs list-recovery-plan-steps`
- boto3: `list_recovery_plan_steps` (client `drs`)
- IAM actions: `drs:ListRecoveryPlanSteps`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `recoveryPlanSteps`
- Read-only

Request (`ListRecoveryPlanStepsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recoveryPlanArn` | string | body | yes | length 20..2048; pattern `^arn:aws(-[a-z0-9]+)*:drs:[a-z0-9-]+:[0-9]{12}:[a-zA-Z0-9_/.-]+$` | The ARN of the Recovery Plan. |
| `maxResults` | integer | body | no | range 1..1000 | Maximum number of results to return. |
| `nextToken` | string | body | no | length 0..2048 | The token for the next page of results. |

Response (`ListRecoveryPlanStepsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `recoveryPlanSteps` | list<[RecoveryPlanStep](shapes-1.md#recoveryplanstep)> | body |  | The list of Recovery Plan steps. |
| `nextToken` | string | body | length 0..2048 | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRecoveryPlans`

- Lists all Recovery Plans in the account.
- HTTP: `POST /ListRecoveryPlans` (success 200)
- CLI: `aws drs list-recovery-plans`
- boto3: `list_recovery_plans` (client `drs`)
- IAM actions: `drs:ListRecoveryPlans`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `recoveryPlans`
- Read-only

Request (`ListRecoveryPlansRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no | range 1..1000 | Maximum number of results to return. |
| `nextToken` | string | body | no | length 0..2048 | The token for the next page of results. |

Response (`ListRecoveryPlansResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `recoveryPlans` | list<[RecoveryPlanSummary](shapes-1.md#recoveryplansummary)> | body |  | The list of Recovery Plans. |
| `nextToken` | string | body | length 0..2048 | The token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListStagingAccounts`

- Returns an array of staging accounts for existing extended source servers.
- HTTP: `GET /ListStagingAccounts` (success 200)
- CLI: `aws drs list-staging-accounts`
- boto3: `list_staging_accounts` (client `drs`)
- IAM actions: `drs:ListStagingAccounts`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `accounts`
- Read-only

Request (`ListStagingAccountsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of staging Accounts to retrieve. |
| `nextToken` | string | query `nextToken` | no | length 0..2048 | The token of the next staging Account to retrieve. |

Response (`ListStagingAccountsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `accounts` | list<[Account](shapes-1.md#account)> | body | length 0..50 | An array of staging AWS Accounts. |
| `nextToken` | string | body | length 0..2048 | The token of the next staging Account to retrieve. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- List all tags for your Elastic Disaster Recovery resources.
- HTTP: `GET /tags/{resourceArn}`
- CLI: `aws drs list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `drs`)
- IAM actions: `drs:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..2048; pattern `^arn:.{16,2044}$` | The ARN of the resource whose tags should be returned. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | sensitive | The tags of the requested resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutLaunchAction`

- Puts a resource launch action.
- HTTP: `POST /PutLaunchAction` (success 200)
- CLI: `aws drs put-launch-action`
- boto3: `put_launch_action` (client `drs`)
- IAM actions: `drs:PutLaunchAction`

Request (`PutLaunchActionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceId` | string | body | yes | pattern `^(s-[0-9a-zA-Z]{17}$\|lct-[0-9a-zA-Z]{17})$` |  |
| `actionCode` | string | body | yes | length 1..1011; pattern `^([A-Za-z0-9-/:])+$` | Launch action code. |
| `order` | integer | body | yes | range 2..10000 |  |
| `actionId` | string | body | yes | length 1..64; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` |  |
| `optional` | boolean | body | yes |  | Whether the launch will not be marked as failed if this action fails. |
| `active` | boolean | body | yes |  | Whether the launch action is active. |
| `name` | string | body | yes | length 1..256; pattern `^[A-Za-z0-9][A-Za-z0-9 /_-]*$` |  |
| `actionVersion` | string | body | yes | length 1..10; pattern `^(\$DEFAULT\|\$LATEST\|[0-9]+)$` |  |
| `category` | string | body | yes |  |  |
| `parameters` | map<string, [LaunchActionParameter](shapes-1.md#launchactionparameter)> | body | no | length 0..20 |  |
| `description` | string | body | yes | length 0..1024; pattern `^[0-9a-zA-Z ():/.,'-_#*;\n]*$` |  |

Response (`PutLaunchActionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resourceId` | string | body | pattern `^(s-[0-9a-zA-Z]{17}$\|lct-[0-9a-zA-Z]{17})$` |  |
| `actionId` | string | body | length 1..64; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` |  |
| `actionCode` | string | body | length 1..1011; pattern `^([A-Za-z0-9-/:])+$` | Launch action code. |
| `type` | string | body |  | Launch action type. |
| `name` | string | body | length 1..256; pattern `^[A-Za-z0-9][A-Za-z0-9 /_-]*$` |  |
| `active` | boolean | body |  | Whether the launch action is active. |
| `order` | integer | body | range 2..10000 |  |
| `actionVersion` | string | body | length 1..10; pattern `^(\$DEFAULT\|\$LATEST\|[0-9]+)$` |  |
| `optional` | boolean | body |  | Whether the launch will not be marked as failed if this action fails. |
| `parameters` | map<string, [LaunchActionParameter](shapes-1.md#launchactionparameter)> | body | length 0..20 |  |
| `description` | string | body | length 0..1024; pattern `^[0-9a-zA-Z ():/.,'-_#*;\n]*$` |  |
| `category` | string | body |  |  |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `ReorderRecoveryPlanSteps`

- Reorders steps in a Recovery Plan. Accepts a complete ordered list of step ARNs.
- HTTP: `POST /ReorderRecoveryPlanSteps` (success 200)
- CLI: `aws drs reorder-recovery-plan-steps`
- boto3: `reorder_recovery_plan_steps` (client `drs`)
- IAM actions: `drs:ReorderRecoveryPlanSteps`

Request (`ReorderRecoveryPlanStepsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recoveryPlanArn` | string | body | yes | length 20..2048; pattern `^arn:aws(-[a-z0-9]+)*:drs:[a-z0-9-]+:[0-9]{12}:[a-zA-Z0-9_/.-]+$` | The ARN of the Recovery Plan. |
| `orderedStepArns` | list<string> | body | yes | length 1..20 | Ordered list of all step ARNs representing the desired sequence. |

Response (`ReorderRecoveryPlanStepsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `recoveryPlanSteps` | list<[RecoveryPlanStep](shapes-1.md#recoveryplanstep)> | body |  | The steps with updated order. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `RetryDataReplication`

- Deprecated: WARNING: RetryDataReplication is deprecated
- WARNING: RetryDataReplication is deprecated. Causes the data replication initiation sequence to begin immediately upon next Handshake for the specified Source Server ID, regardless of when the previous initiation started. This command will work only if the Source Server is stalled or is in a DISCONNECTED or STOPPED state.
- HTTP: `POST /RetryDataReplication` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `retry_data_replication` (client `drs`)
- IAM actions: `drs:RetryDataReplication`

Request (`RetryDataReplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sourceServerID` | string | body | yes | length 19..19; pattern `^s-[0-9a-zA-Z]{17}$` | The ID of the Source Server whose data replication should be retried. |

Response (`SourceServer`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sourceServerID` | string | body | length 19..19; pattern `^s-[0-9a-zA-Z]{17}$` | The ID of the Source Server. |
| `arn` | string | body | length 20..2048; pattern `^arn:.{16,2044}$` | The ARN of the Source Server. |
| `tags` | map<string, string> | body | sensitive | The tags associated with the Source Server. |
| `recoveryInstanceId` | string | body | length 10..19; pattern `^i-[0-9a-fA-F]{8,}$` | The ID of the Recovery Instance associated with this Source Server. |
| `lastLaunchResult` | string | body |  | The status of the last recovery launch of this Source Server. |
| `dataReplicationInfo` | [DataReplicationInfo](shapes-1.md#datareplicationinfo) | body |  | The Data Replication Info of the Source Server. |
| `lifeCycle` | [LifeCycle](shapes-1.md#lifecycle) | body |  | The lifecycle information of this Source Server. |
| `sourceProperties` | [SourceProperties](shapes-1.md#sourceproperties) | body |  | The source properties of the Source Server. |
| `stagingArea` | [StagingArea](shapes-1.md#stagingarea) | body |  | The staging area of the source server. |
| `sourceCloudProperties` | [SourceCloudProperties](shapes-1.md#sourcecloudproperties) | body |  | Source cloud properties of the Source Server. |
| `replicationDirection` | string | body |  | Replication direction of the Source Server. |
| `reversedDirectionSourceServerArn` | string | body | length 20..2048; pattern `^arn:(?:[0-9a-zA-Z_-]+:){3}([0-9]{12,}):source-server/(s-[0-9a-zA-Z]{17})$` | For EC2-originated Source Servers which have been failed over and then failed back, this value will mean the ARN of the Source Server on the opposite replication direction. |
| `sourceNetworkID` | string | body | length 20..20; pattern `^sn-[0-9a-zA-Z]{17}$` | ID of the Source Network which is protecting this Source Server's network. |
| `agentVersion` | string | body | pattern `^[0-9]{1,5}.[0-9]{1,5}.[0-9]{1,5}(.[0-9]{4}.[0-9]{3}.[0-9]{4})?$` | The version of the DRS agent installed on the source server |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `RetryRecoveryPlanExecutionStep`

- Retries a failed `SERVER` type execution step.
- HTTP: `POST /RetryRecoveryPlanExecutionStep` (success 200)
- CLI: `aws drs retry-recovery-plan-execution-step`
- boto3: `retry_recovery_plan_execution_step` (client `drs`)
- IAM actions: `drs:RetryRecoveryPlanExecutionStep`

Request (`RetryRecoveryPlanExecutionStepRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recoveryPlanExecutionStepArn` | string | body | yes | length 20..2048; pattern `^arn:aws(-[a-z0-9]+)*:drs:[a-z0-9-]+:[0-9]{12}:[a-zA-Z0-9_/.-]+$` | The ARN of the execution step to retry. |

Response (`RetryRecoveryPlanExecutionStepResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `recoveryPlanExecutionStep` | [RecoveryPlanExecutionStep](shapes-1.md#recoveryplanexecutionstep) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `ReverseReplication`

- Start replication to origin / target region - applies only to protected instances that originated in EC2. For recovery instances on target region - starts replication back to origin region. For failback instances on origin region - starts replication to target region to re-protect them.
- HTTP: `POST /ReverseReplication` (success 200)
- CLI: `aws drs reverse-replication`
- boto3: `reverse_replication` (client `drs`)
- IAM actions: `drs:ReverseReplication`

Request (`ReverseReplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recoveryInstanceID` | string | body | yes | length 10..19; pattern `^i-[0-9a-fA-F]{8,}$` | The ID of the Recovery Instance that we want to reverse the replication for. |

Response (`ReverseReplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `reversedDirectionSourceServerArn` | string | body | length 20..2048; pattern `^arn:(?:[0-9a-zA-Z_-]+:){3}([0-9]{12,}):source-server/(s-[0-9a-zA-Z]{17})$` | ARN of created SourceServer. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartFailbackLaunch`

- Initiates a Job for launching the machine that is being failed back to from the specified Recovery Instance. This will run conversion on the failback client and will reboot your machine, thus completing the failback process.
- HTTP: `POST /StartFailbackLaunch` (success 200)
- CLI: `aws drs start-failback-launch`
- boto3: `start_failback_launch` (client `drs`)
- IAM actions: `drs:StartFailbackLaunch`, `drs:TagResource`

Request (`StartFailbackLaunchRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recoveryInstanceIDs` | list<string> | body | yes | length 1..200 | The IDs of the Recovery Instance whose failback launch we want to request. |
| `tags` | map<string, string> | body | no | sensitive | The tags to be associated with the failback launch Job. |

Response (`StartFailbackLaunchResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `job` | [Job](shapes-1.md#job) | body |  | The failback launch Job. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartRecovery`

- Launches Recovery Instances for the specified Source Servers. For each Source Server you may choose a point in time snapshot to launch from, or use an on demand snapshot.
- HTTP: `POST /StartRecovery` (success 202)
- CLI: `aws drs start-recovery`
- boto3: `start_recovery` (client `drs`)
- IAM actions: `drs:StartRecovery`, `drs:TagResource`

Request (`StartRecoveryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sourceServers` | list<[StartRecoveryRequestSourceServer](shapes-1.md#startrecoveryrequestsourceserver)> | body | yes | length 1..200 | The Source Servers that we want to start a Recovery Job for. |
| `isDrill` | boolean | body | no |  | Whether this Source Server Recovery operation is a drill or not. |
| `tags` | map<string, string> | body | no | sensitive | The tags to be associated with the Recovery Job. |

Response (`StartRecoveryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `job` | [Job](shapes-1.md#job) | body |  | The Recovery Job. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception)

### `StartRecoveryPlanExecution`

- Starts executing a Recovery Plan in `DRILL` or `RECOVERY` mode. A plan cannot have more than one execution in a non-terminal status at a time.
- HTTP: `POST /StartRecoveryPlanExecution` (success 201)
- CLI: `aws drs start-recovery-plan-execution`
- boto3: `start_recovery_plan_execution` (client `drs`)
- IAM actions: `drs:StartRecoveryPlanExecution`, `drs:TagResource`

Request (`StartRecoveryPlanExecutionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `recoveryPlanArn` | string | body | yes | length 20..2048; pattern `^arn:aws(-[a-z0-9]+)*:drs:[a-z0-9-]+:[0-9]{12}:[a-zA-Z0-9_/.-]+$` | The ARN of the Recovery Plan to execute. |
| `mode` | string | body | yes |  | The execution mode (`DRILL` or `RECOVERY`). |
| `clientToken` | string | body | no | length 0..64 | A unique string provided to ensure request idempotency. |
| `sourceServers` | list<[RecoveryPlanExecutionSourceServer](shapes-1.md#recoveryplanexecutionsourceserver)> | body | no | length 0..200 | Optional list of source servers with specific recovery snapshots. If not provided, the latest snapshot is used for each server. |
| `tags` | map<string, string> | body | no | sensitive | The tags to apply to the Recovery Plan execution. |

Response (`StartRecoveryPlanExecutionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `recoveryPlanExecution` | [RecoveryPlanExecution](shapes-1.md#recoveryplanexecution) | body |  | The started Recovery Plan execution. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartReplication`

- Starts replication for a stopped Source Server. This action would make the Source Server protected again and restart billing for it.
- HTTP: `POST /StartReplication` (success 200)
- CLI: `aws drs start-replication`
- boto3: `start_replication` (client `drs`)
- IAM actions: `drs:StartReplication`

Request (`StartReplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sourceServerID` | string | body | yes | length 19..19; pattern `^s-[0-9a-zA-Z]{17}$` | The ID of the Source Server to start replication for. |

Response (`StartReplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sourceServer` | [SourceServer](shapes-1.md#sourceserver) | body |  | The Source Server that this action was targeted on. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception)

### `StartSourceNetworkRecovery`

- Deploy VPC for the specified Source Network and modify launch templates to use this network. The VPC will be deployed using a dedicated CloudFormation stack.
- HTTP: `POST /StartSourceNetworkRecovery` (success 202)
- CLI: `aws drs start-source-network-recovery`
- boto3: `start_source_network_recovery` (client `drs`)
- IAM actions: `drs:StartSourceNetworkRecovery`, `drs:TagResource`

Request (`StartSourceNetworkRecoveryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sourceNetworks` | list<[StartSourceNetworkRecoveryRequestNetworkEntry](shapes-1.md#startsourcenetworkrecoveryrequestnetworkentry)> | body | yes | length 1..100 | The Source Networks that we want to start a Recovery Job for. |
| `deployAsNew` | boolean | body | no |  | Don't update existing CloudFormation Stack, recover the network using a new stack. |
| `tags` | map<string, string> | body | no | sensitive | The tags to be associated with the Source Network recovery Job. |

Response (`StartSourceNetworkRecoveryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `job` | [Job](shapes-1.md#job) | body |  | The Source Network recovery Job. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartSourceNetworkReplication`

- Starts replication for a Source Network. This action would make the Source Network protected.
- HTTP: `POST /StartSourceNetworkReplication` (success 200)
- CLI: `aws drs start-source-network-replication`
- boto3: `start_source_network_replication` (client `drs`)
- IAM actions: `drs:StartSourceNetworkReplication`

Request (`StartSourceNetworkReplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `sourceNetworkID` | string | body | yes | length 20..20; pattern `^sn-[0-9a-zA-Z]{17}$` | ID of the Source Network to replicate. |

Response (`StartSourceNetworkReplicationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sourceNetwork` | [SourceNetwork](shapes-1.md#sourcenetwork) | body |  | Source Network which was requested for replication. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UninitializedAccountException`](shapes-1.md#uninitializedaccountexception)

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

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/drs/service/2020-02-26/drs-2020-02-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the operation `RetryDataReplication` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "WARNING: RetryDataReplication is deprecated").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_drs.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `RetryRecoveryPlanExecutionStep`: `drs:RetryRecoveryPlanExecutionStep` (linked to https://docs.aws.amazon.com/drs/latest/APIReference/API_RetryRecoveryPlanExecutionStep.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/drs/2020-02-26/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/drs/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
