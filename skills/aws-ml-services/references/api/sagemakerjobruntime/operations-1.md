---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemakerjobruntime/service/2026-02-01/sagemakerjobruntime-2026-02-01.json
---

# Sagemaker Job Runtime Service operations (sagemakerjobruntime)

## Signature / Usage

Operations of `sagemakerjobruntime` (sdkId `SagemakerJobRuntime`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `CompleteRollout`

- Marks a rollout as complete, indicating that no further turns will be appended to the trajectory. After calling this operation, the trajectory is sealed and eligible for reward submission via the UpdateReward operation.
- HTTP: `POST /complete-rollout` (success 200)
- CLI: `aws sagemakerjobruntime complete-rollout`
- boto3: `complete_rollout` (client `sagemakerjobruntime`)
- IAM actions: `sagemaker:CallWithBearerToken`, `sagemaker:CompleteRollout`
- Idempotent

Request (`CompleteRolloutRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `JobArn` | string | header `X-Amzn-SageMaker-Job-Arn` | yes | length 1..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:job/[a-zA-Z0-9_\-]+/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The job ARN. |
| `TrajectoryId` | string | body | yes | length 1..256 | The trajectory ID to mark as complete. |
| `Status` | [CompletionStatus](shapes-1.md#completionstatus) | body | no |  | The target status for the trajectory. Defaults to READY if not specified. Set to FAILED if the rollout encountered an error and the trajectory should not be used for processing. |
| `ClientToken` | string | body | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`CompleteRolloutResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `CompleteRollout`, lines 556-565 of the model file, verbatim): Invoke CompleteRollout

```json
          {
            "title": "Invoke CompleteRollout",
            "documentation": "Marks a rollout as complete so the trajectory is sealed and eligible for reward submission.",
            "input": {
              "JobArn": "arn:aws:sagemaker:us-east-1:123456789012:job/AgentRFT/my-training-job",
              "TrajectoryId": "trajectory-001",
              "Status": "ready"
            },
            "output": {}
          }
```

### `Sample`

- Sends an inference request to the model during a job execution. The request and response bodies are forwarded to and from the model without modification. Each turn (prompt and response) is captured for later use.
- HTTP: `POST /sample` (success 200)
- CLI: `aws sagemakerjobruntime sample`
- boto3: `sample` (client `sagemakerjobruntime`)
- IAM actions: `sagemaker:CallWithBearerToken`, `sagemaker:Sample`

Request (`SampleRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `JobArn` | string | header `X-Amzn-SageMaker-Job-Arn` | yes | length 1..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:job/[a-zA-Z0-9_\-]+/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The job ARN that identifies which model session to route the inference request to. |
| `TrajectoryId` | string | header `X-Amzn-SageMaker-Trajectory-Id` | yes | length 1..256 | The trajectory ID for grouping turns into a single rollout. Each turn (prompt and response) is captured for later use. |
| `Body` | blob | payload | yes | sensitive | The raw inference request body in OpenAI-compatible JSON format. |

Response (`SampleResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ContentType` | string | header `Content-Type` |  | MIME type of the inference result. |
| `Body` | blob | payload | sensitive | The raw inference response body from the model. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `Sample`, lines 767-775 of the model file, verbatim): Invoke Sample

```json
          {
            "title": "Invoke Sample",
            "documentation": "Sends an inference request to the model and receives the response.",
            "input": {
              "JobArn": "arn:aws:sagemaker:us-east-1:123456789012:job/AgentRFT/my-training-job",
              "TrajectoryId": "trajectory-001",
              "Body": "eyJtb2RlbCI6Im15LW1vZGVsIiwibWVzc2FnZXMiOlt7InJvbGUiOiJ1c2VyIiwiY29udGVudCI6IkhlbGxvIn1dfQ=="
            }
          }
```

### `SampleWithResponseStream`

- Sends a streaming inference request to the model during a job execution. Returns the response as a stream of payload chunks. Each turn is captured for later use.
- HTTP: `POST /sample-with-response-stream` (success 200)
- CLI: `aws sagemakerjobruntime sample-with-response-stream`
- boto3: `sample_with_response_stream` (client `sagemakerjobruntime`)
- IAM actions: `sagemaker:CallWithBearerToken`, `sagemaker:SampleWithResponseStream`

Request (`SampleWithResponseStreamRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `JobArn` | string | header `X-Amzn-SageMaker-Job-Arn` | yes | length 1..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:job/[a-zA-Z0-9_\-]+/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The job ARN that identifies which model session to route the inference request to. |
| `TrajectoryId` | string | header `X-Amzn-SageMaker-Trajectory-Id` | yes | length 1..256 | The trajectory ID for grouping turns into a single rollout. Each turn is captured for later use. |
| `Body` | blob | payload | yes | sensitive | The raw inference request body in OpenAI-compatible JSON format. |

Response (`SampleWithResponseStreamResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ContentType` | string | header `Content-Type` |  | MIME type of the streaming inference result. |
| `Body` | blob | payload | sensitive | The streaming response body, delivered as a series of PayloadPart events. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `SampleWithResponseStream`, lines 870-878 of the model file, verbatim): Invoke SampleWithResponseStream

```json
          {
            "title": "Invoke SampleWithResponseStream",
            "documentation": "Sends a streaming inference request and receives the response as a stream of payload chunks.",
            "input": {
              "JobArn": "arn:aws:sagemaker:us-east-1:123456789012:job/AgentRFT/my-training-job",
              "TrajectoryId": "trajectory-001",
              "Body": "eyJtb2RlbCI6Im15LW1vZGVsIiwibWVzc2FnZXMiOlt7InJvbGUiOiJ1c2VyIiwiY29udGVudCI6IkhlbGxvIn1dfQ=="
            }
          }
```

### `UpdateReward`

- Updates the reward values for a trajectory and transitions it to reward-received status, signaling that it is eligible for processing. Call this operation after CompleteRollout to provide the computed reward scores.
- HTTP: `POST /update-reward` (success 200)
- CLI: `aws sagemakerjobruntime update-reward`
- boto3: `update_reward` (client `sagemakerjobruntime`)
- IAM actions: `sagemaker:CallWithBearerToken`, `sagemaker:UpdateReward`
- Idempotent

Request (`UpdateRewardRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `JobArn` | string | header `X-Amzn-SageMaker-Job-Arn` | yes | length 1..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:job/[a-zA-Z0-9_\-]+/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The job ARN. |
| `TrajectoryId` | string | body | yes | length 1..256 | The trajectory ID to update with reward values. |
| `Rewards` | list<double> | body | yes |  | The list of reward values to assign to this trajectory. Provide one reward value per turn in the trajectory. |
| `ClientToken` | string | body | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`UpdateRewardResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceError`](shapes-1.md#internalserviceerror), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateReward`, lines 1018-1031 of the model file, verbatim): Invoke UpdateReward

```json
          {
            "title": "Invoke UpdateReward",
            "documentation": "Updates the reward values for a completed trajectory.",
            "input": {
              "JobArn": "arn:aws:sagemaker:us-east-1:123456789012:job/AgentRFT/my-training-job",
              "TrajectoryId": "trajectory-001",
              "Rewards": [
                0.85,
                0.92,
                0.78
              ]
            },
            "output": {}
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemakerjobruntime/service/2026-02-01/sagemakerjobruntime-2026-02-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/sagemakerjobruntime/2026-02-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/sagemakerjobruntime/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
