---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/inspector/service/2016-02-16/inspector-2016-02-16.json
---

# Amazon Inspector operations (inspector) (part 2/2)

## Signature / Usage

Operations of `inspector` (sdkId `Inspector`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `StartAssessmentRun`

- Starts the assessment run specified by the ARN of the assessment template. For this API to function properly, you must not exceed the limit of running up to 500 concurrent agents per AWS account.
- HTTP: `POST /` with `X-Amz-Target: InspectorService.StartAssessmentRun`
- CLI: `aws inspector start-assessment-run`
- boto3: `start_assessment_run` (client `inspector`)
- IAM actions: `inspector:StartAssessmentRun`

Request (`StartAssessmentRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `assessmentTemplateArn` | string | yes | length 1..300 | The ARN of the assessment template of the assessment run that you want to start. |
| `assessmentRunName` | string | no | length 1..140 | You can specify the name for the assessment run. The name must be unique for the assessment template whose ARN is used to start the assessment run. |

Response (`StartAssessmentRunResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `assessmentRunArn` | string | length 1..300 | The ARN of the assessment run that has been started. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AgentsAlreadyRunningAssessmentException`](shapes-1.md#agentsalreadyrunningassessmentexception), [`InternalException`](shapes-1.md#internalexception), [`InvalidCrossAccountRoleException`](shapes-1.md#invalidcrossaccountroleexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceTemporarilyUnavailableException`](shapes-1.md#servicetemporarilyunavailableexception)

Example from the model (`smithy.api#examples` of `StartAssessmentRun`, lines 7025-7035 of the model file, verbatim): Start assessment run

```json
          {
            "title": "Start assessment run",
            "documentation": "Starts the assessment run specified by the ARN of the assessment template. For this API to function properly, you must not exceed the limit of running up to 500 concurrent agents per AWS account.",
            "input": {
              "assessmentTemplateArn": "arn:aws:inspector:us-west-2:123456789012:target/0-nvgVhaxX/template/0-it5r2S4T",
              "assessmentRunName": "examplerun"
            },
            "output": {
              "assessmentRunArn": "arn:aws:inspector:us-west-2:123456789012:target/0-nvgVhaxX/template/0-it5r2S4T/run/0-jOoroxyY"
            }
          }
```

### `StopAssessmentRun`

- Stops the assessment run that is specified by the ARN of the assessment run.
- HTTP: `POST /` with `X-Amz-Target: InspectorService.StopAssessmentRun`
- CLI: `aws inspector stop-assessment-run`
- boto3: `stop_assessment_run` (client `inspector`)
- IAM actions: `inspector:StopAssessmentRun`

Request (`StopAssessmentRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `assessmentRunArn` | string | yes | length 1..300 | The ARN of the assessment run that you want to stop. |
| `stopAction` | [StopAction](shapes-1.md#stopaction) | no |  | An input option that can be set to either START_EVALUATION or SKIP_EVALUATION. START_EVALUATION (the default value), stops the AWS agent from collecting data and begins the results evaluation and the findings generation process. SKIP_EVALUATION cancels the assessment run immediately, after which no findings are generated. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-1.md#internalexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceTemporarilyUnavailableException`](shapes-1.md#servicetemporarilyunavailableexception)

Example from the model (`smithy.api#examples` of `StopAssessmentRun`, lines 7120-7126 of the model file, verbatim): Stop assessment run

```json
          {
            "title": "Stop assessment run",
            "documentation": "Stops the assessment run that is specified by the ARN of the assessment run.",
            "input": {
              "assessmentRunArn": "arn:aws:inspector:us-west-2:123456789012:target/0-nvgVhaxX/template/0-it5r2S4T/run/0-11LMTAVe"
            }
          }
```

### `SubscribeToEvent`

- Enables the process of sending Amazon Simple Notification Service (SNS) notifications about a specified event to a specified SNS topic.
- HTTP: `POST /` with `X-Amz-Target: InspectorService.SubscribeToEvent`
- CLI: `aws inspector subscribe-to-event`
- boto3: `subscribe_to_event` (client `inspector`)
- IAM actions: `inspector:SubscribeToEvent`

Request (`SubscribeToEventRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..300 | The ARN of the assessment template that is used during the event for which you want to receive SNS notifications. |
| `event` | [InspectorEvent](shapes-1.md#inspectorevent) | yes |  | The event for which you want to receive SNS notifications. |
| `topicArn` | string | yes | length 1..300 | The ARN of the SNS topic to which the SNS notifications are sent. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-1.md#internalexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceTemporarilyUnavailableException`](shapes-1.md#servicetemporarilyunavailableexception)

Example from the model (`smithy.api#examples` of `SubscribeToEvent`, lines 7182-7190 of the model file, verbatim): Subscribe to event

```json
          {
            "title": "Subscribe to event",
            "documentation": "Enables the process of sending Amazon Simple Notification Service (SNS) notifications about a specified event to a specified SNS topic.",
            "input": {
              "resourceArn": "arn:aws:inspector:us-west-2:123456789012:target/0-nvgVhaxX/template/0-7sbz2Kz0",
              "event": "ASSESSMENT_RUN_COMPLETED",
              "topicArn": "arn:aws:sns:us-west-2:123456789012:exampletopic"
            }
          }
```

### `UnsubscribeFromEvent`

- Disables the process of sending Amazon Simple Notification Service (SNS) notifications about a specified event to a specified SNS topic.
- HTTP: `POST /` with `X-Amz-Target: InspectorService.UnsubscribeFromEvent`
- CLI: `aws inspector unsubscribe-from-event`
- boto3: `unsubscribe_from_event` (client `inspector`)
- IAM actions: `inspector:UnsubscribeFromEvent`

Request (`UnsubscribeFromEventRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 1..300 | The ARN of the assessment template that is used during the event for which you want to stop receiving SNS notifications. |
| `event` | [InspectorEvent](shapes-1.md#inspectorevent) | yes |  | The event for which you want to stop receiving SNS notifications. |
| `topicArn` | string | yes | length 1..300 | The ARN of the SNS topic to which SNS notifications are sent. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-1.md#internalexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceTemporarilyUnavailableException`](shapes-1.md#servicetemporarilyunavailableexception)

Example from the model (`smithy.api#examples` of `UnsubscribeFromEvent`, lines 7427-7435 of the model file, verbatim): Unsubscribe from event

```json
          {
            "title": "Unsubscribe from event",
            "documentation": "Disables the process of sending Amazon Simple Notification Service (SNS) notifications about a specified event to a specified SNS topic.",
            "input": {
              "resourceArn": "arn:aws:inspector:us-west-2:123456789012:target/0-nvgVhaxX/template/0-7sbz2Kz0",
              "event": "ASSESSMENT_RUN_COMPLETED",
              "topicArn": "arn:aws:sns:us-west-2:123456789012:exampletopic"
            }
          }
```

### `UpdateAssessmentTarget`

- Updates the assessment target that is specified by the ARN of the assessment target.<br>If resourceGroupArn is not specified, all EC2 instances in the current AWS account and region are included in the assessment target.
- HTTP: `POST /` with `X-Amz-Target: InspectorService.UpdateAssessmentTarget`
- CLI: `aws inspector update-assessment-target`
- boto3: `update_assessment_target` (client `inspector`)
- IAM actions: `inspector:UpdateAssessmentTarget`

Request (`UpdateAssessmentTargetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `assessmentTargetArn` | string | yes | length 1..300 | The ARN of the assessment target that you want to update. |
| `assessmentTargetName` | string | yes | length 1..140 | The name of the assessment target that you want to update. |
| `resourceGroupArn` | string | no | length 1..300 | The ARN of the resource group that is used to specify the new resource group to associate with the assessment target. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-1.md#internalexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`NoSuchEntityException`](shapes-1.md#nosuchentityexception), [`ServiceTemporarilyUnavailableException`](shapes-1.md#servicetemporarilyunavailableexception)

Example from the model (`smithy.api#examples` of `UpdateAssessmentTarget`, lines 7517-7525 of the model file, verbatim): Update assessment target

```json
          {
            "title": "Update assessment target",
            "documentation": "Updates the assessment target that is specified by the ARN of the assessment target.",
            "input": {
              "assessmentTargetArn": "arn:aws:inspector:us-west-2:123456789012:target/0-nvgVhaxX",
              "assessmentTargetName": "Example",
              "resourceGroupArn": "arn:aws:inspector:us-west-2:123456789012:resourcegroup/0-yNbgL5Pt"
            }
          }
```

## Notes

- Deprecated: https://docs.aws.amazon.com/general/latest/gr/full_shutdown_services.html (retrieved 2026-12-14) states "Services and features in full shutdown are completely removed from the AWS portfolio and are no longer available or supported in any capacity." Its table of services in full shutdown lists "Amazon Inspector Classic" with the End of Support Date "May 20, 2026".
- Amazon Inspector Classic and Amazon Inspector: https://docs.aws.amazon.com/managedservices/latest/userguide/inspector.html (retrieved 2026-12-14) states "For Amazon Inspector Classic, the `customer-inspector-admin-role-ssm-inspector-agent-policy` and `AmazonInspectorFullAccess` were required. However, there has been an update to the SSPS role `customer-inspector-admin-role`, which now includes an additional `policyAmazonInspector2FullAccess`. This new policy allows API permissions for the new version of Amazon Inspector." The AWS managed policy `AmazonInspectorFullAccess` (https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AmazonInspectorFullAccess.html, retrieved 2026-12-14) allows `"inspector:*"`, the IAM prefix of the operations of this model; `AmazonInspector2FullAccess` (https://docs.aws.amazon.com/aws-managed-policy/latest/reference/AmazonInspector2FullAccess.html, retrieved 2026-12-14) allows `"inspector2:*"`, the IAM prefix of the separate model `inspector2`.
- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/inspector/service/2016-02-16/inspector-2016-02-16.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_inspector.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/inspector/2016-02-16/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/inspector/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
