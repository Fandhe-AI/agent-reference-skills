---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/frauddetector/service/2019-11-15/frauddetector-2019-11-15.json
---

# Amazon Fraud Detector operations (frauddetector) (part 2/2)

## Signature / Usage

Operations of `frauddetector` (sdkId `FraudDetector`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `SendEvent`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AWSHawksNestServiceFacade.SendEvent
```

## Options / Props

### `SendEvent`

- Stores events in Amazon Fraud Detector without generating fraud predictions for those events. For example, you can use `SendEvent` to upload a historical dataset, which you can then later use to train a model.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.SendEvent`
- CLI: `aws frauddetector send-event`
- boto3: `send_event` (client `frauddetector`)
- IAM actions: `frauddetector:SendEvent`

Request (`SendEventRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventId` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The event ID to upload. |
| `eventTypeName` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The event type name of the event. |
| `eventTimestamp` | string | yes | length 10..30 | The timestamp that defines when the event under evaluation occurred. The timestamp must be specified using ISO 8601 standard in UTC. |
| `eventVariables` | map<string, string> | yes | length 1.. | Names of the event type's variables you defined in Amazon Fraud Detector to represent data elements and their corresponding values for the event you are sending for evaluation. |
| `assignedLabel` | string | no | length 1..64; pattern `^[0-9a-z_-]+$` | The label to associate with the event. Required if specifying `labelTimestamp`. |
| `labelTimestamp` | string | no | length 10..30 | The timestamp associated with the label. Required if specifying `assignedLabel`. |
| `entities` | list<[Entity](shapes-1.md#entity)> | yes |  | An array of entities. |

Response (`SendEventResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Assigns tags to a resource.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.TagResource`
- CLI: `aws frauddetector tag-resource`
- boto3: `tag_resource` (client `frauddetector`)
- IAM actions: `frauddetector:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceARN` | string | yes | length 1..256; pattern `^arn\:aws[a-z-]{0,15}\:frauddetector\:[a-z0-9-]{3,20}\:[0-9]{12}\:[^\s]{2,128}$` | The resource ARN. |
| `tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..200 | The tags to assign to the resource. |

Response (`TagResourceResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes tags from a resource.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.UntagResource`
- CLI: `aws frauddetector untag-resource`
- boto3: `untag_resource` (client `frauddetector`)
- IAM actions: `frauddetector:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceARN` | string | yes | length 1..256; pattern `^arn\:aws[a-z-]{0,15}\:frauddetector\:[a-z0-9-]{3,20}\:[0-9]{12}\:[^\s]{2,128}$` | The ARN of the resource from which to remove the tag. |
| `tagKeys` | list<string> | yes | length 0..50 | The resource ARN. |

Response (`UntagResourceResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateDetectorVersion`

- Updates a detector version. The detector version attributes that you can update include models, external model endpoints, rules, rule execution mode, and description. You can only update a `DRAFT` detector version.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.UpdateDetectorVersion`
- CLI: `aws frauddetector update-detector-version`
- boto3: `update_detector_version` (client `frauddetector`)
- IAM actions: `frauddetector:UpdateDetectorVersion`

Request (`UpdateDetectorVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detectorId` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The parent detector ID for the detector version you want to update. |
| `detectorVersionId` | string | yes | length 1..5; pattern `^([1-9][0-9]*)$` | The detector version ID. |
| `externalModelEndpoints` | list<string> | yes |  | The Amazon SageMaker model endpoints to include in the detector version. |
| `rules` | list<[Rule](shapes-1.md#rule)> | yes |  | The rules to include in the detector version. |
| `description` | string | no | length 1..128 | The detector version description. |
| `modelVersions` | list<[ModelVersion](shapes-1.md#modelversion)> | no |  | The model versions to include in the detector version. |
| `ruleExecutionMode` | [RuleExecutionMode](shapes-1.md#ruleexecutionmode) | no |  | The rule execution mode to add to the detector.<br>If you specify `FIRST_MATCHED`, Amazon Fraud Detector evaluates rules sequentially, first to last, stopping at the first matched rule. Amazon Fraud dectector then provides the outcomes for that single rule.<br>If you specifiy `ALL_MATCHED`, Amazon Fraud Detector evaluates all rules and returns the outcomes for all matched rules. You can define and edit the rule mode at the detector version level, when it is in draft status.<br>The default behavior is `FIRST_MATCHED`. |

Response (`UpdateDetectorVersionResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateDetectorVersionMetadata`

- Updates the detector version's description. You can update the metadata for any detector version (`DRAFT, ACTIVE,` or `INACTIVE`).
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.UpdateDetectorVersionMetadata`
- CLI: `aws frauddetector update-detector-version-metadata`
- boto3: `update_detector_version_metadata` (client `frauddetector`)
- IAM actions: `frauddetector:UpdateDetectorVersionMetadata`

Request (`UpdateDetectorVersionMetadataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detectorId` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The detector ID. |
| `detectorVersionId` | string | yes | length 1..5; pattern `^([1-9][0-9]*)$` | The detector version ID. |
| `description` | string | yes | length 1..128 | The description. |

Response (`UpdateDetectorVersionMetadataResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateDetectorVersionStatus`

- Updates the detector version’s status. You can perform the following promotions or demotions using `UpdateDetectorVersionStatus`: `DRAFT` to `ACTIVE`, `ACTIVE` to `INACTIVE`, and `INACTIVE` to `ACTIVE`.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.UpdateDetectorVersionStatus`
- CLI: `aws frauddetector update-detector-version-status`
- boto3: `update_detector_version_status` (client `frauddetector`)
- IAM actions: `frauddetector:UpdateDetectorVersionStatus`

Request (`UpdateDetectorVersionStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `detectorId` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The detector ID. |
| `detectorVersionId` | string | yes | length 1..5; pattern `^([1-9][0-9]*)$` | The detector version ID. |
| `status` | [DetectorVersionStatus](shapes-1.md#detectorversionstatus) | yes |  | The new status.<br>The only supported values are `ACTIVE` and `INACTIVE` |

Response (`UpdateDetectorVersionStatusResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateEventLabel`

- Updates the specified event with a new label.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.UpdateEventLabel`
- CLI: `aws frauddetector update-event-label`
- boto3: `update_event_label` (client `frauddetector`)
- IAM actions: `frauddetector:UpdateEventLabel`

Request (`UpdateEventLabelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `eventId` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The ID of the event associated with the label to update. |
| `eventTypeName` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The event type of the event associated with the label to update. |
| `assignedLabel` | string | yes | length 1..64; pattern `^[0-9a-z_-]+$` | The new label to assign to the event. |
| `labelTimestamp` | string | yes | length 10..30 | The timestamp associated with the label. The timestamp must be specified using ISO 8601 standard in UTC. |

Response (`UpdateEventLabelResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateList`

- Updates a list.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.UpdateList`
- CLI: `aws frauddetector update-list`
- boto3: `update_list` (client `frauddetector`)
- IAM actions: `frauddetector:UpdateList`

Request (`UpdateListRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^[0-9a-z_]+$` | The name of the list to update. |
| `elements` | list<string> | no | length 0..100000 | One or more list elements to add or replace. If you are providing the elements, make sure to specify the `updateMode` to use.<br>If you are deleting all elements from the list, use `REPLACE` for the `updateMode` and provide an empty list (0 elements). |
| `description` | string | no | length 1..128 | The new description. |
| `updateMode` | [ListUpdateMode](shapes-1.md#listupdatemode) | no |  | The update mode (type).<br>- Use `APPEND` if you are adding elements to the list.<br>- Use `REPLACE` if you replacing existing elements in the list.<br>- Use `REMOVE` if you are removing elements from the list. |
| `variableType` | string | no | length 1..64; pattern `^[A-Z_]{1,64}$` | The variable type you want to assign to the list.<br>Note:<br>You cannot update a variable type of a list that already has a variable type assigned to it. You can assign a variable type to a list only if the list does not already have a variable type. |

Response (`UpdateListResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateModel`

- Updates model description.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.UpdateModel`
- CLI: `aws frauddetector update-model`
- boto3: `update_model` (client `frauddetector`)
- IAM actions: `frauddetector:UpdateModel`

Request (`UpdateModelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelId` | string | yes | length 1..64; pattern `^[0-9a-z_]+$` | The model ID. |
| `modelType` | [ModelTypeEnum](shapes-1.md#modeltypeenum) | yes |  | The model type. |
| `description` | string | no | length 1..128 | The new model description. |

Response (`UpdateModelResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateModelVersion`

- Updates a model version. Updating a model version retrains an existing model version using updated training data and produces a new minor version of the model. You can update the training data set location and data access role attributes using this action. This action creates and trains a new minor version of the model, for example version 1.01, 1.02, 1.03.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.UpdateModelVersion`
- CLI: `aws frauddetector update-model-version`
- boto3: `update_model_version` (client `frauddetector`)
- IAM actions: `frauddetector:UpdateModelVersion`

Request (`UpdateModelVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelId` | string | yes | length 1..64; pattern `^[0-9a-z_]+$` | The model ID. |
| `modelType` | [ModelTypeEnum](shapes-1.md#modeltypeenum) | yes |  | The model type. |
| `majorVersionNumber` | string | yes | length 1..5; pattern `^([1-9][0-9]*)$` | The major version number. |
| `externalEventsDetail` | [ExternalEventsDetail](shapes-1.md#externaleventsdetail) | no |  | The details of the external events data used for training the model version. Required if `trainingDataSource` is `EXTERNAL_EVENTS`. |
| `ingestedEventsDetail` | [IngestedEventsDetail](shapes-1.md#ingestedeventsdetail) | no |  | The details of the ingested event used for training the model version. Required if your `trainingDataSource` is `INGESTED_EVENTS`. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | A collection of key and value pairs. |

Response (`UpdateModelVersionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `modelId` | string | length 1..64; pattern `^[0-9a-z_]+$` | The model ID. |
| `modelType` | [ModelTypeEnum](shapes-1.md#modeltypeenum) |  | The model type. |
| `modelVersionNumber` | string | length 3..7; pattern `^[1-9][0-9]{0,3}\.[0-9]{1,2}$` | The model version number of the model version updated. |
| `status` | string |  | The status of the updated model version. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateModelVersionStatus`

- Updates the status of a model version.<br>You can perform the following status updates:<br>- Change the `TRAINING_IN_PROGRESS` status to `TRAINING_CANCELLED`.<br>- Change the `TRAINING_COMPLETE` status to `ACTIVE`.<br>- Change `ACTIVE` to `INACTIVE`.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.UpdateModelVersionStatus`
- CLI: `aws frauddetector update-model-version-status`
- boto3: `update_model_version_status` (client `frauddetector`)
- IAM actions: `frauddetector:UpdateModelVersionStatus`

Request (`UpdateModelVersionStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelId` | string | yes | length 1..64; pattern `^[0-9a-z_]+$` | The model ID of the model version to update. |
| `modelType` | [ModelTypeEnum](shapes-1.md#modeltypeenum) | yes |  | The model type. |
| `modelVersionNumber` | string | yes | length 3..7; pattern `^[1-9][0-9]{0,3}\.[0-9]{1,2}$` | The model version number. |
| `status` | [ModelVersionStatus](shapes-1.md#modelversionstatus) | yes |  | The model version status. |

Response (`UpdateModelVersionStatusResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateRuleMetadata`

- Updates a rule's metadata. The description attribute can be updated.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.UpdateRuleMetadata`
- CLI: `aws frauddetector update-rule-metadata`
- boto3: `update_rule_metadata` (client `frauddetector`)
- IAM actions: `frauddetector:UpdateRuleMetadata`

Request (`UpdateRuleMetadataRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rule` | [Rule](shapes-1.md#rule) | yes |  | The rule to update. |
| `description` | string | yes | length 1..128 | The rule description. |

Response (`UpdateRuleMetadataResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateRuleVersion`

- Updates a rule version resulting in a new rule version. Updates a rule version resulting in a new rule version (version 1, 2, 3 ...).
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.UpdateRuleVersion`
- CLI: `aws frauddetector update-rule-version`
- boto3: `update_rule_version` (client `frauddetector`)
- IAM actions: `frauddetector:TagResource`, `frauddetector:UpdateRuleVersion`

Request (`UpdateRuleVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rule` | [Rule](shapes-1.md#rule) | yes |  | The rule to update. |
| `description` | string | no | length 1..128 | The description. |
| `expression` | string | yes | length 1..4096; sensitive | The rule expression. |
| `language` | [Language](shapes-1.md#language) | yes |  | The language. |
| `outcomes` | list<string> | yes | length 1.. | The outcomes. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..200 | The tags to assign to the rule version. |

Response (`UpdateRuleVersionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `rule` | [Rule](shapes-1.md#rule) |  | The new rule version that was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateVariable`

- Updates a variable.
- HTTP: `POST /` with `X-Amz-Target: AWSHawksNestServiceFacade.UpdateVariable`
- CLI: `aws frauddetector update-variable`
- boto3: `update_variable` (client `frauddetector`)
- IAM actions: `frauddetector:UpdateVariable`

Request (`UpdateVariableRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the variable. |
| `defaultValue` | string | no |  | The new default value of the variable. |
| `description` | string | no |  | The new description. |
| `variableType` | string | no |  | The variable type. For more information see [Variable types](https://docs.aws.amazon.com/frauddetector/latest/ug/create-a-variable.html#variable-types). |

Response (`UpdateVariableResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/frauddetector/service/2019-11-15/frauddetector-2019-11-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_frauddetector.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `UpdateModelVersion`: `frauddetector:UpdateModelVersion` (linked to https://docs.aws.amazon.com/frauddetector/latest/api/API_UpdateModelVersion.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/frauddetector/2019-11-15/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/frauddetector/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
