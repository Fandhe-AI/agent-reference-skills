---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codecommit/service/2015-04-13/codecommit-2015-04-13.json
---

# AWS CodeCommit operations (codecommit) (part 2/2)

## Signature / Usage

Operations of `codecommit` (sdkId `CodeCommit`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `MergePullRequestBySquash`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: CodeCommit_20150413.MergePullRequestBySquash
```

## Options / Props

### `MergePullRequestBySquash`

- Attempts to merge the source commit of a pull request into the specified destination branch for that pull request at the specified commit using the squash merge strategy. If the merge is successful, it closes the pull request.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.MergePullRequestBySquash`
- CLI: `aws codecommit merge-pull-request-by-squash`
- boto3: `merge_pull_request_by_squash` (client `codecommit`)
- IAM actions: `codecommit:MergePullRequestBySquash`

Request (`MergePullRequestBySquashInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pullRequestId` | string | yes |  | The system-generated ID of the pull request. To get this ID, use ListPullRequests. |
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository where the pull request was created. |
| `sourceCommitId` | string | no |  | The full commit ID of the original or updated commit in the pull request source branch. Pass this value if you want an exception thrown if the current commit ID of the tip of the source branch does not match this commit ID. |
| `conflictDetailLevel` | [ConflictDetailLevelTypeEnum](shapes-1.md#conflictdetailleveltypeenum) | no |  | The level of conflict detail to use. If unspecified, the default FILE_LEVEL is used, which returns a not-mergeable result if the same file has differences in both branches. If LINE_LEVEL is specified, a conflict is considered not mergeable if the same file in both branches has differences on the same line. |
| `conflictResolutionStrategy` | [ConflictResolutionStrategyTypeEnum](shapes-1.md#conflictresolutionstrategytypeenum) | no |  | Specifies which branch to use when resolving conflicts, or whether to attempt automatically merging two versions of a file. The default is NONE, which requires any conflicts to be resolved manually before the merge operation is successful. |
| `commitMessage` | string | no |  | The commit message to include in the commit information for the merge. |
| `authorName` | string | no |  | The name of the author who created the commit. This information is used as both the author and committer for the commit. |
| `email` | string | no |  | The email address of the person merging the branches. This information is used in the commit information for the merge. |
| `keepEmptyFolders` | boolean | no | model default `false` | If the commit contains deletions, whether to keep a folder or folder structure if the changes leave the folders empty. If true, a .gitkeep file is created for empty folders. The default is false. |
| `conflictResolution` | [ConflictResolution](shapes-2.md#conflictresolution) | no |  | If AUTOMERGE is the conflict resolution strategy, a list of inputs to use when resolving conflicts during a merge. |

Response (`MergePullRequestBySquashOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `pullRequest` | [PullRequest](shapes-2.md#pullrequest) |  |  |

Errors: [`CommitMessageLengthExceededException`](shapes-1.md#commitmessagelengthexceededexception), [`ConcurrentReferenceUpdateException`](shapes-1.md#concurrentreferenceupdateexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`FileContentSizeLimitExceededException`](shapes-1.md#filecontentsizelimitexceededexception), [`FolderContentSizeLimitExceededException`](shapes-1.md#foldercontentsizelimitexceededexception), [`InvalidCommitIdException`](shapes-1.md#invalidcommitidexception), [`InvalidConflictDetailLevelException`](shapes-1.md#invalidconflictdetaillevelexception), [`InvalidConflictResolutionException`](shapes-1.md#invalidconflictresolutionexception), [`InvalidConflictResolutionStrategyException`](shapes-1.md#invalidconflictresolutionstrategyexception), [`InvalidEmailException`](shapes-1.md#invalidemailexception), [`InvalidFileModeException`](shapes-1.md#invalidfilemodeexception), [`InvalidPathException`](shapes-1.md#invalidpathexception), [`InvalidPullRequestIdException`](shapes-1.md#invalidpullrequestidexception), [`InvalidReplacementContentException`](shapes-1.md#invalidreplacementcontentexception), [`InvalidReplacementTypeException`](shapes-1.md#invalidreplacementtypeexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`ManualMergeRequiredException`](shapes-1.md#manualmergerequiredexception), [`MaximumConflictResolutionEntriesExceededException`](shapes-2.md#maximumconflictresolutionentriesexceededexception), [`MaximumFileContentToLoadExceededException`](shapes-2.md#maximumfilecontenttoloadexceededexception), [`MaximumItemsToCompareExceededException`](shapes-2.md#maximumitemstocompareexceededexception), [`MultipleConflictResolutionEntriesException`](shapes-2.md#multipleconflictresolutionentriesexception), [`NameLengthExceededException`](shapes-2.md#namelengthexceededexception), [`PathRequiredException`](shapes-2.md#pathrequiredexception), [`PullRequestAlreadyClosedException`](shapes-2.md#pullrequestalreadyclosedexception), [`PullRequestApprovalRulesNotSatisfiedException`](shapes-2.md#pullrequestapprovalrulesnotsatisfiedexception), [`PullRequestDoesNotExistException`](shapes-2.md#pullrequestdoesnotexistexception), [`PullRequestIdRequiredException`](shapes-2.md#pullrequestidrequiredexception), [`ReplacementContentRequiredException`](shapes-2.md#replacementcontentrequiredexception), [`ReplacementTypeRequiredException`](shapes-2.md#replacementtyperequiredexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception), [`RepositoryNotAssociatedWithPullRequestException`](shapes-2.md#repositorynotassociatedwithpullrequestexception), [`TipOfSourceReferenceIsDifferentException`](shapes-2.md#tipofsourcereferenceisdifferentexception), [`TipsDivergenceExceededException`](shapes-2.md#tipsdivergenceexceededexception)

### `MergePullRequestByThreeWay`

- Attempts to merge the source commit of a pull request into the specified destination branch for that pull request at the specified commit using the three-way merge strategy. If the merge is successful, it closes the pull request.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.MergePullRequestByThreeWay`
- CLI: `aws codecommit merge-pull-request-by-three-way`
- boto3: `merge_pull_request_by_three_way` (client `codecommit`)
- IAM actions: `codecommit:MergePullRequestByThreeWay`

Request (`MergePullRequestByThreeWayInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pullRequestId` | string | yes |  | The system-generated ID of the pull request. To get this ID, use ListPullRequests. |
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository where the pull request was created. |
| `sourceCommitId` | string | no |  | The full commit ID of the original or updated commit in the pull request source branch. Pass this value if you want an exception thrown if the current commit ID of the tip of the source branch does not match this commit ID. |
| `conflictDetailLevel` | [ConflictDetailLevelTypeEnum](shapes-1.md#conflictdetailleveltypeenum) | no |  | The level of conflict detail to use. If unspecified, the default FILE_LEVEL is used, which returns a not-mergeable result if the same file has differences in both branches. If LINE_LEVEL is specified, a conflict is considered not mergeable if the same file in both branches has differences on the same line. |
| `conflictResolutionStrategy` | [ConflictResolutionStrategyTypeEnum](shapes-1.md#conflictresolutionstrategytypeenum) | no |  | Specifies which branch to use when resolving conflicts, or whether to attempt automatically merging two versions of a file. The default is NONE, which requires any conflicts to be resolved manually before the merge operation is successful. |
| `commitMessage` | string | no |  | The commit message to include in the commit information for the merge. |
| `authorName` | string | no |  | The name of the author who created the commit. This information is used as both the author and committer for the commit. |
| `email` | string | no |  | The email address of the person merging the branches. This information is used in the commit information for the merge. |
| `keepEmptyFolders` | boolean | no | model default `false` | If the commit contains deletions, whether to keep a folder or folder structure if the changes leave the folders empty. If true, a .gitkeep file is created for empty folders. The default is false. |
| `conflictResolution` | [ConflictResolution](shapes-2.md#conflictresolution) | no |  | If AUTOMERGE is the conflict resolution strategy, a list of inputs to use when resolving conflicts during a merge. |

Response (`MergePullRequestByThreeWayOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `pullRequest` | [PullRequest](shapes-2.md#pullrequest) |  |  |

Errors: [`CommitMessageLengthExceededException`](shapes-1.md#commitmessagelengthexceededexception), [`ConcurrentReferenceUpdateException`](shapes-1.md#concurrentreferenceupdateexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`FileContentSizeLimitExceededException`](shapes-1.md#filecontentsizelimitexceededexception), [`FolderContentSizeLimitExceededException`](shapes-1.md#foldercontentsizelimitexceededexception), [`InvalidCommitIdException`](shapes-1.md#invalidcommitidexception), [`InvalidConflictDetailLevelException`](shapes-1.md#invalidconflictdetaillevelexception), [`InvalidConflictResolutionException`](shapes-1.md#invalidconflictresolutionexception), [`InvalidConflictResolutionStrategyException`](shapes-1.md#invalidconflictresolutionstrategyexception), [`InvalidEmailException`](shapes-1.md#invalidemailexception), [`InvalidFileModeException`](shapes-1.md#invalidfilemodeexception), [`InvalidPathException`](shapes-1.md#invalidpathexception), [`InvalidPullRequestIdException`](shapes-1.md#invalidpullrequestidexception), [`InvalidReplacementContentException`](shapes-1.md#invalidreplacementcontentexception), [`InvalidReplacementTypeException`](shapes-1.md#invalidreplacementtypeexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`ManualMergeRequiredException`](shapes-1.md#manualmergerequiredexception), [`MaximumConflictResolutionEntriesExceededException`](shapes-2.md#maximumconflictresolutionentriesexceededexception), [`MaximumFileContentToLoadExceededException`](shapes-2.md#maximumfilecontenttoloadexceededexception), [`MaximumItemsToCompareExceededException`](shapes-2.md#maximumitemstocompareexceededexception), [`MultipleConflictResolutionEntriesException`](shapes-2.md#multipleconflictresolutionentriesexception), [`NameLengthExceededException`](shapes-2.md#namelengthexceededexception), [`PathRequiredException`](shapes-2.md#pathrequiredexception), [`PullRequestAlreadyClosedException`](shapes-2.md#pullrequestalreadyclosedexception), [`PullRequestApprovalRulesNotSatisfiedException`](shapes-2.md#pullrequestapprovalrulesnotsatisfiedexception), [`PullRequestDoesNotExistException`](shapes-2.md#pullrequestdoesnotexistexception), [`PullRequestIdRequiredException`](shapes-2.md#pullrequestidrequiredexception), [`ReplacementContentRequiredException`](shapes-2.md#replacementcontentrequiredexception), [`ReplacementTypeRequiredException`](shapes-2.md#replacementtyperequiredexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception), [`RepositoryNotAssociatedWithPullRequestException`](shapes-2.md#repositorynotassociatedwithpullrequestexception), [`TipOfSourceReferenceIsDifferentException`](shapes-2.md#tipofsourcereferenceisdifferentexception), [`TipsDivergenceExceededException`](shapes-2.md#tipsdivergenceexceededexception)

### `OverridePullRequestApprovalRules`

- Sets aside (overrides) all approval rule requirements for a specified pull request.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.OverridePullRequestApprovalRules`
- CLI: `aws codecommit override-pull-request-approval-rules`
- boto3: `override_pull_request_approval_rules` (client `codecommit`)
- IAM actions: `codecommit:OverridePullRequestApprovalRules`

Request (`OverridePullRequestApprovalRulesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pullRequestId` | string | yes |  | The system-generated ID of the pull request for which you want to override all approval rule requirements. To get this information, use GetPullRequest. |
| `revisionId` | string | yes |  | The system-generated ID of the most recent revision of the pull request. You cannot override approval rules for anything but the most recent revision of a pull request. To get the revision ID, use GetPullRequest. |
| `overrideStatus` | [OverrideStatus](shapes-2.md#overridestatus) | yes |  | Whether you want to set aside approval rule requirements for the pull request (OVERRIDE) or revoke a previous override and apply approval rule requirements (REVOKE). REVOKE status is not stored. |

Response: none

Errors: [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidOverrideStatusException`](shapes-1.md#invalidoverridestatusexception), [`InvalidPullRequestIdException`](shapes-1.md#invalidpullrequestidexception), [`InvalidRevisionIdException`](shapes-1.md#invalidrevisionidexception), [`OverrideAlreadySetException`](shapes-2.md#overridealreadysetexception), [`OverrideStatusRequiredException`](shapes-2.md#overridestatusrequiredexception), [`PullRequestAlreadyClosedException`](shapes-2.md#pullrequestalreadyclosedexception), [`PullRequestDoesNotExistException`](shapes-2.md#pullrequestdoesnotexistexception), [`PullRequestIdRequiredException`](shapes-2.md#pullrequestidrequiredexception), [`RevisionIdRequiredException`](shapes-2.md#revisionidrequiredexception), [`RevisionNotCurrentException`](shapes-2.md#revisionnotcurrentexception)

### `PostCommentForComparedCommit`

- Posts a comment on the comparison between two commits.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.PostCommentForComparedCommit`
- CLI: `aws codecommit post-comment-for-compared-commit`
- boto3: `post_comment_for_compared_commit` (client `codecommit`)
- IAM actions: `codecommit:PostCommentForComparedCommit`
- Idempotent

Request (`PostCommentForComparedCommitInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository where you want to post a comment on the comparison between commits. |
| `beforeCommitId` | string | no |  | To establish the directionality of the comparison, the full commit ID of the before commit. Required for commenting on any commit unless that commit is the initial commit. |
| `afterCommitId` | string | yes |  | To establish the directionality of the comparison, the full commit ID of the after commit. |
| `location` | [Location](shapes-2.md#location) | no |  | The location of the comparison where you want to comment. |
| `content` | string | yes |  | The content of the comment you want to make. |
| `clientRequestToken` | string | no |  | A unique, client-generated idempotency token that, when provided in a request, ensures the request cannot be repeated with a changed parameter. If a request is received with the same parameters and a token is included, the request returns information about the initial request that used that token. |

Response (`PostCommentForComparedCommitOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `repositoryName` | string | length 1..100; pattern `^[\w\.-]+$` | The name of the repository where you posted a comment on the comparison between commits. |
| `beforeCommitId` | string |  | In the directionality you established, the full commit ID of the before commit. |
| `afterCommitId` | string |  | In the directionality you established, the full commit ID of the after commit. |
| `beforeBlobId` | string |  | In the directionality you established, the blob ID of the before blob. |
| `afterBlobId` | string |  | In the directionality you established, the blob ID of the after blob. |
| `location` | [Location](shapes-2.md#location) |  | The location of the comment in the comparison between the two commits. |
| `comment` | [Comment](shapes-1.md#comment) |  | The content of the comment you posted. |

Errors: [`BeforeCommitIdAndAfterCommitIdAreSameException`](shapes-1.md#beforecommitidandaftercommitidaresameexception), [`ClientRequestTokenRequiredException`](shapes-1.md#clientrequesttokenrequiredexception), [`CommentContentRequiredException`](shapes-1.md#commentcontentrequiredexception), [`CommentContentSizeLimitExceededException`](shapes-1.md#commentcontentsizelimitexceededexception), [`CommitDoesNotExistException`](shapes-1.md#commitdoesnotexistexception), [`CommitIdRequiredException`](shapes-1.md#commitidrequiredexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`IdempotencyParameterMismatchException`](shapes-1.md#idempotencyparametermismatchexception), [`InvalidClientRequestTokenException`](shapes-1.md#invalidclientrequesttokenexception), [`InvalidCommitIdException`](shapes-1.md#invalidcommitidexception), [`InvalidFileLocationException`](shapes-1.md#invalidfilelocationexception), [`InvalidFilePositionException`](shapes-1.md#invalidfilepositionexception), [`InvalidPathException`](shapes-1.md#invalidpathexception), [`InvalidRelativeFileVersionEnumException`](shapes-1.md#invalidrelativefileversionenumexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`PathDoesNotExistException`](shapes-2.md#pathdoesnotexistexception), [`PathRequiredException`](shapes-2.md#pathrequiredexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception)

### `PostCommentForPullRequest`

- Posts a comment on a pull request.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.PostCommentForPullRequest`
- CLI: `aws codecommit post-comment-for-pull-request`
- boto3: `post_comment_for_pull_request` (client `codecommit`)
- IAM actions: `codecommit:PostCommentForPullRequest`
- Idempotent

Request (`PostCommentForPullRequestInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pullRequestId` | string | yes |  | The system-generated ID of the pull request. To get this ID, use ListPullRequests. |
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository where you want to post a comment on a pull request. |
| `beforeCommitId` | string | yes |  | The full commit ID of the commit in the destination branch that was the tip of the branch at the time the pull request was created. |
| `afterCommitId` | string | yes |  | The full commit ID of the commit in the source branch that is the current tip of the branch for the pull request when you post the comment. |
| `location` | [Location](shapes-2.md#location) | no |  | The location of the change where you want to post your comment. If no location is provided, the comment is posted as a general comment on the pull request difference between the before commit ID and the after commit ID. |
| `content` | string | yes |  | The content of your comment on the change. |
| `clientRequestToken` | string | no |  | A unique, client-generated idempotency token that, when provided in a request, ensures the request cannot be repeated with a changed parameter. If a request is received with the same parameters and a token is included, the request returns information about the initial request that used that token. |

Response (`PostCommentForPullRequestOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `repositoryName` | string | length 1..100; pattern `^[\w\.-]+$` | The name of the repository where you posted a comment on a pull request. |
| `pullRequestId` | string |  | The system-generated ID of the pull request. |
| `beforeCommitId` | string |  | The full commit ID of the commit in the source branch used to create the pull request, or in the case of an updated pull request, the full commit ID of the commit used to update the pull request. |
| `afterCommitId` | string |  | The full commit ID of the commit in the destination branch where the pull request is merged. |
| `beforeBlobId` | string |  | In the directionality of the pull request, the blob ID of the before blob. |
| `afterBlobId` | string |  | In the directionality of the pull request, the blob ID of the after blob. |
| `location` | [Location](shapes-2.md#location) |  | The location of the change where you posted your comment. |
| `comment` | [Comment](shapes-1.md#comment) |  | The content of the comment you posted. |

Errors: [`BeforeCommitIdAndAfterCommitIdAreSameException`](shapes-1.md#beforecommitidandaftercommitidaresameexception), [`ClientRequestTokenRequiredException`](shapes-1.md#clientrequesttokenrequiredexception), [`CommentContentRequiredException`](shapes-1.md#commentcontentrequiredexception), [`CommentContentSizeLimitExceededException`](shapes-1.md#commentcontentsizelimitexceededexception), [`CommitDoesNotExistException`](shapes-1.md#commitdoesnotexistexception), [`CommitIdRequiredException`](shapes-1.md#commitidrequiredexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`IdempotencyParameterMismatchException`](shapes-1.md#idempotencyparametermismatchexception), [`InvalidClientRequestTokenException`](shapes-1.md#invalidclientrequesttokenexception), [`InvalidCommitIdException`](shapes-1.md#invalidcommitidexception), [`InvalidFileLocationException`](shapes-1.md#invalidfilelocationexception), [`InvalidFilePositionException`](shapes-1.md#invalidfilepositionexception), [`InvalidPathException`](shapes-1.md#invalidpathexception), [`InvalidPullRequestIdException`](shapes-1.md#invalidpullrequestidexception), [`InvalidRelativeFileVersionEnumException`](shapes-1.md#invalidrelativefileversionenumexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`PathDoesNotExistException`](shapes-2.md#pathdoesnotexistexception), [`PathRequiredException`](shapes-2.md#pathrequiredexception), [`PullRequestDoesNotExistException`](shapes-2.md#pullrequestdoesnotexistexception), [`PullRequestIdRequiredException`](shapes-2.md#pullrequestidrequiredexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception), [`RepositoryNotAssociatedWithPullRequestException`](shapes-2.md#repositorynotassociatedwithpullrequestexception)

### `PostCommentReply`

- Posts a comment in reply to an existing comment on a comparison between commits or a pull request.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.PostCommentReply`
- CLI: `aws codecommit post-comment-reply`
- boto3: `post_comment_reply` (client `codecommit`)
- IAM actions: `codecommit:PostCommentReply`
- Idempotent

Request (`PostCommentReplyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `inReplyTo` | string | yes |  | The system-generated ID of the comment to which you want to reply. To get this ID, use GetCommentsForComparedCommit or GetCommentsForPullRequest. |
| `clientRequestToken` | string | no |  | A unique, client-generated idempotency token that, when provided in a request, ensures the request cannot be repeated with a changed parameter. If a request is received with the same parameters and a token is included, the request returns information about the initial request that used that token. |
| `content` | string | yes |  | The contents of your reply to a comment. |

Response (`PostCommentReplyOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `comment` | [Comment](shapes-1.md#comment) |  | Information about the reply to a comment. |

Errors: [`ClientRequestTokenRequiredException`](shapes-1.md#clientrequesttokenrequiredexception), [`CommentContentRequiredException`](shapes-1.md#commentcontentrequiredexception), [`CommentContentSizeLimitExceededException`](shapes-1.md#commentcontentsizelimitexceededexception), [`CommentDoesNotExistException`](shapes-1.md#commentdoesnotexistexception), [`CommentIdRequiredException`](shapes-1.md#commentidrequiredexception), [`IdempotencyParameterMismatchException`](shapes-1.md#idempotencyparametermismatchexception), [`InvalidClientRequestTokenException`](shapes-1.md#invalidclientrequesttokenexception), [`InvalidCommentIdException`](shapes-1.md#invalidcommentidexception)

### `PutCommentReaction`

- Adds or updates a reaction to a specified comment for the user whose identity is used to make the request. You can only add or update a reaction for yourself. You cannot add, modify, or delete a reaction for another user.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.PutCommentReaction`
- CLI: `aws codecommit put-comment-reaction`
- boto3: `put_comment_reaction` (client `codecommit`)
- IAM actions: `codecommit:PutCommentReaction`

Request (`PutCommentReactionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `commentId` | string | yes |  | The ID of the comment to which you want to add or update a reaction. |
| `reactionValue` | string | yes |  | The emoji reaction you want to add or update. To remove a reaction, provide a value of blank or null. You can also provide the value of none. For information about emoji reaction values supported in CodeCommit, see the [CodeCommit User Guide](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-commit-comment.html#emoji-reaction-table). |

Response: none

Errors: [`CommentDeletedException`](shapes-1.md#commentdeletedexception), [`CommentDoesNotExistException`](shapes-1.md#commentdoesnotexistexception), [`CommentIdRequiredException`](shapes-1.md#commentidrequiredexception), [`InvalidCommentIdException`](shapes-1.md#invalidcommentidexception), [`InvalidReactionValueException`](shapes-1.md#invalidreactionvalueexception), [`ReactionLimitExceededException`](shapes-2.md#reactionlimitexceededexception), [`ReactionValueRequiredException`](shapes-2.md#reactionvaluerequiredexception)

### `PutFile`

- Adds or updates a file in a branch in an CodeCommit repository, and generates a commit for the addition in the specified branch.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.PutFile`
- CLI: `aws codecommit put-file`
- boto3: `put_file` (client `codecommit`)
- IAM actions: `codecommit:PutFile`

Request (`PutFileInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository where you want to add or update the file. |
| `branchName` | string | yes | length 1..256 | The name of the branch where you want to add or update the file. If this is an empty repository, this branch is created. |
| `fileContent` | blob | yes | length 0..6291456 | The content of the file, in binary object format. |
| `filePath` | string | yes |  | The name of the file you want to add or update, including the relative path to the file in the repository.<br>Note:<br>If the path does not currently exist in the repository, the path is created as part of adding the file. |
| `fileMode` | [FileModeTypeEnum](shapes-1.md#filemodetypeenum) | no |  | The file mode permissions of the blob. Valid file mode permissions are listed here. |
| `parentCommitId` | string | no |  | The full commit ID of the head commit in the branch where you want to add or update the file. If this is an empty repository, no commit ID is required. If this is not an empty repository, a commit ID is required.<br>The commit ID must match the ID of the head commit at the time of the operation. Otherwise, an error occurs, and the file is not added or updated. |
| `commitMessage` | string | no |  | A message about why this file was added or updated. Although it is optional, a message makes the commit history for your repository more useful. |
| `name` | string | no |  | The name of the person adding or updating the file. Although it is optional, a name makes the commit history for your repository more useful. |
| `email` | string | no |  | An email address for the person adding or updating the file. |

Response (`PutFileOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `commitId` | string |  | The full SHA ID of the commit that contains this file change. |
| `blobId` | string |  | The ID of the blob, which is its SHA-1 pointer. |
| `treeId` | string |  | The full SHA-1 pointer of the tree information for the commit that contains this file change. |

Errors: [`BranchDoesNotExistException`](shapes-1.md#branchdoesnotexistexception), [`BranchNameIsTagNameException`](shapes-1.md#branchnameistagnameexception), [`BranchNameRequiredException`](shapes-1.md#branchnamerequiredexception), [`CommitMessageLengthExceededException`](shapes-1.md#commitmessagelengthexceededexception), [`DirectoryNameConflictsWithFileNameException`](shapes-1.md#directorynameconflictswithfilenameexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`FileContentRequiredException`](shapes-1.md#filecontentrequiredexception), [`FileContentSizeLimitExceededException`](shapes-1.md#filecontentsizelimitexceededexception), [`FileNameConflictsWithDirectoryNameException`](shapes-1.md#filenameconflictswithdirectorynameexception), [`FilePathConflictsWithSubmodulePathException`](shapes-1.md#filepathconflictswithsubmodulepathexception), [`FolderContentSizeLimitExceededException`](shapes-1.md#foldercontentsizelimitexceededexception), [`InvalidBranchNameException`](shapes-1.md#invalidbranchnameexception), [`InvalidDeletionParameterException`](shapes-1.md#invaliddeletionparameterexception), [`InvalidEmailException`](shapes-1.md#invalidemailexception), [`InvalidFileModeException`](shapes-1.md#invalidfilemodeexception), [`InvalidParentCommitIdException`](shapes-1.md#invalidparentcommitidexception), [`InvalidPathException`](shapes-1.md#invalidpathexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`NameLengthExceededException`](shapes-2.md#namelengthexceededexception), [`ParentCommitDoesNotExistException`](shapes-2.md#parentcommitdoesnotexistexception), [`ParentCommitIdOutdatedException`](shapes-2.md#parentcommitidoutdatedexception), [`ParentCommitIdRequiredException`](shapes-2.md#parentcommitidrequiredexception), [`PathRequiredException`](shapes-2.md#pathrequiredexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception), [`SameFileContentException`](shapes-2.md#samefilecontentexception)

### `PutRepositoryTriggers`

- Replaces all triggers for a repository. Used to create or delete triggers.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.PutRepositoryTriggers`
- CLI: `aws codecommit put-repository-triggers`
- boto3: `put_repository_triggers` (client `codecommit`)
- IAM actions: `codecommit:PutRepositoryTriggers`

Request (`PutRepositoryTriggersInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository where you want to create or update the trigger. |
| `triggers` | list<[RepositoryTrigger](shapes-2.md#repositorytrigger)> | yes |  | The JSON block of configuration information for each trigger. |

Response (`PutRepositoryTriggersOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `configurationId` | string |  | The system-generated unique ID for the create or update operation. |

Errors: [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`InvalidRepositoryTriggerBranchNameException`](shapes-1.md#invalidrepositorytriggerbranchnameexception), [`InvalidRepositoryTriggerCustomDataException`](shapes-1.md#invalidrepositorytriggercustomdataexception), [`InvalidRepositoryTriggerDestinationArnException`](shapes-1.md#invalidrepositorytriggerdestinationarnexception), [`InvalidRepositoryTriggerEventsException`](shapes-1.md#invalidrepositorytriggereventsexception), [`InvalidRepositoryTriggerNameException`](shapes-1.md#invalidrepositorytriggernameexception), [`InvalidRepositoryTriggerRegionException`](shapes-1.md#invalidrepositorytriggerregionexception), [`MaximumBranchesExceededException`](shapes-2.md#maximumbranchesexceededexception), [`MaximumRepositoryTriggersExceededException`](shapes-2.md#maximumrepositorytriggersexceededexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception), [`RepositoryTriggerBranchNameListRequiredException`](shapes-2.md#repositorytriggerbranchnamelistrequiredexception), [`RepositoryTriggerDestinationArnRequiredException`](shapes-2.md#repositorytriggerdestinationarnrequiredexception), [`RepositoryTriggerEventsListRequiredException`](shapes-2.md#repositorytriggereventslistrequiredexception), [`RepositoryTriggerNameRequiredException`](shapes-2.md#repositorytriggernamerequiredexception), [`RepositoryTriggersListRequiredException`](shapes-2.md#repositorytriggerslistrequiredexception)

### `TagResource`

- Adds or updates tags for a resource in CodeCommit. For a list of valid resources in CodeCommit, see [CodeCommit Resources and Operations](https://docs.aws.amazon.com/codecommit/latest/userguide/auth-and-access-control-iam-access-control-identity-based.html#arn-formats) in the CodeCommit User Guide.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.TagResource`
- CLI: `aws codecommit tag-resource`
- boto3: `tag_resource` (client `codecommit`)
- IAM actions: `codecommit:TagResource`

Request (`TagResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes |  | The Amazon Resource Name (ARN) of the resource to which you want to add or update tags. |
| `tags` | map<string, string> | yes |  | The key-value pair to use when tagging this repository. |

Response: none

Errors: [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`InvalidResourceArnException`](shapes-1.md#invalidresourcearnexception), [`InvalidSystemTagUsageException`](shapes-1.md#invalidsystemtagusageexception), [`InvalidTagsMapException`](shapes-1.md#invalidtagsmapexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`ResourceArnRequiredException`](shapes-2.md#resourcearnrequiredexception), [`TagPolicyException`](shapes-2.md#tagpolicyexception), [`TagsMapRequiredException`](shapes-2.md#tagsmaprequiredexception), [`TooManyTagsException`](shapes-2.md#toomanytagsexception)

### `TestRepositoryTriggers`

- Tests the functionality of repository triggers by sending information to the trigger target. If real data is available in the repository, the test sends data from the last commit. If no data is available, sample data is generated.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.TestRepositoryTriggers`
- CLI: `aws codecommit test-repository-triggers`
- boto3: `test_repository_triggers` (client `codecommit`)
- IAM actions: `codecommit:TestRepositoryTriggers`

Request (`TestRepositoryTriggersInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository in which to test the triggers. |
| `triggers` | list<[RepositoryTrigger](shapes-2.md#repositorytrigger)> | yes |  | The list of triggers to test. |

Response (`TestRepositoryTriggersOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `successfulExecutions` | list<string> |  | The list of triggers that were successfully tested. This list provides the names of the triggers that were successfully tested, separated by commas. |
| `failedExecutions` | list<[RepositoryTriggerExecutionFailure](shapes-2.md#repositorytriggerexecutionfailure)> |  | The list of triggers that were not tested. This list provides the names of the triggers that could not be tested, separated by commas. |

Errors: [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`InvalidRepositoryTriggerBranchNameException`](shapes-1.md#invalidrepositorytriggerbranchnameexception), [`InvalidRepositoryTriggerCustomDataException`](shapes-1.md#invalidrepositorytriggercustomdataexception), [`InvalidRepositoryTriggerDestinationArnException`](shapes-1.md#invalidrepositorytriggerdestinationarnexception), [`InvalidRepositoryTriggerEventsException`](shapes-1.md#invalidrepositorytriggereventsexception), [`InvalidRepositoryTriggerNameException`](shapes-1.md#invalidrepositorytriggernameexception), [`InvalidRepositoryTriggerRegionException`](shapes-1.md#invalidrepositorytriggerregionexception), [`MaximumBranchesExceededException`](shapes-2.md#maximumbranchesexceededexception), [`MaximumRepositoryTriggersExceededException`](shapes-2.md#maximumrepositorytriggersexceededexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception), [`RepositoryTriggerBranchNameListRequiredException`](shapes-2.md#repositorytriggerbranchnamelistrequiredexception), [`RepositoryTriggerDestinationArnRequiredException`](shapes-2.md#repositorytriggerdestinationarnrequiredexception), [`RepositoryTriggerEventsListRequiredException`](shapes-2.md#repositorytriggereventslistrequiredexception), [`RepositoryTriggerNameRequiredException`](shapes-2.md#repositorytriggernamerequiredexception), [`RepositoryTriggersListRequiredException`](shapes-2.md#repositorytriggerslistrequiredexception)

### `UntagResource`

- Removes tags for a resource in CodeCommit. For a list of valid resources in CodeCommit, see [CodeCommit Resources and Operations](https://docs.aws.amazon.com/codecommit/latest/userguide/auth-and-access-control-iam-access-control-identity-based.html#arn-formats) in the CodeCommit User Guide.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.UntagResource`
- CLI: `aws codecommit untag-resource`
- boto3: `untag_resource` (client `codecommit`)
- IAM actions: `codecommit:UntagResource`

Request (`UntagResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes |  | The Amazon Resource Name (ARN) of the resource to which you want to remove tags. |
| `tagKeys` | list<string> | yes |  | The tag key for each tag that you want to remove from the resource. |

Response: none

Errors: [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`InvalidResourceArnException`](shapes-1.md#invalidresourcearnexception), [`InvalidSystemTagUsageException`](shapes-1.md#invalidsystemtagusageexception), [`InvalidTagKeysListException`](shapes-1.md#invalidtagkeyslistexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`ResourceArnRequiredException`](shapes-2.md#resourcearnrequiredexception), [`TagKeysListRequiredException`](shapes-2.md#tagkeyslistrequiredexception), [`TagPolicyException`](shapes-2.md#tagpolicyexception), [`TooManyTagsException`](shapes-2.md#toomanytagsexception)

### `UpdateApprovalRuleTemplateContent`

- Updates the content of an approval rule template. You can change the number of required approvals, the membership of the approval rule, and whether an approval pool is defined.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.UpdateApprovalRuleTemplateContent`
- CLI: `aws codecommit update-approval-rule-template-content`
- boto3: `update_approval_rule_template_content` (client `codecommit`)
- IAM actions: `codecommit:UpdateApprovalRuleTemplateContent`

Request (`UpdateApprovalRuleTemplateContentInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `approvalRuleTemplateName` | string | yes | length 1..100 | The name of the approval rule template where you want to update the content of the rule. |
| `newRuleContent` | string | yes | length 1..3000 | The content that replaces the existing content of the rule. Content statements must be complete. You cannot provide only the changes. |
| `existingRuleContentSha256` | string | no |  | The SHA-256 hash signature for the content of the approval rule. You can retrieve this information by using GetPullRequest. |

Response (`UpdateApprovalRuleTemplateContentOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `approvalRuleTemplate` | [ApprovalRuleTemplate](shapes-1.md#approvalruletemplate) |  |  |

Errors: [`ApprovalRuleTemplateContentRequiredException`](shapes-1.md#approvalruletemplatecontentrequiredexception), [`ApprovalRuleTemplateDoesNotExistException`](shapes-1.md#approvalruletemplatedoesnotexistexception), [`ApprovalRuleTemplateNameRequiredException`](shapes-1.md#approvalruletemplatenamerequiredexception), [`InvalidApprovalRuleTemplateContentException`](shapes-1.md#invalidapprovalruletemplatecontentexception), [`InvalidApprovalRuleTemplateNameException`](shapes-1.md#invalidapprovalruletemplatenameexception), [`InvalidRuleContentSha256Exception`](shapes-1.md#invalidrulecontentsha256exception)

### `UpdateApprovalRuleTemplateDescription`

- Updates the description for a specified approval rule template.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.UpdateApprovalRuleTemplateDescription`
- CLI: `aws codecommit update-approval-rule-template-description`
- boto3: `update_approval_rule_template_description` (client `codecommit`)
- IAM actions: `codecommit:UpdateApprovalRuleTemplateDescription`

Request (`UpdateApprovalRuleTemplateDescriptionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `approvalRuleTemplateName` | string | yes | length 1..100 | The name of the template for which you want to update the description. |
| `approvalRuleTemplateDescription` | string | yes | length 0..1000 | The updated description of the approval rule template. |

Response (`UpdateApprovalRuleTemplateDescriptionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `approvalRuleTemplate` | [ApprovalRuleTemplate](shapes-1.md#approvalruletemplate) |  | The structure and content of the updated approval rule template. |

Errors: [`ApprovalRuleTemplateDoesNotExistException`](shapes-1.md#approvalruletemplatedoesnotexistexception), [`ApprovalRuleTemplateNameRequiredException`](shapes-1.md#approvalruletemplatenamerequiredexception), [`InvalidApprovalRuleTemplateDescriptionException`](shapes-1.md#invalidapprovalruletemplatedescriptionexception), [`InvalidApprovalRuleTemplateNameException`](shapes-1.md#invalidapprovalruletemplatenameexception)

### `UpdateApprovalRuleTemplateName`

- Updates the name of a specified approval rule template.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.UpdateApprovalRuleTemplateName`
- CLI: `aws codecommit update-approval-rule-template-name`
- boto3: `update_approval_rule_template_name` (client `codecommit`)
- IAM actions: `codecommit:UpdateApprovalRuleTemplateName`

Request (`UpdateApprovalRuleTemplateNameInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oldApprovalRuleTemplateName` | string | yes | length 1..100 | The current name of the approval rule template. |
| `newApprovalRuleTemplateName` | string | yes | length 1..100 | The new name you want to apply to the approval rule template. |

Response (`UpdateApprovalRuleTemplateNameOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `approvalRuleTemplate` | [ApprovalRuleTemplate](shapes-1.md#approvalruletemplate) |  | The structure and content of the updated approval rule template. |

Errors: [`ApprovalRuleTemplateDoesNotExistException`](shapes-1.md#approvalruletemplatedoesnotexistexception), [`ApprovalRuleTemplateNameAlreadyExistsException`](shapes-1.md#approvalruletemplatenamealreadyexistsexception), [`ApprovalRuleTemplateNameRequiredException`](shapes-1.md#approvalruletemplatenamerequiredexception), [`InvalidApprovalRuleTemplateNameException`](shapes-1.md#invalidapprovalruletemplatenameexception)

### `UpdateComment`

- Replaces the contents of a comment.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.UpdateComment`
- CLI: `aws codecommit update-comment`
- boto3: `update_comment` (client `codecommit`)
- IAM actions: `codecommit:UpdateComment`

Request (`UpdateCommentInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `commentId` | string | yes |  | The system-generated ID of the comment you want to update. To get this ID, use GetCommentsForComparedCommit or GetCommentsForPullRequest. |
| `content` | string | yes |  | The updated content to replace the existing content of the comment. |

Response (`UpdateCommentOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `comment` | [Comment](shapes-1.md#comment) |  | Information about the updated comment. |

Errors: [`CommentContentRequiredException`](shapes-1.md#commentcontentrequiredexception), [`CommentContentSizeLimitExceededException`](shapes-1.md#commentcontentsizelimitexceededexception), [`CommentDeletedException`](shapes-1.md#commentdeletedexception), [`CommentDoesNotExistException`](shapes-1.md#commentdoesnotexistexception), [`CommentIdRequiredException`](shapes-1.md#commentidrequiredexception), [`CommentNotCreatedByCallerException`](shapes-1.md#commentnotcreatedbycallerexception), [`InvalidCommentIdException`](shapes-1.md#invalidcommentidexception)

### `UpdateDefaultBranch`

- Sets or changes the default branch name for the specified repository.<br>Note:<br>If you use this operation to change the default branch name to the current default branch name, a success message is returned even though the default branch did not change.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.UpdateDefaultBranch`
- CLI: `aws codecommit update-default-branch`
- boto3: `update_default_branch` (client `codecommit`)
- IAM actions: `codecommit:UpdateDefaultBranch`

Request (`UpdateDefaultBranchInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository for which you want to set or change the default branch. |
| `defaultBranchName` | string | yes | length 1..256 | The name of the branch to set as the default branch. |

Response: none

Errors: [`BranchDoesNotExistException`](shapes-1.md#branchdoesnotexistexception), [`BranchNameRequiredException`](shapes-1.md#branchnamerequiredexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidBranchNameException`](shapes-1.md#invalidbranchnameexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception)

### `UpdatePullRequestApprovalRuleContent`

- Updates the structure of an approval rule created specifically for a pull request. For example, you can change the number of required approvers and the approval pool for approvers.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.UpdatePullRequestApprovalRuleContent`
- CLI: `aws codecommit update-pull-request-approval-rule-content`
- boto3: `update_pull_request_approval_rule_content` (client `codecommit`)
- IAM actions: `codecommit:UpdatePullRequestApprovalRuleContent`

Request (`UpdatePullRequestApprovalRuleContentInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pullRequestId` | string | yes |  | The system-generated ID of the pull request. |
| `approvalRuleName` | string | yes | length 1..100 | The name of the approval rule you want to update. |
| `existingRuleContentSha256` | string | no |  | The SHA-256 hash signature for the content of the approval rule. You can retrieve this information by using GetPullRequest. |
| `newRuleContent` | string | yes | length 1..3000 | The updated content for the approval rule.<br>Note:<br>When you update the content of the approval rule, you can specify approvers in an approval pool in one of two ways:<br>- CodeCommitApprovers: This option only requires an Amazon Web Services account and a resource. It can be used for both IAM users and federated access users whose name matches the provided resource name. This is a very powerful option that offers a great deal of flexibility. For example, if you specify the Amazon Web Services account 123456789012 and Mary_Major, all of the following are counted as approvals coming from that user:<br>- An IAM user in the account (arn:aws:iam::123456789012:user/Mary_Major)<br>- A federated user identified in IAM as Mary_Major (arn:aws:sts::123456789012:federated-user/Mary_Major)<br>This option does not recognize an active session of someone assuming the role of CodeCommitReview with a role session name of Mary_Major (arn:aws:sts::123456789012:assumed-role/CodeCommitReview/Mary_Major) unless you include a wildcard (\*Mary_Major).<br>- Fully qualified ARN: This option allows you to specify the fully qualified Amazon Resource Name (ARN) of the IAM user or role.<br>For more information about IAM ARNs, wildcards, and formats, see [IAM Identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_identifiers.html) in the IAM User Guide. |

Response (`UpdatePullRequestApprovalRuleContentOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `approvalRule` | [ApprovalRule](shapes-2.md#approvalrule) |  | Information about the updated approval rule. |

Errors: [`ApprovalRuleContentRequiredException`](shapes-1.md#approvalrulecontentrequiredexception), [`ApprovalRuleDoesNotExistException`](shapes-1.md#approvalruledoesnotexistexception), [`ApprovalRuleNameRequiredException`](shapes-1.md#approvalrulenamerequiredexception), [`CannotModifyApprovalRuleFromTemplateException`](shapes-1.md#cannotmodifyapprovalrulefromtemplateexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidApprovalRuleContentException`](shapes-1.md#invalidapprovalrulecontentexception), [`InvalidApprovalRuleNameException`](shapes-1.md#invalidapprovalrulenameexception), [`InvalidPullRequestIdException`](shapes-1.md#invalidpullrequestidexception), [`InvalidRuleContentSha256Exception`](shapes-1.md#invalidrulecontentsha256exception), [`PullRequestAlreadyClosedException`](shapes-2.md#pullrequestalreadyclosedexception), [`PullRequestDoesNotExistException`](shapes-2.md#pullrequestdoesnotexistexception), [`PullRequestIdRequiredException`](shapes-2.md#pullrequestidrequiredexception)

### `UpdatePullRequestApprovalState`

- Updates the state of a user's approval on a pull request. The user is derived from the signed-in account when the request is made.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.UpdatePullRequestApprovalState`
- CLI: `aws codecommit update-pull-request-approval-state`
- boto3: `update_pull_request_approval_state` (client `codecommit`)
- IAM actions: `codecommit:UpdatePullRequestApprovalState`

Request (`UpdatePullRequestApprovalStateInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pullRequestId` | string | yes |  | The system-generated ID of the pull request. |
| `revisionId` | string | yes |  | The system-generated ID of the revision. |
| `approvalState` | [ApprovalState](shapes-1.md#approvalstate) | yes |  | The approval state to associate with the user on the pull request. |

Response: none

Errors: [`ApprovalStateRequiredException`](shapes-1.md#approvalstaterequiredexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidApprovalStateException`](shapes-1.md#invalidapprovalstateexception), [`InvalidPullRequestIdException`](shapes-1.md#invalidpullrequestidexception), [`InvalidRevisionIdException`](shapes-1.md#invalidrevisionidexception), [`MaximumNumberOfApprovalsExceededException`](shapes-2.md#maximumnumberofapprovalsexceededexception), [`PullRequestAlreadyClosedException`](shapes-2.md#pullrequestalreadyclosedexception), [`PullRequestCannotBeApprovedByAuthorException`](shapes-2.md#pullrequestcannotbeapprovedbyauthorexception), [`PullRequestDoesNotExistException`](shapes-2.md#pullrequestdoesnotexistexception), [`PullRequestIdRequiredException`](shapes-2.md#pullrequestidrequiredexception), [`RevisionIdRequiredException`](shapes-2.md#revisionidrequiredexception), [`RevisionNotCurrentException`](shapes-2.md#revisionnotcurrentexception)

### `UpdatePullRequestDescription`

- Replaces the contents of the description of a pull request.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.UpdatePullRequestDescription`
- CLI: `aws codecommit update-pull-request-description`
- boto3: `update_pull_request_description` (client `codecommit`)
- IAM actions: `codecommit:UpdatePullRequestDescription`

Request (`UpdatePullRequestDescriptionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pullRequestId` | string | yes |  | The system-generated ID of the pull request. To get this ID, use ListPullRequests. |
| `description` | string | yes | length 0..10240 | The updated content of the description for the pull request. This content replaces the existing description. |

Response (`UpdatePullRequestDescriptionOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `pullRequest` | [PullRequest](shapes-2.md#pullrequest) |  | Information about the updated pull request. |

Errors: [`InvalidDescriptionException`](shapes-1.md#invaliddescriptionexception), [`InvalidPullRequestIdException`](shapes-1.md#invalidpullrequestidexception), [`PullRequestAlreadyClosedException`](shapes-2.md#pullrequestalreadyclosedexception), [`PullRequestDoesNotExistException`](shapes-2.md#pullrequestdoesnotexistexception), [`PullRequestIdRequiredException`](shapes-2.md#pullrequestidrequiredexception)

### `UpdatePullRequestStatus`

- Updates the status of a pull request.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.UpdatePullRequestStatus`
- CLI: `aws codecommit update-pull-request-status`
- boto3: `update_pull_request_status` (client `codecommit`)
- IAM actions: `codecommit:UpdatePullRequestStatus`

Request (`UpdatePullRequestStatusInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pullRequestId` | string | yes |  | The system-generated ID of the pull request. To get this ID, use ListPullRequests. |
| `pullRequestStatus` | [PullRequestStatusEnum](shapes-2.md#pullrequeststatusenum) | yes |  | The status of the pull request. The only valid operations are to update the status from `OPEN` to `OPEN`, `OPEN` to `CLOSED` or from `CLOSED` to `CLOSED`. |

Response (`UpdatePullRequestStatusOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `pullRequest` | [PullRequest](shapes-2.md#pullrequest) |  | Information about the pull request. |

Errors: [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidPullRequestIdException`](shapes-1.md#invalidpullrequestidexception), [`InvalidPullRequestStatusException`](shapes-1.md#invalidpullrequeststatusexception), [`InvalidPullRequestStatusUpdateException`](shapes-1.md#invalidpullrequeststatusupdateexception), [`PullRequestDoesNotExistException`](shapes-2.md#pullrequestdoesnotexistexception), [`PullRequestIdRequiredException`](shapes-2.md#pullrequestidrequiredexception), [`PullRequestStatusRequiredException`](shapes-2.md#pullrequeststatusrequiredexception)

### `UpdatePullRequestTitle`

- Replaces the title of a pull request.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.UpdatePullRequestTitle`
- CLI: `aws codecommit update-pull-request-title`
- boto3: `update_pull_request_title` (client `codecommit`)
- IAM actions: `codecommit:UpdatePullRequestTitle`

Request (`UpdatePullRequestTitleInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pullRequestId` | string | yes |  | The system-generated ID of the pull request. To get this ID, use ListPullRequests. |
| `title` | string | yes | length 0..150 | The updated title of the pull request. This replaces the existing title. |

Response (`UpdatePullRequestTitleOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `pullRequest` | [PullRequest](shapes-2.md#pullrequest) |  | Information about the updated pull request. |

Errors: [`InvalidPullRequestIdException`](shapes-1.md#invalidpullrequestidexception), [`InvalidTitleException`](shapes-1.md#invalidtitleexception), [`PullRequestAlreadyClosedException`](shapes-2.md#pullrequestalreadyclosedexception), [`PullRequestDoesNotExistException`](shapes-2.md#pullrequestdoesnotexistexception), [`PullRequestIdRequiredException`](shapes-2.md#pullrequestidrequiredexception), [`TitleRequiredException`](shapes-2.md#titlerequiredexception)

### `UpdateRepositoryDescription`

- Sets or changes the comment or description for a repository.<br>Note:<br>The description field for a repository accepts all HTML characters and all valid Unicode characters. Applications that do not HTML-encode the description and display it in a webpage can expose users to potentially malicious code. Make sure that you HTML-encode the description field in any application that uses this API to display the repository description on a webpage.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.UpdateRepositoryDescription`
- CLI: `aws codecommit update-repository-description`
- boto3: `update_repository_description` (client `codecommit`)
- IAM actions: `codecommit:UpdateRepositoryDescription`

Request (`UpdateRepositoryDescriptionInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository to set or change the comment or description for. |
| `repositoryDescription` | string | no | length 0..1000 | The new comment or description for the specified repository. Repository descriptions are limited to 1,000 characters. |

Response: none

Errors: [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidRepositoryDescriptionException`](shapes-1.md#invalidrepositorydescriptionexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception)

### `UpdateRepositoryEncryptionKey`

- Updates the Key Management Service encryption key used to encrypt and decrypt a CodeCommit repository.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.UpdateRepositoryEncryptionKey`
- CLI: `aws codecommit update-repository-encryption-key`
- boto3: `update_repository_encryption_key` (client `codecommit`)
- IAM actions: `codecommit:UpdateRepositoryEncryptionKey`

Request (`UpdateRepositoryEncryptionKeyInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository for which you want to update the KMS encryption key used to encrypt and decrypt the repository. |
| `kmsKeyId` | string | yes | pattern `^[a-zA-Z0-9:/_-]+$` | The ID of the encryption key. You can view the ID of an encryption key in the KMS console, or use the KMS APIs to programmatically retrieve a key ID. For more information about acceptable values for keyID, see [KeyId](https://docs.aws.amazon.com/kms/latest/APIReference/API_Decrypt.html#KMS-Decrypt-request-KeyId) in the Decrypt API description in the Key Management Service API Reference. |

Response (`UpdateRepositoryEncryptionKeyOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `repositoryId` | string |  | The ID of the repository. |
| `kmsKeyId` | string | pattern `^[a-zA-Z0-9:/_-]+$` | The ID of the encryption key. |
| `originalKmsKeyId` | string | pattern `^[a-zA-Z0-9:/_-]+$` | The ID of the encryption key formerly used to encrypt and decrypt the repository. |

Errors: [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyInvalidIdException`](shapes-1.md#encryptionkeyinvalididexception), [`EncryptionKeyInvalidUsageException`](shapes-1.md#encryptionkeyinvalidusageexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyRequiredException`](shapes-1.md#encryptionkeyrequiredexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception)

### `UpdateRepositoryName`

- Renames a repository. The repository name must be unique across the calling Amazon Web Services account. Repository names are limited to 100 alphanumeric, dash, and underscore characters, and cannot include certain characters. The suffix .git is prohibited. For more information about the limits on repository names, see [Quotas](https://docs.aws.amazon.com/codecommit/latest/userguide/limits.html) in the CodeCommit User Guide.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.UpdateRepositoryName`
- CLI: `aws codecommit update-repository-name`
- boto3: `update_repository_name` (client `codecommit`)
- IAM actions: `codecommit:TagResource`, `codecommit:UpdateRepositoryName`

Request (`UpdateRepositoryNameInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `oldName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The current name of the repository. |
| `newName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The new name for the repository. |

Response: none

Errors: [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameExistsException`](shapes-2.md#repositorynameexistsexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codecommit/service/2015-04-13/codecommit-2015-04-13.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codecommit.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/codecommit/2015-04-13/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/codecommit/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
