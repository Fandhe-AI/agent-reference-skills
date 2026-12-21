---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm/service/2014-11-06/ssm-2014-11-06.json
---

# Amazon Simple Systems Manager (SSM) data types (ssm) (part 3/4)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `ssm`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm/service/2014-11-06/ssm-2014-11-06.json#L28735-L28745 (shape `ResourceDataSyncS3Format`, lines 28735-28745 of the model file, verbatim):

```json
    "com.amazonaws.ssm#ResourceDataSyncS3Format": {
      "type": "enum",
      "members": {
        "JSON_SERDE": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "JsonSerDe"
          }
        }
      }
    },
```

## Options / Props

### AssociationExecutionTarget

- Kind: structure
- Includes information about the specified association execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationId` | string | no | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The association ID. |
| `AssociationVersion` | string | no | pattern `^(([$]LATEST)\|([1-9][0-9]*))$` | The association version. |
| `ExecutionId` | string | no | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The execution ID. |
| `ResourceId` | string | no | length 1..100 | The resource ID, for example, the managed node ID where the association ran. |
| `ResourceType` | string | no | length 1..50 | The resource type, for example, EC2. |
| `Status` | string | no |  | The association execution status. |
| `DetailedStatus` | string | no |  | Detailed information about the execution status. |
| `LastExecutionDate` | timestamp | no |  | The date of the last execution. |
| `OutputSource` | [OutputSource](shapes-3.md#outputsource) | no |  | The location where the association details are saved. |

### BaselineOverride

- Kind: structure
- Defines the basic information about a patch baseline override.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OperatingSystem` | [OperatingSystem](shapes-2.md#operatingsystem) | no |  | The operating system rule used by the patch baseline override. |
| `GlobalFilters` | [PatchFilterGroup](shapes-3.md#patchfiltergroup) | no |  |  |
| `ApprovalRules` | [PatchRuleGroup](shapes-3.md#patchrulegroup) | no |  |  |
| `ApprovedPatches` | list<string> | no | length 0..50 | A list of explicitly approved patches for the baseline.<br>For information about accepted formats for lists of approved patches and rejected patches, see [Package name formats for approved and rejected patch lists](https://docs.aws.amazon.com/systems-manager/latest/userguide/patch-manager-approved-rejected-package-name-formats.html) in the Amazon Web Services Systems Manager User Guide. |
| `ApprovedPatchesComplianceLevel` | [PatchComplianceLevel](shapes-3.md#patchcompliancelevel) | no |  | Defines the compliance level for approved patches. When an approved patch is reported as missing, this value describes the severity of the compliance violation. |
| `RejectedPatches` | list<string> | no | length 0..50 | A list of explicitly rejected patches for the baseline.<br>For information about accepted formats for lists of approved patches and rejected patches, see [Package name formats for approved and rejected patch lists](https://docs.aws.amazon.com/systems-manager/latest/userguide/patch-manager-approved-rejected-package-name-formats.html) in the Amazon Web Services Systems Manager User Guide. |
| `RejectedPatchesAction` | [PatchAction](shapes-3.md#patchaction) | no |  | The action for Patch Manager to take on patches included in the `RejectedPackages` list. A patch can be allowed only if it is a dependency of another package, or blocked entirely along with packages that include it as a dependency. |
| `ApprovedPatchesEnableNonSecurity` | boolean | no | model default `false` | Indicates whether the list of approved patches includes non-security updates that should be applied to the managed nodes. The default value is `false`. Applies to Linux managed nodes only. |
| `Sources` | list<[PatchSource](shapes-3.md#patchsource)> | no | length 0..20 | Information about the patches to use to update the managed nodes, including target operating systems and source repositories. Applies to Linux managed nodes only. |
| `AvailableSecurityUpdatesComplianceStatus` | [PatchComplianceStatus](shapes-3.md#patchcompliancestatus) | no |  | Indicates whether managed nodes for which there are available security-related patches that have not been approved by the baseline are being defined as `COMPLIANT` or `NON_COMPLIANT`. This option is specified when the `CreatePatchBaseline` or `UpdatePatchBaseline` commands are run.<br>Applies to Windows Server managed nodes only. |

### CloudConnectorSummary

- Kind: structure
- Summary information about a cloud connector.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudConnectorId` | string | no | length 36..36; pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the cloud connector. |
| `DisplayName` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}\p{P}\p{M}]*)$` | The friendly name of the cloud connector. |
| `Description` | string | no | length 0..1024; pattern `^([\p{L}\p{Z}\p{N}\p{P}\p{M}]*)$` | The description of the cloud connector. |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:aws[a-z0-9-]*:iam::\d{12}:role\/[\w-\/.@+=,]{1,1017}$` | The ARN of the IAM role used by the cloud connector. |
| `CreatedAt` | timestamp | no |  | The date and time the cloud connector was created. |
| `UpdatedAt` | timestamp | no |  | The date and time the cloud connector was last updated. |
| `Provider` | [Provider](shapes-3.md#provider) | no |  | The third-party cloud provider that the cloud connector connects to. Valid values: `Azure` \| `GCP`. |
| `ConfigConnectorArn` | string | no | length 1..512; pattern `^arn:aws(-cn\|-us-gov)?:config:([^:]+):\d{12}:connector/.+$` | The ARN of the Amazon Web Services Config connector associated with this cloud connector. This value is returned only if the cloud connector was created with an Amazon Web Services Config connector. |

### ComplianceSummaryItem

- Kind: structure
- A summary of compliance information by compliance type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComplianceType` | string | no | length 1..100; pattern `^([A-Za-z0-9_\-]\w+\|Custom:[a-zA-Z0-9_\-]\w+)$` | The type of compliance item. For example, the compliance type can be Association, Patch, or Custom:string. |
| `CompliantSummary` | [CompliantSummary](shapes-3.md#compliantsummary) | no |  | A list of COMPLIANT items for the specified compliance type. |
| `NonCompliantSummary` | [NonCompliantSummary](shapes-3.md#noncompliantsummary) | no |  | A list of NON_COMPLIANT items for the specified compliance type. |

### CompliantSummary

- Kind: structure
- A summary of resources that are compliant. The summary is organized according to the resource count for each compliance type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CompliantCount` | integer | no | model default `0` | The total number of resources that are compliant. |
| `SeveritySummary` | [SeveritySummary](shapes-3.md#severitysummary) | no |  | A summary of the compliance severity by compliance type. |

### DocumentMetadataResponseInfo

- Kind: structure
- Details about the response to a document review request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReviewerResponse` | list<[DocumentReviewerResponseSource](shapes-3.md#documentreviewerresponsesource)> | no |  | Details about a reviewer's response to a document review request. |

### DocumentReviewerResponseSource

- Kind: structure
- Information about a reviewer's response to a document review request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreateTime` | timestamp | no |  | The date and time that a reviewer entered a response to a document review request. |
| `UpdatedTime` | timestamp | no |  | The date and time that a reviewer last updated a response to a document review request. |
| `ReviewStatus` | [ReviewStatus](shapes-3.md#reviewstatus) | no |  | The current review status of a new custom SSM document created by a member of your organization, or of the latest version of an existing SSM document.<br>Only one version of a document can be in the APPROVED state at a time. When a new version is approved, the status of the previous version changes to REJECTED.<br>Only one version of a document can be in review, or PENDING, at a time. |
| `Comment` | list<[DocumentReviewCommentSource](shapes-1.md#documentreviewcommentsource)> | no | length 0..1 | The comment entered by a reviewer as part of their document review response. |
| `Reviewer` | string | no | length 0..50; pattern `^[a-zA-Z0-9_\-.]{1,128}$` | The user in your organization assigned to review a document request. |

### DocumentVersionInfo

- Kind: structure
- Version information about the document.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The document name. |
| `DisplayName` | string | no | length 0..1024; pattern `^[\w\.\-\:\/ ]*$` | The friendly name of the SSM document. This value can differ for each version of the document. If you want to update this value, see UpdateDocument. |
| `DocumentVersion` | string | no | pattern `^([$]LATEST\|[$]DEFAULT\|^[1-9][0-9]*$)$` | The document version. |
| `VersionName` | string | no | pattern `^[a-zA-Z0-9_\-.]{1,128}$` | The version of the artifact associated with the document. For example, 12.6. This value is unique across all versions of a document, and can't be changed. |
| `CreatedDate` | timestamp | no |  | The date the document was created. |
| `IsDefaultVersion` | boolean | no | model default `false` | An identifier for the default version of the document. |
| `DocumentFormat` | [DocumentFormat](shapes-1.md#documentformat) | no |  | The document format, either JSON or YAML. |
| `Status` | [DocumentStatus](shapes-1.md#documentstatus) | no |  | The status of the SSM document, such as `Creating`, `Active`, `Failed`, and `Deleting`. |
| `StatusInformation` | string | no |  | A message returned by Amazon Web Services Systems Manager that explains the `Status` value. For example, a `Failed` status might be explained by the `StatusInformation` message, "The specified S3 bucket doesn't exist. Verify that the URL of the S3 bucket is correct." |
| `ReviewStatus` | [ReviewStatus](shapes-3.md#reviewstatus) | no |  | The current status of the approval review for the latest version of the document. |
| `CloudProviders` | list<[CloudProvider](shapes-1.md#cloudprovider)> | no | length 1..10 | This field specifies the cloud providers that this version of the document can run against. |

### EffectivePatch

- Kind: structure
- The `EffectivePatch` structure defines metadata about a patch along with the approval state of the patch in a particular patch baseline. The approval state includes information about whether the patch is currently approved, due to be approved by a rule, explicitly approved, or explicitly rejected and the date the patch was or will be approved.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Patch` | [Patch](shapes-3.md#patch) | no |  | Provides metadata for a patch, including information such as the KB ID, severity, classification and a URL for where more information can be obtained about the patch. |
| `PatchStatus` | [PatchStatus](shapes-3.md#patchstatus) | no |  | The status of the patch in a patch baseline. This includes information about whether the patch is currently approved, due to be approved by a rule, explicitly approved, or explicitly rejected and the date the patch was or will be approved. |

### InstanceAssociationOutputLocation

- Kind: structure
- An S3 bucket where you want to store the results of this request.<br>For the minimal permissions required to enable Amazon S3 output for an association, see [Create an association (console)](https://docs.aws.amazon.com/systems-manager/latest/userguide/state-manager-associations-creating.html#state-manager-associations-console) in the Systems Manager User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Location` | [S3OutputLocation](shapes-3.md#s3outputlocation) | no |  | An S3 bucket where you want to store the results of this request. |

### InstanceAssociationOutputUrl

- Kind: structure
- The URL of S3 bucket where you want to store the results of this request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3OutputUrl` | [S3OutputUrl](shapes-3.md#s3outputurl) | no |  | The URL of S3 bucket where you want to store the results of this request. |

### InstanceAssociationStatusInfo

- Kind: structure
- Status information about the association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationId` | string | no | pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The association ID. |
| `Name` | string | no | pattern `^[a-zA-Z0-9_\-.:/]{3,128}$` | The name of the association. |
| `DocumentVersion` | string | no | pattern `^([$]LATEST\|[$]DEFAULT\|^[1-9][0-9]*$)$` | The association document versions. |
| `AssociationVersion` | string | no | pattern `^(([$]LATEST)\|([1-9][0-9]*))$` | The version of the association applied to the managed node. |
| `InstanceId` | string | no | pattern `^(^i-(\w{8}\|\w{17})$)\|(^mi-\w{17}$)$` | The managed node ID where the association was created. |
| `ExecutionDate` | timestamp | no |  | The date the association ran. |
| `Status` | string | no |  | Status information about the association. |
| `DetailedStatus` | string | no |  | Detailed status information about the association. |
| `ExecutionSummary` | string | no | length 1..512 | Summary information about association execution. |
| `ErrorCode` | string | no | length 0..10 | An error code returned by the request to create the association. |
| `OutputUrl` | [InstanceAssociationOutputUrl](shapes-3.md#instanceassociationoutputurl) | no |  | A URL for an S3 bucket where you want to store the results of this request. |
| `AssociationName` | string | no | pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The name of the association applied to the managed node. |

### InstanceInfo

- Kind: structure
- Details about a specific managed node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AgentType` | string | no | length 1..255 | The type of agent installed on the node. |
| `AgentVersion` | string | no | pattern `^[0-9]{1,6}(\.[0-9]{1,6}){2,3}$` | The version number of the agent installed on the node. |
| `ComputerName` | string | no | length 1..255 | The fully qualified host name of the managed node. |
| `InstanceStatus` | string | no | length 1..255 | The current status of the managed node. |
| `IpAddress` | string | no | length 1..46; sensitive | The IP address of the managed node. |
| `ManagedStatus` | [ManagedStatus](shapes-2.md#managedstatus) | no |  | Indicates whether the node is managed by Systems Manager. |
| `Name` | string | no | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The name assigned to the managed node. |
| `PlatformType` | [PlatformType](shapes-3.md#platformtype) | no |  | The operating system platform type of the managed node. |
| `PlatformName` | string | no | length 0..120 | The name of the operating system platform running on your managed node. |
| `PlatformVersion` | string | no | length 0..120 | The version of the OS platform running on your managed node. |
| `ResourceType` | [ResourceType](shapes-3.md#resourcetype) | no |  | The type of instance, either an EC2 instance or another supported machine type in a hybrid fleet. |
| `SourceType` | [SourceType](shapes-3.md#sourcetype) | no |  | The type of the source resource. For IoT Greengrass devices, `SourceType` is `AWS::IoT::Thing`. For Azure Virtual Machines, `SourceType` is `Microsoft.Compute/virtualMachines`. For Google Cloud Platform (GCP) Compute Engine Virtual Machines, `SourceType` is `compute.googleapis.com/Instance`. |
| `SourceId` | string | no | length 0..128; pattern `^[a-zA-Z0-9:_-]*$` | The ID of the source resource. For IoT Greengrass devices, `SourceId` is the Thing name. |
| `SourceLocation` | string | no | length 1..128; pattern `^.{1,128}$` | The location of the source resource in the third-party cloud environment. |
| `AvailabilityZone` | string | no | length 0..120 | The Availability Zone where the managed node is located. |
| `AvailabilityZoneId` | string | no | length 0..50 | The Availability Zone ID where the managed node is located. |

### InstanceInformation

- Kind: structure
- Describes a filter for a specific list of managed nodes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | no | pattern `^(^i-(\w{8}\|\w{17})$)\|(^mi-\w{17}$)$` | The managed node ID. |
| `PingStatus` | [PingStatus](shapes-3.md#pingstatus) | no |  | Connection status of SSM Agent.<br>Note:<br>The status `Inactive` has been deprecated and is no longer in use. |
| `LastPingDateTime` | timestamp | no |  | The date and time when the agent last pinged the Systems Manager service. |
| `AgentVersion` | string | no | pattern `^[0-9]{1,6}(\.[0-9]{1,6}){2,3}$` | The version of SSM Agent running on your Linux managed node. |
| `IsLatestVersion` | boolean | no |  | Indicates whether the latest version of SSM Agent is running on your Linux managed node. This field doesn't indicate whether or not the latest version is installed on Windows managed nodes, because some older versions of Windows Server use the EC2Config service to process Systems Manager requests. |
| `PlatformType` | [PlatformType](shapes-3.md#platformtype) | no |  | The operating system platform type. |
| `PlatformName` | string | no |  | The name of the operating system platform running on your managed node. |
| `PlatformVersion` | string | no |  | The version of the OS platform running on your managed node. |
| `ActivationId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The activation ID created by Amazon Web Services Systems Manager when the server or virtual machine (VM) was registered. |
| `IamRole` | string | no | length 0..64 | The role assigned to an Amazon EC2 instance configured with a Systems Manager Quick Setup host management configuration or the role assigned to an on-premises managed node.<br>This call doesn't return the IAM role for unmanaged Amazon EC2 instances (instances not configured for Systems Manager). To retrieve the role for an unmanaged instance, use the Amazon EC2 `DescribeInstances` operation. For information, see [DescribeInstances](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeInstances.html) in the Amazon EC2 API Reference or [describe-instances](https://docs.aws.amazon.com/cli/latest/reference/ec2/describe-instances.html) in the Amazon Web Services CLI Command Reference. |
| `RegistrationDate` | timestamp | no |  | The date the server or VM was registered with Amazon Web Services as a managed node. |
| `ResourceType` | [ResourceType](shapes-3.md#resourcetype) | no |  | The type of instance. Instances are either EC2 instances or managed instances. |
| `Name` | string | no |  | The name assigned to an on-premises server, edge device, or virtual machine (VM) when it is activated as a Systems Manager managed node. The name is specified as the `DefaultInstanceName` property using the CreateActivation command. It is applied to the managed node by specifying the Activation Code and Activation ID when you install SSM Agent on the node, as explained in [How to install SSM Agent on hybrid Linux nodes](https://docs.aws.amazon.com/systems-manager/latest/userguide/hybrid-multicloud-ssm-agent-install-linux.html) and [How to install SSM Agent on hybrid Windows Server nodes](https://docs.aws.amazon.com/systems-manager/latest/userguide/hybrid-multicloud-ssm-agent-install-windows.html). To retrieve the `Name` tag of an EC2 instance, use the Amazon EC2 `DescribeInstances` operation. For information, see [DescribeInstances](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeInstances.html) in the Amazon EC2 API Reference or [describe-instances](https://docs.aws.amazon.com/cli/latest/reference/ec2/describe-instances.html) in the Amazon Web Services CLI Command Reference. |
| `IPAddress` | string | no | length 1..46; sensitive | The IP address of the managed node. |
| `ComputerName` | string | no | length 1..255 | The fully qualified host name of the managed node. |
| `AssociationStatus` | string | no |  | The status of the association. |
| `LastAssociationExecutionDate` | timestamp | no |  | The date the association was last run. |
| `LastSuccessfulAssociationExecutionDate` | timestamp | no |  | The last date the association was successfully run. |
| `AssociationOverview` | [InstanceAggregatedAssociationOverview](shapes-1.md#instanceaggregatedassociationoverview) | no |  | Information about the association. |
| `SourceId` | string | no | length 0..128; pattern `^[a-zA-Z0-9:_-]*$` | The ID of the source resource. For IoT Greengrass devices, `SourceId` is the Thing name. |
| `SourceType` | [SourceType](shapes-3.md#sourcetype) | no |  | The type of the source resource. For IoT Greengrass devices, `SourceType` is `AWS::IoT::Thing`. For Azure Virtual Machines, `SourceType` is `Microsoft.Compute/virtualMachines`. For Google Cloud Platform (GCP) Compute Engine Virtual Machines, `SourceType` is `compute.googleapis.com/Instance`. |
| `SourceLocation` | string | no | length 1..128; pattern `^.{1,128}$` | The location of the source resource in the third-party cloud environment. |

### InstancePatchState

- Kind: structure
- Defines the high-level patch compliance state for a managed node, providing information about the number of installed, missing, not applicable, and failed patches along with metadata about the operation when this information was gathered for the managed node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceId` | string | yes | pattern `^(^i-(\w{8}\|\w{17})$)\|(^mi-\w{17}$)$` | The ID of the managed node the high-level patch compliance information was collected for. |
| `PatchGroup` | string | yes | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The name of the patch group the managed node belongs to. |
| `BaselineId` | string | yes | length 20..128; pattern `^[a-zA-Z0-9_\-:/]{20,128}$` | The ID of the patch baseline used to patch the managed node. |
| `SnapshotId` | string | no | length 36..36; pattern `^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The ID of the patch baseline snapshot used during the patching operation when this compliance data was collected. |
| `InstallOverrideList` | string | no | length 1..256; pattern `^https://.+$\|^s3://([^/]+)/(.*?([^/]+))$` | An https URL or an Amazon Simple Storage Service (Amazon S3) path-style URL to a list of patches to be installed. This patch installation list, which you maintain in an S3 bucket in YAML format and specify in the SSM document `AWS-RunPatchBaseline`, overrides the patches specified by the default patch baseline.<br>For more information about the `InstallOverrideList` parameter, see [SSM Command document for patching: `AWS-RunPatchBaseline`](https://docs.aws.amazon.com/systems-manager/latest/userguide/patch-manager-about-aws-runpatchbaseline.html) in the Amazon Web Services Systems Manager User Guide. |
| `OwnerInformation` | string | no | length 1..128; sensitive | Placeholder information. This field will always be empty in the current release of the service. |
| `InstalledCount` | integer | no | model default `0` | The number of patches from the patch baseline that are installed on the managed node. |
| `InstalledOtherCount` | integer | no | model default `0` | The number of patches not specified in the patch baseline that are installed on the managed node. |
| `InstalledPendingRebootCount` | integer | no |  | The number of patches installed by Patch Manager since the last time the managed node was rebooted. |
| `InstalledRejectedCount` | integer | no |  | The number of patches installed on a managed node that are specified in a `RejectedPatches` list. Patches with a status of `InstalledRejected` were typically installed before they were added to a `RejectedPatches` list.<br>Note:<br>If `ALLOW_AS_DEPENDENCY` is the specified option for `RejectedPatchesAction`, the value of `InstalledRejectedCount` will always be `0` (zero). |
| `MissingCount` | integer | no | model default `0` | The number of patches from the patch baseline that are applicable for the managed node but aren't currently installed. |
| `FailedCount` | integer | no | model default `0` | The number of patches from the patch baseline that were attempted to be installed during the last patching operation, but failed to install. |
| `UnreportedNotApplicableCount` | integer | no |  | The number of patches beyond the supported limit of `NotApplicableCount` that aren't reported by name to Inventory. Inventory is a tool in Amazon Web Services Systems Manager. |
| `NotApplicableCount` | integer | no | model default `0` | The number of patches from the patch baseline that aren't applicable for the managed node and therefore aren't installed on the node. This number may be truncated if the list of patch names is very large. The number of patches beyond this limit are reported in `UnreportedNotApplicableCount`. |
| `AvailableSecurityUpdateCount` | integer | no |  | The number of security-related patches that are available but not approved because they didn't meet the patch baseline requirements. For example, an updated version of a patch might have been released before the specified auto-approval period was over.<br>Applies to Windows Server managed nodes only. |
| `OperationStartTime` | timestamp | yes |  | The time the most recent patching operation was started on the managed node. |
| `OperationEndTime` | timestamp | yes |  | The time the most recent patching operation completed on the managed node. |
| `Operation` | [PatchOperationType](shapes-3.md#patchoperationtype) | yes |  | The type of patching operation that was performed: or<br>- `SCAN` assesses the patch compliance state.<br>- `INSTALL` installs missing patches. |
| `LastNoRebootInstallOperationTime` | timestamp | no |  | The time of the last attempt to patch the managed node with `NoReboot` specified as the reboot option. |
| `RebootOption` | [RebootOption](shapes-3.md#rebootoption) | no |  | Indicates the reboot option specified in the patch baseline.<br>Note:<br>Reboot options apply to `Install` operations only. Reboots aren't attempted for Patch Manager `Scan` operations.<br>- `RebootIfNeeded`: Patch Manager tries to reboot the managed node if it installed any patches, or if any patches are detected with a status of `InstalledPendingReboot`.<br>- `NoReboot`: Patch Manager attempts to install missing packages without trying to reboot the system. Patches installed with this option are assigned a status of `InstalledPendingReboot`. These patches might not be in effect until a reboot is performed. |
| `CriticalNonCompliantCount` | integer | no |  | The number of patches per node that are specified as `Critical` for compliance reporting in the patch baseline aren't installed. These patches might be missing, have failed installation, were rejected, or were installed but awaiting a required managed node reboot. The status of these managed nodes is `NON_COMPLIANT`. |
| `SecurityNonCompliantCount` | integer | no |  | The number of patches per node that are specified as `Security` in a patch advisory aren't installed. These patches might be missing, have failed installation, were rejected, or were installed but awaiting a required managed node reboot. The status of these managed nodes is `NON_COMPLIANT`. |
| `OtherNonCompliantCount` | integer | no |  | The number of patches per node that are specified as other than `Critical` or `Security` but aren't compliant with the patch baseline. The status of these managed nodes is `NON_COMPLIANT`. |

### InstanceProperty

- Kind: structure
- An object containing various properties of a managed node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 0..255 | The value of the EC2 `Name` tag associated with the node. If a `Name` tag hasn't been applied to the node, this value is blank. |
| `InstanceId` | string | no | pattern `^(^i-(\w{8}\|\w{17})$)\|(^mi-\w{17}$)$` | The ID of the managed node. |
| `InstanceType` | string | no | length 0..120 | The instance type of the managed node. For example, t3.large. |
| `InstanceRole` | string | no | length 0..120 | The instance profile attached to the node. If an instance profile isn't attached to the node, this value is blank. |
| `KeyName` | string | no | length 0..255 | The name of the key pair associated with the node. If a key pair isnt't associated with the node, this value is blank. |
| `InstanceState` | string | no | length 0..120 | The current state of the node. |
| `Architecture` | string | no | length 0..120 | The CPU architecture of the node. For example, `x86_64`. |
| `IPAddress` | string | no | length 1..46; sensitive | The public IPv4 address assigned to the node. If a public IPv4 address isn't assigned to the node, this value is blank. |
| `LaunchTime` | timestamp | no |  | The timestamp for when the node was launched. |
| `PingStatus` | [PingStatus](shapes-3.md#pingstatus) | no |  | Connection status of the SSM Agent on the managed node. |
| `LastPingDateTime` | timestamp | no |  | The date and time when the SSM Agent last pinged the Systems Manager service. |
| `AgentVersion` | string | no | pattern `^[0-9]{1,6}(\.[0-9]{1,6}){2,3}$` | The version of SSM Agent running on your managed node. |
| `PlatformType` | [PlatformType](shapes-3.md#platformtype) | no |  | The operating system platform type of the managed node. For example, Windows Server or Amazon Linux 2. |
| `PlatformName` | string | no | length 0..120 | The name of the operating system platform running on your managed node. |
| `PlatformVersion` | string | no | length 0..120 | The version of the OS platform running on your managed node. |
| `ActivationId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The activation ID created by Systems Manager when the server or virtual machine (VM) was registered |
| `IamRole` | string | no | length 0..64 | The IAM role used in the hybrid activation to register the node with Systems Manager. |
| `RegistrationDate` | timestamp | no |  | The date the node was registered with Systems Manager. |
| `ResourceType` | string | no |  | The type of managed node. |
| `ComputerName` | string | no | length 1..255 | The fully qualified host name of the managed node. |
| `AssociationStatus` | string | no |  | The status of the State Manager association applied to the managed node. |
| `LastAssociationExecutionDate` | timestamp | no |  | The date the association was last run. |
| `LastSuccessfulAssociationExecutionDate` | timestamp | no |  | The last date the association was successfully run. |
| `AssociationOverview` | [InstanceAggregatedAssociationOverview](shapes-1.md#instanceaggregatedassociationoverview) | no |  |  |
| `SourceId` | string | no | length 0..128; pattern `^[a-zA-Z0-9:_-]*$` | The ID of the source resource. |
| `SourceType` | [SourceType](shapes-3.md#sourcetype) | no |  | The type of the source resource. Valid values: `AWS::EC2::Instance` \| `AWS::SSM::ManagedInstance` \| `AWS::IoT::Thing` \| `Microsoft.Compute/virtualMachines` \| `compute.googleapis.com/Instance`. |
| `SourceLocation` | string | no | length 1..128; pattern `^.{1,128}$` | The location of the source resource in the third-party cloud environment. |
| `AvailabilityZone` | string | no | length 0..120 | The Availability Zone where the managed node is located. |

### Node

- Kind: structure
- Details about an individual managed node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CaptureTime` | timestamp | no |  | The UTC timestamp for when the managed node data was last captured. |
| `Id` | string | no | pattern `^(^i-(\w{8}\|\w{17})$)\|(^mi-\w{17}$)$` | The ID of the managed node. |
| `Owner` | [NodeOwnerInfo](shapes-2.md#nodeownerinfo) | no |  | Information about the ownership of the managed node. |
| `Region` | string | no | length 1..64 | The Amazon Web Services Region that a managed node was created in or assigned to. |
| `NodeType` | [NodeType](shapes-3.md#nodetype) | no |  | Information about the type of node. |

### NodeType

- Kind: union
- Information about a managed node's type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Instance` | [InstanceInfo](shapes-3.md#instanceinfo) | no |  | Information about a specific managed node. |

### NonCompliantSummary

- Kind: structure
- A summary of resources that aren't compliant. The summary is organized according to resource type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NonCompliantCount` | integer | no | model default `0` | The total number of compliance items that aren't compliant. |
| `SeveritySummary` | [SeveritySummary](shapes-3.md#severitysummary) | no |  | A summary of the non-compliance severity by compliance type |

### OpsItem

- Kind: structure
- Operations engineers and IT professionals use Amazon Web Services Systems Manager OpsCenter to view, investigate, and remediate operational work items (OpsItems) impacting the performance and health of their Amazon Web Services resources. OpsCenter is integrated with Amazon EventBridge and Amazon CloudWatch. This means you can configure these services to automatically create an OpsItem in OpsCenter when a CloudWatch alarm enters the ALARM state or when EventBridge processes an event from any Amazon Web Services service that publishes events. Configuring Amazon CloudWatch alarms and EventBridge events to automatically create OpsItems allows you to quickly diagnose and remediate issues with Amazon Web Services resources from a single console.<br>To help you diagnose issues, each OpsItem includes contextually relevant information such as the name and ID of the Amazon Web Services resource that generated the OpsItem, alarm or event details, alarm history, and an alarm timeline graph. For the Amazon Web Services resource, OpsCenter aggregates information from Config, CloudTrail logs, and EventBridge, so you don't have to navigate across multiple console pages during your investigation. For more information, see [Amazon Web Services Systems Manager OpsCenter](https://docs.aws.amazon.com/systems-manager/latest/userguide/OpsCenter.html) in the Amazon Web Services Systems Manager User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreatedBy` | string | no |  | The ARN of the Amazon Web Services account that created the OpsItem. |
| `OpsItemType` | string | no |  | The type of OpsItem. Systems Manager supports the following types of OpsItems:<br>- `/aws/issue`<br>This type of OpsItem is used for default OpsItems created by OpsCenter.<br>- `/aws/changerequest`<br>This type of OpsItem is used by Change Manager for reviewing and approving or rejecting change requests.<br>- `/aws/insight`<br>This type of OpsItem is used by OpsCenter for aggregating and reporting on duplicate OpsItems. |
| `CreatedTime` | timestamp | no |  | The date and time the OpsItem was created. |
| `Description` | string | no | length 1..2048; pattern `^[\s\S]*\S[\s\S]*$` | The OpsItem description. |
| `LastModifiedBy` | string | no |  | The ARN of the Amazon Web Services account that last updated the OpsItem. |
| `LastModifiedTime` | timestamp | no |  | The date and time the OpsItem was last updated. |
| `Notifications` | list<[OpsItemNotification](shapes-2.md#opsitemnotification)> | no |  | The Amazon Resource Name (ARN) of an Amazon Simple Notification Service (Amazon SNS) topic where notifications are sent when this OpsItem is edited or changed. |
| `Priority` | integer | no | range 1..5 | The importance of this OpsItem in relation to other OpsItems in the system. |
| `RelatedOpsItems` | list<[RelatedOpsItem](shapes-3.md#relatedopsitem)> | no |  | One or more OpsItems that share something in common with the current OpsItem. For example, related OpsItems can include OpsItems with similar error messages, impacted resources, or statuses for the impacted resource. |
| `Status` | [OpsItemStatus](shapes-2.md#opsitemstatus) | no |  | The OpsItem status. For more information, see [Editing OpsItem details](https://docs.aws.amazon.com/systems-manager/latest/userguide/OpsCenter-working-with-OpsItems-editing-details.html) in the Amazon Web Services Systems Manager User Guide. |
| `OpsItemId` | string | no | pattern `^(oi)-[0-9a-f]{12}$` | The ID of the OpsItem. |
| `Version` | string | no |  | The version of this OpsItem. Each time the OpsItem is edited the version number increments by one. |
| `Title` | string | no | length 1..1024; pattern `^(?!\s*$).+$` | A short heading that describes the nature of the OpsItem and the impacted resource. |
| `Source` | string | no | length 1..128; pattern `^(?!\s*$).+$` | The origin of the OpsItem, such as Amazon EC2 or Systems Manager. The impacted resource is a subset of source. |
| `OperationalData` | map<string, [OpsItemDataValue](shapes-2.md#opsitemdatavalue)> | no |  | Operational data is custom data that provides useful reference details about the OpsItem. For example, you can specify log files, error strings, license keys, troubleshooting tips, or other relevant data. You enter operational data as key-value pairs. The key has a maximum length of 128 characters. The value has a maximum size of 20 KB.<br>Important:<br>Operational data keys can't begin with the following: `amazon`, `aws`, `amzn`, `ssm`, `/amazon`, `/aws`, `/amzn`, `/ssm`.<br>You can choose to make the data searchable by other users in the account or you can restrict search access. Searchable data means that all users with access to the OpsItem Overview page (as provided by the DescribeOpsItems API operation) can view and search on the specified data. Operational data that isn't searchable is only viewable by users who have access to the OpsItem (as provided by the GetOpsItem API operation).<br>Use the `/aws/resources` key in OperationalData to specify a related resource in the request. Use the `/aws/automations` key in OperationalData to associate an Automation runbook with the OpsItem. To view Amazon Web Services CLI example commands that use these keys, see [Creating OpsItems manually](https://docs.aws.amazon.com/systems-manager/latest/userguide/OpsCenter-manually-create-OpsItems.html) in the Amazon Web Services Systems Manager User Guide. |
| `Category` | string | no | length 1..64; pattern `^(?!\s*$).+$` | An OpsItem category. Category options include: Availability, Cost, Performance, Recovery, Security. |
| `Severity` | string | no | length 1..64; pattern `^(?!\s*$).+$` | The severity of the OpsItem. Severity options range from 1 to 4. |
| `ActualStartTime` | timestamp | no |  | The time a runbook workflow started. Currently reported only for the OpsItem type `/aws/changerequest`. |
| `ActualEndTime` | timestamp | no |  | The time a runbook workflow ended. Currently reported only for the OpsItem type `/aws/changerequest`. |
| `PlannedStartTime` | timestamp | no |  | The time specified in a change request for a runbook workflow to start. Currently supported only for the OpsItem type `/aws/changerequest`. |
| `PlannedEndTime` | timestamp | no |  | The time specified in a change request for a runbook workflow to end. Currently supported only for the OpsItem type `/aws/changerequest`. |
| `OpsItemArn` | string | no | length 20..2048; pattern `^arn:(aws[a-zA-Z-]*)?:ssm:[a-z0-9-\.]{0,63}:[0-9]{12}:opsitem` | The OpsItem Amazon Resource Name (ARN). |

### OpsMetadataNotFoundException

- Kind: structure (error, client)
- The OpsMetadata object doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### OpsMetadataTooManyUpdatesException

- Kind: structure (error, client)
- The system is processing too many concurrent updates. Wait a few moments and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### OpsResultAttribute

- Kind: structure
- The OpsItem data type to return.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TypeName` | string | yes | length 1..100; pattern `^(AWS\|Custom):.*$` | Name of the data type. Valid value: `AWS:OpsItem`, `AWS:EC2InstanceInformation`, `AWS:OpsItemTrendline`, or `AWS:ComplianceSummary`. |

### OutputSource

- Kind: structure
- Information about the source where the association execution details are stored.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OutputSourceId` | string | no | length 36..36 | The ID of the output source, for example the URL of an S3 bucket. |
| `OutputSourceType` | string | no |  | The type of source where the association execution details are stored, for example, Amazon S3. |

### Parameter

- Kind: structure
- An Amazon Web Services Systems Manager parameter in Parameter Store.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..2048 | The name of the parameter. |
| `Type` | [ParameterType](shapes-3.md#parametertype) | no |  | The type of parameter. Valid values include the following: `String`, `StringList`, and `SecureString`.<br>Note:<br>If type is `StringList`, the system returns a comma-separated string with no spaces between commas in the `Value` field. |
| `Value` | string | no | sensitive | The parameter value.<br>Note:<br>If type is `StringList`, the system returns a comma-separated string with no spaces between commas in the `Value` field. |
| `Version` | long | no | model default `0` | The parameter version. |
| `Selector` | string | no | length 0..128 | Either the version number or the label used to retrieve the parameter value. Specify selectors by using one of the following formats:<br>parameter_name:version<br>parameter_name:label |
| `SourceResult` | string | no |  | Applies to parameters that reference information in other Amazon Web Services services. `SourceResult` is the raw result or response from the source. |
| `LastModifiedDate` | timestamp | no |  | Date the parameter was last changed or updated and the parameter version was created. |
| `ARN` | string | no |  | The Amazon Resource Name (ARN) of the parameter. |
| `DataType` | string | no | length 0..128 | The data type of the parameter, such as `text`, `aws:ec2:image`, or `json`. The default is `text`. For the list of data types, see the `DataType` parameter of `PutParameter`. |

### ParameterAlreadyExists

- Kind: structure (error, client)
- The parameter already exists. You can't create duplicate parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ParameterHistory

- Kind: structure
- Information about parameter usage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..2048 | The name of the parameter. |
| `Type` | [ParameterType](shapes-3.md#parametertype) | no |  | The type of parameter used. |
| `KeyId` | string | no | length 1..256; pattern `^([a-zA-Z0-9:/_-]+)$` | The alias of the Key Management Service (KMS) key used to encrypt the parameter. Applies to `SecureString` parameters only |
| `LastModifiedDate` | timestamp | no |  | Date the parameter was last changed or updated. |
| `LastModifiedUser` | string | no |  | Amazon Resource Name (ARN) of the Amazon Web Services user who last changed the parameter. |
| `Description` | string | no | length 0..1024 | Information about the parameter. |
| `Value` | string | no | sensitive | The parameter value. |
| `AllowedPattern` | string | no | length 0..1024 | Parameter names can include the following letters and symbols.<br>a-zA-Z0-9\_.- |
| `Version` | long | no | model default `0` | The parameter version. |
| `Labels` | list<string> | no | length 1..10 | Labels assigned to the parameter version. |
| `Tier` | [ParameterTier](shapes-3.md#parametertier) | no |  | The parameter tier. |
| `Policies` | list<[ParameterInlinePolicy](shapes-3.md#parameterinlinepolicy)> | no |  | Information about the policies assigned to a parameter.<br>[Assigning parameter policies](https://docs.aws.amazon.com/systems-manager/latest/userguide/parameter-store-policies.html) in the Amazon Web Services Systems Manager User Guide. |
| `DataType` | string | no | length 0..128 | The data type of the parameter, such as `text`, `aws:ec2:image`, or `json`. The default is `text`. For the list of data types, see the `DataType` parameter of `PutParameter`. |

### ParameterInlinePolicy

- Kind: structure
- One or more policies assigned to a parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyText` | string | no |  | The JSON text of the policy. |
| `PolicyType` | string | no |  | The type of policy. Parameter Store, a tool in Amazon Web Services Systems Manager, supports the following policy types: Expiration, ExpirationNotification, and NoChangeNotification. |
| `PolicyStatus` | string | no |  | The status of the policy. Policies report the following statuses: Pending (the policy hasn't been enforced or applied yet), Finished (the policy was applied), Failed (the policy wasn't applied), or InProgress (the policy is being applied now). |

### ParameterLimitExceeded

- Kind: structure (error, client)
- You have exceeded the number of parameters for this Amazon Web Services account. Delete one or more parameters and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ParameterMaxVersionLimitExceeded

- Kind: structure (error, client)
- Parameter Store retains the 100 most recently created versions of a parameter. After this number of versions has been created, Parameter Store deletes the oldest version when a new one is created. However, if the oldest version has a label attached to it, Parameter Store won't delete the version and instead presents this error message:<br>`An error occurred (ParameterMaxVersionLimitExceeded) when calling the PutParameter operation: You attempted to create a new version of parameter-name by calling the PutParameter API with the overwrite flag. Version version-number, the oldest version, can't be deleted because it has a label associated with it. Move the label to another version of the parameter, and try again.`<br>This safeguard is to prevent parameter versions with mission critical labels assigned to them from being deleted. To continue creating new parameters, first move the label from the oldest version of the parameter to a newer one for use in your operations. For information about moving parameter labels, see [Move a parameter label (console)](https://docs.aws.amazon.com/systems-manager/latest/userguide/sysman-paramstore-labels.html#sysman-paramstore-labels-console-move) or [Move a parameter label (CLI)](https://docs.aws.amazon.com/systems-manager/latest/userguide/sysman-paramstore-labels.html#sysman-paramstore-labels-cli-move) in the Amazon Web Services Systems Manager User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ParameterMetadata

- Kind: structure
- Metadata includes information like the Amazon Resource Name (ARN) of the last user to update the parameter and the date and time the parameter was last used.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..2048 | The parameter name. |
| `ARN` | string | no |  | The Amazon Resource Name (ARN) of the parameter. |
| `Type` | [ParameterType](shapes-3.md#parametertype) | no |  | The type of parameter. Valid parameter types include the following: `String`, `StringList`, and `SecureString`. |
| `KeyId` | string | no | length 1..256; pattern `^([a-zA-Z0-9:/_-]+)$` | The alias of the Key Management Service (KMS) key used to encrypt the parameter. Applies to `SecureString` parameters only. |
| `LastModifiedDate` | timestamp | no |  | Date the parameter was last changed or updated. |
| `LastModifiedUser` | string | no |  | Amazon Resource Name (ARN) of the Amazon Web Services user who last changed the parameter. |
| `Description` | string | no | length 0..1024 | Description of the parameter actions. |
| `AllowedPattern` | string | no | length 0..1024 | A parameter name can include only the following letters and symbols.<br>a-zA-Z0-9\_.- |
| `Version` | long | no | model default `0` | The parameter version. |
| `Tier` | [ParameterTier](shapes-3.md#parametertier) | no |  | The parameter tier. |
| `Policies` | list<[ParameterInlinePolicy](shapes-3.md#parameterinlinepolicy)> | no |  | A list of policies associated with a parameter. |
| `DataType` | string | no | length 0..128 | The data type of the parameter, such as `text`, `aws:ec2:image`, or `json`. The default is `text`. For the list of data types, see the `DataType` parameter of `PutParameter`. |

### ParameterNotFound

- Kind: structure (error, client)
- The parameter couldn't be found. Verify the name and try again.<br>Note:<br>For the `DeleteParameter` and `GetParameter` actions, if the specified parameter doesn't exist, the `ParameterNotFound` exception is not recorded in CloudTrail event logs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ParameterPatternMismatchException

- Kind: structure (error, client)
- The parameter name isn't valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | The parameter name isn't valid. |

### ParameterStringFilter

- Kind: structure
- One or more filters. Use a filter to return a more specific list of results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..132; pattern `^(tag:.+\|Name\|Type\|KeyId\|Path\|Label\|Tier\|DataType)$` | The name of the filter.<br>The `ParameterStringFilter` object is used by the DescribeParameters and GetParametersByPath API operations. However, not all of the pattern values listed for `Key` can be used with both operations.<br>For `DescribeParameters`, all of the listed patterns are valid except `Label`.<br>For `GetParametersByPath`, the following patterns listed for `Key` aren't valid: `tag`, `DataType`, `Name`, `Path`, and `Tier`.<br>For examples of Amazon Web Services CLI commands demonstrating valid parameter filter constructions, see [Searching for Systems Manager parameters](https://docs.aws.amazon.com/systems-manager/latest/userguide/parameter-search.html) in the Amazon Web Services Systems Manager User Guide. |
| `Option` | string | no | length 1..10 | For all filters used with DescribeParameters, valid options include `Equals` and `BeginsWith`. The `Name` filter additionally supports the `Contains` option. (Exception: For filters using the key `Path`, valid options include `Recursive` and `OneLevel`.)<br>For filters used with GetParametersByPath, valid options include `Equals` and `BeginsWith`. (Exception: For filters using `Label` as the Key name, the only valid option is `Equals`.) |
| `Values` | list<string> | no | length 1..50 | The value you want to search for. |

### ParameterTier

- Kind: enum

| Value | Description |
|---|---|
| `Standard` |  |
| `Advanced` |  |
| `Intelligent-Tiering` |  |

### ParameterType

- Kind: enum

| Value | Description |
|---|---|
| `String` |  |
| `StringList` |  |
| `SecureString` |  |

### ParameterVersionLabelLimitExceeded

- Kind: structure (error, client)
- A parameter version can have a maximum of ten labels.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ParameterVersionNotFound

- Kind: structure (error, client)
- The specified parameter version wasn't found. Verify the parameter name and version, and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ParametersFilter

- Kind: structure
- This data type is deprecated. Instead, use ParameterStringFilter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | [ParametersFilterKey](shapes-3.md#parametersfilterkey) | yes |  | The name of the filter. |
| `Values` | list<string> | yes | length 1..50 | The filter values. |

### ParametersFilterKey

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `Type` |  |
| `KeyId` |  |

### ParentStepDetails

- Kind: structure
- A detailed status of the parent step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StepExecutionId` | string | no |  | The unique ID of a step execution. |
| `StepName` | string | no |  | The name of the step. |
| `Action` | string | no | pattern `^aws:[a-zA-Z]{3,40}$` | The name of the automation action. |
| `Iteration` | integer | no |  | The current repetition of the loop represented by an integer. |
| `IteratorValue` | string | no |  | The current value of the specified iterator in the loop. |

### Patch

- Kind: structure
- Represents metadata about a patch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..100 | The ID of the patch. Applies to Windows patches only.<br>Note:<br>This ID isn't the same as the Microsoft Knowledge Base ID. |
| `ReleaseDate` | timestamp | no |  | The date the patch was released. |
| `Title` | string | no |  | The title of the patch. |
| `Description` | string | no |  | The description of the patch. |
| `ContentUrl` | string | no |  | The URL where more information can be obtained about the patch. |
| `Vendor` | string | no |  | The name of the vendor providing the patch. |
| `ProductFamily` | string | no |  | The product family the patch is applicable for. For example, `Windows` or `Amazon Linux 2`. |
| `Product` | string | no |  | The specific product the patch is applicable for. For example, `WindowsServer2016` or `AmazonLinux2018.03`. |
| `Classification` | string | no |  | The classification of the patch. For example, `SecurityUpdates`, `Updates`, or `CriticalUpdates`. |
| `MsrcSeverity` | string | no |  | The severity of the patch, such as `Critical`, `Important`, or `Moderate`. Applies to Windows patches only. |
| `KbNumber` | string | no |  | The Microsoft Knowledge Base ID of the patch. Applies to Windows patches only. |
| `MsrcNumber` | string | no |  | The ID of the Microsoft Security Response Center (MSRC) bulletin the patch is related to. For example, `MS14-045`. Applies to Windows patches only. |
| `Language` | string | no |  | The language of the patch if it's language-specific. |
| `AdvisoryIds` | list<string> | no |  | The Advisory ID of the patch. For example, `RHSA-2020:3779`. Applies to Linux-based managed nodes only. |
| `BugzillaIds` | list<string> | no |  | The Bugzilla ID of the patch. For example, `1600646`. Applies to Linux-based managed nodes only. |
| `CVEIds` | list<string> | no |  | The Common Vulnerabilities and Exposures (CVE) ID of the patch. For example, `CVE-2011-3192`. Applies to Linux-based managed nodes only. |
| `Name` | string | no |  | The name of the patch. Applies to Linux-based managed nodes only. |
| `Epoch` | integer | no | model default `0` | The epoch of the patch. For example in `pkg-example-EE-20180914-2.2.amzn1.noarch`, the epoch value is `20180914-2`. Applies to Linux-based managed nodes only. |
| `Version` | string | no |  | The version number of the patch. For example, in `example-pkg-1.710.10-2.7.abcd.x86_64`, the version number is indicated by `-1`. Applies to Linux-based managed nodes only. |
| `Release` | string | no |  | The particular release of a patch. For example, in `pkg-example-EE-20180914-2.2.amzn1.noarch`, the release is `2.amaz1`. Applies to Linux-based managed nodes only. |
| `Arch` | string | no |  | The architecture of the patch. For example, in `example-pkg-0.710.10-2.7.abcd.x86_64`, the architecture is indicated by `x86_64`. Applies to Linux-based managed nodes only. |
| `Severity` | string | no |  | The severity level of the patch. For example, `CRITICAL` or `MODERATE`. |
| `Repository` | string | no |  | The source patch repository for the operating system and version, such as `trusty-security` for Ubuntu Server 14.04 LTE and `focal-security` for Ubuntu Server 20.04 LTE. Applies to Linux-based managed nodes only. |

### PatchAction

- Kind: enum

| Value | Description |
|---|---|
| `ALLOW_AS_DEPENDENCY` |  |
| `BLOCK` |  |

### PatchBaselineIdentity

- Kind: structure
- Defines the basic information about a patch baseline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BaselineId` | string | no | length 20..128; pattern `^[a-zA-Z0-9_\-:/]{20,128}$` | The ID of the patch baseline. |
| `BaselineName` | string | no | length 3..128; pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The name of the patch baseline. |
| `OperatingSystem` | [OperatingSystem](shapes-2.md#operatingsystem) | no |  | Defines the operating system the patch baseline applies to. The default value is `WINDOWS`. |
| `BaselineDescription` | string | no | length 1..1024 | The description of the patch baseline. |
| `DefaultBaseline` | boolean | no | model default `false` | Indicates whether this is the default baseline. Amazon Web Services Systems Manager supports creating multiple default patch baselines. For example, you can create a default patch baseline for each operating system. |

### PatchComplianceData

- Kind: structure
- Information about the state of a patch on a particular managed node as it relates to the patch baseline used to patch the node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Title` | string | yes |  | The title of the patch. |
| `KBId` | string | yes |  | The operating system-specific ID of the patch. |
| `Classification` | string | yes |  | The classification of the patch, such as `SecurityUpdates`, `Updates`, and `CriticalUpdates`. |
| `Severity` | string | yes |  | The severity of the patch such as `Critical`, `Important`, and `Moderate`. |
| `State` | [PatchComplianceDataState](shapes-3.md#patchcompliancedatastate) | yes |  | The state of the patch on the managed node, such as INSTALLED or FAILED.<br>For descriptions of each patch state, see [About patch compliance](https://docs.aws.amazon.com/systems-manager/latest/userguide/compliance-about.html#compliance-monitor-patch) in the Amazon Web Services Systems Manager User Guide. |
| `InstalledTime` | timestamp | yes |  | The date/time the patch was installed on the managed node. Not all operating systems provide this level of information. |
| `CVEIds` | string | no |  | The IDs of one or more Common Vulnerabilities and Exposure (CVE) issues that are resolved by the patch.<br>Note:<br>Currently, CVE ID values are reported only for patches with a status of `Missing` or `Failed`. |

### PatchComplianceDataState

- Kind: enum

| Value | Description |
|---|---|
| `INSTALLED` |  |
| `INSTALLED_OTHER` |  |
| `INSTALLED_PENDING_REBOOT` |  |
| `INSTALLED_REJECTED` |  |
| `MISSING` |  |
| `NOT_APPLICABLE` |  |
| `FAILED` |  |
| `AVAILABLE_SECURITY_UPDATE` |  |

### PatchComplianceLevel

- Kind: enum

| Value | Description |
|---|---|
| `CRITICAL` |  |
| `HIGH` |  |
| `MEDIUM` |  |
| `LOW` |  |
| `INFORMATIONAL` |  |
| `UNSPECIFIED` |  |

### PatchComplianceStatus

- Kind: enum

| Value | Description |
|---|---|
| `COMPLIANT` |  |
| `NON_COMPLIANT` |  |

### PatchDeploymentStatus

- Kind: enum

| Value | Description |
|---|---|
| `APPROVED` |  |
| `PENDING_APPROVAL` |  |
| `EXPLICIT_APPROVED` |  |
| `EXPLICIT_REJECTED` |  |

### PatchFilter

- Kind: structure
- Defines which patches should be included in a patch baseline.<br>A patch filter consists of a key and a set of values. The filter key is a patch property. For example, the available filter keys for `WINDOWS` are `PATCH_SET`, `PRODUCT`, `PRODUCT_FAMILY`, `CLASSIFICATION`, and `MSRC_SEVERITY`.<br>The filter values define a matching criterion for the patch property indicated by the key. For example, if the filter key is `PRODUCT` and the filter values are `["Office 2013", "Office 2016"]`, then the filter accepts all patches where product name is either "Office 2013" or "Office 2016". The filter values can be exact values for the patch property given as a key, or a wildcard (\*), which matches all values.<br>You can view lists of valid values for the patch properties by running the `DescribePatchProperties` command. For information about which patch properties can be used with each major operating system, see DescribePatchProperties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | [PatchFilterKey](shapes-3.md#patchfilterkey) | yes |  | The key for the filter.<br>Run the DescribePatchProperties command to view lists of valid keys for each operating system type. |
| `Values` | list<string> | yes | length 1..20 | The value for the filter key.<br>Run the DescribePatchProperties command to view lists of valid values for each key based on operating system type. |

### PatchFilterGroup

- Kind: structure
- A set of patch filters, typically used for approval rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PatchFilters` | list<[PatchFilter](shapes-3.md#patchfilter)> | yes | length 0..4 | The set of patch filters that make up the group. |

### PatchFilterKey

- Kind: enum

| Value | Description |
|---|---|
| `ARCH` |  |
| `ADVISORY_ID` |  |
| `BUGZILLA_ID` |  |
| `PATCH_SET` |  |
| `PRODUCT` |  |
| `PRODUCT_FAMILY` |  |
| `CLASSIFICATION` |  |
| `CVE_ID` |  |
| `EPOCH` |  |
| `MSRC_SEVERITY` |  |
| `NAME` |  |
| `PATCH_ID` |  |
| `SECTION` |  |
| `PRIORITY` |  |
| `REPOSITORY` |  |
| `RELEASE` |  |
| `SEVERITY` |  |
| `SECURITY` |  |
| `VERSION` |  |

### PatchGroupPatchBaselineMapping

- Kind: structure
- The mapping between a patch group and the patch baseline the patch group is registered with.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PatchGroup` | string | no | length 1..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The name of the patch group registered with the patch baseline. |
| `BaselineIdentity` | [PatchBaselineIdentity](shapes-3.md#patchbaselineidentity) | no |  | The patch baseline the patch group is registered with. |

### PatchOperationType

- Kind: enum

| Value | Description |
|---|---|
| `Scan` |  |
| `Install` |  |

### PatchOrchestratorFilter

- Kind: structure
- Defines a filter used in Patch Manager APIs. Supported filter keys depend on the API operation that includes the filter. Patch Manager API operations that use `PatchOrchestratorFilter` include the following:<br>- DescribeAvailablePatches<br>- DescribeInstancePatches<br>- DescribePatchBaselines<br>- DescribePatchGroups

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | no | length 1..128 | The key for the filter. |
| `Values` | list<string> | no |  | The value for the filter. |

### PatchProperty

- Kind: enum

| Value | Description |
|---|---|
| `PRODUCT` |  |
| `PRODUCT_FAMILY` |  |
| `CLASSIFICATION` |  |
| `MSRC_SEVERITY` |  |
| `PRIORITY` |  |
| `SEVERITY` |  |

### PatchRule

- Kind: structure
- Defines an approval rule for a patch baseline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PatchFilterGroup` | [PatchFilterGroup](shapes-3.md#patchfiltergroup) | yes |  | The patch filter group that defines the criteria for the rule. |
| `ComplianceLevel` | [PatchComplianceLevel](shapes-3.md#patchcompliancelevel) | no |  | A compliance severity level for all approved patches in a patch baseline. |
| `ApproveAfterDays` | integer | no | range 0..360 | The number of days after the release date of each patch matched by the rule that the patch is marked as approved in the patch baseline. For example, a value of `7` means that patches are approved seven days after they are released.<br>Patch Manager evaluates patch release dates using Coordinated Universal Time (UTC). If a patch is released at `2025-11-09T18:00:00Z` and `ApproveAfterDays` is set to `7`, the patch will be approved after `2025-11-16T18:00:00Z`.<br>This parameter is marked as `Required: No`, but your request must include a value for either `ApproveAfterDays` or `ApproveUntilDate`.<br>Not supported for Debian Server or Ubuntu Server.<br>Important:<br>Use caution when setting this value for Windows Server patch baselines. Because patch updates that are replaced by later updates are removed, setting too broad a value for this parameter can result in crucial patches not being installed. For more information, see the Windows Server tab in the topic [How security patches are selected](https://docs.aws.amazon.com/systems-manager/latest/userguide/patch-manager-selecting-patches.html) in the Amazon Web Services Systems Manager User Guide. |
| `ApproveUntilDate` | string | no | length 1..10 | The cutoff date for auto approval of released patches. Any patches released on or before this date are installed automatically.<br>Enter dates in the format `YYYY-MM-DD`. For example, `2025-11-16`.<br>Patch Manager evaluates patch release dates using Coordinated Universal Time (UTC). If you enter the date `2025-11-16`, patches released between `2025-11-16T00:00:00Z` and `2025-11-16T23:59:59Z` will be included in the approval.<br>This parameter is marked as `Required: No`, but your request must include a value for either `ApproveUntilDate` or `ApproveAfterDays`.<br>Not supported for Debian Server or Ubuntu Server.<br>Important:<br>Use caution when setting this value for Windows Server patch baselines. Because patch updates that are replaced by later updates are removed, setting too broad a value for this parameter can result in crucial patches not being installed. For more information, see the Windows Server tab in the topic [How security patches are selected](https://docs.aws.amazon.com/systems-manager/latest/userguide/patch-manager-selecting-patches.html) in the Amazon Web Services Systems Manager User Guide. |
| `EnableNonSecurity` | boolean | no |  | For managed nodes identified by the approval rule filters, enables a patch baseline to apply non-security updates available in the specified repository. The default value is `false`. Applies to Linux managed nodes only. |

### PatchRuleGroup

- Kind: structure
- A set of rules defining the approval rules for a patch baseline.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PatchRules` | list<[PatchRule](shapes-3.md#patchrule)> | yes | length 0..10 | The rules that make up the rule group. |

### PatchSet

- Kind: enum

| Value | Description |
|---|---|
| `OS` |  |
| `APPLICATION` |  |

### PatchSource

- Kind: structure
- Information about the patches to use to update the managed nodes, including target operating systems and source repository. Applies to Linux managed nodes only.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^[a-zA-Z0-9_\-.]{3,50}$` | The name specified to identify the patch source. |
| `Products` | list<string> | yes | length 1..20 | The specific operating system versions a patch repository applies to, such as "Ubuntu16.04", "AmazonLinux2016.09", "RedhatEnterpriseLinux7.2" or "Suse12.7". For lists of supported product values, see PatchFilter. |
| `Configuration` | string | yes | length 1..1024; sensitive | The value of the repo configuration.<br>Example for yum repositories<br>`[main]`<br>`name=MyCustomRepository`<br>`baseurl=https://my-custom-repository`<br>`enabled=1`<br>For information about other options available for your yum repository configuration, see [dnf.conf(5)](https://man7.org/linux/man-pages/man5/dnf.conf.5.html) on the man7.org website.<br>Examples for Ubuntu Server and Debian Server<br>`deb http://security.ubuntu.com/ubuntu jammy main`<br>`deb https://site.example.com/debian distribution component1 component2 component3`<br>Repo information for Ubuntu Server repositories must be specifed in a single line. For more examples and information, see [jammy (5) sources.list.5.gz](https://manpages.ubuntu.com/manpages/jammy/man5/sources.list.5.html) on the Ubuntu Server Manuals website and [sources.list format](https://wiki.debian.org/SourcesList#sources.list_format) on the Debian Wiki. |

### PatchStatus

- Kind: structure
- Information about the approval status of a patch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeploymentStatus` | [PatchDeploymentStatus](shapes-3.md#patchdeploymentstatus) | no |  | The approval status of a patch. |
| `ComplianceLevel` | [PatchComplianceLevel](shapes-3.md#patchcompliancelevel) | no |  | The compliance severity level for a patch. |
| `ApprovalDate` | timestamp | no |  | The date the patch was approved (or will be approved if the status is `PENDING_APPROVAL`). |

### PingStatus

- Kind: enum

| Value | Description |
|---|---|
| `Online` |  |
| `ConnectionLost` |  |
| `Inactive` |  |

### PlatformType

- Kind: enum

| Value | Description |
|---|---|
| `Windows` |  |
| `Linux` |  |
| `MacOS` |  |

### PoliciesLimitExceededException

- Kind: structure (error, client)
- You specified more than the maximum number of allowed policies for the parameter. The maximum is 10.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ProgressCounters

- Kind: structure
- An aggregate of step execution statuses displayed in the Amazon Web Services Systems Manager console for a multi-Region and multi-account Automation execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TotalSteps` | integer | no | model default `0` | The total number of steps run in all specified Amazon Web Services Regions and Amazon Web Services accounts for the current Automation execution. |
| `SuccessSteps` | integer | no | model default `0` | The total number of steps that successfully completed in all specified Amazon Web Services Regions and Amazon Web Services accounts for the current Automation execution. |
| `FailedSteps` | integer | no | model default `0` | The total number of steps that failed to run in all specified Amazon Web Services Regions and Amazon Web Services accounts for the current Automation execution. |
| `CancelledSteps` | integer | no | model default `0` | The total number of steps that the system cancelled in all specified Amazon Web Services Regions and Amazon Web Services accounts for the current Automation execution. |
| `TimedOutSteps` | integer | no | model default `0` | The total number of steps that timed out in all specified Amazon Web Services Regions and Amazon Web Services accounts for the current Automation execution. |

### Provider

- Kind: enum

| Value | Description |
|---|---|
| `Azure` |  |
| `GCP` |  |

### RebootOption

- Kind: enum

| Value | Description |
|---|---|
| `RebootIfNeeded` |  |
| `NoReboot` |  |

### RegistrationMetadataItem

- Kind: structure
- Reserved for internal use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^(?!\s*$).+$` | Reserved for internal use. |
| `Value` | string | yes | length 1..2048; pattern `^(?!\s*$).+$` | Reserved for internal use. |

### RelatedOpsItem

- Kind: structure
- An OpsItems that shares something in common with the current OpsItem. For example, related OpsItems can include OpsItems with similar error messages, impacted resources, or statuses for the impacted resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OpsItemId` | string | yes |  | The ID of an OpsItem related to the current OpsItem. |

### ResolvedTargets

- Kind: structure
- Information about targets that resolved during the Automation execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterValues` | list<string> | no |  | A list of parameter values sent to targets that resolved during the Automation execution. |
| `Truncated` | boolean | no | model default `false` | A boolean value indicating whether the resolved target list is truncated. |

### ResourceComplianceSummaryItem

- Kind: structure
- Compliance summary information for a specific resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComplianceType` | string | no | length 1..100; pattern `^([A-Za-z0-9_\-]\w+\|Custom:[a-zA-Z0-9_\-]\w+)$` | The compliance type. |
| `ResourceType` | string | no | length 1..50 | The resource type. |
| `ResourceId` | string | no | length 1..100 | The resource ID. |
| `Status` | [ComplianceStatus](shapes-1.md#compliancestatus) | no |  | The compliance status for the resource. |
| `OverallSeverity` | [ComplianceSeverity](shapes-1.md#complianceseverity) | no |  | The highest severity item found for the resource. The resource is compliant for this item. |
| `ExecutionSummary` | [ComplianceExecutionSummary](shapes-1.md#complianceexecutionsummary) | no |  | Information about the execution. |
| `CompliantSummary` | [CompliantSummary](shapes-3.md#compliantsummary) | no |  | A list of items that are compliant for the resource. |
| `NonCompliantSummary` | [NonCompliantSummary](shapes-3.md#noncompliantsummary) | no |  | A list of items that aren't compliant for the resource. |

### ResourceDataSyncAlreadyExistsException

- Kind: structure (error, client)
- A sync configuration with the same name already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SyncName` | string | no | length 1..64 |  |

### ResourceDataSyncAwsOrganizationsSource

- Kind: structure
- Information about the `AwsOrganizationsSource` resource data sync source. A sync source of this type can synchronize data from Organizations or, if an Amazon Web Services organization isn't present, from multiple Amazon Web Services Regions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OrganizationSourceType` | string | yes | length 1..64 | If an Amazon Web Services organization is present, this is either `OrganizationalUnits` or `EntireOrganization`. For `OrganizationalUnits`, the data is aggregated from a set of organization units. For `EntireOrganization`, the data is aggregated from the entire Amazon Web Services organization. |
| `OrganizationalUnits` | list<[ResourceDataSyncOrganizationalUnit](shapes-3.md#resourcedatasyncorganizationalunit)> | no | length 1..1000 | The Organizations organization units included in the sync. |

### ResourceDataSyncConflictException

- Kind: structure (error, client)
- Another `UpdateResourceDataSync` request is being processed. Wait a few minutes and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourceDataSyncCountExceededException

- Kind: structure (error, client)
- You have exceeded the allowed maximum sync configurations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourceDataSyncDestinationDataSharing

- Kind: structure
- Synchronize Amazon Web Services Systems Manager Inventory data from multiple Amazon Web Services accounts defined in Organizations to a centralized Amazon S3 bucket. Data is synchronized to individual key prefixes in the central bucket. Each key prefix represents a different Amazon Web Services account ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DestinationDataSharingType` | string | no | length 1..64 | The sharing data type. Only `Organization` is supported. |

### ResourceDataSyncInvalidConfigurationException

- Kind: structure (error, client)
- The specified sync configuration is invalid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourceDataSyncItem

- Kind: structure
- Information about a resource data sync configuration, including its current status and last successful sync.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SyncName` | string | no | length 1..64 | The name of the resource data sync. |
| `SyncType` | string | no | length 1..64 | The type of resource data sync. If `SyncType` is `SyncToDestination`, then the resource data sync synchronizes data to an S3 bucket. If the `SyncType` is `SyncFromSource` then the resource data sync synchronizes data from Organizations or from multiple Amazon Web Services Regions. |
| `SyncSource` | [ResourceDataSyncSourceWithState](shapes-3.md#resourcedatasyncsourcewithstate) | no |  | Information about the source where the data was synchronized. |
| `S3Destination` | [ResourceDataSyncS3Destination](shapes-3.md#resourcedatasyncs3destination) | no |  | Configuration information for the target S3 bucket. |
| `LastSyncTime` | timestamp | no |  | The last time the configuration attempted to sync (UTC). |
| `LastSuccessfulSyncTime` | timestamp | no |  | The last time the sync operations returned a status of `SUCCESSFUL` (UTC). |
| `SyncLastModifiedTime` | timestamp | no |  | The date and time the resource data sync was changed. |
| `LastStatus` | [LastResourceDataSyncStatus](shapes-2.md#lastresourcedatasyncstatus) | no |  | The status reported by the last sync. |
| `SyncCreatedTime` | timestamp | no |  | The date and time the configuration was created (UTC). |
| `LastSyncStatusMessage` | string | no |  | The status message details reported by the last sync. |

### ResourceDataSyncNotFoundException

- Kind: structure (error, client)
- The specified sync name wasn't found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SyncName` | string | no | length 1..64 |  |
| `SyncType` | string | no | length 1..64 |  |
| `Message` | string | no |  |  |

### ResourceDataSyncOrganizationalUnit

- Kind: structure
- The Organizations organizational unit data source for the sync.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OrganizationalUnitId` | string | no | length 1..128; pattern `^ou-[0-9a-z]{4,32}-[a-z0-9]{8,32}$` | The Organizations unit ID data source for the sync. |

### ResourceDataSyncS3Destination

- Kind: structure
- Information about the target S3 bucket for the resource data sync.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketName` | string | yes | length 1..2048 | The name of the S3 bucket where the aggregated data is stored. |
| `Prefix` | string | no | length 1..256 | An Amazon S3 prefix for the bucket. |
| `SyncFormat` | [ResourceDataSyncS3Format](shapes-3.md#resourcedatasyncs3format) | yes |  | A supported sync format. The following format is currently supported: JsonSerDe |
| `Region` | string | yes | length 1..64 | The Amazon Web Services Region with the S3 bucket targeted by the resource data sync. |
| `AWSKMSKeyARN` | string | no | length 1..512; pattern `^arn:` | The ARN of an encryption key for a destination in Amazon S3. Must belong to the same Region as the destination S3 bucket. |
| `DestinationDataSharing` | [ResourceDataSyncDestinationDataSharing](shapes-3.md#resourcedatasyncdestinationdatasharing) | no |  | Enables destination data sharing. By default, this field is `null`. |

### ResourceDataSyncS3Format

- Kind: enum

| Value | Description |
|---|---|
| `JsonSerDe` |  |

### ResourceDataSyncSource

- Kind: structure
- Information about the source of the data included in the resource data sync.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceType` | string | yes | length 1..64 | The type of data source for the resource data sync. `SourceType` is either `AwsOrganizations` (if an organization is present in Organizations) or `SingleAccountMultiRegions`. |
| `AwsOrganizationsSource` | [ResourceDataSyncAwsOrganizationsSource](shapes-3.md#resourcedatasyncawsorganizationssource) | no |  | Information about the `AwsOrganizationsSource` resource data sync source. A sync source of this type can synchronize data from Organizations. |
| `SourceRegions` | list<string> | yes |  | The `SyncSource` Amazon Web Services Regions included in the resource data sync. |
| `IncludeFutureRegions` | boolean | no | model default `false` | Whether to automatically synchronize and aggregate data from new Amazon Web Services Regions when those Regions come online. |
| `EnableAllOpsDataSources` | boolean | no | model default `false` | When you create a resource data sync, if you choose one of the Organizations options, then Systems Manager automatically enables all OpsData sources in the selected Amazon Web Services Regions for all Amazon Web Services accounts in your organization (or in the selected organization units). For more information, see [Setting up Systems Manager Explorer to display data from multiple accounts and Regions](https://docs.aws.amazon.com/systems-manager/latest/userguide/Explorer-resource-data-sync.html) in the Amazon Web Services Systems Manager User Guide. |

### ResourceDataSyncSourceWithState

- Kind: structure
- The data type name for including resource data sync state. There are four sync states:<br>`OrganizationNotExists` (Your organization doesn't exist)<br>`NoPermissions` (The system can't locate the service-linked role. This role is automatically created when a user creates a resource data sync in Amazon Web Services Systems Manager Explorer.)<br>`InvalidOrganizationalUnit` (You specified or selected an invalid unit in the resource data sync configuration.)<br>`TrustedAccessDisabled` (You disabled Systems Manager access in the organization in Organizations.)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceType` | string | no | length 1..64 | The type of data source for the resource data sync. `SourceType` is either `AwsOrganizations` (if an organization is present in Organizations) or `singleAccountMultiRegions`. |
| `AwsOrganizationsSource` | [ResourceDataSyncAwsOrganizationsSource](shapes-3.md#resourcedatasyncawsorganizationssource) | no |  | The field name in `SyncSource` for the `ResourceDataSyncAwsOrganizationsSource` type. |
| `SourceRegions` | list<string> | no |  | The `SyncSource` Amazon Web Services Regions included in the resource data sync. |
| `IncludeFutureRegions` | boolean | no | model default `false` | Whether to automatically synchronize and aggregate data from new Amazon Web Services Regions when those Regions come online. |
| `State` | string | no | length 1..64 | The data type name for including resource data sync state. There are four sync states:<br>`OrganizationNotExists`: Your organization doesn't exist.<br>`NoPermissions`: The system can't locate the service-linked role. This role is automatically created when a user creates a resource data sync in Explorer.<br>`InvalidOrganizationalUnit`: You specified or selected an invalid unit in the resource data sync configuration.<br>`TrustedAccessDisabled`: You disabled Systems Manager access in the organization in Organizations. |
| `EnableAllOpsDataSources` | boolean | no | model default `false` | When you create a resource data sync, if you choose one of the Organizations options, then Systems Manager automatically enables all OpsData sources in the selected Amazon Web Services Regions for all Amazon Web Services accounts in your organization (or in the selected organization units). For more information, see [Setting up Systems Manager Explorer to display data from multiple accounts and Regions](https://docs.aws.amazon.com/systems-manager/latest/userguide/Explorer-resource-data-sync.html) in the Amazon Web Services Systems Manager User Guide. |

### ResourceInUseException

- Kind: structure (error, client)
- Error returned if an attempt is made to delete a patch baseline that is registered for a patch group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourceLimitExceededException

- Kind: structure (error, client)
- Error returned when the caller has exceeded the default resource quotas. For example, too many maintenance windows or patch baselines have been created.<br>For information about resource quotas in Systems Manager, see [Systems Manager service quotas](https://docs.aws.amazon.com/general/latest/gr/ssm.html#limits_ssm) in the Amazon Web Services General Reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourceNotFoundException

- Kind: structure (error, client)
- The specified parameter to be shared could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourcePolicyConflictException

- Kind: structure (error, client)
- The hash provided in the call doesn't match the stored hash. This exception is thrown when trying to update an obsolete policy version or when multiple requests to update a policy are sent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourcePolicyInvalidParameterException

- Kind: structure (error, client)
- One or more parameters specified for the call aren't valid. Verify the parameters and their values and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterNames` | list<string> | no |  |  |
| `Message` | string | no |  |  |

### ResourcePolicyLimitExceededException

- Kind: structure (error, client)
- The PutResourcePolicy API action enforces two limits. A policy can't be greater than 1024 bytes in size. And only one policy can be attached to `OpsItemGroup`. Verify these limits and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Limit` | integer | no | model default `0` |  |
| `LimitType` | string | no |  |  |
| `Message` | string | no |  |  |

### ResourcePolicyNotFoundException

- Kind: structure (error, client)
- No policies with the specified policy ID and hash could be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourceType

- Kind: enum

| Value | Description |
|---|---|
| `ManagedInstance` |  |
| `EC2Instance` |  |

### ResourceTypeForTagging

- Kind: enum

| Value | Description |
|---|---|
| `Document` |  |
| `ManagedInstance` |  |
| `MaintenanceWindow` |  |
| `Parameter` |  |
| `PatchBaseline` |  |
| `OpsItem` |  |
| `OpsMetadata` |  |
| `Automation` |  |
| `Association` |  |
| `CloudConnector` |  |

### ResultAttribute

- Kind: structure
- The inventory item result attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TypeName` | string | yes | length 1..100; pattern `^(AWS\|Custom):.*$` | Name of the inventory item type. Valid value: `AWS:InstanceInformation`. Default Value: `AWS:InstanceInformation`. |

### ReviewInformation

- Kind: structure
- Information about the result of a document review request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ReviewedTime` | timestamp | no |  | The time that the reviewer took action on the document review request. |
| `Status` | [ReviewStatus](shapes-3.md#reviewstatus) | no |  | The current status of the document review request. |
| `Reviewer` | string | no | length 0..50; pattern `^[a-zA-Z0-9_\-.]{1,128}$` | The reviewer assigned to take action on the document review request. |

### ReviewStatus

- Kind: enum

| Value | Description |
|---|---|
| `APPROVED` |  |
| `NOT_REVIEWED` |  |
| `PENDING` |  |
| `REJECTED` |  |

### S3OutputLocation

- Kind: structure
- An S3 bucket where you want to store the results of this request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OutputS3Region` | string | no | length 3..20 | The Amazon Web Services Region of the S3 bucket. |
| `OutputS3BucketName` | string | no | length 3..63 | The name of the S3 bucket. |
| `OutputS3KeyPrefix` | string | no | length 0..500 | The S3 bucket subfolder. |

### S3OutputUrl

- Kind: structure
- A URL for the Amazon Web Services Systems Manager (Systems Manager) bucket where you want to store the results of this request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OutputUrl` | string | no |  | A URL for an S3 bucket where you want to store the results of this request. |

### ScheduledWindowExecution

- Kind: structure
- Information about a scheduled execution for a maintenance window.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WindowId` | string | no | length 20..20; pattern `^mw-[0-9a-f]{17}$` | The ID of the maintenance window to be run. |
| `Name` | string | no | length 3..128; pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The name of the maintenance window to be run. |
| `ExecutionTime` | string | no |  | The time, in ISO-8601 Extended format, that the maintenance window is scheduled to be run. |

### ServiceQuotaExceededException

- Kind: structure (error, client)
- The request exceeds the service quota. Service quotas, also referred to as limits, are the maximum number of service resources or operations for your Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |
| `ResourceId` | string | no |  | The unique ID of the resource referenced in the failed request. |
| `ResourceType` | string | no |  | The resource type of the resource referenced in the failed request. |
| `QuotaCode` | string | yes |  | The quota code recognized by the Amazon Web Services Service Quotas service. |
| `ServiceCode` | string | yes |  | The code for the Amazon Web Services service that owns the quota. |

### ServiceSetting

- Kind: structure
- The service setting data structure.<br>`ServiceSetting` is an account-level setting for an Amazon Web Services service. This setting defines how a user interacts with or uses a service or a feature of a service. For example, if an Amazon Web Services service charges money to the account based on feature or service usage, then the Amazon Web Services service team might create a default setting of "false". This means the user can't use this feature unless they change the setting to "true" and intentionally opt in for a paid feature.<br>Services map a `SettingId` object to a setting value. Amazon Web Services services teams define the default value for a `SettingId`. You can't create a new `SettingId`, but you can overwrite the default value if you have the `ssm:UpdateServiceSetting` permission for the setting. Use the UpdateServiceSetting API operation to change the default setting. Or, use the ResetServiceSetting to change the value back to the original value defined by the Amazon Web Services service team.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SettingId` | string | no | length 1..1000 | The ID of the service setting. |
| `SettingValue` | string | no | length 1..4096 | The value of the service setting. |
| `LastModifiedDate` | timestamp | no |  | The last time the service setting was modified. |
| `LastModifiedUser` | string | no |  | The ARN of the last modified user. This field is populated only if the setting value was overwritten. |
| `ARN` | string | no |  | The ARN of the service setting. |
| `Status` | string | no |  | The status of the service setting. The value can be Default, Customized or PendingUpdate.<br>- Default: The current setting uses a default value provisioned by the Amazon Web Services service team.<br>- Customized: The current setting use a custom value specified by the customer.<br>- PendingUpdate: The current setting uses a default or custom value, but a setting change request is pending approval. |

### ServiceSettingNotFound

- Kind: structure (error, client)
- The specified service setting wasn't found. Either the service name or the setting hasn't been provisioned by the Amazon Web Services service team.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Session

- Kind: structure
- Information about a Session Manager connection to a managed node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SessionId` | string | no | length 1..96 | The ID of the session. |
| `Target` | string | no | length 1..400 | The managed node that the Session Manager session connected to. |
| `Status` | [SessionStatus](shapes-3.md#sessionstatus) | no |  | The status of the session. For example, "Connected" or "Terminated". |
| `StartDate` | timestamp | no |  | The date and time, in ISO-8601 Extended format, when the session began. |
| `EndDate` | timestamp | no |  | The date and time, in ISO-8601 Extended format, when the session was terminated. |
| `DocumentName` | string | no | pattern `^[a-zA-Z0-9_\-.]{3,128}$` | The name of the Session Manager SSM document used to define the parameters and plugin settings for the session. For example, `SSM-SessionManagerRunShell`. |
| `Owner` | string | no | length 1..256 | The ID of the Amazon Web Services user that started the session. |
| `Reason` | string | no | length 1..256; pattern `^.{1,256}$` | The reason for connecting to the instance. |
| `Details` | string | no | length 1..1024 | Reserved for future use. |
| `OutputUrl` | [SessionManagerOutputUrl](shapes-3.md#sessionmanageroutputurl) | no |  | Reserved for future use. |
| `MaxSessionDuration` | string | no | length 1..4; pattern `^([1-9]\|[1-9][0-9]\|[1-9][0-9][0-9]\|1[0-4][0-3][0-9]\|1440)$` | The maximum duration of a session before it terminates. |
| `AccessType` | [AccessType](shapes-1.md#accesstype) | no |  | `Standard` access type is the default for Session Manager sessions. `JustInTime` is the access type for [Just-in-time node access](https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-just-in-time-node-access.html). |

### SessionFilter

- Kind: structure
- Describes a filter for Session Manager information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | [SessionFilterKey](shapes-3.md#sessionfilterkey) | yes |  | The name of the filter. |
| `value` | string | yes | length 1..400 | The filter value. Valid values for each filter key are as follows:<br>- InvokedAfter: Specify a timestamp to limit your results. For example, specify 2024-08-29T00:00:00Z to see sessions that started August 29, 2024, and later.<br>- InvokedBefore: Specify a timestamp to limit your results. For example, specify 2024-08-29T00:00:00Z to see sessions that started before August 29, 2024.<br>- Target: Specify a managed node to which session connections have been made.<br>- Owner: Specify an Amazon Web Services user to see a list of sessions started by that user.<br>- Status: Specify a valid session status to see a list of all sessions with that status. Status values you can specify include:<br>- Connected<br>- Connecting<br>- Disconnected<br>- Terminated<br>- Terminating<br>- Failed<br>- SessionId: Specify a session ID to return details about the session. |

### SessionFilterKey

- Kind: enum

| Value | Description |
|---|---|
| `InvokedAfter` |  |
| `InvokedBefore` |  |
| `Target` |  |
| `Owner` |  |
| `Status` |  |
| `SessionId` |  |
| `AccessType` |  |

### SessionManagerOutputUrl

- Kind: structure
- Reserved for future use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3OutputUrl` | string | no | length 1..2083 | Reserved for future use. |
| `CloudWatchOutputUrl` | string | no | length 1..2083 | Reserved for future use. |

### SessionState

- Kind: enum

| Value | Description |
|---|---|
| `Active` |  |
| `History` |  |

### SessionStatus

- Kind: enum

| Value | Description |
|---|---|
| `Connected` |  |
| `Connecting` |  |
| `Disconnected` |  |
| `Terminated` |  |
| `Terminating` |  |
| `Failed` |  |

### SeveritySummary

- Kind: structure
- The number of managed nodes found for each patch severity level defined in the request filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CriticalCount` | integer | no | model default `0` | The total number of resources or compliance items that have a severity level of `Critical`. Critical severity is determined by the organization that published the compliance items. |
| `HighCount` | integer | no | model default `0` | The total number of resources or compliance items that have a severity level of high. High severity is determined by the organization that published the compliance items. |
| `MediumCount` | integer | no | model default `0` | The total number of resources or compliance items that have a severity level of medium. Medium severity is determined by the organization that published the compliance items. |
| `LowCount` | integer | no | model default `0` | The total number of resources or compliance items that have a severity level of low. Low severity is determined by the organization that published the compliance items. |
| `InformationalCount` | integer | no | model default `0` | The total number of resources or compliance items that have a severity level of informational. Informational severity is determined by the organization that published the compliance items. |
| `UnspecifiedCount` | integer | no | model default `0` | The total number of resources or compliance items that have a severity level of unspecified. Unspecified severity is determined by the organization that published the compliance items. |

### SignalType

- Kind: enum

| Value | Description |
|---|---|
| `Approve` |  |
| `Reject` |  |
| `StartStep` |  |
| `StopStep` |  |
| `Resume` |  |
| `Revoke` |  |

### SourceType

- Kind: enum

| Value | Description |
|---|---|
| `AWS::EC2::Instance` |  |
| `AWS::IoT::Thing` |  |
| `AWS::SSM::ManagedInstance` |  |
| `Microsoft.Compute/virtualMachines` |  |
| `compute.googleapis.com/Instance` |  |

### StatusUnchanged

- Kind: structure (error, client)
- The updated status is the same as the current status.

(no members)

### StepExecutionFilter

- Kind: structure
- A filter to limit the amount of step execution information returned by the call.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | [StepExecutionFilterKey](shapes-3.md#stepexecutionfilterkey) | yes |  | One or more keys to limit the results. |
| `Values` | list<string> | yes | length 1..10 | The values of the filter key. |

### StepExecutionFilterKey

- Kind: enum

| Value | Description |
|---|---|
| `StartTimeBefore` |  |
| `StartTimeAfter` |  |
| `StepExecutionStatus` |  |
| `StepExecutionId` |  |
| `StepName` |  |
| `Action` |  |
| `ParentStepExecutionId` |  |
| `ParentStepIteration` |  |
| `ParentStepIteratorValue` |  |

### StopType

- Kind: enum

| Value | Description |
|---|---|
| `Complete` |  |
| `Cancel` |  |

### SubTypeCountLimitExceededException

- Kind: structure (error, client)
- The sub-type count exceeded the limit for the inventory type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ssm/service/2014-11-06/ssm-2014-11-06.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Mentions deprecation: members of the data type `InstanceInformation`: the model description of `PingStatus` says "The status Inactive has been deprecated and is no longer in use." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Deprecated: the model description of the data type `ParametersFilter` says "This data type is deprecated. Instead, use ParameterStringFilter.".

## Related

- [README](README.md)
