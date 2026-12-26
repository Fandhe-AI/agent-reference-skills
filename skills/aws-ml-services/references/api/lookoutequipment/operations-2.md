---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lookoutequipment/service/2020-12-15/lookoutequipment-2020-12-15.json
---

# Amazon Lookout for Equipment operations (lookoutequipment) (part 2/2)

## Signature / Usage

Operations of `lookoutequipment` (sdkId `LookoutEquipment`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `UpdateLabelGroup`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Updates the label group.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.UpdateLabelGroup`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `update_label_group` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:UpdateLabelGroup`

Request (`UpdateLabelGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LabelGroupName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the label group to be updated. |
| `FaultCodes` | list<string> | no | length 0..50 | Updates the code indicating the type of anomaly associated with the label.<br>Data in this field will be retained for service usage. Follow best practices for the security of your data. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateModel`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Updates a model in the account.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.UpdateModel`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `update_model` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:UpdateModel`, `iam:PassRole`

Request (`UpdateModelRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the model to update. |
| `LabelsInputConfiguration` | [LabelsInputConfiguration](shapes-1.md#labelsinputconfiguration) | no |  |  |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:aws(-[^:]+)?:iam::[0-9]{12}:role/.+$` | The ARN of the model to update. |
| `ModelDiagnosticsOutputConfiguration` | [ModelDiagnosticsOutputConfiguration](shapes-1.md#modeldiagnosticsoutputconfiguration) | no |  | The Amazon S3 location where you want Amazon Lookout for Equipment to save the pointwise model diagnostics for the model. You must also specify the `RoleArn` request parameter. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateModel`, lines 8349-8358 of the model file, verbatim): Updates a model

```json
          {
            "title": "Updates a model",
            "documentation": "",
            "input": {
              "ModelName": "sample-model",
              "LabelsInputConfiguration": {
                "LabelGroupName": "sample-label-group"
              }
            }
          }
```

### `UpdateRetrainingScheduler`

- Deprecated: End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/
- Updates a retraining scheduler.
- HTTP: `POST /` with `X-Amz-Target: AWSLookoutEquipmentFrontendService.UpdateRetrainingScheduler`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `update_retraining_scheduler` (client `lookoutequipment`)
- IAM actions: `lookoutequipment:UpdateRetrainingScheduler`

Request (`UpdateRetrainingSchedulerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelName` | string | yes | length 1..200; pattern `^[0-9a-zA-Z_-]{1,200}$` | The name of the model whose retraining scheduler you want to update. |
| `RetrainingStartDate` | timestamp | no |  | The start date for the retraining scheduler. Lookout for Equipment truncates the time you provide to the nearest UTC day. |
| `RetrainingFrequency` | string | no | length 1..10; pattern `^P(\dY)?(\d{1,2}M)?(\d{1,3}D)?$` | This parameter uses the [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601#Durations) standard to set the frequency at which you want retraining to occur in terms of Years, Months, and/or Days (note: other parameters like Time are not currently supported). The minimum value is 30 days (P30D) and the maximum value is 1 year (P1Y). For example, the following values are valid:<br>- P3M15D – Every 3 months and 15 days<br>- P2M – Every 2 months<br>- P150D – Every 150 days |
| `LookbackWindow` | string | no | pattern `^P180D$\|^P360D$\|^P540D$\|^P720D$` | The number of past days of data that will be used for retraining. |
| `PromoteMode` | [ModelPromoteMode](shapes-1.md#modelpromotemode) | no |  | Indicates how the service will use new models. In `MANAGED` mode, new models will automatically be used for inference if they have better performance than the current model. In `MANUAL` mode, the new models will not be used [until they are manually activated](https://docs.aws.amazon.com/lookout-for-equipment/latest/ug/versioning-model.html#model-activation). |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateRetrainingScheduler`, lines 8427-8435 of the model file, verbatim): Updates a retraining scheduler

```json
          {
            "title": "Updates a retraining scheduler",
            "documentation": "",
            "input": {
              "ModelName": "sample-model",
              "RetrainingStartDate": "2024-01-01T00:00:00Z",
              "RetrainingFrequency": "P1Y"
            }
          }
```

## Notes

- Removed upstream: `aws/api-models-aws` deleted the model of this service on 2026-12-23 (commit `5a881b5bf0022038e67ffbe69fe93e12b4338f82`, https://github.com/aws/api-models-aws/commit/5a881b5bf0022038e67ffbe69fe93e12b4338f82). This page is kept as generated from commit `5f67801665323ce243c208079783ed895324e99a` and is not regenerated from later commits.
- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lookoutequipment/service/2020-12-15/lookoutequipment-2020-12-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the operation `UpdateLabelGroup` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `UpdateModel` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Deprecated: the operation `UpdateRetrainingScheduler` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "End of support notice: On October 7, 2026, AWS ended support for Amazon Lookout for Equipment. For more information, see https://aws.amazon.com/products/lifecycle/", since "2026-10-07").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lookoutequipment.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/lookoutequipment/2020-12-15/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/lookoutequipment/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
