---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudformation/service/2010-05-15/cloudformation-2010-05-15.json
---

# AWS CloudFormation data types (cloudformation) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `cloudformation`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudformation/service/2010-05-15/cloudformation-2010-05-15.json#L14631-L14644 (shape `StackInstanceComprehensiveStatus`, lines 14631-14644 of the model file, verbatim):

```json
    "com.amazonaws.cloudformation#StackInstanceComprehensiveStatus": {
      "type": "structure",
      "members": {
        "DetailedStatus": {
          "target": "com.amazonaws.cloudformation#StackInstanceDetailedStatus",
          "traits": {
            "smithy.api#documentation": "<ul>\n            <li>\n               <p>\n                  <code>CANCELLED</code>: The operation in the specified account and Region has been\n     canceled. This is either because a user has stopped the StackSet operation, or because the\n     failure tolerance of the StackSet operation has been exceeded.</p>\n            </li>\n            <li>\n               <p>\n                  <code>FAILED</code>: The operation in the specified account and Region failed. If the\n     StackSet operation fails in enough accounts within a Region, the failure tolerance for the\n     StackSet operation as a whole might be exceeded.</p>\n            </li>\n            <li>\n               <p>\n                  <code>FAILED_IMPORT</code>: The import of the stack instance in the specified account and\n     Region failed and left the stack in an unstable state. Once the issues causing the failure are\n     fixed, the import operation can be retried. If enough StackSet operations fail in enough\n     accounts within a Region, the failure tolerance for the StackSet operation as a whole might be\n     exceeded.</p>\n            </li>\n            <li>\n               <p>\n                  <code>INOPERABLE</code>: A <code>DeleteStackInstances</code> operation has failed and left\n     the stack in an unstable state. Stacks in this state are excluded from further\n      <code>UpdateStackSet</code> operations. You might need to perform a\n      <code>DeleteStackInstances</code> operation, with <code>RetainStacks</code> set to\n      <code>true</code>, to delete the stack instance, and then delete the stack manually.</p>\n            </li>\n            <li>\n               <p>\n                  <code>PENDING</code>: The operation in the specified account and Region has yet to\n     start.</p>\n            </li>\n            <li>\n               <p>\n                  <code>RUNNING</code>: The operation in the specified account and Region is currently in\n     progress.</p>\n            </li>\n            <li>\n               <p>\n                  <code>SKIPPED_SUSPENDED_ACCOUNT</code>: The operation in the specified account and Region\n     has been skipped because the account was suspended at the time of the operation.</p>\n            </li>\n            <li>\n               <p>\n                  <code>SUCCEEDED</code>: The operation in the specified account and Region completed\n     successfully.</p>\n            </li>\n         </ul>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The detailed status of the stack instance.</p>"
      }
    },
```

## Options / Props

### ScanType

- Kind: enum

| Value | Description |
|---|---|
| `FULL` |  |
| `PARTIAL` |  |

### ScannedResource

