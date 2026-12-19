# Amazon Simple Systems Manager (SSM) API (ssm)

| Name | Description | Path |
|---|---|---|
| `AddTagsToResource` | Adds or overwrites one or more tags for the specified resource. | [operations-1.md](operations-1.md#addtagstoresource) |
| `AssociateOpsItemRelatedItem` | Associates a related item to a Systems Manager OpsCenter OpsItem. | [operations-1.md](operations-1.md#associateopsitemrelateditem) |
| `CancelCommand` | Attempts to cancel the command specified by the Command ID. | [operations-1.md](operations-1.md#cancelcommand) |
| `CancelMaintenanceWindowExecution` | Stops a maintenance window execution that is already in progress and cancels any tasks in the window that haven't ... | [operations-1.md](operations-1.md#cancelmaintenancewindowexecution) |
| `CreateActivation` | Generates an activation code and activation ID you can use to register your on-premises servers, edge devices, or ... | [operations-1.md](operations-1.md#createactivation) |
| `CreateAssociation` | A State Manager association defines the state that you want to maintain on your managed nodes. | [operations-1.md](operations-1.md#createassociation) |
| `CreateAssociationBatch` | Associates the specified Amazon Web Services Systems Manager document (SSM document) with the specified managed nodes ... | [operations-1.md](operations-1.md#createassociationbatch) |
| `CreateCloudConnector` | Creates a cloud connector that establishes a connection between Systems Manager and a third-party cloud environment. | [operations-1.md](operations-1.md#createcloudconnector) |
| `CreateDocument` | Creates a Amazon Web Services Systems Manager (SSM document). | [operations-1.md](operations-1.md#createdocument) |
| `CreateMaintenanceWindow` | Creates a new maintenance window. | [operations-1.md](operations-1.md#createmaintenancewindow) |
| `CreateOpsItem` | Creates a new OpsItem. | [operations-1.md](operations-1.md#createopsitem) |
| `CreateOpsMetadata` | If you create a new application in Application Manager, Amazon Web Services Systems Manager calls this API operation to ... | [operations-1.md](operations-1.md#createopsmetadata) |
| `CreatePatchBaseline` | Creates a patch baseline. | [operations-1.md](operations-1.md#createpatchbaseline) |
| `CreateResourceDataSync` | A resource data sync helps you view data from multiple sources in a single location. | [operations-1.md](operations-1.md#createresourcedatasync) |
| `DeleteActivation` | Deletes an activation. | [operations-1.md](operations-1.md#deleteactivation) |
| `DeleteAssociation` | Disassociates the specified Amazon Web Services Systems Manager document (SSM document) from the specified managed node. | [operations-1.md](operations-1.md#deleteassociation) |
| `DeleteCloudConnector` | Deletes a cloud connector. | [operations-1.md](operations-1.md#deletecloudconnector) |
| `DeleteDocument` | Deletes the Amazon Web Services Systems Manager document (SSM document) and all managed node associations to the ... | [operations-1.md](operations-1.md#deletedocument) |
| `DeleteInventory` | Delete a custom inventory type or the data associated with a custom Inventory type. | [operations-1.md](operations-1.md#deleteinventory) |
| `DeleteMaintenanceWindow` | Deletes a maintenance window. | [operations-1.md](operations-1.md#deletemaintenancewindow) |
| `DeleteOpsItem` | Delete an OpsItem. | [operations-1.md](operations-1.md#deleteopsitem) |
| `DeleteOpsMetadata` | Delete OpsMetadata related to an application. | [operations-1.md](operations-1.md#deleteopsmetadata) |
| `DeleteParameter` | Delete a parameter from the system. | [operations-1.md](operations-1.md#deleteparameter) |
| `DeleteParameters` | Delete a list of parameters. | [operations-1.md](operations-1.md#deleteparameters) |
| `DeletePatchBaseline` | Deletes a patch baseline. | [operations-1.md](operations-1.md#deletepatchbaseline) |
| `DeleteResourceDataSync` | Deletes a resource data sync configuration. | [operations-1.md](operations-1.md#deleteresourcedatasync) |
| `DeleteResourcePolicy` | Deletes a Systems Manager resource policy. | [operations-1.md](operations-1.md#deleteresourcepolicy) |
| `DeregisterDefaultHostManagementConfiguration` | Removes the Default Host Management Configuration (DHMC) for an Amazon Web Services account and Amazon Web Services ... | [operations-1.md](operations-1.md#deregisterdefaulthostmanagementconfiguration) |
| `DeregisterManagedInstance` | Removes the server or virtual machine from the list of registered servers. | [operations-1.md](operations-1.md#deregistermanagedinstance) |
| `DeregisterPatchBaselineForPatchGroup` | Removes a patch group from a patch baseline. | [operations-1.md](operations-1.md#deregisterpatchbaselineforpatchgroup) |
| `DeregisterTargetFromMaintenanceWindow` | Removes a target from a maintenance window. | [operations-1.md](operations-1.md#deregistertargetfrommaintenancewindow) |
| `DeregisterTaskFromMaintenanceWindow` | Removes a task from a maintenance window. | [operations-1.md](operations-1.md#deregistertaskfrommaintenancewindow) |
| `DescribeActivations` | Describes details about the activation, such as the date and time the activation was created, its expiration date, the ... | [operations-1.md](operations-1.md#describeactivations) |
| `DescribeAssociation` | Describes the association for the specified target or managed node. | [operations-1.md](operations-1.md#describeassociation) |
| `DescribeAssociationExecutionTargets` | Views information about a specific execution of a specific association. | [operations-1.md](operations-1.md#describeassociationexecutiontargets) |
| `DescribeAssociationExecutions` | Views all executions for a specific association ID. | [operations-1.md](operations-1.md#describeassociationexecutions) |
| `DescribeAutomationExecutions` | Provides details about all active and terminated Automation executions. | [operations-1.md](operations-1.md#describeautomationexecutions) |
| `DescribeAutomationStepExecutions` | Information about all active and terminated step executions in an Automation workflow. | [operations-1.md](operations-1.md#describeautomationstepexecutions) |
| `DescribeAvailablePatches` | Lists all patches eligible to be included in a patch baseline. | [operations-1.md](operations-1.md#describeavailablepatches) |
| `DescribeDocument` | Describes the specified Amazon Web Services Systems Manager document (SSM document). | [operations-1.md](operations-1.md#describedocument) |
| `DescribeDocumentPermission` | Describes the permissions for a Amazon Web Services Systems Manager document (SSM document). | [operations-1.md](operations-1.md#describedocumentpermission) |
| `DescribeEffectiveInstanceAssociations` | All associations for the managed nodes. | [operations-1.md](operations-1.md#describeeffectiveinstanceassociations) |
| `DescribeEffectivePatchesForPatchBaseline` | Retrieves the current effective patches (the patch and the approval state) for the specified patch baseline. | [operations-1.md](operations-1.md#describeeffectivepatchesforpatchbaseline) |
| `DescribeInstanceAssociationsStatus` | The status of the associations for the managed nodes. | [operations-1.md](operations-1.md#describeinstanceassociationsstatus) |
| `DescribeInstanceInformation` | Provides information about one or more of your managed nodes, including the operating system platform, SSM Agent ... | [operations-1.md](operations-1.md#describeinstanceinformation) |
| `DescribeInstancePatchStates` | Retrieves the high-level patch state of one or more managed nodes. | [operations-1.md](operations-1.md#describeinstancepatchstates) |
| `DescribeInstancePatchStatesForPatchGroup` | Retrieves the high-level patch state for the managed nodes in the specified patch group. | [operations-1.md](operations-1.md#describeinstancepatchstatesforpatchgroup) |
| `DescribeInstancePatches` | Retrieves information about the patches on the specified managed node and their state relative to the patch baseline ... | [operations-1.md](operations-1.md#describeinstancepatches) |
| `DescribeInstanceProperties` | An API operation used by the Systems Manager console to display information about Systems Manager managed nodes. | [operations-1.md](operations-1.md#describeinstanceproperties) |
| `DescribeInventoryDeletions` | Describes a specific delete inventory operation. | [operations-1.md](operations-1.md#describeinventorydeletions) |
| `DescribeMaintenanceWindowExecutionTaskInvocations` | Retrieves the individual task executions (one per target) for a particular task run as part of a maintenance window ... | [operations-1.md](operations-1.md#describemaintenancewindowexecutiontaskinvocations) |
| `DescribeMaintenanceWindowExecutionTasks` | For a given maintenance window execution, lists the tasks that were run. | [operations-1.md](operations-1.md#describemaintenancewindowexecutiontasks) |
| `DescribeMaintenanceWindowExecutions` | Lists the executions of a maintenance window. | [operations-1.md](operations-1.md#describemaintenancewindowexecutions) |
| `DescribeMaintenanceWindowSchedule` | Retrieves information about upcoming executions of a maintenance window. | [operations-1.md](operations-1.md#describemaintenancewindowschedule) |
| `DescribeMaintenanceWindowTargets` | Lists the targets registered with the maintenance window. | [operations-1.md](operations-1.md#describemaintenancewindowtargets) |
| `DescribeMaintenanceWindowTasks` | Lists the tasks in a maintenance window. | [operations-1.md](operations-1.md#describemaintenancewindowtasks) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `ssm`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `ssm`. | [shapes-2.md](shapes-2.md) |
| Data types (shapes-3) | Structures, unions, enums and errors referenced by the operations of `ssm`. | [shapes-3.md](shapes-3.md) |
| Data types (shapes-4) | Structures, unions, enums and errors referenced by the operations of `ssm`. | [shapes-4.md](shapes-4.md) |
