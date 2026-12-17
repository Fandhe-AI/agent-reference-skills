---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/arc-zonal-shift/service/2022-10-30/arc-zonal-shift-2022-10-30.json
---

# AWS ARC - Zonal Shift data types (arc-zonal-shift)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `arc-zonal-shift`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/arc-zonal-shift/service/2022-10-30/arc-zonal-shift-2022-10-30.json#L586-L596 (shape `ControlConditionType`, lines 586-596 of the model file, verbatim):

```json
    "com.amazonaws.arczonalshift#ControlConditionType": {
      "type": "enum",
      "members": {
        "CLOUDWATCH": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "CLOUDWATCH"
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
| `message` | string | no |  |  |

### AppliedStatus

- Kind: enum

| Value | Description |
|---|---|
| `APPLIED` |  |
| `NOT_APPLIED` |  |

### AutoshiftAppliedStatus

- Kind: enum

| Value | Description |
|---|---|
| `APPLIED` |  |
| `NOT_APPLIED` |  |

### AutoshiftExecutionStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `COMPLETED` |  |

### AutoshiftInResource

- Kind: structure
- A complex structure that lists an autoshift that is currently active for a managed resource and information about the autoshift.<br>For more information, see [How zonal autoshift and practice runs work](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-autoshift.how-it-works.html) in the Amazon Application Recovery Controller Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appliedStatus` | [AutoshiftAppliedStatus](shapes-1.md#autoshiftappliedstatus) | yes |  | The `appliedStatus` field specifies which application traffic shift is in effect for a resource when there is more than one active traffic shift. There can be more than one application traffic shift in progress at the same time - that is, practice run zonal shifts, customer-initiated zonal shifts, or an autoshift. The `appliedStatus` field for a shift that is in progress for a resource can have one of two values: `APPLIED` or `NOT_APPLIED`. The zonal shift or autoshift that is currently in effect for the resource has an `appliedStatus` set to `APPLIED`.<br>The overall principle for precedence is that zonal shifts that you start as a customer take precedence autoshifts, which take precedence over practice runs. That is, customer-initiated zonal shifts > autoshifts > practice run zonal shifts.<br>For more information, see [How zonal autoshift and practice runs work](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-autoshift.how-it-works.html) in the Amazon Application Recovery Controller Developer Guide. |
| `awayFrom` | string | yes | length ..20 | The Availability Zone (for example, `use1-az1`) that traffic is shifted away from for a resource, when Amazon Web Services starts an autoshift. Until the autoshift ends, traffic for the resource is instead directed to other Availability Zones in the Amazon Web Services Region. An autoshift can end for a resource, for example, when Amazon Web Services ends the autoshift for the Availability Zone or when you disable zonal autoshift for the resource. |
| `startTime` | timestamp | yes |  | The time (UTC) when the autoshift started. |

### AutoshiftObserverNotificationStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### AutoshiftSummary

- Kind: structure
- Information about an autoshift. Amazon Web Services starts an autoshift to temporarily move traffic for a resource away from an Availability Zone in an Amazon Web Services Region when Amazon Web Services determines that there's an issue in the Availability Zone that could potentially affect customers. You can configure zonal autoshift in ARC for managed resources in your Amazon Web Services account in a Region. Supported Amazon Web Services resources are automatically registered with ARC.<br>Autoshifts are temporary. When the Availability Zone recovers, Amazon Web Services ends the autoshift, and traffic for the resource is no longer directed to the other Availability Zones in the Region.<br>You can stop an autoshift for a resource by disabling zonal autoshift.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `awayFrom` | string | yes | length ..20 | The Availability Zone (for example, `use1-az1`) that traffic is shifted away from for a resource when Amazon Web Services starts an autoshift. Until the autoshift ends, traffic for the resource is instead directed to other Availability Zones in the Amazon Web Services Region. An autoshift can end for a resource, for example, when Amazon Web Services ends the autoshift for the Availability Zone or when you disable zonal autoshift for the resource. |
| `endTime` | timestamp | no |  | The time (in UTC) when the autoshift ended. |
| `startTime` | timestamp | yes |  | The time (in UTC) when the autoshift started. |
| `status` | [AutoshiftExecutionStatus](shapes-1.md#autoshiftexecutionstatus) | yes |  | The status for an autoshift. |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request could not be processed because of conflict in the current state of the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `reason` | [ConflictExceptionReason](shapes-1.md#conflictexceptionreason) | yes |  | The reason for the conflict exception. |
| `zonalShiftId` | string | no |  | The zonal shift ID associated with the conflict exception. |

### ConflictExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `ZonalShiftAlreadyExists` |  |
| `ZonalShiftStatusNotActive` |  |
| `SimultaneousZonalShiftsConflict` |  |
| `PracticeConfigurationAlreadyExists` |  |
| `AutoShiftEnabled` |  |
| `PracticeConfigurationDoesNotExist` |  |
| `ZonalAutoshiftActive` |  |
| `PracticeOutcomeAlarmsRed` |  |
| `PracticeBlockingAlarmsRed` |  |
| `PracticeInBlockedDates` |  |
| `PracticeInBlockedWindows` |  |
| `PracticeOutsideAllowedWindows` |  |

### ControlCondition

- Kind: structure
- A control condition is an alarm that you specify for a practice run. When you configure practice runs with zonal autoshift for a resource, you specify Amazon CloudWatch alarms, which you create in CloudWatch to use with the practice run. The alarms that you specify are an outcome alarm, to monitor application health during practice runs and, optionally, a blocking alarm, to block practice runs from starting or to interrupt a practice run in progress.<br>Control condition alarms do not apply for autoshifts.<br>For more information, see [Considerations when you configure zonal autoshift](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-autoshift.considerations.html) in the Amazon Application Recovery Controller Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [ControlConditionType](shapes-1.md#controlconditiontype) | yes |  | The type of alarm specified for a practice run. You can only specify Amazon CloudWatch alarms for practice runs, so the only valid value is `CLOUDWATCH`. |
| `alarmIdentifier` | string | yes | length 8..1024; pattern `^.*$` | The Amazon Resource Name (ARN) for an Amazon CloudWatch alarm that you specify as a control condition for a practice run. |

### ControlConditionType

- Kind: enum

| Value | Description |
|---|---|
| `CLOUDWATCH` |  |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- There was an internal server error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ManagedResourceSummary

- Kind: structure
- A complex structure for a managed resource in an Amazon Web Services account with information about zonal shifts and autoshifts.<br>You can start a zonal shift in ARC for a managed resource to temporarily move traffic for the resource away from an Availability Zone in an Amazon Web Services Region. You can also configure zonal autoshift for a managed resource.<br>Note:<br>At this time, managed resources are Amazon EC2 Auto Scaling groups, Amazon Elastic Kubernetes Service, Network Load Balancers, and Application Load Balancer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 8..1024; pattern `^arn:.*$` | The Amazon Resource Name (ARN) for the managed resource. |
| `name` | string | no | length 1..256 | The name of the managed resource. |
| `availabilityZones` | list<string> | yes |  | The Availability Zones that a resource is deployed in. |
| `appliedWeights` | map<string, float> | no |  | A collection of key-value pairs that indicate whether resources are active in Availability Zones or not. The key name is the Availability Zone where the resource is deployed. The value is 1 or 0. |
| `zonalShifts` | list<[ZonalShiftInResource](shapes-1.md#zonalshiftinresource)> | no |  | An array of the zonal shifts for a resource. |
| `autoshifts` | list<[AutoshiftInResource](shapes-1.md#autoshiftinresource)> | no |  | An array of the autoshifts that have been completed for a resource. |
| `zonalAutoshiftStatus` | [ZonalAutoshiftStatus](shapes-1.md#zonalautoshiftstatus) | no |  | The status of autoshift for a resource. When you configure zonal autoshift for a resource, you can set the value of the status to `ENABLED` or `DISABLED`. |
| `practiceRunStatus` | [ZonalAutoshiftStatus](shapes-1.md#zonalautoshiftstatus) | no |  | This status tracks whether a practice run configuration exists for a resource. When you configure a practice run for a resource so that a practice run configuration exists, ARC sets this value to `ENABLED`. If a you have not configured a practice run for the resource, or delete a practice run configuration, ARC sets the value to `DISABLED`.<br>ARC updates this status; you can't set a practice run status to `ENABLED` or `DISABLED`. |

### PracticeRunConfiguration

- Kind: structure
- A practice run configuration for a resource includes the Amazon CloudWatch alarms that you've specified for a practice run, as well as any blocked dates or blocked windows for the practice run. When a resource has a practice run configuration, ARC shifts traffic for the resource weekly for practice runs.<br>Practice runs are required for zonal autoshift. The zonal shifts that ARC starts for practice runs help you to ensure that shifting away traffic from an Availability Zone during an autoshift is safe for your application.<br>You can update or delete a practice run configuration. Before you delete a practice run configuration, you must disable zonal autoshift for the resource. A practice run configuration is required when zonal autoshift is enabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `blockingAlarms` | list<[ControlCondition](shapes-1.md#controlcondition)> | no | length 0..10 | Blocking alarms for practice runs are optional alarms that you can specify that block practice runs when one or more of the alarms is in an `ALARM` state. |
| `outcomeAlarms` | list<[ControlCondition](shapes-1.md#controlcondition)> | yes | length 1..10 | Outcome alarms for practice runs are alarms that you specify that end a practice run when one or more of the alarms is in an `ALARM` state. |
| `blockedWindows` | list<string> | no | length 0..15 | An array of one or more windows of days and times that you can block ARC from starting practice runs for a resource.<br>Specify the blocked windows in UTC, using the format `DAY:HH:MM-DAY:HH:MM`, separated by spaces. For example, `MON:18:30-MON:19:30 TUE:18:30-TUE:19:30`.<br>The `blockedWindows` have to start and end on the same day. Windows that span multiple days aren't supported. |
| `allowedWindows` | list<string> | no | length 0..15 | An array of one or more windows of days and times that you can allow ARC to start practice runs for a resource.<br>For example, say you want to allow practice runs only on Wednesdays and Fridays from noon to 5 p.m. For this scenario, you could set the following recurring days and times as allowed windows, for example: `Wed-12:00-Wed:17:00 Fri-12:00-Fri:17:00`.<br>The `allowedWindows` have to start and end on the same day. Windows that span multiple days aren't supported. |
| `blockedDates` | list<string> | no | length 0..15; model default `[]` | An array of one or more dates that you can specify when Amazon Web Services does not start practice runs for a resource.<br>Specify blocked dates, in UTC, in the format `YYYY-MM-DD`, separated by spaces. |

### PracticeRunOutcome

- Kind: enum

| Value | Description |
|---|---|
| `FAILED` |  |
| `INTERRUPTED` |  |
| `PENDING` |  |
| `SUCCEEDED` |  |
| `CAPACITY_CHECK_FAILED` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The input requested a resource that was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### ShiftType

- Kind: enum

| Value | Description |
|---|---|
| `ZONAL_SHIFT` |  |
| `PRACTICE_RUN` |  |
| `FIS_EXPERIMENT` |  |
| `ZONAL_AUTOSHIFT` |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints specified by an Amazon Web Services service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `reason` | [ValidationExceptionReason](shapes-1.md#validationexceptionreason) | yes |  | The reason for the validation exception. |

### ValidationExceptionReason

- Kind: enum

| Value | Description |
|---|---|
| `InvalidExpiresIn` |  |
| `InvalidStatus` |  |
| `MissingValue` |  |
| `InvalidToken` |  |
| `InvalidResourceIdentifier` |  |
| `InvalidAz` |  |
| `UnsupportedAz` |  |
| `InvalidAlarmCondition` |  |
| `InvalidConditionType` |  |
| `InvalidPracticeBlocker` |  |
| `FISExperimentUpdateNotAllowed` |  |
| `AutoshiftUpdateNotAllowed` |  |
| `UnsupportedPracticeCancelShiftType` |  |
| `InvalidPracticeAllowedWindow` |  |
| `InvalidPracticeWindows` |  |

### ZonalAutoshiftStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### ZonalShiftInResource

- Kind: structure
- A complex structure that lists the zonal shifts for a managed resource and their statuses for the resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appliedStatus` | [AppliedStatus](shapes-1.md#appliedstatus) | yes |  | The `appliedStatus` field specifies which application traffic shift is in effect for a resource when there is more than one active traffic shift. There can be more than one application traffic shift in progress at the same time - that is, practice run zonal shifts, customer-initiated zonal shifts, or an autoshift. The `appliedStatus` field for a shift that is in progress for a resource can have one of two values: `APPLIED` or `NOT_APPLIED`. The zonal shift or autoshift that is currently in effect for the resource has an `appliedStatus` set to `APPLIED`.<br>The overall principle for precedence is that zonal shifts that you start as a customer take precedence autoshifts, which take precedence over practice runs. That is, customer-initiated zonal shifts > autoshifts > practice run zonal shifts.<br>For more information, see [How zonal autoshift and practice runs work](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-autoshift.how-it-works.html) in the Amazon Application Recovery Controller Developer Guide. |
| `zonalShiftId` | string | yes | length 6..36; pattern `^[A-Za-z0-9-]+$` | The identifier of a zonal shift. |
| `resourceIdentifier` | string | yes | length 8..1024 | The identifier for the resource to include in a zonal shift. The identifier is the Amazon Resource Name (ARN) for the resource.<br>Amazon Application Recovery Controller currently supports enabling the following resources for zonal shift and zonal autoshift:<br>- [Amazon EC2 Auto Scaling groups](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.resource-types.ec2-auto-scaling-groups.html)<br>- [Amazon Elastic Kubernetes Service](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.resource-types.eks.html)<br>- [Application Load Balancer](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.resource-types.app-load-balancers.html)<br>- [Network Load Balancer](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.resource-types.network-load-balancers.html) |
| `awayFrom` | string | yes | length ..20 | The Availability Zone (for example, `use1-az1`) that traffic is moved away from for a resource when you start a zonal shift. Until the zonal shift expires or you cancel it, traffic for the resource is instead moved to other Availability Zones in the Amazon Web Services Region. |
| `expiryTime` | timestamp | yes |  | The expiry time (expiration time) for a customer-initiated zonal shift. A zonal shift is temporary and must be set to expire when you start the zonal shift. You can initially set a zonal shift to expire in a maximum of three days (72 hours). However, you can update a zonal shift to set a new expiration at any time.<br>When you start a zonal shift, you specify how long you want it to be active, which ARC converts to an expiry time (expiration time). You can cancel a zonal shift when you're ready to restore traffic to the Availability Zone, or just wait for it to expire. Or you can update the zonal shift to specify another length of time to expire in. |
| `startTime` | timestamp | yes |  | The time (UTC) when the zonal shift starts. |
| `comment` | string | yes | length ..128 | A comment that you enter for a customer-initiated zonal shift. Only the latest comment is retained; no comment history is maintained. That is, a new comment overwrites any existing comment string. |
| `shiftType` | [ShiftType](shapes-1.md#shifttype) | no |  | Defines the zonal shift type. |
| `practiceRunOutcome` | [PracticeRunOutcome](shapes-1.md#practicerunoutcome) | no |  | The outcome, or end state, returned for a practice run. The following values can be returned:<br>- PENDING: Outcome value when a practice run is in progress.<br>- SUCCEEDED: Outcome value when the outcome alarm specified for the practice run configuration does not go into an `ALARM` state during the practice run, and the practice run was not interrupted before it completed the expected 30 minute zonal shift.<br>- INTERRUPTED: Outcome value when the practice run was stopped before the expected 30 minute zonal shift duration, or there was another problem with the practice run that created an inconclusive outcome.<br>- FAILED: Outcome value when the outcome alarm specified for the practice run configuration goes into an `ALARM` state during the practice run, and the practice run was not interrupted before it completed.<br>- CAPACITY_CHECK_FAILED: The check for balanced capacity across Availability Zones for your load balancing and Auto Scaling group resources failed.<br>For more information about practice run outcomes, see [Considerations when you configure zonal autoshift](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-autoshift.configure.html) in the Amazon Application Recovery Controller Developer Guide. |

### ZonalShiftStatus

- Kind: enum

| Value | Description |
|---|---|
| `ACTIVE` |  |
| `EXPIRED` |  |
| `CANCELED` |  |

### ZonalShiftSummary

- Kind: structure
- Lists information about zonal shifts in Amazon Application Recovery Controller, including zonal shifts that you start yourself and zonal shifts that ARC starts on your behalf for practice runs with zonal autoshift.<br>Zonal shifts are temporary, including customer-initiated zonal shifts and the zonal autoshift practice run zonal shifts that ARC starts weekly, on your behalf. A zonal shift that a customer starts can be active for up to three days (72 hours). A practice run zonal shift has a 30 minute duration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `zonalShiftId` | string | yes | length 6..36; pattern `^[A-Za-z0-9-]+$` | The identifier of a zonal shift. |
| `resourceIdentifier` | string | yes | length 8..1024 | The identifier for the resource to include in a zonal shift. The identifier is the Amazon Resource Name (ARN) for the resource.<br>Amazon Application Recovery Controller currently supports enabling the following resources for zonal shift and zonal autoshift:<br>- [Amazon EC2 Auto Scaling groups](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.resource-types.ec2-auto-scaling-groups.html)<br>- [Amazon Elastic Kubernetes Service](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.resource-types.eks.html)<br>- [Application Load Balancers](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.resource-types.app-load-balancers.html)<br>- [Network Load Balancers](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.resource-types.network-load-balancers.html) |
| `awayFrom` | string | yes | length ..20 | The Availability Zone (for example, `use1-az1`) that traffic is moved away from for a resource when you start a zonal shift. Until the zonal shift expires or you cancel it, traffic for the resource is instead moved to other Availability Zones in the Amazon Web Services Region. |
| `expiryTime` | timestamp | yes |  | The expiry time (expiration time) for a customer-initiated zonal shift. A zonal shift is temporary and must be set to expire when you start the zonal shift. You can initially set a zonal shift to expire in a maximum of three days (72 hours). However, you can update a zonal shift to set a new expiration at any time.<br>When you start a zonal shift, you specify how long you want it to be active, which ARC converts to an expiry time (expiration time). You can cancel a zonal shift when you're ready to restore traffic to the Availability Zone, or just wait for it to expire. Or you can update the zonal shift to specify another length of time to expire in. |
| `startTime` | timestamp | yes |  | The time (UTC) when the zonal shift starts. |
| `status` | [ZonalShiftStatus](shapes-1.md#zonalshiftstatus) | yes |  | A status for a zonal shift.<br>The `Status` for a zonal shift can have one of the following values:<br>- ACTIVE: The zonal shift has been started and is active.<br>- EXPIRED: The zonal shift has expired (the expiry time was exceeded).<br>- CANCELED: The zonal shift was canceled. |
| `comment` | string | yes | length ..128 | A comment that you enter about the zonal shift. Only the latest comment is retained; no comment history is maintained. That is, a new comment overwrites any existing comment string. |
| `shiftType` | [ShiftType](shapes-1.md#shifttype) | no |  | Defines the zonal shift type. |
| `practiceRunOutcome` | [PracticeRunOutcome](shapes-1.md#practicerunoutcome) | no |  | The outcome, or end state, of a practice run. The following values can be returned:<br>- PENDING: Outcome value when the practice run is in progress.<br>- SUCCEEDED: Outcome value when the outcome alarm specified for the practice run configuration does not go into an `ALARM` state during the practice run, and the practice run was not interrupted before it completed.<br>- INTERRUPTED: Outcome value when the practice run did not run for the expected 30 minutes or there was another problem with the practice run that created an inconclusive outcome.<br>- FAILED: Outcome value when the outcome alarm specified for the practice run configuration goes into an `ALARM` state during the practice run, and the practice run was not interrupted before it completed.<br>- CAPACITY_CHECK_FAILED: The check for balanced capacity across Availability Zones for your load balancing and Auto Scaling group resources failed.<br>For more information about practice run outcomes, see [Considerations when you configure zonal autoshift](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-autoshift.configure.html) in the Amazon Application Recovery Controller Developer Guide. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/arc-zonal-shift/service/2022-10-30/arc-zonal-shift-2022-10-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