- Kind: structure
- A scanned resource returned by `ListResourceScanResources` or `ListResourceScanRelatedResources`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | string | no | length 1..256 | The type of the resource, such as `AWS::DynamoDB::Table`. For the list of supported resources, see [Resource type support for imports and drift detection](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resource-import-supported-resources.html) In the CloudFormation User Guide |
| `ResourceIdentifier` | map<string, string> | no |  | A list of up to 256 key-value pairs that identifies for the scanned resource. The key is the name of one of the primary identifiers for the resource. (Primary identifiers are specified in the `primaryIdentifier` list in the resource schema.) The value is the value of that primary identifier. For example, for a `AWS::DynamoDB::Table` resource, the primary identifiers is `TableName` so the key-value pair could be `"TableName": "MyDDBTable"`. For more information, see [primaryIdentifier](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-schema.html#schema-properties-primaryidentifier) in the CloudFormation Command Line Interface (CLI) User Guide. |
| `ManagedByStack` | boolean | no |  | If `true`, the resource is managed by a CloudFormation stack. |

### ScannedResourceIdentifier

- Kind: structure
- Identifies a scanned resource. This is used with the `ListResourceScanRelatedResources` API action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceType` | string | yes | length 1..256 | The type of the resource, such as `AWS::DynamoDB::Table`. For the list of supported resources, see [Resource type support for imports and drift detection](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resource-import-supported-resources.html) In the CloudFormation User Guide. |
| `ResourceIdentifier` | map<string, string> | yes |  | A list of up to 256 key-value pairs that identifies the scanned resource. The key is the name of one of the primary identifiers for the resource. (Primary identifiers are specified in the `primaryIdentifier` list in the resource schema.) The value is the value of that primary identifier. For example, for a `AWS::DynamoDB::Table` resource, the primary identifiers is `TableName` so the key-value pair could be `"TableName": "MyDDBTable"`. For more information, see [primaryIdentifier](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-schema.html#schema-properties-primaryidentifier) in the CloudFormation Command Line Interface (CLI) User Guide. |

### Stack

- Kind: structure
- The `Stack` data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackId` | string | no |  | Unique identifier of the stack. |
| `StackName` | string | yes |  | The name associated with the stack. |
| `ChangeSetId` | string | no | length 1..; pattern `^arn:[-a-zA-Z0-9:/]*$` | The unique ID of the change set. |
| `Description` | string | no | length 1..1024 | A user-defined description associated with the stack. |
| `Parameters` | list<[Parameter](shapes-1.md#parameter)> | no |  | A list of `Parameter` structures. |
| `CreationTime` | timestamp | yes |  | The time at which the stack was created. |
| `DeletionTime` | timestamp | no |  | The time the stack was deleted. |
| `LastUpdatedTime` | timestamp | no |  | The time the stack was last updated. This field will only be returned if the stack has been updated at least once. |
| `RollbackConfiguration` | [RollbackConfiguration](shapes-1.md#rollbackconfiguration) | no |  | The rollback triggers for CloudFormation to monitor during stack creation and updating operations, and for the specified monitoring period afterwards. |
| `StackStatus` | [StackStatus](shapes-2.md#stackstatus) | yes |  | Current status of the stack. |
| `StackStatusReason` | string | no |  | Success/failure message associated with the stack status. |
| `DisableRollback` | boolean | no |  | Boolean to enable or disable rollback on stack creation failures:<br>- `true`: disable rollback.<br>- `false`: enable rollback. |
| `DeploymentConfig` | [DeploymentConfig](shapes-1.md#deploymentconfig) | no |  | The deployment configuration for the stack, including the deployment mode used for stack operations. |
| `NotificationARNs` | list<string> | no | length 0..5 | Amazon SNS topic Amazon Resource Names (ARNs) to which stack related events are published. |
| `TimeoutInMinutes` | integer | no | range 1.. | The amount of time within which stack creation should complete. |
| `Capabilities` | list<[Capability](shapes-1.md#capability)> | no |  | The capabilities allowed in the stack. |
| `Outputs` | list<[Output](shapes-1.md#output)> | no |  | A list of output structures. |
| `RoleARN` | string | no | length 20..2048 | The Amazon Resource Name (ARN) of an IAM role that's associated with the stack. During a stack operation, CloudFormation uses this role's credentials to make calls on your behalf. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 0..50 | A list of `Tag`s that specify information about the stack. |
| `EnableTerminationProtection` | boolean | no |  | Whether termination protection is enabled for the stack.<br>For [nested stacks](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-nested-stacks.html), termination protection is set on the root stack and can't be changed directly on the nested stack. For more information, see [Protect a CloudFormation stack from being deleted](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-protect-stacks.html) in the CloudFormation User Guide. |
| `ParentId` | string | no |  | For nested stacks, the stack ID of the direct parent of this stack. For the first level of nested stacks, the root stack is also the parent stack.<br>For more information, see [Nested stacks](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-nested-stacks.html) in the CloudFormation User Guide. |
| `RootId` | string | no |  | For nested stacks, the stack ID of the top-level stack to which the nested stack ultimately belongs.<br>For more information, see [Nested stacks](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-nested-stacks.html) in the CloudFormation User Guide. |
| `DriftInformation` | [StackDriftInformation](shapes-2.md#stackdriftinformation) | no |  | Information about whether a stack's actual configuration differs, or has drifted, from its expected configuration, as defined in the stack template and any values specified as template parameters. For more information, see [Detect unmanaged configuration changes to stacks and resources with drift detection](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-stack-drift.html). |
| `RetainExceptOnCreate` | boolean | no |  | When set to `true`, newly created resources are deleted when the operation rolls back. This includes newly created resources marked with a deletion policy of `Retain`.<br>Default: `false` |
| `DeletionMode` | [DeletionMode](shapes-1.md#deletionmode) | no |  | Specifies the deletion mode for the stack. Possible values are:<br>- `STANDARD` - Use the standard behavior. Specifying this value is the same as not specifying this parameter.<br>- `FORCE_DELETE_STACK` - Delete the stack if it's stuck in a `DELETE_FAILED` state due to resource deletion failure. |
| `DetailedStatus` | [DetailedStatus](shapes-1.md#detailedstatus) | no |  | The detailed status of the resource or stack. If `CONFIGURATION_COMPLETE` is present, the resource or resource configuration phase has completed and the stabilization of the resources is in progress. The StackSets `CONFIGURATION_COMPLETE` when all of the resources in the stack have reached that event. For more information, see [Understand CloudFormation stack creation events](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stack-resource-configuration-complete.html) in the CloudFormation User Guide. |
| `LastOperations` | list<[OperationEntry](shapes-1.md#operationentry)> | no |  | Information about the most recent operations performed on this stack. |
| `AliasName` | string | no | length 1..128 | The alias assigned to the stack, if one has been set. An alias is an alternative name that can be used in place of the stack name in any CloudFormation API call that accepts the `StackName` parameter. |

### StackDefinition

- Kind: structure
- Describes the stack and the template used by the stack.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackName` | string | no |  | The name associated with the stack. |
| `TemplateBody` | string | no | length 1.. | The file path for the stack template file. |
| `TemplateURL` | string | no | length 1..5120 | The desired final state of the stack template. |

### StackDriftDetectionStatus

- Kind: enum

| Value | Description |
|---|---|
| `DETECTION_IN_PROGRESS` |  |
| `DETECTION_FAILED` |  |
| `DETECTION_COMPLETE` |  |

### StackDriftInformation

- Kind: structure
- Contains information about whether the stack's actual configuration differs, or has drifted, from its expected configuration, as defined in the stack template and any values specified as template parameters. A stack is considered to have drifted if one or more of its resources have drifted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackDriftStatus` | [StackDriftStatus](shapes-2.md#stackdriftstatus) | yes |  | Status of the stack's actual configuration compared to its expected template configuration.<br>- `DRIFTED`: The stack differs from its expected template configuration. A stack is considered to have drifted if one or more of its resources have drifted.<br>- `NOT_CHECKED`: CloudFormation hasn't checked if the stack differs from its expected template configuration.<br>- `IN_SYNC`: The stack's actual configuration matches its expected template configuration.<br>- `UNKNOWN`: CloudFormation could not run drift detection for a resource in the stack. |
| `LastCheckTimestamp` | timestamp | no |  | Most recent time when a drift detection operation was initiated on the stack, or any of its individual resources that support drift detection. |

### StackDriftInformationSummary

- Kind: structure
- Contains information about whether the stack's actual configuration differs, or has drifted, from its expected configuration, as defined in the stack template and any values specified as template parameters. A stack is considered to have drifted if one or more of its resources have drifted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackDriftStatus` | [StackDriftStatus](shapes-2.md#stackdriftstatus) | yes |  | Status of the stack's actual configuration compared to its expected template configuration.<br>- `DRIFTED`: The stack differs from its expected template configuration. A stack is considered to have drifted if one or more of its resources have drifted.<br>- `NOT_CHECKED`: CloudFormation hasn't checked if the stack differs from its expected template configuration.<br>- `IN_SYNC`: The stack's actual configuration matches its expected template configuration.<br>- `UNKNOWN`: CloudFormation could not run drift detection for a resource in the stack. |
| `LastCheckTimestamp` | timestamp | no |  | Most recent time when a drift detection operation was initiated on the stack, or any of its individual resources that support drift detection. |

### StackDriftStatus

- Kind: enum

| Value | Description |
|---|---|
| `DRIFTED` |  |
| `IN_SYNC` |  |
| `UNKNOWN` |  |
| `NOT_CHECKED` |  |

### StackEvent

- Kind: structure
- The `StackEvent` data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackId` | string | yes |  | The unique ID name of the instance of the stack. |
| `EventId` | string | yes |  | The unique identifier of this event. |
| `StackName` | string | yes |  | The name associated with a stack. |
| `OperationId` | string | no |  | The unique identifier of the operation that generated this stack event. |
| `LogicalResourceId` | string | no |  | The logical name of the resource specified in the template. |
| `PhysicalResourceId` | string | no |  | The name or unique identifier associated with the physical instance of the resource. |
| `ResourceType` | string | no | length 1..256 | Type of resource. For more information, see [Amazon Web Services resource and property types reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-template-resource-type-ref.html) in the CloudFormation User Guide. |
| `Timestamp` | timestamp | yes |  | Time the status was updated. |
| `ResourceStatus` | [ResourceStatus](shapes-1.md#resourcestatus) | no |  | Current status of the resource. |
| `ResourceStatusReason` | string | no |  | Success/failure message associated with the resource. |
| `ResourceProperties` | string | no |  | BLOB of the properties used to create the resource. |
| `ClientRequestToken` | string | no | length 1..128; pattern `^[a-zA-Z0-9][-a-zA-Z0-9]*$` | The token passed to the operation that generated this event.<br>All events triggered by a given stack operation are assigned the same client request token, which you can use to track operations. For example, if you execute a `CreateStack` operation with the token `token1`, then all the `StackEvents` generated by that operation will have `ClientRequestToken` set as `token1`.<br>In the console, stack operations display the client request token on the Events tab. Stack operations that are initiated from the console use the token format Console-StackOperation-ID, which helps you easily identify the stack operation . For example, if you create a stack using the console, each stack event would be assigned the same token in the following format: `Console-CreateStack-7f59c3cf-00d2-40c7-b2ff-e75db0987002`. |
| `HookType` | string | no | length 1..255 | The name of the Hook. |
| `HookStatus` | [HookStatus](shapes-1.md#hookstatus) | no |  | Provides the status of the change set Hook. |
| `HookStatusReason` | string | no | length 1..1024 | Provides the reason for the Hook status. |
| `HookInvocationPoint` | [HookInvocationPoint](shapes-1.md#hookinvocationpoint) | no |  | The specific point in the provisioning process where the Hook is invoked. |
| `HookInvocationId` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier of the Hook invocation. |
| `HookFailureMode` | [HookFailureMode](shapes-1.md#hookfailuremode) | no |  | Specify the Hook failure mode for non-compliant resources in the followings ways.<br>- `FAIL` Stops provisioning resources.<br>- `WARN` Allows provisioning to continue with a warning message. |
| `DetailedStatus` | [DetailedStatus](shapes-1.md#detailedstatus) | no |  | An optional field that contains information about the detailed status of the stack event.<br>- `CONFIGURATION_COMPLETE` - all of the resources in the stack have reached that event. For more information, see [Understand CloudFormation stack creation events](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stack-resource-configuration-complete.html) in the CloudFormation User Guide.<br>- `VALIDATION_FAILED` - template validation failed because of invalid properties in the template. The `ResourceStatusReason` field shows what properties are defined incorrectly. |

### StackInstance

- Kind: structure
- A CloudFormation stack, in a specific account and Region, that's part of a StackSet operation. A stack instance is a reference to an attempted or actual stack in a given account within a given Region. A stack instance can exist without a stack—for example, if the stack couldn't be created for some reason. A stack instance is associated with only one StackSet. Each stack instance contains the ID of its associated StackSet, in addition to the ID of the actual stack and the stack status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackSetId` | string | no |  | The name or unique ID of the StackSet that the stack instance is associated with. |
| `Region` | string | no | pattern `^[a-zA-Z0-9-]{1,128}$` | The name of the Amazon Web Services Region that the stack instance is associated with. |
| `Account` | string | no | pattern `^[0-9]{12}$` | [Self-managed permissions] The name of the Amazon Web Services account that the stack instance is associated with. |
| `StackId` | string | no |  | The ID of the stack instance. |
| `ParameterOverrides` | list<[Parameter](shapes-1.md#parameter)> | no |  | A list of parameters from the StackSet template whose values have been overridden in this stack instance. |
| `Status` | [StackInstanceStatus](shapes-2.md#stackinstancestatus) | no |  | The status of the stack instance, in terms of its synchronization with its associated stack set.<br>- `INOPERABLE`: A `DeleteStackInstances` operation has failed and left the stack in an unstable state. Stacks in this state are excluded from further `UpdateStackSet` operations. You might need to perform a `DeleteStackInstances` operation, with `RetainStacks` set to `true`, to delete the stack instance, and then delete the stack manually. `INOPERABLE` can be returned here when the cause is a failed import. If it's due to a failed import, the operation can be retried once the failures are fixed. To see if this is due to a failed import, look at the `DetailedStatus` member in the `StackInstanceSummary` member that is a peer to this `Status` member.<br>- `OUTDATED`: The stack isn't currently up to date with the StackSet because:<br>- The associated stack failed during a `CreateStackSet` or `UpdateStackSet` operation.<br>- The stack was part of a `CreateStackSet` or `UpdateStackSet` operation that failed or was stopped before the stack was created or updated.<br>- `CURRENT`: The stack is currently up to date with the StackSet. |
| `StackInstanceStatus` | [StackInstanceComprehensiveStatus](shapes-2.md#stackinstancecomprehensivestatus) | no |  | The detailed status of the stack instance. |
| `StatusReason` | string | no |  | The explanation for the specific status code that's assigned to this stack instance. |
| `OrganizationalUnitId` | string | no | pattern `^(ou-[a-z0-9]{4,32}-[a-z0-9]{8,32}\|r-[a-z0-9]{4,32})$` | [Service-managed permissions] The organization root ID or organizational unit (OU) IDs that you specified for [DeploymentTargets](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_DeploymentTargets.html). |
| `DriftStatus` | [StackDriftStatus](shapes-2.md#stackdriftstatus) | no |  | Status of the stack instance's actual configuration compared to the expected template and parameter configuration of the StackSet it belongs to.<br>- `DRIFTED`: The stack differs from the expected template and parameter configuration of the StackSet it belongs to. A stack instance is considered to have drifted if one or more of the resources in the associated stack have drifted.<br>- `NOT_CHECKED`: CloudFormation hasn't checked if the stack instance differs from its expected StackSet configuration.<br>- `IN_SYNC`: The stack instance's actual configuration matches its expected StackSset configuration.<br>- `UNKNOWN`: This value is reserved for future use. |
| `LastDriftCheckTimestamp` | timestamp | no |  | Most recent time when CloudFormation performed a drift detection operation on the stack instance. This value will be `NULL` for any stack instance that drift detection hasn't yet been performed on. |
| `LastOperationId` | string | no | length 1..128; pattern `^[a-zA-Z0-9][-a-zA-Z0-9]*$` | The last unique ID of a StackSet operation performed on a stack instance. |

### StackInstanceComprehensiveStatus

- Kind: structure
- The detailed status of the stack instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DetailedStatus` | [StackInstanceDetailedStatus](shapes-2.md#stackinstancedetailedstatus) | no |  | - `CANCELLED`: The operation in the specified account and Region has been canceled. This is either because a user has stopped the StackSet operation, or because the failure tolerance of the StackSet operation has been exceeded.<br>- `FAILED`: The operation in the specified account and Region failed. If the StackSet operation fails in enough accounts within a Region, the failure tolerance for the StackSet operation as a whole might be exceeded.<br>- `FAILED_IMPORT`: The import of the stack instance in the specified account and Region failed and left the stack in an unstable state. Once the issues causing the failure are fixed, the import operation can be retried. If enough StackSet operations fail in enough accounts within a Region, the failure tolerance for the StackSet operation as a whole might be exceeded.<br>- `INOPERABLE`: A `DeleteStackInstances` operation has failed and left the stack in an unstable state. Stacks in this state are excluded from further `UpdateStackSet` operations. You might need to perform a `DeleteStackInstances` operation, with `RetainStacks` set to `true`, to delete the stack instance, and then delete the stack manually.<br>- `PENDING`: The operation in the specified account and Region has yet to start.<br>- `RUNNING`: The operation in the specified account and Region is currently in progress.<br>- `SKIPPED_SUSPENDED_ACCOUNT`: The operation in the specified account and Region has been skipped because the account was suspended at the time of the operation.<br>- `SUCCEEDED`: The operation in the specified account and Region completed successfully. |

### StackInstanceDetailedStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `RUNNING` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |
| `CANCELLED` |  |
| `INOPERABLE` |  |
| `SKIPPED_SUSPENDED_ACCOUNT` |  |
| `FAILED_IMPORT` |  |

### StackInstanceFilter

- Kind: structure
- The filter to apply to stack instances

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | [StackInstanceFilterName](shapes-2.md#stackinstancefiltername) | no |  | The type of filter to apply. |
| `Values` | string | no | length 1..128; pattern `^\S{1,128}$` | The status to filter by. |

### StackInstanceFilterName

- Kind: enum

| Value | Description |
|---|---|
| `DETAILED_STATUS` |  |
| `LAST_OPERATION_ID` |  |
| `DRIFT_STATUS` |  |

### StackInstanceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified stack instance doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..255 |  |

### StackInstanceResourceDriftsSummary

- Kind: structure
- The structure containing summary information about resource drifts for a stack instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackId` | string | yes |  | The ID of the stack instance. |
| `LogicalResourceId` | string | yes |  | The logical name of the resource specified in the template. |
| `PhysicalResourceId` | string | no |  | The name or unique identifier that corresponds to a physical instance ID of a resource supported by CloudFormation. |
| `PhysicalResourceIdContext` | list<[PhysicalResourceIdContextKeyValuePair](shapes-1.md#physicalresourceidcontextkeyvaluepair)> | no | length 0..5 | Context information that enables CloudFormation to uniquely identify a resource. CloudFormation uses context key-value pairs in cases where a resource's logical and physical IDs aren't enough to uniquely identify that resource. Each context key-value pair specifies a unique resource that contains the targeted resource. |
| `ResourceType` | string | yes | length 1..256 | Type of resource. For more information, see [Amazon Web Services resource and property types reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-template-resource-type-ref.html) in the CloudFormation User Guide. |
| `PropertyDifferences` | list<[PropertyDifference](shapes-1.md#propertydifference)> | no |  | Status of the actual configuration of the resource compared to its expected configuration. These will be present only for resources whose `StackInstanceResourceDriftStatus` is `MODIFIED`. |
| `StackResourceDriftStatus` | [StackResourceDriftStatus](shapes-2.md#stackresourcedriftstatus) | yes |  | The drift status of the resource in a stack instance.<br>- `DELETED`: The resource differs from its expected template configuration in that the resource has been deleted.<br>- `MODIFIED`: One or more resource properties differ from their expected template values.<br>- `IN_SYNC`: The resource's actual configuration matches its expected template configuration.<br>- `NOT_CHECKED`: CloudFormation doesn't currently return this value. |
| `Timestamp` | timestamp | yes |  | Time at which the stack instance drift detection operation was initiated. |

### StackInstanceStatus

- Kind: enum

| Value | Description |
|---|---|
| `CURRENT` |  |
| `OUTDATED` |  |
| `INOPERABLE` |  |

### StackInstanceSummary

- Kind: structure
- The structure that contains summary information about a stack instance.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackSetId` | string | no |  | The name or unique ID of the StackSet that the stack instance is associated with. |
| `Region` | string | no | pattern `^[a-zA-Z0-9-]{1,128}$` | The name of the Amazon Web Services Region that the stack instance is associated with. |
| `Account` | string | no | pattern `^[0-9]{12}$` | [Self-managed permissions] The name of the Amazon Web Services account that the stack instance is associated with. |
| `StackId` | string | no |  | The ID of the stack instance. |
| `Status` | [StackInstanceStatus](shapes-2.md#stackinstancestatus) | no |  | The status of the stack instance, in terms of its synchronization with its associated stack set.<br>- `INOPERABLE`: A `DeleteStackInstances` operation has failed and left the stack in an unstable state. Stacks in this state are excluded from further `UpdateStackSet` operations. You might need to perform a `DeleteStackInstances` operation, with `RetainStacks` set to `true`, to delete the stack instance, and then delete the stack manually. `INOPERABLE` can be returned here when the cause is a failed import. If it's due to a failed import, the operation can be retried once the failures are fixed. To see if this is due to a failed import, call the DescribeStackInstance API operation, look at the `DetailedStatus` member returned in the `StackInstanceSummary` member.<br>- `OUTDATED`: The stack isn't currently up to date with the StackSet because:<br>- The associated stack failed during a `CreateStackSet` or `UpdateStackSet` operation.<br>- The stack was part of a `CreateStackSet` or `UpdateStackSet` operation that failed or was stopped before the stack was created or updated.<br>- `CURRENT`: The stack is currently up to date with the StackSet. |
| `StatusReason` | string | no |  | The explanation for the specific status code assigned to this stack instance. |
| `StackInstanceStatus` | [StackInstanceComprehensiveStatus](shapes-2.md#stackinstancecomprehensivestatus) | no |  | The detailed status of the stack instance. |
| `OrganizationalUnitId` | string | no | pattern `^(ou-[a-z0-9]{4,32}-[a-z0-9]{8,32}\|r-[a-z0-9]{4,32})$` | [Service-managed permissions] The organization root ID or organizational unit (OU) IDs that you specified for [DeploymentTargets](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_DeploymentTargets.html). |
| `DriftStatus` | [StackDriftStatus](shapes-2.md#stackdriftstatus) | no |  | Status of the stack instance's actual configuration compared to the expected template and parameter configuration of the StackSet it belongs to.<br>- `DRIFTED`: The stack differs from the expected template and parameter configuration of the StackSet it belongs to. A stack instance is considered to have drifted if one or more of the resources in the associated stack have drifted.<br>- `NOT_CHECKED`: CloudFormation hasn't checked if the stack instance differs from its expected StackSet configuration.<br>- `IN_SYNC`: The stack instance's actual configuration matches its expected StackSet configuration.<br>- `UNKNOWN`: This value is reserved for future use. |
| `LastDriftCheckTimestamp` | timestamp | no |  | Most recent time when CloudFormation performed a drift detection operation on the stack instance. This value will be `NULL` for any stack instance that drift detection hasn't yet been performed on. |
| `LastOperationId` | string | no | length 1..128; pattern `^[a-zA-Z0-9][-a-zA-Z0-9]*$` | The last unique ID of a StackSet operation performed on a stack instance. |

### StackInstancesDeployment

- Kind: structure
- Provides visibility into the stack instances deployment stage of a StackSet operation, including per-stack-instance progress counts and a completion percentage. For service-managed operations that provision roles, this stage begins after role provisioning finishes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [StageStatus](shapes-2.md#stagestatus) | no |  | The status of the stack instances deployment stage can be one of the following values:<br>- `NOT_APPLICABLE`: The operation does not deploy stack instances, such as a drift detection operation.<br>- `NOT_STARTED`: Stack instances deployment has not started. The operation is still provisioning roles, has not begun, or failed before this stage was reached.<br>- `IN_PROGRESS`: At least one stack instance has started deploying.<br>- `SUCCEEDED`: Deployment finished and succeeded for all stack instances that were not skipped.<br>- `PARTIAL_SUCCESS`: Deployment finished with a mix of succeeded, failed, and canceled stack instances.<br>- `FAILED`: Deployment finished and every stack instance that was not skipped failed or was canceled. |
| `SucceededStackInstancesCount` | integer | no | range 0.. | The number of stack instances that deployed successfully. |
| `FailedStackInstancesCount` | integer | no | range 0.. | The number of stack instances that failed to deploy. |
| `CompletedStackInstancesCount` | integer | no | range 0.. | The number of stack instances that have reached a final state. This count includes stack instances that succeeded, failed, were skipped, or were canceled. |
| `PendingStackInstancesCount` | integer | no | range 0.. | The number of stack instances that have not reached a final state. This is the total number of stack instances minus the completed count. |
| `CancelledStackInstancesCount` | integer | no | range 0.. | The number of stack instances that were canceled because the operation exceeded its failure tolerance or was stopped. |
| `SkippedStackInstancesCount` | integer | no | range 0.. | The number of stack instances that were skipped because role provisioning failed for their target account. |
| `PercentageCompleted` | double | no | range 0..100 | The percentage of stack instances that have reached a final state. |

### StackNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified stack ARN doesn't exist or stack doesn't exist corresponding to the ARN in input.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..255 |  |

### StackRefactorAction

- Kind: structure
- Describes the stack and the action that CloudFormation will perform on it if you execute the stack refactor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Action` | [StackRefactorActionType](shapes-2.md#stackrefactoractiontype) | no |  | The action that CloudFormation takes on the stack. |
| `Entity` | [StackRefactorActionEntity](shapes-2.md#stackrefactoractionentity) | no |  | The type that will be evaluated in the `StackRefactorAction`. The following are potential `Entity` types:<br>- `Stack`<br>- `Resource` |
| `PhysicalResourceId` | string | no |  | The name or unique identifier associated with the physical instance of the resource. |
| `ResourceIdentifier` | string | no |  | A key-value pair that identifies the target resource. The key is an identifier property (for example, `BucketName` for `AWS::S3::Bucket` resources) and the value is the actual property value (for example, `MyS3Bucket`). |
| `Description` | string | no | length 1..1024 | A description to help you identify the refactor. |
| `Detection` | [StackRefactorDetection](shapes-2.md#stackrefactordetection) | no |  | The detection type is one of the following:<br>- Auto: CloudFormation figured out the mapping on its own.<br>- Manual: The customer provided the mapping in the `ResourceMapping` parameter. |
| `DetectionReason` | string | no |  | The description of the detection type. |
| `TagResources` | list<[Tag](shapes-2.md#tag)> | no |  | Assigns one or more tags to specified resources. |
| `UntagResources` | list<string> | no |  | Removes one or more tags to specified resources. |
| `ResourceMapping` | [ResourceMapping](shapes-1.md#resourcemapping) | no |  | The mapping for the stack resource `Source` and stack resource `Destination`. |

### StackRefactorActionEntity

- Kind: enum

| Value | Description |
|---|---|
| `RESOURCE` |  |
| `STACK` |  |

### StackRefactorActionType

- Kind: enum

| Value | Description |
|---|---|
| `MOVE` |  |
| `CREATE` |  |

### StackRefactorDetection

- Kind: enum

| Value | Description |
|---|---|
| `AUTO` |  |
| `MANUAL` |  |

### StackRefactorExecutionStatus

- Kind: enum

| Value | Description |
|---|---|
| `UNAVAILABLE` |  |
| `AVAILABLE` |  |
| `OBSOLETE` |  |
| `EXECUTE_IN_PROGRESS` |  |
| `EXECUTE_COMPLETE` |  |
| `EXECUTE_FAILED` |  |
| `ROLLBACK_IN_PROGRESS` |  |
| `ROLLBACK_COMPLETE` |  |
| `ROLLBACK_FAILED` |  |

### StackRefactorNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified stack refactor can't be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..255 |  |

### StackRefactorStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_IN_PROGRESS` |  |
| `CREATE_COMPLETE` |  |
| `CREATE_FAILED` |  |
| `DELETE_IN_PROGRESS` |  |
| `DELETE_COMPLETE` |  |
| `DELETE_FAILED` |  |

### StackRefactorSummary

- Kind: structure
- The summary of a stack refactor operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackRefactorId` | string | no |  | The ID associated with the stack refactor created from the CreateStackRefactor action. |
| `Description` | string | no | length 1..1024 | A description to help you identify the refactor. |
| `ExecutionStatus` | [StackRefactorExecutionStatus](shapes-2.md#stackrefactorexecutionstatus) | no |  | The operation status that's provided after calling the ExecuteStackRefactor action. |
| `ExecutionStatusReason` | string | no |  | A detailed explanation for the stack refactor `ExecutionStatus`. |
| `Status` | [StackRefactorStatus](shapes-2.md#stackrefactorstatus) | no |  | The stack refactor operation status that's provided after calling the CreateStackRefactor action. |
| `StatusReason` | string | no |  | A detailed explanation for the stack refactor `Status`. |

### StackResource

- Kind: structure
- The `StackResource` data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackName` | string | no |  | The name associated with the stack. |
| `StackId` | string | no |  | Unique identifier of the stack. |
| `LogicalResourceId` | string | yes |  | The logical name of the resource specified in the template. |
| `PhysicalResourceId` | string | no |  | The name or unique identifier that corresponds to a physical instance ID of a resource supported by CloudFormation. |
| `ResourceType` | string | yes | length 1..256 | Type of resource. For more information, see [Amazon Web Services resource and property types reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-template-resource-type-ref.html) in the CloudFormation User Guide. |
| `Timestamp` | timestamp | yes |  | Time the status was updated. |
| `ResourceStatus` | [ResourceStatus](shapes-1.md#resourcestatus) | yes |  | Current status of the resource. |
| `ResourceStatusReason` | string | no |  | Success/failure message associated with the resource. |
| `Description` | string | no | length 1..1024 | User defined description associated with the resource. |
| `DriftInformation` | [StackResourceDriftInformation](shapes-2.md#stackresourcedriftinformation) | no |  | Information about whether the resource's actual configuration differs, or has drifted, from its expected configuration, as defined in the stack template and any values specified as template parameters. For more information, see [Detect unmanaged configuration changes to stacks and resources with drift detection](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-stack-drift.html). |
| `ModuleInfo` | [ModuleInfo](shapes-1.md#moduleinfo) | no |  | Contains information about the module from which the resource was created, if the resource was created from a module included in the stack template. |

### StackResourceDetail

- Kind: structure
- Contains detailed information about the specified stack resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackName` | string | no |  | The name associated with the stack. |
| `StackId` | string | no |  | Unique identifier of the stack. |
| `LogicalResourceId` | string | yes |  | The logical name of the resource specified in the template. |
| `PhysicalResourceId` | string | no |  | The name or unique identifier that corresponds to a physical instance ID of a resource supported by CloudFormation. |
| `ResourceType` | string | yes | length 1..256 | Type of resource. For more information, see [Amazon Web Services resource and property types reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-template-resource-type-ref.html) in the CloudFormation User Guide. |
| `LastUpdatedTimestamp` | timestamp | yes |  | Time the status was updated. |
| `ResourceStatus` | [ResourceStatus](shapes-1.md#resourcestatus) | yes |  | Current status of the resource. |
| `ResourceStatusReason` | string | no |  | Success/failure message associated with the resource. |
| `Description` | string | no | length 1..1024 | User defined description associated with the resource. |
| `Metadata` | string | no |  | The content of the `Metadata` attribute declared for the resource. For more information, see [Metadata attribute](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-attribute-metadata.html) in the CloudFormation User Guide. |
| `DriftInformation` | [StackResourceDriftInformation](shapes-2.md#stackresourcedriftinformation) | no |  | Information about whether the resource's actual configuration differs, or has drifted, from its expected configuration, as defined in the stack template and any values specified as template parameters. For more information, see [Detect unmanaged configuration changes to stacks and resources with drift detection](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-stack-drift.html). |
| `ModuleInfo` | [ModuleInfo](shapes-1.md#moduleinfo) | no |  | Contains information about the module from which the resource was created, if the resource was created from a module included in the stack template. |

### StackResourceDrift

- Kind: structure
- Contains the drift information for a resource that has been checked for drift. This includes actual and expected property values for resources in which CloudFormation has detected drift. Only resource properties explicitly defined in the stack template are checked for drift. For more information, see [Detect unmanaged configuration changes to stacks and resources with drift detection](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-stack-drift.html).<br>Resources that don't currently support drift detection can't be checked. For a list of resources that support drift detection, see [Resource type support for imports and drift detection](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resource-import-supported-resources.html).<br>Use DetectStackResourceDrift to detect drift on individual resources, or DetectStackDrift to detect drift on all resources in a given stack that support drift detection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackId` | string | yes |  | The ID of the stack. |
| `LogicalResourceId` | string | yes |  | The logical name of the resource specified in the template. |
| `PhysicalResourceId` | string | no |  | The name or unique identifier that corresponds to a physical instance ID of a resource supported by CloudFormation. |
| `PhysicalResourceIdContext` | list<[PhysicalResourceIdContextKeyValuePair](shapes-1.md#physicalresourceidcontextkeyvaluepair)> | no | length 0..5 | Context information that enables CloudFormation to uniquely identify a resource. CloudFormation uses context key-value pairs in cases where a resource's logical and physical IDs aren't enough to uniquely identify that resource. Each context key-value pair specifies a unique resource that contains the targeted resource. |
| `ResourceType` | string | yes | length 1..256 | The type of the resource. |
| `ExpectedProperties` | string | no |  | A JSON structure that contains the expected property values of the stack resource, as defined in the stack template and any values specified as template parameters.<br>For resources whose `StackResourceDriftStatus` is `DELETED`, this structure will not be present. |
| `ActualProperties` | string | no |  | A JSON structure that contains the actual property values of the stack resource.<br>For resources whose `StackResourceDriftStatus` is `DELETED`, this structure will not be present. |
| `PropertyDifferences` | list<[PropertyDifference](shapes-1.md#propertydifference)> | no |  | A collection of the resource properties whose actual values differ from their expected values. These will be present only for resources whose `StackResourceDriftStatus` is `MODIFIED`. |
| `StackResourceDriftStatus` | [StackResourceDriftStatus](shapes-2.md#stackresourcedriftstatus) | yes |  | Status of the resource's actual configuration compared to its expected configuration.<br>- `DELETED`: The resource differs from its expected template configuration because the resource has been deleted.<br>- `MODIFIED`: One or more resource properties differ from their expected values (as defined in the stack template and any values specified as template parameters).<br>- `IN_SYNC`: The resource's actual configuration matches its expected template configuration.<br>- `NOT_CHECKED`: CloudFormation does not currently return this value.<br>- `UNKNOWN`: CloudFormation could not run drift detection for the resource. See the `DriftStatusReason` for details. |
| `Timestamp` | timestamp | yes |  | Time at which CloudFormation performed drift detection on the stack resource. |
| `ModuleInfo` | [ModuleInfo](shapes-1.md#moduleinfo) | no |  | Contains information about the module from which the resource was created, if the resource was created from a module included in the stack template. |
| `DriftStatusReason` | string | no |  | The reason for the drift status. |

### StackResourceDriftInformation

- Kind: structure
- Contains information about whether the resource's actual configuration differs, or has drifted, from its expected configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackResourceDriftStatus` | [StackResourceDriftStatus](shapes-2.md#stackresourcedriftstatus) | yes |  | Status of the resource's actual configuration compared to its expected configuration<br>- `DELETED`: The resource differs from its expected configuration in that it has been deleted.<br>- `MODIFIED`: The resource differs from its expected configuration.<br>- `NOT_CHECKED`: CloudFormation has not checked if the resource differs from its expected configuration.<br>Any resources that do not currently support drift detection have a status of `NOT_CHECKED`. For more information, see [Resource type support for imports and drift detection](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resource-import-supported-resources.html).<br>- `IN_SYNC`: The resource's actual configuration matches its expected configuration. |
| `LastCheckTimestamp` | timestamp | no |  | When CloudFormation last checked if the resource had drifted from its expected configuration. |

### StackResourceDriftInformationSummary

- Kind: structure
- Summarizes information about whether the resource's actual configuration differs, or has drifted, from its expected configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackResourceDriftStatus` | [StackResourceDriftStatus](shapes-2.md#stackresourcedriftstatus) | yes |  | Status of the resource's actual configuration compared to its expected configuration.<br>- `DELETED`: The resource differs from its expected configuration in that it has been deleted.<br>- `MODIFIED`: The resource differs from its expected configuration.<br>- `NOT_CHECKED`: CloudFormation hasn't checked if the resource differs from its expected configuration.<br>Any resources that don't currently support drift detection have a status of `NOT_CHECKED`. For more information, see [Resource type support for imports and drift detection](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resource-import-supported-resources.html). If you performed a ContinueUpdateRollback operation on a stack, resources skipped using `ResourcesToSkip` or `ForceRollback` also have a status of `NOT_CHECKED`. To detect whether a skipped resource actually differs from the template, run DetectStackResourceDrift. For more information about skipping resources during rollback operations, see [Continue rolling back an update](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-continueupdaterollback.html) in the CloudFormation User Guide.<br>- `IN_SYNC`: The resource's actual configuration matches its expected configuration. |
| `LastCheckTimestamp` | timestamp | no |  | When CloudFormation last checked if the resource had drifted from its expected configuration. |

### StackResourceDriftStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_SYNC` |  |
| `MODIFIED` |  |
| `DELETED` |  |
| `NOT_CHECKED` |  |
| `UNKNOWN` |  |
| `UNSUPPORTED` |  |

### StackResourceSummary

- Kind: structure
- Contains high-level information about the specified stack resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LogicalResourceId` | string | yes |  | The logical name of the resource specified in the template. |
| `PhysicalResourceId` | string | no |  | The name or unique identifier that corresponds to a physical instance ID of the resource. |
| `ResourceType` | string | yes | length 1..256 | Type of resource. (For more information, see [Amazon Web Services resource and property types reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-template-resource-type-ref.html) in the CloudFormation User Guide.) |
| `LastUpdatedTimestamp` | timestamp | yes |  | Time the status was updated. |
| `ResourceStatus` | [ResourceStatus](shapes-1.md#resourcestatus) | yes |  | Current status of the resource. |
| `ResourceStatusReason` | string | no |  | Success/failure message associated with the resource. |
| `DriftInformation` | [StackResourceDriftInformationSummary](shapes-2.md#stackresourcedriftinformationsummary) | no |  | Information about whether the resource's actual configuration differs, or has drifted, from its expected configuration, as defined in the stack template and any values specified as template parameters. For more information, see [Detect unmanaged configuration changes to stacks and resources with drift detection](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-stack-drift.html). |
| `ModuleInfo` | [ModuleInfo](shapes-1.md#moduleinfo) | no |  | Contains information about the module from which the resource was created, if the resource was created from a module included in the stack template. |

### StackSet

- Kind: structure
- A structure that contains information about a StackSet. With StackSets, you can provision stacks across Amazon Web Services accounts and Regions from a single CloudFormation template. Each stack is based on the same CloudFormation template, but you can customize individual stacks using parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackSetName` | string | no |  | The name that's associated with the StackSet. |
| `StackSetId` | string | no |  | The ID of the StackSet. |
| `Description` | string | no | length 1..1024 | A description of the StackSet that you specify when the StackSet is created or updated. |
| `Status` | [StackSetStatus](shapes-2.md#stacksetstatus) | no |  | The status of the StackSet. |
| `TemplateBody` | string | no | length 1.. | The structure that contains the body of the template that was used to create or update the StackSet. |
| `Parameters` | list<[Parameter](shapes-1.md#parameter)> | no |  | A list of input parameters for a StackSet. |
| `Capabilities` | list<[Capability](shapes-1.md#capability)> | no |  | The capabilities that are allowed in the StackSet. Some StackSet templates might include resources that can affect permissions in your Amazon Web Services account—for example, by creating new Identity and Access Management (IAM) users. For more information, see [Acknowledging IAM resources in CloudFormation templates](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/control-access-with-iam.html#using-iam-capabilities). |
| `Tags` | list<[Tag](shapes-2.md#tag)> | no | length 0..50 | A list of tags that specify information about the StackSet. A maximum number of 50 tags can be specified. |
| `StackSetARN` | string | no |  | The Amazon Resource Name (ARN) of the StackSet. |
| `AdministrationRoleARN` | string | no | length 20..2048 | The Amazon Resource Name (ARN) of the IAM role used to create or update the stack set.<br>Use customized administrator roles to control which users or groups can manage specific StackSets within the same administrator account. For more information, see [Prerequisites for using CloudFormation StackSets](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-prereqs.html) in the CloudFormation User Guide. |
| `ExecutionRoleName` | string | no | length 1..64; pattern `^[a-zA-Z_0-9+=,.@-]+$` | The name of the IAM execution role used to create or update the StackSet.<br>Use customized execution roles to control which stack resources users and groups can include in their StackSets. |
| `StackSetDriftDetectionDetails` | [StackSetDriftDetectionDetails](shapes-2.md#stacksetdriftdetectiondetails) | no |  | Detailed information about the drift status of the StackSet.<br>For StackSets, contains information about the last completed drift operation performed on the StackSet. Information about drift operations currently in progress isn't included. |
| `AutoDeployment` | [AutoDeployment](shapes-1.md#autodeployment) | no |  | Describes whether StackSets automatically deploys to Organizations accounts that are added to a target organization or organizational unit (OU). Valid only if the StackSet uses service-managed permissions. |
| `PermissionModel` | [PermissionModels](shapes-1.md#permissionmodels) | no |  | Describes how the IAM roles required for StackSet operations are created.<br>- With `self-managed` permissions, you must create the administrator and execution roles required to deploy to target accounts. For more information, see [Grant self-managed permissions](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-prereqs-self-managed.html).<br>- With `service-managed` permissions, StackSets automatically creates the IAM roles required to deploy to accounts managed by Organizations. For more information, see [Activate trusted access for StackSets with Organizations](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-orgs-activate-trusted-access.html). |
| `OrganizationalUnitIds` | list<string> | no |  | [Service-managed permissions] The organization root ID or organizational unit (OU) IDs that you specified for [DeploymentTargets](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_DeploymentTargets.html). |
| `ManagedExecution` | [ManagedExecution](shapes-1.md#managedexecution) | no |  | Describes whether StackSets performs non-conflicting operations concurrently and queues conflicting operations. |
| `Regions` | list<string> | no |  | Returns a list of all Amazon Web Services Regions the given StackSet has stack instances deployed in. The Amazon Web Services Regions list output is in no particular order. |
| `StackSetOutputBucketPath` | string | no |  | The Amazon S3 bucket path where CloudFormation stores the execution role stack template body. CloudFormation uses this bucket only when you specify a custom execution role template. |

### StackSetAutoDeploymentTargetSummary

- Kind: structure
- One of the targets for the StackSet. Returned by the [ListStackSetAutoDeploymentTargets](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_ListStackSetAutoDeploymentTargets.html) API operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OrganizationalUnitId` | string | no | pattern `^(ou-[a-z0-9]{4,32}-[a-z0-9]{8,32}\|r-[a-z0-9]{4,32})$` | The organization root ID or organizational unit (OU) IDs where the StackSet is targeted. |
| `Regions` | list<string> | no |  | The list of Regions targeted for this organization or OU. |

### StackSetDriftDetectionDetails

- Kind: structure
- Detailed information about the drift status of the StackSet.<br>For StackSets, contains information about the last completed drift operation performed on the StackSet. Information about drift operations in-progress isn't included.<br>For StackSet operations, includes information about drift operations currently being performed on the StackSet.<br>For more information, see [Performing drift detection on CloudFormation StackSets](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-drift.html) in the CloudFormation User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DriftStatus` | [StackSetDriftStatus](shapes-2.md#stacksetdriftstatus) | no |  | Status of the StackSet's actual configuration compared to its expected template and parameter configuration.<br>- `DRIFTED`: One or more of the stack instances belonging to the StackSet differs from the expected template and parameter configuration. A stack instance is considered to have drifted if one or more of the resources in the associated stack have drifted.<br>- `NOT_CHECKED`: CloudFormation hasn't checked the StackSet for drift.<br>- `IN_SYNC`: All of the stack instances belonging to the StackSet stack match the expected template and parameter configuration. |
| `DriftDetectionStatus` | [StackSetDriftDetectionStatus](shapes-2.md#stacksetdriftdetectionstatus) | no |  | The status of the StackSet drift detection operation.<br>- `COMPLETED`: The drift detection operation completed without failing on any stack instances.<br>- `FAILED`: The drift detection operation exceeded the specified failure tolerance.<br>- `PARTIAL_SUCCESS`: The drift detection operation completed without exceeding the failure tolerance for the operation.<br>- `IN_PROGRESS`: The drift detection operation is currently being performed.<br>- `STOPPED`: The user has canceled the drift detection operation. |
| `LastDriftCheckTimestamp` | timestamp | no |  | Most recent time when CloudFormation performed a drift detection operation on the StackSet. This value will be `NULL` for any StackSet that drift detection hasn't yet been performed on. |
| `TotalStackInstancesCount` | integer | no | range 0.. | The total number of stack instances belonging to this StackSet.<br>The total number of stack instances is equal to the total of:<br>- Stack instances that match the StackSet configuration.<br>- Stack instances that have drifted from the StackSet configuration.<br>- Stack instances where the drift detection operation has failed.<br>- Stack instances currently being checked for drift. |
| `DriftedStackInstancesCount` | integer | no | range 0.. | The number of stack instances that have drifted from the expected template and parameter configuration of the StackSet. A stack instance is considered to have drifted if one or more of the resources in the associated stack don't match their expected configuration. |
| `InSyncStackInstancesCount` | integer | no | range 0.. | The number of stack instances which match the expected template and parameter configuration of the StackSet. |
| `InProgressStackInstancesCount` | integer | no | range 0.. | The number of stack instances that are currently being checked for drift. |
| `FailedStackInstancesCount` | integer | no | range 0.. | The number of stack instances for which the drift detection operation failed. |

### StackSetDriftDetectionStatus

- Kind: enum

| Value | Description |
|---|---|
| `COMPLETED` |  |
| `FAILED` |  |
| `PARTIAL_SUCCESS` |  |
| `IN_PROGRESS` |  |
| `STOPPED` |  |

### StackSetDriftStatus

- Kind: enum

| Value | Description |
|---|---|
| `DRIFTED` |  |
| `IN_SYNC` |  |
| `NOT_CHECKED` |  |

### StackSetNotEmptyException

- Kind: structure (error, client, HTTP 409)
- You can't yet delete this StackSet, because it still contains one or more stack instances. Delete all stack instances from the StackSet before deleting the StackSet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..255 |  |

### StackSetNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified StackSet doesn't exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..255 |  |

### StackSetOperation

- Kind: structure
- The structure that contains information about a StackSet operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OperationId` | string | no | length 1..128; pattern `^[a-zA-Z0-9][-a-zA-Z0-9]*$` | The unique ID of a StackSet operation. |
| `StackSetId` | string | no |  | The ID of the StackSet. |
| `Action` | [StackSetOperationAction](shapes-2.md#stacksetoperationaction) | no |  | The type of StackSet operation: `CREATE`, `UPDATE`, or `DELETE`. Create and delete operations affect only the specified stack instances that are associated with the specified StackSet. Update operations affect both the StackSet itself, in addition to all associated stack instances. |
| `Status` | [StackSetOperationStatus](shapes-2.md#stacksetoperationstatus) | no |  | The status of the operation.<br>- `FAILED`: The operation exceeded the specified failure tolerance. The failure tolerance value that you've set for an operation is applied for each Region during stack create and update operations. If the number of failed stacks within a Region exceeds the failure tolerance, the status of the operation in the Region is set to `FAILED`. This in turn sets the status of the operation as a whole to `FAILED`, and CloudFormation cancels the operation in any remaining Regions.<br>- `QUEUED`: [Service-managed permissions] For automatic deployments that require a sequence of operations, the operation is queued to be performed. For more information, see the [StackSets status codes](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-concepts.html#stackset-status-codes) in the CloudFormation User Guide.<br>- `RUNNING`: The operation is currently being performed.<br>- `STOPPED`: The user has canceled the operation.<br>- `STOPPING`: The operation is in the process of stopping, at user request.<br>- `SUCCEEDED`: The operation completed creating or updating all the specified stacks without exceeding the failure tolerance for the operation. |
| `OperationPreferences` | [StackSetOperationPreferences](shapes-2.md#stacksetoperationpreferences) | no |  | The preferences for how CloudFormation performs this StackSet operation. |
| `RetainStacks` | boolean | no |  | For StackSet operations of action type `DELETE`, specifies whether to remove the stack instances from the specified StackSet, but doesn't delete the stacks. You can't re-associate a retained stack, or add an existing, saved stack to a new StackSet. |
| `AdministrationRoleARN` | string | no | length 20..2048 | The Amazon Resource Name (ARN) of the IAM role used to perform this StackSet operation.<br>Use customized administrator roles to control which users or groups can manage specific StackSets within the same administrator account. For more information, see [Grant self-managed permissions](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-prereqs-self-managed.html) in the CloudFormation User Guide. |
| `ExecutionRoleName` | string | no | length 1..64; pattern `^[a-zA-Z_0-9+=,.@-]+$` | The name of the IAM execution role used to create or update the StackSet.<br>Use customized execution roles to control which stack resources users and groups can include in their StackSets. |
| `CreationTimestamp` | timestamp | no |  | The time at which the operation was initiated. Note that the creation times for the stack set operation might differ from the creation time of the individual stacks themselves. This is because CloudFormation needs to perform preparatory work for the operation, such as dispatching the work to the requested Regions, before actually creating the first stacks. |
| `EndTimestamp` | timestamp | no |  | The time at which the StackSet operation ended, across all accounts and Regions specified. Note that this doesn't necessarily mean that the StackSet operation was successful, or even attempted, in each account or Region. |
| `DeploymentTargets` | [DeploymentTargets](shapes-1.md#deploymenttargets) | no |  | The Organizations accounts affected by the stack operation. Valid only if the StackSet uses service-managed permissions. |
| `StackSetDriftDetectionDetails` | [StackSetDriftDetectionDetails](shapes-2.md#stacksetdriftdetectiondetails) | no |  | Detailed information about the drift status of the StackSet. This includes information about drift operations currently being performed on the StackSet.<br>This information will only be present for StackSet operations whose `Action` type is `DETECT_DRIFT`.<br>For more information, see [Performing drift detection on CloudFormation StackSets](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-drift.html) in the CloudFormation User Guide. |
| `StatusReason` | string | no |  | The status of the operation in details. |
| `StatusDetails` | [StackSetOperationStatusDetails](shapes-2.md#stacksetoperationstatusdetails) | no |  | Detailed information about the StackSet operation. |
| `RegionalStatusDetails` | map<string, [RegionalStatusDetail](shapes-1.md#regionalstatusdetail)> | no |  | The progress detail for each Region of the operation, keyed by Region. Each entry reports the stack instances deployment progress for that Region. This field is returned only by DescribeStackSetOperation. It is not included in the ListStackSetOperations summary. |

### StackSetOperationAction

- Kind: enum

| Value | Description |
|---|---|
| `CREATE` |  |
| `UPDATE` |  |
| `DELETE` |  |
| `DETECT_DRIFT` |  |

### StackSetOperationPreferences

- Kind: structure
- The user-specified preferences for how CloudFormation performs a StackSet operation.<br>For more information about maximum concurrent accounts and failure tolerance, see [StackSet operation options](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-concepts.html#stackset-ops-options).<br>Note:<br>`StackSetOperationPreferences` don't apply to `AutoDeployment`, even if it's enabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RegionConcurrencyType` | [RegionConcurrencyType](shapes-1.md#regionconcurrencytype) | no |  | The concurrency type of deploying StackSets operations in Regions, could be in parallel or one Region at a time. |
| `RegionOrder` | list<string> | no |  | The order of the Regions where you want to perform the stack operation. |
| `FailureToleranceCount` | integer | no | range 0.. | The number of accounts per Region this operation can fail in before CloudFormation stops the operation in that Region. If the operation is stopped in a Region, CloudFormation doesn't attempt the operation in any subsequent Regions.<br>You can specify either `FailureToleranceCount` or `FailureTolerancePercentage`, but not both.<br>By default, `0` is specified. |
| `FailureTolerancePercentage` | integer | no | range 0..100 | The percentage of accounts per Region this stack operation can fail in before CloudFormation stops the operation in that Region. If the operation is stopped in a Region, CloudFormation doesn't attempt the operation in any subsequent Regions.<br>When calculating the number of accounts based on the specified percentage, CloudFormation rounds down to the next whole number.<br>You can specify either `FailureToleranceCount` or `FailureTolerancePercentage`, but not both.<br>By default, `0` is specified. |
| `MaxConcurrentCount` | integer | no | range 1.. | The maximum number of accounts in which to perform this operation at one time. This can depend on the value of `FailureToleranceCount` depending on your `ConcurrencyMode`. `MaxConcurrentCount` is at most one more than the `FailureToleranceCount` if you're using `STRICT_FAILURE_TOLERANCE`.<br>Note that this setting lets you specify the maximum for operations. For large deployments, under certain circumstances the actual number of accounts acted upon concurrently may be lower due to service throttling.<br>You can specify either `MaxConcurrentCount` or `MaxConcurrentPercentage`, but not both.<br>By default, `1` is specified. |
| `MaxConcurrentPercentage` | integer | no | range 1..100 | The maximum percentage of accounts in which to perform this operation at one time.<br>When calculating the number of accounts based on the specified percentage, CloudFormation rounds down to the next whole number. This is true except in cases where rounding down would result is zero. In this case, CloudFormation sets the number as one instead.<br>Note that this setting lets you specify the maximum for operations. For large deployments, under certain circumstances the actual number of accounts acted upon concurrently may be lower due to service throttling.<br>You can specify either `MaxConcurrentCount` or `MaxConcurrentPercentage`, but not both.<br>By default, `1` is specified. |
| `ConcurrencyMode` | [ConcurrencyMode](shapes-1.md#concurrencymode) | no |  | Specifies how the concurrency level behaves during the operation execution.<br>- `STRICT_FAILURE_TOLERANCE`: This option dynamically lowers the concurrency level to ensure the number of failed accounts never exceeds the value of `FailureToleranceCount` +1. The initial actual concurrency is set to the lower of either the value of the `MaxConcurrentCount`, or the value of `FailureToleranceCount` +1. The actual concurrency is then reduced proportionally by the number of failures. This is the default behavior.<br>If failure tolerance or Maximum concurrent accounts are set to percentages, the behavior is similar.<br>- `SOFT_FAILURE_TOLERANCE`: This option decouples `FailureToleranceCount` from the actual concurrency. This allows StackSet operations to run at the concurrency level set by the `MaxConcurrentCount` value, or `MaxConcurrentPercentage`, regardless of the number of failures. |

### StackSetOperationResultStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `RUNNING` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |
| `CANCELLED` |  |

### StackSetOperationResultSummary

- Kind: structure
- The structure that contains information about a specified operation's results for a given account in a given Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Account` | string | no | pattern `^[0-9]{12}$` | [Self-managed permissions] The name of the Amazon Web Services account for this operation result. |
| `Region` | string | no | pattern `^[a-zA-Z0-9-]{1,128}$` | The name of the Amazon Web Services Region for this operation result. |
| `Status` | [StackSetOperationResultStatus](shapes-2.md#stacksetoperationresultstatus) | no |  | The result status of the StackSet operation for the given account in the given Region.<br>- `CANCELLED`: The operation in the specified account and Region has been canceled. This is either because a user has stopped the StackSet operation, or because the failure tolerance of the StackSet operation has been exceeded.<br>- `FAILED`: The operation in the specified account and Region failed.<br>If the StackSet operation fails in enough accounts within a Region, the failure tolerance for the StackSet operation as a whole might be exceeded.<br>- `RUNNING`: The operation in the specified account and Region is currently in progress.<br>- `PENDING`: The operation in the specified account and Region has yet to start.<br>- `SUCCEEDED`: The operation in the specified account and Region completed successfully. |
| `StatusReason` | string | no |  | The reason for the assigned result status. |
| `AccountGateResult` | [AccountGateResult](shapes-1.md#accountgateresult) | no |  | The results of the account gate function CloudFormation invokes, if present, before proceeding with StackSet operations in an account. |
| `OrganizationalUnitId` | string | no | pattern `^(ou-[a-z0-9]{4,32}-[a-z0-9]{8,32}\|r-[a-z0-9]{4,32})$` | [Service-managed permissions] The organization root ID or organizational unit (OU) IDs that you specified for [DeploymentTargets](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_DeploymentTargets.html). |

### StackSetOperationStatus

- Kind: enum

| Value | Description |
|---|---|
| `RUNNING` |  |
| `SUCCEEDED` |  |
| `FAILED` |  |
| `STOPPING` |  |
| `STOPPED` |  |
| `QUEUED` |  |

### StackSetOperationStatusDetails

- Kind: structure
- Detailed information about the StackSet operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Stages` | [Stages](shapes-2.md#stages) | no |  | The detailed progress information for the individual stages of the StackSet operation: the role provisioning stage and the stack instances deployment stage. |
| `TotalAccountsCount` | integer | no | range 0.. | The total number of accounts targeted by this StackSet operation. Self-managed operations and service-managed operations that do not provision roles also report this value when it is known. CloudFormation populates this value after it resolves the target accounts. Until then, this field is not present. |
| `TotalStackInstancesCount` | integer | no | range 0.. | The total number of stack instances targeted by this StackSet operation. CloudFormation populates this value after it resolves the target stack instances. Until then, this field is not present. |
| `FailedStackInstancesCount` | integer | no | range 0.. | The number of stack instances for which the StackSet operation failed. |

### StackSetOperationSummary

- Kind: structure
- The structures that contain summary information about the specified operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OperationId` | string | no | length 1..128; pattern `^[a-zA-Z0-9][-a-zA-Z0-9]*$` | The unique ID of the StackSet operation. |
| `Action` | [StackSetOperationAction](shapes-2.md#stacksetoperationaction) | no |  | The type of operation: `CREATE`, `UPDATE`, or `DELETE`. Create and delete operations affect only the specified stack instances that are associated with the specified StackSet. Update operations affect both the StackSet itself and all associated StackSet instances. |
| `Status` | [StackSetOperationStatus](shapes-2.md#stacksetoperationstatus) | no |  | The overall status of the operation.<br>- `FAILED`: The operation exceeded the specified failure tolerance. The failure tolerance value that you've set for an operation is applied for each Region during stack create and update operations. If the number of failed stacks within a Region exceeds the failure tolerance, the status of the operation in the Region is set to `FAILED`. This in turn sets the status of the operation as a whole to `FAILED`, and CloudFormation cancels the operation in any remaining Regions.<br>- `QUEUED`: [Service-managed permissions] For automatic deployments that require a sequence of operations, the operation is queued to be performed. For more information, see the [StackSet status codes](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-concepts.html#stackset-status-codes) in the CloudFormation User Guide.<br>- `RUNNING`: The operation is currently being performed.<br>- `STOPPED`: The user has canceled the operation.<br>- `STOPPING`: The operation is in the process of stopping, at user request.<br>- `SUCCEEDED`: The operation completed creating or updating all the specified stacks without exceeding the failure tolerance for the operation. |
| `CreationTimestamp` | timestamp | no |  | The time at which the operation was initiated. Note that the creation times for the StackSet operation might differ from the creation time of the individual stacks themselves. This is because CloudFormation needs to perform preparatory work for the operation, such as dispatching the work to the requested Regions, before actually creating the first stacks. |
| `EndTimestamp` | timestamp | no |  | The time at which the StackSet operation ended, across all accounts and Regions specified. Note that this doesn't necessarily mean that the StackSet operation was successful, or even attempted, in each account or Region. |
| `StatusReason` | string | no |  | The status of the operation in details. |
| `StatusDetails` | [StackSetOperationStatusDetails](shapes-2.md#stacksetoperationstatusdetails) | no |  | Detailed information about the StackSet operation. |
| `OperationPreferences` | [StackSetOperationPreferences](shapes-2.md#stacksetoperationpreferences) | no |  | The user-specified preferences for how CloudFormation performs a StackSet operation.<br>For more information about maximum concurrent accounts and failure tolerance, see [StackSet operation options](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-concepts.html#stackset-ops-options). |

### StackSetStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `DELETED` |  |

### StackSetSummary

- Kind: structure
- The structures that contain summary information about the specified StackSet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackSetName` | string | no |  | The name of the StackSet. |
| `StackSetId` | string | no |  | The ID of the StackSet. |
| `Description` | string | no | length 1..1024 | A description of the StackSet that you specify when the StackSet is created or updated. |
| `Status` | [StackSetStatus](shapes-2.md#stacksetstatus) | no |  | The status of the StackSet. |
| `AutoDeployment` | [AutoDeployment](shapes-1.md#autodeployment) | no |  | [Service-managed permissions] Describes whether StackSets automatically deploys to Organizations accounts that are added to a target organizational unit (OU). |
| `PermissionModel` | [PermissionModels](shapes-1.md#permissionmodels) | no |  | Describes how the IAM roles required for StackSet operations are created.<br>- With `self-managed` permissions, you must create the administrator and execution roles required to deploy to target accounts. For more information, see [Grant self-managed permissions](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-prereqs-self-managed.html).<br>- With `service-managed` permissions, StackSets automatically creates the IAM roles required to deploy to accounts managed by Organizations. For more information, see [Activate trusted access for StackSets with Organizations](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-orgs-activate-trusted-access.html). |
| `DriftStatus` | [StackDriftStatus](shapes-2.md#stackdriftstatus) | no |  | Status of the StackSet's actual configuration compared to its expected template and parameter configuration.<br>- `DRIFTED`: One or more of the stack instances belonging to the StackSet differs from the expected template and parameter configuration. A stack instance is considered to have drifted if one or more of the resources in the associated stack have drifted.<br>- `NOT_CHECKED`: CloudFormation hasn't checked the StackSet for drift.<br>- `IN_SYNC`: All the stack instances belonging to the StackSet match the expected template and parameter configuration.<br>- `UNKNOWN`: This value is reserved for future use. |
| `LastDriftCheckTimestamp` | timestamp | no |  | Most recent time when CloudFormation performed a drift detection operation on the StackSet. This value will be `NULL` for any StackSet that drift detection hasn't yet been performed on. |
| `ManagedExecution` | [ManagedExecution](shapes-1.md#managedexecution) | no |  | Describes whether StackSets performs non-conflicting operations concurrently and queues conflicting operations. |

### StackStatus

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_IN_PROGRESS` |  |
| `CREATE_FAILED` |  |
| `CREATE_COMPLETE` |  |
| `ROLLBACK_IN_PROGRESS` |  |
| `ROLLBACK_FAILED` |  |
| `ROLLBACK_COMPLETE` |  |
| `DELETE_IN_PROGRESS` |  |
| `DELETE_FAILED` |  |
| `DELETE_COMPLETE` |  |
| `UPDATE_IN_PROGRESS` |  |
| `UPDATE_COMPLETE_CLEANUP_IN_PROGRESS` |  |
| `UPDATE_COMPLETE` |  |
| `UPDATE_FAILED` |  |
| `UPDATE_ROLLBACK_IN_PROGRESS` |  |
| `UPDATE_ROLLBACK_FAILED` |  |
| `UPDATE_ROLLBACK_COMPLETE_CLEANUP_IN_PROGRESS` |  |
| `UPDATE_ROLLBACK_COMPLETE` |  |
| `REVIEW_IN_PROGRESS` |  |
| `IMPORT_IN_PROGRESS` |  |
| `IMPORT_COMPLETE` |  |
| `IMPORT_ROLLBACK_IN_PROGRESS` |  |
| `IMPORT_ROLLBACK_FAILED` |  |
| `IMPORT_ROLLBACK_COMPLETE` |  |

### StackSummary

- Kind: structure
- The `StackSummary` Data Type

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StackId` | string | no |  | Unique stack identifier. |
| `StackName` | string | yes |  | The name associated with the stack. |
| `TemplateDescription` | string | no |  | The template description of the template used to create the stack. |
| `CreationTime` | timestamp | yes |  | The time the stack was created. |
| `LastUpdatedTime` | timestamp | no |  | The time the stack was last updated. This field will only be returned if the stack has been updated at least once. |
| `DeletionTime` | timestamp | no |  | The time the stack was deleted. |
| `StackStatus` | [StackStatus](shapes-2.md#stackstatus) | yes |  | The current status of the stack. |
| `StackStatusReason` | string | no |  | Success/Failure message associated with the stack status. |
| `ParentId` | string | no |  | For nested stacks, the stack ID of the direct parent of this stack. For the first level of nested stacks, the root stack is also the parent stack.<br>For more information, see [Nested stacks](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-nested-stacks.html) in the CloudFormation User Guide. |
| `RootId` | string | no |  | For nested stacks, the stack ID of the top-level stack to which the nested stack ultimately belongs.<br>For more information, see [Nested stacks](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-nested-stacks.html) in the CloudFormation User Guide. |
| `DriftInformation` | [StackDriftInformationSummary](shapes-2.md#stackdriftinformationsummary) | no |  | Summarizes information about whether a stack's actual configuration differs, or has drifted, from its expected configuration, as defined in the stack template and any values specified as template parameters. For more information, see [Detect unmanaged configuration changes to stacks and resources with drift detection](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-stack-drift.html). |
| `LastOperations` | list<[OperationEntry](shapes-1.md#operationentry)> | no |  | Information about the most recent operations performed on this stack. |
| `AliasName` | string | no | length 1..128 | The alias that you assign to the stack, if any. You can use an alias in place of the stack name in any CloudFormation API call that accepts the `StackName` parameter. |

### StageStatus

- Kind: enum

| Value | Description |
|---|---|
| `PENDING` |  |
| `NOT_APPLICABLE` |  |
| `NOT_STARTED` |  |
| `IN_PROGRESS` |  |
| `SUCCEEDED` |  |
| `PARTIAL_SUCCESS` |  |
| `FAILED` |  |

### Stages

- Kind: structure
- Contains detailed progress information for the individual stages of a StackSet operation: the role provisioning stage and the stack instances deployment stage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RoleProvisioning` | [RoleProvisioning](shapes-1.md#roleprovisioning) | no |  | The progress detail for the role provisioning stage. For operations that do not provision roles, this stage is present with a `Status` of `NOT_APPLICABLE`. |
| `StackInstancesDeployment` | [StackInstancesDeployment](shapes-2.md#stackinstancesdeployment) | no |  | The progress detail for the stack instances deployment stage. This stage reports the deployment of stack instances to the target accounts and Amazon Web Services Regions, after any role provisioning has finished. |

### StaleRequestException

- Kind: structure (error, client, HTTP 409)
- Another operation has been performed on this StackSet since the specified operation was performed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..255 |  |

### Tag

- Kind: structure
- The Tag type enables you to specify a key-value pair that can be used to store information about an CloudFormation stack.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128 | A string used to identify this tag. You can specify a maximum of 128 characters for a tag key. Tags owned by Amazon Web Services have the reserved prefix: `aws:`. |
| `Value` | string | yes | length 1..256 | A string that contains the value for this tag. You can specify a maximum of 256 characters for a tag value. |

### TemplateConfiguration

- Kind: structure
- The configuration details of a generated template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeletionPolicy` | [GeneratedTemplateDeletionPolicy](shapes-1.md#generatedtemplatedeletionpolicy) | no |  | The `DeletionPolicy` assigned to resources in the generated template. Supported values are:<br>- `DELETE` - delete all resources when the stack is deleted.<br>- `RETAIN` - retain all resources when the stack is deleted.<br>For more information, see [DeletionPolicy attribute](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-attribute-deletionpolicy.html) in the CloudFormation User Guide. |
| `UpdateReplacePolicy` | [GeneratedTemplateUpdateReplacePolicy](shapes-1.md#generatedtemplateupdatereplacepolicy) | no |  | The `UpdateReplacePolicy` assigned to resources in the generated template. Supported values are:<br>- `DELETE` - delete all resources when the resource is replaced during an update operation.<br>- `RETAIN` - retain all resources when the resource is replaced during an update operation.<br>For more information, see [UpdateReplacePolicy attribute](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-attribute-updatereplacepolicy.html) in the CloudFormation User Guide. |

### TemplateFormat

- Kind: enum

| Value | Description |
|---|---|
| `JSON` |  |
| `YAML` |  |

### TemplateParameter

- Kind: structure
- The `TemplateParameter` data type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParameterKey` | string | no |  | The name associated with the parameter. |
| `DefaultValue` | string | no |  | The default value associated with the parameter. |
| `NoEcho` | boolean | no |  | Flag indicating whether the parameter should be displayed as plain text in logs and UIs. |
| `Description` | string | no | length 1..1024 | User defined description associated with the parameter. |

### TemplateProgress

- Kind: structure
- A summary of the progress of the template generation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourcesSucceeded` | integer | no | range 0.. | The number of resources that succeeded the template generation. |
| `ResourcesFailed` | integer | no | range 0.. | The number of resources that failed the template generation. |
| `ResourcesProcessing` | integer | no | range 0.. | The number of resources that are in-process for the template generation. |
| `ResourcesPending` | integer | no | range 0.. | The number of resources that are still pending the template generation. |

### TemplateStage

- Kind: enum

| Value | Description |
|---|---|
| `Original` |  |
| `Processed` |  |

### TemplateSummary

- Kind: structure
- The summary of a generated template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `GeneratedTemplateId` | string | no | length 1..256 | The Amazon Resource Name (ARN) of the generated template. The format is `arn:${Partition}:cloudformation:${Region}:${Account}:generatedtemplate/${Id}`. For example, `arn:aws:cloudformation:us-east-1:123456789012:generatedtemplate/2e8465c1-9a80-43ea-a3a3-4f2d692fe6dc`. |
| `GeneratedTemplateName` | string | no | length 1..128 | The name of the generated template. |
| `Status` | [GeneratedTemplateStatus](shapes-1.md#generatedtemplatestatus) | no |  | The status of the template generation. Supported values are:<br>- `CreatePending` - the creation of the template is pending.<br>- `CreateInProgress` - the creation of the template is in progress.<br>- `DeletePending` - the deletion of the template is pending.<br>- `DeleteInProgress` - the deletion of the template is in progress.<br>- `UpdatePending` - the update of the template is pending.<br>- `UpdateInProgress` - the update of the template is in progress.<br>- `Failed` - the template operation failed.<br>- `Complete` - the template operation is complete. |
| `StatusReason` | string | no | length 1..256 | The reason for the current template generation status. This will provide more details if a failure happened. |
| `CreationTime` | timestamp | no |  | The time the generated template was created. |
| `LastUpdatedTime` | timestamp | no |  | The time the generated template was last updated. |
| `NumberOfResources` | integer | no | range 0.. | The number of resources in the generated template. This is a total of resources in pending, in-progress, completed, and failed states. |

### TemplateSummaryConfig

- Kind: structure
- Options for the `GetTemplateSummary` API action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TreatUnrecognizedResourceTypesAsWarnings` | boolean | no |  | If set to `True`, any unrecognized resource types generate warnings and not an error. Any unrecognized resource types are returned in the `Warnings` output parameter. |

### ThirdPartyType

- Kind: enum

| Value | Description |
|---|---|
| `RESOURCE` |  |
| `MODULE` |  |
| `HOOK` |  |

### TokenAlreadyExistsException

- Kind: structure (error, client, HTTP 400)
- A client request token already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..255 |  |

### TypeConfigurationDetails

- Kind: structure
- Detailed information concerning the specification of a CloudFormation extension in a given account and Region.<br>For more information, see [Edit configuration data for extensions in your account](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-set-configuration.html) in the CloudFormation User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 0..1024; pattern `^arn:aws[A-Za-z0-9-]{0,64}:cloudformation:[A-Za-z0-9-]{1,64}:([0-9]{12})?:type-configuration/.+$` | The ARN for the configuration data, in this account and Region. |
| `Alias` | string | no | length 1..256; pattern `^[a-zA-Z0-9]{1,256}$` | The alias specified for this configuration, if one was specified when the configuration was set. |
| `Configuration` | string | no | length 1..204800; pattern `^[\s\S]+$` | A JSON string specifying the configuration data for the extension, in this account and Region.<br>If a configuration hasn't been set for a specified extension, CloudFormation returns `{}`. |
| `LastUpdated` | timestamp | no |  | When the configuration data was last updated for this extension.<br>If a configuration hasn't been set for a specified extension, CloudFormation returns `null`. |
| `TypeArn` | string | no | length 0..1024; pattern `^arn:aws[A-Za-z0-9-]{0,64}:cloudformation:[A-Za-z0-9-]{1,64}:([0-9]{12})?:type/.+$` | The ARN for the extension, in this account and Region.<br>For public extensions, this will be the ARN assigned when you call the [ActivateType](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_ActivateType.html) API operation in this account and Region. For private extensions, this will be the ARN assigned when you call the [RegisterType](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_RegisterType.html) API operation in this account and Region. |
| `TypeName` | string | no | length 10..204; pattern `^[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}(::MODULE){0,1}$` | The name of the extension. |
| `IsDefaultConfiguration` | boolean | no |  | Whether this configuration data is the default configuration for the extension. |

### TypeConfigurationIdentifier

- Kind: structure
- Identifying information for the configuration of a CloudFormation extension.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TypeArn` | string | no | length 0..1024; pattern `^arn:aws[A-Za-z0-9-]{0,64}:cloudformation:[A-Za-z0-9-]{1,64}:([0-9]{12})?:type/.+$` | The ARN for the extension, in this account and Region.<br>For public extensions, this will be the ARN assigned when you call the [ActivateType](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_ActivateType.html) API operation in this account and Region. For private extensions, this will be the ARN assigned when you call the [RegisterType](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_RegisterType.html) API operation in this account and Region. |
| `TypeConfigurationAlias` | string | no | length 1..256; pattern `^[a-zA-Z0-9]{1,256}$` | The alias specified for this configuration, if one was specified when the configuration was set. |
| `TypeConfigurationArn` | string | no | length 0..1024; pattern `^arn:aws[A-Za-z0-9-]{0,64}:cloudformation:[A-Za-z0-9-]{1,64}:([0-9]{12})?:type-configuration/.+$` | The ARN for the configuration, in this account and Region. |
| `Type` | [ThirdPartyType](shapes-2.md#thirdpartytype) | no |  | The type of extension. |
| `TypeName` | string | no | length 10..204; pattern `^[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}(::MODULE){0,1}$` | The name of the extension type to which this configuration applies. |

### TypeConfigurationNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified extension configuration can't be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..255 | A message with details about the error that occurred. |

### TypeFilters

- Kind: structure
- Filter criteria to use in determining which extensions to return.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Category` | [Category](shapes-1.md#category) | no |  | The category of extensions to return.<br>REGISTERED<br>Private extensions that have been registered for this account and Region.<br>ACTIVATED<br>Public extensions that have been activated for this account and Region.<br>THIRD_PARTY<br>Extensions available for use from publishers other than Amazon. This includes:<br>- Private extensions registered in the account.<br>- Public extensions from publishers other than Amazon, whether activated or not.<br>AWS_TYPES<br>Extensions available for use from Amazon.<br>AWS_MANAGED<br>Hooks managed by Amazon. Use with `Type` set to `HOOK` and `Visibility` set to `PUBLIC`. |
| `PublisherId` | string | no | length 1..40; pattern `^[0-9a-zA-Z]{12,40}$` | The id of the publisher of the extension.<br>Extensions published by Amazon aren't assigned a publisher ID. Use the `AWS_TYPES` category to specify a list of types published by Amazon. |
| `TypeNamePrefix` | string | no | length 1..204; pattern `^([A-Za-z0-9]{2,64}::){0,2}([A-Za-z0-9]{2,64}:?){0,1}$` | A prefix to use as a filter for results. |

### TypeNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified extension doesn't exist in the CloudFormation registry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..255 | A message with details about the error that occurred. |

### TypePolicyNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource type doesn't have a type policy. To create one, use PutTypePolicy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..255 | A message with details about the error that occurred. |

### TypeSummary

- Kind: structure
- Contains summary information about the specified CloudFormation extension.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [RegistryType](shapes-1.md#registrytype) | no |  | The kind of extension. |
| `TypeName` | string | no | length 10..204; pattern `^[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}(::MODULE){0,1}$` | The name of the extension.<br>If you specified a `TypeNameAlias` when you call the [ActivateType](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_ActivateType.html) API operation in your account and Region, CloudFormation considers that alias as the type name. |
| `DefaultVersionId` | string | no | length 1..128; pattern `^[A-Za-z0-9-]+$` | The ID of the default version of the extension. The default version is used when the extension version isn't specified.<br>This applies only to private extensions you have registered in your account. For public extensions, both those provided by Amazon and published by third parties, CloudFormation returns `null`. For more information, see [RegisterType](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_RegisterType.html).<br>To set the default version of an extension, use SetTypeDefaultVersion. |
| `TypeArn` | string | no | length 0..1024; pattern `^arn:aws[A-Za-z0-9-]{0,64}:cloudformation:[A-Za-z0-9-]{1,64}:([0-9]{12})?:type/.+$` | The ARN of the extension. |
| `LastUpdated` | timestamp | no |  | When the specified extension version was registered. This applies only to:<br>- Private extensions you have registered in your account. For more information, see [RegisterType](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_RegisterType.html).<br>- Public extensions you have activated in your account with auto-update specified. For more information, see [ActivateType](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_ActivateType.html).<br>For all other extension types, CloudFormation returns `null`. |
| `Description` | string | no | length 1..1024 | The description of the extension. |
| `PublisherId` | string | no | length 1..40; pattern `^[0-9a-zA-Z]{12,40}$` | The ID of the extension publisher, if the extension is published by a third party. Extensions published by Amazon don't return a publisher ID. |
| `OriginalTypeName` | string | no | length 10..204; pattern `^[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}(::MODULE){0,1}$` | For public extensions that have been activated for this account and Region, the type name of the public extension.<br>If you specified a `TypeNameAlias` when enabling the extension in this account and Region, CloudFormation treats that alias as the extension's type name within the account and Region, not the type name of the public extension. For more information, see [Use aliases to refer to extensions](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-public.html#registry-public-enable-alias) in the CloudFormation User Guide. |
| `PublicVersionNumber` | string | no | length 5..; pattern `^(0\|[1-9]\d*)\.(0\|[1-9]\d*)\.(.*)$` | For public extensions that have been activated for this account and Region, the version of the public extension to be used for CloudFormation operations in this account and Region.<br>How you specified `AutoUpdate` when enabling the extension affects whether CloudFormation automatically updates the extension in this account and Region when a new version is released. For more information, see [Automatically use new versions of extensions](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-public.html#registry-public-enable-auto) in the CloudFormation User Guide. |
| `LatestPublicVersion` | string | no | length 5..; pattern `^(0\|[1-9]\d*)\.(0\|[1-9]\d*)\.(.*)$` | For public extensions that have been activated for this account and Region, the latest version of the public extension that is available. For any extensions other than activated third-party extensions, CloudFormation returns `null`.<br>How you specified `AutoUpdate` when enabling the extension affects whether CloudFormation automatically updates the extension in this account and Region when a new version is released. For more information, see [Automatically use new versions of extensions](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-public.html#registry-public-enable-auto) in the CloudFormation User Guide. |
| `PublisherIdentity` | [IdentityProvider](shapes-1.md#identityprovider) | no |  | The service used to verify the publisher identity.<br>For more information, see [Publishing extensions to make them available for public use](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/publish-extension.html) in the CloudFormation Command Line Interface (CLI) User Guide. |
| `PublisherName` | string | no | length 1..100; pattern `^[\s\S]+$` | The publisher name, as defined in the public profile for that publisher in the service used to verify the publisher identity. |
| `IsActivated` | boolean | no |  | Whether the extension is activated for this account and Region.<br>This applies only to third-party public extensions. Extensions published by Amazon are activated by default. |

### TypeTestsStatus

- Kind: enum

| Value | Description |
|---|---|
| `PASSED` |  |
| `FAILED` |  |
| `IN_PROGRESS` |  |
| `NOT_TESTED` |  |

### TypeVersionSummary

- Kind: structure
- Contains summary information about a specific version of a CloudFormation extension.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [RegistryType](shapes-1.md#registrytype) | no |  | The kind of extension. |
| `TypeName` | string | no | length 10..204; pattern `^[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}::[A-Za-z0-9]{2,64}(::MODULE){0,1}$` | The name of the extension. |
| `VersionId` | string | no | length 1..128; pattern `^[A-Za-z0-9-]+$` | The ID of a specific version of the extension. The version ID is the value at the end of the ARN assigned to the extension version when it's registered. |
| `IsDefaultVersion` | boolean | no |  | Whether the specified extension version is set as the default version.<br>This applies only to private extensions you have registered in your account, and extensions published by Amazon. For public third-party extensions, CloudFormation returns `null`. |
| `Arn` | string | no | length 0..1024; pattern `^arn:aws[A-Za-z0-9-]{0,64}:cloudformation:[A-Za-z0-9-]{1,64}:([0-9]{12})?:type/.+$` | The ARN of the extension version. |
| `TimeCreated` | timestamp | no |  | When the version was registered. |
| `Description` | string | no | length 1..1024 | The description of the extension version. |
| `PublicVersionNumber` | string | no | length 5..; pattern `^(0\|[1-9]\d*)\.(0\|[1-9]\d*)\.(.*)$` | For public extensions that have been activated for this account and Region, the version of the public extension to be used for CloudFormation operations in this account and Region. For any extensions other than activated third-party extensions, CloudFormation returns `null`.<br>How you specified `AutoUpdate` when enabling the extension affects whether CloudFormation automatically updates the extension in this account and Region when a new version is released. For more information, see [Automatically use new versions of extensions](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-public.html#registry-public-enable-auto) in the CloudFormation User Guide. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request isn't valid. For example, the type policy document doesn't meet the requirements for PutTypePolicy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no | length 1..255 |  |

### ValidationStatus

- Kind: enum

| Value | Description |
|---|---|
| `FAILED` |  |
| `SKIPPED` |  |

### VersionBump

- Kind: enum

| Value | Description |
|---|---|
| `MAJOR` |  |
| `MINOR` |  |

### Visibility

- Kind: enum

| Value | Description |
|---|---|
| `PUBLIC` |  |
| `PRIVATE` |  |
| `ORG` |  |

### WarningDetail

- Kind: structure
- The warnings generated for a specific resource for this generated template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [WarningType](shapes-2.md#warningtype) | no |  | The type of this warning. For more information, see [Resolve write-only properties](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/generate-IaC-write-only-properties.html) in the CloudFormation User Guide.<br>- `MUTUALLY_EXCLUSIVE_PROPERTIES` - The resource requires mutually-exclusive write-only properties. The IaC generator selects one set of mutually exclusive properties and converts the included properties into parameters. The parameter names have a suffix `OneOf` and the parameter descriptions indicate that the corresponding property can be replaced with other exclusive properties.<br>- `UNSUPPORTED_PROPERTIES` - Unsupported properties are present in the resource. One example of unsupported properties would be a required write-only property that is an array, because a parameter cannot be an array. Another example is an optional write-only property.<br>- `MUTUALLY_EXCLUSIVE_TYPES` - One or more required write-only properties are found in the resource, and the type of that property can be any of several types.<br>Note:<br>Currently the resource and property reference documentation does not indicate if a property uses a type of `oneOf` or `anyOf`. You need to look at the resource provider schema. |
| `Properties` | list<[WarningProperty](shapes-2.md#warningproperty)> | no |  | The properties of the resource that are impacted by this warning. |

### WarningProperty

- Kind: structure
- A specific property that is impacted by a warning.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PropertyPath` | string | no |  | The path of the property. For example, if this is for the `S3Bucket` member of the `Code` property, the property path would be `Code/S3Bucket`. |
| `Required` | boolean | no |  | If `true`, the specified property is required. |
| `Description` | string | no |  | The description of the property from the resource provider schema. |

### WarningType

- Kind: enum

| Value | Description |
|---|---|
| `MUTUALLY_EXCLUSIVE_PROPERTIES` |  |
| `UNSUPPORTED_PROPERTIES` |  |
| `MUTUALLY_EXCLUSIVE_TYPES` |  |
| `EXCLUDED_PROPERTIES` |  |
| `EXCLUDED_RESOURCES` |  |

### Warnings

- Kind: structure
- Contains any warnings returned by the `GetTemplateSummary` API action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `UnrecognizedResourceTypes` | list<string> | no |  | A list of all of the unrecognized resource types. This is only returned if the `TemplateSummaryConfig` parameter has the `TreatUnrecognizedResourceTypesAsWarning` configuration set to `True`. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudformation/service/2010-05-15/cloudformation-2010-05-15.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Source inconsistency: the model documentation of `StackInstanceResourceDriftsSummary.PropertyDifferences` says "resources whose StackInstanceResourceDriftStatus is"; the AWS CloudFormation API Reference (StackInstanceResourceDriftsSummary, `StackResourceDriftStatus`) (https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_StackInstanceResourceDriftsSummary.html, retrieved 2026-12-02) states "The drift status of the resource in a stack instance."; the member of this structure that holds the drift status is `StackResourceDriftStatus`; the model has no member `StackInstanceResourceDriftStatus`. The table keeps the model text.
- Corrected from the official docs: the model documentation of `TemplateSummary.Status` says "CreatePending - the creation of the template is pending."; the enum `GeneratedTemplateStatus` (the member's type) in the same model has the values `CREATE_PENDING`, `UPDATE_PENDING`, `DELETE_PENDING`, `CREATE_IN_PROGRESS`, `UPDATE_IN_PROGRESS`, `DELETE_IN_PROGRESS`, `FAILED` and `COMPLETE`; the names in the list (`CreatePending`, `CreateInProgress`, `Complete` and so on) are not the wire values. The AWS CloudFormation API Reference (GetGeneratedTemplate, response element `Status`) (https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_GetGeneratedTemplate.html, retrieved 2026-12-03) states "Valid Values: `CREATE_PENDING | UPDATE_PENDING | DELETE_PENDING | CREATE_IN_PROGRESS | UPDATE_IN_PROGRESS | DELETE_IN_PROGRESS | FAILED | COMPLETE`". The table keeps the model text.
- Source inconsistency: the model documentation of `Warnings.UnrecognizedResourceTypes` says "TreatUnrecognizedResourceTypesAsWarning configuration"; the AWS CloudFormation API Reference (TemplateSummaryConfig, `TreatUnrecognizedResourceTypesAsWarnings`) (https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_TemplateSummaryConfig.html, retrieved 2026-12-02) states "If set to `True`, any unrecognized resource types generate warnings and not an error."; the member of `TemplateSummaryConfig` is `TreatUnrecognizedResourceTypesAsWarnings` (plural). The table keeps the model text.
- Source inconsistency: the model documentation of `StackInstance.Status` and `StackInstanceSummary.Status` refers to a `DetailedStatus` member in `StackInstanceSummary`; the model has no `StackInstanceSummary.DetailedStatus`. The member that holds it is `DetailedStatus` of [StackInstanceComprehensiveStatus](shapes-2.md#stackinstancecomprehensivestatus), exposed as `StackInstanceStatus` on `StackInstance` and `StackInstanceSummary`. The tables keep the model text.
- Source inconsistency: the model documentation of `StackDefinition.TemplateBody` says "The file path for the stack template file." and of `StackDefinition.TemplateURL` says "The desired final state of the stack template."; the contract is that `TemplateBody` carries the template body text and `TemplateURL` the URL of the template. The table keeps the model text.

## Related

- [README](README.md)
