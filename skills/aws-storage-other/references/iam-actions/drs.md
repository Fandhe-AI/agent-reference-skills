---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_drs.html
---

# AWS Elastic Disaster Recovery IAM actions, resources and condition keys (`drs`)

## Signature / Usage

Use `drs:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `drs` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/drs/latest/userguide/supported-iam-actions-tagging.html (lines 24-64 of its Markdown twin https://docs.aws.amazon.com/drs/latest/userguide/supported-iam-actions-tagging.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
	"Version":"2012-10-17",
	"Statement": [
		{
			"Effect": "Allow",
			"Action": [
				"drs:GetAgentInstallationAssetsForDrs",
				"drs:SendClientLogsForDrs",
				"drs:CreateSourceServerForDrs",
				"drs:CreateRecoveryInstanceForDrs",
				"drs:DescribeRecoveryInstances"
			],
			"Resource": "*"
		},
		{
			"Effect": "Allow",
			"Action": "drs:TagResource",
			"Resource": "arn:aws:drs:*:*:source-server/*",
			"Condition": {
				"StringEquals": {
					"drs:CreateAction": "CreateSourceServerForDrs"
				}
			}
		},
		{
			"Effect": "Allow",
			"Action": "drs:TagResource",
			"Resource": "arn:aws:drs:*:*:recovery-instance/*",
			"Condition": {
				"StringEquals": {
					"drs:CreateAction": "CreateRecoveryInstanceForDrs"
				}
			}
		},
		{
			"Effect": "Allow",
			"Action": "drs:IssueAgentCertificateForDrs",
			"Resource": "arn:aws:drs:*:*:source-server/*"
		}
	]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `drs:AssociateSourceNetworkStack` | Grants permission to associate CloudFormation stack with source network | Write | SourceNetworkResource\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `drs:CancelRecoveryPlanExecution` | Grants permission to cancel a recovery plan execution | Write | RecoveryPlanExecutionResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:CreateExtendedSourceServer` | Grants permission to extend a source server | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `drs:CreateLaunchConfigurationTemplate` | Grants permission to create launch configuration template | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `drs:CreateRecoveryPlan` | Grants permission to create a recovery plan | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `drs:CreateRecoveryPlanStep` | Grants permission to create a step in a recovery plan | Write | RecoveryPlanResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:CreateReplicationConfigurationTemplate` | Grants permission to create replication configuration template | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `drs:CreateSourceNetwork` | Grants permission to create a source network | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `drs:DeleteJob` | Grants permission to delete a job | Write | JobResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:DeleteLaunchAction` | Grants permission to delete a launch action | Write | LaunchConfigurationTemplateResource, SourceServerResource | `aws:ResourceTag/${TagKey}` |
