---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/arc-zonal-shift/service/2022-10-30/arc-zonal-shift-2022-10-30.json
---

# AWS ARC - Zonal Shift operations (arc-zonal-shift)

## Signature / Usage

Operations of `arc-zonal-shift` (sdkId `ARC Zonal Shift`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CancelPracticeRun`, built from the `smithy.api#http` trait; no values or body.

```http
DELETE /practiceruns/{zonalShiftId} HTTP/1.1
```

## Options / Props

### `CancelPracticeRun`

- Cancel an in-progress practice run zonal shift in Amazon Application Recovery Controller.
- HTTP: `DELETE /practiceruns/{zonalShiftId}` (success 200)
- CLI: `aws arc-zonal-shift cancel-practice-run`
- boto3: `cancel_practice_run` (client `arc-zonal-shift`)
- IAM actions: `arc-zonal-shift:CancelPracticeRun`
- Idempotent

Request (`CancelPracticeRunRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `zonalShiftId` | string | uri | yes | length 6..36; pattern `^[A-Za-z0-9-]+$` | The identifier of a practice run zonal shift in Amazon Application Recovery Controller that you want to cancel. |

Response (`CancelPracticeRunResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `zonalShiftId` | string | body | length 6..36; pattern `^[A-Za-z0-9-]+$` | The identifier of the practice run zonal shift in Amazon Application Recovery Controller that was canceled. |
| `resourceIdentifier` | string | body | length 8..1024 | The identifier for the resource that you canceled a practice run zonal shift for. The identifier is the Amazon Resource Name (ARN) for the resource. |
| `awayFrom` | string | body | length ..20 | The Availability Zone (for example, `use1-az1`) that traffic was moved away from for a resource that you specified for the practice run. |
| `expiryTime` | timestamp | body |  | The expiry time (expiration time) for an on-demand practice run zonal shift is 30 minutes from the time when you start the practice run, unless you cancel it before that time. However, be aware that the `expiryTime` field for practice run zonal shifts always has a value of 1 minute. |
| `startTime` | timestamp | body |  | The time (UTC) when the zonal shift starts. |
| `status` | [ZonalShiftStatus](shapes-1.md#zonalshiftstatus) | body |  | A status for the practice run that you canceled (expected status is CANCELED).<br>The `Status` for a practice run zonal shift can have one of the following values: |
| `comment` | string | body | length ..128 | The initial comment that you entered about the practice run. Be aware that this comment can be overwritten by Amazon Web Services if the automatic check for balanced capacity fails. For more information, see [Capacity checks for practice runs](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-autoshift.how-it-works.capacity-check.html) in the Amazon Application Recovery Controller Developer Guide. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CancelZonalShift`

- Cancel a zonal shift in Amazon Application Recovery Controller. To cancel the zonal shift, specify the zonal shift ID.<br>A zonal shift can be one that you've started for a resource in your Amazon Web Services account in an Amazon Web Services Region, or it can be a zonal shift started by a practice run with zonal autoshift.
- HTTP: `DELETE /zonalshifts/{zonalShiftId}` (success 200)
- CLI: `aws arc-zonal-shift cancel-zonal-shift`
- boto3: `cancel_zonal_shift` (client `arc-zonal-shift`)
- IAM actions: `arc-zonal-shift:CancelZonalShift`

Request (`CancelZonalShiftRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `zonalShiftId` | string | uri | yes | length 6..36; pattern `^[A-Za-z0-9-]+$` | The internally-generated identifier of a zonal shift. |

Response (`ZonalShift`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `zonalShiftId` | string | body | length 6..36; pattern `^[A-Za-z0-9-]+$` | The identifier of a zonal shift. |
| `resourceIdentifier` | string | body | length 8..1024 | The identifier for the resource that Amazon Web Services shifts traffic for. The identifier is the Amazon Resource Name (ARN) for the resource.<br>Amazon Application Recovery Controller currently supports enabling the following resources for zonal shift and zonal autoshift:<br>- [Amazon EC2 Auto Scaling groups](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.resource-types.ec2-auto-scaling-groups.html)<br>- [Amazon Elastic Kubernetes Service](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.resource-types.eks.html)<br>- [Application Load Balancer](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.resource-types.app-load-balancers.html)<br>- [Network Load Balancer](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.resource-types.network-load-balancers.html) |
| `awayFrom` | string | body | length ..20 | The Availability Zone (for example, `use1-az1`) that traffic is moved away from for a resource when you start a zonal shift. Until the zonal shift expires or you cancel it, traffic for the resource is instead moved to other Availability Zones in the Amazon Web Services Region. |
| `expiryTime` | timestamp | body |  | The expiry time (expiration time) for a customer-initiated zonal shift. A zonal shift is temporary and must be set to expire when you start the zonal shift. You can initially set a zonal shift to expire in a maximum of three days (72 hours). However, you can update a zonal shift to set a new expiration at any time.<br>When you start a zonal shift, you specify how long you want it to be active, which ARC converts to an expiry time (expiration time). You can cancel a zonal shift when you're ready to restore traffic to the Availability Zone, or just wait for it to expire. Or you can update the zonal shift to specify another length of time to expire in. |
| `startTime` | timestamp | body |  | The time (UTC) when the zonal shift starts. |
| `status` | [ZonalShiftStatus](shapes-1.md#zonalshiftstatus) | body |  | A status for a zonal shift.<br>The `Status` for a zonal shift can have one of the following values:<br>- ACTIVE: The zonal shift has been started and is active.<br>- EXPIRED: The zonal shift has expired (the expiry time was exceeded).<br>- CANCELED: The zonal shift was canceled. |
| `comment` | string | body | length ..128 | A comment that you enter about the zonal shift. Only the latest comment is retained; no comment history is maintained. A new comment overwrites any existing comment string. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreatePracticeRunConfiguration`

- A practice run configuration for zonal autoshift is required when you enable zonal autoshift. A practice run configuration includes specifications for blocked dates and blocked time windows, and for Amazon CloudWatch alarms that you create to use with practice runs. The alarms that you specify are an outcome alarm, to monitor application health during practice runs and, optionally, a blocking alarm, to block practice runs from starting.<br>When a resource has a practice run configuration, ARC starts zonal shifts for the resource weekly, to shift traffic for practice runs. Practice runs help you to ensure that shifting away traffic from an Availability Zone during an autoshift is safe for your application.<br>For more information, see [Considerations when you configure zonal autoshift](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-autoshift.considerations.html) in the Amazon Application Recovery Controller Developer Guide.
- HTTP: `POST /configuration` (success 201)
- CLI: `aws arc-zonal-shift create-practice-run-configuration`
- boto3: `create_practice_run_configuration` (client `arc-zonal-shift`)
- IAM actions: `arc-zonal-shift:CreatePracticeRunConfiguration`

Request (`CreatePracticeRunConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceIdentifier` | string | body | yes | length 8..1024 | The identifier of the resource that Amazon Web Services shifts traffic for with a practice run zonal shift. The identifier is the Amazon Resource Name (ARN) for the resource.<br>Amazon Application Recovery Controller currently supports enabling the following resources for zonal shift and zonal autoshift:<br>- [Amazon EC2 Auto Scaling groups](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.resource-types.ec2-auto-scaling-groups.html)<br>- [Amazon Elastic Kubernetes Service](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.resource-types.eks.html)<br>- [Application Load Balancer](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.resource-types.app-load-balancers.html)<br>- [Network Load Balancer](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.resource-types.network-load-balancers.html) |
| `blockedWindows` | list<string> | body | no | length 0..15 | Optionally, you can block ARC from starting practice runs for specific windows of days and times.<br>The format for blocked windows is: DAY:HH:SS-DAY:HH:SS. Keep in mind, when you specify dates, that dates and times for practice runs are in UTC. Also, be aware of potential time adjustments that might be required for daylight saving time differences. Separate multiple blocked windows with spaces.<br>For example, say you run business report summaries three days a week. For this scenario, you could set the following recurring days and times as blocked windows, for example: `Mon:00:00-Mon:10:00 Wed-20:30-Wed:21:30 Fri-20:30-Fri:21:30`.<br>Important:<br>The `blockedWindows` have to start and end on the same day. Windows that span multiple days aren't supported. |
| `blockedDates` | list<string> | body | no | length 0..15 | Optionally, you can block ARC from starting practice runs for a resource on specific calendar dates.<br>The format for blocked dates is: YYYY-MM-DD. Keep in mind, when you specify dates, that dates and times for practice runs are in UTC. Separate multiple blocked dates with spaces.<br>For example, if you have an application update scheduled to launch on May 1, 2024, and you don't want practice runs to shift traffic away at that time, you could set a blocked date for `2024-05-01`. |
| `blockingAlarms` | list<[ControlCondition](shapes-1.md#controlcondition)> | body | no | length 0..10 | Blocking alarms for practice runs are optional alarms that you can specify that block practice runs when one or more of the alarms is in an `ALARM` state. |
| `allowedWindows` | list<string> | body | no | length 0..15 | Optionally, you can allow ARC to start practice runs for specific windows of days and times.<br>The format for allowed windows is: DAY:HH:SS-DAY:HH:SS. Keep in mind, when you specify dates, that dates and times for practice runs are in UTC. Also, be aware of potential time adjustments that might be required for daylight saving time differences. Separate multiple allowed windows with spaces.<br>For example, say you want to allow practice runs only on Wednesdays and Fridays from noon to 5 p.m. For this scenario, you could set the following recurring days and times as allowed windows, for example: `Wed-12:00-Wed:17:00 Fri-12:00-Fri:17:00`.<br>Important:<br>The `allowedWindows` have to start and end on the same day. Windows that span multiple days aren't supported. |
| `outcomeAlarms` | list<[ControlCondition](shapes-1.md#controlcondition)> | body | yes | length 1..10 | Outcome alarms for practice runs are alarms that you specify that end a practice run when one or more of the alarms is in an `ALARM` state.<br>Configure one or more of these alarms to monitor the health of your application when traffic is shifted away from an Availability Zone during each practice run. You should configure these alarms to go into an `ALARM` state if you want to stop a zonal shift, to let traffic for the resource return to the original Availability Zone. |

Response (`CreatePracticeRunConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | length 8..1024; pattern `^arn:.*$` | The Amazon Resource Name (ARN) of the resource that you configured the practice run for. |
| `name` | string | body | length 1..256 | The name of the resource that you configured the practice run for. |
| `zonalAutoshiftStatus` | [ZonalAutoshiftStatus](shapes-1.md#zonalautoshiftstatus) | body |  | The status for zonal autoshift for a resource. When you specify `ENABLED` for the autoshift status, Amazon Web Services shifts traffic away from shifts away application resource traffic from an Availability Zone, on your behalf, when internal telemetry indicates that there is an Availability Zone impairment that could potentially impact customers.<br>When you enable zonal autoshift, you must also configure practice runs for the resource. |
| `practiceRunConfiguration` | [PracticeRunConfiguration](shapes-1.md#practicerunconfiguration) | body |  | A practice run configuration for a resource. Configurations include the outcome alarm that you specify for practice runs, and, optionally, a blocking alarm and blocking dates and windows. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeletePracticeRunConfiguration`

- Deletes the practice run configuration for a resource. Before you can delete a practice run configuration for a resource., you must disable zonal autoshift for the resource. Practice runs must be configured for zonal autoshift to be enabled.
- HTTP: `DELETE /configuration/{resourceIdentifier}` (success 200)
- CLI: `aws arc-zonal-shift delete-practice-run-configuration`
- boto3: `delete_practice_run_configuration` (client `arc-zonal-shift`)
- IAM actions: `arc-zonal-shift:DeletePracticeRunConfiguration`
- Idempotent

Request (`DeletePracticeRunConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceIdentifier` | string | uri | yes | length 8..1024 | The identifier for the resource that you want to delete the practice run configuration for. The identifier is the Amazon Resource Name (ARN) for the resource. |

Response (`DeletePracticeRunConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | length 8..1024; pattern `^arn:.*$` | The Amazon Resource Name (ARN) of the resource that you deleted the practice run for. |
| `name` | string | body | length 1..256 | The name of the resource that you deleted the practice run for. |
| `zonalAutoshiftStatus` | [ZonalAutoshiftStatus](shapes-1.md#zonalautoshiftstatus) | body |  | The status of zonal autoshift for the resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAutoshiftObserverNotificationStatus`

- Returns the status of the autoshift observer notification. Autoshift observer notifications notify you through Amazon EventBridge when there is an autoshift event for zonal autoshift. The status can be `ENABLED` or `DISABLED`. When `ENABLED`, a notification is sent when an autoshift is triggered. When `DISABLED`, notifications are not sent.
- HTTP: `GET /autoshift-observer-notification` (success 200)
- CLI: `aws arc-zonal-shift get-autoshift-observer-notification-status`
- boto3: `get_autoshift_observer_notification_status` (client `arc-zonal-shift`)
- IAM actions: `arc-zonal-shift:GetAutoshiftObserverNotificationStatus`
- Read-only

Request (`GetAutoshiftObserverNotificationStatusRequest`):

(no members)

Response (`GetAutoshiftObserverNotificationStatusResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [AutoshiftObserverNotificationStatus](shapes-1.md#autoshiftobservernotificationstatus) | body |  | The status of autoshift observer notification. If the status is `ENABLED`, ARC includes all autoshift events when you use the Amazon EventBridge pattern `Autoshift In Progress`. When the status is `DISABLED`, ARC includes only autoshift events for autoshifts when one or more of your resources is included in the autoshift. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetManagedResource`

- Get information about a resource that's been registered for zonal shifts with Amazon Application Recovery Controller in this Amazon Web Services Region. Resources that are registered for zonal shifts are managed resources in ARC. You can start zonal shifts and configure zonal autoshift for managed resources.
- HTTP: `GET /managedresources/{resourceIdentifier}` (success 200)
- CLI: `aws arc-zonal-shift get-managed-resource`
- boto3: `get_managed_resource` (client `arc-zonal-shift`)
- IAM actions: `arc-zonal-shift:GetManagedResource`
- Read-only

Request (`GetManagedResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceIdentifier` | string | uri | yes | length 8..1024 | The identifier for the resource that Amazon Web Services shifts traffic for. The identifier is the Amazon Resource Name (ARN) for the resource.<br>Amazon Application Recovery Controller currently supports enabling the following resources for zonal shift and zonal autoshift:<br>- [Amazon EC2 Auto Scaling groups](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.resource-types.ec2-auto-scaling-groups.html)<br>- [Amazon Elastic Kubernetes Service](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.resource-types.eks.html)<br>- [Application Load Balancer](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.resource-types.app-load-balancers.html)<br>- [Network Load Balancer](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.resource-types.network-load-balancers.html) |

Response (`GetManagedResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | length 8..1024; pattern `^arn:.*$` | The Amazon Resource Name (ARN) for the resource. |
| `name` | string | body | length 1..256 | The name of the resource. |
| `appliedWeights` | map<string, float> | body |  | A collection of key-value pairs that indicate whether resources are active in Availability Zones or not. The key name is the Availability Zone where the resource is deployed. The value is 1 or 0. |
| `zonalShifts` | list<[ZonalShiftInResource](shapes-1.md#zonalshiftinresource)> | body |  | The zonal shifts that are currently active for a resource. |
| `autoshifts` | list<[AutoshiftInResource](shapes-1.md#autoshiftinresource)> | body |  | An array of the autoshifts that are active for the resource. |
| `practiceRunConfiguration` | [PracticeRunConfiguration](shapes-1.md#practicerunconfiguration) | body |  | The practice run configuration for zonal autoshift that's associated with the resource. |
| `zonalAutoshiftStatus` | [ZonalAutoshiftStatus](shapes-1.md#zonalautoshiftstatus) | body |  | The status for zonal autoshift for a resource. When the autoshift status is `ENABLED`, Amazon Web Services shifts traffic for a resource away from an Availability Zone, on your behalf, when Amazon Web Services determines that there's an issue in the Availability Zone that could potentially affect customers. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListAutoshifts`

- Returns the autoshifts for an Amazon Web Services Region. By default, the call returns only `ACTIVE` autoshifts. Optionally, you can specify the `status` parameter to return `COMPLETED` autoshifts.
- HTTP: `GET /autoshifts` (success 200)
- CLI: `aws arc-zonal-shift list-autoshifts`
- boto3: `list_autoshifts` (client `arc-zonal-shift`)
- IAM actions: `arc-zonal-shift:ListAutoshifts`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListAutoshiftsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no |  | Specifies that you want to receive the next page of results. Valid only if you received a `nextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `nextToken` response to request the next page of results. |
| `status` | [AutoshiftExecutionStatus](shapes-1.md#autoshiftexecutionstatus) | query `status` | no |  | The status of the autoshift. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The number of objects that you want to return with this call. |

Response (`ListAutoshiftsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[AutoshiftSummary](shapes-1.md#autoshiftsummary)> | body |  | The items in the response list. |
| `nextToken` | string | body |  | Specifies that you want to receive the next page of results. Valid only if you received a `nextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `nextToken` response to request the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListManagedResources`

- Lists all the resources in your Amazon Web Services account in this Amazon Web Services Region that are managed for zonal shifts in Amazon Application Recovery Controller, and information about them. The information includes the zonal autoshift status for the resource, as well as the Amazon Resource Name (ARN), the Availability Zones that each resource is deployed in, and the resource name.
- HTTP: `GET /managedresources` (success 200)
- CLI: `aws arc-zonal-shift list-managed-resources`
- boto3: `list_managed_resources` (client `arc-zonal-shift`)
- IAM actions: `arc-zonal-shift:ListManagedResources`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListManagedResourcesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no |  | Specifies that you want to receive the next page of results. Valid only if you received a `nextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `nextToken` response to request the next page of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The number of objects that you want to return with this call. |

Response (`ListManagedResourcesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[ManagedResourceSummary](shapes-1.md#managedresourcesummary)> | body |  | The items in the response list. |
| `nextToken` | string | body |  | Specifies that you want to receive the next page of results. Valid only if you received a `nextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `nextToken` response to request the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListZonalShifts`

- Lists all active and completed zonal shifts in Amazon Application Recovery Controller in your Amazon Web Services account in this Amazon Web Services Region. `ListZonalShifts` returns customer-initiated zonal shifts, as well as practice run zonal shifts that ARC started on your behalf for zonal autoshift.<br>For more information about listing autoshifts, see [">ListAutoshifts](https://docs.aws.amazon.com/arc-zonal-shift/latest/api/API_ListAutoshifts.html).
- HTTP: `GET /zonalshifts` (success 200)
- CLI: `aws arc-zonal-shift list-zonal-shifts`
- boto3: `list_zonal_shifts` (client `arc-zonal-shift`)
- IAM actions: `arc-zonal-shift:ListZonalShifts`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListZonalShiftsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no |  | Specifies that you want to receive the next page of results. Valid only if you received a `nextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `nextToken` response to request the next page of results. |
| `status` | [ZonalShiftStatus](shapes-1.md#zonalshiftstatus) | query `status` | no |  | A status for a zonal shift.<br>The `Status` for a zonal shift can have one of the following values:<br>- ACTIVE: The zonal shift has been started and is active.<br>- EXPIRED: The zonal shift has expired (the expiry time was exceeded).<br>- CANCELED: The zonal shift was canceled. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The number of objects that you want to return with this call. |
| `resourceIdentifier` | string | query `resourceIdentifier` | no | length 8..1024 | The identifier for the resource that you want to list zonal shifts for. The identifier is the Amazon Resource Name (ARN) for the resource. |

Response (`ListZonalShiftsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[ZonalShiftSummary](shapes-1.md#zonalshiftsummary)> | body |  | The items in the response list. |
| `nextToken` | string | body |  | Specifies that you want to receive the next page of results. Valid only if you received a `nextToken` response in the previous request. If you did, it indicates that more output is available. Set this parameter to the value provided by the previous call's `nextToken` response to request the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartPracticeRun`

- Start an on-demand practice run zonal shift in Amazon Application Recovery Controller. With zonal autoshift enabled, you can start an on-demand practice run to verify preparedness at any time. Amazon Web Services also runs automated practice runs about weekly when you have enabled zonal autoshift.<br>For more information, see [Considerations when you configure zonal autoshift](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-autoshift.considerations.html) in the Amazon Application Recovery Controller Developer Guide.
- HTTP: `POST /practiceruns` (success 200)
- CLI: `aws arc-zonal-shift start-practice-run`
- boto3: `start_practice_run` (client `arc-zonal-shift`)
- IAM actions: `arc-zonal-shift:StartPracticeRun`

Request (`StartPracticeRunRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceIdentifier` | string | body | yes | length 8..1024 | The identifier for the resource that you want to start a practice run zonal shift for. The identifier is the Amazon Resource Name (ARN) for the resource. |
| `awayFrom` | string | body | yes | length ..20 | The Availability Zone (for example, `use1-az1`) that traffic is shifted away from for the resource that you specify for the practice run. |
| `comment` | string | body | yes | length ..128 | The initial comment that you enter about the practice run. Be aware that this comment can be overwritten by Amazon Web Services if the automatic check for balanced capacity fails. For more information, see [Capacity checks for practice runs](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-autoshift.how-it-works.capacity-check.html) in the Amazon Application Recovery Controller Developer Guide. |

Response (`StartPracticeRunResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `zonalShiftId` | string | body | length 6..36; pattern `^[A-Za-z0-9-]+$` | The identifier of a practice run zonal shift. |
| `resourceIdentifier` | string | body | length 8..1024 | The identifier for the resource that you want to shift traffic for. The identifier is the Amazon Resource Name (ARN) for the resource. |
| `awayFrom` | string | body | length ..20 | The Availability Zone (for example, `use1-az1`) that traffic is shifted away from for the resource that you specify for the practice run. |
| `expiryTime` | timestamp | body |  | The expiry time (expiration time) for an on-demand practice run zonal shift is 30 minutes from the time when you start the practice run, unless you cancel it before that time. However, be aware that the `expiryTime` field for practice run zonal shifts always has a value of 1 minute. |
| `startTime` | timestamp | body |  | The time (UTC) when the zonal shift starts. |
| `status` | [ZonalShiftStatus](shapes-1.md#zonalshiftstatus) | body |  | A status for the practice run (expected status is ACTIVE). |
| `comment` | string | body | length ..128 | The initial comment that you enter about the practice run. Be aware that this comment can be overwritten by Amazon Web Services if the automatic check for balanced capacity fails. For more information, see [Capacity checks for practice runs](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-autoshift.how-it-works.capacity-check.html) in the Amazon Application Recovery Controller Developer Guide. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartZonalShift`

- You start a zonal shift to temporarily move load balancer traffic away from an Availability Zone in an Amazon Web Services Region, to help your application recover immediately, for example, from a developer's bad code deployment or from an Amazon Web Services infrastructure failure in a single Availability Zone. You can start a zonal shift in ARC only for managed resources in your Amazon Web Services account in an Amazon Web Services Region. Resources are automatically registered with ARC by Amazon Web Services services.<br>Amazon Application Recovery Controller currently supports enabling the following resources for zonal shift and zonal autoshift:<br>- [Amazon EC2 Auto Scaling groups](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.resource-types.ec2-auto-scaling-groups.html)<br>- [Amazon Elastic Kubernetes Service](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.resource-types.eks.html)<br>- [Application Load Balancer](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.resource-types.app-load-balancers.html)<br>- [Network Load Balancer](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.resource-types.network-load-balancers.html)<br>When you start a zonal shift, traffic for the resource is no longer routed to the Availability Zone. The zonal shift is created immediately in ARC. However, it can take a short time, typically up to a few minutes, for existing, in-progress connections in the Availability Zone to complete.<br>For more information, see [Zonal shift](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.html) in the Amazon Application Recovery Controller Developer Guide.
- HTTP: `POST /zonalshifts` (success 201)
- CLI: `aws arc-zonal-shift start-zonal-shift`
- boto3: `start_zonal_shift` (client `arc-zonal-shift`)
- IAM actions: `arc-zonal-shift:StartZonalShift`

Request (`StartZonalShiftRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceIdentifier` | string | body | yes | length 8..1024 | The identifier for the resource that Amazon Web Services shifts traffic for. The identifier is the Amazon Resource Name (ARN) for the resource.<br>Amazon Application Recovery Controller currently supports enabling the following resources for zonal shift and zonal autoshift:<br>- [Amazon EC2 Auto Scaling groups](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.resource-types.ec2-auto-scaling-groups.html)<br>- [Amazon Elastic Kubernetes Service](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.resource-types.eks.html)<br>- [Application Load Balancer](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.resource-types.app-load-balancers.html)<br>- [Network Load Balancer](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.resource-types.network-load-balancers.html) |
| `awayFrom` | string | body | yes | length ..20 | The Availability Zone (for example, `use1-az1`) that traffic is moved away from for a resource when you start a zonal shift. Until the zonal shift expires or you cancel it, traffic for the resource is instead moved to other Availability Zones in the Amazon Web Services Region. |
| `expiresIn` | string | body | yes | length 2..5; pattern `^([1-9][0-9]*)(m\|h)$` | The length of time that you want a zonal shift to be active, which ARC converts to an expiry time (expiration time). Zonal shifts are temporary. You can set a zonal shift to be active initially for up to three days (72 hours).<br>If you want to still keep traffic away from an Availability Zone, you can update the zonal shift and set a new expiration. You can also cancel a zonal shift, before it expires, for example, if you're ready to restore traffic to the Availability Zone.<br>To set a length of time for a zonal shift to be active, specify a whole number, and then one of the following, with no space:<br>- A lowercase letter m: To specify that the value is in minutes.<br>- A lowercase letter h: To specify that the value is in hours.<br>For example: `20h` means the zonal shift expires in 20 hours. `120m` means the zonal shift expires in 120 minutes (2 hours). |
| `comment` | string | body | yes | length ..128 | A comment that you enter about the zonal shift. Only the latest comment is retained; no comment history is maintained. A new comment overwrites any existing comment string. |

Response (`ZonalShift`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `zonalShiftId` | string | body | length 6..36; pattern `^[A-Za-z0-9-]+$` | The identifier of a zonal shift. |
| `resourceIdentifier` | string | body | length 8..1024 | The identifier for the resource that Amazon Web Services shifts traffic for. The identifier is the Amazon Resource Name (ARN) for the resource.<br>Amazon Application Recovery Controller currently supports enabling the following resources for zonal shift and zonal autoshift:<br>- [Amazon EC2 Auto Scaling groups](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.resource-types.ec2-auto-scaling-groups.html)<br>- [Amazon Elastic Kubernetes Service](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.resource-types.eks.html)<br>- [Application Load Balancer](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.resource-types.app-load-balancers.html)<br>- [Network Load Balancer](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.resource-types.network-load-balancers.html) |
| `awayFrom` | string | body | length ..20 | The Availability Zone (for example, `use1-az1`) that traffic is moved away from for a resource when you start a zonal shift. Until the zonal shift expires or you cancel it, traffic for the resource is instead moved to other Availability Zones in the Amazon Web Services Region. |
| `expiryTime` | timestamp | body |  | The expiry time (expiration time) for a customer-initiated zonal shift. A zonal shift is temporary and must be set to expire when you start the zonal shift. You can initially set a zonal shift to expire in a maximum of three days (72 hours). However, you can update a zonal shift to set a new expiration at any time.<br>When you start a zonal shift, you specify how long you want it to be active, which ARC converts to an expiry time (expiration time). You can cancel a zonal shift when you're ready to restore traffic to the Availability Zone, or just wait for it to expire. Or you can update the zonal shift to specify another length of time to expire in. |
| `startTime` | timestamp | body |  | The time (UTC) when the zonal shift starts. |
| `status` | [ZonalShiftStatus](shapes-1.md#zonalshiftstatus) | body |  | A status for a zonal shift.<br>The `Status` for a zonal shift can have one of the following values:<br>- ACTIVE: The zonal shift has been started and is active.<br>- EXPIRED: The zonal shift has expired (the expiry time was exceeded).<br>- CANCELED: The zonal shift was canceled. |
| `comment` | string | body | length ..128 | A comment that you enter about the zonal shift. Only the latest comment is retained; no comment history is maintained. A new comment overwrites any existing comment string. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateAutoshiftObserverNotificationStatus`

- Update the status of autoshift observer notification. Autoshift observer notification enables you to be notified, through Amazon EventBridge, when there is an autoshift event for zonal autoshift.<br>If the status is `ENABLED`, ARC includes all autoshift events when you use the EventBridge pattern `Autoshift In Progress`. When the status is `DISABLED`, ARC includes only autoshift events for autoshifts when one or more of your resources is included in the autoshift.<br>For more information, see [Notifications for practice runs and autoshifts](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-autoshift.how-it-works.html#ZAShiftNotification) in the Amazon Application Recovery Controller Developer Guide.
- HTTP: `PUT /autoshift-observer-notification` (success 200)
- CLI: `aws arc-zonal-shift update-autoshift-observer-notification-status`
- boto3: `update_autoshift_observer_notification_status` (client `arc-zonal-shift`)
- IAM actions: `arc-zonal-shift:UpdateAutoshiftObserverNotificationStatus`
- Idempotent

Request (`UpdateAutoshiftObserverNotificationStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `status` | [AutoshiftObserverNotificationStatus](shapes-1.md#autoshiftobservernotificationstatus) | body | yes |  | The status to set for autoshift observer notification. If the status is `ENABLED`, ARC includes all autoshift events when you use the Amazon EventBridge pattern `Autoshift In Progress`. When the status is `DISABLED`, ARC includes only autoshift events for autoshifts when one or more of your resources is included in the autoshift. |

Response (`UpdateAutoshiftObserverNotificationStatusResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `status` | [AutoshiftObserverNotificationStatus](shapes-1.md#autoshiftobservernotificationstatus) | body |  | The status for autoshift observer notification. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdatePracticeRunConfiguration`

- Update a practice run configuration to change one or more of the following: add, change, or remove the blocking alarm; change the outcome alarm; or add, change, or remove blocking dates or time windows.
- HTTP: `PATCH /configuration/{resourceIdentifier}` (success 200)
- CLI: `aws arc-zonal-shift update-practice-run-configuration`
- boto3: `update_practice_run_configuration` (client `arc-zonal-shift`)
- IAM actions: `arc-zonal-shift:UpdatePracticeRunConfiguration`

Request (`UpdatePracticeRunConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceIdentifier` | string | uri | yes | length 8..1024 | The identifier for the resource that you want to update the practice run configuration for. The identifier is the Amazon Resource Name (ARN) for the resource. |
| `blockedWindows` | list<string> | body | no | length 0..15 | Add, change, or remove windows of days and times for when you can, optionally, block ARC from starting a practice run for a resource.<br>The format for blocked windows is: DAY:HH:SS-DAY:HH:SS. Keep in mind, when you specify dates, that dates and times for practice runs are in UTC. Also, be aware of potential time adjustments that might be required for daylight saving time differences. Separate multiple blocked windows with spaces.<br>For example, say you run business report summaries three days a week. For this scenario, you might set the following recurring days and times as blocked windows, for example: `MON-20:30-21:30 WED-20:30-21:30 FRI-20:30-21:30`. |
| `blockedDates` | list<string> | body | no | length 0..15 | Add, change, or remove blocked dates for a practice run in zonal autoshift.<br>Optionally, you can block practice runs for specific calendar dates. The format for blocked dates is: YYYY-MM-DD. Keep in mind, when you specify dates, that dates and times for practice runs are in UTC. Separate multiple blocked dates with spaces.<br>For example, if you have an application update scheduled to launch on May 1, 2024, and you don't want practice runs to shift traffic away at that time, you could set a blocked date for `2024-05-01`. |
| `blockingAlarms` | list<[ControlCondition](shapes-1.md#controlcondition)> | body | no | length 0..10 | Add, change, or remove the Amazon CloudWatch alarms that you optionally specify as the blocking alarms for practice runs. |
| `allowedWindows` | list<string> | body | no | length 0..15 | Add, change, or remove windows of days and times for when you can, optionally, allow ARC to start a practice run for a resource.<br>The format for allowed windows is: DAY:HH:SS-DAY:HH:SS. Keep in mind, when you specify dates, that dates and times for practice runs are in UTC. Also, be aware of potential time adjustments that might be required for daylight saving time differences. Separate multiple allowed windows with spaces.<br>For example, say you want to allow practice runs only on Wednesdays and Fridays from noon to 5 p.m. For this scenario, you could set the following recurring days and times as allowed windows, for example: `Wed-12:00-Wed:17:00 Fri-12:00-Fri:17:00`.<br>Important:<br>The `allowedWindows` have to start and end on the same day. Windows that span multiple days aren't supported. |
| `outcomeAlarms` | list<[ControlCondition](shapes-1.md#controlcondition)> | body | no | length 1..10 | Specify one or more Amazon CloudWatch alarms as the outcome alarms for practice runs. |

Response (`UpdatePracticeRunConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | length 8..1024; pattern `^arn:.*$` | The Amazon Resource Name (ARN) of the resource that you updated the practice run for. |
| `name` | string | body | length 1..256 | The name of the resource that you updated the practice run for. |
| `zonalAutoshiftStatus` | [ZonalAutoshiftStatus](shapes-1.md#zonalautoshiftstatus) | body |  | The zonal autoshift status for the resource that you updated the practice run for. |
| `practiceRunConfiguration` | [PracticeRunConfiguration](shapes-1.md#practicerunconfiguration) | body |  | The practice run configuration that was updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateZonalAutoshiftConfiguration`

- The zonal autoshift configuration for a resource includes the practice run configuration and the status for running autoshifts, zonal autoshift status. When a resource has a practice run configuration, ARC starts weekly zonal shifts for the resource, to shift traffic away from an Availability Zone. Weekly practice runs help you to make sure that your application can continue to operate normally with the loss of one Availability Zone.<br>You can update the zonal autoshift status to enable or disable zonal autoshift. When zonal autoshift is `ENABLED`, you authorize Amazon Web Services to shift away resource traffic for an application from an Availability Zone during events, on your behalf, to help reduce time to recovery. Traffic is also shifted away for the required weekly practice runs.
- HTTP: `PUT /managedresources/{resourceIdentifier}` (success 200)
- CLI: `aws arc-zonal-shift update-zonal-autoshift-configuration`
- boto3: `update_zonal_autoshift_configuration` (client `arc-zonal-shift`)
- IAM actions: `arc-zonal-shift:UpdateZonalAutoshiftConfiguration`
- Idempotent

Request (`UpdateZonalAutoshiftConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceIdentifier` | string | uri | yes | length 8..1024 | The identifier for the resource that you want to update the zonal autoshift configuration for. The identifier is the Amazon Resource Name (ARN) for the resource. |
| `zonalAutoshiftStatus` | [ZonalAutoshiftStatus](shapes-1.md#zonalautoshiftstatus) | body | yes |  | The zonal autoshift status for the resource that you want to update the zonal autoshift configuration for. Choose `ENABLED` to authorize Amazon Web Services to shift away resource traffic for an application from an Availability Zone during events, on your behalf, to help reduce time to recovery. |

Response (`UpdateZonalAutoshiftConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resourceIdentifier` | string | body | length 8..1024 | The identifier for the resource that you updated the zonal autoshift configuration for. The identifier is the Amazon Resource Name (ARN) for the resource. |
| `zonalAutoshiftStatus` | [ZonalAutoshiftStatus](shapes-1.md#zonalautoshiftstatus) | body |  | The updated zonal autoshift status for the resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateZonalShift`

- Update an active zonal shift in Amazon Application Recovery Controller in your Amazon Web Services account. You can update a zonal shift to set a new expiration, or edit or replace the comment for the zonal shift.
- HTTP: `PATCH /zonalshifts/{zonalShiftId}` (success 200)
- CLI: `aws arc-zonal-shift update-zonal-shift`
- boto3: `update_zonal_shift` (client `arc-zonal-shift`)
- IAM actions: `arc-zonal-shift:UpdateZonalShift`

Request (`UpdateZonalShiftRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `zonalShiftId` | string | uri | yes | length 6..36; pattern `^[A-Za-z0-9-]+$` | The identifier of a zonal shift. |
| `comment` | string | body | no | length ..128 | A comment that you enter about the zonal shift. Only the latest comment is retained; no comment history is maintained. A new comment overwrites any existing comment string. |
| `expiresIn` | string | body | no | length 2..5; pattern `^([1-9][0-9]*)(m\|h)$` | The length of time that you want a zonal shift to be active, which ARC converts to an expiry time (expiration time). Zonal shifts are temporary. You can set a zonal shift to be active initially for up to three days (72 hours).<br>If you want to still keep traffic away from an Availability Zone, you can update the zonal shift and set a new expiration. You can also cancel a zonal shift, before it expires, for example, if you're ready to restore traffic to the Availability Zone.<br>To set a length of time for a zonal shift to be active, specify a whole number, and then one of the following, with no space:<br>- A lowercase letter m: To specify that the value is in minutes.<br>- A lowercase letter h: To specify that the value is in hours.<br>For example: `20h` means the zonal shift expires in 20 hours. `120m` means the zonal shift expires in 120 minutes (2 hours). |

Response (`ZonalShift`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `zonalShiftId` | string | body | length 6..36; pattern `^[A-Za-z0-9-]+$` | The identifier of a zonal shift. |
| `resourceIdentifier` | string | body | length 8..1024 | The identifier for the resource that Amazon Web Services shifts traffic for. The identifier is the Amazon Resource Name (ARN) for the resource.<br>Amazon Application Recovery Controller currently supports enabling the following resources for zonal shift and zonal autoshift:<br>- [Amazon EC2 Auto Scaling groups](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.resource-types.ec2-auto-scaling-groups.html)<br>- [Amazon Elastic Kubernetes Service](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.resource-types.eks.html)<br>- [Application Load Balancer](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.resource-types.app-load-balancers.html)<br>- [Network Load Balancer](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.resource-types.network-load-balancers.html) |
| `awayFrom` | string | body | length ..20 | The Availability Zone (for example, `use1-az1`) that traffic is moved away from for a resource when you start a zonal shift. Until the zonal shift expires or you cancel it, traffic for the resource is instead moved to other Availability Zones in the Amazon Web Services Region. |
| `expiryTime` | timestamp | body |  | The expiry time (expiration time) for a customer-initiated zonal shift. A zonal shift is temporary and must be set to expire when you start the zonal shift. You can initially set a zonal shift to expire in a maximum of three days (72 hours). However, you can update a zonal shift to set a new expiration at any time.<br>When you start a zonal shift, you specify how long you want it to be active, which ARC converts to an expiry time (expiration time). You can cancel a zonal shift when you're ready to restore traffic to the Availability Zone, or just wait for it to expire. Or you can update the zonal shift to specify another length of time to expire in. |
| `startTime` | timestamp | body |  | The time (UTC) when the zonal shift starts. |
| `status` | [ZonalShiftStatus](shapes-1.md#zonalshiftstatus) | body |  | A status for a zonal shift.<br>The `Status` for a zonal shift can have one of the following values:<br>- ACTIVE: The zonal shift has been started and is active.<br>- EXPIRED: The zonal shift has expired (the expiry time was exceeded).<br>- CANCELED: The zonal shift was canceled. |
| `comment` | string | body | length ..128 | A comment that you enter about the zonal shift. Only the latest comment is retained; no comment history is maintained. A new comment overwrites any existing comment string. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/arc-zonal-shift/service/2022-10-30/arc-zonal-shift-2022-10-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_arc-zonal-shift.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/arc-zonal-shift/2022-10-30/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/arc-zonal-shift/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
