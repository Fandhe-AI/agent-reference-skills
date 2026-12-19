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
| `DescribeMaintenanceWindows` | Retrieves the maintenance windows in an Amazon Web Services account. | [operations-2.md](operations-2.md#describemaintenancewindows) |
| `DescribeMaintenanceWindowsForTarget` | Retrieves information about the maintenance window targets or tasks that a managed node is associated with. | [operations-2.md](operations-2.md#describemaintenancewindowsfortarget) |
| `DescribeOpsItems` | Query a set of OpsItems. | [operations-2.md](operations-2.md#describeopsitems) |
| `DescribeParameters` | Lists the parameters in your Amazon Web Services account or the parameters shared with you when you enable the Shared ... | [operations-2.md](operations-2.md#describeparameters) |
| `DescribePatchBaselines` | Lists the patch baselines in your Amazon Web Services account. | [operations-2.md](operations-2.md#describepatchbaselines) |
| `DescribePatchGroupState` | Returns high-level aggregated patch compliance state information for a patch group. | [operations-2.md](operations-2.md#describepatchgroupstate) |
| `DescribePatchGroups` | Lists all patch groups that have been registered with patch baselines. | [operations-2.md](operations-2.md#describepatchgroups) |
| `DescribePatchProperties` | Lists the properties of available patches organized by product, product family, classification, severity, and other ... | [operations-2.md](operations-2.md#describepatchproperties) |
| `DescribeSessions` | Retrieves a list of all active sessions (both connected and disconnected) or terminated sessions from the past 30 days. | [operations-2.md](operations-2.md#describesessions) |
| `DisassociateOpsItemRelatedItem` | Deletes the association between an OpsItem and a related item. | [operations-2.md](operations-2.md#disassociateopsitemrelateditem) |
| `GetAccessToken` | Returns a credentials set to be used with just-in-time node access. | [operations-2.md](operations-2.md#getaccesstoken) |
| `GetAutomationExecution` | Get detailed information about a particular Automation execution. | [operations-2.md](operations-2.md#getautomationexecution) |
| `GetCalendarState` | Gets the state of a Amazon Web Services Systems Manager change calendar at the current time or a specified time. | [operations-2.md](operations-2.md#getcalendarstate) |
| `GetCloudConnector` | Returns detailed information about a cloud connector. | [operations-2.md](operations-2.md#getcloudconnector) |
| `GetCommandInvocation` | Returns detailed information about command execution for an invocation or plugin. | [operations-2.md](operations-2.md#getcommandinvocation) |
| `GetConnectionStatus` | Retrieves the Session Manager connection status for a managed node to determine whether it is running and ready to ... | [operations-2.md](operations-2.md#getconnectionstatus) |
| `GetDefaultPatchBaseline` | Retrieves the default patch baseline. | [operations-2.md](operations-2.md#getdefaultpatchbaseline) |
| `GetDeployablePatchSnapshotForInstance` | Retrieves the current snapshot for the patch baseline the managed node uses. | [operations-2.md](operations-2.md#getdeployablepatchsnapshotforinstance) |
| `GetDocument` | Gets the contents of the specified Amazon Web Services Systems Manager document (SSM document). | [operations-2.md](operations-2.md#getdocument) |
| `GetExecutionPreview` | Initiates the process of retrieving an existing preview that shows the effects that running a specified Automation ... | [operations-2.md](operations-2.md#getexecutionpreview) |
| `GetInventory` | Query inventory information. | [operations-2.md](operations-2.md#getinventory) |
| `GetInventorySchema` | Return a list of inventory type names for the account, or return a list of attribute names for a specific Inventory ... | [operations-2.md](operations-2.md#getinventoryschema) |
| `GetMaintenanceWindow` | Retrieves a maintenance window. | [operations-2.md](operations-2.md#getmaintenancewindow) |
| `GetMaintenanceWindowExecution` | Retrieves details about a specific a maintenance window execution. | [operations-2.md](operations-2.md#getmaintenancewindowexecution) |
| `GetMaintenanceWindowExecutionTask` | Retrieves the details about a specific task run as part of a maintenance window execution. | [operations-2.md](operations-2.md#getmaintenancewindowexecutiontask) |
| `GetMaintenanceWindowExecutionTaskInvocation` | Retrieves information about a specific task running on a specific target. | [operations-2.md](operations-2.md#getmaintenancewindowexecutiontaskinvocation) |
| `GetMaintenanceWindowTask` | Retrieves the details of a maintenance window task. | [operations-2.md](operations-2.md#getmaintenancewindowtask) |
| `GetOpsItem` | Get information about an OpsItem by using the ID. | [operations-2.md](operations-2.md#getopsitem) |
| `GetOpsMetadata` | View operational metadata related to an application in Application Manager. | [operations-2.md](operations-2.md#getopsmetadata) |
| `GetOpsSummary` | View a summary of operations metadata (OpsData) based on specified filters and aggregators. | [operations-2.md](operations-2.md#getopssummary) |
| `GetParameter` | Get information about a single parameter by specifying the parameter name. | [operations-2.md](operations-2.md#getparameter) |
| `GetParameterHistory` | Retrieves the history of all changes to a parameter. | [operations-2.md](operations-2.md#getparameterhistory) |
| `GetParameters` | Get information about one or more parameters by specifying multiple parameter names. | [operations-2.md](operations-2.md#getparameters) |
| `GetParametersByPath` | Retrieve information about one or more parameters under a specified level in a hierarchy. | [operations-2.md](operations-2.md#getparametersbypath) |
| `GetPatchBaseline` | Retrieves information about a patch baseline. | [operations-2.md](operations-2.md#getpatchbaseline) |
| `GetPatchBaselineForPatchGroup` | Retrieves the patch baseline that should be used for the specified patch group. | [operations-2.md](operations-2.md#getpatchbaselineforpatchgroup) |
| `GetResourcePolicies` | Returns an array of the `Policy` object. | [operations-2.md](operations-2.md#getresourcepolicies) |
| `GetServiceSetting` | `ServiceSetting` is an account-level setting for an Amazon Web Services service. | [operations-2.md](operations-2.md#getservicesetting) |
| `LabelParameterVersion` | A parameter label is a user-defined alias to help you manage different versions of a parameter. | [operations-2.md](operations-2.md#labelparameterversion) |
| `ListAssociationVersions` | Retrieves all versions of an association for a specific association ID. | [operations-2.md](operations-2.md#listassociationversions) |
| `ListAssociations` | Returns all State Manager associations in the current Amazon Web Services account and Amazon Web Services Region. | [operations-2.md](operations-2.md#listassociations) |
| `ListCloudConnectors` | Returns a list of cloud connectors in the current Amazon Web Services account and Amazon Web Services Region. | [operations-2.md](operations-2.md#listcloudconnectors) |
| `ListCommandInvocations` | An invocation is copy of a command sent to a specific managed node. | [operations-2.md](operations-2.md#listcommandinvocations) |
| `ListCommands` | Lists the commands requested by users of the Amazon Web Services account. | [operations-2.md](operations-2.md#listcommands) |
| `ListComplianceItems` | For a specified resource ID, this API operation returns a list of compliance statuses for different resource types. | [operations-2.md](operations-2.md#listcomplianceitems) |
| `ListComplianceSummaries` | Returns a summary count of compliant and non-compliant resources for a compliance type. | [operations-2.md](operations-2.md#listcompliancesummaries) |
| `ListDocumentMetadataHistory` | Information about approval reviews for a version of a change template in Change Manager. | [operations-2.md](operations-2.md#listdocumentmetadatahistory) |
| `ListDocumentVersions` | List all versions for a document. | [operations-2.md](operations-2.md#listdocumentversions) |
| `ListDocuments` | Returns all Systems Manager (SSM) documents in the current Amazon Web Services account and Amazon Web Services Region. | [operations-2.md](operations-2.md#listdocuments) |
| `ListInventoryEntries` | A list of inventory items returned by the request. | [operations-2.md](operations-2.md#listinventoryentries) |
| `ListNodes` | Takes in filters and returns a list of managed nodes matching the filter criteria. | [operations-2.md](operations-2.md#listnodes) |
| `ListNodesSummary` | Generates a summary of managed instance/node metadata based on the filters and aggregators you specify. | [operations-3.md](operations-3.md#listnodessummary) |
| `ListOpsItemEvents` | Returns a list of all OpsItem events in the current Amazon Web Services Region and Amazon Web Services account. | [operations-3.md](operations-3.md#listopsitemevents) |
| `ListOpsItemRelatedItems` | Lists all related-item resources associated with a Systems Manager OpsCenter OpsItem. | [operations-3.md](operations-3.md#listopsitemrelateditems) |
| `ListOpsMetadata` | Amazon Web Services Systems Manager calls this API operation when displaying all Application Manager OpsMetadata ... | [operations-3.md](operations-3.md#listopsmetadata) |
| `ListResourceComplianceSummaries` | Returns a resource-level summary count. | [operations-3.md](operations-3.md#listresourcecompliancesummaries) |
| `ListResourceDataSync` | Lists your resource data sync configurations. | [operations-3.md](operations-3.md#listresourcedatasync) |
| `ListTagsForResource` | Returns a list of the tags assigned to the specified resource. | [operations-3.md](operations-3.md#listtagsforresource) |
| `ModifyDocumentPermission` | Shares a Amazon Web Services Systems Manager document (SSM document)publicly or privately. | [operations-3.md](operations-3.md#modifydocumentpermission) |
| `PutComplianceItems` | Registers a compliance type and other compliance details on a designated resource. | [operations-3.md](operations-3.md#putcomplianceitems) |
| `PutInventory` | Bulk update custom inventory items on one or more managed nodes. | [operations-3.md](operations-3.md#putinventory) |
| `PutParameter` | Create or update a parameter in Parameter Store. | [operations-3.md](operations-3.md#putparameter) |
| `PutResourcePolicy` | Creates or updates a Systems Manager resource policy. | [operations-3.md](operations-3.md#putresourcepolicy) |
| `RegisterDefaultHostManagementConfiguration` | Enables Default Host Management Configuration (DHMC) for the current Amazon Web Services account and Amazon Web ... | [operations-3.md](operations-3.md#registerdefaulthostmanagementconfiguration) |
| `RegisterDefaultPatchBaseline` | Defines the default patch baseline for the relevant operating system. | [operations-3.md](operations-3.md#registerdefaultpatchbaseline) |
| `RegisterPatchBaselineForPatchGroup` | Registers a patch baseline for a patch group. | [operations-3.md](operations-3.md#registerpatchbaselineforpatchgroup) |
| `RegisterTargetWithMaintenanceWindow` | Registers a target with a maintenance window. | [operations-3.md](operations-3.md#registertargetwithmaintenancewindow) |
| `RegisterTaskWithMaintenanceWindow` | Adds a new task to a maintenance window. | [operations-3.md](operations-3.md#registertaskwithmaintenancewindow) |
| `RemoveTagsFromResource` | Removes tag keys from the specified resource. | [operations-3.md](operations-3.md#removetagsfromresource) |
| `ResetServiceSetting` | `ServiceSetting` is an account-level setting for an Amazon Web Services service. | [operations-3.md](operations-3.md#resetservicesetting) |
| `ResumeSession` | Reconnects a session to a managed node after it has been disconnected. | [operations-3.md](operations-3.md#resumesession) |
| `SendAutomationSignal` | Sends a signal to an Automation execution to change the current behavior or status of the execution. | [operations-3.md](operations-3.md#sendautomationsignal) |
| `SendCommand` | Runs commands on one or more managed nodes. | [operations-3.md](operations-3.md#sendcommand) |
| `StartAccessRequest` | Starts the workflow for just-in-time node access sessions. | [operations-3.md](operations-3.md#startaccessrequest) |
| `StartAssociationsOnce` | Runs an association immediately and only one time. | [operations-3.md](operations-3.md#startassociationsonce) |
| `StartAutomationExecution` | Initiates execution of an Automation runbook. | [operations-3.md](operations-3.md#startautomationexecution) |
| `StartChangeRequestExecution` | Creates a change request for Change Manager. | [operations-3.md](operations-3.md#startchangerequestexecution) |
| `StartExecutionPreview` | Initiates the process of creating a preview showing the effects that running a specified Automation runbook would have ... | [operations-3.md](operations-3.md#startexecutionpreview) |
| `StartSession` | Initiates a connection to a target (for example, a managed node) for a Session Manager session. | [operations-3.md](operations-3.md#startsession) |
| `StopAutomationExecution` | Stop an Automation that is currently running. | [operations-3.md](operations-3.md#stopautomationexecution) |
| `TerminateSession` | Permanently ends a session and closes the data connection between the Session Manager client and SSM Agent on the ... | [operations-3.md](operations-3.md#terminatesession) |
| `UnlabelParameterVersion` | Remove a label or labels from a parameter. | [operations-3.md](operations-3.md#unlabelparameterversion) |
| `UpdateAssociation` | Updates an association. | [operations-3.md](operations-3.md#updateassociation) |
| `UpdateAssociationStatus` | Updates the status of the Amazon Web Services Systems Manager document (SSM document) associated with the specified ... | [operations-3.md](operations-3.md#updateassociationstatus) |
| `UpdateCloudConnector` | Updates an existing cloud connector with new configuration details. | [operations-3.md](operations-3.md#updatecloudconnector) |
| `UpdateDocument` | Updates one or more values for an SSM document. | [operations-3.md](operations-3.md#updatedocument) |
| `UpdateDocumentDefaultVersion` | Set the default version of a document. | [operations-3.md](operations-3.md#updatedocumentdefaultversion) |
| `UpdateDocumentMetadata` | Updates information related to approval reviews for a specific version of a change template in Change Manager. | [operations-3.md](operations-3.md#updatedocumentmetadata) |
| `UpdateMaintenanceWindow` | Updates an existing maintenance window. | [operations-3.md](operations-3.md#updatemaintenancewindow) |
| `UpdateMaintenanceWindowTarget` | Modifies the target of an existing maintenance window. | [operations-3.md](operations-3.md#updatemaintenancewindowtarget) |
| `UpdateMaintenanceWindowTask` | Modifies a task assigned to a maintenance window. | [operations-3.md](operations-3.md#updatemaintenancewindowtask) |
| `UpdateManagedInstanceRole` | Changes the Identity and Access Management (IAM) role that is assigned to the on-premises server, edge device, or ... | [operations-3.md](operations-3.md#updatemanagedinstancerole) |
| `UpdateOpsItem` | Edit or change an OpsItem. | [operations-3.md](operations-3.md#updateopsitem) |
| `UpdateOpsMetadata` | Amazon Web Services Systems Manager calls this API operation when you edit OpsMetadata in Application Manager. | [operations-3.md](operations-3.md#updateopsmetadata) |
| `UpdatePatchBaseline` | Modifies an existing patch baseline. | [operations-3.md](operations-3.md#updatepatchbaseline) |
| `UpdateResourceDataSync` | Update a resource data sync. | [operations-3.md](operations-3.md#updateresourcedatasync) |
| `UpdateServiceSetting` | `ServiceSetting` is an account-level setting for an Amazon Web Services service. | [operations-3.md](operations-3.md#updateservicesetting) |
| `ValidateCloudConnector` | Validates the configuration and connectivity of a cloud connector. | [operations-3.md](operations-3.md#validatecloudconnector) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `ssm`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `ssm`. | [shapes-2.md](shapes-2.md) |
| Data types (shapes-3) | Structures, unions, enums and errors referenced by the operations of `ssm`. | [shapes-3.md](shapes-3.md) |
| Data types (shapes-4) | Structures, unions, enums and errors referenced by the operations of `ssm`. | [shapes-4.md](shapes-4.md) |
