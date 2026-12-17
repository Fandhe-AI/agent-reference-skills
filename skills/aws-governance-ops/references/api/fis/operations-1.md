---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/fis/service/2020-12-01/fis-2020-12-01.json
---

# AWS Fault Injection Simulator operations (fis)

## Signature / Usage

Operations of `fis` (sdkId `fis`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateExperimentTemplate`, built from the `smithy.api#http` trait; no values or body.

```http
POST /experimentTemplates HTTP/1.1
```

## Options / Props

### `CreateExperimentTemplate`

- Creates an experiment template.<br>An experiment template includes the following components:<br>- Targets: A target can be a specific resource in your Amazon Web Services environment, or one or more resources that match criteria that you specify, for example, resources that have specific tags.<br>- Actions: The actions to carry out on the target. You can specify multiple actions, the duration of each action, and when to start each action during an experiment.<br>- Stop conditions: If a stop condition is triggered while an experiment is running, the experiment is automatically stopped. You can define a stop condition as a CloudWatch alarm.<br>For more information, see [experiment templates](https://docs.aws.amazon.com/fis/latest/userguide/experiment-templates.html) in the Fault Injection Service User Guide.
- HTTP: `POST /experimentTemplates` (success 200)
- CLI: `aws fis create-experiment-template`
- boto3: `create_experiment_template` (client `fis`)
- IAM actions: `fis:CreateExperimentTemplate`, `fis:TagResource`, `iam:PassRole`

Request (`CreateExperimentTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | yes | length 1..1024; pattern `^[\S]+$` | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `description` | string | body | yes | length 0..512; pattern `^[\s\S]+$` | A description for the experiment template. |
| `stopConditions` | list<[CreateExperimentTemplateStopConditionInput](shapes-1.md#createexperimenttemplatestopconditioninput)> | body | yes |  | The stop conditions. |
| `targets` | map<string, [CreateExperimentTemplateTargetInput](shapes-1.md#createexperimenttemplatetargetinput)> | body | no |  | The targets for the experiment. |
| `actions` | map<string, [CreateExperimentTemplateActionInput](shapes-1.md#createexperimenttemplateactioninput)> | body | yes |  | The actions for the experiment. |
| `roleArn` | string | body | yes | length 20..2048; pattern `^[\S]+$` | The Amazon Resource Name (ARN) of an IAM role that grants the FIS service permission to perform service actions on your behalf. |
| `tags` | map<string, string> | body | no | length 0..50 | The tags to apply to the experiment template. |
| `logConfiguration` | [CreateExperimentTemplateLogConfigurationInput](shapes-1.md#createexperimenttemplatelogconfigurationinput) | body | no |  | The configuration for experiment logging. |
| `experimentOptions` | [CreateExperimentTemplateExperimentOptionsInput](shapes-1.md#createexperimenttemplateexperimentoptionsinput) | body | no |  | The experiment options for the experiment template. |
| `experimentReportConfiguration` | [CreateExperimentTemplateReportConfigurationInput](shapes-1.md#createexperimenttemplatereportconfigurationinput) | body | no |  | The experiment report configuration for the experiment template. |

Response (`CreateExperimentTemplateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `experimentTemplate` | [ExperimentTemplate](shapes-1.md#experimenttemplate) | body |  | Information about the experiment template. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateTargetAccountConfiguration`

- Creates a target account configuration for the experiment template. A target account configuration is required when `accountTargeting` of `experimentOptions` is set to `multi-account`. For more information, see [experiment options](https://docs.aws.amazon.com/fis/latest/userguide/experiment-options.html) in the Fault Injection Service User Guide.
- HTTP: `POST /experimentTemplates/{experimentTemplateId}/targetAccountConfigurations/{accountId}` (success 200)
- CLI: `aws fis create-target-account-configuration`
- boto3: `create_target_account_configuration` (client `fis`)
- IAM actions: `fis:CreateTargetAccountConfiguration`

Request (`CreateTargetAccountConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 1..1024; pattern `^[\S]+$` | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `experimentTemplateId` | string | uri | yes | length 0..64; pattern `^[\S]+$` | The experiment template ID. |
| `accountId` | string | uri | yes | length 12..48; pattern `^[\S]+$` | The Amazon Web Services account ID of the target account. |
| `roleArn` | string | body | yes | length 20..2048; pattern `^[\S]+$` | The Amazon Resource Name (ARN) of an IAM role for the target account. |
| `description` | string | body | no | length 0..512; pattern `^[\s\S]*$` | The description of the target account. |

Response (`CreateTargetAccountConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `targetAccountConfiguration` | [TargetAccountConfiguration](shapes-1.md#targetaccountconfiguration) | body |  | Information about the target account configuration. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteExperimentTemplate`

- Deletes the specified experiment template.
- HTTP: `DELETE /experimentTemplates/{id}` (success 200)
- CLI: `aws fis delete-experiment-template`
- boto3: `delete_experiment_template` (client `fis`)
- IAM actions: `fis:DeleteExperimentTemplate`

Request (`DeleteExperimentTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes | length 0..64; pattern `^[\S]+$` | The ID of the experiment template. |

Response (`DeleteExperimentTemplateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `experimentTemplate` | [ExperimentTemplate](shapes-1.md#experimenttemplate) | body |  | Information about the experiment template. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteTargetAccountConfiguration`

- Deletes the specified target account configuration of the experiment template.
- HTTP: `DELETE /experimentTemplates/{experimentTemplateId}/targetAccountConfigurations/{accountId}` (success 200)
- CLI: `aws fis delete-target-account-configuration`
- boto3: `delete_target_account_configuration` (client `fis`)
- IAM actions: `fis:DeleteTargetAccountConfiguration`

Request (`DeleteTargetAccountConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `experimentTemplateId` | string | uri | yes | length 0..64; pattern `^[\S]+$` | The ID of the experiment template. |
| `accountId` | string | uri | yes | length 12..48; pattern `^[\S]+$` | The Amazon Web Services account ID of the target account. |

Response (`DeleteTargetAccountConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `targetAccountConfiguration` | [TargetAccountConfiguration](shapes-1.md#targetaccountconfiguration) | body |  | Information about the target account configuration. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetAction`

- Gets information about the specified FIS action.
- HTTP: `GET /actions/{id}` (success 200)
- CLI: `aws fis get-action`
- boto3: `get_action` (client `fis`)
- IAM actions: `fis:GetAction`

Request (`GetActionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes | length 0..128; pattern `^[\S]+$` | The ID of the action. |

Response (`GetActionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `action` | [Action](shapes-1.md#action) | body |  | Information about the action. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetExperiment`

- Gets information about the specified experiment.
- HTTP: `GET /experiments/{id}` (success 200)
- CLI: `aws fis get-experiment`
- boto3: `get_experiment` (client `fis`)
- IAM actions: `fis:GetExperiment`

Request (`GetExperimentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes | length 0..64; pattern `^[\S]+$` | The ID of the experiment. |

Response (`GetExperimentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `experiment` | [Experiment](shapes-1.md#experiment) | body |  | Information about the experiment. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetExperimentTargetAccountConfiguration`

- Gets information about the specified target account configuration of the experiment.
- HTTP: `GET /experiments/{experimentId}/targetAccountConfigurations/{accountId}` (success 200)
- CLI: `aws fis get-experiment-target-account-configuration`
- boto3: `get_experiment_target_account_configuration` (client `fis`)
- IAM actions: `fis:GetExperimentTargetAccountConfiguration`

Request (`GetExperimentTargetAccountConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `experimentId` | string | uri | yes | length 0..64; pattern `^[\S]+$` | The ID of the experiment. |
| `accountId` | string | uri | yes | length 12..48; pattern `^[\S]+$` | The Amazon Web Services account ID of the target account. |

Response (`GetExperimentTargetAccountConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `targetAccountConfiguration` | [ExperimentTargetAccountConfiguration](shapes-1.md#experimenttargetaccountconfiguration) | body |  | Information about the target account configuration. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetExperimentTemplate`

- Gets information about the specified experiment template.
- HTTP: `GET /experimentTemplates/{id}` (success 200)
- CLI: `aws fis get-experiment-template`
- boto3: `get_experiment_template` (client `fis`)
- IAM actions: `fis:GetExperimentTemplate`

Request (`GetExperimentTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes | length 0..64; pattern `^[\S]+$` | The ID of the experiment template. |

Response (`GetExperimentTemplateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `experimentTemplate` | [ExperimentTemplate](shapes-1.md#experimenttemplate) | body |  | Information about the experiment template. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetSafetyLever`

- Gets information about the specified safety lever.
- HTTP: `GET /safetyLevers/{id}` (success 200)
- CLI: `aws fis get-safety-lever`
- boto3: `get_safety_lever` (client `fis`)
- IAM actions: `fis:GetSafetyLever`

Request (`GetSafetyLeverRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes | length 0..64; pattern `^[\S]+$` | The ID of the safety lever. |

Response (`GetSafetyLeverResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `safetyLever` | [SafetyLever](shapes-1.md#safetylever) | body |  | Information about the safety lever. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetTargetAccountConfiguration`

- Gets information about the specified target account configuration of the experiment template.
- HTTP: `GET /experimentTemplates/{experimentTemplateId}/targetAccountConfigurations/{accountId}` (success 200)
- CLI: `aws fis get-target-account-configuration`
- boto3: `get_target_account_configuration` (client `fis`)
- IAM actions: `fis:GetTargetAccountConfiguration`

Request (`GetTargetAccountConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `experimentTemplateId` | string | uri | yes | length 0..64; pattern `^[\S]+$` | The ID of the experiment template. |
| `accountId` | string | uri | yes | length 12..48; pattern `^[\S]+$` | The Amazon Web Services account ID of the target account. |

Response (`GetTargetAccountConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `targetAccountConfiguration` | [TargetAccountConfiguration](shapes-1.md#targetaccountconfiguration) | body |  | Information about the target account configuration. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetTargetResourceType`

- Gets information about the specified resource type.
- HTTP: `GET /targetResourceTypes/{resourceType}` (success 200)
- CLI: `aws fis get-target-resource-type`
- boto3: `get_target_resource_type` (client `fis`)
- IAM actions: `fis:GetTargetResourceType`

Request (`GetTargetResourceTypeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceType` | string | uri | yes | length 0..128; pattern `^[\S]+$` | The resource type. |

Response (`GetTargetResourceTypeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `targetResourceType` | [TargetResourceType](shapes-1.md#targetresourcetype) | body |  | Information about the resource type. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListActions`

- Lists the available FIS actions.
- HTTP: `GET /actions` (success 200)
- CLI: `aws fis list-actions`
- boto3: `list_actions` (client `fis`)
- IAM actions: `fis:ListActions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `actions`, pageSize `maxResults`

Request (`ListActionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `nextToken` | string | query `nextToken` | no | length 1..1024; pattern `^[\S]+$` | The token for the next page of results. |

Response (`ListActionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `actions` | list<[ActionSummary](shapes-1.md#actionsummary)> | body |  | The actions. |
| `nextToken` | string | body | length 1..1024; pattern `^[\S]+$` | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`ValidationException`](shapes-1.md#validationexception)

### `ListExperimentResolvedTargets`

- Lists the resolved targets information of the specified experiment.
- HTTP: `GET /experiments/{experimentId}/resolvedTargets` (success 200)
- CLI: `aws fis list-experiment-resolved-targets`
- boto3: `list_experiment_resolved_targets` (client `fis`)
- IAM actions: `fis:ListExperimentResolvedTargets`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `resolvedTargets`, pageSize `maxResults`

Request (`ListExperimentResolvedTargetsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `experimentId` | string | uri | yes | length 0..64; pattern `^[\S]+$` | The ID of the experiment. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned nextToken value. |
| `nextToken` | string | query `nextToken` | no | length 1..1024; pattern `^[\S]+$` | The token for the next page of results. |
| `targetName` | string | query `targetName` | no | length 0..64; pattern `^[\S]+$` | The name of the target. |

Response (`ListExperimentResolvedTargetsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resolvedTargets` | list<[ResolvedTarget](shapes-1.md#resolvedtarget)> | body |  | The resolved targets. |
| `nextToken` | string | body | length 1..1024; pattern `^[\S]+$` | The token to use to retrieve the next page of results. This value is null when there are no more results to return. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListExperimentTargetAccountConfigurations`

- Lists the target account configurations of the specified experiment.
- HTTP: `GET /experiments/{experimentId}/targetAccountConfigurations` (success 200)
- CLI: `aws fis list-experiment-target-account-configurations`
- boto3: `list_experiment_target_account_configurations` (client `fis`)
- IAM actions: `fis:ListExperimentTargetAccountConfigurations`

Request (`ListExperimentTargetAccountConfigurationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `experimentId` | string | uri | yes | length 0..64; pattern `^[\S]+$` | The ID of the experiment. |
| `nextToken` | string | query `nextToken` | no | length 1..1024; pattern `^[\S]+$` | The token for the next page of results. |

Response (`ListExperimentTargetAccountConfigurationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `targetAccountConfigurations` | list<[ExperimentTargetAccountConfigurationSummary](shapes-1.md#experimenttargetaccountconfigurationsummary)> | body |  | The target account configurations. |
| `nextToken` | string | body | length 1..1024; pattern `^[\S]+$` | The token to use to retrieve the next page of results. This value is null when there are no more results to return. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListExperimentTemplates`

- Lists your experiment templates.
- HTTP: `GET /experimentTemplates` (success 200)
- CLI: `aws fis list-experiment-templates`
- boto3: `list_experiment_templates` (client `fis`)
- IAM actions: `fis:ListExperimentTemplates`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `experimentTemplates`, pageSize `maxResults`

Request (`ListExperimentTemplatesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `nextToken` | string | query `nextToken` | no | length 1..1024; pattern `^[\S]+$` | The token for the next page of results. |

Response (`ListExperimentTemplatesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `experimentTemplates` | list<[ExperimentTemplateSummary](shapes-1.md#experimenttemplatesummary)> | body |  | The experiment templates. |
| `nextToken` | string | body | length 1..1024; pattern `^[\S]+$` | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`ValidationException`](shapes-1.md#validationexception)

### `ListExperiments`

- Lists your experiments.
- HTTP: `GET /experiments` (success 200)
- CLI: `aws fis list-experiments`
- boto3: `list_experiments` (client `fis`)
- IAM actions: `fis:ListExperiments`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `experiments`, pageSize `maxResults`

Request (`ListExperimentsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `nextToken` | string | query `nextToken` | no | length 1..1024; pattern `^[\S]+$` | The token for the next page of results. |
| `experimentTemplateId` | string | query `experimentTemplateId` | no | length 0..64; pattern `^[\S]+$` | The ID of the experiment template. |

Response (`ListExperimentsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `experiments` | list<[ExperimentSummary](shapes-1.md#experimentsummary)> | body |  | The experiments. |
| `nextToken` | string | body | length 1..1024; pattern `^[\S]+$` | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists the tags for the specified resource.
- HTTP: `GET /tags/{resourceArn}` (success 200)
- CLI: `aws fis list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `fis`)
- IAM actions: `fis:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..2048; pattern `^[\S]+$` | The Amazon Resource Name (ARN) of the resource. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length 0..50 | The tags for the resource. |

### `ListTargetAccountConfigurations`

- Lists the target account configurations of the specified experiment template.
- HTTP: `GET /experimentTemplates/{experimentTemplateId}/targetAccountConfigurations` (success 200)
- CLI: `aws fis list-target-account-configurations`
- boto3: `list_target_account_configurations` (client `fis`)
- IAM actions: `fis:ListTargetAccountConfigurations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `targetAccountConfigurations`, pageSize `maxResults`

Request (`ListTargetAccountConfigurationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `experimentTemplateId` | string | uri | yes | length 0..64; pattern `^[\S]+$` | The ID of the experiment template. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned nextToken value. |
| `nextToken` | string | query `nextToken` | no | length 1..1024; pattern `^[\S]+$` | The token for the next page of results. |

Response (`ListTargetAccountConfigurationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `targetAccountConfigurations` | list<[TargetAccountConfigurationSummary](shapes-1.md#targetaccountconfigurationsummary)> | body |  | The target account configurations. |
| `nextToken` | string | body | length 1..1024; pattern `^[\S]+$` | The token to use to retrieve the next page of results. This value is null when there are no more results to return. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTargetResourceTypes`

- Lists the target resource types.
- HTTP: `GET /targetResourceTypes` (success 200)
- CLI: `aws fis list-target-resource-types`
- boto3: `list_target_resource_types` (client `fis`)
- IAM actions: `fis:ListTargetResourceTypes`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `targetResourceTypes`, pageSize `maxResults`

Request (`ListTargetResourceTypesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned `nextToken` value. |
| `nextToken` | string | query `nextToken` | no | length 1..1024; pattern `^[\S]+$` | The token for the next page of results. |

Response (`ListTargetResourceTypesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `targetResourceTypes` | list<[TargetResourceTypeSummary](shapes-1.md#targetresourcetypesummary)> | body |  | The target resource types. |
| `nextToken` | string | body | length 1..1024; pattern `^[\S]+$` | The token to use to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`ValidationException`](shapes-1.md#validationexception)

### `StartExperiment`

- Starts running an experiment from the specified experiment template.
- HTTP: `POST /experiments` (success 200)
- CLI: `aws fis start-experiment`
- boto3: `start_experiment` (client `fis`)
- IAM actions: `fis:StartExperiment`, `fis:TagResource`

Request (`StartExperimentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | yes | length 1..1024; pattern `^[\S]+$` | Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `experimentTemplateId` | string | body | yes | length 0..64; pattern `^[\S]+$` | The ID of the experiment template. |
| `experimentOptions` | [StartExperimentExperimentOptionsInput](shapes-1.md#startexperimentexperimentoptionsinput) | body | no |  | The experiment options for running the experiment. |
| `tags` | map<string, string> | body | no | length 0..50 | The tags to apply to the experiment. |

Response (`StartExperimentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `experiment` | [Experiment](shapes-1.md#experiment) | body |  | Information about the experiment. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `StopExperiment`

- Stops the specified experiment.
- HTTP: `DELETE /experiments/{id}` (success 200)
- CLI: `aws fis stop-experiment`
- boto3: `stop_experiment` (client `fis`)
- IAM actions: `fis:StopExperiment`

Request (`StopExperimentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes | length 0..64; pattern `^[\S]+$` | The ID of the experiment. |

Response (`StopExperimentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `experiment` | [Experiment](shapes-1.md#experiment) | body |  | Information about the experiment. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Applies the specified tags to the specified resource.
- HTTP: `POST /tags/{resourceArn}` (success 200)
- CLI: `aws fis tag-resource`
- boto3: `tag_resource` (client `fis`)
- IAM actions: `fis:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..2048; pattern `^[\S]+$` | The Amazon Resource Name (ARN) of the resource. |
| `tags` | map<string, string> | body | yes | length 0..50 | The tags for the resource. |

Response (`TagResourceResponse`):

(no members)

### `UntagResource`

- Removes the specified tags from the specified resource.
- HTTP: `DELETE /tags/{resourceArn}` (success 200)
- CLI: `aws fis untag-resource`
- boto3: `untag_resource` (client `fis`)
- IAM actions: `fis:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 20..2048; pattern `^[\S]+$` | The Amazon Resource Name (ARN) of the resource. |
| `tagKeys` | list<string> | query `tagKeys` | no |  | The tag keys to remove. |

Response (`UntagResourceResponse`):

(no members)

### `UpdateExperimentTemplate`

- Updates the specified experiment template.
- HTTP: `PATCH /experimentTemplates/{id}` (success 200)
- CLI: `aws fis update-experiment-template`
- boto3: `update_experiment_template` (client `fis`)
- IAM actions: `fis:UpdateExperimentTemplate`, `iam:PassRole`

Request (`UpdateExperimentTemplateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes | length 0..64; pattern `^[\S]+$` | The ID of the experiment template. |
| `description` | string | body | no | length 0..512; pattern `^[\s\S]+$` | A description for the template. |
| `stopConditions` | list<[UpdateExperimentTemplateStopConditionInput](shapes-1.md#updateexperimenttemplatestopconditioninput)> | body | no |  | The stop conditions for the experiment. |
| `targets` | map<string, [UpdateExperimentTemplateTargetInput](shapes-1.md#updateexperimenttemplatetargetinput)> | body | no |  | The targets for the experiment. |
| `actions` | map<string, [UpdateExperimentTemplateActionInputItem](shapes-1.md#updateexperimenttemplateactioninputitem)> | body | no |  | The actions for the experiment. |
| `roleArn` | string | body | no | length 20..2048; pattern `^[\S]+$` | The Amazon Resource Name (ARN) of an IAM role that grants the FIS service permission to perform service actions on your behalf. |
| `logConfiguration` | [UpdateExperimentTemplateLogConfigurationInput](shapes-1.md#updateexperimenttemplatelogconfigurationinput) | body | no |  | The configuration for experiment logging. |
| `experimentOptions` | [UpdateExperimentTemplateExperimentOptionsInput](shapes-1.md#updateexperimenttemplateexperimentoptionsinput) | body | no |  | The experiment options for the experiment template. |
| `experimentReportConfiguration` | [UpdateExperimentTemplateReportConfigurationInput](shapes-1.md#updateexperimenttemplatereportconfigurationinput) | body | no |  | The experiment report configuration for the experiment template. |

Response (`UpdateExperimentTemplateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `experimentTemplate` | [ExperimentTemplate](shapes-1.md#experimenttemplate) | body |  | Information about the experiment template. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateSafetyLeverState`

- Updates the specified safety lever state.
- HTTP: `PATCH /safetyLevers/{id}/state` (success 200)
- CLI: `aws fis update-safety-lever-state`
- boto3: `update_safety_lever_state` (client `fis`)
- IAM actions: `fis:UpdateSafetyLeverState`

Request (`UpdateSafetyLeverStateRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `id` | string | uri | yes | length 0..64; pattern `^[\S]+$` | The ID of the safety lever. |
| `state` | [UpdateSafetyLeverStateInput](shapes-1.md#updatesafetyleverstateinput) | body | yes |  | The state of the safety lever. |

Response (`UpdateSafetyLeverStateResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `safetyLever` | [SafetyLever](shapes-1.md#safetylever) | body |  | Information about the safety lever. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateTargetAccountConfiguration`

- Updates the target account configuration for the specified experiment template.
- HTTP: `PATCH /experimentTemplates/{experimentTemplateId}/targetAccountConfigurations/{accountId}` (success 200)
- CLI: `aws fis update-target-account-configuration`
- boto3: `update_target_account_configuration` (client `fis`)
- IAM actions: `fis:UpdateTargetAccountConfiguration`

Request (`UpdateTargetAccountConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `experimentTemplateId` | string | uri | yes | length 0..64; pattern `^[\S]+$` | The ID of the experiment template. |
| `accountId` | string | uri | yes | length 12..48; pattern `^[\S]+$` | The Amazon Web Services account ID of the target account. |
| `roleArn` | string | body | no | length 20..2048; pattern `^[\S]+$` | The Amazon Resource Name (ARN) of an IAM role for the target account. |
| `description` | string | body | no | length 0..512; pattern `^[\s\S]*$` | The description of the target account. |

Response (`UpdateTargetAccountConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `targetAccountConfiguration` | [TargetAccountConfiguration](shapes-1.md#targetaccountconfiguration) | body |  | Information about the target account configuration. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/fis/service/2020-12-01/fis-2020-12-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_fis.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/fis/2020-12-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/fis/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
