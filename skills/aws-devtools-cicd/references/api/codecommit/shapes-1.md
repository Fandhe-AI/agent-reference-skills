---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codecommit/service/2015-04-13/codecommit-2015-04-13.json
---

# AWS CodeCommit data types (codecommit) (part 1/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `codecommit`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codecommit/service/2015-04-13/codecommit-2015-04-13.json#L35-L49 (shape `ActorDoesNotExistException`, lines 35-49 of the model file, verbatim):

```json
    "com.amazonaws.codecommit#ActorDoesNotExistException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "com.amazonaws.codecommit#Message",
          "traits": {
            "smithy.api#documentation": "<p>Any message associated with the exception.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The specified Amazon Resource Name (ARN) does not exist in the Amazon Web Services account.</p>",
        "smithy.api#error": "client"
      }
    },
```

## Options / Props

### ActorDoesNotExistException

- Kind: structure (error, client)
- The specified Amazon Resource Name (ARN) does not exist in the Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### Approval

- Kind: structure
- Returns information about a specific approval on a pull request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `userArn` | string | no |  | The Amazon Resource Name (ARN) of the user. |
| `approvalState` | [ApprovalState](shapes-1.md#approvalstate) | no |  | The state of the approval, APPROVE or REVOKE. REVOKE states are not stored. |

### ApprovalRuleContentRequiredException

- Kind: structure (error, client)
- The content for the approval rule is empty. You must provide some content for an approval rule. The content cannot be null.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### ApprovalRuleDoesNotExistException

- Kind: structure (error, client)
- The specified approval rule does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### ApprovalRuleEventMetadata

- Kind: structure
- Returns information about an event for an approval rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `approvalRuleName` | string | no | length 1..100 | The name of the approval rule. |
| `approvalRuleId` | string | no |  | The system-generated ID of the approval rule. |
| `approvalRuleContent` | string | no | length 1..3000 | The content of the approval rule. |

### ApprovalRuleNameAlreadyExistsException

- Kind: structure (error, client)
- An approval rule with that name already exists. Approval rule names must be unique within the scope of a pull request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### ApprovalRuleNameRequiredException

- Kind: structure (error, client)
- An approval rule name is required, but was not specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### ApprovalRuleTemplate

- Kind: structure
- Returns information about an approval rule template.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `approvalRuleTemplateId` | string | no |  | The system-generated ID of the approval rule template. |
| `approvalRuleTemplateName` | string | no | length 1..100 | The name of the approval rule template. |
| `approvalRuleTemplateDescription` | string | no | length 0..1000 | The description of the approval rule template. |
| `approvalRuleTemplateContent` | string | no | length 1..3000 | The content of the approval rule template. |
| `ruleContentSha256` | string | no |  | The SHA-256 hash signature for the content of the approval rule template. |
| `lastModifiedDate` | timestamp | no |  | The date the approval rule template was most recently changed, in timestamp format. |
| `creationDate` | timestamp | no |  | The date the approval rule template was created, in timestamp format. |
| `lastModifiedUser` | string | no |  | The Amazon Resource Name (ARN) of the user who made the most recent changes to the approval rule template. |

### ApprovalRuleTemplateContentRequiredException

- Kind: structure (error, client)
- The content for the approval rule template is empty. You must provide some content for an approval rule template. The content cannot be null.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### ApprovalRuleTemplateDoesNotExistException

- Kind: structure (error, client)
- The specified approval rule template does not exist. Verify that the name is correct and that you are signed in to the Amazon Web Services Region where the template was created, and then try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### ApprovalRuleTemplateInUseException

- Kind: structure (error, client)
- The approval rule template is associated with one or more repositories. You cannot delete a template that is associated with a repository. Remove all associations, and then try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### ApprovalRuleTemplateNameAlreadyExistsException

- Kind: structure (error, client)
- You cannot create an approval rule template with that name because a template with that name already exists in this Amazon Web Services Region for your Amazon Web Services account. Approval rule template names must be unique.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### ApprovalRuleTemplateNameRequiredException

- Kind: structure (error, client)
- An approval rule template name is required, but was not specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### ApprovalState

- Kind: enum

| Value | Description |
|---|---|
| `APPROVE` |  |
| `REVOKE` |  |

### ApprovalStateChangedEventMetadata

- Kind: structure
- Returns information about a change in the approval state for a pull request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `revisionId` | string | no |  | The revision ID of the pull request when the approval state changed. |
| `approvalStatus` | [ApprovalState](shapes-1.md#approvalstate) | no |  | The approval status for the pull request. |

### ApprovalStateRequiredException

- Kind: structure (error, client)
- An approval state is required, but was not specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### AuthorDoesNotExistException

- Kind: structure (error, client)
- The specified Amazon Resource Name (ARN) does not exist in the Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### BatchAssociateApprovalRuleTemplateWithRepositoriesError

- Kind: structure
- Returns information about errors in a BatchAssociateApprovalRuleTemplateWithRepositories operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | no | length 1..100; pattern `^[\w\.-]+$` | The name of the repository where the association was not made. |
| `errorCode` | string | no |  | An error code that specifies whether the repository name was not valid or not found. |
| `errorMessage` | string | no |  | An error message that provides details about why the repository name was not found or not valid. |

### BatchDescribeMergeConflictsError

- Kind: structure
- Returns information about errors in a BatchDescribeMergeConflicts operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filePath` | string | yes |  | The path to the file. |
| `exceptionName` | string | yes |  | The name of the exception. |
| `message` | string | yes |  | The message provided by the exception. |

### BatchDisassociateApprovalRuleTemplateFromRepositoriesError

- Kind: structure
- Returns information about errors in a BatchDisassociateApprovalRuleTemplateFromRepositories operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | no | length 1..100; pattern `^[\w\.-]+$` | The name of the repository where the association with the template was not able to be removed. |
| `errorCode` | string | no |  | An error code that specifies whether the repository name was not valid or not found. |
| `errorMessage` | string | no |  | An error message that provides details about why the repository name was either not found or not valid. |

### BatchGetCommitsError

- Kind: structure
- Returns information about errors in a BatchGetCommits operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `commitId` | string | no |  | A commit ID that either could not be found or was not in a valid format. |
| `errorCode` | string | no |  | An error code that specifies whether the commit ID was not valid or not found. |
| `errorMessage` | string | no |  | An error message that provides detail about why the commit ID either was not found or was not valid. |

### BatchGetRepositoriesError

- Kind: structure
- Returns information about errors in a BatchGetRepositories operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryId` | string | no |  | The ID of a repository that either could not be found or was not in a valid state. |
| `repositoryName` | string | no | length 1..100; pattern `^[\w\.-]+$` | The name of a repository that either could not be found or was not in a valid state. |
| `errorCode` | [BatchGetRepositoriesErrorCodeEnum](shapes-1.md#batchgetrepositorieserrorcodeenum) | no |  | An error code that specifies the type of failure. |
| `errorMessage` | string | no |  | An error message that provides detail about why the repository either was not found or was not in a valid state. |

### BatchGetRepositoriesErrorCodeEnum

- Kind: enum

| Value | Description |
|---|---|
| `EncryptionIntegrityChecksFailedException` |  |
| `EncryptionKeyAccessDeniedException` |  |
| `EncryptionKeyDisabledException` |  |
| `EncryptionKeyNotFoundException` |  |
| `EncryptionKeyUnavailableException` |  |
| `RepositoryDoesNotExistException` |  |

### BeforeCommitIdAndAfterCommitIdAreSameException

- Kind: structure (error, client)
- The before commit ID and the after commit ID are the same, which is not valid. The before commit ID and the after commit ID must be different commit IDs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### BlobIdDoesNotExistException

- Kind: structure (error, client)
- The specified blob does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### BlobIdRequiredException

- Kind: structure (error, client)
- A blob ID is required, but was not specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### BlobMetadata

- Kind: structure
- Returns information about a specific Git blob object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `blobId` | string | no |  | The full ID of the blob. |
| `path` | string | no |  | The path to the blob and associated file name, if any. |
| `mode` | string | no |  | The file mode permissions of the blob. File mode permission codes include:<br>- `100644` indicates read/write<br>- `100755` indicates read/write/execute<br>- `160000` indicates a submodule<br>- `120000` indicates a symlink |

### BranchDoesNotExistException

- Kind: structure (error, client)
- The specified branch does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### BranchInfo

- Kind: structure
- Returns information about a branch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `branchName` | string | no | length 1..256 | The name of the branch. |
| `commitId` | string | no |  | The ID of the last commit made to the branch. |

### BranchNameExistsException

- Kind: structure (error, client)
- Cannot create the branch with the specified name because the commit conflicts with an existing branch with the same name. Branch names must be unique.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### BranchNameIsTagNameException

- Kind: structure (error, client)
- The specified branch name is not valid because it is a tag name. Enter the name of a branch in the repository. For a list of valid branch names, use ListBranches.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### BranchNameRequiredException

- Kind: structure (error, client)
- A branch name is required, but was not specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### CannotDeleteApprovalRuleFromTemplateException

- Kind: structure (error, client)
- The approval rule cannot be deleted from the pull request because it was created by an approval rule template and applied to the pull request automatically.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### CannotModifyApprovalRuleFromTemplateException

- Kind: structure (error, client)
- The approval rule cannot be modified for the pull request because it was created by an approval rule template and applied to the pull request automatically.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### ChangeTypeEnum

- Kind: enum

| Value | Description |
|---|---|
| `A` |  |
| `M` |  |
| `D` |  |

### ClientRequestTokenRequiredException

- Kind: structure (error, client)
- A client request token is required. A client request token is an unique, client-generated idempotency token that, when provided in a request, ensures the request cannot be repeated with a changed parameter. If a request is received with the same parameters and a token is included, the request returns information about the initial request that used that token.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### Comment

- Kind: structure
- Returns information about a specific comment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `commentId` | string | no |  | The system-generated comment ID. |
| `content` | string | no |  | The content of the comment. |
| `inReplyTo` | string | no |  | The ID of the comment for which this comment is a reply, if any. |
| `creationDate` | timestamp | no |  | The date and time the comment was created, in timestamp format. |
| `lastModifiedDate` | timestamp | no |  | The date and time the comment was most recently modified, in timestamp format. |
| `authorArn` | string | no |  | The Amazon Resource Name (ARN) of the person who posted the comment. |
| `deleted` | boolean | no | model default `false` | A Boolean value indicating whether the comment has been deleted. |
| `clientRequestToken` | string | no |  | A unique, client-generated idempotency token that, when provided in a request, ensures the request cannot be repeated with a changed parameter. If a request is received with the same parameters and a token is included, the request returns information about the initial request that used that token. |
| `callerReactions` | list<string> | no |  | The emoji reactions to a comment, if any, submitted by the user whose credentials are associated with the call to the API. |
| `reactionCounts` | map<string, integer> | no |  | A string to integer map that represents the number of individual users who have responded to a comment with the specified reactions. |

### CommentContentRequiredException

- Kind: structure (error, client)
- The comment is empty. You must provide some content for a comment. The content cannot be null.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### CommentContentSizeLimitExceededException

- Kind: structure (error, client)
- The comment is too large. Comments are limited to 10,240 characters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### CommentDeletedException

- Kind: structure (error, client)
- This comment has already been deleted. You cannot edit or delete a deleted comment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### CommentDoesNotExistException

- Kind: structure (error, client)
- No comment exists with the provided ID. Verify that you have used the correct ID, and then try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### CommentIdRequiredException

- Kind: structure (error, client)
- The comment ID is missing or null. A comment ID is required.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### CommentNotCreatedByCallerException

- Kind: structure (error, client)
- You cannot modify or delete this comment. Only comment authors can modify or delete their comments.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### CommitDoesNotExistException

- Kind: structure (error, client)
- The specified commit does not exist or no commit was specified, and the specified repository has no default branch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### CommitIdDoesNotExistException

- Kind: structure (error, client)
- The specified commit ID does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### CommitIdRequiredException

- Kind: structure (error, client)
- A commit ID was not specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### CommitIdsLimitExceededException

- Kind: structure (error, client)
- The maximum number of allowed commit IDs in a batch request is 100. Verify that your batch requests contains no more than 100 commit IDs, and then try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### CommitIdsListRequiredException

- Kind: structure (error, client)
- A list of commit IDs is required, but was either not specified or the list was empty.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### CommitMessageLengthExceededException

- Kind: structure (error, client)
- The commit message is too long. Provide a shorter string.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### CommitRequiredException

- Kind: structure (error, client)
- A commit was not specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### ConcurrentReferenceUpdateException

- Kind: structure (error, client)
- The merge cannot be completed because the target branch has been modified. Another user might have modified the target branch while the merge was in progress. Wait a few minutes, and then try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### ConflictDetailLevelTypeEnum

- Kind: enum

| Value | Description |
|---|---|
| `FILE_LEVEL` |  |
| `LINE_LEVEL` |  |

### ConflictResolutionStrategyTypeEnum

- Kind: enum

| Value | Description |
|---|---|
| `NONE` |  |
| `ACCEPT_SOURCE` |  |
| `ACCEPT_DESTINATION` |  |
| `AUTOMERGE` |  |

### DefaultBranchCannotBeDeletedException

- Kind: structure (error, client)
- The specified branch is the default branch for the repository, and cannot be deleted. To delete this branch, you must first set another branch as the default branch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### DeleteFileEntry

- Kind: structure
- A file that is deleted as part of a commit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filePath` | string | yes |  | The full path of the file to be deleted, including the name of the file. |

### DiffChange

- Kind: structure
- A single line-level entry in a diff hunk. Each `DiffChange` describes one line and its change type: unchanged context, an addition in the after blob, or a deletion from the before blob.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [DiffChangeType](shapes-1.md#diffchangetype) | no |  | The type of change for this line. Possible values:<br>- `CONTEXT` – Unchanged line included for surrounding context.<br>- `ADD` – Line added in the after blob.<br>- `DELETE` – Line removed from the before blob. |
| `beforeLineNumber` | integer | no |  | The 1-based line number in the before blob. This field is omitted for `ADD` lines. |
| `afterLineNumber` | integer | no |  | The 1-based line number in the after blob. This field is omitted for `DELETE` lines. |
| `content` | string | no |  | The text content of the line, without the trailing newline. |

### DiffChangeType

- Kind: enum

| Value | Description |
|---|---|
| `CONTEXT` |  |
| `ADD` |  |
| `DELETE` |  |

### DiffHunk

- Kind: structure
- A contiguous run of changed lines from a blob diff, together with any surrounding unchanged context lines. Hunks are returned in order from the start of the file to the end. Adjacent or overlapping hunks are merged into a single hunk in the response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `beforeStartLine` | integer | no |  | The 1-based line number in the before blob where this hunk begins. When the hunk consists entirely of additions, `beforeLineCount` is `0`. |
| `beforeLineCount` | integer | no |  | The number of lines from the before blob covered by this hunk, including any context lines. |
| `afterStartLine` | integer | no |  | The 1-based line number in the after blob where this hunk begins. When the hunk consists entirely of deletions, `afterLineCount` is `0`. |
| `afterLineCount` | integer | no |  | The number of lines from the after blob covered by this hunk, including any context lines. |
| `changes` | list<[DiffChange](shapes-1.md#diffchange)> | no | length 0..25000 | An ordered list of line-level changes that make up this hunk. Each entry indicates whether the line is unchanged context, an addition, or a deletion. |

### Difference

- Kind: structure
- Returns information about a set of differences for a commit specifier.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `beforeBlob` | [BlobMetadata](shapes-1.md#blobmetadata) | no |  | Information about a `beforeBlob` data type object, including the ID, the file mode permission code, and the path. |
| `afterBlob` | [BlobMetadata](shapes-1.md#blobmetadata) | no |  | Information about an `afterBlob` data type object, including the ID, the file mode permission code, and the path. |
| `changeType` | [ChangeTypeEnum](shapes-1.md#changetypeenum) | no |  | Whether the change type of the difference is an addition (A), deletion (D), or modification (M). |

### DirectoryNameConflictsWithFileNameException

- Kind: structure (error, client)
- A file cannot be added to the repository because the specified path name has the same name as a file that already exists in this repository. Either provide a different name for the file, or specify a different path for the file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### EncryptionIntegrityChecksFailedException

- Kind: structure (error, server)
- An encryption integrity check failed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### EncryptionKeyAccessDeniedException

- Kind: structure (error, client)
- An encryption key could not be accessed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### EncryptionKeyDisabledException

- Kind: structure (error, client)
- The encryption key is disabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### EncryptionKeyInvalidIdException

- Kind: structure (error, client)
- The Key Management Service encryption key is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### EncryptionKeyInvalidUsageException

- Kind: structure (error, client)
- A KMS encryption key was used to try and encrypt or decrypt a repository, but either the repository or the key was not in a valid state to support the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### EncryptionKeyNotFoundException

- Kind: structure (error, client)
- No encryption key was found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### EncryptionKeyRequiredException

- Kind: structure (error, client)
- A KMS encryption key ID is required but was not specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### EncryptionKeyUnavailableException

- Kind: structure (error, client)
- The encryption key is not available.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### Evaluation

- Kind: structure
- Returns information about the approval rules applied to a pull request and whether conditions have been met.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `approved` | boolean | no | model default `false` | Whether the state of the pull request is approved. |
| `overridden` | boolean | no | model default `false` | Whether the approval rule requirements for the pull request have been overridden and no longer need to be met. |
| `approvalRulesSatisfied` | list<string> | no |  | The names of the approval rules that have had their conditions met. |
| `approvalRulesNotSatisfied` | list<string> | no |  | The names of the approval rules that have not had their conditions met. |

### File

- Kind: structure
- Returns information about a file in a repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `blobId` | string | no |  | The blob ID that contains the file information. |
| `absolutePath` | string | no |  | The fully qualified path to the file in the repository. |
| `relativePath` | string | no |  | The relative path of the file from the folder where the query originated. |
| `fileMode` | [FileModeTypeEnum](shapes-1.md#filemodetypeenum) | no |  | The extrapolated file mode permissions for the file. Valid values include EXECUTABLE and NORMAL. |

### FileContentAndSourceFileSpecifiedException

- Kind: structure (error, client)
- The commit cannot be created because both a source file and file content have been specified for the same file. You cannot provide both. Either specify a source file or provide the file content directly.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### FileContentRequiredException

- Kind: structure (error, client)
- The file cannot be added because it is empty. Empty files cannot be added to the repository with this API.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### FileContentSizeLimitExceededException

- Kind: structure (error, client)
- The file cannot be added because it is too large. The maximum file size is 6 MB, and the combined file content change size is 7 MB. Consider making these changes using a Git client.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### FileDoesNotExistException

- Kind: structure (error, client)
- The specified file does not exist. Verify that you have used the correct file name, full path, and extension.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### FileEntryRequiredException

- Kind: structure (error, client)
- The commit cannot be created because no files have been specified as added, updated, or changed (PutFile or DeleteFile) for the commit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### FileMetadata

- Kind: structure
- A file to be added, updated, or deleted as part of a commit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `absolutePath` | string | no |  | The full path to the file to be added or updated, including the name of the file. |
| `blobId` | string | no |  | The blob ID that contains the file information. |
| `fileMode` | [FileModeTypeEnum](shapes-1.md#filemodetypeenum) | no |  | The extrapolated file mode permissions for the file. Valid values include EXECUTABLE and NORMAL. |

### FileModeRequiredException

- Kind: structure (error, client)
- The commit cannot be created because no file mode has been specified. A file mode is required to update mode permissions for a file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### FileModeTypeEnum

- Kind: enum

| Value | Description |
|---|---|
| `EXECUTABLE` |  |
| `NORMAL` |  |
| `SYMLINK` |  |

### FileModes

- Kind: structure
- Information about file modes in a merge or pull request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | [FileModeTypeEnum](shapes-1.md#filemodetypeenum) | no |  | The file mode of a file in the source of a merge or pull request. |
| `destination` | [FileModeTypeEnum](shapes-1.md#filemodetypeenum) | no |  | The file mode of a file in the destination of a merge or pull request. |
| `base` | [FileModeTypeEnum](shapes-1.md#filemodetypeenum) | no |  | The file mode of a file in the base of a merge or pull request. |

### FileNameConflictsWithDirectoryNameException

- Kind: structure (error, client)
- A file cannot be added to the repository because the specified file name has the same name as a directory in this repository. Either provide another name for the file, or add the file in a directory that does not match the file name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### FilePathConflictsWithSubmodulePathException

- Kind: structure (error, client)
- The commit cannot be created because a specified file path points to a submodule. Verify that the destination files have valid file paths that do not point to a submodule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### FileSizes

- Kind: structure
- Information about the size of files in a merge or pull request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | long | no | model default `0` | The size of a file in the source of a merge or pull request. |
| `destination` | long | no | model default `0` | The size of a file in the destination of a merge or pull request. |
| `base` | long | no | model default `0` | The size of a file in the base of a merge or pull request. |

### FileTooLargeException

- Kind: structure (error, client)
- The specified file exceeds the file size limit for CodeCommit. For more information about limits in CodeCommit, see [Quotas](https://docs.aws.amazon.com/codecommit/latest/userguide/limits.html) in the CodeCommit User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### Folder

- Kind: structure
- Returns information about a folder in a repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `treeId` | string | no |  | The full SHA-1 pointer of the tree information for the commit that contains the folder. |
| `absolutePath` | string | no |  | The fully qualified path of the folder in the repository. |
| `relativePath` | string | no |  | The relative path of the specified folder from the folder where the query originated. |

### FolderContentSizeLimitExceededException

- Kind: structure (error, client)
- The commit cannot be created because at least one of the overall changes in the commit results in a folder whose contents exceed the limit of 6 MB. Either reduce the number and size of your changes, or split the changes across multiple folders.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### FolderDoesNotExistException

- Kind: structure (error, client)
- The specified folder does not exist. Either the folder name is not correct, or you did not enter the full path to the folder.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### IdempotencyParameterMismatchException

- Kind: structure (error, client)
- The client request token is not valid. Either the token is not in a valid format, or the token has been used in a previous request and cannot be reused.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidActorArnException

- Kind: structure (error, client)
- The Amazon Resource Name (ARN) is not valid. Make sure that you have provided the full ARN for the user who initiated the change for the pull request, and then try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidApprovalRuleContentException

- Kind: structure (error, client)
- The content for the approval rule is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidApprovalRuleNameException

- Kind: structure (error, client)
- The name for the approval rule is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidApprovalRuleTemplateContentException

- Kind: structure (error, client)
- The content of the approval rule template is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidApprovalRuleTemplateDescriptionException

- Kind: structure (error, client)
- The description for the approval rule template is not valid because it exceeds the maximum characters allowed for a description. For more information about limits in CodeCommit, see [Quotas](https://docs.aws.amazon.com/codecommit/latest/userguide/limits.html) in the CodeCommit User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidApprovalRuleTemplateNameException

- Kind: structure (error, client)
- The name of the approval rule template is not valid. Template names must be between 1 and 100 valid characters in length. For more information about limits in CodeCommit, see [Quotas](https://docs.aws.amazon.com/codecommit/latest/userguide/limits.html) in the CodeCommit User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidApprovalStateException

- Kind: structure (error, client)
- The state for the approval is not valid. Valid values include APPROVE and REVOKE.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidAuthorArnException

- Kind: structure (error, client)
- The Amazon Resource Name (ARN) is not valid. Make sure that you have provided the full ARN for the author of the pull request, and then try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidBlobIdException

- Kind: structure (error, client)
- The specified blob is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidBranchNameException

- Kind: structure (error, client)
- The specified reference name is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidClientRequestTokenException

- Kind: structure (error, client)
- The client request token is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidCommentIdException

- Kind: structure (error, client)
- The comment ID is not in a valid format. Make sure that you have provided the full comment ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidCommitException

- Kind: structure (error, client)
- The specified commit is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidCommitIdException

- Kind: structure (error, client)
- The specified commit ID is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidConflictDetailLevelException

- Kind: structure (error, client)
- The specified conflict detail level is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidConflictResolutionException

- Kind: structure (error, client)
- The specified conflict resolution list is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidConflictResolutionStrategyException

- Kind: structure (error, client)
- The specified conflict resolution strategy is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidContinuationTokenException

- Kind: structure (error, client)
- The specified continuation token is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidDeletionParameterException

- Kind: structure (error, client)
- The specified deletion parameter is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidDescriptionException

- Kind: structure (error, client)
- The pull request description is not valid. Descriptions cannot be more than 1,000 characters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidDestinationCommitSpecifierException

- Kind: structure (error, client)
- The destination commit specifier is not valid. You must provide a valid branch name, tag, or full commit ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidEmailException

- Kind: structure (error, client)
- The specified email address either contains one or more characters that are not allowed, or it exceeds the maximum number of characters allowed for an email address.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidFileLocationException

- Kind: structure (error, client)
- The location of the file is not valid. Make sure that you include the file name and extension.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidFileModeException

- Kind: structure (error, client)
- The specified file mode permission is not valid. For a list of valid file mode permissions, see PutFile.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidFilePositionException

- Kind: structure (error, client)
- The position is not valid. Make sure that the line number exists in the version of the file you want to comment on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidMaxConflictFilesException

- Kind: structure (error, client)
- The specified value for the number of conflict files to return is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidMaxMergeHunksException

- Kind: structure (error, client)
- The specified value for the number of merge hunks to return is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidMaxResultsException

- Kind: structure (error, client)
- The specified number of maximum results is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidMergeOptionException

- Kind: structure (error, client)
- The specified merge option is not valid for this operation. Not all merge strategies are supported for all operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidOrderException

- Kind: structure (error, client)
- The specified sort order is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidOverrideStatusException

- Kind: structure (error, client)
- The override status is not valid. Valid statuses are OVERRIDE and REVOKE.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidParentCommitIdException

- Kind: structure (error, client)
- The parent commit ID is not valid. The commit ID cannot be empty, and must match the head commit ID for the branch of the repository where you want to add or update a file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidPathException

- Kind: structure (error, client)
- The specified path is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidPullRequestEventTypeException

- Kind: structure (error, client)
- The pull request event type is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidPullRequestIdException

- Kind: structure (error, client)
- The pull request ID is not valid. Make sure that you have provided the full ID and that the pull request is in the specified repository, and then try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidPullRequestStatusException

- Kind: structure (error, client)
- The pull request status is not valid. The only valid values are `OPEN` and `CLOSED`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidPullRequestStatusUpdateException

- Kind: structure (error, client)
- The pull request status update is not valid. The only valid update is from `OPEN` to `CLOSED`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidReactionUserArnException

- Kind: structure (error, client)
- The Amazon Resource Name (ARN) of the user or identity is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidReactionValueException

- Kind: structure (error, client)
- The value of the reaction is not valid. For more information, see the [CodeCommit User Guide](https://docs.aws.amazon.com/codecommit/latest/userguide/welcome.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidReferenceNameException

- Kind: structure (error, client)
- The specified reference name format is not valid. Reference names must conform to the Git references format (for example, refs/heads/main). For more information, see [Git Internals - Git References](https://git-scm.com/book/en/v2/Git-Internals-Git-References) or consult your Git documentation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidRelativeFileVersionEnumException

- Kind: structure (error, client)
- Either the enum is not in a valid format, or the specified file version enum is not valid in respect to the current file version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidReplacementContentException

- Kind: structure (error, client)
- Automerge was specified for resolving the conflict, but the replacement type is not valid or content is missing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidReplacementTypeException

- Kind: structure (error, client)
- Automerge was specified for resolving the conflict, but the specified replacement type is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidRepositoryDescriptionException

- Kind: structure (error, client)
- The specified repository description is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidRepositoryNameException

- Kind: structure (error, client)
- A specified repository name is not valid.<br>Note:<br>This exception occurs only when a specified repository name is not valid. Other exceptions occur when a required repository parameter is missing, or when a specified repository does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidRepositoryTriggerBranchNameException

- Kind: structure (error, client)
- One or more branch names specified for the trigger is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidRepositoryTriggerCustomDataException

- Kind: structure (error, client)
- The custom data provided for the trigger is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidRepositoryTriggerDestinationArnException

- Kind: structure (error, client)
- The Amazon Resource Name (ARN) for the trigger is not valid for the specified destination. The most common reason for this error is that the ARN does not meet the requirements for the service type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidRepositoryTriggerEventsException

- Kind: structure (error, client)
- One or more events specified for the trigger is not valid. Check to make sure that all events specified match the requirements for allowed events.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidRepositoryTriggerNameException

- Kind: structure (error, client)
- The name of the trigger is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidRepositoryTriggerRegionException

- Kind: structure (error, client)
- The Amazon Web Services Region for the trigger target does not match the Amazon Web Services Region for the repository. Triggers must be created in the same Amazon Web Services Region as the target for the trigger.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidResourceArnException

- Kind: structure (error, client)
- The value for the resource ARN is not valid. For more information about resources in CodeCommit, see [CodeCommit Resources and Operations](https://docs.aws.amazon.com/codecommit/latest/userguide/auth-and-access-control-iam-access-control-identity-based.html#arn-formats) in the CodeCommit User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidRevisionIdException

- Kind: structure (error, client)
- The revision ID is not valid. Use GetPullRequest to determine the value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidRuleContentSha256Exception

- Kind: structure (error, client)
- The SHA-256 hash signature for the rule content is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidSortByException

- Kind: structure (error, client)
- The specified sort by value is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidSourceCommitSpecifierException

- Kind: structure (error, client)
- The source commit specifier is not valid. You must provide a valid branch name, tag, or full commit ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidSystemTagUsageException

- Kind: structure (error, client)
- The specified tag is not valid. Key names cannot be prefixed with aws:.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidTagKeysListException

- Kind: structure (error, client)
- The list of tags is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidTagsMapException

- Kind: structure (error, client)
- The map of tags is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidTargetBranchException

- Kind: structure (error, client)
- The specified target branch is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidTargetException

- Kind: structure (error, client)
- The target for the pull request is not valid. A target must contain the full values for the repository name, source branch, and destination branch for the pull request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidTargetsException

- Kind: structure (error, client)
- The targets for the pull request is not valid or not in a valid format. Targets are a list of target objects. Each target object must contain the full values for the repository name, source branch, and destination branch for a pull request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### InvalidTitleException

- Kind: structure (error, client)
- The title of the pull request is not valid. Pull request titles cannot exceed 100 characters in length.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### IsBinaryFile

- Kind: structure
- Information about whether a file is binary or textual in a merge or pull request operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | boolean | no |  | The binary or non-binary status of file in the source of a merge or pull request. |
| `destination` | boolean | no |  | The binary or non-binary status of a file in the destination of a merge or pull request. |
| `base` | boolean | no |  | The binary or non-binary status of a file in the base of a merge or pull request. |

### ManualMergeRequiredException

- Kind: structure (error, client)
- The pull request cannot be merged automatically into the destination branch. You must manually merge the branches and resolve any conflicts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codecommit/service/2015-04-13/codecommit-2015-04-13.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
