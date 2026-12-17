---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/controltower/service/2018-05-10/controltower-2018-05-10.json
---

# AWS Control Tower operations (controltower)

## Signature / Usage

Operations of `controltower` (sdkId `ControlTower`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateLandingZone`, built from the `smithy.api#http` trait; no values or body.

```http
POST /create-landingzone HTTP/1.1
```

## Options / Props

### `CreateLandingZone`

- Creates a new landing zone. This API call starts an asynchronous operation that creates and configures a landing zone, based on the parameters specified in the manifest JSON file.
- HTTP: `POST /create-landingzone` (success 200)
- CLI: `aws controltower create-landing-zone`
- boto3: `create_landing_zone` (client `controltower`)
- IAM actions: `controltower:CreateLandingZone`, `controltower:PerformPreLaunchChecks`, `controltower:SetupLandingZone`, `controltower:TagResource`

Request (`CreateLandingZoneInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `version` | string | body | yes | length 3..10; pattern `^\d+.\d+$` | The landing zone version, for example, 3.0. |
| `remediationTypes` | list<[RemediationType](shapes-1.md#remediationtype)> | body | no | length 1..1 | Specifies the types of remediation actions to apply when creating the landing zone, such as automatic drift correction or compliance enforcement. |
| `tags` | map<string, string> | body | no | length 0..200 | Tags to be applied to the landing zone. |
| `manifest` | document | body | no |  | The manifest JSON file is a text file that describes your Amazon Web Services resources. For examples, review [Launch your landing zone](https://docs.aws.amazon.com/controltower/latest/userguide/lz-api-launch). |

Response (`CreateLandingZoneOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | The ARN of the landing zone resource. |
| `operationIdentifier` | string | body | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | A unique identifier assigned to a `CreateLandingZone` operation. You can use this identifier as an input of `GetLandingZoneOperation` to check the operation's status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteLandingZone`

- Decommissions a landing zone. This API call starts an asynchronous operation that deletes Amazon Web Services Control Tower resources deployed in accounts managed by Amazon Web Services Control Tower.<br>Decommissioning a landing zone is a process with significant consequences, and it cannot be undone. We strongly recommend that you perform this decommissioning process only if you intend to stop using your landing zone.
- HTTP: `POST /delete-landingzone` (success 200)
- CLI: `aws controltower delete-landing-zone`
- boto3: `delete_landing_zone` (client `controltower`)
- IAM actions: `controltower:DeleteLandingZone`
- Idempotent

Request (`DeleteLandingZoneInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `landingZoneIdentifier` | string | body | yes |  | The unique identifier of the landing zone. |

Response (`DeleteLandingZoneOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `operationIdentifier` | string | body | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | >A unique identifier assigned to a `DeleteLandingZone` operation. You can use this identifier as an input parameter of `GetLandingZoneOperation` to check the operation's status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DisableBaseline`

- Disable an `EnabledBaseline` resource on the specified Target. This API starts an asynchronous operation to remove all resources deployed as part of the baseline enablement. The resource will vary depending on the enabled baseline. For usage examples, see [the Amazon Web Services Control Tower User Guide](https://docs.aws.amazon.com/controltower/latest/userguide/baseline-api-examples.html).
- HTTP: `POST /disable-baseline` (success 200)
- CLI: `aws controltower disable-baseline`
- boto3: `disable_baseline` (client `controltower`)
- IAM actions: `controltower:DeregisterOrganizationalUnit`, `controltower:DisableBaseline`
- Idempotent

Request (`DisableBaselineInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `enabledBaselineIdentifier` | string | body | yes | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | Identifier of the `EnabledBaseline` resource to be deactivated, in ARN format. |

Response (`DisableBaselineOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `operationIdentifier` | string | body | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The ID (in UUID format) of the asynchronous `DisableBaseline` operation. This `operationIdentifier` is used to track status through calls to the `GetBaselineOperation` API. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DisableControl`

- This API call turns off a control. It starts an asynchronous operation that deletes Amazon Web Services resources on the specified organizational unit and the accounts it contains. The resources will vary according to the control that you specify. For usage examples, see the [Controls Reference Guide](https://docs.aws.amazon.com/controltower/latest/controlreference/control-api-examples-short.html).
- HTTP: `POST /disable-control` (success 200)
- CLI: `aws controltower disable-control`
- boto3: `disable_control` (client `controltower`)
- IAM actions: `controltower:DisableControl`, `controltower:DisableGuardrail`

Request (`DisableControlInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `controlIdentifier` | string | body | no | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | The ARN of the control. Only Strongly recommended and Elective controls are permitted, with the exception of the Region deny control. For information on how to find the `controlIdentifier`, see [the overview page](https://docs.aws.amazon.com/controltower/latest/APIReference/Welcome.html). |
| `targetIdentifier` | string | body | no | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | The ARN of the organizational unit. For information on how to find the `targetIdentifier`, see [the overview page](https://docs.aws.amazon.com/controltower/latest/APIReference/Welcome.html). |
| `enabledControlIdentifier` | string | body | no | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | The ARN of the enabled control to be disabled, which uniquely identifies the control instance on the target organizational unit. |

Response (`DisableControlOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `operationIdentifier` | string | body | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The ID of the asynchronous operation, which is used to track status. The operation is available for 90 days. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `EnableBaseline`

- Enable (apply) a `Baseline` to a Target. This API starts an asynchronous operation to deploy resources specified by the `Baseline` to the specified Target. For usage examples, see [the Amazon Web Services Control Tower User Guide](https://docs.aws.amazon.com/controltower/latest/userguide/baseline-api-examples.html).
- HTTP: `POST /enable-baseline` (success 200)
- CLI: `aws controltower enable-baseline`
- boto3: `enable_baseline` (client `controltower`)
- IAM actions: `controltower:EnableBaseline`, `controltower:ManageOrganizationalUnit`, `controltower:TagResource`

Request (`EnableBaselineInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `baselineVersion` | string | body | yes | length 1..10; pattern `^\d+(?:\.\d+){0,2}$` | The specific version to be enabled of the specified baseline. |
| `parameters` | list<[EnabledBaselineParameter](shapes-1.md#enabledbaselineparameter)> | body | no |  | A list of `key-value` objects that specify enablement parameters, where `key` is a string and `value` is a document of any type. |
| `baselineIdentifier` | string | body | yes | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | The ARN of the baseline to be enabled. |
| `targetIdentifier` | string | body | yes | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | The ARN of the target on which the baseline will be enabled. Only OUs are supported as targets. |
| `tags` | map<string, string> | body | no | length 0..200 | Tags associated with input to `EnableBaseline`. |

Response (`EnableBaselineOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `operationIdentifier` | string | body | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The ID (in UUID format) of the asynchronous `EnableBaseline` operation. This `operationIdentifier` is used to track status through calls to the `GetBaselineOperation` API. |
| `arn` | string | body | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | The ARN of the `EnabledBaseline` resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `EnableControl`

- This API call activates a control. It starts an asynchronous operation that creates Amazon Web Services resources on the specified organizational unit and the accounts it contains. The resources created will vary according to the control that you specify. For usage examples, see the [Controls Reference Guide](https://docs.aws.amazon.com/controltower/latest/controlreference/control-api-examples-short.html).
- HTTP: `POST /enable-control` (success 200)
- CLI: `aws controltower enable-control`
- boto3: `enable_control` (client `controltower`)
- IAM actions: `controltower:EnableControl`, `controltower:EnableGuardrail`, `controltower:TagResource`

Request (`EnableControlInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `controlIdentifier` | string | body | yes | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | The ARN of the control. Only Strongly recommended and Elective controls are permitted, with the exception of the Region deny control. For information on how to find the `controlIdentifier`, see [the overview page](https://docs.aws.amazon.com/controltower/latest/APIReference/Welcome.html). |
| `targetIdentifier` | string | body | yes | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | The ARN of the organizational unit. For information on how to find the `targetIdentifier`, see [the overview page](https://docs.aws.amazon.com/controltower/latest/APIReference/Welcome.html). |
| `tags` | map<string, string> | body | no | length 0..200 | Tags to be applied to the `EnabledControl` resource. |
| `parameters` | list<[EnabledControlParameter](shapes-1.md#enabledcontrolparameter)> | body | no |  | A list of input parameter values, which are specified to configure the control when you enable it. |

Response (`EnableControlOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `operationIdentifier` | string | body | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The ID of the asynchronous operation, which is used to track status. The operation is available for 90 days. |
| `arn` | string | body | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | The ARN of the `EnabledControl` resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetBaseline`

- Retrieve details about an existing `Baseline` resource by specifying its identifier. For usage examples, see [the Amazon Web Services Control Tower User Guide](https://docs.aws.amazon.com/controltower/latest/userguide/baseline-api-examples.html).
- HTTP: `POST /get-baseline` (success 200)
- CLI: `aws controltower get-baseline`
- boto3: `get_baseline` (client `controltower`)
- IAM actions: `controltower:GetBaseline`
- Read-only

Request (`GetBaselineInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `baselineIdentifier` | string | body | yes | pattern `^arn:[a-z-]+:controltower:[a-z0-9-]*:[0-9]{0,12}:baseline/[A-Z0-9]{16}$` | The ARN of the `Baseline` resource to be retrieved. |

Response (`GetBaselineOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | pattern `^arn:[a-z-]+:controltower:[a-z0-9-]*:[0-9]{0,12}:baseline/[A-Z0-9]{16}$` | The baseline ARN. |
| `name` | string | body |  | A user-friendly name for the baseline. |
| `description` | string | body |  | A description of the baseline. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetBaselineOperation`

- Returns the details of an asynchronous baseline operation, as initiated by any of these APIs: `EnableBaseline`, `DisableBaseline`, `UpdateEnabledBaseline`, `ResetEnabledBaseline`. A status message is displayed in case of operation failure. For usage examples, see [the Amazon Web Services Control Tower User Guide](https://docs.aws.amazon.com/controltower/latest/userguide/baseline-api-examples.html).
- HTTP: `POST /get-baseline-operation` (success 200)
- CLI: `aws controltower get-baseline-operation`
- boto3: `get_baseline_operation` (client `controltower`)
- IAM actions: `controltower:DescribeRegisterOrganizationalUnitOperation`, `controltower:GetBaselineOperation`
- Read-only

Request (`GetBaselineOperationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `operationIdentifier` | string | body | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The operation ID returned from mutating asynchronous APIs (Enable, Disable, Update, Reset). |

Response (`GetBaselineOperationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `baselineOperation` | [BaselineOperation](shapes-1.md#baselineoperation) | body |  | A `baselineOperation` object that shows information about the specified operation ID. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetControlOperation`

- Returns the status of a particular `EnableControl` or `DisableControl` operation. Displays a message in case of error. Details for an operation are available for 90 days. For usage examples, see the [Controls Reference Guide](https://docs.aws.amazon.com/controltower/latest/controlreference/control-api-examples-short.html).
- HTTP: `POST /get-control-operation` (success 200)
- CLI: `aws controltower get-control-operation`
- boto3: `get_control_operation` (client `controltower`)
- IAM actions: `controltower:GetControlOperation`
- Read-only

Request (`GetControlOperationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `operationIdentifier` | string | body | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The ID of the asynchronous operation, which is used to track status. The operation is available for 90 days. |

Response (`GetControlOperationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `controlOperation` | [ControlOperation](shapes-1.md#controloperation) | body |  | An operation performed by the control. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetEnabledBaseline`

- Retrieve details of an `EnabledBaseline` resource by specifying its identifier.
- HTTP: `POST /get-enabled-baseline` (success 200)
- CLI: `aws controltower get-enabled-baseline`
- boto3: `get_enabled_baseline` (client `controltower`)
- IAM actions: `controltower:DescribeManagedAccount`, `controltower:DescribeManagedOrganizationalUnit`, `controltower:GetEnabledBaseline`
- Read-only

Request (`GetEnabledBaselineInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `enabledBaselineIdentifier` | string | body | yes | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | Identifier of the `EnabledBaseline` resource to be retrieved, in ARN format. |

Response (`GetEnabledBaselineOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `enabledBaselineDetails` | [EnabledBaselineDetails](shapes-1.md#enabledbaselinedetails) | body |  | Details of the `EnabledBaseline` resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetEnabledControl`

- Retrieves details about an enabled control. For usage examples, see the [Controls Reference Guide](https://docs.aws.amazon.com/controltower/latest/controlreference/control-api-examples-short.html).
- HTTP: `POST /get-enabled-control` (success 200)
- CLI: `aws controltower get-enabled-control`
- boto3: `get_enabled_control` (client `controltower`)
- IAM actions: `controltower:DescribeGuardrailForTarget`, `controltower:GetEnabledControl`
- Read-only

Request (`GetEnabledControlInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `enabledControlIdentifier` | string | body | yes | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | The `controlIdentifier` of the enabled control. |

Response (`GetEnabledControlOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `enabledControlDetails` | [EnabledControlDetails](shapes-1.md#enabledcontroldetails) | body |  | Information about the enabled control. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetLandingZone`

- Returns details about the landing zone. Displays a message in case of error.
- HTTP: `POST /get-landingzone` (success 200)
- CLI: `aws controltower get-landing-zone`
- boto3: `get_landing_zone` (client `controltower`)
- IAM actions: `controltower:DescribeLandingZoneConfiguration`, `controltower:GetAvailableUpdates`, `controltower:GetLandingZone`, `controltower:GetLandingZoneDriftStatus`, `controltower:GetLandingZoneStatus`
- Read-only

Request (`GetLandingZoneInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `landingZoneIdentifier` | string | body | yes |  | The unique identifier of the landing zone. |

Response (`GetLandingZoneOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `landingZone` | [LandingZoneDetail](shapes-1.md#landingzonedetail) | body |  | Information about the landing zone. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetLandingZoneOperation`

- Returns the status of the specified landing zone operation. Details for an operation are available for 90 days.
- HTTP: `POST /get-landingzone-operation` (success 200)
- CLI: `aws controltower get-landing-zone-operation`
- boto3: `get_landing_zone_operation` (client `controltower`)
- IAM actions: `controltower:GetLandingZoneOperation`, `controltower:GetLandingZoneStatus`
- Read-only

Request (`GetLandingZoneOperationInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `operationIdentifier` | string | body | yes | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | A unique identifier assigned to a landing zone operation. |

Response (`GetLandingZoneOperationOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `operationDetails` | [LandingZoneOperationDetail](shapes-1.md#landingzoneoperationdetail) | body |  | Details about a landing zone operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListBaselines`

- Returns a summary list of all available baselines. For usage examples, see [the Amazon Web Services Control Tower User Guide](https://docs.aws.amazon.com/controltower/latest/userguide/baseline-api-examples.html).
- HTTP: `POST /list-baselines` (success 200)
- CLI: `aws controltower list-baselines`
- boto3: `list_baselines` (client `controltower`)
- IAM actions: `controltower:ListBaselines`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `baselines`
- Read-only

Request (`ListBaselinesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | body | no |  | A pagination token. |
| `maxResults` | integer | body | no | range 4..100 | The maximum number of results to be shown. |

Response (`ListBaselinesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `baselines` | list<[BaselineSummary](shapes-1.md#baselinesummary)> | body |  | A list of `Baseline` object details. |
| `nextToken` | string | body |  | A pagination token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListControlOperations`

- Provides a list of operations in progress or queued. For usage examples, see [ListControlOperation examples](https://docs.aws.amazon.com/controltower/latest/controlreference/control-api-examples-short.html#list-control-operations-api-examples).
- HTTP: `POST /list-control-operations` (success 200)
- CLI: `aws controltower list-control-operations`
- boto3: `list_control_operations` (client `controltower`)
- IAM actions: `controltower:ListControlOperations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `controlOperations`
- Read-only

Request (`ListControlOperationsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `filter` | [ControlOperationFilter](shapes-1.md#controloperationfilter) | body | no |  | An input filter for the `ListControlOperations` API that lets you select the types of control operations to view. |
| `nextToken` | string | body | no | pattern `\S+` | A pagination token. |
| `maxResults` | integer | body | no | range 1..100 | The maximum number of results to be shown. |

Response (`ListControlOperationsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `controlOperations` | list<[ControlOperationSummary](shapes-1.md#controloperationsummary)> | body |  | Returns a list of output from control operations. |
| `nextToken` | string | body | pattern `\S+` | A pagination token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListEnabledBaselines`

- Returns a list of summaries describing `EnabledBaseline` resources. You can filter the list by the corresponding `Baseline` or `Target` of the `EnabledBaseline` resources. For usage examples, see [the Amazon Web Services Control Tower User Guide](https://docs.aws.amazon.com/controltower/latest/userguide/baseline-api-examples.html).
- HTTP: `POST /list-enabled-baselines` (success 200)
- CLI: `aws controltower list-enabled-baselines`
- boto3: `list_enabled_baselines` (client `controltower`)
- IAM actions: `controltower:ListEnabledBaselines`, `controltower:ListManagedAccounts`, `controltower:ListManagedOrganizationalUnits`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `enabledBaselines`
- Read-only

Request (`ListEnabledBaselinesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `filter` | [EnabledBaselineFilter](shapes-1.md#enabledbaselinefilter) | body | no |  | A filter applied on the `ListEnabledBaseline` operation. Allowed filters are `baselineIdentifiers` and `targetIdentifiers`. The filter can be applied for either, or both. |
| `nextToken` | string | body | no | pattern `\S+` | A pagination token. |
| `maxResults` | integer | body | no | range 5..100 | The maximum number of results to be shown. |
| `includeChildren` | boolean | body | no | model default `false` | A value that can be set to include the child enabled baselines in responses. The default value is false. |

Response (`ListEnabledBaselinesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `enabledBaselines` | list<[EnabledBaselineSummary](shapes-1.md#enabledbaselinesummary)> | body |  | Retuens a list of summaries of `EnabledBaseline` resources. |
| `nextToken` | string | body | pattern `\S+` | A pagination token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListEnabledControls`

- Lists the controls enabled by Amazon Web Services Control Tower on the specified organizational unit and the accounts it contains. For usage examples, see the [Controls Reference Guide](https://docs.aws.amazon.com/controltower/latest/controlreference/control-api-examples-short.html).
- HTTP: `POST /list-enabled-controls` (success 200)
- CLI: `aws controltower list-enabled-controls`
- boto3: `list_enabled_controls` (client `controltower`)
- IAM actions: `controltower:ListEnabledControls`, `controltower:ListGuardrailsForTarget`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `enabledControls`
- Read-only

Request (`ListEnabledControlsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `targetIdentifier` | string | body | no | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | The ARN of the target. The value depends on the target type:<br>- Organizational unit (OU) – Specify the ARN of the OU.<br>- Account – Specify the ARN of the account.<br>For information on how to find the `targetIdentifier`, see [the overview page](https://docs.aws.amazon.com/controltower/latest/APIReference/Welcome.html). |
| `nextToken` | string | body | no |  | The token to continue the list from a previous API call with the same parameters. |
| `maxResults` | integer | body | no | range 1..200 | How many results to return per API call. |
| `filter` | [EnabledControlFilter](shapes-1.md#enabledcontrolfilter) | body | no |  | An input filter for the `ListEnabledControls` API that lets you select the types of control operations to view. |
| `includeChildren` | boolean | body | no | model default `false` | Specifies whether to include enabled controls from child organizational units and child accounts in the response. |

Response (`ListEnabledControlsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `enabledControls` | list<[EnabledControlSummary](shapes-1.md#enabledcontrolsummary)> | body |  | Lists the controls enabled by Amazon Web Services Control Tower on the specified organizational unit and the accounts it contains. |
| `nextToken` | string | body |  | Retrieves the next page of results. If the string is empty, the response is the end of the results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListLandingZoneOperations`

- Lists all landing zone operations from the past 90 days. Results are sorted by time, with the most recent operation first.
- HTTP: `POST /list-landingzone-operations` (success 200)
- CLI: `aws controltower list-landing-zone-operations`
- boto3: `list_landing_zone_operations` (client `controltower`)
- IAM actions: `controltower:GetLandingZoneStatus`, `controltower:ListLandingZoneOperations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `landingZoneOperations`
- Read-only

Request (`ListLandingZoneOperationsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `filter` | [LandingZoneOperationFilter](shapes-1.md#landingzoneoperationfilter) | body | no |  | An input filter for the `ListLandingZoneOperations` API that lets you select the types of landing zone operations to view. |
| `nextToken` | string | body | no |  | The token to continue the list from a previous API call with the same parameters. |
| `maxResults` | integer | body | no | range 1..100 | How many results to return per API call. |

Response (`ListLandingZoneOperationsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `landingZoneOperations` | list<[LandingZoneOperationSummary](shapes-1.md#landingzoneoperationsummary)> | body |  | Lists landing zone operations. |
| `nextToken` | string | body |  | Retrieves the next page of results. If the string is empty, the response is the end of the results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListLandingZones`

- Returns the landing zone ARN for the landing zone deployed in your managed account. This API also creates an ARN for existing accounts that do not yet have a landing zone ARN.<br>Returns one landing zone ARN.
- HTTP: `POST /list-landingzones` (success 200)
- CLI: `aws controltower list-landing-zones`
- boto3: `list_landing_zones` (client `controltower`)
- IAM actions: `controltower:GetHomeRegion`, `controltower:ListLandingZones`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `landingZones`
- Read-only

Request (`ListLandingZonesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | body | no |  | The token to continue the list from a previous API call with the same parameters. |
| `maxResults` | integer | body | no | range 1..1 | The maximum number of returned landing zone ARNs, which is one. |

Response (`ListLandingZonesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `landingZones` | list<[LandingZoneSummary](shapes-1.md#landingzonesummary)> | body | length 0..1 | The ARN of the landing zone. |
| `nextToken` | string | body |  | Retrieves the next page of results. If the string is empty, the response is the end of the results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Returns a list of tags associated with the resource. For usage examples, see the [Controls Reference Guide](https://docs.aws.amazon.com/controltower/latest/controlreference/control-api-examples-short.html).
- HTTP: `GET /tags/{resourceArn}` (success 200)
- CLI: `aws controltower list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `controltower`)
- IAM actions: `controltower:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | The ARN of the resource. |

Response (`ListTagsForResourceOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length 0..200 | A list of tags, as `key:value` strings. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ResetEnabledBaseline`

- Re-enables an `EnabledBaseline` resource. For example, this API can re-apply the existing `Baseline` after a new member account is moved to the target OU. For usage examples, see [the Amazon Web Services Control Tower User Guide](https://docs.aws.amazon.com/controltower/latest/userguide/baseline-api-examples.html).
- HTTP: `POST /reset-enabled-baseline` (success 200)
- CLI: `aws controltower reset-enabled-baseline`
- boto3: `reset_enabled_baseline` (client `controltower`)
- IAM actions: `controltower:ManageOrganizationalUnit`, `controltower:ResetEnabledBaseline`

Request (`ResetEnabledBaselineInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `enabledBaselineIdentifier` | string | body | yes | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | Specifies the ID of the `EnabledBaseline` resource to be re-enabled, in ARN format. |

Response (`ResetEnabledBaselineOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `operationIdentifier` | string | body | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The ID (in UUID format) of the asynchronous `ResetEnabledBaseline` operation. This `operationIdentifier` is used to track status through calls to the `GetBaselineOperation` API. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ResetEnabledControl`

- Resets an enabled control. Does not work for controls implemented with SCPs.
- HTTP: `POST /reset-enabled-control` (success 200)
- CLI: `aws controltower reset-enabled-control`
- boto3: `reset_enabled_control` (client `controltower`)
- IAM actions: `controltower:ResetEnabledControl`

Request (`ResetEnabledControlInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `enabledControlIdentifier` | string | body | yes | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | The ARN of the enabled control to be reset. |

Response (`ResetEnabledControlOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `operationIdentifier` | string | body | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The operation identifier for this `ResetEnabledControl` operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ResetLandingZone`

- This API call resets a landing zone. It starts an asynchronous operation that resets the landing zone to the parameters specified in the original configuration, which you specified in the manifest file. Nothing in the manifest file's original landing zone configuration is changed during the reset process, by default. This API is not the same as a rollback of a landing zone version, which is not a supported operation.
- HTTP: `POST /reset-landingzone` (success 200)
- CLI: `aws controltower reset-landing-zone`
- boto3: `reset_landing_zone` (client `controltower`)
- IAM actions: `controltower:ResetLandingZone`, `controltower:SetupLandingZone`

Request (`ResetLandingZoneInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `landingZoneIdentifier` | string | body | yes |  | The unique identifier of the landing zone. |

Response (`ResetLandingZoneOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `operationIdentifier` | string | body | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | A unique identifier assigned to a `ResetLandingZone` operation. You can use this identifier as an input parameter of `GetLandingZoneOperation` to check the operation's status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Applies tags to a resource. For usage examples, see the [Controls Reference Guide](https://docs.aws.amazon.com/controltower/latest/controlreference/control-api-examples-short.html).
- HTTP: `POST /tags/{resourceArn}` (success 204)
- CLI: `aws controltower tag-resource`
- boto3: `tag_resource` (client `controltower`)
- IAM actions: `controltower:TagResource`

Request (`TagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | The ARN of the resource to be tagged. |
| `tags` | map<string, string> | body | yes | length 0..200 | Tags to be applied to the resource. |

Response (`TagResourceOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes tags from a resource. For usage examples, see the [Controls Reference Guide](https://docs.aws.amazon.com/controltower/latest/controlreference/control-api-examples-short.html).
- HTTP: `DELETE /tags/{resourceArn}` (success 204)
- CLI: `aws controltower untag-resource`
- boto3: `untag_resource` (client `controltower`)
- IAM actions: `controltower:UntagResource`

Request (`UntagResourceInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | The ARN of the resource. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 0..200 | Tag keys to be removed from the resource. |

Response (`UntagResourceOutput`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateEnabledBaseline`

- Updates an `EnabledBaseline` resource's applied parameters or version. For usage examples, see [the Amazon Web Services Control Tower User Guide](https://docs.aws.amazon.com/controltower/latest/userguide/baseline-api-examples.html).
- HTTP: `POST /update-enabled-baseline` (success 200)
- CLI: `aws controltower update-enabled-baseline`
- boto3: `update_enabled_baseline` (client `controltower`)
- IAM actions: `controltower:ManageOrganizationalUnit`, `controltower:UpdateEnabledBaseline`

Request (`UpdateEnabledBaselineInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `baselineVersion` | string | body | yes | length 1..10; pattern `^\d+(?:\.\d+){0,2}$` | Specifies the new `Baseline` version, to which the `EnabledBaseline` should be updated. |
| `parameters` | list<[EnabledBaselineParameter](shapes-1.md#enabledbaselineparameter)> | body | no |  | Parameters to apply when making an update. |
| `enabledBaselineIdentifier` | string | body | yes | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | Specifies the `EnabledBaseline` resource to be updated. |

Response (`UpdateEnabledBaselineOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `operationIdentifier` | string | body | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The ID (in UUID format) of the asynchronous `UpdateEnabledBaseline` operation. This `operationIdentifier` is used to track status through calls to the `GetBaselineOperation` API. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateEnabledControl`

- Updates the configuration of an already enabled control.<br>If the enabled control shows an `EnablementStatus` of SUCCEEDED, supply parameters that are different from the currently configured parameters. Otherwise, Amazon Web Services Control Tower will not accept the request.<br>If the enabled control shows an `EnablementStatus` of FAILED, Amazon Web Services Control Tower updates the control to match any valid parameters that you supply.<br>If the `DriftSummary` status for the control shows as `DRIFTED`, you cannot call this API. Instead, you can update the control by calling the `ResetEnabledControl` API. Alternatively, you can call `DisableControl` and then call `EnableControl` again. Also, you can run an extending governance operation to repair drift. For usage examples, see the [Controls Reference Guide](https://docs.aws.amazon.com/controltower/latest/controlreference/control-api-examples-short.html).
- HTTP: `POST /update-enabled-control` (success 200)
- CLI: `aws controltower update-enabled-control`
- boto3: `update_enabled_control` (client `controltower`)
- IAM actions: `controltower:UpdateEnabledControl`

Request (`UpdateEnabledControlInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `parameters` | list<[EnabledControlParameter](shapes-1.md#enabledcontrolparameter)> | body | yes |  | A key/value pair, where `Key` is of type `String` and `Value` is of type `Document`. |
| `enabledControlIdentifier` | string | body | yes | length 20..2048; pattern `^arn:aws[0-9a-zA-Z_\-:\/]+$` | The ARN of the enabled control that will be updated. |

Response (`UpdateEnabledControlOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `operationIdentifier` | string | body | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The operation identifier for this `UpdateEnabledControl` operation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateLandingZone`

- This API call updates the landing zone. It starts an asynchronous operation that updates the landing zone based on the new landing zone version, or on the changed parameters specified in the updated manifest file.
- HTTP: `POST /update-landingzone` (success 200)
- CLI: `aws controltower update-landing-zone`
- boto3: `update_landing_zone` (client `controltower`)
- IAM actions: `controltower:SetupLandingZone`, `controltower:UpdateLandingZone`

Request (`UpdateLandingZoneInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `version` | string | body | yes | length 3..10; pattern `^\d+.\d+$` | The landing zone version, for example, 3.2. |
| `remediationTypes` | list<[RemediationType](shapes-1.md#remediationtype)> | body | no | length 1..1 | Specifies the types of remediation actions to apply when updating the landing zone configuration. |
| `landingZoneIdentifier` | string | body | yes |  | The unique identifier of the landing zone. |
| `manifest` | document | body | no |  | The manifest file (JSON) is a text file that describes your Amazon Web Services resources. For an example, review [Launch your landing zone](https://docs.aws.amazon.com/controltower/latest/userguide/lz-api-launch). The example manifest file contains each of the available parameters. The schema for the landing zone's JSON manifest file is not published, by design. |

Response (`UpdateLandingZoneOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `operationIdentifier` | string | body | length 36..36; pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | A unique identifier assigned to a `UpdateLandingZone` operation. You can use this identifier as an input of `GetLandingZoneOperation` to check the operation's status. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/controltower/service/2018-05-10/controltower-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_controltower.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/controltower/2018-05-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/controltower/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
