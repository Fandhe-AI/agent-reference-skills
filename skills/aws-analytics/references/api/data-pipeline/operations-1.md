---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/data-pipeline/service/2012-10-29/data-pipeline-2012-10-29.json
---

# AWS Data Pipeline operations (data-pipeline)

## Signature / Usage

Operations of `data-pipeline` (sdkId `Data Pipeline`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `ActivatePipeline`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: DataPipeline.ActivatePipeline
```

## Options / Props

### `ActivatePipeline`

- Validates the specified pipeline and starts processing pipeline tasks. If the pipeline does not pass validation, activation fails.<br>If you need to pause the pipeline to investigate an issue with a component, such as a data source or script, call DeactivatePipeline.<br>To activate a finished pipeline, modify the end date for the pipeline and then activate it.<br>\<examples> \<request> POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.ActivatePipeline Content-Length: 39 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {"pipelineId": "df-06372391ZG65EXAMPLE"} \</request> \<response> HTTP/1.1 200 x-amzn-RequestId: ee19d5bf-074e-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length: 2 Date: Mon, 12 Nov 2012 17:50:53 GMT {} \</response> \</examples>
- HTTP: `POST /` with `X-Amz-Target: DataPipeline.ActivatePipeline`
- CLI: `aws datapipeline activate-pipeline`
- boto3: `activate_pipeline` (client `datapipeline`)
- IAM actions: `datapipeline:ActivatePipeline`, `iam:PassRole`

Request (`ActivatePipelineInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineId` | string | yes | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the pipeline. |
| `parameterValues` | list<[ParameterValue](shapes-1.md#parametervalue)> | no |  | A list of parameter values to pass to the pipeline at activation. |
| `startTimestamp` | timestamp | no |  | The date and time to resume the pipeline. By default, the pipeline resumes from the last completed execution. |

Response (`ActivatePipelineOutput`):

(no members)

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`PipelineDeletedException`](shapes-1.md#pipelinedeletedexception), [`PipelineNotFoundException`](shapes-1.md#pipelinenotfoundexception)

### `AddTags`

- Adds or modifies tags for the specified pipeline.
- HTTP: `POST /` with `X-Amz-Target: DataPipeline.AddTags`
- CLI: `aws datapipeline add-tags`
- boto3: `add_tags` (client `datapipeline`)
- IAM actions: `datapipeline:AddTags`

Request (`AddTagsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineId` | string | yes | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the pipeline. |
| `tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..10 | The tags to add, as key/value pairs. |

Response (`AddTagsOutput`):

(no members)

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`PipelineDeletedException`](shapes-1.md#pipelinedeletedexception), [`PipelineNotFoundException`](shapes-1.md#pipelinenotfoundexception)

### `CreatePipeline`

- Creates a new, empty pipeline. Use PutPipelineDefinition to populate the pipeline.<br>\<examples> \<request> POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.CreatePipeline Content-Length: 91 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {"name": "myPipeline", "uniqueId": "123456789", "description": "This is my first pipeline"} \</request> \<response> HTTP/1.1 200 x-amzn-RequestId: b16911ce-0774-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length: 40 Date: Mon, 12 Nov 2012 17:50:53 GMT {"pipelineId": "df-06372391ZG65EXAMPLE"} \</response> \</examples>
- HTTP: `POST /` with `X-Amz-Target: DataPipeline.CreatePipeline`
- CLI: `aws datapipeline create-pipeline`
- boto3: `create_pipeline` (client `datapipeline`)
- IAM actions: `datapipeline:AddTags`, `datapipeline:CreatePipeline`

Request (`CreatePipelineInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The name for the pipeline. You can use the same name for multiple pipelines associated with your AWS account, because AWS Data Pipeline assigns each pipeline a unique pipeline identifier. |
| `uniqueId` | string | yes | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | A unique identifier. This identifier is not the same as the pipeline identifier assigned by AWS Data Pipeline. You are responsible for defining the format and ensuring the uniqueness of this identifier. You use this parameter to ensure idempotency during repeated calls to `CreatePipeline`. For example, if the first call to `CreatePipeline` does not succeed, you can pass in the same unique identifier and pipeline name combination on a subsequent call to `CreatePipeline`. `CreatePipeline` ensures that if a pipeline already exists with the same name and unique identifier, a new pipeline is not created. Instead, you'll receive the pipeline identifier from the previous attempt. The uniqueness of the name and unique identifier combination is scoped to the AWS account or IAM user credentials. |
| `description` | string | no | length 0..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The description for the pipeline. |
| `tags` | list<[Tag](shapes-1.md#tag)> | no | length 0..10 | A list of tags to associate with the pipeline at creation. Tags let you control access to pipelines. For more information, see [Controlling User Access to Pipelines](http://docs.aws.amazon.com/datapipeline/latest/DeveloperGuide/dp-control-access.html) in the AWS Data Pipeline Developer Guide. |

Response (`CreatePipelineOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `pipelineId` | string | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID that AWS Data Pipeline assigns the newly created pipeline. For example, `df-06372391ZG65EXAMPLE`. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DeactivatePipeline`

- Deactivates the specified running pipeline. The pipeline is set to the `DEACTIVATING` state until the deactivation process completes.<br>To resume a deactivated pipeline, use ActivatePipeline. By default, the pipeline resumes from the last completed execution. Optionally, you can specify the date and time to resume the pipeline.
- HTTP: `POST /` with `X-Amz-Target: DataPipeline.DeactivatePipeline`
- CLI: `aws datapipeline deactivate-pipeline`
- boto3: `deactivate_pipeline` (client `datapipeline`)
- IAM actions: `datapipeline:DeactivatePipeline`

Request (`DeactivatePipelineInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineId` | string | yes | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the pipeline. |
| `cancelActive` | boolean | no |  | Indicates whether to cancel any running objects. The default is true, which sets the state of any running objects to `CANCELED`. If this value is false, the pipeline is deactivated after all running objects finish. |

Response (`DeactivatePipelineOutput`):

(no members)

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`PipelineDeletedException`](shapes-1.md#pipelinedeletedexception), [`PipelineNotFoundException`](shapes-1.md#pipelinenotfoundexception)

### `DeletePipeline`

- Deletes a pipeline, its pipeline definition, and its run history. AWS Data Pipeline attempts to cancel instances associated with the pipeline that are currently being processed by task runners.<br>Deleting a pipeline cannot be undone. You cannot query or restore a deleted pipeline. To temporarily pause a pipeline instead of deleting it, call SetStatus with the status set to `PAUSE` on individual components. Components that are paused by SetStatus can be resumed.<br>\<examples> \<request> POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.DeletePipeline Content-Length: 50 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {"pipelineId": "df-06372391ZG65EXAMPLE"} \</request> \<response> x-amzn-RequestId: b7a88c81-0754-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length: 0 Date: Mon, 12 Nov 2012 17:50:53 GMT Unexpected response: 200, OK, undefined \</response> \</examples>
- HTTP: `POST /` with `X-Amz-Target: DataPipeline.DeletePipeline`
- CLI: `aws datapipeline delete-pipeline`
- boto3: `delete_pipeline` (client `datapipeline`)
- IAM actions: `datapipeline:DeletePipeline`

Request (`DeletePipelineInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineId` | string | yes | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the pipeline. |

Response: none

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`PipelineNotFoundException`](shapes-1.md#pipelinenotfoundexception)

### `DescribeObjects`

- Gets the object definitions for a set of objects associated with the pipeline. Object definitions are composed of a set of fields that define the properties of the object.<br>\<examples> \<request> POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.DescribeObjects Content-Length: 98 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {"pipelineId": "df-06372391ZG65EXAMPLE", "objectIds": ["Schedule"], "evaluateExpressions": true} \</request> \<response> x-amzn-RequestId: 4c18ea5d-0777-11e2-8a14-21bb8a1f50ef Content-Type: application/x-amz-json-1.1 Content-Length: 1488 Date: Mon, 12 Nov 2012 17:50:53 GMT {"hasMoreResults": false, "pipelineObjects": [ {"fields": [ {"key": "startDateTime", "stringValue": "2012-12-12T00:00:00"}, {"key": "parent", "refValue": "Default"}, {"key": "@sphere", "stringValue": "COMPONENT"}, {"key": "type", "stringValue": "Schedule"}, {"key": "period", "stringValue": "1 hour"}, {"key": "endDateTime", "stringValue": "2012-12-21T18:00:00"}, {"key": "@version", "stringValue": "1"}, {"key": "@status", "stringValue": "PENDING"}, {"key": "@pipelineId", "stringValue": "df-06372391ZG65EXAMPLE"} ], "id": "Schedule", "name": "Schedule"} ] } \</response> \</examples>
- HTTP: `POST /` with `X-Amz-Target: DataPipeline.DescribeObjects`
- CLI: `aws datapipeline describe-objects`
- boto3: `describe_objects` (client `datapipeline`)
- IAM actions: `datapipeline:DescribeObjects`
- Paginated: inputToken `marker`, outputToken `marker`, items `pipelineObjects`

Request (`DescribeObjectsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineId` | string | yes | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the pipeline that contains the object definitions. |
| `objectIds` | list<string> | yes |  | The IDs of the pipeline objects that contain the definitions to be described. You can pass as many as 25 identifiers in a single call to `DescribeObjects`. |
| `evaluateExpressions` | boolean | no | model default `false` | Indicates whether any expressions in the object should be evaluated when the object descriptions are returned. |
| `marker` | string | no | length 0..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The starting point for the results to be returned. For the first call, this value should be empty. As long as there are more results, continue to call `DescribeObjects` with the marker value from the previous call to retrieve the next set of results. |

Response (`DescribeObjectsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `pipelineObjects` | list<[PipelineObject](shapes-1.md#pipelineobject)> |  | An array of object definitions. |
| `marker` | string | length 0..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The starting point for the next page of results. To view the next page of results, call `DescribeObjects` again with this marker value. If the value is null, there are no more results. |
| `hasMoreResults` | boolean | model default `false` | Indicates whether there are more results to return. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`PipelineDeletedException`](shapes-1.md#pipelinedeletedexception), [`PipelineNotFoundException`](shapes-1.md#pipelinenotfoundexception)

### `DescribePipelines`

- Retrieves metadata about one or more pipelines. The information retrieved includes the name of the pipeline, the pipeline identifier, its current state, and the user account that owns the pipeline. Using account credentials, you can retrieve metadata about pipelines that you or your IAM users have created. If you are using an IAM user account, you can retrieve metadata about only those pipelines for which you have read permissions.<br>To retrieve the full pipeline definition instead of metadata about the pipeline, call GetPipelineDefinition.<br>\<examples> \<request> POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.DescribePipelines Content-Length: 70 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {"pipelineIds": ["df-08785951KAKJEXAMPLE"] } \</request> \<response> x-amzn-RequestId: 02870eb7-0736-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length: 767 Date: Mon, 12 Nov 2012 17:50:53 GMT {"pipelineDescriptionList": [ {"description": "This is my first pipeline", "fields": [ {"key": "@pipelineState", "stringValue": "SCHEDULED"}, {"key": "description", "stringValue": "This is my first pipeline"}, {"key": "name", "stringValue": "myPipeline"}, {"key": "@creationTime", "stringValue": "2012-12-13T01:24:06"}, {"key": "@id", "stringValue": "df-0937003356ZJEXAMPLE"}, {"key": "@sphere", "stringValue": "PIPELINE"}, {"key": "@version", "stringValue": "1"}, {"key": "@userId", "stringValue": "924374875933"}, {"key": "@accountId", "stringValue": "924374875933"}, {"key": "uniqueId", "stringValue": "1234567890"} ], "name": "myPipeline", "pipelineId": "df-0937003356ZJEXAMPLE"} ] } \</response> \</examples>
- HTTP: `POST /` with `X-Amz-Target: DataPipeline.DescribePipelines`
- CLI: `aws datapipeline describe-pipelines`
- boto3: `describe_pipelines` (client `datapipeline`)
- IAM actions: `datapipeline:DescribePipelines`

Request (`DescribePipelinesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineIds` | list<string> | yes |  | The IDs of the pipelines to describe. You can pass as many as 25 identifiers in a single call. To obtain pipeline IDs, call ListPipelines. |

Response (`DescribePipelinesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `pipelineDescriptionList` | list<[PipelineDescription](shapes-1.md#pipelinedescription)> |  | An array of descriptions for the specified pipelines. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`PipelineDeletedException`](shapes-1.md#pipelinedeletedexception), [`PipelineNotFoundException`](shapes-1.md#pipelinenotfoundexception)

### `EvaluateExpression`

- Task runners call `EvaluateExpression` to evaluate a string in the context of the specified object. For example, a task runner can evaluate SQL queries stored in Amazon S3.<br>\<examples> \<request> POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.DescribePipelines Content-Length: 164 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {"pipelineId": "df-08785951KAKJEXAMPLE", "objectId": "Schedule", "expression": "Transform started at #{startDateTime} and finished at #{endDateTime}"} \</request> \<response> x-amzn-RequestId: 02870eb7-0736-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length: 103 Date: Mon, 12 Nov 2012 17:50:53 GMT {"evaluatedExpression": "Transform started at 2012-12-12T00:00:00 and finished at 2012-12-21T18:00:00"} \</response> \</examples>
- HTTP: `POST /` with `X-Amz-Target: DataPipeline.EvaluateExpression`
- CLI: `aws datapipeline evaluate-expression`
- boto3: `evaluate_expression` (client `datapipeline`)
- IAM actions: `datapipeline:EvaluateExpression`

Request (`EvaluateExpressionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineId` | string | yes | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the pipeline. |
| `objectId` | string | yes | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the object. |
| `expression` | string | yes | length 0..20971520; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The expression to evaluate. |

Response (`EvaluateExpressionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `evaluatedExpression` | string | length 0..20971520; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The evaluated expression. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`PipelineDeletedException`](shapes-1.md#pipelinedeletedexception), [`PipelineNotFoundException`](shapes-1.md#pipelinenotfoundexception), [`TaskNotFoundException`](shapes-1.md#tasknotfoundexception)

### `GetPipelineDefinition`

- Gets the definition of the specified pipeline. You can call `GetPipelineDefinition` to retrieve the pipeline definition that you provided using PutPipelineDefinition.<br>\<examples> \<request> POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.GetPipelineDefinition Content-Length: 40 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {"pipelineId": "df-06372391ZG65EXAMPLE"} \</request> \<response> x-amzn-RequestId: e28309e5-0776-11e2-8a14-21bb8a1f50ef Content-Type: application/x-amz-json-1.1 Content-Length: 890 Date: Mon, 12 Nov 2012 17:50:53 GMT {"pipelineObjects": [ {"fields": [ {"key": "workerGroup", "stringValue": "workerGroup"} ], "id": "Default", "name": "Default"}, {"fields": [ {"key": "startDateTime", "stringValue": "2012-09-25T17:00:00"}, {"key": "type", "stringValue": "Schedule"}, {"key": "period", "stringValue": "1 hour"}, {"key": "endDateTime", "stringValue": "2012-09-25T18:00:00"} ], "id": "Schedule", "name": "Schedule"}, {"fields": [ {"key": "schedule", "refValue": "Schedule"}, {"key": "command", "stringValue": "echo hello"}, {"key": "parent", "refValue": "Default"}, {"key": "type", "stringValue": "ShellCommandActivity"} ], "id": "SayHello", "name": "SayHello"} ] } \</response> \</examples>
- HTTP: `POST /` with `X-Amz-Target: DataPipeline.GetPipelineDefinition`
- CLI: `aws datapipeline get-pipeline-definition`
- boto3: `get_pipeline_definition` (client `datapipeline`)
- IAM actions: `datapipeline:GetPipelineDefinition`

Request (`GetPipelineDefinitionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineId` | string | yes | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the pipeline. |
| `version` | string | no | length 0..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The version of the pipeline definition to retrieve. Set this parameter to `latest` (default) to use the last definition saved to the pipeline or `active` to use the last definition that was activated. |

Response (`GetPipelineDefinitionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `pipelineObjects` | list<[PipelineObject](shapes-1.md#pipelineobject)> |  | The objects defined in the pipeline. |
| `parameterObjects` | list<[ParameterObject](shapes-1.md#parameterobject)> |  | The parameter objects used in the pipeline definition. |
| `parameterValues` | list<[ParameterValue](shapes-1.md#parametervalue)> |  | The parameter values used in the pipeline definition. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`PipelineDeletedException`](shapes-1.md#pipelinedeletedexception), [`PipelineNotFoundException`](shapes-1.md#pipelinenotfoundexception)

### `ListPipelines`

- Lists the pipeline identifiers for all active pipelines that you have permission to access.<br>\<examples> \<request> POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.ListPipelines Content-Length: 14 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {}\</request> \<response> Status: x-amzn-RequestId: b3104dc5-0734-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length: 39 Date: Mon, 12 Nov 2012 17:50:53 GMT {"PipelineIdList": [ {"id": "df-08785951KAKJEXAMPLE", "name": "MyPipeline"}, {"id": "df-08662578ISYEXAMPLE", "name": "MySecondPipeline"} ] }\</response> \</examples>
- HTTP: `POST /` with `X-Amz-Target: DataPipeline.ListPipelines`
- CLI: `aws datapipeline list-pipelines`
- boto3: `list_pipelines` (client `datapipeline`)
- IAM actions: `datapipeline:ListPipelines`
- Paginated: inputToken `marker`, outputToken `marker`, items `pipelineIdList`

Request (`ListPipelinesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `marker` | string | no | length 0..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The starting point for the results to be returned. For the first call, this value should be empty. As long as there are more results, continue to call `ListPipelines` with the marker value from the previous call to retrieve the next set of results. |

Response (`ListPipelinesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `pipelineIdList` | list<[PipelineIdName](shapes-1.md#pipelineidname)> |  | The pipeline identifiers. If you require additional information about the pipelines, you can use these identifiers to call DescribePipelines and GetPipelineDefinition. |
| `marker` | string | length 0..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The starting point for the next page of results. To view the next page of results, call `ListPipelinesOutput` again with this marker value. If the value is null, there are no more results. |
| `hasMoreResults` | boolean | model default `false` | Indicates whether there are more results that can be obtained by a subsequent call. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `PollForTask`

- Task runners call `PollForTask` to receive a task to perform from AWS Data Pipeline. The task runner specifies which tasks it can perform by setting a value for the `workerGroup` parameter. The task returned can come from any of the pipelines that match the `workerGroup` value passed in by the task runner and that was launched using the IAM user credentials specified by the task runner.<br>If tasks are ready in the work queue, `PollForTask` returns a response immediately. If no tasks are available in the queue, `PollForTask` uses long-polling and holds on to a poll connection for up to a 90 seconds, during which time the first newly scheduled task is handed to the task runner. To accomodate this, set the socket timeout in your task runner to 90 seconds. The task runner should not call `PollForTask` again on the same `workerGroup` until it receives a response, and this can take up to 90 seconds.<br>\<examples> \<request> POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.PollForTask Content-Length: 59 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {"workerGroup": "MyworkerGroup", "hostname": "example.com"} \</request> \<response> x-amzn-RequestId: 41c713d2-0775-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length: 39 Date: Mon, 12 Nov 2012 17:50:53 GMT {"taskObject": {"attemptId": "@SayHello_2012-12-12T00:00:00_Attempt=1", "objects": {"@SayHello_2012-12-12T00:00:00_Attempt=1": {"fields": [ {"key": "@componentParent", "refValue": "SayHello"}, {"key": "@scheduledStartTime", "stringValue": "2012-12-12T00:00:00"}, {"key": "parent", "refValue": "SayHello"}, {"key": "@sphere", "stringValue": "ATTEMPT"}, {"key": "workerGroup", "stringValue": "workerGroup"}, {"key": "@instanceParent", "refValue": "@SayHello_2012-12-12T00:00:00"}, {"key": "type", "stringValue": "ShellCommandActivity"}, {"key": "@status", "stringValue": "WAITING_FOR_RUNNER"}, {"key": "@version", "stringValue": "1"}, {"key": "schedule", "refValue": "Schedule"}, {"key": "@actualStartTime", "stringValue": "2012-12-13T01:40:50"}, {"key": "command", "stringValue": "echo hello"}, {"key": "@scheduledEndTime", "stringValue": "2012-12-12T01:00:00"}, {"key": "@activeInstances", "refValue": "@SayHello_2012-12-12T00:00:00"}, {"key": "@pipelineId", "stringValue": "df-0937003356ZJEXAMPLE"} ], "id": "@SayHello_2012-12-12T00:00:00_Attempt=1", "name": "@SayHello_2012-12-12T00:00:00_Attempt=1"} }, "pipelineId": "df-0937003356ZJEXAMPLE", "taskId": "2xaM4wRs5zOsIH+g9U3oVHfAgAlbSqU6XduncB0HhZ3xMnmvfePZPn4dIbYXHyWyRK+cU15MqDHwdrvftx/4wv+sNS4w34vJfv7QA9aOoOazW28l1GYSb2ZRR0N0paiQp+d1MhSKo10hOTWOsVK5S5Lnx9Qm6omFgXHyIvZRIvTlrQMpr1xuUrflyGOfbFOGpOLpvPE172MYdqpZKnbSS4TcuqgQKSWV2833fEubI57DPOP7ghWa2TcYeSIv4pdLYG53fTuwfbnbdc98g2LNUQzSVhSnt7BoqyNwht2aQ6b/UHg9A80+KVpuXuqmz3m1MXwHFgxjdmuesXNOrrlGpeLCcRWD+aGo0RN1NqhQRzNAig8V4GlaPTQzMsRCljKqvrIyAoP3Tt2XEGsHkkQo12rEX8Z90957XX2qKRwhruwYzqGkSLWjINoLdAxUJdpRXRc5DJTrBd3D5mdzn7kY1l7NEh4kFHJDt3Cx4Z3Mk8MYCACyCk/CEyy9DwuPi66cLz0NBcgbCM5LKjTBOwo1m+am+pvM1kSposE9FPP1+RFGb8k6jQBTJx3TRz1yKilnGXQTZ5xvdOFpJrklIT0OXP1MG3+auM9FlJA+1dX90QoNJE5z7axmK//MOGXUdkqFe2kiDkorqjxwDvc0Js9pVKfKvAmW8YqUbmI9l0ERpWCXXnLVHNmPWz3jaPY+OBAmuJWDmxB/Z8p94aEDg4BVXQ7LvsKQ3DLYhaB7yJ390CJT+i0mm+EBqY60V6YikPSWDFrYQ/NPi2b1DgE19mX8zHqw8qprIl4yh1Ckx2Iige4En/N5ktOoIxnASxAw/TzcE2skxdw5KlHDF+UTj71m16CR/dIaKlXijlfNlNzUBo/bNSadCQn3G5NoO501wPKI:XO50TgDNyo8EXAMPLE/g==:1"} } \</response> \</examples>
- HTTP: `POST /` with `X-Amz-Target: DataPipeline.PollForTask`
- CLI: `aws datapipeline poll-for-task`
- boto3: `poll_for_task` (client `datapipeline`)
- IAM actions: `datapipeline:PollForTask`

Request (`PollForTaskInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `workerGroup` | string | yes | length 0..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The type of task the task runner is configured to accept and process. The worker group is set as a field on objects in the pipeline when they are created. You can only specify a single value for `workerGroup` in the call to `PollForTask`. There are no wildcard values permitted in `workerGroup`; the string must be an exact, case-sensitive, match. |
| `hostname` | string | no | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The public DNS name of the calling task runner. |
| `instanceIdentity` | [InstanceIdentity](shapes-1.md#instanceidentity) | no |  | Identity information for the EC2 instance that is hosting the task runner. You can get this value from the instance using `http://169.254.169.254/latest/meta-data/instance-id`. For more information, see [Instance Metadata](http://docs.aws.amazon.com/AWSEC2/latest/UserGuide/AESDG-chapter-instancedata.html) in the Amazon Elastic Compute Cloud User Guide. Passing in this value proves that your task runner is running on an EC2 instance, and ensures the proper AWS Data Pipeline service charges are applied to your pipeline. |

Response (`PollForTaskOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `taskObject` | [TaskObject](shapes-1.md#taskobject) |  | The information needed to complete the task that is being assigned to the task runner. One of the fields returned in this object is `taskId`, which contains an identifier for the task being assigned. The calling task runner uses `taskId` in subsequent calls to ReportTaskProgress and SetTaskStatus. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`TaskNotFoundException`](shapes-1.md#tasknotfoundexception)

### `PutPipelineDefinition`

- Adds tasks, schedules, and preconditions to the specified pipeline. You can use `PutPipelineDefinition` to populate a new pipeline.<br>`PutPipelineDefinition` also validates the configuration as it adds it to the pipeline. Changes to the pipeline are saved unless one of the following three validation errors exists in the pipeline.<br>- An object is missing a name or identifier field.<br>- A string or reference field is empty.<br>- The number of objects in the pipeline exceeds the maximum allowed objects.<br>- The pipeline is in a FINISHED state.<br>Pipeline object definitions are passed to the `PutPipelineDefinition` action and returned by the GetPipelineDefinition action.<br>\<examples> \<example> \<name>Example 1\</name> \<description> This example sets an valid pipeline configuration and returns success. \</description> \<request> POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.PutPipelineDefinition Content-Length: 914 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {"pipelineId": "df-0937003356ZJEXAMPLE", "pipelineObjects": [ {"id": "Default", "name": "Default", "fields": [ {"key": "workerGroup", "stringValue": "workerGroup"} ] }, {"id": "Schedule", "name": "Schedule", "fields": [ {"key": "startDateTime", "stringValue": "2012-12-12T00:00:00"}, {"key": "type", "stringValue": "Schedule"}, {"key": "period", "stringValue": "1 hour"}, {"key": "endDateTime", "stringValue": "2012-12-21T18:00:00"} ] }, {"id": "SayHello", "name": "SayHello", "fields": [ {"key": "type", "stringValue": "ShellCommandActivity"}, {"key": "command", "stringValue": "echo hello"}, {"key": "parent", "refValue": "Default"}, {"key": "schedule", "refValue": "Schedule"} ] } ] } \</request> \<response> HTTP/1.1 200 x-amzn-RequestId: f74afc14-0754-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length: 18 Date: Mon, 12 Nov 2012 17:50:53 GMT {"errored": false} \</response> \</example> \<example> \<name>Example 2\</name> \<description> This example sets an invalid pipeline configuration (the value for `workerGroup` is an empty string) and returns an error message. \</description> \<request> POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.PutPipelineDefinition Content-Length: 903 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {"pipelineId": "df-06372391ZG65EXAMPLE", "pipelineObjects": [ {"id": "Default", "name": "Default", "fields": [ {"key": "workerGroup", "stringValue": ""} ] }, {"id": "Schedule", "name": "Schedule", "fields": [ {"key": "startDateTime", "stringValue": "2012-09-25T17:00:00"}, {"key": "type", "stringValue": "Schedule"}, {"key": "period", "stringValue": "1 hour"}, {"key": "endDateTime", "stringValue": "2012-09-25T18:00:00"} ] }, {"id": "SayHello", "name": "SayHello", "fields": [ {"key": "type", "stringValue": "ShellCommandActivity"}, {"key": "command", "stringValue": "echo hello"}, {"key": "parent", "refValue": "Default"}, {"key": "schedule", "refValue": "Schedule"} ] } ] } \</request> \<response> HTTP/1.1 200 x-amzn-RequestId: f74afc14-0754-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length: 18 Date: Mon, 12 Nov 2012 17:50:53 GMT {"\_\_type": "com.amazon.setl.webservice#InvalidRequestException", "message": "Pipeline definition has errors: Could not save the pipeline definition due to FATAL errors: [com.amazon.setl.webservice.ValidationError@108d7ea9] Please call Validate to validate your pipeline"} \</response> \</example> \</examples>
- HTTP: `POST /` with `X-Amz-Target: DataPipeline.PutPipelineDefinition`
- CLI: `aws datapipeline put-pipeline-definition`
- boto3: `put_pipeline_definition` (client `datapipeline`)
- IAM actions: `datapipeline:PutPipelineDefinition`, `iam:PassRole`

Request (`PutPipelineDefinitionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineId` | string | yes | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the pipeline. |
| `pipelineObjects` | list<[PipelineObject](shapes-1.md#pipelineobject)> | yes |  | The objects that define the pipeline. These objects overwrite the existing pipeline definition. |
| `parameterObjects` | list<[ParameterObject](shapes-1.md#parameterobject)> | no |  | The parameter objects used with the pipeline. |
| `parameterValues` | list<[ParameterValue](shapes-1.md#parametervalue)> | no |  | The parameter values used with the pipeline. |

Response (`PutPipelineDefinitionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `validationErrors` | list<[ValidationError](shapes-1.md#validationerror)> |  | The validation errors that are associated with the objects defined in `pipelineObjects`. |
| `validationWarnings` | list<[ValidationWarning](shapes-1.md#validationwarning)> |  | The validation warnings that are associated with the objects defined in `pipelineObjects`. |
| `errored` | boolean | model default `false` | Indicates whether there were validation errors, and the pipeline definition is stored but cannot be activated until you correct the pipeline and call `PutPipelineDefinition` to commit the corrected pipeline. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`PipelineDeletedException`](shapes-1.md#pipelinedeletedexception), [`PipelineNotFoundException`](shapes-1.md#pipelinenotfoundexception)

### `QueryObjects`

- Queries the specified pipeline for the names of objects that match the specified set of conditions.<br>\<examples> \<request> POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.QueryObjects Content-Length: 123 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {"pipelineId": "df-06372391ZG65EXAMPLE", "query": {"selectors": [ ] }, "sphere": "INSTANCE", "marker": "", "limit": 10} \</request> \<response> x-amzn-RequestId: 14d704c1-0775-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length: 72 Date: Mon, 12 Nov 2012 17:50:53 GMT {"hasMoreResults": false, "ids": ["@SayHello_1_2012-09-25T17:00:00"] } \</response> \</examples>
- HTTP: `POST /` with `X-Amz-Target: DataPipeline.QueryObjects`
- CLI: `aws datapipeline query-objects`
- boto3: `query_objects` (client `datapipeline`)
- IAM actions: `datapipeline:QueryObjects`
- Paginated: inputToken `marker`, outputToken `marker`, items `ids`, pageSize `limit`

Request (`QueryObjectsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineId` | string | yes | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the pipeline. |
| `query` | [Query](shapes-1.md#query) | no |  | The query that defines the objects to be returned. The `Query` object can contain a maximum of ten selectors. The conditions in the query are limited to top-level String fields in the object. These filters can be applied to components, instances, and attempts. |
| `sphere` | string | yes | length 0..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | Indicates whether the query applies to components or instances. The possible values are: `COMPONENT`, `INSTANCE`, and `ATTEMPT`. |
| `marker` | string | no | length 0..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The starting point for the results to be returned. For the first call, this value should be empty. As long as there are more results, continue to call `QueryObjects` with the marker value from the previous call to retrieve the next set of results. |
| `limit` | integer | no |  | The maximum number of object names that `QueryObjects` will return in a single call. The default value is 100. |

Response (`QueryObjectsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ids` | list<string> |  | The identifiers that match the query selectors. |
| `marker` | string | length 0..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The starting point for the next page of results. To view the next page of results, call `QueryObjects` again with this marker value. If the value is null, there are no more results. |
| `hasMoreResults` | boolean | model default `false` | Indicates whether there are more results that can be obtained by a subsequent call. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`PipelineDeletedException`](shapes-1.md#pipelinedeletedexception), [`PipelineNotFoundException`](shapes-1.md#pipelinenotfoundexception)

### `RemoveTags`

- Removes existing tags from the specified pipeline.
- HTTP: `POST /` with `X-Amz-Target: DataPipeline.RemoveTags`
- CLI: `aws datapipeline remove-tags`
- boto3: `remove_tags` (client `datapipeline`)
- IAM actions: `datapipeline:RemoveTags`

Request (`RemoveTagsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineId` | string | yes | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the pipeline. |
| `tagKeys` | list<string> | yes |  | The keys of the tags to remove. |

Response (`RemoveTagsOutput`):

(no members)

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`PipelineDeletedException`](shapes-1.md#pipelinedeletedexception), [`PipelineNotFoundException`](shapes-1.md#pipelinenotfoundexception)

### `ReportTaskProgress`

- Task runners call `ReportTaskProgress` when assigned a task to acknowledge that it has the task. If the web service does not receive this acknowledgement within 2 minutes, it assigns the task in a subsequent PollForTask call. After this initial acknowledgement, the task runner only needs to report progress every 15 minutes to maintain its ownership of the task. You can change this reporting time from 15 minutes by specifying a `reportProgressTimeout` field in your pipeline.<br>If a task runner does not report its status after 5 minutes, AWS Data Pipeline assumes that the task runner is unable to process the task and reassigns the task in a subsequent response to PollForTask. Task runners should call `ReportTaskProgress` every 60 seconds.<br>\<examples> \<request> POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.ReportTaskProgress Content-Length: 832 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {"taskId": "aaGgHT4LuH0T0Y0oLrJRjas5qH0d8cDPADxqq3tn+zCWGELkCdV2JprLreXm1oxeP5EFZHFLJ69kjSsLYE0iYHYBYVGBrB+E/pYq7ANEEeGJFnSBMRiXZVA+8UJ3OzcInvXeinqBmBaKwii7hnnKb/AXjXiNTXyxgydX1KAyg1AxkwBYG4cfPYMZbuEbQJFJvv5C/2+GVXz1w94nKYTeUeepwUOFOuRLS6JVtZoYwpF56E+Yfk1IcGpFOvCZ01B4Bkuu7x3J+MD/j6kJgZLAgbCJQtI3eiW3kdGmX0p0I2BdY1ZsX6b4UiSvM3OMj6NEHJCJL4E0ZfitnhCoe24Kvjo6C2hFbZq+ei/HPgSXBQMSagkr4vS9c0ChzxH2+LNYvec6bY4kymkaZI1dvOzmpa0FcnGf5AjSK4GpsViZ/ujz6zxFv81qBXzjF0/4M1775rjV1VUdyKaixiA/sJiACNezqZqETidp8d24BDPRhGsj6pBCrnelqGFrk/gXEXUsJ+xwMifRC8UVwiKekpAvHUywVk7Ku4jH/n3i2VoLRP6FXwpUbelu34iiZ9czpXyLtyPKwxa87dlrnRVURwkcVjOt2Mcrcaqe+cbWHvNRhyrPkkdfSF3ac8/wfgVbXvLEB2k9mKc67aD9rvdc1PKX09Tk8BKklsMTpZ3TRCd4NzQlJKigMe8Jat9+1tKj4Ole5ZzW6uyTu2s2iFjEV8KXu4MaiRJyNKCdKeGhhZWY37Qk4NBK4Ppgu+C6Y41dpfOh288SLDEVx0/UySlqOEdhba7c6BiPp5r3hKj3mk9lFy5OYp1aoGLeeFmjXveTnPdf2gkWqXXg7AUbJ7jEs1F0lKZQg4szep2gcKyAJXgvXLfJJHcha8Lfb/Ee7wYmyOcAaRpDBoFNSbtoVXar46teIrpho+ZDvynUXvU0grHWGOk=:wn3SgymHZM99bEXAMPLE", "fields": [ {"key": "percentComplete", "stringValue": "50"} ] } \</request> \<response> x-amzn-RequestId: 640bd023-0775-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length: 18 Date: Mon, 12 Nov 2012 17:50:53 GMT {"canceled": false} \</response> \</examples>
- HTTP: `POST /` with `X-Amz-Target: DataPipeline.ReportTaskProgress`
- CLI: `aws datapipeline report-task-progress`
- boto3: `report_task_progress` (client `datapipeline`)
- IAM actions: `datapipeline:ReportTaskProgress`

Request (`ReportTaskProgressInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taskId` | string | yes | length 1..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the task assigned to the task runner. This value is provided in the response for PollForTask. |
| `fields` | list<[Field](shapes-1.md#field)> | no |  | Key-value pairs that define the properties of the ReportTaskProgressInput object. |

Response (`ReportTaskProgressOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `canceled` | boolean | model default `false` | If true, the calling task runner should cancel processing of the task. The task runner does not need to call SetTaskStatus for canceled tasks. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`PipelineDeletedException`](shapes-1.md#pipelinedeletedexception), [`PipelineNotFoundException`](shapes-1.md#pipelinenotfoundexception), [`TaskNotFoundException`](shapes-1.md#tasknotfoundexception)

### `ReportTaskRunnerHeartbeat`

- Task runners call `ReportTaskRunnerHeartbeat` every 15 minutes to indicate that they are operational. If the AWS Data Pipeline Task Runner is launched on a resource managed by AWS Data Pipeline, the web service can use this call to detect when the task runner application has failed and restart a new instance.<br>\<examples> \<request> POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.ReportTaskRunnerHeartbeat Content-Length: 84 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {"taskrunnerId": "1234567890", "workerGroup": "wg-12345", "hostname": "example.com"} \</request> \<response> Status: x-amzn-RequestId: b3104dc5-0734-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length: 20 Date: Mon, 12 Nov 2012 17:50:53 GMT {"terminate": false} \</response> \</examples>
- HTTP: `POST /` with `X-Amz-Target: DataPipeline.ReportTaskRunnerHeartbeat`
- CLI: `aws datapipeline report-task-runner-heartbeat`
- boto3: `report_task_runner_heartbeat` (client `datapipeline`)
- IAM actions: `datapipeline:ReportTaskRunnerHeartbeat`

Request (`ReportTaskRunnerHeartbeatInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taskrunnerId` | string | yes | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the task runner. This value should be unique across your AWS account. In the case of AWS Data Pipeline Task Runner launched on a resource managed by AWS Data Pipeline, the web service provides a unique identifier when it launches the application. If you have written a custom task runner, you should assign a unique identifier for the task runner. |
| `workerGroup` | string | no | length 0..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The type of task the task runner is configured to accept and process. The worker group is set as a field on objects in the pipeline when they are created. You can only specify a single value for `workerGroup`. There are no wildcard values permitted in `workerGroup`; the string must be an exact, case-sensitive, match. |
| `hostname` | string | no | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The public DNS name of the task runner. |

Response (`ReportTaskRunnerHeartbeatOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `terminate` | boolean | model default `false` | Indicates whether the calling task runner should terminate. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `SetStatus`

- Requests that the status of the specified physical or logical pipeline objects be updated in the specified pipeline. This update might not occur immediately, but is eventually consistent. The status that can be set depends on the type of object (for example, DataNode or Activity). You cannot perform this operation on `FINISHED` pipelines and attempting to do so returns `InvalidRequestException`.<br>\<examples> \<request> POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.SetStatus Content-Length: 100 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {"pipelineId": "df-0634701J7KEXAMPLE", "objectIds": ["o-08600941GHJWMBR9E2"], "status": "pause"} \</request> \<response> x-amzn-RequestId: e83b8ab7-076a-11e2-af6f-6bc7a6be60d9 Content-Type: application/x-amz-json-1.1 Content-Length: 0 Date: Mon, 12 Nov 2012 17:50:53 GMT Unexpected response: 200, OK, undefined \</response> \</examples>
- HTTP: `POST /` with `X-Amz-Target: DataPipeline.SetStatus`
- CLI: `aws datapipeline set-status`
- boto3: `set_status` (client `datapipeline`)
- IAM actions: `datapipeline:SetStatus`

Request (`SetStatusInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineId` | string | yes | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the pipeline that contains the objects. |
| `objectIds` | list<string> | yes |  | The IDs of the objects. The corresponding objects can be either physical or components, but not a mix of both types. |
| `status` | string | yes | length 0..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The status to be set on all the objects specified in `objectIds`. For components, use `PAUSE` or `RESUME`. For instances, use `TRY_CANCEL`, `RERUN`, or `MARK_FINISHED`. |

Response: none

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`PipelineDeletedException`](shapes-1.md#pipelinedeletedexception), [`PipelineNotFoundException`](shapes-1.md#pipelinenotfoundexception)

### `SetTaskStatus`

- Task runners call `SetTaskStatus` to notify AWS Data Pipeline that a task is completed and provide information about the final status. A task runner makes this call regardless of whether the task was sucessful. A task runner does not need to call `SetTaskStatus` for tasks that are canceled by the web service during a call to ReportTaskProgress.<br>\<examples> \<request> POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.SetTaskStatus Content-Length: 847 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {"taskId": "aaGgHT4LuH0T0Y0oLrJRjas5qH0d8cDPADxqq3tn+zCWGELkCdV2JprLreXm1oxeP5EFZHFLJ69kjSsLYE0iYHYBYVGBrB+E/pYq7ANEEeGJFnSBMRiXZVA+8UJ3OzcInvXeinqBmBaKwii7hnnKb/AXjXiNTXyxgydX1KAyg1AxkwBYG4cfPYMZbuEbQJFJvv5C/2+GVXz1w94nKYTeUeepwUOFOuRLS6JVtZoYwpF56E+Yfk1IcGpFOvCZ01B4Bkuu7x3J+MD/j6kJgZLAgbCJQtI3eiW3kdGmX0p0I2BdY1ZsX6b4UiSvM3OMj6NEHJCJL4E0ZfitnhCoe24Kvjo6C2hFbZq+ei/HPgSXBQMSagkr4vS9c0ChzxH2+LNYvec6bY4kymkaZI1dvOzmpa0FcnGf5AjSK4GpsViZ/ujz6zxFv81qBXzjF0/4M1775rjV1VUdyKaixiA/sJiACNezqZqETidp8d24BDPRhGsj6pBCrnelqGFrk/gXEXUsJ+xwMifRC8UVwiKekpAvHUywVk7Ku4jH/n3i2VoLRP6FXwpUbelu34iiZ9czpXyLtyPKwxa87dlrnRVURwkcVjOt2Mcrcaqe+cbWHvNRhyrPkkdfSF3ac8/wfgVbXvLEB2k9mKc67aD9rvdc1PKX09Tk8BKklsMTpZ3TRCd4NzQlJKigMe8Jat9+1tKj4Ole5ZzW6uyTu2s2iFjEV8KXu4MaiRJyNKCdKeGhhZWY37Qk4NBK4Ppgu+C6Y41dpfOh288SLDEVx0/UySlqOEdhba7c6BiPp5r3hKj3mk9lFy5OYp1aoGLeeFmjXveTnPdf2gkWqXXg7AUbJ7jEs1F0lKZQg4szep2gcKyAJXgvXLfJJHcha8Lfb/Ee7wYmyOcAaRpDBoFNSbtoVXar46teIrpho+ZDvynUXvU0grHWGOk=:wn3SgymHZM99bEXAMPLE", "taskStatus": "FINISHED"} \</request> \<response> x-amzn-RequestId: 8c8deb53-0788-11e2-af9c-6bc7a6be6qr8 Content-Type: application/x-amz-json-1.1 Content-Length: 0 Date: Mon, 12 Nov 2012 17:50:53 GMT {} \</response> \</examples>
- HTTP: `POST /` with `X-Amz-Target: DataPipeline.SetTaskStatus`
- CLI: `aws datapipeline set-task-status`
- boto3: `set_task_status` (client `datapipeline`)
- IAM actions: `datapipeline:SetTaskStatus`

Request (`SetTaskStatusInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `taskId` | string | yes | length 1..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the task assigned to the task runner. This value is provided in the response for PollForTask. |
| `taskStatus` | [TaskStatus](shapes-1.md#taskstatus) | yes |  | If `FINISHED`, the task successfully completed. If `FAILED`, the task ended unsuccessfully. Preconditions use false. |
| `errorId` | string | no | length 0..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | If an error occurred during the task, this value specifies the error code. This value is set on the physical attempt object. It is used to display error information to the user. It should not start with string "Service\_" which is reserved by the system. |
| `errorMessage` | string | no |  | If an error occurred during the task, this value specifies a text description of the error. This value is set on the physical attempt object. It is used to display error information to the user. The web service does not parse this value. |
| `errorStackTrace` | string | no | length 0..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | If an error occurred during the task, this value specifies the stack trace associated with the error. This value is set on the physical attempt object. It is used to display error information to the user. The web service does not parse this value. |

Response (`SetTaskStatusOutput`):

(no members)

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`PipelineDeletedException`](shapes-1.md#pipelinedeletedexception), [`PipelineNotFoundException`](shapes-1.md#pipelinenotfoundexception), [`TaskNotFoundException`](shapes-1.md#tasknotfoundexception)

### `ValidatePipelineDefinition`

- Validates the specified pipeline definition to ensure that it is well formed and can be run without error.<br>\<examples> \<example> \<name>Example 1\</name> \<description> This example sets an valid pipeline configuration and returns success. \</description> \<request> POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.ValidatePipelineDefinition Content-Length: 936 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {"pipelineId": "df-06372391ZG65EXAMPLE", "pipelineObjects": [ {"id": "Default", "name": "Default", "fields": [ {"key": "workerGroup", "stringValue": "MyworkerGroup"} ] }, {"id": "Schedule", "name": "Schedule", "fields": [ {"key": "startDateTime", "stringValue": "2012-09-25T17:00:00"}, {"key": "type", "stringValue": "Schedule"}, {"key": "period", "stringValue": "1 hour"}, {"key": "endDateTime", "stringValue": "2012-09-25T18:00:00"} ] }, {"id": "SayHello", "name": "SayHello", "fields": [ {"key": "type", "stringValue": "ShellCommandActivity"}, {"key": "command", "stringValue": "echo hello"}, {"key": "parent", "refValue": "Default"}, {"key": "schedule", "refValue": "Schedule"} ] } ] } \</request> \<response> x-amzn-RequestId: 92c9f347-0776-11e2-8a14-21bb8a1f50ef Content-Type: application/x-amz-json-1.1 Content-Length: 18 Date: Mon, 12 Nov 2012 17:50:53 GMT {"errored": false} \</response> \</example> \<example> \<name>Example 2\</name> \<description> This example sets an invalid pipeline configuration and returns the associated set of validation errors. \</description> \<request> POST / HTTP/1.1 Content-Type: application/x-amz-json-1.1 X-Amz-Target: DataPipeline.ValidatePipelineDefinition Content-Length: 903 Host: datapipeline.us-east-1.amazonaws.com X-Amz-Date: Mon, 12 Nov 2012 17:49:52 GMT Authorization: AuthParams {"pipelineId": "df-06372391ZG65EXAMPLE", "pipelineObjects": [ {"id": "Default", "name": "Default", "fields": [ {"key": "workerGroup", "stringValue": "MyworkerGroup"} ] }, {"id": "Schedule", "name": "Schedule", "fields": [ {"key": "startDateTime", "stringValue": "bad-time"}, {"key": "type", "stringValue": "Schedule"}, {"key": "period", "stringValue": "1 hour"}, {"key": "endDateTime", "stringValue": "2012-09-25T18:00:00"} ] }, {"id": "SayHello", "name": "SayHello", "fields": [ {"key": "type", "stringValue": "ShellCommandActivity"}, {"key": "command", "stringValue": "echo hello"}, {"key": "parent", "refValue": "Default"}, {"key": "schedule", "refValue": "Schedule"} ] } ] } \</request> \<response> x-amzn-RequestId: 496a1f5a-0e6a-11e2-a61c-bd6312c92ddd Content-Type: application/x-amz-json-1.1 Content-Length: 278 Date: Mon, 12 Nov 2012 17:50:53 GMT {"errored": true, "validationErrors": [ {"errors": ["INVALID_FIELD_VALUE: 'startDateTime' value must be a literal datetime value."], "id": "Schedule"} ] } \</response> \</example> \</examples>
- HTTP: `POST /` with `X-Amz-Target: DataPipeline.ValidatePipelineDefinition`
- CLI: `aws datapipeline validate-pipeline-definition`
- boto3: `validate_pipeline_definition` (client `datapipeline`)
- IAM actions: `datapipeline:ValidatePipelineDefinition`, `iam:PassRole`

Request (`ValidatePipelineDefinitionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pipelineId` | string | yes | length 1..1024; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\r\n\t]*$` | The ID of the pipeline. |
| `pipelineObjects` | list<[PipelineObject](shapes-1.md#pipelineobject)> | yes |  | The objects that define the pipeline changes to validate against the pipeline. |
| `parameterObjects` | list<[ParameterObject](shapes-1.md#parameterobject)> | no |  | The parameter objects used with the pipeline. |
| `parameterValues` | list<[ParameterValue](shapes-1.md#parametervalue)> | no |  | The parameter values used with the pipeline. |

Response (`ValidatePipelineDefinitionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `validationErrors` | list<[ValidationError](shapes-1.md#validationerror)> |  | Any validation errors that were found. |
| `validationWarnings` | list<[ValidationWarning](shapes-1.md#validationwarning)> |  | Any validation warnings that were found. |
| `errored` | boolean | model default `false` | Indicates whether there were validation errors. |

Errors: [`InternalServiceError`](shapes-1.md#internalserviceerror), [`InvalidRequestException`](shapes-1.md#invalidrequestexception), [`PipelineDeletedException`](shapes-1.md#pipelinedeletedexception), [`PipelineNotFoundException`](shapes-1.md#pipelinenotfoundexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/data-pipeline/service/2012-10-29/data-pipeline-2012-10-29.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_datapipeline.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/datapipeline/2012-10-29/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/datapipeline/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
