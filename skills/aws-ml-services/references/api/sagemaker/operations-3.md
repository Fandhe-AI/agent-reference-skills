---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json
---

# Amazon SageMaker Service operations (sagemaker) (part 3/9)

## Signature / Usage

Operations of `sagemaker` (sdkId `SageMaker`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `DeleteContext`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: SageMaker.DeleteContext
```

## Options / Props

### `DeleteContext`

- Deletes an context.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteContext`
- CLI: `aws sagemaker delete-context`
- boto3: `delete_context` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteContext`

Request (`DeleteContextRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContextName` | string | yes | length 1..120; pattern `^[a-zA-Z0-9]([-_]*[a-zA-Z0-9]){0,119}$` | The name of the context to delete. |

Response (`DeleteContextResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ContextArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:context/` | The Amazon Resource Name (ARN) of the context. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteDataQualityJobDefinition`

- Deletes a data quality monitoring job definition.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteDataQualityJobDefinition`
- CLI: `aws sagemaker delete-data-quality-job-definition`
- boto3: `delete_data_quality_job_definition` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteDataQualityJobDefinition`

Request (`DeleteDataQualityJobDefinitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobDefinitionName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the data quality monitoring job definition to delete. |

Response: none

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteDeviceFleet`

- Deletes a fleet.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteDeviceFleet`
- CLI: `aws sagemaker delete-device-fleet`
- boto3: `delete_device_fleet` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteDeviceFleet`

Request (`DeleteDeviceFleetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeviceFleetName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the fleet to delete. |

Response: none

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse)

### `DeleteDomain`

- Used to delete a domain. If you onboarded with IAM mode, you will need to delete your domain to onboard again using IAM Identity Center. Use with caution. All of the members of the domain will lose access to their EFS volume, including data, notebooks, and other artifacts.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteDomain`
- CLI: `aws sagemaker delete-domain`
- boto3: `delete_domain` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteDomain`

Request (`DeleteDomainRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainId` | string | yes | length 0..63; pattern `^d-(-*[a-z0-9]){1,61}$` | The domain ID. |
| `RetentionPolicy` | [RetentionPolicy](shapes-9.md#retentionpolicy) | no |  | The retention policy for this domain, which specifies whether resources will be retained after the Domain is deleted. By default, all resources are retained (not automatically deleted). |

Response: none

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteEdgeDeploymentPlan`

- Deletes an edge deployment plan if (and only if) all the stages in the plan are inactive or there are no stages in the plan.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteEdgeDeploymentPlan`
- CLI: `aws sagemaker delete-edge-deployment-plan`
- boto3: `delete_edge_deployment_plan` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteEdgeDeploymentPlan`

Request (`DeleteEdgeDeploymentPlanRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EdgeDeploymentPlanName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the edge deployment plan to delete. |

Response: none

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse)

### `DeleteEdgeDeploymentStage`

- Delete a stage in an edge deployment plan if (and only if) the stage is inactive.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteEdgeDeploymentStage`
- CLI: `aws sagemaker delete-edge-deployment-stage`
- boto3: `delete_edge_deployment_stage` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteEdgeDeploymentStage`

Request (`DeleteEdgeDeploymentStageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EdgeDeploymentPlanName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the edge deployment plan from which the stage will be deleted. |
| `StageName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the stage. |

Response: none

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse)

### `DeleteEndpoint`

- Deletes an endpoint. SageMaker frees up all of the resources that were deployed when the endpoint was created.<br>SageMaker retires any custom KMS key grants associated with the endpoint, meaning you don't need to use the [RevokeGrant](http://docs.aws.amazon.com/kms/latest/APIReference/API_RevokeGrant.html) API call.<br>When you delete your endpoint, SageMaker asynchronously deletes associated endpoint resources such as KMS key grants. You might still see these resources in your account for a few minutes after deleting your endpoint. Do not delete or revoke the permissions for your `[ExecutionRoleArn](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateModel.html#sagemaker-CreateModel-request-ExecutionRoleArn)`, otherwise SageMaker cannot delete these resources.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteEndpoint`
- CLI: `aws sagemaker delete-endpoint`
- boto3: `delete_endpoint` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteEndpoint`

Request (`DeleteEndpointInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the endpoint that you want to delete. |

Response: none

### `DeleteEndpointConfig`

- Deletes an endpoint configuration. The `DeleteEndpointConfig` API deletes only the specified configuration. It does not delete endpoints created using the configuration.<br>You must not delete an `EndpointConfig` in use by an endpoint that is live or while the `UpdateEndpoint` or `CreateEndpoint` operations are being performed on the endpoint. If you delete the `EndpointConfig` of an endpoint that is active or being created or updated you may lose visibility into the instance type the endpoint is using. The endpoint must be deleted in order to stop incurring charges.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteEndpointConfig`
- CLI: `aws sagemaker delete-endpoint-config`
- boto3: `delete_endpoint_config` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteEndpointConfig`

Request (`DeleteEndpointConfigInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointConfigName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the endpoint configuration that you want to delete. |

Response: none

### `DeleteEndpointPolicy`

- Deletes the resource-based policy that is attached to an endpoint. After you delete the policy, other accounts can no longer send requests to the endpoint through an inference router. The endpoint continues to serve requests from your account. If the endpoint doesn't have a policy, the operation succeeds.<br>The change typically takes effect within 30 seconds, and can take up to 5 minutes. To revoke access for one account only, use [PutEndpointPolicy](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_PutEndpointPolicy.html) to replace the policy with one that doesn't include that account.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteEndpointPolicy`
- CLI: `aws sagemaker delete-endpoint-policy`
- boto3: `delete_endpoint_policy` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteEndpointPolicy`

Request (`DeleteEndpointPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EndpointName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the endpoint. The endpoint must be in your account and in the current Amazon Web Services Region. |

Response (`DeleteEndpointPolicyResponse`):

(no members)

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteExperiment`

- Deletes an SageMaker experiment. All trials associated with the experiment must be deleted first. Use the [ListTrials](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ListTrials.html) API to get a list of the trials associated with the experiment.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteExperiment`
- CLI: `aws sagemaker delete-experiment`
- boto3: `delete_experiment` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteExperiment`

Request (`DeleteExperimentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ExperimentName` | string | yes | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the experiment to delete. |

Response (`DeleteExperimentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ExperimentArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:experiment/` | The Amazon Resource Name (ARN) of the experiment that is being deleted. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteFeatureGroup`

- Delete the `FeatureGroup` and any data that was written to the `OnlineStore` of the `FeatureGroup`. Data cannot be accessed from the `OnlineStore` immediately after `DeleteFeatureGroup` is called.<br>Data written into the `OfflineStore` will not be deleted. The Amazon Web Services Glue database and tables that are automatically created for your `OfflineStore` are not deleted.<br>Note that it can take approximately 10-15 minutes to delete an `OnlineStore` `FeatureGroup` with the `InMemory` `StorageType`.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteFeatureGroup`
- CLI: `aws sagemaker delete-feature-group`
- boto3: `delete_feature_group` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteFeatureGroup`

Request (`DeleteFeatureGroupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FeatureGroupName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9]([_-]*[a-zA-Z0-9]){0,63}$` | The name of the `FeatureGroup` you want to delete. The name must be unique within an Amazon Web Services Region in an Amazon Web Services account. |

Response: none

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteFlowDefinition`

- Deletes the specified flow definition.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteFlowDefinition`
- CLI: `aws sagemaker delete-flow-definition`
- boto3: `delete_flow_definition` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteFlowDefinition`

Request (`DeleteFlowDefinitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FlowDefinitionName` | string | yes | length 1..63; pattern `^[a-z0-9](-*[a-z0-9]){0,62}$` | The name of the flow definition you are deleting. |

Response (`DeleteFlowDefinitionResponse`):

(no members)

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteGlobalInferenceGateway`

- Delete a global inference gateway and its member inference gateways, which are then free to join another global inference gateway. Asynchronous: the global inference gateway is DELETING while its managed endpoint resources are torn down; poll DescribeGlobalInferenceGateway until it returns ResourceNotFound. Does not touch the customer's clusters. Idempotent: a Delete whose Identifier matches no global inference gateway succeeds and echoes what the Identifier says (Arn and Id for an ARN or Id, Name for a name).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteGlobalInferenceGateway`
- CLI: `aws sagemaker delete-global-inference-gateway`
- boto3: `delete_global_inference_gateway` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteGlobalInferenceGateway`
- Idempotent

Request (`DeleteGlobalInferenceGatewayRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Identifier` | string | yes | length 1..2048 | The name, Amazon Resource Name (ARN), or ID of the global inference gateway to delete. |

Response (`DeleteGlobalInferenceGatewayResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Arn` | string | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]+:[0-9]{12}:global-inference-gateway/[a-z0-9]{12}$` | Set when a global inference gateway was deleted, and for an already-gone one when the Identifier was an ARN or Id. |
| `Id` | string | length 12..12; pattern `^[a-z0-9]{12}$` | Set when a global inference gateway was deleted, and for an already-gone one when the Identifier was an ARN or Id. |
| `Name` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | Set when a global inference gateway was deleted, and for an already-gone one when the Identifier was a name. |

Errors: [`ConflictException`](shapes-3.md#conflictexception)

### `DeleteHub`

- Delete a hub.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteHub`
- CLI: `aws sagemaker delete-hub`
- boto3: `delete_hub` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteHub`

Request (`DeleteHubRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HubName` | string | yes | pattern `^(arn:[a-z0-9-\.]{1,63}:sagemaker:\w+(?:-\w+)+:(\d{12}\|aws):hub\/)?[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the hub to delete. |

Response: none

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteHubContent`

- Delete the contents of a hub.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteHubContent`
- CLI: `aws sagemaker delete-hub-content`
- boto3: `delete_hub_content` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteHubContent`

Request (`DeleteHubContentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HubName` | string | yes | pattern `^(arn:[a-z0-9-\.]{1,63}:sagemaker:\w+(?:-\w+)+:(\d{12}\|aws):hub\/)?[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the hub that you want to delete content in. |
| `HubContentType` | [HubContentType](shapes-4.md#hubcontenttype) | yes |  | The type of content that you want to delete from a hub. |
| `HubContentName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the content that you want to delete from a hub. |
| `HubContentVersion` | string | yes | length 5..14; pattern `^\d{1,4}.\d{1,4}.\d{1,4}$` | The version of the content that you want to delete from a hub. |

Response: none

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteHubContentReference`

- Delete a hub content reference in order to remove a model from a private hub.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteHubContentReference`
- CLI: `aws sagemaker delete-hub-content-reference`
- boto3: `delete_hub_content_reference` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteHubContentReference`

Request (`DeleteHubContentReferenceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HubName` | string | yes | pattern `^(arn:[a-z0-9-\.]{1,63}:sagemaker:\w+(?:-\w+)+:(\d{12}\|aws):hub\/)?[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the hub to delete the hub content reference from. |
| `HubContentType` | [HubContentType](shapes-4.md#hubcontenttype) | yes |  | The type of hub content reference to delete. The only supported type of hub content reference to delete is `ModelReference`. |
| `HubContentName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the hub content to delete. |

Response: none

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteHumanTaskUi`

- Use this operation to delete a human task user interface (worker task template).<br>To see a list of human task user interfaces (work task templates) in your account, use [ListHumanTaskUis](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_ListHumanTaskUis.html). When you delete a worker task template, it no longer appears when you call `ListHumanTaskUis`.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteHumanTaskUi`
- CLI: `aws sagemaker delete-human-task-ui`
- boto3: `delete_human_task_ui` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteHumanTaskUi`

Request (`DeleteHumanTaskUiRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HumanTaskUiName` | string | yes | length 1..63; pattern `^[a-z0-9](-*[a-z0-9])*$` | The name of the human task user interface (work task template) you want to delete. |

Response (`DeleteHumanTaskUiResponse`):

(no members)

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteHyperParameterTuningJob`

- Deletes a hyperparameter tuning job. The `DeleteHyperParameterTuningJob` API deletes only the tuning job entry that was created in SageMaker when you called the `CreateHyperParameterTuningJob` API. It does not delete training jobs, artifacts, or the IAM role that you specified when creating the model.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteHyperParameterTuningJob`
- CLI: `aws sagemaker delete-hyper-parameter-tuning-job`
- boto3: `delete_hyper_parameter_tuning_job` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteHyperParameterTuningJob`

Request (`DeleteHyperParameterTuningJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HyperParameterTuningJobName` | string | yes | length 1..32; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,31}$` | The name of the hyperparameter tuning job that you want to delete. |

Response: none

### `DeleteImage`

- Deletes a SageMaker AI image and all versions of the image. The container images aren't deleted.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteImage`
- CLI: `aws sagemaker delete-image`
- boto3: `delete_image` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteImage`

Request (`DeleteImageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9]([-.]?[a-zA-Z0-9]){0,62}$` | The name of the image to delete. |

Response (`DeleteImageResponse`):

(no members)

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteImageVersion`

- Deletes a version of a SageMaker AI image. The container image the version represents isn't deleted.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteImageVersion`
- CLI: `aws sagemaker delete-image-version`
- boto3: `delete_image_version` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteImageVersion`

Request (`DeleteImageVersionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ImageName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9]([-.]?[a-zA-Z0-9]){0,62}$` | The name of the image to delete. |
| `Version` | integer | no | range 0.. | The version to delete. |
| `Alias` | string | no | length 1..128; pattern `^(?!^[.-])^([a-zA-Z0-9-_.]+)$` | The alias of the image to delete. |

Response (`DeleteImageVersionResponse`):

(no members)

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteInferenceComponent`

- Deletes an inference component.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteInferenceComponent`
- CLI: `aws sagemaker delete-inference-component`
- boto3: `delete_inference_component` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteInferenceComponent`

Request (`DeleteInferenceComponentInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InferenceComponentName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9]([\-a-zA-Z0-9]*[a-zA-Z0-9])?$` | The name of the inference component to delete. |

Response: none

### `DeleteInferenceExperiment`

- Deletes an inference experiment.<br>Note:<br>This operation does not delete your endpoint, variants, or any underlying resources. This operation only deletes the metadata of your experiment.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteInferenceExperiment`
- CLI: `aws sagemaker delete-inference-experiment`
- boto3: `delete_inference_experiment` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteInferenceExperiment`

Request (`DeleteInferenceExperimentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the inference experiment you want to delete. |

Response (`DeleteInferenceExperimentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `InferenceExperimentArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:inference-experiment/` | The ARN of the deleted inference experiment. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteInferenceRouter`

- Deletes an inference router. The endpoints and inference components that the router sends requests to aren't deleted.<br>If the router is being created, updated, or deleted, you get a `ConflictException`.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteInferenceRouter`
- CLI: `aws sagemaker delete-inference-router`
- boto3: `delete_inference_router` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteInferenceRouter`
- Idempotent

Request (`DeleteInferenceRouterInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InferenceRouterName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the inference router to delete. |

Response: none

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteJob`

- Deletes a job. This operation is idempotent. If the job is currently running, you must stop it before deleting it by calling `StopJob`.<br>The following operations are related to `DeleteJob`:<br>- `CreateJob`<br>- `StopJob`<br>- `DescribeJob`
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteJob`
- CLI: `aws sagemaker delete-job`
- boto3: `delete_job` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteJob`
- Idempotent

Request (`DeleteJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the job to delete. |
| `JobCategory` | [JobCategory](shapes-5.md#jobcategory) | yes |  | The category of the job to delete. |

Response (`DeleteJobResponse`):

(no members)

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteLeaderboard`

- Deletes a leaderboard and its tags.<br>You can't delete a leaderboard that has candidates. Delete its candidates first with `DeleteCandidate`. If the leaderboard still has candidates, `DeleteLeaderboard` returns a `ConflictException` error.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteLeaderboard`
- CLI: `aws sagemaker delete-leaderboard`
- boto3: `delete_leaderboard` (client `sagemaker`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DeleteLeaderboardRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 20..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):sagemaker:[a-z0-9-]+:[0-9]{12}:leaderboard/[a-zA-Z0-9/_-]+$` | The Amazon Resource Name (ARN) of the leaderboard to delete. |

Response (`DeleteLeaderboardResponse`):

(no members)

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteMlflowApp`

- Deletes an MLflow App.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteMlflowApp`
- CLI: `aws sagemaker delete-mlflow-app`
- boto3: `delete_mlflow_app` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteMlflowApp`

Request (`DeleteMlflowAppRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 1..128; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:mlflow-app/` | The ARN of the MLflow App to delete. |

Response (`DeleteMlflowAppResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Arn` | string | length 1..128; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:mlflow-app/` | The ARN of the deleted MLflow App. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteMlflowTrackingServer`

- Deletes an MLflow Tracking Server. For more information, see [Clean up MLflow resources](https://docs.aws.amazon.com/sagemaker/latest/dg/mlflow-cleanup.html.html).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteMlflowTrackingServer`
- CLI: `aws sagemaker delete-mlflow-tracking-server`
- boto3: `delete_mlflow_tracking_server` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteMlflowTrackingServer`

Request (`DeleteMlflowTrackingServerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrackingServerName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,255}$` | The name of the the tracking server to delete. |

Response (`DeleteMlflowTrackingServerResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrackingServerArn` | string | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:mlflow-tracking-server/` | A `TrackingServerArn` object, the ARN of the tracking server that is deleted if successfully found. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteModel`

- Deletes a model. The `DeleteModel` API deletes only the model entry that was created in SageMaker when you called the `CreateModel` API. It does not delete model artifacts, inference code, or the IAM role that you specified when creating the model.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteModel`
- CLI: `aws sagemaker delete-model`
- boto3: `delete_model` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteModel`

Request (`DeleteModelInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9]([\-a-zA-Z0-9]*[a-zA-Z0-9])?$` | The name of the model to delete. |

Response: none

### `DeleteModelBiasJobDefinition`

- Deletes an Amazon SageMaker AI model bias job definition.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteModelBiasJobDefinition`
- CLI: `aws sagemaker delete-model-bias-job-definition`
- boto3: `delete_model_bias_job_definition` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteModelBiasJobDefinition`

Request (`DeleteModelBiasJobDefinitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobDefinitionName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the model bias job definition to delete. |

Response: none

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteModelCard`

- Deletes an Amazon SageMaker Model Card.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteModelCard`
- CLI: `aws sagemaker delete-model-card`
- boto3: `delete_model_card` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteModelCard`

Request (`DeleteModelCardRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelCardName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the model card to delete. |

Response: none

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteModelExplainabilityJobDefinition`

- Deletes an Amazon SageMaker AI model explainability job definition.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteModelExplainabilityJobDefinition`
- CLI: `aws sagemaker delete-model-explainability-job-definition`
- boto3: `delete_model_explainability_job_definition` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteModelExplainabilityJobDefinition`

Request (`DeleteModelExplainabilityJobDefinitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobDefinitionName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the model explainability job definition to delete. |

Response: none

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteModelMonitorConfig`

- Deletes a model monitor configuration. You identify the configuration by its name or Amazon Resource Name (ARN). Deletion is asynchronous: the status of the configuration changes to `Deleting`, and SageMaker AI removes the configuration when deletion completes. The response is empty.<br>Note:<br>This operation is in public preview release for Amazon SageMaker AI and is subject to change. This feature is not recommended for production environments.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteModelMonitorConfig`
- CLI: `aws sagemaker delete-model-monitor-config`
- boto3: `delete_model_monitor_config` (client `sagemaker`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`DeleteModelMonitorConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelMonitorConfigNameOrArn` | string | yes | length 1..2048; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:model-monitor-config/\S+\|[a-zA-Z][a-zA-Z0-9-_]{0,127})$` | The name or Amazon Resource Name (ARN) of the model monitor configuration. Specify one of the following:<br>- The name of the model monitor configuration.<br>- The Amazon Resource Name (ARN) of the model monitor configuration. |

Response (`DeleteModelMonitorConfigResponse`):

(no members)

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteModelPackage`

- Deletes a model package.<br>A model package is used to create SageMaker models or list on Amazon Web Services Marketplace. Buyers can subscribe to model packages listed on Amazon Web Services Marketplace to create models in SageMaker.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteModelPackage`
- CLI: `aws sagemaker delete-model-package`
- boto3: `delete_model_package` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteModelPackage`

Request (`DeleteModelPackageInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelPackageName` | string | yes | length 1..176; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:[a-z\-]*\/)?([a-zA-Z0-9]([a-zA-Z0-9-]){0,62})(?<!-)(\/[0-9]{1,9})?$` | The name or Amazon Resource Name (ARN) of the model package to delete.<br>When you specify a name, the name must have 1 to 63 characters. Valid characters are a-z, A-Z, 0-9, and - (hyphen). |

Response: none

Errors: [`ConflictException`](shapes-3.md#conflictexception)

### `DeleteModelPackageGroup`

- Deletes the specified model group.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteModelPackageGroup`
- CLI: `aws sagemaker delete-model-package-group`
- boto3: `delete_model_package_group` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteModelPackageGroup`

Request (`DeleteModelPackageGroupInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelPackageGroupName` | string | yes | length 1..170; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:[a-z\-]*\/)?([a-zA-Z0-9]([a-zA-Z0-9-]){0,62})(?<!-)$` | The name of the model group to delete. |

Response: none

Errors: [`ConflictException`](shapes-3.md#conflictexception)

### `DeleteModelPackageGroupPolicy`

- Deletes a model group resource policy.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteModelPackageGroupPolicy`
- CLI: `aws sagemaker delete-model-package-group-policy`
- boto3: `delete_model_package_group_policy` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteModelPackageGroupPolicy`

Request (`DeleteModelPackageGroupPolicyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelPackageGroupName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the model group for which to delete the policy. |

Response: none

### `DeleteModelQualityJobDefinition`

- Deletes the secified model quality monitoring job definition.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteModelQualityJobDefinition`
- CLI: `aws sagemaker delete-model-quality-job-definition`
- boto3: `delete_model_quality_job_definition` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteModelQualityJobDefinition`

Request (`DeleteModelQualityJobDefinitionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobDefinitionName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the model quality monitoring job definition to delete. |

Response: none

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteMonitoringSchedule`

- Deletes a monitoring schedule. Also stops the schedule had not already been stopped. This does not delete the job execution history of the monitoring schedule.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteMonitoringSchedule`
- CLI: `aws sagemaker delete-monitoring-schedule`
- boto3: `delete_monitoring_schedule` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteMonitoringSchedule`

Request (`DeleteMonitoringScheduleRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MonitoringScheduleName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the monitoring schedule to delete. |

Response: none

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteNotebookInstance`

- Deletes an SageMaker AI notebook instance. Before you can delete a notebook instance, you must call the `StopNotebookInstance` API.<br>Important:<br>When you delete a notebook instance, you lose all of your data. SageMaker AI removes the ML compute instance, and deletes the ML storage volume and the network interface associated with the notebook instance.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteNotebookInstance`
- CLI: `aws sagemaker delete-notebook-instance`
- boto3: `delete_notebook_instance` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteNotebookInstance`

Request (`DeleteNotebookInstanceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NotebookInstanceName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the SageMaker AI notebook instance to delete. |

Response: none

### `DeleteNotebookInstanceLifecycleConfig`

- Deletes a notebook instance lifecycle configuration.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteNotebookInstanceLifecycleConfig`
- CLI: `aws sagemaker delete-notebook-instance-lifecycle-config`
- boto3: `delete_notebook_instance_lifecycle_config` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteNotebookInstanceLifecycleConfig`

Request (`DeleteNotebookInstanceLifecycleConfigInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NotebookInstanceLifecycleConfigName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the lifecycle configuration to delete. |

Response: none

### `DeleteOptimizationJob`

- Deletes an optimization job.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteOptimizationJob`
- CLI: `aws sagemaker delete-optimization-job`
- boto3: `delete_optimization_job` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteOptimizationJob`

Request (`DeleteOptimizationJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OptimizationJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name that you assigned to the optimization job. |

Response: none

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeletePartnerApp`

- Deletes a SageMaker Partner AI App.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeletePartnerApp`
- CLI: `aws sagemaker delete-partner-app`
- boto3: `delete_partner_app` (client `sagemaker`)
- IAM actions: `sagemaker:DeletePartnerApp`

Request (`DeletePartnerAppRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 1..128; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:partner-app\/app-[A-Z0-9]{12}$` | The ARN of the SageMaker Partner AI App to delete. |
| `ClientToken` | string | no | length 1..36; pattern `^[a-zA-Z0-9-]+$` | A unique token that guarantees that the call to this API is idempotent. |

Response (`DeletePartnerAppResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Arn` | string | length 1..128; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:partner-app\/app-[A-Z0-9]{12}$` | The ARN of the SageMaker Partner AI App that was deleted. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeletePipeline`

- Deletes a pipeline if there are no running instances of the pipeline. To delete a pipeline, you must stop all running instances of the pipeline using the `StopPipelineExecution` API. When you delete a pipeline, all instances of the pipeline are deleted.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeletePipeline`
- CLI: `aws sagemaker delete-pipeline`
- boto3: `delete_pipeline` (client `sagemaker`)
- IAM actions: `sagemaker:DeletePipeline`

Request (`DeletePipelineRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PipelineName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,255}$` | The name of the pipeline to delete. |
| `ClientRequestToken` | string | yes | length 32..128 | A unique, case-sensitive identifier that you provide to ensure the idempotency of the operation. An idempotent operation completes no more than one time. |

Response (`DeletePipelineResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PipelineArn` | string | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:([0-9]{12}\|aws):pipeline/` | The Amazon Resource Name (ARN) of the pipeline to delete. |

Errors: [`ConflictException`](shapes-3.md#conflictexception), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteProcessingJob`

- Deletes a processing job. After Amazon SageMaker deletes a processing job, all of the metadata for the processing job is lost. You can delete only processing jobs that are in a terminal state (`Stopped`, `Failed`, or `Completed`). You cannot delete a job that is in the `InProgress` or `Stopping` state. After deleting the job, you can reuse its name to create another processing job.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteProcessingJob`
- CLI: `aws sagemaker delete-processing-job`
- boto3: `delete_processing_job` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteProcessingJob`

Request (`DeleteProcessingJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProcessingJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the processing job to delete. |

Response: none

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteProject`

- Delete the specified project.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteProject`
- CLI: `aws sagemaker delete-project`
- boto3: `delete_project` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteProject`

Request (`DeleteProjectInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ProjectName` | string | yes | length 1..32; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,31}$` | The name of the project to delete. |

Response: none

Errors: [`ConflictException`](shapes-3.md#conflictexception)

### `DeleteSpace`

- Used to delete a space.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteSpace`
- CLI: `aws sagemaker delete-space`
- boto3: `delete_space` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteSpace`

Request (`DeleteSpaceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainId` | string | yes | length 0..63; pattern `^d-(-*[a-z0-9]){1,61}$` | The ID of the associated domain. |
| `SpaceName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the space. |

Response: none

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteStudioLifecycleConfig`

- Deletes the Amazon SageMaker AI Studio Lifecycle Configuration. In order to delete the Lifecycle Configuration, there must be no running apps using the Lifecycle Configuration. You must also remove the Lifecycle Configuration from UserSettings in all Domains and UserProfiles.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteStudioLifecycleConfig`
- CLI: `aws sagemaker delete-studio-lifecycle-config`
- boto3: `delete_studio_lifecycle_config` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteStudioLifecycleConfig`

Request (`DeleteStudioLifecycleConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StudioLifecycleConfigName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the Amazon SageMaker AI Studio Lifecycle Configuration to delete. |

Response: none

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteTags`

- Deletes the specified tags from an SageMaker resource.<br>To list a resource's tags, use the `ListTags` API.<br>Note:<br>When you call this API to delete tags from a hyperparameter tuning job, the deleted tags are not removed from training jobs that the hyperparameter tuning job launched before you called this API.<br>Note:<br>When you call this API to delete tags from a SageMaker Domain or User Profile, the deleted tags are not removed from Apps that the SageMaker Domain or User Profile launched before you called this API.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteTags`
- CLI: `aws sagemaker delete-tags`
- boto3: `delete_tags` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteTags`

Request (`DeleteTagsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | length 0..256; pattern `^arn:aws[a-z-]*:sagemaker:[a-z0-9-]*:[0-9]{12}:.+$` | The Amazon Resource Name (ARN) of the resource whose tags you want to delete. |
| `TagKeys` | list<string> | yes | length 1..50 | An array or one or more tag keys to delete. |

Response (`DeleteTagsOutput`):

(no members)

### `DeleteTrainingJob`

- Deletes a training job. After SageMaker deletes a training job, all of the metadata for the training job is lost. You can delete only training jobs that are in a terminal state (`Stopped`, `Failed`, or `Completed`) and don't retain an `Available` [managed warm pool](https://docs.aws.amazon.com/sagemaker/latest/dg/train-warm-pools.html). You cannot delete a job that is in the `InProgress` or `Stopping` state. After deleting the job, you can reuse its name to create another training job.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteTrainingJob`
- CLI: `aws sagemaker delete-training-job`
- boto3: `delete_training_job` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteTrainingJob`

Request (`DeleteTrainingJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrainingJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the training job to delete. |

Response: none

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteTrainingSession`

- Deletes a training session. You must stop a running session before deleting it. Use the `StopTrainingSession` operation to stop the session first.<br>The following operations are related to `DeleteTrainingSession`:<br>- `CreateTrainingSession`<br>- `DescribeTrainingSession`<br>- `StopTrainingSession`
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteTrainingSession`
- CLI: `aws sagemaker delete-training-session`
- boto3: `delete_training_session` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteTrainingSession`

Request (`DeleteTrainingSessionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrainingSessionName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the training session to delete. |

Response (`DeleteTrainingSessionResponse`):

(no members)

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteTrial`

- Deletes the specified trial. All trial components that make up the trial must be deleted first. Use the [DescribeTrialComponent](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeTrialComponent.html) API to get the list of trial components.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteTrial`
- CLI: `aws sagemaker delete-trial`
- boto3: `delete_trial` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteTrial`

Request (`DeleteTrialRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrialName` | string | yes | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the trial to delete. |

Response (`DeleteTrialResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrialArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:experiment-trial/` | The Amazon Resource Name (ARN) of the trial that is being deleted. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteTrialComponent`

- Deletes the specified trial component. A trial component must be disassociated from all trials before the trial component can be deleted. To disassociate a trial component from a trial, call the [DisassociateTrialComponent](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DisassociateTrialComponent.html) API.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteTrialComponent`
- CLI: `aws sagemaker delete-trial-component`
- boto3: `delete_trial_component` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteTrialComponent`

Request (`DeleteTrialComponentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrialComponentName` | string | yes | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the component to delete. |

Response (`DeleteTrialComponentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrialComponentArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:experiment-trial-component/` | The Amazon Resource Name (ARN) of the component is being deleted. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteUserProfile`

- Deletes a user profile. When a user profile is deleted, the user loses access to their EFS volume, including data, notebooks, and other artifacts.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteUserProfile`
- CLI: `aws sagemaker delete-user-profile`
- boto3: `delete_user_profile` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteUserProfile`

Request (`DeleteUserProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainId` | string | yes | length 0..63; pattern `^d-(-*[a-z0-9]){1,61}$` | The domain ID. |
| `UserProfileName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The user profile name. |

Response: none

Errors: [`ResourceInUse`](shapes-8.md#resourceinuse), [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DeleteWorkforce`

- Use this operation to delete a workforce.<br>If you want to create a new workforce in an Amazon Web Services Region where a workforce already exists, use this operation to delete the existing workforce and then use [CreateWorkforce](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateWorkforce.html) to create a new workforce.<br>Important:<br>If a private workforce contains one or more work teams, you must use the [DeleteWorkteam](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DeleteWorkteam.html) operation to delete all work teams before you delete the workforce. If you try to delete a workforce that contains one or more work teams, you will receive a `ResourceInUse` error.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteWorkforce`
- CLI: `aws sagemaker delete-workforce`
- boto3: `delete_workforce` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteWorkforce`

Request (`DeleteWorkforceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkforceName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9]([a-zA-Z0-9\-]){0,62}$` | The name of the workforce. |

Response (`DeleteWorkforceResponse`):

(no members)

### `DeleteWorkteam`

- Deletes an existing work team. This operation can't be undone.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeleteWorkteam`
- CLI: `aws sagemaker delete-workteam`
- boto3: `delete_workteam` (client `sagemaker`)
- IAM actions: `sagemaker:DeleteWorkteam`

Request (`DeleteWorkteamRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `WorkteamName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the work team to delete. |

Response (`DeleteWorkteamResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Success` | boolean |  | Returns `true` if the work team was successfully deleted; otherwise, returns `false`. |

Errors: [`ResourceLimitExceeded`](shapes-8.md#resourcelimitexceeded)

### `DeregisterDevices`

- Deregisters the specified devices. After you deregister a device, you will need to re-register the devices.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DeregisterDevices`
- CLI: `aws sagemaker deregister-devices`
- boto3: `deregister_devices` (client `sagemaker`)
- IAM actions: `sagemaker:DeregisterDevices`

Request (`DeregisterDevicesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DeviceFleetName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the fleet the devices belong to. |
| `DeviceNames` | list<string> | yes |  | The unique IDs of the devices. |

Response: none

### `DescribeAIBenchmarkJob`

- Returns details of an AI benchmark job, including its status, configuration, target endpoint, and timing information.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeAIBenchmarkJob`
- CLI: `aws sagemaker describe-ai-benchmark-job`
- boto3: `describe_ai_benchmark_job` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeAIBenchmarkJob`

Request (`DescribeAIBenchmarkJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AIBenchmarkJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the AI benchmark job to describe. |

Response (`DescribeAIBenchmarkJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AIBenchmarkJobName` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the AI benchmark job. |
| `AIBenchmarkJobArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:ai-benchmark-job/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the AI benchmark job. |
| `AIBenchmarkJobStatus` | [AIBenchmarkJobStatus](shapes-1.md#aibenchmarkjobstatus) |  | The status of the AI benchmark job. |
| `FailureReason` | string | length 0..1024 | If the benchmark job failed, the reason it failed. |
| `BenchmarkTarget` | [AIBenchmarkTarget](shapes-1.md#aibenchmarktarget) |  | The target endpoint that was benchmarked. |
| `OutputConfig` | [AIBenchmarkOutputResult](shapes-1.md#aibenchmarkoutputresult) |  | The output configuration for the benchmark job, including the Amazon S3 output location and CloudWatch log information. |
| `AIWorkloadConfigIdentifier` | string | length 1..256; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:[a-z\-]*/)?([a-zA-Z0-9]([a-zA-Z0-9\-]){0,62})(?<!-)$` | The name or Amazon Resource Name (ARN) of the AI workload configuration used for this benchmark job. |
| `RoleArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role used by the benchmark job. |
| `NetworkConfig` | [AIBenchmarkNetworkConfig](shapes-12.md#aibenchmarknetworkconfig) |  | The network configuration for the benchmark job. |
| `CreationTime` | timestamp |  | A timestamp that indicates when the benchmark job was created. |
| `StartTime` | timestamp |  | A timestamp that indicates when the benchmark job started running. |
| `EndTime` | timestamp |  | A timestamp that indicates when the benchmark job completed. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | length 0..50 | The tags associated with the benchmark job. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeAIRecommendationJob`

- Returns details of an AI recommendation job, including its status, model source, performance targets, optimization recommendations, and deployment configurations.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeAIRecommendationJob`
- CLI: `aws sagemaker describe-ai-recommendation-job`
- boto3: `describe_ai_recommendation_job` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeAIRecommendationJob`

Request (`DescribeAIRecommendationJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AIRecommendationJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the AI recommendation job to describe. |

Response (`DescribeAIRecommendationJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AIRecommendationJobName` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the AI recommendation job. |
| `AIRecommendationJobArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:ai-recommendation-job/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the AI recommendation job. |
| `AIRecommendationJobStatus` | [AIRecommendationJobStatus](shapes-1.md#airecommendationjobstatus) |  | The status of the AI recommendation job. |
| `FailureReason` | string | length 0..1024 | If the recommendation job failed, the reason it failed. |
| `ModelSource` | [AIModelSource](shapes-1.md#aimodelsource) |  | The source of the model that was analyzed. |
| `OutputConfig` | [AIRecommendationOutputResult](shapes-1.md#airecommendationoutputresult) |  | The output configuration for the recommendation job. |
| `InferenceSpecification` | [AIRecommendationInferenceSpecification](shapes-1.md#airecommendationinferencespecification) |  | The inference framework configuration. |
| `AIWorkloadConfigIdentifier` | string | length 1..256; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:[a-z\-]*/)?([a-zA-Z0-9]([a-zA-Z0-9\-]){0,62})(?<!-)$` | The name or Amazon Resource Name (ARN) of the AI workload configuration used for this recommendation job. |
| `OptimizeModel` | boolean |  | Whether model optimization techniques were allowed. |
| `PerformanceTarget` | [AIRecommendationPerformanceTarget](shapes-1.md#airecommendationperformancetarget) |  | The performance targets specified for the recommendation job. |
| `Recommendations` | list<[AIRecommendation](shapes-1.md#airecommendation)> |  | The list of optimization recommendations generated by the job. Each recommendation includes optimization details, deployment configuration, expected performance metrics, and the associated benchmark job ARN. |
| `RoleArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The Amazon Resource Name (ARN) of the IAM role used by the recommendation job. |
| `ComputeSpec` | [AIRecommendationComputeSpec](shapes-1.md#airecommendationcomputespec) |  | The compute resource specification for the recommendation job. |
| `AdapterSource` | [AIAdapterSource](shapes-1.md#aiadaptersource) |  | The LoRA adapter source that you specified when you created the recommendation job. This field is absent when you created the job without LoRA adapters. |
| `CreationTime` | timestamp |  | A timestamp that indicates when the recommendation job was created. |
| `StartTime` | timestamp |  | A timestamp that indicates when the recommendation job started running. |
| `EndTime` | timestamp |  | A timestamp that indicates when the recommendation job completed. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | length 0..50 | The tags associated with the recommendation job. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeAIWorkloadConfig`

- Returns details of an AI workload configuration, including the dataset configuration, benchmark tool settings, tags, and creation time.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeAIWorkloadConfig`
- CLI: `aws sagemaker describe-ai-workload-config`
- boto3: `describe_ai_workload_config` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeAIWorkloadConfig`

Request (`DescribeAIWorkloadConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AIWorkloadConfigName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the AI workload configuration to describe. |

Response (`DescribeAIWorkloadConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AIWorkloadConfigName` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the AI workload configuration. |
| `AIWorkloadConfigArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:ai-workload-config/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the AI workload configuration. |
| `DatasetConfig` | [AIDatasetConfig](shapes-1.md#aidatasetconfig) |  | The dataset configuration for the workload. |
| `AIWorkloadConfigs` | [AIWorkloadConfigs](shapes-12.md#aiworkloadconfigs) |  | The benchmark tool configuration and workload specification. |
| `Tags` | list<[Tag](shapes-10.md#tag)> | length 0..50 | The tags associated with the AI workload configuration. |
| `CreationTime` | timestamp |  | A timestamp that indicates when the AI workload configuration was created. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeAction`

- Describes an action.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeAction`
- CLI: `aws sagemaker describe-action`
- boto3: `describe_action` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeAction`

Request (`DescribeActionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActionName` | string | yes | length 1..256; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:(experiment\|experiment-trial\|experiment-trial-component\|artifact\|action\|context)\/)?([a-zA-Z0-9](-*[a-zA-Z0-9]){0,119})$` | The name of the action to describe. |

Response (`DescribeActionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ActionName` | string | length 1..256; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:(experiment\|experiment-trial\|experiment-trial-component\|artifact\|action\|context)\/)?([a-zA-Z0-9](-*[a-zA-Z0-9]){0,119})$` | The name of the action. |
| `ActionArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:action/` | The Amazon Resource Name (ARN) of the action. |
| `Source` | [ActionSource](shapes-1.md#actionsource) |  | The source of the action. |
| `ActionType` | string | length 0..256 | The type of the action. |
| `Description` | string | length 0..3072; pattern `.*` | The description of the action. |
| `Status` | [ActionStatus](shapes-1.md#actionstatus) |  | The status of the action. |
| `Properties` | map<string, string> | length 0..30 | A list of the action's properties. |
| `CreationTime` | timestamp |  | When the action was created. |
| `CreatedBy` | [UserContext](shapes-11.md#usercontext) |  |  |
| `LastModifiedTime` | timestamp |  | When the action was last modified. |
| `LastModifiedBy` | [UserContext](shapes-11.md#usercontext) |  |  |
| `MetadataProperties` | [MetadataProperties](shapes-5.md#metadataproperties) |  |  |
| `LineageGroupArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:lineage-group/` | The Amazon Resource Name (ARN) of the lineage group. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeAlgorithm`

- Returns a description of the specified algorithm that is in your account.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeAlgorithm`
- CLI: `aws sagemaker describe-algorithm`
- boto3: `describe_algorithm` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeAlgorithm`

Request (`DescribeAlgorithmInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AlgorithmName` | string | yes | length 1..170; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:[a-z\-]*\/)?([a-zA-Z0-9]([a-zA-Z0-9-]){0,62})(?<!-)$` | The name of the algorithm to describe. |

Response (`DescribeAlgorithmOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AlgorithmName` | string | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the algorithm being described. |
| `AlgorithmArn` | string | length 1..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]{9,16}:[0-9]{12}:algorithm/[\S]{1,2048}$` | The Amazon Resource Name (ARN) of the algorithm. |
| `AlgorithmDescription` | string | length 0..1024; pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}]*$` | A brief summary about the algorithm. |
| `CreationTime` | timestamp |  | A timestamp specifying when the algorithm was created. |
| `TrainingSpecification` | [TrainingSpecification](shapes-11.md#trainingspecification) |  | Details about training jobs run by this algorithm. |
| `InferenceSpecification` | [InferenceSpecification](shapes-11.md#inferencespecification) |  | Details about inference jobs that the algorithm runs. |
| `ValidationSpecification` | [AlgorithmValidationSpecification](shapes-11.md#algorithmvalidationspecification) |  | Details about configurations for one or more training jobs that SageMaker runs to test the algorithm. |
| `AlgorithmStatus` | [AlgorithmStatus](shapes-1.md#algorithmstatus) |  | The current status of the algorithm. |
| `AlgorithmStatusDetails` | [AlgorithmStatusDetails](shapes-3.md#algorithmstatusdetails) |  | Details about the current status of the algorithm. |
| `ProductId` | string | length 0..256; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The product identifier of the algorithm. |
| `CertifyForMarketplace` | boolean |  | Whether the algorithm is certified to be listed in Amazon Web Services Marketplace. |

### `DescribeApp`

- Describes the app.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeApp`
- CLI: `aws sagemaker describe-app`
- boto3: `describe_app` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeApp`

Request (`DescribeAppRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainId` | string | yes | length 0..63; pattern `^d-(-*[a-z0-9]){1,61}$` | The domain ID. |
| `UserProfileName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The user profile name. If this value is not set, then `SpaceName` must be set. |
| `SpaceName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the space. |
| `AppType` | [AppType](shapes-1.md#apptype) | yes |  | The type of app. |
| `AppName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the app. |

Response (`DescribeAppResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AppArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:app/` | The Amazon Resource Name (ARN) of the app. |
| `AppType` | [AppType](shapes-1.md#apptype) |  | The type of app. |
| `AppName` | string | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the app. |
| `DomainId` | string | length 0..63; pattern `^d-(-*[a-z0-9]){1,61}$` | The domain ID. |
| `UserProfileName` | string | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The user profile name. |
| `SpaceName` | string | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the space. If this value is not set, then `UserProfileName` must be set. |
| `Status` | [AppStatus](shapes-1.md#appstatus) |  | The status. |
| `EffectiveTrustedIdentityPropagationStatus` | [FeatureStatus](shapes-4.md#featurestatus) |  | The effective status of Trusted Identity Propagation (TIP) for this application. When enabled, user identities from IAM Identity Center are being propagated through the application to TIP enabled Amazon Web Services services. When disabled, standard IAM role-based access is used. |
| `RecoveryMode` | boolean |  | Indicates whether the application is launched in recovery mode. |
| `LastHealthCheckTimestamp` | timestamp |  | The timestamp of the last health check. |
| `LastUserActivityTimestamp` | timestamp |  | The timestamp of the last user's activity. `LastUserActivityTimestamp` is also updated when SageMaker AI performs health checks without user activity. As a result, this value is set to the same value as `LastHealthCheckTimestamp`. |
| `CreationTime` | timestamp |  | The creation time of the application.<br>Note:<br>After an application has been shut down for 24 hours, SageMaker AI deletes all metadata for the application. To be considered an update and retain application metadata, applications must be restarted within 24 hours after the previous application has been shut down. After this time window, creation of an application is considered a new application rather than an update of the previous application. |
| `FailureReason` | string | length 0..1024 | The failure reason. |
| `ResourceSpec` | [ResourceSpec](shapes-8.md#resourcespec) |  | The instance type and the Amazon Resource Name (ARN) of the SageMaker AI image created on the instance. |
| `BuiltInLifecycleConfigArn` | string | length 0..256; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:studio-lifecycle-config/.*\|None)$` | The lifecycle configuration that runs before the default lifecycle configuration |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeAppImageConfig`

- Describes an AppImageConfig.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeAppImageConfig`
- CLI: `aws sagemaker describe-app-image-config`
- boto3: `describe_app_image_config` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeAppImageConfig`

Request (`DescribeAppImageConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AppImageConfigName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the AppImageConfig to describe. |

Response (`DescribeAppImageConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AppImageConfigArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:app-image-config/` | The ARN of the AppImageConfig. |
| `AppImageConfigName` | string | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the AppImageConfig. |
| `CreationTime` | timestamp |  | When the AppImageConfig was created. |
| `LastModifiedTime` | timestamp |  | When the AppImageConfig was last modified. |
| `KernelGatewayImageConfig` | [KernelGatewayImageConfig](shapes-5.md#kernelgatewayimageconfig) |  | The configuration of a KernelGateway app. |
| `JupyterLabAppImageConfig` | [JupyterLabAppImageConfig](shapes-5.md#jupyterlabappimageconfig) |  | The configuration of the JupyterLab app. |
| `CodeEditorAppImageConfig` | [CodeEditorAppImageConfig](shapes-4.md#codeeditorappimageconfig) |  | The configuration of the Code Editor app. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeArtifact`

- Describes an artifact.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeArtifact`
- CLI: `aws sagemaker describe-artifact`
- boto3: `describe_artifact` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeArtifact`

Request (`DescribeArtifactRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ArtifactArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:artifact/` | The Amazon Resource Name (ARN) of the artifact to describe. |

Response (`DescribeArtifactResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ArtifactName` | string | length 1..256; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:(experiment\|experiment-trial\|experiment-trial-component\|artifact\|action\|context)\/)?([a-zA-Z0-9](-*[a-zA-Z0-9]){0,119})$` | The name of the artifact. |
| `ArtifactArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:artifact/` | The Amazon Resource Name (ARN) of the artifact. |
| `Source` | [ArtifactSource](shapes-1.md#artifactsource) |  | The source of the artifact. |
| `ArtifactType` | string | length 0..256 | The type of the artifact. |
| `Properties` | map<string, string> | length 0..30 | A list of the artifact's properties. |
| `CreationTime` | timestamp |  | When the artifact was created. |
| `CreatedBy` | [UserContext](shapes-11.md#usercontext) |  |  |
| `LastModifiedTime` | timestamp |  | When the artifact was last modified. |
| `LastModifiedBy` | [UserContext](shapes-11.md#usercontext) |  |  |
| `MetadataProperties` | [MetadataProperties](shapes-5.md#metadataproperties) |  |  |
| `LineageGroupArn` | string | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:lineage-group/` | The Amazon Resource Name (ARN) of the lineage group. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeAutoMLJob`

- Returns information about an AutoML job created by calling [CreateAutoMLJob](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateAutoMLJob.html).<br>Note:<br>AutoML jobs created by calling [CreateAutoMLJobV2](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateAutoMLJobV2.html) cannot be described by `DescribeAutoMLJob`.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeAutoMLJob`
- CLI: `aws sagemaker describe-auto-ml-job`
- boto3: `describe_auto_ml_job` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeAutoMLJob`

Request (`DescribeAutoMLJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoMLJobName` | string | yes | length 1..32; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,31}$` | Requests information about an AutoML job using its unique name. |

Response (`DescribeAutoMLJobResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AutoMLJobName` | string | length 1..32; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,31}$` | Returns the name of the AutoML job. |
| `AutoMLJobArn` | string | length 1..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:automl-job/` | Returns the ARN of the AutoML job. |
| `InputDataConfig` | list<[AutoMLChannel](shapes-3.md#automlchannel)> | length 1..2 | Returns the input data configuration for the AutoML job. |
| `OutputDataConfig` | [AutoMLOutputDataConfig](shapes-1.md#automloutputdataconfig) |  | Returns the job's output data config. |
| `RoleArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM role that has read permission to the input data location and write permission to the output data location in Amazon S3. |
| `AutoMLJobObjective` | [AutoMLJobObjective](shapes-1.md#automljobobjective) |  | Returns the job's objective. |
| `ProblemType` | [ProblemType](shapes-7.md#problemtype) |  | Returns the job's problem type. |
| `AutoMLJobConfig` | [AutoMLJobConfig](shapes-12.md#automljobconfig) |  | Returns the configuration for the AutoML job. |
| `CreationTime` | timestamp |  | Returns the creation time of the AutoML job. |
| `EndTime` | timestamp |  | Returns the end time of the AutoML job. |
| `LastModifiedTime` | timestamp |  | Returns the job's last modified time. |
| `FailureReason` | string | length 0..1024 | Returns the failure reason for an AutoML job, when applicable. |
| `PartialFailureReasons` | list<[AutoMLPartialFailureReason](shapes-1.md#automlpartialfailurereason)> | length 1..5 | Returns a list of reasons for partial failures within an AutoML job. |
| `BestCandidate` | [AutoMLCandidate](shapes-7.md#automlcandidate) |  | The best model candidate selected by SageMaker AI Autopilot using both the best objective metric and lowest [InferenceLatency](https://docs.aws.amazon.com/sagemaker/latest/dg/autopilot-metrics-validation.html) for an experiment. |
| `AutoMLJobStatus` | [AutoMLJobStatus](shapes-1.md#automljobstatus) |  | Returns the status of the AutoML job. |
| `AutoMLJobSecondaryStatus` | [AutoMLJobSecondaryStatus](shapes-1.md#automljobsecondarystatus) |  | Returns the secondary status of the AutoML job. |
| `GenerateCandidateDefinitionsOnly` | boolean |  | Indicates whether the output for an AutoML job generates candidate definitions only. |
| `AutoMLJobArtifacts` | [AutoMLJobArtifacts](shapes-1.md#automljobartifacts) |  | Returns information on the job's artifacts found in `AutoMLJobArtifacts`. |
| `ResolvedAttributes` | [ResolvedAttributes](shapes-8.md#resolvedattributes) |  | Contains `ProblemType`, `AutoMLJobObjective`, and `CompletionCriteria`. If you do not provide these values, they are inferred. |
| `ModelDeployConfig` | [ModelDeployConfig](shapes-6.md#modeldeployconfig) |  | Indicates whether the model was deployed automatically to an endpoint and the name of that endpoint if deployed automatically. |
| `ModelDeployResult` | [ModelDeployResult](shapes-6.md#modeldeployresult) |  | Provides information about endpoint for the model deployment. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeAutoMLJobV2`

- Returns information about an AutoML job created by calling [CreateAutoMLJobV2](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateAutoMLJobV2.html) or [CreateAutoMLJob](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateAutoMLJob.html).
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeAutoMLJobV2`
- CLI: `aws sagemaker describe-auto-ml-job-v2`
- boto3: `describe_auto_ml_job_v2` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeAutoMLJobV2`

Request (`DescribeAutoMLJobV2Request`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AutoMLJobName` | string | yes | length 1..32; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,31}$` | Requests information about an AutoML job V2 using its unique name. |

Response (`DescribeAutoMLJobV2Response`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AutoMLJobName` | string | length 1..32; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,31}$` | Returns the name of the AutoML job V2. |
| `AutoMLJobArn` | string | length 1..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:automl-job/` | Returns the Amazon Resource Name (ARN) of the AutoML job V2. |
| `AutoMLJobInputDataConfig` | list<[AutoMLJobChannel](shapes-3.md#automljobchannel)> | length 1..2 | Returns an array of channel objects describing the input data and their location. |
| `OutputDataConfig` | [AutoMLOutputDataConfig](shapes-1.md#automloutputdataconfig) |  | Returns the job's output data config. |
| `RoleArn` | string | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM role that has read permission to the input data location and write permission to the output data location in Amazon S3. |
| `AutoMLJobObjective` | [AutoMLJobObjective](shapes-1.md#automljobobjective) |  | Returns the job's objective. |
| `AutoMLProblemTypeConfig` | [AutoMLProblemTypeConfig](shapes-10.md#automlproblemtypeconfig) |  | Returns the configuration settings of the problem type set for the AutoML job V2. |
| `AutoMLProblemTypeConfigName` | [AutoMLProblemTypeConfigName](shapes-1.md#automlproblemtypeconfigname) |  | Returns the name of the problem type configuration set for the AutoML job V2. |
| `CreationTime` | timestamp |  | Returns the creation time of the AutoML job V2. |
| `EndTime` | timestamp |  | Returns the end time of the AutoML job V2. |
| `LastModifiedTime` | timestamp |  | Returns the job's last modified time. |
| `FailureReason` | string | length 0..1024 | Returns the reason for the failure of the AutoML job V2, when applicable. |
| `PartialFailureReasons` | list<[AutoMLPartialFailureReason](shapes-1.md#automlpartialfailurereason)> | length 1..5 | Returns a list of reasons for partial failures within an AutoML job V2. |
| `BestCandidate` | [AutoMLCandidate](shapes-7.md#automlcandidate) |  | Information about the candidate produced by an AutoML training job V2, including its status, steps, and other properties. |
| `AutoMLJobStatus` | [AutoMLJobStatus](shapes-1.md#automljobstatus) |  | Returns the status of the AutoML job V2. |
| `AutoMLJobSecondaryStatus` | [AutoMLJobSecondaryStatus](shapes-1.md#automljobsecondarystatus) |  | Returns the secondary status of the AutoML job V2. |
| `AutoMLJobArtifacts` | [AutoMLJobArtifacts](shapes-1.md#automljobartifacts) |  |  |
| `ResolvedAttributes` | [AutoMLResolvedAttributes](shapes-10.md#automlresolvedattributes) |  | Returns the resolved attributes used by the AutoML job V2. |
| `ModelDeployConfig` | [ModelDeployConfig](shapes-6.md#modeldeployconfig) |  | Indicates whether the model was deployed automatically to an endpoint and the name of that endpoint if deployed automatically. |
| `ModelDeployResult` | [ModelDeployResult](shapes-6.md#modeldeployresult) |  | Provides information about endpoint for the model deployment. |
| `DataSplitConfig` | [AutoMLDataSplitConfig](shapes-1.md#automldatasplitconfig) |  | Returns the configuration settings of how the data are split into train and validation datasets. |
| `SecurityConfig` | [AutoMLSecurityConfig](shapes-12.md#automlsecurityconfig) |  | Returns the security configuration for traffic encryption or Amazon VPC settings. |
| `AutoMLComputeConfig` | [AutoMLComputeConfig](shapes-3.md#automlcomputeconfig) |  | The compute configuration used for the AutoML job V2. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

### `DescribeCapacityReservation`

- Returns details about a SageMaker Capacity Reservation, such as its instance type, instance count, Availability Zone, and start and end times.
- HTTP: `POST /` with `X-Amz-Target: SageMaker.DescribeCapacityReservation`
- CLI: `aws sagemaker describe-capacity-reservation`
- boto3: `describe_capacity_reservation` (client `sagemaker`)
- IAM actions: `sagemaker:DescribeCapacityReservation`

Request (`DescribeCapacityReservationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SMCapacityReservationArn` | string | yes | length 1..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]+:[0-9]{12}:sm-capacity-reservation/smcr-[0-9a-z]{12}$` | The Amazon Resource Name (ARN) of the SageMaker Capacity Reservation. The ARN has the format `arn:aws:sagemaker:region:account-id:sm-capacity-reservation/smcr-id`. |

Response (`DescribeCapacityReservationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CapacityReservation` | [CapacityReservationDetail](shapes-2.md#capacityreservationdetail) |  | Details about the SageMaker Capacity Reservation. |

Errors: [`ResourceNotFound`](shapes-8.md#resourcenotfound)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `DeleteDeviceFleet`: `sagemaker:DeleteDeviceFleet` (linked to https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DeleteDeviceFleet.html) | `DeleteEdgeDeploymentPlan`: `sagemaker:DeleteEdgeDeploymentPlan` (linked to https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DeleteEdgeDeploymentPlan.html) | `DeleteEdgeDeploymentStage`: `sagemaker:DeleteEdgeDeploymentStage` (linked to https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DeleteEdgeDeploymentStage.html) | `DeregisterDevices`: `sagemaker:DeregisterDevices` (linked to https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DeregisterDevices.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/sagemaker/2017-07-24/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published (counts for the whole service): the Service Authorization Reference JSON maps 14 operation(s) of this service to IAM actions that the documentation does not map (shown as "not listed"); maps 1 operation(s) to a different set of actions (the documentation's set is shown). The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.
- Source: https://docs.aws.amazon.com/cli/latest/reference/sagemaker/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
