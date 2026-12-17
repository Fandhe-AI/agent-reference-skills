---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codeguru-reviewer/service/2019-09-19/codeguru-reviewer-2019-09-19.json
---

# Amazon CodeGuru Reviewer operations (codeguru-reviewer)

## Signature / Usage

Operations of `codeguru-reviewer` (sdkId `CodeGuru Reviewer`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociateRepository`, built from the `smithy.api#http` trait; no values or body.

```http
POST /associations HTTP/1.1
```

## Options / Props

### `AssociateRepository`

- Use to associate an Amazon Web Services CodeCommit repository or a repository managed by Amazon Web Services CodeStar Connections with Amazon CodeGuru Reviewer. When you associate a repository, CodeGuru Reviewer reviews source code changes in the repository's pull requests and provides automatic recommendations. You can view recommendations using the CodeGuru Reviewer console. For more information, see [Recommendations in Amazon CodeGuru Reviewer](https://docs.aws.amazon.com/codeguru/latest/reviewer-ug/recommendations.html) in the Amazon CodeGuru Reviewer User Guide.<br>If you associate a CodeCommit or S3 repository, it must be in the same Amazon Web Services Region and Amazon Web Services account where its CodeGuru Reviewer code reviews are configured.<br>Bitbucket and GitHub Enterprise Server repositories are managed by Amazon Web Services CodeStar Connections to connect to CodeGuru Reviewer. For more information, see [Associate a repository](https://docs.aws.amazon.com/codeguru/latest/reviewer-ug/getting-started-associate-repository.html) in the Amazon CodeGuru Reviewer User Guide.<br>Note:<br>You cannot use the CodeGuru Reviewer SDK or the Amazon Web Services CLI to associate a GitHub repository with Amazon CodeGuru Reviewer. To associate a GitHub repository, use the console. For more information, see [Getting started with CodeGuru Reviewer](https://docs.aws.amazon.com/codeguru/latest/reviewer-ug/getting-started-with-guru.html) in the CodeGuru Reviewer User Guide.
- HTTP: `POST /associations` (success 200)
- CLI: `aws codeguru-reviewer associate-repository`
- boto3: `associate_repository` (client `codeguru-reviewer`)
- IAM actions: `codeguru-reviewer:AssociateRepository`, `codeguru-reviewer:TagResource`

Request (`AssociateRepositoryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Repository` | [Repository](shapes-1.md#repository) | body | yes |  | The repository to associate. |
| `ClientRequestToken` | string | body | no | length 1..64; pattern `^[\w-]+$` | Amazon CodeGuru Reviewer uses this value to prevent the accidental creation of duplicate repository associations if there are failures and retries. |
| `Tags` | map<string, string> | body | no | length 1..50 | An array of key-value pairs used to tag an associated repository. A tag is a custom attribute label with two parts:<br>- A tag key (for example, `CostCenter`, `Environment`, `Project`, or `Secret`). Tag keys are case sensitive.<br>- An optional field known as a tag value (for example, `111122223333`, `Production`, or a team name). Omitting the tag value is the same as using an empty string. Like tag keys, tag values are case sensitive. |
| `KMSKeyDetails` | [KMSKeyDetails](shapes-1.md#kmskeydetails) | body | no |  | A `KMSKeyDetails` object that contains:<br>- The encryption option for this repository association. It is either owned by Amazon Web Services Key Management Service (KMS) (`AWS_OWNED_CMK`) or customer managed (`CUSTOMER_MANAGED_CMK`).<br>- The ID of the Amazon Web Services KMS key that is associated with this repository association. |

Response (`AssociateRepositoryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RepositoryAssociation` | [RepositoryAssociation](shapes-1.md#repositoryassociation) | body |  | Information about the repository association. |
| `Tags` | map<string, string> | body | length 1..50 | An array of key-value pairs used to tag an associated repository. A tag is a custom attribute label with two parts:<br>- A tag key (for example, `CostCenter`, `Environment`, `Project`, or `Secret`). Tag keys are case sensitive.<br>- An optional field known as a tag value (for example, `111122223333`, `Production`, or a team name). Omitting the tag value is the same as using an empty string. Like tag keys, tag values are case sensitive. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `CreateCodeReview`

- Use to create a code review with a [CodeReviewType](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_CodeReviewType.html) of `RepositoryAnalysis`. This type of code review analyzes all code under a specified branch in an associated repository. `PullRequest` code reviews are automatically triggered by a pull request.
- HTTP: `POST /codereviews` (success 200)
- CLI: `aws codeguru-reviewer create-code-review`
- boto3: `create_code_review` (client `codeguru-reviewer`)
- IAM actions: `codeguru-reviewer:CreateCodeReview`

Request (`CreateCodeReviewRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | body | yes | length 1..100; pattern `^[a-zA-Z0-9-_]*$` | The name of the code review. The name of each code review in your Amazon Web Services account must be unique. |
| `RepositoryAssociationArn` | string | body | yes | length 1..1600; pattern `^arn:aws[^:\s]*:codeguru-reviewer:[^:\s]+:[\d]{12}:association:[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The Amazon Resource Name (ARN) of the [RepositoryAssociation](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_RepositoryAssociation.html) object. You can retrieve this ARN by calling [ListRepositoryAssociations](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_ListRepositoryAssociations.html).<br>A code review can only be created on an associated repository. This is the ARN of the associated repository. |
| `Type` | [CodeReviewType](shapes-1.md#codereviewtype) | body | yes |  | The type of code review to create. This is specified using a [CodeReviewType](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_CodeReviewType.html) object. You can create a code review only of type `RepositoryAnalysis`. |
| `ClientRequestToken` | string | body | no | length 1..64; pattern `^[\w-]+$` | Amazon CodeGuru Reviewer uses this value to prevent the accidental creation of duplicate code reviews if there are failures and retries. |

Response (`CreateCodeReviewResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CodeReview` | [CodeReview](shapes-1.md#codereview) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeCodeReview`

- Returns the metadata associated with the code review along with its status.
- HTTP: `GET /codereviews/{CodeReviewArn}` (success 200)
- CLI: `aws codeguru-reviewer describe-code-review`
- boto3: `describe_code_review` (client `codeguru-reviewer`)
- IAM actions: `codeguru-reviewer:DescribeCodeReview`

Request (`DescribeCodeReviewRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CodeReviewArn` | string | uri | yes | length 1..1600; pattern `^arn:aws[^:\s]*:codeguru-reviewer:[^:\s]+:[\d]{12}:[a-z-]+:[\w-]+$` | The Amazon Resource Name (ARN) of the [CodeReview](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_CodeReview.html) object. |

Response (`DescribeCodeReviewResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CodeReview` | [CodeReview](shapes-1.md#codereview) | body |  | Information about the code review. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeRecommendationFeedback`

- Describes the customer feedback for a CodeGuru Reviewer recommendation.
- HTTP: `GET /feedback/{CodeReviewArn}` (success 200)
- CLI: `aws codeguru-reviewer describe-recommendation-feedback`
- boto3: `describe_recommendation_feedback` (client `codeguru-reviewer`)
- IAM actions: `codeguru-reviewer:DescribeRecommendationFeedback`

Request (`DescribeRecommendationFeedbackRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CodeReviewArn` | string | uri | yes | length 1..1600; pattern `^arn:aws[^:\s]*:codeguru-reviewer:[^:\s]+:[\d]{12}:[a-z-]+:[\w-]+$` | The Amazon Resource Name (ARN) of the [CodeReview](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_CodeReview.html) object. |
| `RecommendationId` | string | query `RecommendationId` | yes | length 1..64 | The recommendation ID that can be used to track the provided recommendations and then to collect the feedback. |
| `UserId` | string | query `UserId` | no | length 1..256 | Optional parameter to describe the feedback for a given user. If this is not supplied, it defaults to the user making the request.<br>The `UserId` is an IAM principal that can be specified as an Amazon Web Services account ID or an Amazon Resource Name (ARN). For more information, see [Specifying a Principal](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html#Principal_specifying) in the Amazon Web Services Identity and Access Management User Guide. |

Response (`DescribeRecommendationFeedbackResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RecommendationFeedback` | [RecommendationFeedback](shapes-1.md#recommendationfeedback) | body |  | The recommendation feedback given by the user. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeRepositoryAssociation`

- Returns a [RepositoryAssociation](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_RepositoryAssociation.html) object that contains information about the requested repository association.
- HTTP: `GET /associations/{AssociationArn}` (success 200)
- CLI: `aws codeguru-reviewer describe-repository-association`
- boto3: `describe_repository_association` (client `codeguru-reviewer`)
- IAM actions: `codeguru-reviewer:DescribeRepositoryAssociation`

Request (`DescribeRepositoryAssociationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AssociationArn` | string | uri | yes | length 1..1600; pattern `^arn:aws[^:\s]*:codeguru-reviewer:[^:\s]+:[\d]{12}:association:[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The Amazon Resource Name (ARN) of the [RepositoryAssociation](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_RepositoryAssociation.html) object. You can retrieve this ARN by calling [ListRepositoryAssociations](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_ListRepositoryAssociations.html). |

Response (`DescribeRepositoryAssociationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RepositoryAssociation` | [RepositoryAssociation](shapes-1.md#repositoryassociation) | body |  | Information about the repository association. |
| `Tags` | map<string, string> | body | length 1..50 | An array of key-value pairs used to tag an associated repository. A tag is a custom attribute label with two parts:<br>- A tag key (for example, `CostCenter`, `Environment`, `Project`, or `Secret`). Tag keys are case sensitive.<br>- An optional field known as a tag value (for example, `111122223333`, `Production`, or a team name). Omitting the tag value is the same as using an empty string. Like tag keys, tag values are case sensitive. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DisassociateRepository`

- Removes the association between Amazon CodeGuru Reviewer and a repository.
- HTTP: `DELETE /associations/{AssociationArn}` (success 200)
- CLI: `aws codeguru-reviewer disassociate-repository`
- boto3: `disassociate_repository` (client `codeguru-reviewer`)
- IAM actions: `codeguru-reviewer:DisassociateRepository`

Request (`DisassociateRepositoryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AssociationArn` | string | uri | yes | length 1..1600; pattern `^arn:aws[^:\s]*:codeguru-reviewer:[^:\s]+:[\d]{12}:association:[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The Amazon Resource Name (ARN) of the [RepositoryAssociation](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_RepositoryAssociation.html) object. You can retrieve this ARN by calling [ListRepositoryAssociations](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_ListRepositoryAssociations.html). |

Response (`DisassociateRepositoryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RepositoryAssociation` | [RepositoryAssociation](shapes-1.md#repositoryassociation) | body |  | Information about the disassociated repository. |
| `Tags` | map<string, string> | body | length 1..50 | An array of key-value pairs used to tag an associated repository. A tag is a custom attribute label with two parts:<br>- A tag key (for example, `CostCenter`, `Environment`, `Project`, or `Secret`). Tag keys are case sensitive.<br>- An optional field known as a tag value (for example, `111122223333`, `Production`, or a team name). Omitting the tag value is the same as using an empty string. Like tag keys, tag values are case sensitive. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListCodeReviews`

- Lists all the code reviews that the customer has created in the past 90 days.
- HTTP: `GET /codereviews` (success 200)
- CLI: `aws codeguru-reviewer list-code-reviews`
- boto3: `list_code_reviews` (client `codeguru-reviewer`)
- IAM actions: `codeguru-reviewer:ListCodeReviews`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListCodeReviewsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ProviderTypes` | list<[ProviderType](shapes-1.md#providertype)> | query `ProviderTypes` | no | length 1..3 | List of provider types for filtering that needs to be applied before displaying the result. For example, `providerTypes=[GitHub]` lists code reviews from GitHub. |
| `States` | list<[JobState](shapes-1.md#jobstate)> | query `States` | no | length 1..3 | List of states for filtering that needs to be applied before displaying the result. For example, `states=[Pending]` lists code reviews in the Pending state.<br>The valid code review states are:<br>- `Completed`: The code review is complete.<br>- `Pending`: The code review started and has not completed or failed.<br>- `Failed`: The code review failed.<br>- `Deleting`: The code review is being deleted. |
| `RepositoryNames` | list<string> | query `RepositoryNames` | no | length 1..100 | List of repository names for filtering that needs to be applied before displaying the result. |
| `Type` | [Type](shapes-1.md#type) | query `Type` | yes |  | The type of code reviews to list in the response. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..100 | The maximum number of results that are returned per call. The default is 100. |
| `NextToken` | string | query `NextToken` | no | length 1..2048 | If `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. |

Response (`ListCodeReviewsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CodeReviewSummaries` | list<[CodeReviewSummary](shapes-1.md#codereviewsummary)> | body |  | A list of code reviews that meet the criteria of the request. |
| `NextToken` | string | body | length 1..2048 | Pagination token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRecommendationFeedback`

- Returns a list of [RecommendationFeedbackSummary](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_RecommendationFeedbackSummary.html) objects that contain customer recommendation feedback for all CodeGuru Reviewer users.
- HTTP: `GET /feedback/{CodeReviewArn}/RecommendationFeedback` (success 200)
- CLI: `aws codeguru-reviewer list-recommendation-feedback`
- boto3: `list_recommendation_feedback` (client `codeguru-reviewer`)
- IAM actions: `codeguru-reviewer:ListRecommendationFeedback`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListRecommendationFeedbackRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `NextToken` | no | length 1..2048 | If `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..100 | The maximum number of results that are returned per call. The default is 100. |
| `CodeReviewArn` | string | uri | yes | length 1..1600; pattern `^arn:aws[^:\s]*:codeguru-reviewer:[^:\s]+:[\d]{12}:[a-z-]+:[\w-]+$` | The Amazon Resource Name (ARN) of the [CodeReview](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_CodeReview.html) object. |
| `UserIds` | list<string> | query `UserIds` | no | length 1..100 | An Amazon Web Services user's account ID or Amazon Resource Name (ARN). Use this ID to query the recommendation feedback for a code review from that user.<br>The `UserId` is an IAM principal that can be specified as an Amazon Web Services account ID or an Amazon Resource Name (ARN). For more information, see [Specifying a Principal](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html#Principal_specifying) in the Amazon Web Services Identity and Access Management User Guide. |
| `RecommendationIds` | list<string> | query `RecommendationIds` | no | length 1..100 | Used to query the recommendation feedback for a given recommendation. |

Response (`ListRecommendationFeedbackResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RecommendationFeedbackSummaries` | list<[RecommendationFeedbackSummary](shapes-1.md#recommendationfeedbacksummary)> | body |  | Recommendation feedback summaries corresponding to the code review ARN. |
| `NextToken` | string | body | length 1..2048 | If `nextToken` is returned, there are more results available. The value of `nextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRecommendations`

- Returns the list of all recommendations for a completed code review.
- HTTP: `GET /codereviews/{CodeReviewArn}/Recommendations` (success 200)
- CLI: `aws codeguru-reviewer list-recommendations`
- boto3: `list_recommendations` (client `codeguru-reviewer`)
- IAM actions: `codeguru-reviewer:ListRecommendations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListRecommendationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `NextToken` | no | length 1..2048 | Pagination token. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..300 | The maximum number of results that are returned per call. The default is 100. |
| `CodeReviewArn` | string | uri | yes | length 1..1600; pattern `^arn:aws[^:\s]*:codeguru-reviewer:[^:\s]+:[\d]{12}:[a-z-]+:[\w-]+$` | The Amazon Resource Name (ARN) of the [CodeReview](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_CodeReview.html) object. |

Response (`ListRecommendationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RecommendationSummaries` | list<[RecommendationSummary](shapes-1.md#recommendationsummary)> | body |  | List of recommendations for the requested code review. |
| `NextToken` | string | body | length 1..2048 | Pagination token. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListRepositoryAssociations`

- Returns a list of [RepositoryAssociationSummary](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_RepositoryAssociationSummary.html) objects that contain summary information about a repository association. You can filter the returned list by [ProviderType](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_RepositoryAssociationSummary.html#reviewer-Type-RepositoryAssociationSummary-ProviderType), [Name](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_RepositoryAssociationSummary.html#reviewer-Type-RepositoryAssociationSummary-Name), [State](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_RepositoryAssociationSummary.html#reviewer-Type-RepositoryAssociationSummary-State), and [Owner](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_RepositoryAssociationSummary.html#reviewer-Type-RepositoryAssociationSummary-Owner).
- HTTP: `GET /associations` (success 200)
- CLI: `aws codeguru-reviewer list-repository-associations`
- boto3: `list_repository_associations` (client `codeguru-reviewer`)
- IAM actions: `codeguru-reviewer:ListRepositoryAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `RepositoryAssociationSummaries`, pageSize `MaxResults`

Request (`ListRepositoryAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ProviderTypes` | list<[ProviderType](shapes-1.md#providertype)> | query `ProviderType` | no | length 1..3 | List of provider types to use as a filter. |
| `States` | list<[RepositoryAssociationState](shapes-1.md#repositoryassociationstate)> | query `State` | no | length 1..5 | List of repository association states to use as a filter.<br>The valid repository association states are:<br>- Associated: The repository association is complete.<br>- Associating: CodeGuru Reviewer is:<br>- Setting up pull request notifications. This is required for pull requests to trigger a CodeGuru Reviewer review.<br>Note:<br>If your repository `ProviderType` is `GitHub`, `GitHub Enterprise Server`, or `Bitbucket`, CodeGuru Reviewer creates webhooks in your repository to trigger CodeGuru Reviewer reviews. If you delete these webhooks, reviews of code in your repository cannot be triggered.<br>- Setting up source code access. This is required for CodeGuru Reviewer to securely clone code in your repository.<br>- Failed: The repository failed to associate or disassociate.<br>- Disassociating: CodeGuru Reviewer is removing the repository's pull request notifications and source code access.<br>- Disassociated: CodeGuru Reviewer successfully disassociated the repository. You can create a new association with this repository if you want to review source code in it later. You can control access to code reviews created in anassociated repository with tags after it has been disassociated. For more information, see [Using tags to control access to associated repositories](https://docs.aws.amazon.com/codeguru/latest/reviewer-ug/auth-and-access-control-using-tags.html) in the Amazon CodeGuru Reviewer User Guide. |
| `Names` | list<string> | query `Name` | no | length 1..3 | List of repository names to use as a filter. |
| `Owners` | list<string> | query `Owner` | no | length 1..3 | List of owners to use as a filter. For Amazon Web Services CodeCommit, it is the name of the CodeCommit account that was used to associate the repository. For other repository source providers, such as Bitbucket and GitHub Enterprise Server, this is name of the account that was used to associate the repository. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..100 | The maximum number of repository association results returned by `ListRepositoryAssociations` in paginated output. When this parameter is used, `ListRepositoryAssociations` only returns `maxResults` results in a single page with a `nextToken` response element. The remaining results of the initial request can be seen by sending another `ListRepositoryAssociations` request with the returned `nextToken` value. This value can be between 1 and 100. If this parameter is not used, `ListRepositoryAssociations` returns up to 100 results and a `nextToken` value if applicable. |
| `NextToken` | string | query `NextToken` | no | length 1..2048 | The `nextToken` value returned from a previous paginated `ListRepositoryAssociations` request where `maxResults` was used and the results exceeded the value of that parameter. Pagination continues from the end of the previous results that returned the `nextToken` value.<br>Note:<br>Treat this token as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes. |

Response (`ListRepositoryAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RepositoryAssociationSummaries` | list<[RepositoryAssociationSummary](shapes-1.md#repositoryassociationsummary)> | body |  | A list of repository associations that meet the criteria of the request. |
| `NextToken` | string | body | length 1..2048 | The `nextToken` value to include in a future `ListRecommendations` request. When the results of a `ListRecommendations` request exceed `maxResults`, this value can be used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Returns the list of tags associated with an associated repository resource.
- HTTP: `GET /tags/{resourceArn}` (success 200)
- CLI: `aws codeguru-reviewer list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `codeguru-reviewer`)
- IAM actions: `codeguru-reviewer:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..1600; pattern `^arn:aws[^:\s]*:codeguru-reviewer:[^:\s]+:[\d]{12}:association:[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The Amazon Resource Name (ARN) of the [RepositoryAssociation](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_RepositoryAssociation.html) object. You can retrieve this ARN by calling [ListRepositoryAssociations](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_ListRepositoryAssociations.html). |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | map<string, string> | body | length 1..50 | An array of key-value pairs used to tag an associated repository. A tag is a custom attribute label with two parts:<br>- A tag key (for example, `CostCenter`, `Environment`, `Project`, or `Secret`). Tag keys are case sensitive.<br>- An optional field known as a tag value (for example, `111122223333`, `Production`, or a team name). Omitting the tag value is the same as using an empty string. Like tag keys, tag values are case sensitive. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutRecommendationFeedback`

- Stores customer feedback for a CodeGuru Reviewer recommendation. When this API is called again with different reactions the previous feedback is overwritten.
- HTTP: `PUT /feedback` (success 200)
- CLI: `aws codeguru-reviewer put-recommendation-feedback`
- boto3: `put_recommendation_feedback` (client `codeguru-reviewer`)
- IAM actions: `codeguru-reviewer:PutRecommendationFeedback`

Request (`PutRecommendationFeedbackRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `CodeReviewArn` | string | body | yes | length 1..1600; pattern `^arn:aws[^:\s]*:codeguru-reviewer:[^:\s]+:[\d]{12}:[a-z-]+:[\w-]+$` | The Amazon Resource Name (ARN) of the [CodeReview](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_CodeReview.html) object. |
| `RecommendationId` | string | body | yes | length 1..64 | The recommendation ID that can be used to track the provided recommendations and then to collect the feedback. |
| `Reactions` | list<[Reaction](shapes-1.md#reaction)> | body | yes | length 0..1 | List for storing reactions. Reactions are utf-8 text code for emojis. If you send an empty list it clears all your feedback. |

Response (`PutRecommendationFeedbackResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Adds one or more tags to an associated repository.
- HTTP: `POST /tags/{resourceArn}` (success 200)
- CLI: `aws codeguru-reviewer tag-resource`
- boto3: `tag_resource` (client `codeguru-reviewer`)
- IAM actions: `codeguru-reviewer:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..1600; pattern `^arn:aws[^:\s]*:codeguru-reviewer:[^:\s]+:[\d]{12}:association:[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The Amazon Resource Name (ARN) of the [RepositoryAssociation](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_RepositoryAssociation.html) object. You can retrieve this ARN by calling [ListRepositoryAssociations](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_ListRepositoryAssociations.html). |
| `Tags` | map<string, string> | body | yes | length 1..50 | An array of key-value pairs used to tag an associated repository. A tag is a custom attribute label with two parts:<br>- A tag key (for example, `CostCenter`, `Environment`, `Project`, or `Secret`). Tag keys are case sensitive.<br>- An optional field known as a tag value (for example, `111122223333`, `Production`, or a team name). Omitting the tag value is the same as using an empty string. Like tag keys, tag values are case sensitive. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes a tag from an associated repository.
- HTTP: `DELETE /tags/{resourceArn}` (success 200)
- CLI: `aws codeguru-reviewer untag-resource`
- boto3: `untag_resource` (client `codeguru-reviewer`)
- IAM actions: `codeguru-reviewer:UnTagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..1600; pattern `^arn:aws[^:\s]*:codeguru-reviewer:[^:\s]+:[\d]{12}:association:[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The Amazon Resource Name (ARN) of the [RepositoryAssociation](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_RepositoryAssociation.html) object. You can retrieve this ARN by calling [ListRepositoryAssociations](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_ListRepositoryAssociations.html). |
| `TagKeys` | list<string> | query `tagKeys` | yes | length 1..50 | A list of the keys for each tag you want to remove from an associated repository. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codeguru-reviewer/service/2019-09-19/codeguru-reviewer-2019-09-19.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codeguru-reviewer.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/codeguru-reviewer/2019-09-19/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/codeguru-reviewer/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
