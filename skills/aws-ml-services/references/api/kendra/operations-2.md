---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kendra/service/2019-02-03/kendra-2019-02-03.json
---

# AWSKendraFrontendService operations (kendra) (part 2/2)

## Signature / Usage

Operations of `kendra` (sdkId `kendra`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `SubmitFeedback`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AWSKendraFrontendService.SubmitFeedback
```

## Options / Props

### `SubmitFeedback`

- Enables you to provide feedback to Amazon Kendra to improve the performance of your index.<br>`SubmitFeedback` is currently not supported in the Amazon Web Services GovCloud (US-West) region.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.SubmitFeedback`
- CLI: `aws kendra submit-feedback`
- boto3: `submit_feedback` (client `kendra`)
- IAM actions: `kendra:SubmitFeedback`

Request (`SubmitFeedbackRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index that was queried. |
| `QueryId` | string | yes | length 1..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the specific query for which you are submitting feedback. The query ID is returned in the response to the `Query` API. |
| `ClickFeedbackItems` | list<[ClickFeedback](shapes-1.md#clickfeedback)> | no |  | Tells Amazon Kendra that a particular search result link was chosen by the user. |
| `RelevanceFeedbackItems` | list<[RelevanceFeedback](shapes-2.md#relevancefeedback)> | no |  | Provides Amazon Kendra with relevant or not relevant feedback for whether a particular item was relevant to the search. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ResourceUnavailableException`](shapes-2.md#resourceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `TagResource`

- Adds the specified tag to the specified index, FAQ, data source, or other resource. If the tag already exists, the existing value is replaced with the new value.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.TagResource`
- CLI: `aws kendra tag-resource`
- boto3: `tag_resource` (client `kendra`)
- IAM actions: `kendra:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1011 | The Amazon Resource Name (ARN) of the index, FAQ, data source, or other resource to add a tag. For example, the ARN of an index is constructed as follows: arn:aws:kendra:your-region:your-account-id:index/index-id For information on how to construct an ARN for all types of Amazon Kendra resources, see [Resource types](https://docs.aws.amazon.com/service-authorization/latest/reference/list_amazonkendra.html#amazonkendra-resources-for-iam-policies). |
| `Tags` | list<[Tag](shapes-2.md#tag)> | yes | length 0..200 | A list of tag keys to add to the index, FAQ, data source, or other resource. If a tag already exists, the existing value is replaced with the new value. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceUnavailableException`](shapes-2.md#resourceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UntagResource`

- Removes a tag from an index, FAQ, data source, or other resource.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.UntagResource`
- CLI: `aws kendra untag-resource`
- boto3: `untag_resource` (client `kendra`)
- IAM actions: `kendra:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceARN` | string | yes | length 1..1011 | The Amazon Resource Name (ARN) of the index, FAQ, data source, or other resource to remove a tag. For example, the ARN of an index is constructed as follows: arn:aws:kendra:your-region:your-account-id:index/index-id For information on how to construct an ARN for all types of Amazon Kendra resources, see [Resource types](https://docs.aws.amazon.com/service-authorization/latest/reference/list_amazonkendra.html#amazonkendra-resources-for-iam-policies). |
| `TagKeys` | list<string> | yes | length 0..200 | A list of tag keys to remove from the index, FAQ, data source, or other resource. If a tag key doesn't exist for the resource, it is ignored. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceUnavailableException`](shapes-2.md#resourceunavailableexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateAccessControlConfiguration`

- Updates an access control configuration for your documents in an index. This includes user and group access information for your documents. This is useful for user context filtering, where search results are filtered based on the user or their group access to documents.<br>You can update an access control configuration you created without indexing all of your documents again. For example, your index contains top-secret company documents that only certain employees or users should access. You created an 'allow' access control configuration for one user who recently joined the 'top-secret' team, switching from a team with 'deny' access to top-secret documents. However, the user suddenly returns to their previous team and should no longer have access to top secret documents. You can update the access control configuration to re-configure access control for your documents as circumstances change.<br>You call the [BatchPutDocument](https://docs.aws.amazon.com/kendra/latest/dg/API_BatchPutDocument.html) API to apply the updated access control configuration, with the `AccessControlConfigurationId` included in the [Document](https://docs.aws.amazon.com/kendra/latest/dg/API_Document.html) object. If you use an S3 bucket as a data source, you synchronize your data source to apply the `AccessControlConfigurationId` in the `.metadata.json` file. Amazon Kendra currently only supports access control configuration for S3 data sources and documents indexed using the `BatchPutDocument` API.<br>Important:<br>You can't configure access control using `CreateAccessControlConfiguration` for an Amazon Kendra Gen AI Enterprise Edition index. Amazon Kendra will return a `ValidationException` error for a `Gen_AI_ENTERPRISE_EDITION` index.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.UpdateAccessControlConfiguration`
- CLI: `aws kendra update-access-control-configuration`
- boto3: `update_access_control_configuration` (client `kendra`)
- IAM actions: `kendra:UpdateAccessControlConfiguration`

Request (`UpdateAccessControlConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index for an access control configuration. |
| `Id` | string | yes | length 1..36; pattern `^[a-zA-Z0-9-]+$` | The identifier of the access control configuration you want to update. |
| `Name` | string | no | length 1..200; pattern `^[\S\s]*$` | A new name for the access control configuration. |
| `Description` | string | no | length 0..1000; pattern `^\P{C}*$` | A new description for the access control configuration. |
| `AccessControlList` | list<[Principal](shapes-2.md#principal)> | no |  | Information you want to update on principals (users and/or groups) and which documents they should have access to. This is useful for user context filtering, where search results are filtered based on the user or their group access to documents. |
| `HierarchicalAccessControlList` | list<[HierarchicalPrincipal](shapes-2.md#hierarchicalprincipal)> | no | length 1..30 | The updated list of [principal](https://docs.aws.amazon.com/kendra/latest/dg/API_Principal.html) lists that define the hierarchy for which documents users should have access to. |

Response (`UpdateAccessControlConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateDataSource`

- Updates an Amazon Kendra data source connector.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.UpdateDataSource`
- CLI: `aws kendra update-data-source`
- boto3: `update_data_source` (client `kendra`)
- IAM actions: `kendra:UpdateDataSource`, `iam:PassRole`

Request (`UpdateDataSourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of the data source connector you want to update. |
| `Name` | string | no | length 1..1000; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | A new name for the data source connector. |
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index used with the data source connector. |
| `Configuration` | [DataSourceConfiguration](shapes-2.md#datasourceconfiguration) | no |  | Configuration information you want to update for the data source connector. |
| `VpcConfiguration` | [DataSourceVpcConfiguration](shapes-1.md#datasourcevpcconfiguration) | no |  | Configuration information for an Amazon Virtual Private Cloud to connect to your data source. For more information, see [Configuring a VPC](https://docs.aws.amazon.com/kendra/latest/dg/vpc-configuration.html). |
| `Description` | string | no | length 0..1000; pattern `^\P{C}*$` | A new description for the data source connector. |
| `Schedule` | string | no |  | The sync schedule you want to update for the data source connector. |
| `RoleArn` | string | no | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of an IAM role with permission to access the data source and required resources. For more information, see [IAM roles for Amazon Kendra](https://docs.aws.amazon.com/kendra/latest/dg/iam-roles.html). |
| `LanguageCode` | string | no | length 2..10; pattern `^[a-zA-Z-]*$` | The code for a language you want to update for the data source connector. This allows you to support a language for all documents when updating the data source. English is supported by default. For more information on supported languages, including their codes, see [Adding documents in languages other than English](https://docs.aws.amazon.com/kendra/latest/dg/in-adding-languages.html). |
| `CustomDocumentEnrichmentConfiguration` | [CustomDocumentEnrichmentConfiguration](shapes-1.md#customdocumentenrichmentconfiguration) | no |  | Configuration information you want to update for altering document metadata and content during the document ingestion process.<br>For more information on how to create, modify and delete document metadata, or make other content alterations when you ingest documents into Amazon Kendra, see [Customizing document metadata during the ingestion process](https://docs.aws.amazon.com/kendra/latest/dg/custom-document-enrichment.html). |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateExperience`

- Updates your Amazon Kendra experience such as a search application. For more information on creating a search application experience, see [Building a search experience with no code](https://docs.aws.amazon.com/kendra/latest/dg/deploying-search-experience-no-code.html).
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.UpdateExperience`
- CLI: `aws kendra update-experience`
- boto3: `update_experience` (client `kendra`)
- IAM actions: `kendra:UpdateExperience`, `iam:PassRole`

Request (`UpdateExperienceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of your Amazon Kendra experience you want to update. |
| `Name` | string | no | length 1..1000; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | A new name for your Amazon Kendra experience. |
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index for your Amazon Kendra experience. |
| `RoleArn` | string | no | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The Amazon Resource Name (ARN) of an IAM role with permission to access the `Query` API, `QuerySuggestions` API, `SubmitFeedback` API, and IAM Identity Center that stores your users and groups information. For more information, see [IAM roles for Amazon Kendra](https://docs.aws.amazon.com/kendra/latest/dg/iam-roles.html). |
| `Configuration` | [ExperienceConfiguration](shapes-2.md#experienceconfiguration) | no |  | Configuration information you want to update for your Amazon Kendra experience. |
| `Description` | string | no | length 0..1000; pattern `^\P{C}*$` | A new description for your Amazon Kendra experience. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateFeaturedResultsSet`

- Updates a set of featured results. Features results are placed above all other results for certain queries. You map specific queries to specific documents for featuring in the results. If a query contains an exact match of a query, then one or more specific documents are featured in the search results.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.UpdateFeaturedResultsSet`
- CLI: `aws kendra update-featured-results-set`
- boto3: `update_featured_results_set` (client `kendra`)
- IAM actions: `kendra:UpdateFeaturedResultsSet`

Request (`UpdateFeaturedResultsSetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index used for featuring results. |
| `FeaturedResultsSetId` | string | yes | length 36..36; pattern `^[a-zA-Z-0-9]*$` | The identifier of the set of featured results that you want to update. |
| `FeaturedResultsSetName` | string | no | length 1..1000; pattern `^[a-zA-Z0-9][ a-zA-Z0-9_-]*$` | A new name for the set of featured results. |
| `Description` | string | no | length 0..1000; pattern `^\P{C}*$` | A new description for the set of featured results. |
| `Status` | [FeaturedResultsSetStatus](shapes-1.md#featuredresultssetstatus) | no |  | You can set the status to `ACTIVE` or `INACTIVE`. When the value is `ACTIVE`, featured results are ready for use. You can still configure your settings before setting the status to `ACTIVE`. The queries you specify for featured results must be unique per featured results set for each index, whether the status is `ACTIVE` or `INACTIVE`. |
| `QueryTexts` | list<string> | no | length 0..49 | A list of queries for featuring results. For more information on the list of queries, see [FeaturedResultsSet](https://docs.aws.amazon.com/kendra/latest/dg/API_FeaturedResultsSet.html). |
| `FeaturedDocuments` | list<[FeaturedDocument](shapes-1.md#featureddocument)> | no |  | A list of document IDs for the documents you want to feature at the top of the search results page. For more information on the list of featured documents, see [FeaturedResultsSet](https://docs.aws.amazon.com/kendra/latest/dg/API_FeaturedResultsSet.html). |

Response (`UpdateFeaturedResultsSetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FeaturedResultsSet` | [FeaturedResultsSet](shapes-1.md#featuredresultsset) |  | Information on the set of featured results. This includes the identifier of the featured results set, whether the featured results set is active or inactive, when the featured results set was last updated, and more. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`FeaturedResultsConflictException`](shapes-1.md#featuredresultsconflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateIndex`

- Updates an Amazon Kendra index.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.UpdateIndex`
- CLI: `aws kendra update-index`
- boto3: `update_index` (client `kendra`)
- IAM actions: `kendra:UpdateIndex`, `iam:PassRole`

Request (`UpdateIndexRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index you want to update. |
| `Name` | string | no | length 1..1000; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | A new name for the index. |
| `RoleArn` | string | no | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | An Identity and Access Management (IAM) role that gives Amazon Kendra permission to access Amazon CloudWatch logs and metrics. |
| `Description` | string | no | length 0..1000; pattern `^\P{C}*$` | A new description for the index. |
| `DocumentMetadataConfigurationUpdates` | list<[DocumentMetadataConfiguration](shapes-2.md#documentmetadataconfiguration)> | no | length 0..500 | The document metadata configuration you want to update for the index. Document metadata are fields or attributes associated with your documents. For example, the company department name associated with each document. |
| `CapacityUnits` | [CapacityUnitsConfiguration](shapes-1.md#capacityunitsconfiguration) | no |  | Sets the number of additional document storage and query capacity units that should be used by the index. You can change the capacity of the index up to 5 times per day, or make 5 API calls.<br>If you are using extra storage units, you can't reduce the storage capacity below what is required to meet the storage needs for your index. |
| `UserTokenConfigurations` | list<[UserTokenConfiguration](shapes-2.md#usertokenconfiguration)> | no | length 0..1 | The user token configuration.<br>Important:<br>If you're using an Amazon Kendra Gen AI Enterprise Edition index and you try to use `UserTokenConfigurations` to configure user context policy, Amazon Kendra returns a `ValidationException` error. |
| `UserContextPolicy` | [UserContextPolicy](shapes-2.md#usercontextpolicy) | no |  | The user context policy.<br>Important:<br>If you're using an Amazon Kendra Gen AI Enterprise Edition index, you can only use `ATTRIBUTE_FILTER` to filter search results by user context. If you're using an Amazon Kendra Gen AI Enterprise Edition index and you try to use `USER_TOKEN` to configure user context policy, Amazon Kendra returns a `ValidationException` error. |
| `UserGroupResolutionConfiguration` | [UserGroupResolutionConfiguration](shapes-2.md#usergroupresolutionconfiguration) | no |  | Gets users and groups from IAM Identity Center identity source. To configure this, see [UserGroupResolutionConfiguration](https://docs.aws.amazon.com/kendra/latest/dg/API_UserGroupResolutionConfiguration.html). This is useful for user context filtering, where search results are filtered based on the user or their group access to documents.<br>Important:<br>If you're using an Amazon Kendra Gen AI Enterprise Edition index, `UserGroupResolutionConfiguration` isn't supported. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-2.md#servicequotaexceededexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateQuerySuggestionsBlockList`

- Updates a block list used for query suggestions for an index.<br>Updates to a block list might not take effect right away. Amazon Kendra needs to refresh the entire suggestions list to apply any updates to the block list. Other changes not related to the block list apply immediately.<br>If a block list is updating, then you need to wait for the first update to finish before submitting another update.<br>Amazon Kendra supports partial updates, so you only need to provide the fields you want to update.<br>`UpdateQuerySuggestionsBlockList` is currently not supported in the Amazon Web Services GovCloud (US-West) region.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.UpdateQuerySuggestionsBlockList`
- CLI: `aws kendra update-query-suggestions-block-list`
- boto3: `update_query_suggestions_block_list` (client `kendra`)
- IAM actions: `kendra:UpdateQuerySuggestionsBlockList`, `iam:PassRole`

Request (`UpdateQuerySuggestionsBlockListRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index for the block list. |
| `Id` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the block list you want to update. |
| `Name` | string | no | length 1..100; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | A new name for the block list. |
| `Description` | string | no | length 0..1000; pattern `^\P{C}*$` | A new description for the block list. |
| `SourceS3Path` | [S3Path](shapes-2.md#s3path) | no |  | The S3 path where your block list text file sits in S3.<br>If you update your block list and provide the same path to the block list text file in S3, then Amazon Kendra reloads the file to refresh the block list. Amazon Kendra does not automatically refresh your block list. You need to call the `UpdateQuerySuggestionsBlockList` API to refresh you block list.<br>If you update your block list, then Amazon Kendra asynchronously refreshes all query suggestions with the latest content in the S3 file. This means changes might not take effect immediately. |
| `RoleArn` | string | no | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | The IAM (Identity and Access Management) role used to access the block list text file in S3. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateQuerySuggestionsConfig`

- Updates the settings of query suggestions for an index.<br>Amazon Kendra supports partial updates, so you only need to provide the fields you want to update.<br>If an update is currently processing, you need to wait for the update to finish before making another update.<br>Updates to query suggestions settings might not take effect right away. The time for your updated settings to take effect depends on the updates made and the number of search queries in your index.<br>You can still enable/disable query suggestions at any time.<br>`UpdateQuerySuggestionsConfig` is currently not supported in the Amazon Web Services GovCloud (US-West) region.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.UpdateQuerySuggestionsConfig`
- CLI: `aws kendra update-query-suggestions-config`
- boto3: `update_query_suggestions_config` (client `kendra`)
- IAM actions: `kendra:UpdateQuerySuggestionsConfig`

Request (`UpdateQuerySuggestionsConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index with query suggestions you want to update. |
| `Mode` | [Mode](shapes-1.md#mode) | no |  | Set the mode to `ENABLED` or `LEARN_ONLY`.<br>By default, Amazon Kendra enables query suggestions. `LEARN_ONLY` mode allows you to turn off query suggestions. You can to update this at any time.<br>In `LEARN_ONLY` mode, Amazon Kendra continues to learn from new queries to keep suggestions up to date for when you are ready to switch to ENABLED mode again. |
| `QueryLogLookBackWindowInDays` | integer | no |  | How recent your queries are in your query log time window.<br>The time window is the number of days from current day to past days.<br>By default, Amazon Kendra sets this to 180. |
| `IncludeQueriesWithoutUserInformation` | boolean | no |  | `TRUE` to include queries without user information (i.e. all queries, irrespective of the user), otherwise `FALSE` to only include queries with user information.<br>If you pass user information to Amazon Kendra along with the queries, you can set this flag to `FALSE` and instruct Amazon Kendra to only consider queries with user information.<br>If you set to `FALSE`, Amazon Kendra only considers queries searched at least `MinimumQueryCount` times across `MinimumNumberOfQueryingUsers` unique users for suggestions.<br>If you set to `TRUE`, Amazon Kendra ignores all user information and learns from all queries. |
| `MinimumNumberOfQueryingUsers` | integer | no | range 1..10000 | The minimum number of unique users who must search a query in order for the query to be eligible to suggest to your users.<br>Increasing this number might decrease the number of suggestions. However, this ensures a query is searched by many users and is truly popular to suggest to users.<br>How you tune this setting depends on your specific needs. |
| `MinimumQueryCount` | integer | no | range 1..10000 | The the minimum number of times a query must be searched in order to be eligible to suggest to your users.<br>Decreasing this number increases the number of suggestions. However, this affects the quality of suggestions as it sets a low bar for a query to be considered popular to suggest to users.<br>How you tune this setting depends on your specific needs. |
| `AttributeSuggestionsConfig` | [AttributeSuggestionsUpdateConfig](shapes-2.md#attributesuggestionsupdateconfig) | no |  | Configuration information for the document fields/attributes that you want to base query suggestions on. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

### `UpdateThesaurus`

- Updates a thesaurus for an index.
- HTTP: `POST /` with `X-Amz-Target: AWSKendraFrontendService.UpdateThesaurus`
- CLI: `aws kendra update-thesaurus`
- boto3: `update_thesaurus` (client `kendra`)
- IAM actions: `kendra:UpdateThesaurus`, `iam:PassRole`

Request (`UpdateThesaurusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | The identifier of the thesaurus you want to update. |
| `Name` | string | no | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9_-]*$` | A new name for the thesaurus. |
| `IndexId` | string | yes | length 36..36; pattern `^[a-zA-Z0-9][a-zA-Z0-9-]*$` | The identifier of the index for the thesaurus. |
| `Description` | string | no | length 0..1000; pattern `^\P{C}*$` | A new description for the thesaurus. |
| `RoleArn` | string | no | length 0..1284; pattern `^arn:[a-z0-9-\.]{1,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[a-z0-9-\.]{0,63}:[^/].{0,1023}$` | An IAM role that gives Amazon Kendra permissions to access thesaurus file specified in `SourceS3Path`. |
| `SourceS3Path` | [S3Path](shapes-2.md#s3path) | no |  |  |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-2.md#throttlingexception), [`ValidationException`](shapes-2.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kendra/service/2019-02-03/kendra-2019-02-03.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_kendra.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/kendra/2019-02-03/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/kendra/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
