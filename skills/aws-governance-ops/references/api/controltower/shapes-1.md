---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/controltower/service/2018-05-10/controltower-2018-05-10.json
---

# AWS Control Tower data types (controltower)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `controltower`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/controltower/service/2018-05-10/controltower-2018-05-10.json#L4421-L4431 (shape `RemediationType`, lines 4421-4431 of the model file, verbatim):

```json
    "com.amazonaws.controltower#RemediationType": {
      "type": "enum",
      "members": {
        "INHERITANCE_DRIFT": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "INHERITANCE_DRIFT"
          }
        }
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### BaselineOperation

- Kind: structure
- An object of shape `BaselineOperation`, returning details about the specified `Baseline` operation ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `operationIdentifier` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier of the specified operation. |
| `operationType` | [BaselineOperationType](shapes-1.md#baselineoperationtype) | no |  | An enumerated type (`enum`) with possible values of `ENABLE_BASELINE`, `DISABLE_BASELINE`, `UPDATE_ENABLED_BASELINE`, or `RESET_ENABLED_BASELINE`. |
| `status` | [BaselineOperationStatus](shapes-1.md#baselineoperationstatus) | no |  | An enumerated type (`enum`) with possible values of `SUCCEEDED`, `FAILED`, or `IN_PROGRESS`. |
| `startTime` | timestamp | no |  | The start time of the operation, in ISO 8601 format. |
| `endTime` | timestamp | no |  | The end time of the operation (if applicable), in ISO 8601 format. |
| `statusMessage` | string | no |  | A status message that gives more information about the operation's status, if applicable. |

### BaselineOperationStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUCCEEDED` |  |
| `FAILED` |  |
| `IN_PROGRESS` |  |

### BaselineOperationType

- Kind: enum

| Value | Description |
|---|---|
| `ENABLE_BASELINE` |  |
| `DISABLE_BASELINE` |  |
| `UPDATE_ENABLED_BASELINE` |  |
| `RESET_ENABLED_BASELINE` |  |

### BaselineSummary

- Kind: structure
- Returns a summary of information about a `Baseline` object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes |  | The full ARN of a Baseline. |
| `name` | string | yes |  | The human-readable name of a Baseline. |
| `description` | string | no |  | A summary description of a Baseline. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- Updating or deleting the resource can cause an inconsistent state.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ControlOperation

