---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ssm.html
---

# AWS Systems Manager IAM actions, resources and condition keys (`ssm`)

## Signature / Usage

Use `ssm:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `ssm` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/systems-manager/latest/userguide/security_iam_id-based-policy-examples.html (lines 15-28 of its Markdown twin https://docs.aws.amazon.com/systems-manager/latest/userguide/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 2 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
  "Version":"2012-10-17",
  "Statement" : [
    {
      "Effect" : "Allow",
      "Action" : [
        "ssm:DeleteDocument"
      ],
      "Resource" : [
        "arn:aws:ssm:us-east-1:111122223333:document/MyDocument-*"
      ]
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `ssm:AddTagsToResource` | Grants permission to add or overwrite one or more tags for a specified AWS resource | Tagging, Write | association, automation-execution, cloud-connector, document, instance, maintenancewindow, managed-instance, opsitem, opsmetadata, parameter, patchbaseline, task | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ssm:resourceTag/tag-key`, `ssm:DocumentCategories`, `ssm:DocumentType`, `ssm:resourceTag/${TagKey}` |
| `ssm:AssociateOpsItemRelatedItem` | Grants permission to associate RelatedItem to an OpsItem | Write | opsitem\* | `aws:ResourceTag/${TagKey}` |
| `ssm:CancelCommand` | Grants permission to cancel a specified Run Command command | Write | not listed | not listed |
| `ssm:CancelMaintenanceWindowExecution` | Grants permission to cancel an in-progress maintenance window execution | Write | maintenancewindow\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:CreateActivation` | Grants permission to create an activation that is used to register on-premises servers and virtual machines (VMs) with Systems Manager | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `ssm:CreateAssociation` | Grants permission to associate a specified Systems Manager document with specified instances or other targets | Write | association\*, document\*, instance, managed-instance | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ssm:DocumentCategories`, `ssm:DocumentType`, `ssm:resourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:CreateAssociationBatch` | Grants permission to combine entries for multiple CreateAssociation operations in a single command | Write | document\*, instance, managed-instance | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ssm:DocumentCategories`, `ssm:DocumentType`, `ssm:resourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:CreateCloudConnector` | Grants permission to create a cloud connector for managing instances in other cloud environments | Write | cloud-connector\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `ssm:CreateDocument` | Grants permission to create a Systems Manager SSM document | Write | document\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ssm:DocumentCategories`, `ssm:DocumentType`, `ssm:resourceTag/${TagKey}` |
| `ssm:CreateMaintenanceWindow` | Grants permission to create a maintenance window | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `ssm:CreateOpsItem` | Grants permission to create an OpsItem in OpsCenter | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `ssm:CreateOpsMetadata` | Grants permission to create an OpsMetadata object for an AWS resource | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `ssm:CreatePatchBaseline` | Grants permission to create a patch baseline | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `ssm:CreateResourceDataSync` | Grants permission to create a resource data sync configuration, which regularly collects inventory data from managed instances and updates the data in an Amazon S3 bucket | Write | resourcedatasync\* | `ssm:SyncType` |
| `ssm:DeleteActivation` | Grants permission to delete a specified activation for managed instances | Write | not listed | not listed |
| `ssm:DeleteAssociation` | Grants permission to disassociate a specified SSM document from a specified instance | Write | association\* | `aws:ResourceTag/${TagKey}` |
| `ssm:DeleteCloudConnector` | Grants permission to delete a specified cloud connector | Write | cloud-connector\* | `aws:ResourceTag/${TagKey}` |
| `ssm:DeleteDocument` | Grants permission to delete a specified SSM document and its instance associations | Write | document\* | `aws:ResourceTag/${TagKey}`, `ssm:DocumentCategories`, `ssm:DocumentType`, `ssm:resourceTag/${TagKey}` |
| `ssm:DeleteInventory` | Grants permission to delete a specified custom inventory type, or the data associated with a custom inventory type | Write | not listed | not listed |
| `ssm:DeleteMaintenanceWindow` | Grants permission to delete a specified maintenance window | Write | maintenancewindow\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:DeleteOpsItem` | Grants permission to delete an OpsItem | Write | opsitem\* | `aws:ResourceTag/${TagKey}` |
| `ssm:DeleteOpsMetadata` | Grants permission to delete an OpsMetadata object | Write | opsmetadata\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/${TagKey}` |
| `ssm:DeleteParameter` | Grants permission to delete a specified SSM parameter | Write | parameter\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:DeleteParameters` | Grants permission to delete multiple specified SSM parameters | Write | parameter\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:DeletePatchBaseline` | Grants permission to delete a specified patch baseline | Write | patchbaseline\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:DeleteResourceDataSync` | Grants permission to delete a specified resource data sync | Write | resourcedatasync\* | `ssm:SyncType` |
| `ssm:DeleteResourcePolicy` | Grants permission to delete a Systems Manager resource policy | Permissions management, Write | document, opsitemgroup, parameter | `aws:ResourceTag/${TagKey}`, `ssm:DocumentCategories`, `ssm:DocumentType`, `ssm:resourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:DeregisterDefaultHostManagementConfiguration` | Grants permission to disable Default Host Management Configuration (DHMC) for an AWS account and Region | Write | not listed | not listed |
| `ssm:DeregisterManagedInstance` | Grants permission to deregister a specified on-premises server or virtual machine (VM) from Systems Manager | Write | managed-instance\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:DeregisterPatchBaselineForPatchGroup` | Grants permission to deregister a specified patch baseline from being the default patch baseline for a specified patch group | Write | patchbaseline\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:DeregisterTargetFromMaintenanceWindow` | Grants permission to deregister a specified target from a maintenance window | Write | maintenancewindow\*, windowtarget\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:DeregisterTaskFromMaintenanceWindow` | Grants permission to deregister a specified task from a maintenance window | Write | maintenancewindow\*, windowtask\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:DescribeActivations` | Grants permission to view details about a specified managed instance activation, such as when it was created and the number of instances registered using the activation | Read | not listed | not listed |
| `ssm:DescribeAssociation` | Grants permission to view details about the specified association for a specified instance or target | Read | association\* | `aws:ResourceTag/${TagKey}` |
| `ssm:DescribeAssociationExecutionTargets` | Grants permission to view information about a specified association execution | Read | association\* | `aws:ResourceTag/${TagKey}` |
| `ssm:DescribeAssociationExecutions` | Grants permission to view all executions for a specified association | Read | association\* | `aws:ResourceTag/${TagKey}` |
| `ssm:DescribeAutomationExecutions` | Grants permission to view details about all active and terminated Automation executions | Read | not listed | not listed |
| `ssm:DescribeAutomationStepExecutions` | Grants permission to view information about all active and terminated step executions in an Automation workflow | Read | automation-execution\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:DescribeAvailablePatches` | Grants permission to view all patches eligible to include in a patch baseline | Read | not listed | not listed |
| `ssm:DescribeDocument` | Grants permission to view details about a specified SSM document | Read | document\* | `aws:ResourceTag/${TagKey}`, `ssm:DocumentCategories`, `ssm:DocumentType`, `ssm:resourceTag/${TagKey}` |
| `ssm:DescribeDocumentParameters` | Grants permission to display information about SSM document parameters in the Systems Manager console (internal Systems Manager action) | Read | document\* | `aws:ResourceTag/${TagKey}`, `ssm:DocumentCategories`, `ssm:DocumentType`, `ssm:resourceTag/${TagKey}` |
| `ssm:DescribeDocumentPermission` | Grants permission to view the permissions for a specified SSM document | Read | document\* | `aws:ResourceTag/${TagKey}`, `ssm:DocumentCategories`, `ssm:DocumentType`, `ssm:resourceTag/${TagKey}` |
| `ssm:DescribeEffectiveInstanceAssociations` | Grants permission to view all current associations for a specified instance | Read | instance\*, managed-instance\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:DescribeEffectivePatchesForPatchBaseline` | Grants permission to view details about the patches currently associated with the specified patch baseline (Windows only) | Read | patchbaseline\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:DescribeInstanceAssociationsStatus` | Grants permission to view the status of the associations for a specified instance | Read | instance\*, managed-instance\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:DescribeInstanceInformation` | Grants permission to view details about a specified instance | Read | not listed | not listed |
| `ssm:DescribeInstancePatchStates` | Grants permission to view status details about patches on a specified instance | Read | instance\*, managed-instance\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:DescribeInstancePatchStatesForPatchGroup` | Grants permission to describe the high-level patch state for the instances in the specified patch group | Read | not listed | not listed |
| `ssm:DescribeInstancePatches` | Grants permission to view general details about the patches on a specified instance | Read | instance\*, managed-instance\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:DescribeInstanceProperties` | Grants permission to user's Amazon EC2 console to render managed instances' nodes | Read | not listed | not listed |
| `ssm:DescribeInventoryDeletions` | Grants permission to view details about a specified inventory deletion | Read | not listed | not listed |
| `ssm:DescribeMaintenanceWindowExecutionTaskInvocations` | Grants permission to view details of a specified task execution for a maintenance window | List | not listed | not listed |
| `ssm:DescribeMaintenanceWindowExecutionTasks` | Grants permission to view details about the tasks that ran during a specified maintenance window execution | List | not listed | not listed |
| `ssm:DescribeMaintenanceWindowExecutions` | Grants permission to view the executions of a specified maintenance window | List | maintenancewindow\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:DescribeMaintenanceWindowSchedule` | Grants permission to view details about upcoming executions of a specified maintenance window | List | not listed | not listed |
| `ssm:DescribeMaintenanceWindowTargets` | Grants permission to view a list of the targets associated with a specified maintenance window | List | maintenancewindow\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:DescribeMaintenanceWindowTasks` | Grants permission to view a list of the tasks associated with a specified maintenance window | List | maintenancewindow\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:DescribeMaintenanceWindows` | Grants permission to view information about all or specified maintenance windows | List | not listed | not listed |
| `ssm:DescribeMaintenanceWindowsForTarget` | Grants permission to view information about the maintenance window targets and tasks associated with a specified instance | List | not listed | not listed |
| `ssm:DescribeOpsItems` | Grants permission to view details about specified OpsItems | Read | not listed | not listed |
| `ssm:DescribeParameters` | Grants permission to view details about a specified SSM parameter | List | not listed | not listed |
| `ssm:DescribePatchBaselines` | Grants permission to view information about patch baselines that meet the specified criteria | List | not listed | not listed |
| `ssm:DescribePatchGroupState` | Grants permission to view aggregated status details for patches for a specified patch group | List | not listed | not listed |
| `ssm:DescribePatchGroups` | Grants permission to view information about the patch baseline for a specified patch group | List | not listed | not listed |
| `ssm:DescribePatchProperties` | Grants permission to view details of available patches for a specified operating system and patch property | List | not listed | not listed |
| `ssm:DescribeSessions` | Grants permission to view a list of recent Session Manager sessions that meet the specified search criteria | List | not listed | not listed |
| `ssm:DisassociateOpsItemRelatedItem` | Grants permission to disassociate RelatedItem from an OpsItem | Write | opsitem\* | `aws:ResourceTag/${TagKey}` |
| `ssm:ExecuteAPI` | Grants permission to a Systems Manager delegated administrator to view related resource details about OpsItems across multiple AWS accounts in the AWS Management Console | Read | not listed | not listed |
| `ssm:GetAccessToken` | Grants permission to return a credentials set to be used with just-in-time node access | Read | opsitem\* | `aws:ResourceTag/${TagKey}` |
| `ssm:GetAutomationExecution` | Grants permission to view details of a specified Automation execution | Read | automation-execution\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:GetCalendarState` | Grants permission to view the calendar state for a change calendar or a list of change calendars | Read | document\* | `aws:ResourceTag/${TagKey}`, `ssm:DocumentCategories`, `ssm:DocumentType`, `ssm:resourceTag/${TagKey}` |
| `ssm:GetCloudConnector` | Grants permission to view details about a specified cloud connector | Read | cloud-connector\* | `aws:ResourceTag/${TagKey}` |
| `ssm:GetCommandInvocation` | Grants permission to view details about the command execution of a specified invocation or plugin | Read | not listed | not listed |
| `ssm:GetConnectionStatus` | Grants permission to view the Session Manager connection status for a specified managed instance | Read | instance, managed-instance, task | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:GetDefaultPatchBaseline` | Grants permission to view the current default patch baseline for a specified operating system type | Read | patchbaseline\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:GetDeployablePatchSnapshotForInstance` | Grants permission to retrieve the current patch baseline snapshot for a specified instance | Read | not listed | not listed |
| `ssm:GetDocument` | Grants permission to view the contents of a specified SSM document | Read | document\* | `aws:ResourceTag/${TagKey}`, `ssm:DocumentCategories`, `ssm:DocumentType`, `ssm:resourceTag/${TagKey}` |
| `ssm:GetExecutionPreview` | Grants permission to retrieve an existing preview that shows the effects that running a specified Automation runbook would have on the targeted resources | Read | not listed | not listed |
| `ssm:GetInventory` | Grants permission to view instance inventory details per the specified criteria | Read | not listed | not listed |
| `ssm:GetInventorySchema` | Grants permission to view a list of inventory types or attribute names for a specified inventory item type | Read | not listed | not listed |
| `ssm:GetMaintenanceWindow` | Grants permission to view details about a specified maintenance window | Read | maintenancewindow\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:GetMaintenanceWindowExecution` | Grants permission to view details about a specified maintenance window execution | Read | not listed | not listed |
| `ssm:GetMaintenanceWindowExecutionTask` | Grants permission to view details about a specified maintenance window execution task | Read | not listed | not listed |
| `ssm:GetMaintenanceWindowExecutionTaskInvocation` | Grants permission to view details about a specific maintenance window task running on a specific target | Read | not listed | not listed |
| `ssm:GetMaintenanceWindowTask` | Grants permission to view details about tasks registered with a specified maintenance window | Read | maintenancewindow\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:GetOpsItem` | Grants permission to view information about a specified OpsItem | Read | opsitem\* | `aws:ResourceTag/${TagKey}` |
| `ssm:GetOpsMetadata` | Grants permission to retrieve an OpsMetadata object | Read | opsmetadata\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/${TagKey}` |
| `ssm:GetOpsSummary` | Grants permission to view summary information about OpsItems based on specified filters and aggregators | Read | resourcedatasync\* | not listed |
| `ssm:GetParameter` | Grants permission to view information about a specified parameter | Read | parameter\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:GetParameterHistory` | Grants permission to view details and changes for a specified parameter | Read | parameter\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:GetParameters` | Grants permission to view information about multiple specified parameters | Read | parameter\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:GetParametersByPath` | Grants permission to view information about parameters in a specified hierarchy | Read | parameter\* | `aws:ResourceTag/${TagKey}`, `ssm:Recursive`, `ssm:resourceTag/tag-key` |
| `ssm:GetPatchBaseline` | Grants permission to view information about a specified patch baseline | Read | patchbaseline\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:GetPatchBaselineForPatchGroup` | Grants permission to view the ID of the current patch baseline for a specified patch group | Read | not listed | not listed |
| `ssm:GetResourcePolicies` | Grants permission to retrieve lists of Systems Manager resource policies | List | document, opsitemgroup, parameter | `aws:ResourceTag/${TagKey}`, `ssm:DocumentCategories`, `ssm:DocumentType`, `ssm:resourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:GetServiceSetting` | Grants permission to view the account-level setting for an AWS service | Read | servicesetting\* | not listed |
| `ssm:LabelParameterVersion` | Grants permission to apply an identifying label to a specified version of a parameter | Write | parameter\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:ListAssociationVersions` | Grants permission to list versions of the specified association | List | association\* | `aws:ResourceTag/${TagKey}` |
| `ssm:ListAssociations` | Grants permission to list the associations for a specified SSM document or managed instance | List | not listed | not listed |
| `ssm:ListCloudConnectors` | Grants permission to list cloud connectors in your account | List | not listed | not listed |
| `ssm:ListCommandInvocations` | Grants permission to list information about command invocations sent to a specified instance | List | not listed | not listed |
| `ssm:ListCommands` | Grants permission to list the commands sent to a specified instance | List | not listed | not listed |
| `ssm:ListComplianceItems` | Grants permission to list compliance status for specified resource types on a specified resource | List | not listed | not listed |
| `ssm:ListComplianceSummaries` | Grants permission to list a summary count of compliant and noncompliant resources for a specified compliance type | List | not listed | not listed |
| `ssm:ListDocumentMetadataHistory` | Grants permission to view metadata history about a specified SSM document | List | document\* | `aws:ResourceTag/${TagKey}`, `ssm:DocumentCategories`, `ssm:DocumentType`, `ssm:resourceTag/${TagKey}` |
| `ssm:ListDocumentVersions` | Grants permission to list all versions of a specified document | List | document\* | `aws:ResourceTag/${TagKey}`, `ssm:DocumentCategories`, `ssm:DocumentType`, `ssm:resourceTag/${TagKey}` |
| `ssm:ListDocuments` | Grants permission to view information about a specified SSM document | List | not listed | not listed |
| `ssm:ListInstanceAssociations` | Grants permission to SSM Agent to check for new State Manager associations (internal Systems Manager call) | List | instance, managed-instance | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:ListInventoryEntries` | Grants permission to view a list of specified inventory types for a specified instance | List | not listed | not listed |
| `ssm:ListNodes` | Grants permission to view details about managed nodes based on specified filters | List | resourcedatasync\* | not listed |
| `ssm:ListNodesSummary` | Grants permission to view summary information about managed nodes based on specified filters and aggregators | List | resourcedatasync\* | not listed |
| `ssm:ListOpsItemEvents` | Grants permission to view details about OpsItemEvents | List | not listed | not listed |
| `ssm:ListOpsItemRelatedItems` | Grants permission to view details about OpsItem RelatedItems | List | not listed | not listed |
| `ssm:ListOpsMetadata` | Grants permission to view a list of OpsMetadata objects | List | not listed | not listed |
| `ssm:ListResourceComplianceSummaries` | Grants permission to list resource-level summary count | List | not listed | not listed |
| `ssm:ListResourceDataSync` | Grants permission to list information about resource data sync configurations in an account | List | not listed | `ssm:SyncType` |
| `ssm:ListTagsForResource` | Grants permission to view a list of resource tags for a specified resource | List | association, automation-execution, cloud-connector, document, maintenancewindow, managed-instance, opsitem, opsmetadata, parameter, patchbaseline | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key`, `ssm:DocumentCategories`, `ssm:DocumentType`, `ssm:resourceTag/${TagKey}` |
| `ssm:ModifyDocumentPermission` | Grants permission to share a custom SSM document publicly or privately with specified AWS accounts | Permissions management, Write | document\* | `aws:ResourceTag/${TagKey}`, `ssm:DocumentCategories`, `ssm:DocumentType`, `ssm:resourceTag/${TagKey}` |
| `ssm:PutComplianceItems` | Grants permission to register a compliance type and other compliance details on a specified resource | Write | instance, managed-instance | `aws:ResourceTag/${TagKey}`, `ec2:SourceInstanceARN`, `ssm:resourceTag/${TagKey}`, `ssm:SourceInstanceARN`, `ssm:resourceTag/tag-key` |
| `ssm:PutInventory` | Grants permission to add or update inventory items on multiple specified managed instances | Write | not listed | `ssm:InventoryTypeName` |
| `ssm:PutParameter` | Grants permission to create an SSM parameter | Write | parameter\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ssm:Overwrite`, `ssm:Policies`, `ssm:resourceTag/tag-key` |
| `ssm:PutResourcePolicy` | Grants permission to create or update a Systems Manager resource policy | Permissions management, Write | document, opsitemgroup, parameter | `aws:ResourceTag/${TagKey}`, `ssm:DocumentCategories`, `ssm:DocumentType`, `ssm:resourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:RegisterDefaultHostManagementConfiguration` | Grants permission to enable Default Host Management Configuration (DHMC) for an AWS account and Region | Write | not listed | not listed |
| `ssm:RegisterDefaultPatchBaseline` | Grants permission to specify the default patch baseline for an operating system type | Write | patchbaseline\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:RegisterManagedInstance` | Grants permission to register a Systems Manager Agent | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `ssm:NodeAccountId`, `ssm:NodeOrgId` |
| `ssm:RegisterPatchBaselineForPatchGroup` | Grants permission to specify the default patch baseline for a specified patch group | Write | patchbaseline\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:RegisterTargetWithMaintenanceWindow` | Grants permission to register a target with a specified maintenance window | Write | maintenancewindow\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:RegisterTaskWithMaintenanceWindow` | Grants permission to register a task with a specified maintenance window | Write | maintenancewindow\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:RemoveTagsFromResource` | Grants permission to remove a specified tag key from a specified resource | Tagging, Write | association, automation-execution, cloud-connector, document, instance, maintenancewindow, managed-instance, opsitem, opsmetadata, parameter, patchbaseline, task | `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ssm:resourceTag/tag-key`, `ssm:DocumentCategories`, `ssm:DocumentType`, `ssm:resourceTag/${TagKey}` |
| `ssm:ResetServiceSetting` | Grants permission to reset the service setting for an AWS account to the default value | Write | servicesetting\* | not listed |
| `ssm:ResumeSession` | Grants permission to reconnect a Session Manager session to a managed instance | Write | session\* | `ssm:resourceTag/aws:ssmmessages:session-id`, `ssm:resourceTag/aws:ssmmessages:target-id` |
| `ssm:SendAutomationSignal` | Grants permission to send a signal to change the current behavior or status of a specified Automation execution | Write | automation-execution\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:SendCommand` | Grants permission to run commands on one or more specified managed instances | Write | bucket, document\*, instance, managed-instance | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/${TagKey}`, `ssm:DocumentCategories`, `ssm:DocumentType`, `ssm:resourceTag/tag-key` |
| `ssm:StartAccessRequest` | Grants permission to start the workflow for just-in-time node access sessions | Write | instance, managed-instance | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ssm:resourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:StartAssociationsOnce` | Grants permission to run a specified association manually | Write | association\* | `aws:ResourceTag/${TagKey}` |
| `ssm:StartAutomationExecution` | Grants permission to initiate the execution of an Automation document | Write | automation-definition, automation-execution\*, document\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ssm:DocumentType`, `ssm:DocumentVersion`, `ssm:resourceTag/tag-key`, `ssm:DocumentCategories`, `ssm:resourceTag/${TagKey}` |
| `ssm:StartChangeRequestExecution` | Grants permission to initiate the execution of an Automation Change Template document | Write | automation-definition, automation-execution\*, document\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `ssm:AutoApprove`, `ssm:DocumentType`, `ssm:DocumentVersion`, `ssm:resourceTag/tag-key`, `ssm:DocumentCategories`, `ssm:resourceTag/${TagKey}` |
| `ssm:StartExecutionPreview` | Grants permission to create a preview showing the effects that running a specified Automation runbook would have on the targeted resources | Read | not listed | not listed |
| `ssm:StartSession` | Grants permission to initiate a connection to a specified target for a Session Manager session | Write | document, instance, managed-instance, task | `aws:ResourceTag/${TagKey}`, `ssm:AccessRequestId`, `ssm:DocumentCategories`, `ssm:DocumentType`, `ssm:resourceTag/${TagKey}`, `ssm:SessionDocumentAccessCheck`, `ssm:resourceTag/tag-key` |
| `ssm:StopAutomationExecution` | Grants permission to stop a specified Automation execution that is already in progress | Write | automation-execution\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:TerminateSession` | Grants permission to permanently end a Session Manager connection to an instance | Write | session\* | `ssm:resourceTag/aws:ssmmessages:session-id`, `ssm:resourceTag/aws:ssmmessages:target-id` |
| `ssm:UnlabelParameterVersion` | Grants permission to remove an identifying label from a specified version of a parameter | Write | parameter\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:UpdateAssociation` | Grants permission to update an association and immediately run the association on the specified targets | Write | association\*, document, instance, managed-instance | `aws:ResourceTag/${TagKey}`, `ssm:DocumentCategories`, `ssm:DocumentType`, `ssm:resourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:UpdateAssociationStatus` | Grants permission to update the status of the SSM document associated with a specified instance | Write | document\*, instance, managed-instance | `aws:ResourceTag/${TagKey}`, `ec2:SourceInstanceARN`, `ssm:DocumentCategories`, `ssm:DocumentType`, `ssm:resourceTag/${TagKey}`, `ssm:SourceInstanceARN`, `ssm:resourceTag/tag-key` |
| `ssm:UpdateCloudConnector` | Grants permission to update a specified cloud connector | Write | cloud-connector\* | `aws:ResourceTag/${TagKey}` |
| `ssm:UpdateDocument` | Grants permission to update one or more values for an SSM document | Write | document\* | `aws:ResourceTag/${TagKey}`, `ssm:DocumentCategories`, `ssm:DocumentType`, `ssm:resourceTag/${TagKey}` |
| `ssm:UpdateDocumentDefaultVersion` | Grants permission to change the default version of an SSM document | Write | document\* | `aws:ResourceTag/${TagKey}`, `ssm:DocumentCategories`, `ssm:DocumentType`, `ssm:resourceTag/${TagKey}` |
| `ssm:UpdateDocumentMetadata` | Grants permission to update the metadata of an SSM document | Write | document\* | `aws:ResourceTag/${TagKey}`, `ssm:DocumentCategories`, `ssm:DocumentType`, `ssm:resourceTag/${TagKey}` |
| `ssm:UpdateInstanceInformation` | Grants permission to SSM Agent to send a heartbeat signal to the Systems Manager service in the cloud | Write | instance, managed-instance | `aws:ResourceTag/${TagKey}`, `ec2:SourceInstanceARN`, `ssm:resourceTag/${TagKey}`, `ssm:SourceInstanceARN`, `ssm:resourceTag/tag-key` |
| `ssm:UpdateMaintenanceWindow` | Grants permission to update a specified maintenance window | Write | maintenancewindow\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:UpdateMaintenanceWindowTarget` | Grants permission to update a specified maintenance window target | Write | maintenancewindow\*, windowtarget\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:UpdateMaintenanceWindowTask` | Grants permission to update a specified maintenance window task | Write | maintenancewindow\*, windowtask\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:UpdateManagedInstanceRole` | Grants permission to assign or change the IAM role assigned to a specified managed instance | Write | iam-role\*, managed-instance\* | `ssm:resourceTag/tag-key`, `aws:ResourceTag/${TagKey}` |
| `ssm:UpdateOpsItem` | Grants permission to edit or change an OpsItem | Write | opsitem\* | `aws:ResourceTag/${TagKey}` |
| `ssm:UpdateOpsMetadata` | Grants permission to update an OpsMetadata object | Write | opsmetadata\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/${TagKey}` |
| `ssm:UpdatePatchBaseline` | Grants permission to update a specified patch baseline | Write | patchbaseline\* | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:UpdateResourceDataSync` | Grants permission to update a resource data sync | Write | resourcedatasync\* | `ssm:SyncType` |
| `ssm:UpdateServiceSetting` | Grants permission to update the service setting for an AWS account | Write | servicesetting\* | not listed |
| `ssm:ValidateCloudConnector` | Grants permission to verify that a specified cloud connector is functioning properly and to retrieve any validation findings or issues detected | Read | cloud-connector\* | `aws:ResourceTag/${TagKey}` |
| `ssm:GetCalendar` | Grants permission to view details of a specific calendar | Read | document\* | `aws:ResourceTag/${TagKey}`, `ssm:DocumentCategories`, `ssm:DocumentType`, `ssm:resourceTag/${TagKey}` |
| `ssm:GetManifest` | Grants permission to Systems Manager and SSM Agent to determine package installation requirements for an instance (internal Systems Manager call) | Read | not listed | not listed |
| `ssm:PutCalendar` | Grants permission to create/edit a specific calendar | Write | document\* | `aws:ResourceTag/${TagKey}`, `ssm:DocumentCategories`, `ssm:DocumentType`, `ssm:resourceTag/${TagKey}` |
| `ssm:PutConfigurePackageResult` | Grants permission to SSM Agent to generate a report of the results of specific agent requests (internal Systems Manager call) | Read | not listed | not listed |
| `ssm:RequestManagedInstanceRoleToken` | Grants permission to SSM Agent to retrieve temporary credentials to access the managed node (internal Systems Manager call) | Write | instance, managed-instance | `aws:ResourceTag/${TagKey}`, `ssm:NodeAccountId`, `ssm:NodeOrgId`, `ssm:resourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:UpdateInstanceAssociationStatus` | Grants permission to SSM Agent to update the status of the association that it is currently running (internal Systems Manager call) | Write | association\*, instance, managed-instance | `aws:ResourceTag/${TagKey}`, `ec2:SourceInstanceARN`, `ssm:SourceInstanceARN`, `ssm:resourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `ssm:UpdateManagedInstancePublicKey` | Grants permission to SSM Agent to update the public key of the managed node after rotating the key pair (internal Systems Manager call) | Write | instance, managed-instance | `aws:ResourceTag/${TagKey}`, `ssm:NodeAccountId`, `ssm:NodeOrgId`, `ssm:resourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `association` | `arn:${Partition}:ssm:${Region}:${Account}:association/${AssociationId}` | `aws:ResourceTag/${TagKey}` |
| `automation-definition` | `arn:${Partition}:ssm:${Region}:${Account}:automation-definition/${AutomationDefinitionName}:${VersionId}` | `ssm:DocumentType` |
| `automation-execution` | `arn:${Partition}:ssm:${Region}:${Account}:automation-execution/${AutomationExecutionId}` | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `bucket` | `arn:${Partition}:s3:::${BucketName}` | not listed |
| `cloud-connector` | `arn:${Partition}:ssm:${Region}:${Account}:cloud-connector/${CloudConnectorId}` | `aws:ResourceTag/${TagKey}` |
| `document` | `arn:${Partition}:ssm:${Region}:${Account}:document/${DocumentName}` | `aws:ResourceTag/${TagKey}`, `ssm:DocumentCategories`, `ssm:DocumentType`, `ssm:resourceTag/${TagKey}` |
| `iam-role` | `arn:${Partition}:iam::${Account}:role/${RoleName}` | not listed |
| `instance` | `arn:${Partition}:ec2:${Region}:${Account}:instance/${InstanceId}` | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/${TagKey}` |
| `maintenancewindow` | `arn:${Partition}:ssm:${Region}:${Account}:maintenancewindow/${ResourceId}` | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `managed-instance` | `arn:${Partition}:ssm:${Region}:${Account}:managed-instance/${InstanceId}` | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `managed-instance-inventory` | `arn:${Partition}:ssm:${Region}:${Account}:managed-instance-inventory/${InstanceId}` | not listed |
| `opsitem` | `arn:${Partition}:ssm:${Region}:${Account}:opsitem/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `opsitemgroup` | `arn:${Partition}:ssm:${Region}:${Account}:opsitemgroup/default` | not listed |
| `opsmetadata` | `arn:${Partition}:ssm:${Region}:${Account}:opsmetadata/${ResourceId}` | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/${TagKey}` |
| `parameter` | `arn:${Partition}:ssm:${Region}:${Account}:parameter/${ParameterNameWithoutLeadingSlash}` | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `patchbaseline` | `arn:${Partition}:ssm:${Region}:${Account}:patchbaseline/${PatchBaselineIdResourceId}` | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `resourcedatasync` | `arn:${Partition}:ssm:${Region}:${Account}:resource-data-sync/${SyncName}` | not listed |
| `servicesetting` | `arn:${Partition}:ssm:${Region}:${Account}:servicesetting/${ResourceId}` | not listed |
| `session` | `arn:${Partition}:ssm:${Region}:${Account}:session/${SessionId}` | `ssm:resourceTag/aws:ssmmessages:session-id`, `ssm:resourceTag/aws:ssmmessages:target-id` |
| `task` | `arn:${Partition}:ecs:${Region}:${Account}:task/${TaskId}` | `aws:ResourceTag/${TagKey}` |
| `windowtarget` | `arn:${Partition}:ssm:${Region}:${Account}:windowtarget/${WindowTargetId}` | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |
| `windowtask` | `arn:${Partition}:ssm:${Region}:${Account}:windowtask/${WindowTaskId}` | `aws:ResourceTag/${TagKey}`, `ssm:resourceTag/tag-key` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by 'Create' requests based on the allowed set of values for a specified tags | String |
| `aws:ResourceTag/${TagKey}` | Filters access by based on a tag key-value pair assigned to the AWS resource | String |
| `aws:TagKeys` | Filters access by 'Create' requests based on whether mandatory tags are included in the request | ArrayOfString |
| `ec2:SourceInstanceARN` | Filters access by the ARN of the instance from which the request originated | ARN |
| `ssm:AccessRequestId` | Filters access by verifying that a user has access to the access request ID specified in the request | String |
| `ssm:AutoApprove` | Filters access by verifying that a user has permission to start Change Manager workflows without a review step (with the exception of change freeze events) | Bool |
| `ssm:DocumentCategories` | Filters access by verifying that a user has permission to access a document belonging to a specific category enum | ArrayOfString |
| `ssm:DocumentType` | Filters access by verifying that a user has permission to access a document belonging to a specific document type. Only available in "aws", "aws-cn", and "aws-us-gov" partitions | String |
| `ssm:DocumentVersion` | Filters access by verifying that a user has permission to access a specific version of a document | ArrayOfString |
| `ssm:InventoryTypeName` | Filters access by verifying that a user also has access to the InventoryType specified in the request | ArrayOfString |
| `ssm:NodeAccountId` | Filters access by the AWS account ID associated with the managed node making the request. Available only in VPC endpoint policies and service control policies (SCPs) | String |
| `ssm:NodeOrgId` | Filters access by the AWS Organizations ID associated with the managed node making the request. Available only in VPC endpoint policies and service control policies (SCPs) | String |
| `ssm:Overwrite` | Filters access by controling whether Systems Manager parameters can be overwritten | String |
| `ssm:Policies` | Filters access by controlling whether an IAM Entity (user or role) can create or update a parameter that includes a parameter policy | String |
| `ssm:Recursive` | Filters access by Systems Manager parameters created in a hierarchical structure | String |
| `ssm:SessionDocumentAccessCheck` | Filters access by verifying that a user has permission to access either the default Session Manager configuration document or the custom configuration document specified in a request | Bool |
| `ssm:SourceInstanceARN` | Filters access by verifying the Amazon Resource Name (ARN) of the AWS Systems Manager's managed instance from which the request is made. This key is not present when the request comes from the managed instance authenticated with an IAM role associated with EC2 instance profile | ARN |
| `ssm:SyncType` | Filters access by verifying that a user also has access to the ResourceDataSync SyncType specified in the request | String |
| `ssm:resourceTag/${TagKey}` | Filters access by a tag key-value pair assigned to the Systems Manager resource | String |
| `ssm:resourceTag/aws:ssmmessages:session-id` | Filters access by based on a tag key-value pair assigned to the Systems Manager session resource | String |
| `ssm:resourceTag/aws:ssmmessages:target-id` | Filters access by based on a tag key-value pair assigned to the Systems Manager session resource | String |
| `ssm:resourceTag/tag-key` | Filters access by based on a tag key-value pair assigned to the Systems Manager resource | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AddTagsToResource` | not listed | `ssm:AddTagsToResource` |
| `AssociateOpsItemRelatedItem` | not listed | `ssm:AssociateOpsItemRelatedItem` |
| `CancelCommand` | not listed | `ssm:CancelCommand` |
| `CancelMaintenanceWindowExecution` | not listed | `ssm:CancelMaintenanceWindowExecution` |
| `CreateActivation` | not listed | `ssm:AddTagsToResource`, `ssm:CreateActivation`, `iam:PassRole` |
| `CreateAssociation` | not listed | `ssm:AddTagsToResource`, `ssm:CreateAssociation`, `iam:PassRole` |
| `CreateAssociationBatch` | not listed | `ssm:CreateAssociation`, `ssm:CreateAssociationBatch`, `iam:PassRole` |
| `CreateCloudConnector` | not listed | `ssm:AddTagsToResource`, `ssm:CreateCloudConnector`, `iam:PassRole` |
| `CreateDocument` | not listed | `ssm:AddTagsToResource`, `ssm:CreateDocument`, `ssm:GetDocument`, `iam:PassRole` |
| `CreateMaintenanceWindow` | not listed | `ssm:AddTagsToResource`, `ssm:CreateMaintenanceWindow` |
| `CreateOpsItem` | not listed | `ssm:AddTagsToResource`, `ssm:CreateOpsItem` |
| `CreateOpsMetadata` | not listed | `ssm:AddTagsToResource`, `ssm:CreateOpsMetadata` |
| `CreatePatchBaseline` | not listed | `ssm:AddTagsToResource`, `ssm:CreatePatchBaseline` |
| `CreateResourceDataSync` | not listed | `ssm:CreateResourceDataSync` |
| `DeleteActivation` | not listed | `ssm:DeleteActivation` |
| `DeleteAssociation` | not listed | `ssm:DeleteAssociation` |
| `DeleteCloudConnector` | not listed | `ssm:DeleteCloudConnector` |
| `DeleteDocument` | not listed | `ssm:DeleteDocument` |
| `DeleteInventory` | not listed | `ssm:DeleteInventory` |
| `DeleteMaintenanceWindow` | not listed | `ssm:DeleteMaintenanceWindow` |
| `DeleteOpsItem` | not listed | `ssm:DeleteOpsItem` |
| `DeleteOpsMetadata` | not listed | `ssm:DeleteOpsMetadata` |
| `DeleteParameter` | not listed | `ssm:DeleteParameter` |
| `DeleteParameters` | not listed | `ssm:DeleteParameters` |
| `DeletePatchBaseline` | not listed | `ssm:DeletePatchBaseline` |
| `DeleteResourceDataSync` | not listed | `ssm:DeleteResourceDataSync` |
| `DeleteResourcePolicy` | not listed | `ssm:DeleteResourcePolicy` |
| `DeregisterDefaultHostManagementConfiguration` | not listed | `ssm:DeregisterDefaultHostManagementConfiguration` |
| `DeregisterManagedInstance` | not listed | `ssm:DeregisterManagedInstance` |
| `DeregisterPatchBaselineForPatchGroup` | not listed | `ssm:DeregisterPatchBaselineForPatchGroup` |
| `DeregisterTargetFromMaintenanceWindow` | not listed | `ssm:DeregisterTargetFromMaintenanceWindow` |
| `DeregisterTaskFromMaintenanceWindow` | not listed | `ssm:DeregisterTaskFromMaintenanceWindow` |
| `DescribeActivations` | not listed | `ssm:DescribeActivations` |
| `DescribeAssociation` | not listed | `ssm:DescribeAssociation` |
| `DescribeAssociationExecutionTargets` | not listed | `ssm:DescribeAssociationExecutionTargets` |
| `DescribeAssociationExecutions` | not listed | `ssm:DescribeAssociationExecutions` |
| `DescribeAutomationExecutions` | not listed | `ssm:DescribeAutomationExecutions` |
| `DescribeAutomationStepExecutions` | not listed | `ssm:DescribeAutomationStepExecutions`, `iam:PassRole` |
| `DescribeAvailablePatches` | not listed | `ssm:DescribeAvailablePatches` |
| `DescribeDocument` | not listed | `ssm:DescribeDocument` |
| `DescribeDocumentPermission` | not listed | `ssm:DescribeDocumentPermission` |
| `DescribeEffectiveInstanceAssociations` | not listed | `ssm:DescribeEffectiveInstanceAssociations` |
| `DescribeEffectivePatchesForPatchBaseline` | not listed | `ssm:DescribeEffectivePatchesForPatchBaseline` |
| `DescribeInstanceAssociationsStatus` | not listed | `ssm:DescribeInstanceAssociationsStatus` |
| `DescribeInstanceInformation` | not listed | `ssm:DescribeInstanceInformation` |
| `DescribeInstancePatchStates` | not listed | `ssm:DescribeInstancePatchStates` |
| `DescribeInstancePatchStatesForPatchGroup` | not listed | `ssm:DescribeInstancePatchStatesForPatchGroup` |
| `DescribeInstancePatches` | not listed | `ssm:DescribeInstancePatches` |
| `DescribeInstanceProperties` | not listed | `ssm:DescribeInstanceProperties` |
| `DescribeInventoryDeletions` | not listed | `ssm:DescribeInventoryDeletions` |
| `DescribeMaintenanceWindowExecutionTaskInvocations` | not listed | `ssm:DescribeMaintenanceWindowExecutionTaskInvocations` |
| `DescribeMaintenanceWindowExecutionTasks` | not listed | `ssm:DescribeMaintenanceWindowExecutionTasks` |
| `DescribeMaintenanceWindowExecutions` | not listed | `ssm:DescribeMaintenanceWindowExecutions` |
| `DescribeMaintenanceWindowSchedule` | not listed | `ssm:DescribeMaintenanceWindowSchedule` |
| `DescribeMaintenanceWindowTargets` | not listed | `ssm:DescribeMaintenanceWindowTargets` |
| `DescribeMaintenanceWindowTasks` | not listed | `ssm:DescribeMaintenanceWindowTasks` |
| `DescribeMaintenanceWindows` | not listed | `ssm:DescribeMaintenanceWindows` |
| `DescribeMaintenanceWindowsForTarget` | not listed | `ssm:DescribeMaintenanceWindowsForTarget` |
| `DescribeOpsItems` | not listed | `ssm:DescribeOpsItems` |
| `DescribeParameters` | not listed | `ssm:DescribeParameters` |
| `DescribePatchBaselines` | not listed | `ssm:DescribePatchBaselines` |
| `DescribePatchGroupState` | not listed | `ssm:DescribePatchGroupState` |
| `DescribePatchGroups` | not listed | `ssm:DescribePatchGroups` |
| `DescribePatchProperties` | not listed | `ssm:DescribePatchProperties` |
| `DescribeSessions` | not listed | `ssm:DescribeSessions` |
| `DisassociateOpsItemRelatedItem` | not listed | `ssm:DisassociateOpsItemRelatedItem` |
| `GetAccessToken` | not listed | `ssm:GetAccessToken` |
| `GetAutomationExecution` | not listed | `ssm:GetAutomationExecution`, `iam:PassRole` |
| `GetCalendarState` | not listed | `ssm:GetCalendarState` |
| `GetCloudConnector` | not listed | `ssm:GetCloudConnector` |
| `GetCommandInvocation` | not listed | `ssm:GetCommandInvocation` |
| `GetConnectionStatus` | not listed | `ssm:GetConnectionStatus` |
| `GetDefaultPatchBaseline` | not listed | `ssm:GetDefaultPatchBaseline` |
| `GetDeployablePatchSnapshotForInstance` | not listed | `ssm:GetDeployablePatchSnapshotForInstance` |
| `GetDocument` | not listed | `ssm:GetDocument` |
| `GetExecutionPreview` | not listed | `ssm:GetExecutionPreview` |
| `GetInventory` | not listed | `ssm:GetInventory` |
| `GetInventorySchema` | not listed | `ssm:GetInventorySchema` |
| `GetMaintenanceWindow` | not listed | `ssm:GetMaintenanceWindow` |
| `GetMaintenanceWindowExecution` | not listed | `ssm:GetMaintenanceWindowExecution` |
| `GetMaintenanceWindowExecutionTask` | not listed | `ssm:GetMaintenanceWindowExecutionTask` |
| `GetMaintenanceWindowExecutionTaskInvocation` | not listed | `ssm:GetMaintenanceWindowExecutionTaskInvocation` |
| `GetMaintenanceWindowTask` | not listed | `ssm:GetMaintenanceWindowTask` |
| `GetOpsItem` | not listed | `ssm:GetOpsItem` |
| `GetOpsMetadata` | not listed | `ssm:GetOpsMetadata` |
| `GetOpsSummary` | not listed | `ssm:GetOpsSummary` |
| `GetParameter` | not listed | `ssm:GetParameter` |
| `GetParameterHistory` | not listed | `ssm:GetParameterHistory` |
| `GetParameters` | not listed | `ssm:GetParameters` |
| `GetParametersByPath` | not listed | `ssm:GetParametersByPath` |
| `GetPatchBaseline` | not listed | `ssm:GetPatchBaseline` |
| `GetPatchBaselineForPatchGroup` | not listed | `ssm:GetPatchBaselineForPatchGroup` |
| `GetResourcePolicies` | not listed | `ssm:GetResourcePolicies` |
| `GetServiceSetting` | not listed | `ssm:GetServiceSetting` |
| `LabelParameterVersion` | not listed | `ssm:LabelParameterVersion` |
| `ListAssociationVersions` | not listed | `ssm:ListAssociationVersions` |
| `ListAssociations` | not listed | `ssm:ListAssociations` |
| `ListCloudConnectors` | not listed | `ssm:ListCloudConnectors` |
| `ListCommandInvocations` | not listed | `ssm:ListCommandInvocations` |
| `ListCommands` | not listed | `ssm:ListCommands` |
| `ListComplianceItems` | not listed | `ssm:ListComplianceItems` |
| `ListComplianceSummaries` | not listed | `ssm:ListComplianceSummaries` |
| `ListDocumentMetadataHistory` | not listed | `ssm:ListDocumentMetadataHistory` |
| `ListDocumentVersions` | not listed | `ssm:ListDocumentVersions` |
| `ListDocuments` | not listed | `ssm:ListDocuments` |
| `ListInventoryEntries` | not listed | `ssm:ListInventoryEntries` |
| `ListNodes` | not listed | `ssm:ListNodes` |
| `ListNodesSummary` | not listed | `ssm:ListNodesSummary` |
| `ListOpsItemEvents` | not listed | `ssm:ListOpsItemEvents` |
| `ListOpsItemRelatedItems` | not listed | `ssm:ListOpsItemRelatedItems` |
| `ListOpsMetadata` | not listed | `ssm:ListOpsMetadata` |
| `ListResourceComplianceSummaries` | not listed | `ssm:ListResourceComplianceSummaries` |
| `ListResourceDataSync` | not listed | `ssm:ListResourceDataSync` |
| `ListTagsForResource` | not listed | `ssm:ListTagsForResource` |
| `ModifyDocumentPermission` | not listed | `ssm:ModifyDocumentPermission` |
| `PutComplianceItems` | not listed | `ssm:PutComplianceItems` |
| `PutInventory` | not listed | `ssm:PutInventory` |
| `PutParameter` | not listed | `ssm:AddTagsToResource`, `ssm:PutParameter` |
| `PutResourcePolicy` | not listed | `ssm:PutResourcePolicy` |
| `RegisterDefaultHostManagementConfiguration` | not listed | `ssm:RegisterDefaultHostManagementConfiguration`, `iam:PassRole` |
| `RegisterDefaultPatchBaseline` | not listed | `ssm:RegisterDefaultPatchBaseline` |
| `RegisterPatchBaselineForPatchGroup` | not listed | `ssm:RegisterPatchBaselineForPatchGroup` |
| `RegisterTargetWithMaintenanceWindow` | not listed | `ssm:RegisterTargetWithMaintenanceWindow` |
| `RegisterTaskWithMaintenanceWindow` | not listed | `ssm:RegisterTaskWithMaintenanceWindow`, `iam:PassRole` |
| `RemoveTagsFromResource` | not listed | `ssm:RemoveTagsFromResource` |
| `ResetServiceSetting` | not listed | `ssm:ResetServiceSetting` |
| `ResumeSession` | not listed | `ssm:ResumeSession` |
| `SendAutomationSignal` | not listed | `ssm:SendAutomationSignal` |
| `SendCommand` | not listed | `ssm:SendCommand`, `iam:PassRole` |
| `StartAccessRequest` | not listed | `ssm:AddTagsToResource`, `ssm:StartAccessRequest` |
| `StartAssociationsOnce` | not listed | `ssm:StartAssociationsOnce` |
| `StartAutomationExecution` | not listed | `ssm:AddTagsToResource`, `ssm:StartAutomationExecution`, `iam:PassRole` |
| `StartChangeRequestExecution` | not listed | `ssm:StartChangeRequestExecution`, `iam:PassRole` |
| `StartExecutionPreview` | not listed | `ssm:AddTagsToResource`, `ssm:StartExecutionPreview` |
| `StartSession` | not listed | `ssm:StartSession` |
| `StopAutomationExecution` | not listed | `ssm:StopAutomationExecution` |
| `TerminateSession` | not listed | `ssm:TerminateSession` |
| `UnlabelParameterVersion` | not listed | `ssm:UnlabelParameterVersion` |
| `UpdateAssociation` | not listed | `ssm:UpdateAssociation`, `iam:PassRole` |
| `UpdateAssociationStatus` | not listed | `ssm:UpdateAssociationStatus` |
| `UpdateCloudConnector` | not listed | `ssm:UpdateCloudConnector` |
| `UpdateDocument` | not listed | `ssm:GetDocument`, `ssm:UpdateDocument`, `iam:PassRole` |
| `UpdateDocumentDefaultVersion` | not listed | `ssm:UpdateDocumentDefaultVersion` |
| `UpdateDocumentMetadata` | not listed | `ssm:UpdateDocumentMetadata` |
| `UpdateMaintenanceWindow` | not listed | `ssm:UpdateMaintenanceWindow` |
| `UpdateMaintenanceWindowTarget` | not listed | `ssm:UpdateMaintenanceWindowTarget` |
| `UpdateMaintenanceWindowTask` | not listed | `ssm:UpdateMaintenanceWindowTask`, `iam:PassRole` |
| `UpdateManagedInstanceRole` | not listed | `ssm:UpdateManagedInstanceRole`, `iam:PassRole` |
| `UpdateOpsItem` | not listed | `ssm:UpdateOpsItem` |
| `UpdateOpsMetadata` | not listed | `ssm:UpdateOpsMetadata` |
| `UpdatePatchBaseline` | not listed | `ssm:UpdatePatchBaseline` |
| `UpdateResourceDataSync` | not listed | `ssm:UpdateResourceDataSync` |
| `UpdateServiceSetting` | not listed | `ssm:UpdateServiceSetting`, `iam:PassRole` |
| `ValidateCloudConnector` | not listed | `ssm:ValidateCloudConnector` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ssm.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/systems-manager/latest/userguide/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/systems-manager/latest/userguide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 15-28 the Markdown twin wraps 2 placeholder values of the policy example in double curly braces (for example `{{us-east-1}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