| `drs:DeleteLaunchConfigurationTemplate` | Grants permission to delete launch configuration template | Write | LaunchConfigurationTemplateResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:DeleteRecoveryInstance` | Grants permission to delete recovery instance | Write | RecoveryInstanceResource\* | `aws:ResourceTag/${TagKey}`, `drs:EC2InstanceARN` |
| `drs:DeleteRecoveryPlan` | Grants permission to delete a recovery plan | Write | RecoveryPlanResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:DeleteRecoveryPlanExecution` | Grants permission to delete a recovery plan execution | Write | RecoveryPlanExecutionResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:DeleteRecoveryPlanStep` | Grants permission to delete a recovery plan step | Write | RecoveryPlanResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:DeleteReplicationConfigurationTemplate` | Grants permission to delete replication configuration template | Write | ReplicationConfigurationTemplateResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:DeleteSourceNetwork` | Grants permission to delete source network | Write | SourceNetworkResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:DeleteSourceServer` | Grants permission to delete source server | Write | SourceServerResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:DescribeJobLogItems` | Grants permission to describe job log items | Read | JobResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:DescribeJobs` | Grants permission to describe jobs | Read | not listed | not listed |
| `drs:DescribeLaunchConfigurationTemplates` | Grants permission to describe launch configuration template | Read | not listed | not listed |
| `drs:DescribeRecoveryInstances` | Grants permission to describe recovery instances | Read | not listed | not listed |
| `drs:DescribeRecoverySnapshots` | Grants permission to describe recovery snapshots | Read | SourceServerResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:DescribeReplicationConfigurationTemplates` | Grants permission to describe replication configuration template | Read | not listed | not listed |
| `drs:DescribeSourceNetworks` | Grants permission to describe source networks | Read | not listed | not listed |
| `drs:DescribeSourceServers` | Grants permission to describe source servers | Read | not listed | not listed |
| `drs:DisconnectRecoveryInstance` | Grants permission to disconnect recovery instance | Write | RecoveryInstanceResource\* | `aws:ResourceTag/${TagKey}`, `drs:EC2InstanceARN` |
| `drs:DisconnectSourceServer` | Grants permission to disconnect source server | Write | SourceServerResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:ExportSourceNetworkCfnTemplate` | Grants permission to export CloudFormation template which contains source network resources | Write | SourceNetworkResource\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `drs:GetFailbackReplicationConfiguration` | Grants permission to get failback replication configuration | Read | RecoveryInstanceResource\* | `aws:ResourceTag/${TagKey}`, `drs:EC2InstanceARN` |
| `drs:GetLaunchConfiguration` | Grants permission to get launch configuration | Read | SourceServerResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:GetRecoveryPlan` | Grants permission to get a recovery plan | Read | RecoveryPlanResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:GetRecoveryPlanExecution` | Grants permission to get a recovery plan execution | Read | RecoveryPlanExecutionResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:GetRecoveryPlanExecutionStep` | Grants permission to get a recovery plan execution step | Read | RecoveryPlanExecutionResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:GetRecoveryPlanStep` | Grants permission to get a recovery plan step | Read | RecoveryPlanResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:GetReplicationConfiguration` | Grants permission to get replication configuration | Read | SourceServerResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:InitializeService` | Grants permission to initialize service | Write | not listed | not listed |
| `drs:ListExtensibleSourceServers` | Grants permission to list extensible source servers | Read | not listed | not listed |
| `drs:ListLaunchActions` | Grants permission to list launch actions | Read | LaunchConfigurationTemplateResource, SourceServerResource | `aws:ResourceTag/${TagKey}` |
| `drs:ListRecoveryPlanExecutionSteps` | Grants permission to list recovery plan execution steps | Read | RecoveryPlanExecutionResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:ListRecoveryPlanExecutions` | Grants permission to list recovery plan executions | Read | RecoveryPlanResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:ListRecoveryPlanSteps` | Grants permission to list recovery plan steps | Read | RecoveryPlanResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:ListRecoveryPlans` | Grants permission to list recovery plans | Read | not listed | not listed |
| `drs:ListStagingAccounts` | Grants permission to list staging accounts | Read | not listed | not listed |
| `drs:ListTagsForResource` | Grants permission to list tags for a resource | Read | not listed | not listed |
| `drs:PutLaunchAction` | Grants permission to put a launch action | Write | LaunchConfigurationTemplateResource, SourceServerResource | `aws:ResourceTag/${TagKey}` |
| `drs:ReorderRecoveryPlanSteps` | Grants permission to reorder steps in a recovery plan | Write | RecoveryPlanResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:RetryDataReplication` | Grants permission to retry data replication | Write | SourceServerResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:RetryRecoveryPlanExecutionStep` | Grants permission to retry a recovery plan execution step | Write | RecoveryPlanExecutionResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:ReverseReplication` | Grants permission to reverse replication | Write | RecoveryInstanceResource\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `drs:EC2InstanceARN` |
| `drs:StartFailbackLaunch` | Grants permission to start failback launch | Write | RecoveryInstanceResource\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `drs:EC2InstanceARN` |
| `drs:StartRecovery` | Grants permission to start recovery | Write | SourceServerResource\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `drs:StartRecoveryPlanExecution` | Grants permission to start a recovery plan execution | Write | RecoveryPlanResource\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `drs:StartReplication` | Grants permission to start replication | Write | SourceServerResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:StartSourceNetworkRecovery` | Grants permission to start network recovery | Write | SourceNetworkResource\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `drs:StartSourceNetworkReplication` | Grants permission to start network replication | Write | SourceNetworkResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:StopFailback` | Grants permission to stop failback | Write | RecoveryInstanceResource\* | `aws:ResourceTag/${TagKey}`, `drs:EC2InstanceARN` |
| `drs:StopReplication` | Grants permission to stop replication | Write | SourceServerResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:StopSourceNetworkReplication` | Grants permission to stop network replication | Write | SourceNetworkResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:TagResource` | Grants permission to assign a resource tag | Tagging, Write | JobResource, LaunchConfigurationTemplateResource, RecoveryInstanceResource, RecoveryPlanExecutionResource, RecoveryPlanResource, ReplicationConfigurationTemplateResource, SourceNetworkResource, SourceServerResource | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `drs:CreateAction`, `drs:EC2InstanceARN` |
| `drs:TerminateRecoveryInstances` | Grants permission to terminate recovery instances | Write | RecoveryInstanceResource\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `drs:EC2InstanceARN` |
| `drs:UntagResource` | Grants permission to untag a resource | Tagging, Write | JobResource, LaunchConfigurationTemplateResource, RecoveryInstanceResource, RecoveryPlanExecutionResource, RecoveryPlanResource, ReplicationConfigurationTemplateResource, SourceNetworkResource, SourceServerResource | `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `drs:EC2InstanceARN` |
| `drs:UpdateFailbackReplicationConfiguration` | Grants permission to update failback replication configuration | Write | RecoveryInstanceResource\* | `aws:ResourceTag/${TagKey}`, `drs:EC2InstanceARN` |
| `drs:UpdateLaunchConfiguration` | Grants permission to update launch configuration | Write | SourceServerResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:UpdateLaunchConfigurationTemplate` | Grants permission to update launch configuration | Write | LaunchConfigurationTemplateResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:UpdateRecoveryPlan` | Grants permission to update a recovery plan | Write | RecoveryPlanResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:UpdateRecoveryPlanExecutionStep` | Grants permission to update a recovery plan execution step | Write | RecoveryPlanExecutionResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:UpdateRecoveryPlanStep` | Grants permission to update a recovery plan step | Write | RecoveryPlanResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:UpdateReplicationConfiguration` | Grants permission to update replication configuration | Write | SourceServerResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:UpdateReplicationConfigurationTemplate` | Grants permission to update replication configuration template | Write | ReplicationConfigurationTemplateResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:AssociateFailbackClientToRecoveryInstanceForDrs` | Grants permission to get associate failback client to recovery instance | Write | RecoveryInstanceResource\* | `aws:ResourceTag/${TagKey}`, `drs:EC2InstanceARN` |
| `drs:BatchCreateVolumeSnapshotGroupForDrs` | Grants permission to batch create volume snapshot group | Write | RecoveryInstanceResource\*, SourceServerResource\* | `aws:ResourceTag/${TagKey}`, `drs:EC2InstanceARN` |
| `drs:BatchDeleteSnapshotRequestForDrs` | Grants permission to batch delete snapshot request | Write | not listed | not listed |
| `drs:CreateConvertedSnapshotForDrs` | Grants permission to create converted snapshot | Write | SourceServerResource\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `drs:CreateRecoveryInstanceForDrs` | Grants permission to create recovery instance | Write | SourceServerResource\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `drs:CreateSourceServerForDrs` | Grants permission to create a source server | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `drs:DescribeReplicationServerAssociationsForDrs` | Grants permission to describe replication server associations | Read | not listed | not listed |
| `drs:DescribeSnapshotRequestsForDrs` | Grants permission to describe snapshot requests | Read | not listed | not listed |
| `drs:GetAgentCommandForDrs` | Grants permission to get agent command | Read | RecoveryInstanceResource\*, SourceServerResource\* | `aws:ResourceTag/${TagKey}`, `drs:EC2InstanceARN` |
| `drs:GetAgentConfirmedResumeInfoForDrs` | Grants permission to get agent confirmed resume info | Read | RecoveryInstanceResource\*, SourceServerResource\* | `aws:ResourceTag/${TagKey}`, `drs:EC2InstanceARN` |
| `drs:GetAgentInstallationAssetsForDrs` | Grants permission to get agent installation assets | Read | not listed | not listed |
| `drs:GetAgentReplicationInfoForDrs` | Grants permission to get agent replication info | Read | RecoveryInstanceResource\*, SourceServerResource\* | `aws:ResourceTag/${TagKey}`, `drs:EC2InstanceARN` |
| `drs:GetAgentRuntimeConfigurationForDrs` | Grants permission to get agent runtime configuration | Read | RecoveryInstanceResource\*, SourceServerResource\* | `aws:ResourceTag/${TagKey}`, `drs:EC2InstanceARN` |
| `drs:GetAgentSnapshotCreditsForDrs` | Grants permission to get agent snapshot credits | Read | RecoveryInstanceResource\*, SourceServerResource\* | `aws:ResourceTag/${TagKey}`, `drs:EC2InstanceARN` |
| `drs:GetChannelCommandsForDrs` | Grants permission to get channel commands | Read | not listed | not listed |
| `drs:GetFailbackCommandForDrs` | Grants permission to get failback command | Read | RecoveryInstanceResource\* | `aws:ResourceTag/${TagKey}`, `drs:EC2InstanceARN` |
| `drs:GetFailbackLaunchRequestedForDrs` | Grants permission to get failback launch requested | Read | RecoveryInstanceResource\* | `aws:ResourceTag/${TagKey}`, `drs:EC2InstanceARN` |
| `drs:GetSuggestedFailbackClientDeviceMappingForDrs` | Grants permission to get suggested failback client device mapping | Read | RecoveryInstanceResource\* | `aws:ResourceTag/${TagKey}`, `drs:EC2InstanceARN` |
| `drs:IssueAgentCertificateForDrs` | Grants permission to issue an agent certificate | Write | RecoveryInstanceResource\*, SourceServerResource\* | `aws:ResourceTag/${TagKey}`, `drs:EC2InstanceARN` |
| `drs:NotifyAgentAuthenticationForDrs` | Grants permission to notify agent authentication | Write | RecoveryInstanceResource\*, SourceServerResource\* | `aws:ResourceTag/${TagKey}`, `drs:EC2InstanceARN` |
| `drs:NotifyAgentConnectedForDrs` | Grants permission to notify agent is connected | Write | RecoveryInstanceResource\*, SourceServerResource\* | `aws:ResourceTag/${TagKey}`, `drs:EC2InstanceARN` |
| `drs:NotifyAgentDisconnectedForDrs` | Grants permission to notify agent is disconnected | Write | RecoveryInstanceResource\*, SourceServerResource\* | `aws:ResourceTag/${TagKey}`, `drs:EC2InstanceARN` |
| `drs:NotifyAgentReplicationProgressForDrs` | Grants permission to notify agent replication progress | Write | RecoveryInstanceResource\*, SourceServerResource\* | `aws:ResourceTag/${TagKey}`, `drs:EC2InstanceARN` |
| `drs:NotifyConsistencyAttainedForDrs` | Grants permission to notify consistency attained | Write | RecoveryInstanceResource\* | `aws:ResourceTag/${TagKey}`, `drs:EC2InstanceARN` |
| `drs:NotifyReplicationServerAuthenticationForDrs` | Grants permission to notify replication server authentication | Write | RecoveryInstanceResource\* | `aws:ResourceTag/${TagKey}`, `drs:EC2InstanceARN` |
| `drs:NotifyVolumeEventForDrs` | Grants permission to notify replicator volume events | Write | SourceServerResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:RebindSourceServer` | Grants permission to rebind a source server to a new instance after an availability zone failover | Write | SourceServerResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:SendAgentLogsForDrs` | Grants permission to send agent logs | Write | RecoveryInstanceResource\*, SourceServerResource\* | `aws:ResourceTag/${TagKey}`, `drs:EC2InstanceARN` |
| `drs:SendAgentMetricsForDrs` | Grants permission to send agent metrics | Write | RecoveryInstanceResource\*, SourceServerResource\* | `aws:ResourceTag/${TagKey}`, `drs:EC2InstanceARN` |
| `drs:SendChannelCommandResultForDrs` | Grants permission to send channel command result | Write | not listed | not listed |
| `drs:SendClientLogsForDrs` | Grants permission to send client logs | Write | not listed | not listed |
| `drs:SendClientMetricsForDrs` | Grants permission to send client metrics | Write | not listed | not listed |
| `drs:SendVolumeStatsForDrs` | Grants permission to send volume throughput statistics | Write | SourceServerResource\* | `aws:ResourceTag/${TagKey}` |
| `drs:UpdateAgentBacklogForDrs` | Grants permission to update agent backlog | Write | RecoveryInstanceResource\*, SourceServerResource\* | `aws:ResourceTag/${TagKey}`, `drs:EC2InstanceARN` |
| `drs:UpdateAgentConversionInfoForDrs` | Grants permission to update agent conversion info | Write | RecoveryInstanceResource\*, SourceServerResource\* | `aws:ResourceTag/${TagKey}`, `drs:EC2InstanceARN` |
| `drs:UpdateAgentReplicationInfoForDrs` | Grants permission to update agent replication info | Write | RecoveryInstanceResource\*, SourceServerResource\* | `aws:ResourceTag/${TagKey}`, `drs:EC2InstanceARN` |
| `drs:UpdateAgentReplicationProcessStateForDrs` | Grants permission to update agent replication process state | Write | RecoveryInstanceResource\*, SourceServerResource\* | `aws:ResourceTag/${TagKey}`, `drs:EC2InstanceARN` |
| `drs:UpdateAgentSourcePropertiesForDrs` | Grants permission to update agent source properties | Write | RecoveryInstanceResource\*, SourceServerResource\* | `aws:ResourceTag/${TagKey}`, `drs:EC2InstanceARN` |
| `drs:UpdateFailbackClientDeviceMappingForDrs` | Grants permission to update failback client device mapping | Write | RecoveryInstanceResource\* | `aws:ResourceTag/${TagKey}`, `drs:EC2InstanceARN` |
| `drs:UpdateFailbackClientLastSeenForDrs` | Grants permission to update failback client last seen | Write | RecoveryInstanceResource\* | `aws:ResourceTag/${TagKey}`, `drs:EC2InstanceARN` |
| `drs:UpdateReplicationCertificateForDrs` | Grants permission to update a replication certificate | Write | RecoveryInstanceResource\* | `aws:ResourceTag/${TagKey}`, `drs:EC2InstanceARN` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `JobResource` | `arn:${Partition}:drs:${Region}:${Account}:job/${JobID}` | `aws:ResourceTag/${TagKey}` |
| `LaunchConfigurationTemplateResource` | `arn:${Partition}:drs:${Region}:${Account}:launch-configuration-template/${LaunchConfigurationTemplateID}` | `aws:ResourceTag/${TagKey}` |
| `RecoveryInstanceResource` | `arn:${Partition}:drs:${Region}:${Account}:recovery-instance/${RecoveryInstanceID}` | `aws:ResourceTag/${TagKey}`, `drs:EC2InstanceARN` |
| `RecoveryPlanExecutionResource` | `arn:${Partition}:drs:${Region}:${Account}:recovery-plan-execution/${RecoveryPlanExecutionID}` | `aws:ResourceTag/${TagKey}` |
| `RecoveryPlanResource` | `arn:${Partition}:drs:${Region}:${Account}:recovery-plan/${RecoveryPlanID}` | `aws:ResourceTag/${TagKey}` |
| `ReplicationConfigurationTemplateResource` | `arn:${Partition}:drs:${Region}:${Account}:replication-configuration-template/${ReplicationConfigurationTemplateID}` | `aws:ResourceTag/${TagKey}` |
| `SourceNetworkResource` | `arn:${Partition}:drs:${Region}:${Account}:source-network/${SourceNetworkID}` | `aws:ResourceTag/${TagKey}` |
| `SourceServerResource` | `arn:${Partition}:drs:${Region}:${Account}:source-server/${SourceServerID}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |
| `drs:CreateAction` | Filters access by the name of a resource-creating API action | String |
| `drs:EC2InstanceARN` | Filters access by the EC2 instance the request originated from | ARN |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateSourceNetworkStack` | not listed | `drs:AssociateSourceNetworkStack` |
| `CancelRecoveryPlanExecution` | not listed | `drs:CancelRecoveryPlanExecution` |
| `CreateExtendedSourceServer` | not listed | `drs:CreateExtendedSourceServer`, `drs:TagResource` |
| `CreateLaunchConfigurationTemplate` | not listed | `drs:CreateLaunchConfigurationTemplate`, `drs:TagResource` |
| `CreateRecoveryPlan` | not listed | `drs:CreateRecoveryPlan`, `drs:TagResource` |
| `CreateRecoveryPlanStep` | not listed | `drs:CreateRecoveryPlanStep` |
| `CreateReplicationConfigurationTemplate` | not listed | `drs:CreateReplicationConfigurationTemplate`, `drs:TagResource` |
| `CreateSourceNetwork` | not listed | `drs:CreateSourceNetwork`, `drs:TagResource` |
| `DeleteJob` | not listed | `drs:DeleteJob` |
| `DeleteLaunchAction` | not listed | `drs:DeleteLaunchAction` |
| `DeleteLaunchConfigurationTemplate` | not listed | `drs:DeleteLaunchConfigurationTemplate` |
| `DeleteRecoveryInstance` | not listed | `drs:DeleteRecoveryInstance` |
| `DeleteRecoveryPlan` | not listed | `drs:DeleteRecoveryPlan` |
| `DeleteRecoveryPlanExecution` | not listed | `drs:DeleteRecoveryPlanExecution` |
| `DeleteRecoveryPlanStep` | not listed | `drs:DeleteRecoveryPlanStep` |
| `DeleteReplicationConfigurationTemplate` | not listed | `drs:DeleteReplicationConfigurationTemplate` |
| `DeleteSourceNetwork` | not listed | `drs:DeleteSourceNetwork` |
| `DeleteSourceServer` | not listed | `drs:DeleteSourceServer` |
| `DescribeJobLogItems` | not listed | `drs:DescribeJobLogItems` |
| `DescribeJobs` | not listed | `drs:DescribeJobs` |
| `DescribeLaunchConfigurationTemplates` | not listed | `drs:DescribeLaunchConfigurationTemplates` |
| `DescribeRecoveryInstances` | not listed | `drs:DescribeRecoveryInstances` |
| `DescribeRecoverySnapshots` | not listed | `drs:DescribeRecoverySnapshots` |
| `DescribeReplicationConfigurationTemplates` | not listed | `drs:DescribeReplicationConfigurationTemplates` |
| `DescribeSourceNetworks` | not listed | `drs:DescribeSourceNetworks` |
| `DescribeSourceServers` | not listed | `drs:DescribeSourceServers` |
| `DisconnectRecoveryInstance` | not listed | `drs:DisconnectRecoveryInstance` |
| `DisconnectSourceServer` | not listed | `drs:DisconnectSourceServer` |
| `ExportSourceNetworkCfnTemplate` | not listed | `drs:ExportSourceNetworkCfnTemplate` |
| `GetFailbackReplicationConfiguration` | not listed | `drs:GetFailbackReplicationConfiguration` |
| `GetLaunchConfiguration` | not listed | `drs:GetLaunchConfiguration` |
| `GetRecoveryPlan` | not listed | `drs:GetRecoveryPlan` |
| `GetRecoveryPlanExecution` | not listed | `drs:GetRecoveryPlanExecution` |
| `GetRecoveryPlanExecutionStep` | not listed | `drs:GetRecoveryPlanExecutionStep` |
| `GetRecoveryPlanStep` | not listed | `drs:GetRecoveryPlanStep` |
| `GetReplicationConfiguration` | not listed | `drs:GetReplicationConfiguration` |
| `InitializeService` | not listed | `drs:InitializeService` |
| `ListExtensibleSourceServers` | not listed | `drs:ListExtensibleSourceServers` |
| `ListLaunchActions` | not listed | `drs:ListLaunchActions` |
| `ListRecoveryPlanExecutionSteps` | not listed | `drs:ListRecoveryPlanExecutionSteps` |
| `ListRecoveryPlanExecutions` | not listed | `drs:ListRecoveryPlanExecutions` |
| `ListRecoveryPlanSteps` | not listed | `drs:ListRecoveryPlanSteps` |
| `ListRecoveryPlans` | not listed | `drs:ListRecoveryPlans` |
| `ListStagingAccounts` | not listed | `drs:ListStagingAccounts` |
| `ListTagsForResource` | not listed | `drs:ListTagsForResource` |
| `PutLaunchAction` | not listed | `drs:PutLaunchAction` |
| `ReorderRecoveryPlanSteps` | not listed | `drs:ReorderRecoveryPlanSteps` |
| `RetryDataReplication` | not listed | `drs:RetryDataReplication` |
| `ReverseReplication` | not listed | `drs:ReverseReplication` |
| `StartFailbackLaunch` | not listed | `drs:StartFailbackLaunch`, `drs:TagResource` |
| `StartRecovery` | not listed | `drs:StartRecovery`, `drs:TagResource` |
| `StartRecoveryPlanExecution` | not listed | `drs:StartRecoveryPlanExecution`, `drs:TagResource` |
| `StartReplication` | not listed | `drs:StartReplication` |
| `StartSourceNetworkRecovery` | not listed | `drs:StartSourceNetworkRecovery`, `drs:TagResource` |
| `StartSourceNetworkReplication` | not listed | `drs:StartSourceNetworkReplication` |
| `StopFailback` | not listed | `drs:StopFailback` |
| `StopReplication` | not listed | `drs:StopReplication` |
| `StopSourceNetworkReplication` | not listed | `drs:StopSourceNetworkReplication` |
| `TagResource` | not listed | `drs:TagResource` |
| `TerminateRecoveryInstances` | not listed | `drs:TerminateRecoveryInstances` |
| `UntagResource` | not listed | `drs:UntagResource` |
| `UpdateFailbackReplicationConfiguration` | not listed | `drs:UpdateFailbackReplicationConfiguration` |
| `UpdateLaunchConfiguration` | not listed | `drs:UpdateLaunchConfiguration` |
| `UpdateLaunchConfigurationTemplate` | not listed | `drs:UpdateLaunchConfigurationTemplate` |
| `UpdateRecoveryPlan` | not listed | `drs:UpdateRecoveryPlan` |
| `UpdateRecoveryPlanStep` | not listed | `drs:UpdateRecoveryPlanStep` |
| `UpdateReplicationConfiguration` | not listed | `drs:UpdateReplicationConfiguration` |
| `UpdateReplicationConfigurationTemplate` | not listed | `drs:UpdateReplicationConfigurationTemplate` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_drs.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/drs/latest/userguide/supported-iam-actions-tagging.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/drs/latest/userguide/supported-iam-actions-tagging.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 68 entries for this prefix (the rows of "API operations and the actions they authorize"). For 2 further operations of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.

## Related

- [README](README.md)