- Kind: structure
- An operation performed by the control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `operationType` | [ControlOperationType](shapes-1.md#controloperationtype) | no |  | One of `ENABLE_CONTROL` or `DISABLE_CONTROL`. |
| `startTime` | timestamp | no |  | The time that the operation began. |
| `endTime` | timestamp | no |  | The time that the operation finished. |
| `status` | [ControlOperationStatus](shapes-1.md#controloperationstatus) | no |  | One of `IN_PROGRESS`, `SUCEEDED`, or `FAILED`. |
| `statusMessage` | string | no |  | If the operation result is `FAILED`, this string contains a message explaining why the operation failed. |
| `operationIdentifier` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The identifier of the specified operation. |
| `controlIdentifier` | string | no | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | The `controlIdentifier` of the control for the operation. |
| `targetIdentifier` | string | no | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | The target upon which the control operation is working. |
| `enabledControlIdentifier` | string | no | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | The `controlIdentifier` of the enabled control. |

### ControlOperationFilter

- Kind: structure
- A filter object that lets you call `ListControlOperations` with a specific filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `controlIdentifiers` | list<string> | no | length 1..1 | The set of `controlIdentifier` returned by the filter. |
| `targetIdentifiers` | list<string> | no | length 1..1 | The set of `targetIdentifier` objects returned by the filter. |
| `enabledControlIdentifiers` | list<string> | no | length 1..1 | The set `controlIdentifier` of enabled controls selected by the filter. |
| `statuses` | list<[ControlOperationStatus](shapes-1.md#controloperationstatus)> | no | length 1..1 | Lists the status of control operations. |
| `controlOperationTypes` | list<[ControlOperationType](shapes-1.md#controloperationtype)> | no | length 1..1 | The set of `ControlOperation` objects returned by the filter. |

### ControlOperationStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUCCEEDED` |  |
| `FAILED` |  |
| `IN_PROGRESS` |  |

### ControlOperationSummary

- Kind: structure
- A summary of information about the specified control operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `operationType` | [ControlOperationType](shapes-1.md#controloperationtype) | no |  | The type of operation. |
| `startTime` | timestamp | no |  | The time at which a control operation began. |
| `endTime` | timestamp | no |  | The time at which the control operation was completed. |
| `status` | [ControlOperationStatus](shapes-1.md#controloperationstatus) | no |  | The status of the specified control operation. |
| `statusMessage` | string | no |  | A speficic message displayed as part of the control status. |
| `operationIdentifier` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier of a control operation. |
| `controlIdentifier` | string | no | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | The `controlIdentifier` of a control. |
| `targetIdentifier` | string | no | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | The unique identifier of the target of a control operation. |
| `enabledControlIdentifier` | string | no | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | The `controlIdentifier` of an enabled control. |

### ControlOperationType

- Kind: enum

| Value | Description |
|---|---|
| `ENABLE_CONTROL` |  |
| `DISABLE_CONTROL` |  |
| `UPDATE_ENABLED_CONTROL` |  |
| `RESET_ENABLED_CONTROL` |  |

### DriftStatus

- Kind: enum

| Value | Description |
|---|---|
| `DRIFTED` |  |
| `IN_SYNC` |  |
| `NOT_CHECKING` |  |
| `UNKNOWN` |  |

### DriftStatusSummary

- Kind: structure
- The drift summary of the enabled control.<br>Amazon Web Services Control Tower expects the enabled control configuration to include all supported and governed Regions. If the enabled control differs from the expected configuration, it is defined to be in a state of drift. You can repair this drift by resetting the enabled control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `driftStatus` | [DriftStatus](shapes-1.md#driftstatus) | no |  | The drift status of the enabled control.<br>Valid values:<br>- `DRIFTED`: The `enabledControl` deployed in this configuration doesn’t match the configuration that Amazon Web Services Control Tower expected.<br>- `IN_SYNC`: The `enabledControl` deployed in this configuration matches the configuration that Amazon Web Services Control Tower expected.<br>- `NOT_CHECKING`: Amazon Web Services Control Tower does not check drift for this enabled control. Drift is not supported for the control type.<br>- `UNKNOWN`: Amazon Web Services Control Tower is not able to check the drift status for the enabled control. |
| `types` | [EnabledControlDriftTypes](shapes-1.md#enabledcontroldrifttypes) | no |  | An object that categorizes the different types of drift detected for the enabled control. |

### EnabledBaselineDetails

- Kind: structure
- Details of the `EnabledBaseline` resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | The ARN of the `EnabledBaseline` resource. |
| `baselineIdentifier` | string | yes |  | The specific `Baseline` enabled as part of the `EnabledBaseline` resource. |
| `baselineVersion` | string | no |  | The enabled version of the `Baseline`. |
| `driftStatusSummary` | [EnabledBaselineDriftStatusSummary](shapes-1.md#enabledbaselinedriftstatussummary) | no |  | The drift status of the enabled baseline. |
| `targetIdentifier` | string | yes |  | The target on which to enable the `Baseline`. |
| `parentIdentifier` | string | no | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | An ARN that represents the parent `EnabledBaseline` at the Organizational Unit (OU) level, from which the child `EnabledBaseline` inherits its configuration. The value is returned by `GetEnabledBaseline`. |
| `statusSummary` | [EnablementStatusSummary](shapes-1.md#enablementstatussummary) | yes |  |  |
| `parameters` | list<[EnabledBaselineParameterSummary](shapes-1.md#enabledbaselineparametersummary)> | no |  | Shows the parameters that are applied when enabling this `Baseline`. |

### EnabledBaselineDriftStatus

- Kind: enum

| Value | Description |
|---|---|
| `IN_SYNC` |  |
| `DRIFTED` |  |

### EnabledBaselineDriftStatusSummary

- Kind: structure
- The drift summary of the enabled baseline. Amazon Web Services Control Tower reports inheritance drift when an enabled baseline configuration of a member account is different than the configuration that applies to the OU. Amazon Web Services Control Tower reports this type of drift for a parent or child enabled baseline. One way to repair this drift by resetting the parent enabled baseline, on the OU.<br>For example, you may see this type of drift if you move accounts between OUs, but the accounts are not yet (re-)enrolled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `types` | [EnabledBaselineDriftTypes](shapes-1.md#enabledbaselinedrifttypes) | no |  | The types of drift that can be detected for an enabled baseline. Amazon Web Services Control Tower detects inheritance drift on enabled baselines that apply at the OU level. |

### EnabledBaselineDriftTypes

- Kind: structure
- The types of drift that can be detected for an enabled baseline.<br>- Amazon Web Services Control Tower detects inheritance drift on the enabled baselines that target OUs: `AWSControlTowerBaseline` and `BackupBaseline`.<br>- Amazon Web Services Control Tower does not detect drift on the baselines that apply to your landing zone: `IdentityCenterBaseline`, `AuditBaseline`, `LogArchiveBaseline`, `BackupCentralVaultBaseline`, or `BackupAdminBaseline`. For more information, see [Types of baselines](https://docs.aws.amazon.com/controltower/latest/userguide/types-of-baselines.html).<br>Baselines enabled on an OU are inherited by its member accounts as child `EnabledBaseline` resources. The baseline on the OU serves as the parent `EnabledBaseline`, which governs the configuration of each child `EnabledBaseline`.<br>If the baseline configuration of a member account in an OU does not match the configuration of the parent OU, the parent and child baseline is in a state of inheritance drift. This drift could occur in the `AWSControlTowerBaseline` or the `BackupBaseline` related to that account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inheritance` | [EnabledBaselineInheritanceDrift](shapes-1.md#enabledbaselineinheritancedrift) | no |  | At least one account within the target OU does not match the baseline configuration defined on that OU. An account is in inheritance drift when it does not match the configuration of a parent OU, possibly a new parent OU, if the account is moved. |
| `source` | [EnabledBaselineSourceDrift](shapes-1.md#enabledbaselinesourcedrift) | no |  | Source drift occurs when an enabled baseline no longer matches the landing zone's configuration. |

### EnabledBaselineFilter

- Kind: structure
- A filter applied on the `ListEnabledBaseline` operation. Allowed filters are `baselineIdentifiers` and `targetIdentifiers`. The filter can be applied for either, or both.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetIdentifiers` | list<string> | no | length 1..5 | Identifiers for the targets of the `Baseline` filter operation. |
| `baselineIdentifiers` | list<string> | no | length 1..5 | Identifiers for the `Baseline` objects returned as part of the filter operation. |
| `parentIdentifiers` | list<string> | no | length 1..5 | An optional filter that sets up a list of `parentIdentifiers` to filter the results of the `ListEnabledBaseline` output. |
| `statuses` | list<[EnablementStatus](shapes-1.md#enablementstatus)> | no | length 1..1 | A list of `EnablementStatus` items. |
| `inheritanceDriftStatuses` | list<[EnabledBaselineDriftStatus](shapes-1.md#enabledbaselinedriftstatus)> | no | length 1..1 | A list of `EnabledBaselineDriftStatus` items for enabled baselines. |
| `sourceDriftStatuses` | list<[EnabledBaselineDriftStatus](shapes-1.md#enabledbaselinedriftstatus)> | no | length 1..1 | A list of `EnabledBaselineDriftStatus` items for enabled baselines. |

### EnabledBaselineInheritanceDrift

- Kind: structure
- The inheritance drift summary for the enabled baseline. Inheritance drift occurs when any accounts in the target OU do not match the baseline configuration defined on that OU.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [EnabledBaselineDriftStatus](shapes-1.md#enabledbaselinedriftstatus) | no |  | The inheritance drift status for enabled baselines. |

### EnabledBaselineParameter

- Kind: structure
- A key-value parameter to an `EnabledBaseline` resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes |  | A string denoting the parameter key. |
| `value` | document | yes |  | A low-level `Document` object of any type (for example, a Java Object). |

### EnabledBaselineParameterSummary

- Kind: structure
- Summary of an applied parameter to an `EnabledBaseline` resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes |  | A string denoting the parameter key. |
| `value` | document | yes |  | A low-level document object of any type (for example, a Java Object). |

### EnabledBaselineSourceDrift

- Kind: structure
- The source drift summary for the enabled baseline. Source drift occurs when an enabled baseline no longer matches the landing zone's configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [EnabledBaselineDriftStatus](shapes-1.md#enabledbaselinedriftstatus) | no |  | The source drift status for the enabled baseline. |

### EnabledBaselineSummary

- Kind: structure
- Returns a summary of information about an `EnabledBaseline` object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | The ARN of the `EnabledBaseline` resource |
| `baselineIdentifier` | string | yes |  | The specific baseline that is enabled as part of the `EnabledBaseline` resource. |
| `baselineVersion` | string | no |  | The enabled version of the baseline. |
| `driftStatusSummary` | [EnabledBaselineDriftStatusSummary](shapes-1.md#enabledbaselinedriftstatussummary) | no |  | The drift status of the enabled baseline. |
| `targetIdentifier` | string | yes |  | The target upon which the baseline is enabled. |
| `parentIdentifier` | string | no | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | An ARN that represents an object returned by `ListEnabledBaseline`, to describe an enabled baseline. |
| `statusSummary` | [EnablementStatusSummary](shapes-1.md#enablementstatussummary) | yes |  |  |

### EnabledControlDetails

- Kind: structure
- Information about the enabled control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | The ARN of the enabled control. |
| `controlIdentifier` | string | no | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | The control identifier of the enabled control. For information on how to find the `controlIdentifier`, see [the overview page](https://docs.aws.amazon.com/controltower/latest/APIReference/Welcome.html). |
| `targetIdentifier` | string | no | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | The ARN of the organizational unit. For information on how to find the `targetIdentifier`, see [the overview page](https://docs.aws.amazon.com/controltower/latest/APIReference/Welcome.html). |
| `statusSummary` | [EnablementStatusSummary](shapes-1.md#enablementstatussummary) | no |  | The deployment summary of the enabled control. |
| `driftStatusSummary` | [DriftStatusSummary](shapes-1.md#driftstatussummary) | no |  | The drift status of the enabled control. |
| `parentIdentifier` | string | no | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | The ARN of the parent enabled control from which this control inherits its configuration, if applicable. |
| `targetRegions` | list<[Region](shapes-1.md#region)> | no |  | Target Amazon Web Services Regions for the enabled control. |
| `parameters` | list<[EnabledControlParameterSummary](shapes-1.md#enabledcontrolparametersummary)> | no |  | Array of `EnabledControlParameter` objects. |

### EnabledControlDriftTypes

- Kind: structure
- Defines the various categories of drift that can occur for an enabled control resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inheritance` | [EnabledControlInheritanceDrift](shapes-1.md#enabledcontrolinheritancedrift) | no |  | Indicates drift related to inheritance configuration between parent and child controls. |
| `resource` | [EnabledControlResourceDrift](shapes-1.md#enabledcontrolresourcedrift) | no |  | Indicates drift related to the underlying Amazon Web Services resources managed by the control. |

### EnabledControlFilter

- Kind: structure
- A structure that returns a set of control identifiers, the control status for each control in the set, and the drift status for each control in the set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `controlIdentifiers` | list<string> | no | length 1..1 | The set of `controlIdentifier` returned by the filter. |
| `statuses` | list<[EnablementStatus](shapes-1.md#enablementstatus)> | no | length 1..1 | A list of `EnablementStatus` items. |
| `driftStatuses` | list<[DriftStatus](shapes-1.md#driftstatus)> | no | length 1..1 | A list of `DriftStatus` items. |
| `parentIdentifiers` | list<string> | no | length 1..1 | Filters enabled controls by their parent control identifiers, allowing you to find child controls of specific parent controls. |
| `inheritanceDriftStatuses` | list<[DriftStatus](shapes-1.md#driftstatus)> | no | length 1..1 | Filters enabled controls by their inheritance drift status, allowing you to find controls with specific inheritance-related drift conditions. |
| `resourceDriftStatuses` | list<[DriftStatus](shapes-1.md#driftstatus)> | no | length 1..1 | Filters enabled controls by their resource drift status, allowing you to find controls with specific resource-related drift conditions. |

### EnabledControlInheritanceDrift

- Kind: structure
- Represents drift information related to control inheritance between organizational units.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [DriftStatus](shapes-1.md#driftstatus) | no |  | The status of inheritance drift for the enabled control, indicating whether inheritance configuration matches expectations. |

### EnabledControlParameter

- Kind: structure
- A key/value pair, where `Key` is of type `String` and `Value` is of type `Document`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes |  | The key of a key/value pair. |
| `value` | document | yes |  | The value of a key/value pair. |

### EnabledControlParameterSummary

- Kind: structure
- Returns a summary of information about the parameters of an enabled control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | yes |  | The key of a key/value pair. |
| `value` | document | yes |  | The value of a key/value pair. |

### EnabledControlResourceDrift

- Kind: structure
- Represents drift information related to the underlying Amazon Web Services resources managed by the control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [DriftStatus](shapes-1.md#driftstatus) | no |  | The status of resource drift for the enabled control, indicating whether the underlying resources match the expected configuration. |

### EnabledControlSummary

- Kind: structure
- Returns a summary of information about an enabled control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | The ARN of the enabled control. |
| `controlIdentifier` | string | no | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | The `controlIdentifier` of the enabled control. |
| `targetIdentifier` | string | no | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | The ARN of the organizational unit. |
| `statusSummary` | [EnablementStatusSummary](shapes-1.md#enablementstatussummary) | no |  | A short description of the status of the enabled control. |
| `driftStatusSummary` | [DriftStatusSummary](shapes-1.md#driftstatussummary) | no |  | The drift status of the enabled control. |
| `parentIdentifier` | string | no | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | The ARN of the parent enabled control from which this control inherits its configuration, if applicable. |

### EnablementStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUCCEEDED` |  |
| `FAILED` |  |
| `UNDER_CHANGE` |  |

### EnablementStatusSummary

- Kind: structure
- The deployment summary of an `EnabledControl` or `EnabledBaseline` resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [EnablementStatus](shapes-1.md#enablementstatus) | no |  | The deployment status of the enabled resource.<br>Valid values:<br>- `SUCCEEDED`: The `EnabledControl` or `EnabledBaseline` configuration was deployed successfully.<br>- `UNDER_CHANGE`: The `EnabledControl` or `EnabledBaseline` configuration is changing.<br>- `FAILED`: The `EnabledControl` or `EnabledBaseline` configuration failed to deploy. |
| `lastOperationIdentifier` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The last operation identifier for the enabled resource. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An unexpected error occurred during processing of a request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### LandingZoneDetail

- Kind: structure
- Information about the landing zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `version` | string | yes | length 3..10; pattern `^\d+.\d+$` | The landing zone's current deployed version. |
| `remediationTypes` | list<[RemediationType](shapes-1.md#remediationtype)> | no | length 1..1 | The types of remediation actions configured for the landing zone, such as automatic drift correction or compliance enforcement. |
| `arn` | string | no | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | The ARN of the landing zone. |
| `status` | [LandingZoneStatus](shapes-1.md#landingzonestatus) | no |  | The landing zone deployment status. One of `ACTIVE`, `PROCESSING`, `FAILED`. |
| `latestAvailableVersion` | string | no | length 3..10; pattern `^\d+.\d+$` | The latest available version of the landing zone. |
| `driftStatus` | [LandingZoneDriftStatusSummary](shapes-1.md#landingzonedriftstatussummary) | no |  | The drift status of the landing zone. |
| `manifest` | document | yes |  | The landing zone manifest JSON text file that specifies the landing zone configurations. |

### LandingZoneDriftStatus

- Kind: enum

| Value | Description |
|---|---|
| `DRIFTED` |  |
| `IN_SYNC` |  |

### LandingZoneDriftStatusSummary

- Kind: structure
- The drift status summary of the landing zone.<br>If the landing zone differs from the expected configuration, it is defined to be in a state of drift. You can repair this drift by resetting the landing zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [LandingZoneDriftStatus](shapes-1.md#landingzonedriftstatus) | no |  | The drift status of the landing zone.<br>Valid values:<br>- `DRIFTED`: The landing zone deployed in this configuration does not match the configuration that Amazon Web Services Control Tower expected.<br>- `IN_SYNC`: The landing zone deployed in this configuration matches the configuration that Amazon Web Services Control Tower expected. |

### LandingZoneOperationDetail

- Kind: structure
- Information about a landing zone operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `operationType` | [LandingZoneOperationType](shapes-1.md#landingzoneoperationtype) | no |  | The landing zone operation type.<br>Valid values:<br>- `DELETE`: The `DeleteLandingZone` operation.<br>- `CREATE`: The `CreateLandingZone` operation.<br>- `UPDATE`: The `UpdateLandingZone` operation.<br>- `RESET`: The `ResetLandingZone` operation. |
| `operationIdentifier` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The `operationIdentifier` of the landing zone operation. |
| `status` | [LandingZoneOperationStatus](shapes-1.md#landingzoneoperationstatus) | no |  | Valid values:<br>- `SUCCEEDED`: The landing zone operation succeeded.<br>- `IN_PROGRESS`: The landing zone operation is in progress.<br>- `FAILED`: The landing zone operation failed. |
| `startTime` | timestamp | no |  | The landing zone operation start time. |
| `endTime` | timestamp | no |  | The landing zone operation end time. |
| `statusMessage` | string | no |  | If the operation result is FAILED, this string contains a message explaining why the operation failed. |

### LandingZoneOperationFilter

- Kind: structure
- A filter object that lets you call `ListLandingZoneOperations` with a specific filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `types` | list<[LandingZoneOperationType](shapes-1.md#landingzoneoperationtype)> | no | length 1..1 | The set of landing zone operation types selected by the filter. |
| `statuses` | list<[LandingZoneOperationStatus](shapes-1.md#landingzoneoperationstatus)> | no | length 1..1 | The statuses of the set of landing zone operations selected by the filter. |

### LandingZoneOperationStatus

- Kind: enum

| Value | Description |
|---|---|
| `SUCCEEDED` |  |
| `FAILED` |  |
| `IN_PROGRESS` |  |

### LandingZoneOperationSummary

- Kind: structure
- Returns a summary of information about a landing zone operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `operationType` | [LandingZoneOperationType](shapes-1.md#landingzoneoperationtype) | no |  | The type of the landing zone operation. |
| `operationIdentifier` | string | no | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The `operationIdentifier` of the landing zone operation. |
| `status` | [LandingZoneOperationStatus](shapes-1.md#landingzoneoperationstatus) | no |  | The status of the landing zone operation. |

### LandingZoneOperationType

- Kind: enum

| Value | Description |
|---|---|
| `DELETE` |  |
| `CREATE` |  |
| `UPDATE` |  |
| `RESET` |  |

### LandingZoneStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `PROCESSING` |  |
| `FAILED` |  |

### LandingZoneSummary

- Kind: structure
- Returns a summary of information about a landing zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | The ARN of the landing zone. |

### Region

- Kind: structure
- An Amazon Web Services Region in which Amazon Web Services Control Tower expects to find the control deployed.<br>The expected Regions are based on the Regions that are governed by the landing zone. In certain cases, a control is not actually enabled in the Region as expected, such as during drift, or [mixed governance](https://docs.aws.amazon.com/controltower/latest/userguide/region-how.html#mixed-governance).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..50 | The Amazon Web Services Region name. |

### RemediationType

- Kind: enum

| Value | Description |
|---|---|
| `INHERITANCE_DRIFT` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The request references a resource that does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- The request would cause a service quota to be exceeded. See [Service quotas](https://docs.aws.amazon.com/controltower/latest/userguide/request-an-increase.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `serviceCode` | string | no |  | The ID of the service that is associated with the error. |
| `quotaCode` | string | no |  | The ID of the service quota that was exceeded. |
| `retryAfterSeconds` | integer | no |  | The number of seconds the caller should wait before retrying. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input does not satisfy the constraints specified by an Amazon Web Services service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/controltower/service/2018-05-10/controltower-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
