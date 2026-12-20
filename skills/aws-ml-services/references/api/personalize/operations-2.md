---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/personalize/service/2018-05-22/personalize-2018-05-22.json
---

# Amazon Personalize operations (personalize) (part 2/2)

## Signature / Usage

Operations of `personalize` (sdkId `Personalize`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `ListSolutions`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AmazonPersonalize.ListSolutions
```

## Options / Props

### `ListSolutions`

- Returns a list of solutions in a given dataset group. When a dataset group is not specified, all the solutions associated with the account are listed. The response provides the properties for each solution, including the Amazon Resource Name (ARN). For more information on solutions, see [CreateSolution](https://docs.aws.amazon.com/personalize/latest/dg/API_CreateSolution.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.ListSolutions`
- CLI: `aws personalize list-solutions`
- boto3: `list_solutions` (client `personalize`)
- IAM actions: `personalize:ListSolutions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `solutions`, pageSize `maxResults`
- Idempotent

Request (`ListSolutionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `datasetGroupArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset group. |
| `nextToken` | string | no | length 0..1500; pattern `^\p{ASCII}{0,1500}$` | A token returned from the previous call to `ListSolutions` for getting the next set of solutions (if they exist). |
| `maxResults` | integer | no | range 1..100 | The maximum number of solutions to return. |

Response (`ListSolutionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `solutions` | list<[SolutionSummary](shapes-1.md#solutionsummary)> | length 0..100 | A list of the current solutions. |
| `nextToken` | string | length 0..1500; pattern `^\p{ASCII}{0,1500}$` | A token for getting the next set of solutions (if they exist). |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception)

### `ListTagsForResource`

- Get a list of [tags](https://docs.aws.amazon.com/personalize/latest/dg/tagging-resources.html) attached to a resource.
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.ListTagsForResource`
- CLI: `aws personalize list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `personalize`)
- IAM actions: `personalize:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The resource's Amazon Resource Name (ARN). |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tags` | list<[Tag](shapes-1.md#tag)> | length 0..200 | The resource's tags. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `StartRecommender`

- Starts a recommender that is INACTIVE. Starting a recommender does not create any new models, but resumes billing and automatic retraining for the recommender.
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.StartRecommender`
- CLI: `aws personalize start-recommender`
- boto3: `start_recommender` (client `personalize`)
- IAM actions: `personalize:StartRecommender`
- Idempotent

Request (`StartRecommenderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recommenderArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the recommender to start. |

Response (`StartRecommenderResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `recommenderArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the recommender you started. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `StopRecommender`

- Stops a recommender that is ACTIVE. Stopping a recommender halts billing and automatic retraining for the recommender.
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.StopRecommender`
- CLI: `aws personalize stop-recommender`
- boto3: `stop_recommender` (client `personalize`)
- IAM actions: `personalize:StopRecommender`
- Idempotent

Request (`StopRecommenderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recommenderArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the recommender to stop. |

Response (`StopRecommenderResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `recommenderArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the recommender you stopped. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `StopSolutionVersionCreation`

- Stops creating a solution version that is in a state of CREATE_PENDING or CREATE IN_PROGRESS.<br>Depending on the current state of the solution version, the solution version state changes as follows:<br>- CREATE_PENDING > CREATE_STOPPED<br>or<br>- CREATE_IN_PROGRESS > CREATE_STOPPING > CREATE_STOPPED<br>You are billed for all of the training completed up until you stop the solution version creation. You cannot resume creating a solution version once it has been stopped.
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.StopSolutionVersionCreation`
- CLI: `aws personalize stop-solution-version-creation`
- boto3: `stop_solution_version_creation` (client `personalize`)
- IAM actions: `personalize:StopSolutionVersionCreation`
- Idempotent

Request (`StopSolutionVersionCreationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `solutionVersionArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the solution version you want to stop creating. |

Response: none

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `TagResource`

- Add a list of tags to a resource.
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.TagResource`
- CLI: `aws personalize tag-resource`
- boto3: `tag_resource` (client `personalize`)
- IAM actions: `personalize:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The resource's Amazon Resource Name (ARN). |
| `tags` | list<[Tag](shapes-1.md#tag)> | yes | length 0..200 | Tags to apply to the resource. For more information see [Tagging Amazon Personalize resources](https://docs.aws.amazon.com/personalize/latest/dg/tagging-resources.html). |

Response (`TagResourceResponse`):

(no members)

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyTagsException`](shapes-1.md#toomanytagsexception)

### `UntagResource`

- Removes the specified tags that are attached to a resource. For more information, see [Removing tags from Amazon Personalize resources](https://docs.aws.amazon.com/personalize/latest/dg/tags-remove.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.UntagResource`
- CLI: `aws personalize untag-resource`
- boto3: `untag_resource` (client `personalize`)
- IAM actions: `personalize:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The resource's Amazon Resource Name (ARN). |
| `tagKeys` | list<string> | yes | length 0..200 | The keys of the tags to be removed. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyTagKeysException`](shapes-1.md#toomanytagkeysexception)

### `UpdateCampaign`

- Updates a campaign to deploy a retrained solution version with an existing campaign, change your campaign's `minProvisionedTPS`, or modify your campaign's configuration. For example, you can set `enableMetadataWithRecommendations` to true for an existing campaign.<br>To update a campaign to start automatically using the latest solution version, specify the following:<br>- For the `SolutionVersionArn` parameter, specify the Amazon Resource Name (ARN) of your solution in `SolutionArn/$LATEST` format.<br>- In the `campaignConfig`, set `syncWithLatestSolutionVersion` to `true`.<br>To update a campaign, the campaign status must be ACTIVE or CREATE FAILED. Check the campaign status using the [DescribeCampaign](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeCampaign.html) operation.<br>Note:<br>You can still get recommendations from a campaign while an update is in progress. The campaign will use the previous solution version and campaign configuration to generate recommendations until the latest campaign update status is `Active`.<br>For more information about updating a campaign, including code samples, see [Updating a campaign](https://docs.aws.amazon.com/personalize/latest/dg/update-campaigns.html). For more information about campaigns, see [Creating a campaign](https://docs.aws.amazon.com/personalize/latest/dg/campaigns.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.UpdateCampaign`
- CLI: `aws personalize update-campaign`
- boto3: `update_campaign` (client `personalize`)
- IAM actions: `personalize:UpdateCampaign`
- Idempotent

Request (`UpdateCampaignRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `campaignArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the campaign. |
| `solutionVersionArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of a new model to deploy. To specify the latest solution version of your solution, specify the ARN of your solution in `SolutionArn/$LATEST` format. You must use this format if you set `syncWithLatestSolutionVersion` to `True` in the [CampaignConfig](https://docs.aws.amazon.com/personalize/latest/dg/API_CampaignConfig.html).<br>To deploy a model that isn't the latest solution version of your solution, specify the ARN of the solution version.<br>For more information about automatic campaign updates, see [Enabling automatic campaign updates](https://docs.aws.amazon.com/personalize/latest/dg/campaigns.html#create-campaign-automatic-latest-sv-update). |
| `minProvisionedTPS` | integer | no | range 1.. | Specifies the requested minimum provisioned transactions (recommendations) per second that Amazon Personalize will support. A high `minProvisionedTPS` will increase your bill. We recommend starting with 1 for `minProvisionedTPS` (the default). Track your usage using Amazon CloudWatch metrics, and increase the `minProvisionedTPS` as necessary. |
| `campaignConfig` | [CampaignConfig](shapes-1.md#campaignconfig) | no |  | The configuration details of a campaign. |

Response (`UpdateCampaignResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `campaignArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The same campaign ARN as given in the request. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateDataset`

- Update a dataset to replace its schema with a new or existing one. For more information, see [Replacing a dataset's schema](https://docs.aws.amazon.com/personalize/latest/dg/updating-dataset-schema.html).
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.UpdateDataset`
- CLI: `aws personalize update-dataset`
- boto3: `update_dataset` (client `personalize`)
- IAM actions: `personalize:UpdateDataset`
- Idempotent

Request (`UpdateDatasetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `datasetArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset that you want to update. |
| `schemaArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the new schema you want use. |

Response (`UpdateDatasetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `datasetArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the dataset you updated. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateMetricAttribution`

- Updates a metric attribution.
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.UpdateMetricAttribution`
- CLI: `aws personalize update-metric-attribution`
- boto3: `update_metric_attribution` (client `personalize`)
- IAM actions: `personalize:UpdateMetricAttribution`, `iam:PassRole`

Request (`UpdateMetricAttributionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `addMetrics` | list<[MetricAttribute](shapes-1.md#metricattribute)> | no | length 0..10 | Add new metric attributes to the metric attribution. |
| `removeMetrics` | list<string> | no | length 0..10 | Remove metric attributes from the metric attribution. |
| `metricsOutputConfig` | [MetricAttributionOutput](shapes-1.md#metricattributionoutput) | no |  | An output config for the metric attribution. |
| `metricAttributionArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) for the metric attribution to update. |

Response (`UpdateMetricAttributionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `metricAttributionArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) for the metric attribution that you updated. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceAlreadyExistsException`](shapes-1.md#resourcealreadyexistsexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateRecommender`

- Updates the recommender to modify the recommender configuration. If you update the recommender to modify the columns used in training, Amazon Personalize automatically starts a full retraining of the models backing your recommender. While the update completes, you can still get recommendations from the recommender. The recommender uses the previous configuration until the update completes. To track the status of this update, use the `latestRecommenderUpdate` returned in the [DescribeRecommender](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeRecommender.html) operation.
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.UpdateRecommender`
- CLI: `aws personalize update-recommender`
- boto3: `update_recommender` (client `personalize`)
- IAM actions: `personalize:UpdateRecommender`
- Idempotent

Request (`UpdateRecommenderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recommenderArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the recommender to modify. |
| `recommenderConfig` | [RecommenderConfig](shapes-1.md#recommenderconfig) | yes |  | The configuration details of the recommender. |

Response (`UpdateRecommenderResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `recommenderArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The same recommender Amazon Resource Name (ARN) as given in the request. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `UpdateSolution`

- Updates an Amazon Personalize solution to use a different automatic training configuration. When you update a solution, you can change whether the solution uses automatic training, and you can change the training frequency. For more information about updating a solution, see [Updating a solution](https://docs.aws.amazon.com/personalize/latest/dg/updating-solution.html).<br>A solution update can be in one of the following states:<br>CREATE PENDING > CREATE IN_PROGRESS > ACTIVE -or- CREATE FAILED<br>To get the status of a solution update, call the [DescribeSolution](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeSolution.html) API operation and find the status in the `latestSolutionUpdate`.
- HTTP: `POST /` with `X-Amz-Target: AmazonPersonalize.UpdateSolution`
- CLI: `aws personalize update-solution`
- boto3: `update_solution` (client `personalize`)
- IAM actions: `personalize:UpdateSolution`

Request (`UpdateSolutionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `solutionArn` | string | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the solution to update. |
| `performAutoTraining` | boolean | no |  | Whether the solution uses automatic training to create new solution versions (trained models). You can change the training frequency by specifying a `schedulingExpression` in the `AutoTrainingConfig` as part of solution configuration.<br>If you turn on automatic training, the first automatic training starts within one hour after the solution update completes. If you manually create a solution version within the hour, the solution skips the first automatic training. For more information about automatic training, see [Configuring automatic training](https://docs.aws.amazon.com/personalize/latest/dg/solution-config-auto-training.html).<br>After training starts, you can get the solution version's Amazon Resource Name (ARN) with the [ListSolutionVersions](https://docs.aws.amazon.com/personalize/latest/dg/API_ListSolutionVersions.html) API operation. To get its status, use the [DescribeSolutionVersion](https://docs.aws.amazon.com/personalize/latest/dg/API_DescribeSolutionVersion.html). |
| `performIncrementalUpdate` | boolean | no |  | Whether to perform incremental training updates on your model. When enabled, this allows the model to learn from new data more frequently without requiring full retraining, which enables near real-time personalization. This parameter is supported only for solutions that use the semantic-similarity recipe. |
| `solutionUpdateConfig` | [SolutionUpdateConfig](shapes-1.md#solutionupdateconfig) | no |  | The new configuration details of the solution. |

Response (`UpdateSolutionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `solutionArn` | string | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The same solution Amazon Resource Name (ARN) as given in the request. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ResourceInUseException`](shapes-1.md#resourceinuseexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/personalize/service/2018-05-22/personalize-2018-05-22.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_personalize.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/personalize/2018-05-22/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/personalize/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
