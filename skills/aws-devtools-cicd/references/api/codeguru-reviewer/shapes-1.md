---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codeguru-reviewer/service/2019-09-19/codeguru-reviewer-2019-09-19.json
---

# Amazon CodeGuru Reviewer data types (codeguru-reviewer)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `codeguru-reviewer`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codeguru-reviewer/service/2019-09-19/codeguru-reviewer-2019-09-19.json#L984-L996 (shape `AccessDeniedException`, lines 984-996 of the model file, verbatim):

```json
    "com.amazonaws.codegurureviewer#AccessDeniedException": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "com.amazonaws.codegurureviewer#ErrorMessage"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>You do not have sufficient access to perform this action.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 403
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AnalysisType

- Kind: enum

| Value | Description |
|---|---|
| `Security` |  |
| `CodeQuality` |  |

### BranchDiffSourceCodeType

- Kind: structure
- A type of [SourceCodeType](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_SourceCodeType) that specifies a code diff between a source and destination branch in an associated repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceBranchName` | string | yes | length 1..256 | The source branch for a diff in an associated repository. |
| `DestinationBranchName` | string | yes | length 1..256 | The destination branch for a diff in an associated repository. |

### CodeArtifacts

- Kind: structure
- Code artifacts are source code artifacts and build artifacts used in a repository analysis or a pull request review.<br>- Source code artifacts are source code files in a Git repository that are compressed into a .zip file.<br>- Build artifacts are .jar or .class files that are compressed in a .zip file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceCodeArtifactsObjectKey` | string | yes | length 1..1024; pattern `^\S(.*\S)?$` | The S3 object key for a source code .zip file. This is required for all code reviews. |
| `BuildArtifactsObjectKey` | string | no | length 1..1024; pattern `^\S(.*\S)?$` | The S3 object key for a build artifacts .zip file that contains .jar or .class files. This is required for a code review with security analysis. For more information, see [Create code reviews with GitHub Actions](https://docs.aws.amazon.com/codeguru/latest/reviewer-ug/working-with-cicd.html) in the Amazon CodeGuru Reviewer User Guide. |

### CodeCommitRepository

- Kind: structure
- Information about an Amazon Web Services CodeCommit repository. The CodeCommit repository must be in the same Amazon Web Services Region and Amazon Web Services account where its CodeGuru Reviewer code reviews are configured.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..100; pattern `^\S[\w.-]*$` | The name of the Amazon Web Services CodeCommit repository. For more information, see [repositoryName](https://docs.aws.amazon.com/codecommit/latest/APIReference/API_GetRepository.html#CodeCommit-GetRepository-request-repositoryName) in the Amazon Web Services CodeCommit API Reference. |

### CodeReview

- Kind: structure
- Information about a code review. A code review belongs to the associated repository that contains the reviewed code.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..100; pattern `^\S[\w.-]*$` | The name of the code review. |
| `CodeReviewArn` | string | no | length 1..1600; pattern `^arn:aws[^:\s]*:codeguru-reviewer:[^:\s]+:[\d]{12}:[a-z-]+:[\w-]+$` | The Amazon Resource Name (ARN) of the [CodeReview](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_CodeReview.html) object. |
| `RepositoryName` | string | no | length 1..100; pattern `^\S[\w.-]*$` | The name of the repository. |
| `Owner` | string | no | length 1..100; pattern `^\S(.*\S)?$` | The owner of the repository. For an Amazon Web Services CodeCommit repository, this is the Amazon Web Services account ID of the account that owns the repository. For a GitHub, GitHub Enterprise Server, or Bitbucket repository, this is the username for the account that owns the repository. For an S3 repository, it can be the username or Amazon Web Services account ID. |
| `ProviderType` | [ProviderType](shapes-1.md#providertype) | no |  | The type of repository that contains the reviewed code (for example, GitHub or Bitbucket). |
| `State` | [JobState](shapes-1.md#jobstate) | no |  | The valid code review states are:<br>- `Completed`: The code review is complete.<br>- `Pending`: The code review started and has not completed or failed.<br>- `Failed`: The code review failed.<br>- `Deleting`: The code review is being deleted. |
| `StateReason` | string | no | length 0..256 | The reason for the state of the code review. |
| `CreatedTimeStamp` | timestamp | no |  | The time, in milliseconds since the epoch, when the code review was created. |
| `LastUpdatedTimeStamp` | timestamp | no |  | The time, in milliseconds since the epoch, when the code review was last updated. |
| `Type` | [Type](shapes-1.md#type) | no |  | The type of code review. |
| `PullRequestId` | string | no | length 1..64 | The pull request ID for the code review. |
| `SourceCodeType` | [SourceCodeType](shapes-1.md#sourcecodetype) | no |  | The type of the source code for the code review. |
| `AssociationArn` | string | no | length 1..1600; pattern `^arn:aws[^:\s]*:codeguru-reviewer:[^:\s]+:[\d]{12}:association:[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The Amazon Resource Name (ARN) of the [RepositoryAssociation](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_RepositoryAssociation.html) that contains the reviewed source code. You can retrieve associated repository ARNs by calling [ListRepositoryAssociations](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_ListRepositoryAssociations.html). |
| `Metrics` | [Metrics](shapes-1.md#metrics) | no |  | The statistics from the code review. |
| `AnalysisTypes` | list<[AnalysisType](shapes-1.md#analysistype)> | no |  | The types of analysis performed during a repository analysis or a pull request review. You can specify either `Security`, `CodeQuality`, or both. |
| `ConfigFileState` | [ConfigFileState](shapes-1.md#configfilestate) | no |  | The state of the `aws-codeguru-reviewer.yml` configuration file that allows the configuration of the CodeGuru Reviewer analysis. The file either exists, doesn't exist, or exists with errors at the root directory of your repository. |

### CodeReviewSummary

- Kind: structure
- Information about the summary of the code review.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..100; pattern `^\S[\w.-]*$` | The name of the code review. |
| `CodeReviewArn` | string | no | length 1..1600; pattern `^arn:aws[^:\s]*:codeguru-reviewer:[^:\s]+:[\d]{12}:[a-z-]+:[\w-]+$` | The Amazon Resource Name (ARN) of the [CodeReview](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_CodeReview.html) object. |
| `RepositoryName` | string | no | length 1..100; pattern `^\S[\w.-]*$` | The name of the repository. |
| `Owner` | string | no | length 1..100; pattern `^\S(.*\S)?$` | The owner of the repository. For an Amazon Web Services CodeCommit repository, this is the Amazon Web Services account ID of the account that owns the repository. For a GitHub, GitHub Enterprise Server, or Bitbucket repository, this is the username for the account that owns the repository. For an S3 repository, it can be the username or Amazon Web Services account ID. |
| `ProviderType` | [ProviderType](shapes-1.md#providertype) | no |  | The provider type of the repository association. |
| `State` | [JobState](shapes-1.md#jobstate) | no |  | The state of the code review.<br>The valid code review states are:<br>- `Completed`: The code review is complete.<br>- `Pending`: The code review started and has not completed or failed.<br>- `Failed`: The code review failed.<br>- `Deleting`: The code review is being deleted. |
| `CreatedTimeStamp` | timestamp | no |  | The time, in milliseconds since the epoch, when the code review was created. |
| `LastUpdatedTimeStamp` | timestamp | no |  | The time, in milliseconds since the epoch, when the code review was last updated. |
| `Type` | [Type](shapes-1.md#type) | no |  | The type of the code review. |
| `PullRequestId` | string | no | length 1..64 | The pull request ID for the code review. |
| `MetricsSummary` | [MetricsSummary](shapes-1.md#metricssummary) | no |  | The statistics from the code review. |
| `SourceCodeType` | [SourceCodeType](shapes-1.md#sourcecodetype) | no |  |  |

### CodeReviewType

- Kind: structure
- The type of a code review. There are two code review types:<br>- `PullRequest` - A code review that is automatically triggered by a pull request on an associated repository.<br>- `RepositoryAnalysis` - A code review that analyzes all code under a specified branch in an associated repository. The associated repository is specified using its ARN in [CreateCodeReview](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_CreateCodeReview).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RepositoryAnalysis` | [RepositoryAnalysis](shapes-1.md#repositoryanalysis) | yes |  | A code review that analyzes all code under a specified branch in an associated repository. The associated repository is specified using its ARN in [CreateCodeReview](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_CreateCodeReview). |
| `AnalysisTypes` | list<[AnalysisType](shapes-1.md#analysistype)> | no |  | They types of analysis performed during a repository analysis or a pull request review. You can specify either `Security`, `CodeQuality`, or both. |

### CommitDiffSourceCodeType

- Kind: structure
- A type of [SourceCodeType](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_SourceCodeType) that specifies the commit diff for a pull request on an associated repository. The `SourceCommit` and `DestinationCommit` fields are required to do a pull request code review.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SourceCommit` | string | no | length 6..64 | The SHA of the source commit used to generate a commit diff. This field is required for a pull request code review. |
| `DestinationCommit` | string | no | length 6..64 | The SHA of the destination commit used to generate a commit diff. This field is required for a pull request code review. |
| `MergeBaseCommit` | string | no | length 6..64 | The SHA of the merge base of a commit. |

### ConfigFileState

- Kind: enum

| Value | Description |
|---|---|
| `Present` |  |
| `Absent` |  |
| `PresentWithErrors` |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The requested operation would cause a conflict with the current state of a service resource associated with the request. Resolve the conflict before retrying this request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### EncryptionOption

- Kind: enum

| Value | Description |
|---|---|
| `AWS_OWNED_CMK` |  |
| `CUSTOMER_MANAGED_CMK` |  |

### EventInfo

- Kind: structure
- Information about an event. The event might be a push, pull request, scheduled request, or another type of event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1..32; pattern `^[ \-A-Z_a-z]+$` | The name of the event. The possible names are `pull_request`, `workflow_dispatch`, `schedule`, and `push` |
| `State` | string | no | length 1..32; pattern `^[ \-A-Z_a-z]+$` | The state of an event. The state might be open, closed, or another state. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The server encountered an internal error and is unable to complete the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### JobState

- Kind: enum

| Value | Description |
|---|---|
| `Completed` |  |
| `Pending` |  |
| `Failed` |  |
| `Deleting` |  |

### KMSKeyDetails

- Kind: structure
- An object that contains:<br>- The encryption option for a repository association. It is either owned by Amazon Web Services Key Management Service (KMS) (`AWS_OWNED_CMK`) or customer managed (`CUSTOMER_MANAGED_CMK`).<br>- The ID of the Amazon Web Services KMS key that is associated with a repository association.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KMSKeyId` | string | no | length 1..2048; pattern `^[a-zA-Z0-9-]+$` | The ID of the Amazon Web Services KMS key that is associated with a repository association. |
| `EncryptionOption` | [EncryptionOption](shapes-1.md#encryptionoption) | no |  | The encryption option for a repository association. It is either owned by Amazon Web Services Key Management Service (KMS) (`AWS_OWNED_CMK`) or customer managed (`CUSTOMER_MANAGED_CMK`). |

### Metrics

- Kind: structure
- Information about the statistics from the code review.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MeteredLinesOfCodeCount` | long | no |  | `MeteredLinesOfCodeCount` is the number of lines of code in the repository where the code review happened. This does not include non-code lines such as comments and blank lines. |
| `SuppressedLinesOfCodeCount` | long | no |  | `SuppressedLinesOfCodeCount` is the number of lines of code in the repository where the code review happened that CodeGuru Reviewer did not analyze. The lines suppressed in the analysis is based on the `excludeFiles` variable in the `aws-codeguru-reviewer.yml` file. This number does not include non-code lines such as comments and blank lines. |
| `FindingsCount` | long | no |  | Total number of recommendations found in the code review. |

### MetricsSummary

- Kind: structure
- Information about metrics summaries.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MeteredLinesOfCodeCount` | long | no |  | Lines of code metered in the code review. For the initial code review pull request and all subsequent revisions, this includes all lines of code in the files added to the pull request. In subsequent revisions, for files that already existed in the pull request, this includes only the changed lines of code. In both cases, this does not include non-code lines such as comments and import statements. For example, if you submit a pull request containing 5 files, each with 500 lines of code, and in a subsequent revision you added a new file with 200 lines of code, and also modified a total of 25 lines across the initial 5 files, `MeteredLinesOfCodeCount` includes the first 5 files (5 \* 500 = 2,500 lines), the new file (200 lines) and the 25 changed lines of code for a total of 2,725 lines of code. |
| `SuppressedLinesOfCodeCount` | long | no |  | Lines of code suppressed in the code review based on the `excludeFiles` element in the `aws-codeguru-reviewer.yml` file. For full repository analyses, this number includes all lines of code in the files that are suppressed. For pull requests, this number only includes the changed lines of code that are suppressed. In both cases, this number does not include non-code lines such as comments and import statements. For example, if you initiate a full repository analysis on a repository containing 5 files, each file with 100 lines of code, and 2 files are listed as excluded in the `aws-codeguru-reviewer.yml` file, then `SuppressedLinesOfCodeCount` returns 200 (2 \* 100) as the total number of lines of code suppressed. However, if you submit a pull request for the same repository, then `SuppressedLinesOfCodeCount` only includes the lines in the 2 files that changed. If only 1 of the 2 files changed in the pull request, then `SuppressedLinesOfCodeCount` returns 100 (1 \* 100) as the total number of lines of code suppressed. |
| `FindingsCount` | long | no |  | Total number of recommendations found in the code review. |

### NotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource specified in the request was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ProviderType

- Kind: enum

| Value | Description |
|---|---|
| `CodeCommit` |  |
| `GitHub` |  |
| `Bitbucket` |  |
| `GitHubEnterpriseServer` |  |
| `S3Bucket` |  |

### Reaction

- Kind: enum

| Value | Description |
|---|---|
| `ThumbsUp` |  |
| `ThumbsDown` |  |

### RecommendationCategory

- Kind: enum

| Value | Description |
|---|---|
| `AWSBestPractices` |  |
| `AWSCloudFormationIssues` |  |
| `DuplicateCode` |  |
| `CodeMaintenanceIssues` |  |
| `ConcurrencyIssues` |  |
| `InputValidations` |  |
| `PythonBestPractices` |  |
| `JavaBestPractices` |  |
| `ResourceLeaks` |  |
| `SecurityIssues` |  |
| `CodeInconsistencies` |  |

### RecommendationFeedback

- Kind: structure
- Information about the recommendation feedback.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CodeReviewArn` | string | no | length 1..1600; pattern `^arn:aws[^:\s]*:codeguru-reviewer:[^:\s]+:[\d]{12}:[a-z-]+:[\w-]+$` | The Amazon Resource Name (ARN) of the [CodeReview](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_CodeReview.html) object. |
| `RecommendationId` | string | no | length 1..64 | The recommendation ID that can be used to track the provided recommendations. Later on it can be used to collect the feedback. |
| `Reactions` | list<[Reaction](shapes-1.md#reaction)> | no | length 0..1 | List for storing reactions. Reactions are utf-8 text code for emojis. You can send an empty list to clear off all your feedback. |
| `UserId` | string | no | length 1..256 | The ID of the user that made the API call.<br>The `UserId` is an IAM principal that can be specified as an Amazon Web Services account ID or an Amazon Resource Name (ARN). For more information, see [Specifying a Principal](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html#Principal_specifying) in the Amazon Web Services Identity and Access Management User Guide. |
| `CreatedTimeStamp` | timestamp | no |  | The time at which the feedback was created. |
| `LastUpdatedTimeStamp` | timestamp | no |  | The time at which the feedback was last updated. |

### RecommendationFeedbackSummary

- Kind: structure
- Information about recommendation feedback summaries.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RecommendationId` | string | no | length 1..64 | The recommendation ID that can be used to track the provided recommendations. Later on it can be used to collect the feedback. |
| `Reactions` | list<[Reaction](shapes-1.md#reaction)> | no | length 0..1 | List for storing reactions. Reactions are utf-8 text code for emojis. |
| `UserId` | string | no | length 1..256 | The ID of the user that gave the feedback.<br>The `UserId` is an IAM principal that can be specified as an Amazon Web Services account ID or an Amazon Resource Name (ARN). For more information, see [Specifying a Principal](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html#Principal_specifying) in the Amazon Web Services Identity and Access Management User Guide. |

### RecommendationSummary

- Kind: structure
- Information about recommendations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilePath` | string | no | length 1..1024 | Name of the file on which a recommendation is provided. |
| `RecommendationId` | string | no | length 1..64 | The recommendation ID that can be used to track the provided recommendations. Later on it can be used to collect the feedback. |
| `StartLine` | integer | no |  | Start line from where the recommendation is applicable in the source commit or source branch. |
| `EndLine` | integer | no |  | Last line where the recommendation is applicable in the source commit or source branch. For a single line comment the start line and end line values are the same. |
| `Description` | string | no | length 1..5000 | A description of the recommendation generated by CodeGuru Reviewer for the lines of code between the start line and the end line. |
| `RecommendationCategory` | [RecommendationCategory](shapes-1.md#recommendationcategory) | no |  | The type of a recommendation. |
| `RuleMetadata` | [RuleMetadata](shapes-1.md#rulemetadata) | no |  | Metadata about a rule. Rule metadata includes an ID, a name, a list of tags, and a short and long description. CodeGuru Reviewer uses rules to analyze code. A rule's recommendation is included in analysis results if code is detected that violates the rule. |
| `Severity` | [Severity](shapes-1.md#severity) | no |  | The severity of the issue in the code that generated this recommendation. |

### Repository

- Kind: structure
- Information about an associated Amazon Web Services CodeCommit repository or an associated repository that is managed by Amazon Web Services CodeStar Connections (for example, Bitbucket). This `Repository` object is not used if your source code is in an associated GitHub repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CodeCommit` | [CodeCommitRepository](shapes-1.md#codecommitrepository) | no |  | Information about an Amazon Web Services CodeCommit repository. |
| `Bitbucket` | [ThirdPartySourceRepository](shapes-1.md#thirdpartysourcerepository) | no |  | Information about a Bitbucket repository. |
| `GitHubEnterpriseServer` | [ThirdPartySourceRepository](shapes-1.md#thirdpartysourcerepository) | no |  | Information about a GitHub Enterprise Server repository. |
| `S3Bucket` | [S3Repository](shapes-1.md#s3repository) | no |  |  |

### RepositoryAnalysis

- Kind: structure
- A code review type that analyzes all code under a specified branch in an associated repository. The associated repository is specified using its ARN when you call [CreateCodeReview](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_CreateCodeReview).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RepositoryHead` | [RepositoryHeadSourceCodeType](shapes-1.md#repositoryheadsourcecodetype) | no |  | A [SourceCodeType](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_SourceCodeType) that specifies the tip of a branch in an associated repository. |
| `SourceCodeType` | [SourceCodeType](shapes-1.md#sourcecodetype) | no |  |  |

### RepositoryAssociation

- Kind: structure
- Information about a repository association. The [DescribeRepositoryAssociation](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_DescribeRepositoryAssociation.html) operation returns a `RepositoryAssociation` object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationId` | string | no | length 1..64 | The ID of the repository association. |
| `AssociationArn` | string | no | length 1..1600; pattern `^arn:aws[^:\s]*:codeguru-reviewer:[^:\s]+:[\d]{12}:[a-z-]+:[\w-]+$` | The Amazon Resource Name (ARN) identifying the repository association. |
| `ConnectionArn` | string | no | length 0..256; pattern `^arn:aws(-[\w]+)*:.+:.+:[0-9]{12}:.+$` | The Amazon Resource Name (ARN) of an Amazon Web Services CodeStar Connections connection. Its format is `arn:aws:codestar-connections:region-id:aws-account_id:connection/connection-id`. For more information, see [Connection](https://docs.aws.amazon.com/codestar-connections/latest/APIReference/API_Connection.html) in the Amazon Web Services CodeStar Connections API Reference. |
| `Name` | string | no | length 1..100; pattern `^\S[\w.-]*$` | The name of the repository. |
| `Owner` | string | no | length 1..100; pattern `^\S(.*\S)?$` | The owner of the repository. For an Amazon Web Services CodeCommit repository, this is the Amazon Web Services account ID of the account that owns the repository. For a GitHub, GitHub Enterprise Server, or Bitbucket repository, this is the username for the account that owns the repository. For an S3 repository, it can be the username or Amazon Web Services account ID. |
| `ProviderType` | [ProviderType](shapes-1.md#providertype) | no |  | The provider type of the repository association. |
| `State` | [RepositoryAssociationState](shapes-1.md#repositoryassociationstate) | no |  | The state of the repository association.<br>The valid repository association states are:<br>- Associated: The repository association is complete.<br>- Associating: CodeGuru Reviewer is:<br>- Setting up pull request notifications. This is required for pull requests to trigger a CodeGuru Reviewer review.<br>Note:<br>If your repository `ProviderType` is `GitHub`, `GitHub Enterprise Server`, or `Bitbucket`, CodeGuru Reviewer creates webhooks in your repository to trigger CodeGuru Reviewer reviews. If you delete these webhooks, reviews of code in your repository cannot be triggered.<br>- Setting up source code access. This is required for CodeGuru Reviewer to securely clone code in your repository.<br>- Failed: The repository failed to associate or disassociate.<br>- Disassociating: CodeGuru Reviewer is removing the repository's pull request notifications and source code access.<br>- Disassociated: CodeGuru Reviewer successfully disassociated the repository. You can create a new association with this repository if you want to review source code in it later. You can control access to code reviews created in anassociated repository with tags after it has been disassociated. For more information, see [Using tags to control access to associated repositories](https://docs.aws.amazon.com/codeguru/latest/reviewer-ug/auth-and-access-control-using-tags.html) in the Amazon CodeGuru Reviewer User Guide. |
| `StateReason` | string | no | length 0..256 | A description of why the repository association is in the current state. |
| `LastUpdatedTimeStamp` | timestamp | no |  | The time, in milliseconds since the epoch, when the repository association was last updated. |
| `CreatedTimeStamp` | timestamp | no |  | The time, in milliseconds since the epoch, when the repository association was created. |
| `KMSKeyDetails` | [KMSKeyDetails](shapes-1.md#kmskeydetails) | no |  | A `KMSKeyDetails` object that contains:<br>- The encryption option for this repository association. It is either owned by Amazon Web Services Key Management Service (KMS) (`AWS_OWNED_CMK`) or customer managed (`CUSTOMER_MANAGED_CMK`).<br>- The ID of the Amazon Web Services KMS key that is associated with this repository association. |
| `S3RepositoryDetails` | [S3RepositoryDetails](shapes-1.md#s3repositorydetails) | no |  |  |

### RepositoryAssociationState

- Kind: enum

| Value | Description |
|---|---|
| `Associated` |  |
| `Associating` |  |
| `Failed` |  |
| `Disassociating` |  |
| `Disassociated` |  |

### RepositoryAssociationSummary

- Kind: structure
- Summary information about a repository association. The [ListRepositoryAssociations](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_ListRepositoryAssociations.html) operation returns a list of `RepositoryAssociationSummary` objects.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssociationArn` | string | no | length 1..1600; pattern `^arn:aws[^:\s]*:codeguru-reviewer:[^:\s]+:[\d]{12}:[a-z-]+:[\w-]+$` | The Amazon Resource Name (ARN) of the [RepositoryAssociation](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_RepositoryAssociation.html) object. You can retrieve this ARN by calling [ListRepositoryAssociations](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_ListRepositoryAssociations.html). |
| `ConnectionArn` | string | no | length 0..256; pattern `^arn:aws(-[\w]+)*:.+:.+:[0-9]{12}:.+$` | The Amazon Resource Name (ARN) of an Amazon Web Services CodeStar Connections connection. Its format is `arn:aws:codestar-connections:region-id:aws-account_id:connection/connection-id`. For more information, see [Connection](https://docs.aws.amazon.com/codestar-connections/latest/APIReference/API_Connection.html) in the Amazon Web Services CodeStar Connections API Reference. |
| `LastUpdatedTimeStamp` | timestamp | no |  | The time, in milliseconds since the epoch, since the repository association was last updated. |
| `AssociationId` | string | no | length 1..64 | The repository association ID. |
| `Name` | string | no | length 1..100; pattern `^\S[\w.-]*$` | The name of the repository association. |
| `Owner` | string | no | length 1..100; pattern `^\S(.*\S)?$` | The owner of the repository. For an Amazon Web Services CodeCommit repository, this is the Amazon Web Services account ID of the account that owns the repository. For a GitHub, GitHub Enterprise Server, or Bitbucket repository, this is the username for the account that owns the repository. For an S3 repository, it can be the username or Amazon Web Services account ID. |
| `ProviderType` | [ProviderType](shapes-1.md#providertype) | no |  | The provider type of the repository association. |
| `State` | [RepositoryAssociationState](shapes-1.md#repositoryassociationstate) | no |  | The state of the repository association.<br>The valid repository association states are:<br>- Associated: The repository association is complete.<br>- Associating: CodeGuru Reviewer is:<br>- Setting up pull request notifications. This is required for pull requests to trigger a CodeGuru Reviewer review.<br>Note:<br>If your repository `ProviderType` is `GitHub`, `GitHub Enterprise Server`, or `Bitbucket`, CodeGuru Reviewer creates webhooks in your repository to trigger CodeGuru Reviewer reviews. If you delete these webhooks, reviews of code in your repository cannot be triggered.<br>- Setting up source code access. This is required for CodeGuru Reviewer to securely clone code in your repository.<br>- Failed: The repository failed to associate or disassociate.<br>- Disassociating: CodeGuru Reviewer is removing the repository's pull request notifications and source code access.<br>- Disassociated: CodeGuru Reviewer successfully disassociated the repository. You can create a new association with this repository if you want to review source code in it later. You can control access to code reviews created in anassociated repository with tags after it has been disassociated. For more information, see [Using tags to control access to associated repositories](https://docs.aws.amazon.com/codeguru/latest/reviewer-ug/auth-and-access-control-using-tags.html) in the Amazon CodeGuru Reviewer User Guide. |

### RepositoryHeadSourceCodeType

- Kind: structure
- A [SourceCodeType](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_SourceCodeType) that specifies the tip of a branch in an associated repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BranchName` | string | yes | length 1..256 | The name of the branch in an associated repository. The `RepositoryHeadSourceCodeType` specifies the tip of this branch. |

### RequestMetadata

- Kind: structure
- Metadata that is associated with a code review. This applies to both pull request and repository analysis code reviews.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RequestId` | string | no | length 1..64 | The ID of the request. This is required for a pull request code review. |
| `Requester` | string | no | length 1..100; pattern `^\S(.*\S)?$` | An identifier, such as a name or account ID, that is associated with the requester. The `Requester` is used to capture the `author/actor` name of the event request. |
| `EventInfo` | [EventInfo](shapes-1.md#eventinfo) | no |  | Information about the event associated with a code review. |
| `VendorName` | [VendorName](shapes-1.md#vendorname) | no |  | The name of the repository vendor used to upload code to an S3 bucket for a CI/CD code review. For example, if code and artifacts are uploaded to an S3 bucket for a CI/CD code review by GitHub scripts from a GitHub repository, then the repository association's `ProviderType` is `S3Bucket` and the CI/CD repository vendor name is GitHub. For more information, see the definition for `ProviderType` in [RepositoryAssociation](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_RepositoryAssociation.html). |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The resource specified in the request was not found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### RuleMetadata

- Kind: structure
- Metadata about a rule. Rule metadata includes an ID, a name, a list of tags, and a short and long description. CodeGuru Reviewer uses rules to analyze code. A rule's recommendation is included in analysis results if code is detected that violates the rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RuleId` | string | no | length 1..64; pattern `^\S+\/[a-zA-Z0-9-]+@v\d+\.\d+$` | The ID of the rule. |
| `RuleName` | string | no | length 1..100; pattern `^\S(.*\S)?$` | The name of the rule. |
| `ShortDescription` | string | no | length 1..200; pattern `^\S(.*\S)?$` | A short description of the rule. |
| `LongDescription` | string | no | length 1..1000; pattern `^\S(.*\S)?$` | A long description of the rule. |
| `RuleTags` | list<string> | no | length 1..20 | Tags that are associated with the rule. |

### S3BucketRepository

- Kind: structure
- Information about an associated repository in an S3 bucket. The associated repository contains a source code .zip file and a build artifacts .zip file that contains .jar or .class files.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..100; pattern `^\S[\w.-]*$` | The name of the repository when the `ProviderType` is `S3Bucket`. |
| `Details` | [S3RepositoryDetails](shapes-1.md#s3repositorydetails) | no |  | An `S3RepositoryDetails` object that specifies the name of an S3 bucket and a `CodeArtifacts` object. The `CodeArtifacts` object includes the S3 object keys for a source code .zip file and for a build artifacts .zip file. |

### S3Repository

- Kind: structure
- Information about a repository in an S3 bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..100; pattern `^\S[\w.-]*$` | The name of the repository in the S3 bucket. |
| `BucketName` | string | yes | length 3..63; pattern `^\S(.*\S)?$` | The name of the S3 bucket used for associating a new S3 repository. It must begin with `codeguru-reviewer-`. |

### S3RepositoryDetails

- Kind: structure
- Specifies the name of an S3 bucket and a `CodeArtifacts` object that contains the S3 object keys for a source code .zip file and for a build artifacts .zip file that contains .jar or .class files.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BucketName` | string | no | length 3..63; pattern `^\S(.*\S)?$` | The name of the S3 bucket used for associating a new S3 repository. It must begin with `codeguru-reviewer-`. |
| `CodeArtifacts` | [CodeArtifacts](shapes-1.md#codeartifacts) | no |  | A `CodeArtifacts` object. The `CodeArtifacts` object includes the S3 object key for a source code .zip file and for a build artifacts .zip file that contains .jar or .class files. |

### Severity

- Kind: enum

| Value | Description |
|---|---|
| `Info` |  |
| `Low` |  |
| `Medium` |  |
| `High` |  |
| `Critical` |  |

### SourceCodeType

- Kind: structure
- Specifies the source code that is analyzed in a code review.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CommitDiff` | [CommitDiffSourceCodeType](shapes-1.md#commitdiffsourcecodetype) | no |  | A [SourceCodeType](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_SourceCodeType) that specifies a commit diff created by a pull request on an associated repository. |
| `RepositoryHead` | [RepositoryHeadSourceCodeType](shapes-1.md#repositoryheadsourcecodetype) | no |  |  |
| `BranchDiff` | [BranchDiffSourceCodeType](shapes-1.md#branchdiffsourcecodetype) | no |  | A type of [SourceCodeType](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_SourceCodeType) that specifies a source branch name and a destination branch name in an associated repository. |
| `S3BucketRepository` | [S3BucketRepository](shapes-1.md#s3bucketrepository) | no |  | Information about an associated repository in an S3 bucket that includes its name and an `S3RepositoryDetails` object. The `S3RepositoryDetails` object includes the name of an S3 bucket, an S3 key for a source code .zip file, and an S3 key for a build artifacts .zip file. `S3BucketRepository` is required in [SourceCodeType](https://docs.aws.amazon.com/codeguru/latest/reviewer-api/API_SourceCodeType) for `S3BucketRepository` based code reviews. |
| `RequestMetadata` | [RequestMetadata](shapes-1.md#requestmetadata) | no |  | Metadata that is associated with a code review. This applies to any type of code review supported by CodeGuru Reviewer. The `RequestMetadaa` field captures any event metadata. For example, it might capture metadata associated with an event trigger, such as a push or a pull request. |

### ThirdPartySourceRepository

- Kind: structure
- Information about a third-party source repository connected to CodeGuru Reviewer.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..100; pattern `^\S[\w.-]*$` | The name of the third party source repository. |
| `ConnectionArn` | string | yes | length 0..256; pattern `^arn:aws(-[\w]+)*:.+:.+:[0-9]{12}:.+$` | The Amazon Resource Name (ARN) of an Amazon Web Services CodeStar Connections connection. Its format is `arn:aws:codestar-connections:region-id:aws-account_id:connection/connection-id`. For more information, see [Connection](https://docs.aws.amazon.com/codestar-connections/latest/APIReference/API_Connection.html) in the Amazon Web Services CodeStar Connections API Reference. |
| `Owner` | string | yes | length 1..100; pattern `^\S(.*\S)?$` | The owner of the repository. For a GitHub, GitHub Enterprise, or Bitbucket repository, this is the username for the account that owns the repository. For an S3 repository, this can be the username or Amazon Web Services account ID |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Type

- Kind: enum

| Value | Description |
|---|---|
| `PullRequest` |  |
| `RepositoryAnalysis` |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the specified constraints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### VendorName

- Kind: enum

| Value | Description |
|---|---|
| `GitHub` |  |
| `GitLab` |  |
| `NativeS3` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codeguru-reviewer/service/2019-09-19/codeguru-reviewer-2019-09-19.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
