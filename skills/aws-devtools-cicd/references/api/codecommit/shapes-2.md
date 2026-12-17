---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codecommit/service/2015-04-13/codecommit-2015-04-13.json
---

# AWS CodeCommit data types (codecommit) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `codecommit`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codecommit/service/2015-04-13/codecommit-2015-04-13.json#L13134-L13147 (shape `PullRequestStatusChangedEventMetadata`, lines 13134-13147 of the model file, verbatim):

```json
    "com.amazonaws.codecommit#PullRequestStatusChangedEventMetadata": {
      "type": "structure",
      "members": {
        "pullRequestStatus": {
          "target": "com.amazonaws.codecommit#PullRequestStatusEnum",
          "traits": {
            "smithy.api#documentation": "<p>The changed status of the pull request.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Information about a change to the status of a pull request.</p>"
      }
    },
```

## Options / Props

### ApprovalRule

- Kind: structure
- Returns information about an approval rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `approvalRuleId` | string | no |  | The system-generated ID of the approval rule. |
| `approvalRuleName` | string | no | length 1..100 | The name of the approval rule. |
| `approvalRuleContent` | string | no | length 1..3000 | The content of the approval rule. |
| `ruleContentSha256` | string | no |  | The SHA-256 hash signature for the content of the approval rule. |
| `lastModifiedDate` | timestamp | no |  | The date the approval rule was most recently changed, in timestamp format. |
| `creationDate` | timestamp | no |  | The date the approval rule was created, in timestamp format. |
| `lastModifiedUser` | string | no |  | The Amazon Resource Name (ARN) of the user who made the most recent changes to the approval rule. |
| `originApprovalRuleTemplate` | [OriginApprovalRuleTemplate](shapes-2.md#originapprovalruletemplate) | no |  | The approval rule template used to create the rule. |

### ApprovalRuleOverriddenEventMetadata

- Kind: structure
- Returns information about an override event for approval rules for a pull request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `revisionId` | string | no |  | The revision ID of the pull request when the override event occurred. |
| `overrideStatus` | [OverrideStatus](shapes-2.md#overridestatus) | no |  | The status of the override event. |

### CommentsForComparedCommit

- Kind: structure
- Returns information about comments on the comparison between two commits.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | no | length 1..100; pattern `^[\w\.-]+$` | The name of the repository that contains the compared commits. |
| `beforeCommitId` | string | no |  | The full commit ID of the commit used to establish the before of the comparison. |
| `afterCommitId` | string | no |  | The full commit ID of the commit used to establish the after of the comparison. |
| `beforeBlobId` | string | no |  | The full blob ID of the commit used to establish the before of the comparison. |
| `afterBlobId` | string | no |  | The full blob ID of the commit used to establish the after of the comparison. |
| `location` | [Location](shapes-2.md#location) | no |  | Location information about the comment on the comparison, including the file name, line number, and whether the version of the file where the comment was made is BEFORE or AFTER. |
| `comments` | list<[Comment](shapes-1.md#comment)> | no |  | An array of comment objects. Each comment object contains information about a comment on the comparison between commits. |

### CommentsForPullRequest

- Kind: structure
- Returns information about comments on a pull request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pullRequestId` | string | no |  | The system-generated ID of the pull request. |
| `repositoryName` | string | no | length 1..100; pattern `^[\w\.-]+$` | The name of the repository that contains the pull request. |
| `beforeCommitId` | string | no |  | The full commit ID of the commit that was the tip of the destination branch when the pull request was created. This commit is superceded by the after commit in the source branch when and if you merge the source branch into the destination branch. |
| `afterCommitId` | string | no |  | The full commit ID of the commit that was the tip of the source branch at the time the comment was made. |
| `beforeBlobId` | string | no |  | The full blob ID of the file on which you want to comment on the destination commit. |
| `afterBlobId` | string | no |  | The full blob ID of the file on which you want to comment on the source commit. |
| `location` | [Location](shapes-2.md#location) | no |  | Location information about the comment on the pull request, including the file name, line number, and whether the version of the file where the comment was made is BEFORE (destination branch) or AFTER (source branch). |
| `comments` | list<[Comment](shapes-1.md#comment)> | no |  | An array of comment objects. Each comment object contains information about a comment on the pull request. |

### Commit

- Kind: structure
- Returns information about a specific commit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `commitId` | string | no |  | The full SHA ID of the specified commit. |
| `treeId` | string | no |  | Tree information for the specified commit. |
| `parents` | list<string> | no |  | A list of parent commits for the specified commit. Each parent commit ID is the full commit ID. |
| `message` | string | no |  | The commit message associated with the specified commit. |
| `author` | [UserInfo](shapes-2.md#userinfo) | no |  | Information about the author of the specified commit. Information includes the date in timestamp format with GMT offset, the name of the author, and the email address for the author, as configured in Git. |
| `committer` | [UserInfo](shapes-2.md#userinfo) | no |  | Information about the person who committed the specified commit, also known as the committer. Information includes the date in timestamp format with GMT offset, the name of the committer, and the email address for the committer, as configured in Git.<br>For more information about the difference between an author and a committer in Git, see [Viewing the Commit History](http://git-scm.com/book/ch2-3.html) in Pro Git by Scott Chacon and Ben Straub. |
| `additionalData` | string | no |  | Any other data associated with the specified commit. |

### Conflict

- Kind: structure
- Information about conflicts in a merge operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `conflictMetadata` | [ConflictMetadata](shapes-2.md#conflictmetadata) | no |  | Metadata about a conflict in a merge operation. |
| `mergeHunks` | list<[MergeHunk](shapes-2.md#mergehunk)> | no |  | A list of hunks that contain the differences between files or lines causing the conflict. |

### ConflictMetadata

- Kind: structure
- Information about the metadata for a conflict in a merge operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filePath` | string | no |  | The path of the file that contains conflicts. |
| `fileSizes` | [FileSizes](shapes-1.md#filesizes) | no |  | The file sizes of the file in the source, destination, and base of the merge. |
| `fileModes` | [FileModes](shapes-1.md#filemodes) | no |  | The file modes of the file in the source, destination, and base of the merge. |
| `objectTypes` | [ObjectTypes](shapes-2.md#objecttypes) | no |  | Information about any object type conflicts in a merge operation. |
| `numberOfConflicts` | integer | no | model default `0` | The number of conflicts, including both hunk conflicts and metadata conflicts. |
| `isBinaryFile` | [IsBinaryFile](shapes-1.md#isbinaryfile) | no |  | A boolean value (true or false) indicating whether the file is binary or textual in the source, destination, and base of the merge. |
| `contentConflict` | boolean | no | model default `false` | A boolean value indicating whether there are conflicts in the content of a file. |
| `fileModeConflict` | boolean | no | model default `false` | A boolean value indicating whether there are conflicts in the file mode of a file. |
| `objectTypeConflict` | boolean | no | model default `false` | A boolean value (true or false) indicating whether there are conflicts between the branches in the object type of a file, folder, or submodule. |
| `mergeOperations` | [MergeOperations](shapes-2.md#mergeoperations) | no |  | Whether an add, modify, or delete operation caused the conflict between the source and destination of the merge. |

### ConflictResolution

- Kind: structure
- If AUTOMERGE is the conflict resolution strategy, a list of inputs to use when resolving conflicts during a merge.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `replaceContents` | list<[ReplaceContentEntry](shapes-2.md#replacecontententry)> | no |  | Files to have content replaced as part of the merge conflict resolution. |
| `deleteFiles` | list<[DeleteFileEntry](shapes-1.md#deletefileentry)> | no |  | Files to be deleted as part of the merge conflict resolution. |
| `setFileModes` | list<[SetFileModeEntry](shapes-2.md#setfilemodeentry)> | no |  | File modes that are set as part of the merge conflict resolution. |

### FileVersion

- Kind: structure
- Information about a version of a file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `commit` | [Commit](shapes-2.md#commit) | no |  |  |
| `blobId` | string | no |  | The blob ID of the object that represents the content of the file in this version. |
| `path` | string | no |  | The name and path of the file at which this blob is indexed which contains the data for this version of the file. This value will vary between file versions if a file is renamed or if its path changes. |
| `revisionChildren` | list<string> | no |  | An array of commit IDs that contain more recent versions of this file. If there are no additional versions of the file, this array will be empty. |

### Location

- Kind: structure
- Returns information about the location of a change or comment in the comparison between two commits or a pull request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filePath` | string | no |  | The name of the file being compared, including its extension and subdirectory, if any. |
| `filePosition` | long | no |  | The position of a change in a compared file, in line number format. |
| `relativeFileVersion` | [RelativeFileVersionEnum](shapes-2.md#relativefileversionenum) | no |  | In a comparison of commits or a pull request, whether the change is in the before or after of that comparison. |

### MaximumBranchesExceededException

- Kind: structure (error, client)
- The number of branches for the trigger was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### MaximumConflictResolutionEntriesExceededException

- Kind: structure (error, client)
- The number of allowed conflict resolution entries was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### MaximumFileContentToLoadExceededException

- Kind: structure (error, client)
- The number of files to load exceeds the allowed limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### MaximumFileEntriesExceededException

- Kind: structure (error, client)
- The number of specified files to change as part of this commit exceeds the maximum number of files that can be changed in a single commit. Consider using a Git client for these changes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### MaximumItemsToCompareExceededException

- Kind: structure (error, client)
- The number of items to compare between the source or destination branches and the merge base has exceeded the maximum allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### MaximumNumberOfApprovalsExceededException

- Kind: structure (error, client)
- The number of approvals required for the approval rule exceeds the maximum number allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### MaximumOpenPullRequestsExceededException

- Kind: structure (error, client)
- You cannot create the pull request because the repository has too many open pull requests. The maximum number of open pull requests for a repository is 1,000. Close one or more open pull requests, and then try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### MaximumRepositoryNamesExceededException

- Kind: structure (error, client)
- The maximum number of allowed repository names was exceeded. Currently, this number is 100.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### MaximumRepositoryTriggersExceededException

- Kind: structure (error, client)
- The number of triggers allowed for the repository was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### MaximumRuleTemplatesAssociatedWithRepositoryException

- Kind: structure (error, client)
- The maximum number of approval rule templates for a repository has been exceeded. You cannot associate more than 25 approval rule templates with a repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### MergeHunk

- Kind: structure
- Information about merge hunks in a merge or pull request operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isConflict` | boolean | no | model default `false` | A Boolean value indicating whether a combination of hunks contains a conflict. Conflicts occur when the same file or the same lines in a file were modified in both the source and destination of a merge or pull request. Valid values include true, false, and null. True when the hunk represents a conflict and one or more files contains a line conflict. File mode conflicts in a merge do not set this to true. |
| `source` | [MergeHunkDetail](shapes-2.md#mergehunkdetail) | no |  | Information about the merge hunk in the source of a merge or pull request. |
| `destination` | [MergeHunkDetail](shapes-2.md#mergehunkdetail) | no |  | Information about the merge hunk in the destination of a merge or pull request. |
| `base` | [MergeHunkDetail](shapes-2.md#mergehunkdetail) | no |  | Information about the merge hunk in the base of a merge or pull request. |

### MergeHunkDetail

- Kind: structure
- Information about the details of a merge hunk that contains a conflict in a merge or pull request operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startLine` | integer | no |  | The start position of the hunk in the merge result. |
| `endLine` | integer | no |  | The end position of the hunk in the merge result. |
| `hunkContent` | string | no |  | The base-64 encoded content of the hunk merged region that might contain a conflict. |

### MergeMetadata

- Kind: structure
- Returns information about a merge or potential merge between a source reference and a destination reference in a pull request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isMerged` | boolean | no | model default `false` | A Boolean value indicating whether the merge has been made. |
| `mergedBy` | string | no |  | The Amazon Resource Name (ARN) of the user who merged the branches. |
| `mergeCommitId` | string | no |  | The commit ID for the merge commit, if any. |
| `mergeOption` | [MergeOptionTypeEnum](shapes-2.md#mergeoptiontypeenum) | no |  | The merge strategy used in the merge. |

### MergeOperations

- Kind: structure
- Information about the file operation conflicts in a merge operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | [ChangeTypeEnum](shapes-1.md#changetypeenum) | no |  | The operation (add, modify, or delete) on a file in the source of a merge or pull request. |
| `destination` | [ChangeTypeEnum](shapes-1.md#changetypeenum) | no |  | The operation on a file in the destination of a merge or pull request. |

### MergeOptionRequiredException

- Kind: structure (error, client)
- A merge option or stategy is required, and none was provided.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### MergeOptionTypeEnum

- Kind: enum

| Value | Description |
|---|---|
| `FAST_FORWARD_MERGE` |  |
| `SQUASH_MERGE` |  |
| `THREE_WAY_MERGE` |  |

### MultipleConflictResolutionEntriesException

- Kind: structure (error, client)
- More than one conflict resolution entries exists for the conflict. A conflict can have only one conflict resolution entry.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### MultipleRepositoriesInPullRequestException

- Kind: structure (error, client)
- You cannot include more than one repository in a pull request. Make sure you have specified only one repository name in your request, and then try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### NameLengthExceededException

- Kind: structure (error, client)
- The user name is not valid because it has exceeded the character limit for author names.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### NoChangeException

- Kind: structure (error, client)
- The commit cannot be created because no changes will be made to the repository as a result of this commit. A commit must contain at least one change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### NumberOfRuleTemplatesExceededException

- Kind: structure (error, client)
- The maximum number of approval rule templates has been exceeded for this Amazon Web Services Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### NumberOfRulesExceededException

- Kind: structure (error, client)
- The approval rule cannot be added. The pull request has the maximum number of approval rules associated with it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### ObjectTypeEnum

- Kind: enum

| Value | Description |
|---|---|
| `FILE` |  |
| `DIRECTORY` |  |
| `GIT_LINK` |  |
| `SYMBOLIC_LINK` |  |

### ObjectTypes

- Kind: structure
- Information about the type of an object in a merge operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | [ObjectTypeEnum](shapes-2.md#objecttypeenum) | no |  | The type of the object in the source branch. |
| `destination` | [ObjectTypeEnum](shapes-2.md#objecttypeenum) | no |  | The type of the object in the destination branch. |
| `base` | [ObjectTypeEnum](shapes-2.md#objecttypeenum) | no |  | The type of the object in the base commit of the merge. |

### OperationNotAllowedException

- Kind: structure (error, client)
- The requested action is not allowed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### OrderEnum

- Kind: enum

| Value | Description |
|---|---|
| `ascending` |  |
| `descending` |  |

### OriginApprovalRuleTemplate

- Kind: structure
- Returns information about the template that created the approval rule for a pull request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `approvalRuleTemplateId` | string | no |  | The ID of the template that created the approval rule. |
| `approvalRuleTemplateName` | string | no | length 1..100 | The name of the template that created the approval rule. |

### OverrideAlreadySetException

- Kind: structure (error, client)
- The pull request has already had its approval rules set to override.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### OverrideStatus

- Kind: enum

| Value | Description |
|---|---|
| `OVERRIDE` |  |
| `REVOKE` |  |

### OverrideStatusRequiredException

- Kind: structure (error, client)
- An override status is required, but no value was provided. Valid values include OVERRIDE and REVOKE.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### ParentCommitDoesNotExistException

- Kind: structure (error, client)
- The parent commit ID is not valid because it does not exist. The specified parent commit ID does not exist in the specified branch of the repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### ParentCommitIdOutdatedException

- Kind: structure (error, client)
- The file could not be added because the provided parent commit ID is not the current tip of the specified branch. To view the full commit ID of the current head of the branch, use GetBranch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### ParentCommitIdRequiredException

- Kind: structure (error, client)
- A parent commit ID is required. To view the full commit ID of a branch in a repository, use GetBranch or a Git command (for example, git pull or git log).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### PathDoesNotExistException

- Kind: structure (error, client)
- The specified path does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### PathRequiredException

- Kind: structure (error, client)
- The folderPath for a location cannot be null.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### PullRequest

- Kind: structure
- Returns information about a pull request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pullRequestId` | string | no |  | The system-generated ID of the pull request. |
| `title` | string | no | length 0..150 | The user-defined title of the pull request. This title is displayed in the list of pull requests to other repository users. |
| `description` | string | no | length 0..10240 | The user-defined description of the pull request. This description can be used to clarify what should be reviewed and other details of the request. |
| `lastActivityDate` | timestamp | no |  | The day and time of the last user or system activity on the pull request, in timestamp format. |
| `creationDate` | timestamp | no |  | The date and time the pull request was originally created, in timestamp format. |
| `pullRequestStatus` | [PullRequestStatusEnum](shapes-2.md#pullrequeststatusenum) | no |  | The status of the pull request. Pull request status can only change from `OPEN` to `CLOSED`. |
| `authorArn` | string | no |  | The Amazon Resource Name (ARN) of the user who created the pull request. |
| `pullRequestTargets` | list<[PullRequestTarget](shapes-2.md#pullrequesttarget)> | no |  | The targets of the pull request, including the source branch and destination branch for the pull request. |
| `clientRequestToken` | string | no |  | A unique, client-generated idempotency token that, when provided in a request, ensures the request cannot be repeated with a changed parameter. If a request is received with the same parameters and a token is included, the request returns information about the initial request that used that token. |
| `revisionId` | string | no |  | The system-generated revision ID for the pull request. |
| `approvalRules` | list<[ApprovalRule](shapes-2.md#approvalrule)> | no |  | The approval rules applied to the pull request. |

### PullRequestAlreadyClosedException

- Kind: structure (error, client)
- The pull request status cannot be updated because it is already closed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### PullRequestApprovalRulesNotSatisfiedException

- Kind: structure (error, client)
- The pull request cannot be merged because one or more approval rules applied to the pull request have conditions that have not been met.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### PullRequestCannotBeApprovedByAuthorException

- Kind: structure (error, client)
- The approval cannot be applied because the user approving the pull request matches the user who created the pull request. You cannot approve a pull request that you created.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### PullRequestCreatedEventMetadata

- Kind: structure
- Metadata about the pull request that is used when comparing the pull request source with its destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | no | length 1..100; pattern `^[\w\.-]+$` | The name of the repository where the pull request was created. |
| `sourceCommitId` | string | no |  | The commit ID on the source branch used when the pull request was created. |
| `destinationCommitId` | string | no |  | The commit ID of the tip of the branch specified as the destination branch when the pull request was created. |
| `mergeBase` | string | no |  | The commit ID of the most recent commit that the source branch and the destination branch have in common. |

### PullRequestDoesNotExistException

- Kind: structure (error, client)
- The pull request ID could not be found. Make sure that you have specified the correct repository name and pull request ID, and then try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### PullRequestEvent

- Kind: structure
- Returns information about a pull request event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pullRequestId` | string | no |  | The system-generated ID of the pull request. |
| `eventDate` | timestamp | no |  | The day and time of the pull request event, in timestamp format. |
| `pullRequestEventType` | [PullRequestEventType](shapes-2.md#pullrequesteventtype) | no |  | The type of the pull request event (for example, a status change event (PULL_REQUEST_STATUS_CHANGED) or update event (PULL_REQUEST_SOURCE_REFERENCE_UPDATED)). |
| `actorArn` | string | no |  | The Amazon Resource Name (ARN) of the user whose actions resulted in the event. Examples include updating the pull request with more commits or changing the status of a pull request. |
| `pullRequestCreatedEventMetadata` | [PullRequestCreatedEventMetadata](shapes-2.md#pullrequestcreatedeventmetadata) | no |  | Information about the source and destination branches for the pull request. |
| `pullRequestStatusChangedEventMetadata` | [PullRequestStatusChangedEventMetadata](shapes-2.md#pullrequeststatuschangedeventmetadata) | no |  | Information about the change in status for the pull request event. |
| `pullRequestSourceReferenceUpdatedEventMetadata` | [PullRequestSourceReferenceUpdatedEventMetadata](shapes-2.md#pullrequestsourcereferenceupdatedeventmetadata) | no |  | Information about the updated source branch for the pull request event. |
| `pullRequestMergedStateChangedEventMetadata` | [PullRequestMergedStateChangedEventMetadata](shapes-2.md#pullrequestmergedstatechangedeventmetadata) | no |  | Information about the change in mergability state for the pull request event. |
| `approvalRuleEventMetadata` | [ApprovalRuleEventMetadata](shapes-1.md#approvalruleeventmetadata) | no |  | Information about a pull request event. |
| `approvalStateChangedEventMetadata` | [ApprovalStateChangedEventMetadata](shapes-1.md#approvalstatechangedeventmetadata) | no |  | Information about an approval state change for a pull request. |
| `approvalRuleOverriddenEventMetadata` | [ApprovalRuleOverriddenEventMetadata](shapes-2.md#approvalruleoverriddeneventmetadata) | no |  | Information about an approval rule override event for a pull request. |

### PullRequestEventType

- Kind: enum

| Value | Description |
|---|---|
| `PULL_REQUEST_CREATED` |  |
| `PULL_REQUEST_STATUS_CHANGED` |  |
| `PULL_REQUEST_SOURCE_REFERENCE_UPDATED` |  |
| `PULL_REQUEST_MERGE_STATE_CHANGED` |  |
| `PULL_REQUEST_APPROVAL_RULE_CREATED` |  |
| `PULL_REQUEST_APPROVAL_RULE_UPDATED` |  |
| `PULL_REQUEST_APPROVAL_RULE_DELETED` |  |
| `PULL_REQUEST_APPROVAL_RULE_OVERRIDDEN` |  |
| `PULL_REQUEST_APPROVAL_STATE_CHANGED` |  |

### PullRequestIdRequiredException

- Kind: structure (error, client)
- A pull request ID is required, but none was provided.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### PullRequestMergedStateChangedEventMetadata

- Kind: structure
- Returns information about the change in the merge state for a pull request event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | no | length 1..100; pattern `^[\w\.-]+$` | The name of the repository where the pull request was created. |
| `destinationReference` | string | no |  | The name of the branch that the pull request is merged into. |
| `mergeMetadata` | [MergeMetadata](shapes-2.md#mergemetadata) | no |  | Information about the merge state change event. |

### PullRequestSourceReferenceUpdatedEventMetadata

- Kind: structure
- Information about an update to the source branch of a pull request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | no | length 1..100; pattern `^[\w\.-]+$` | The name of the repository where the pull request was updated. |
| `beforeCommitId` | string | no |  | The full commit ID of the commit in the destination branch that was the tip of the branch at the time the pull request was updated. |
| `afterCommitId` | string | no |  | The full commit ID of the commit in the source branch that was the tip of the branch at the time the pull request was updated. |
| `mergeBase` | string | no |  | The commit ID of the most recent commit that the source branch and the destination branch have in common. |

### PullRequestStatusChangedEventMetadata

- Kind: structure
- Information about a change to the status of a pull request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pullRequestStatus` | [PullRequestStatusEnum](shapes-2.md#pullrequeststatusenum) | no |  | The changed status of the pull request. |

### PullRequestStatusEnum

- Kind: enum

| Value | Description |
|---|---|
| `OPEN` |  |
| `CLOSED` |  |

### PullRequestStatusRequiredException

- Kind: structure (error, client)
- A pull request status is required, but none was provided.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### PullRequestTarget

- Kind: structure
- Returns information about a pull request target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | no | length 1..100; pattern `^[\w\.-]+$` | The name of the repository that contains the pull request source and destination branches. |
| `sourceReference` | string | no |  | The branch of the repository that contains the changes for the pull request. Also known as the source branch. |
| `destinationReference` | string | no |  | The branch of the repository where the pull request changes are merged. Also known as the destination branch. |
| `destinationCommit` | string | no |  | The full commit ID that is the tip of the destination branch. This is the commit where the pull request was or will be merged. |
| `sourceCommit` | string | no |  | The full commit ID of the tip of the source branch used to create the pull request. If the pull request branch is updated by a push while the pull request is open, the commit ID changes to reflect the new tip of the branch. |
| `mergeBase` | string | no |  | The commit ID of the most recent commit that the source branch and the destination branch have in common. |
| `mergeMetadata` | [MergeMetadata](shapes-2.md#mergemetadata) | no |  | Returns metadata about the state of the merge, including whether the merge has been made. |

### PutFileEntry

- Kind: structure
- Information about a file added or updated as part of a commit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filePath` | string | yes |  | The full path to the file in the repository, including the name of the file. |
| `fileMode` | [FileModeTypeEnum](shapes-1.md#filemodetypeenum) | no |  | The extrapolated file mode permissions for the file. Valid values include EXECUTABLE and NORMAL. |
| `fileContent` | blob | no | length 0..6291456 | The content of the file, if a source file is not specified. |
| `sourceFile` | [SourceFileSpecifier](shapes-2.md#sourcefilespecifier) | no |  | The name and full path of the file that contains the changes you want to make as part of the commit, if you are not providing the file content directly. |

### PutFileEntryConflictException

- Kind: structure (error, client)
- The commit cannot be created because one or more files specified in the commit reference both a file and a folder.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### ReactionForComment

- Kind: structure
- Information about the reaction values provided by users on a comment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `reaction` | [ReactionValueFormats](shapes-2.md#reactionvalueformats) | no |  | The reaction for a specified comment. |
| `reactionUsers` | list<string> | no |  | The Amazon Resource Names (ARNs) of users who have provided reactions to the comment. |
| `reactionsFromDeletedUsersCount` | integer | no |  | A numerical count of users who reacted with the specified emoji whose identities have been subsequently deleted from IAM. While these IAM users or roles no longer exist, the reactions might still appear in total reaction counts. |

### ReactionLimitExceededException

- Kind: structure (error, client)
- The number of reactions has been exceeded. Reactions are limited to one reaction per user for each individual comment ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### ReactionValueFormats

- Kind: structure
- Information about the values for reactions to a comment. CodeCommit supports a limited set of reactions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `emoji` | string | no |  | The Emoji Version 1.0 graphic of the reaction. These graphics are interpreted slightly differently on different operating systems. |
| `shortCode` | string | no |  | The emoji short code for the reaction. Short codes are interpreted slightly differently on different operating systems. |
| `unicode` | string | no |  | The Unicode codepoint for the reaction. |

### ReactionValueRequiredException

- Kind: structure (error, client)
- A reaction value is required.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### ReferenceDoesNotExistException

- Kind: structure (error, client)
- The specified reference does not exist. You must provide a full commit ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### ReferenceNameRequiredException

- Kind: structure (error, client)
- A reference name is required, but none was provided.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### ReferenceTypeNotSupportedException

- Kind: structure (error, client)
- The specified reference is not a supported type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### RelativeFileVersionEnum

- Kind: enum

| Value | Description |
|---|---|
| `BEFORE` |  |
| `AFTER` |  |

### ReplaceContentEntry

- Kind: structure
- Information about a replacement content entry in the conflict of a merge or pull request operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filePath` | string | yes |  | The path of the conflicting file. |
| `replacementType` | [ReplacementTypeEnum](shapes-2.md#replacementtypeenum) | yes |  | The replacement type to use when determining how to resolve the conflict. |
| `content` | blob | no | length 0..6291456 | The base-64 encoded content to use when the replacement type is USE_NEW_CONTENT. |
| `fileMode` | [FileModeTypeEnum](shapes-1.md#filemodetypeenum) | no |  | The file mode to apply during conflict resoltion. |

### ReplacementContentRequiredException

- Kind: structure (error, client)
- USE_NEW_CONTENT was specified, but no replacement content has been provided.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### ReplacementTypeEnum

- Kind: enum

| Value | Description |
|---|---|
| `KEEP_BASE` |  |
| `KEEP_SOURCE` |  |
| `KEEP_DESTINATION` |  |
| `USE_NEW_CONTENT` |  |

### ReplacementTypeRequiredException

- Kind: structure (error, client)
- A replacement type is required.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### RepositoryDoesNotExistException

- Kind: structure (error, client)
- The specified repository does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### RepositoryLimitExceededException

- Kind: structure (error, client)
- A repository resource limit was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### RepositoryMetadata

- Kind: structure
- Information about a repository.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | no |  | The ID of the Amazon Web Services account associated with the repository. |
| `repositoryId` | string | no |  | The ID of the repository. |
| `repositoryName` | string | no | length 1..100; pattern `^[\w\.-]+$` | The repository's name. |
| `repositoryDescription` | string | no | length 0..1000 | A comment or description about the repository. |
| `defaultBranch` | string | no | length 1..256 | The repository's default branch name. |
| `lastModifiedDate` | timestamp | no |  | The date and time the repository was last modified, in timestamp format. |
| `creationDate` | timestamp | no |  | The date and time the repository was created, in timestamp format. |
| `cloneUrlHttp` | string | no |  | The URL to use for cloning the repository over HTTPS. |
| `cloneUrlSsh` | string | no |  | The URL to use for cloning the repository over SSH. |
| `Arn` | string | no |  | The Amazon Resource Name (ARN) of the repository. |
| `kmsKeyId` | string | no | pattern `^[a-zA-Z0-9:/_-]+$` | The ID of the Key Management Service encryption key used to encrypt and decrypt the repository. |

### RepositoryNameExistsException

- Kind: structure (error, client)
- The specified repository name already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### RepositoryNameIdPair

- Kind: structure
- Information about a repository name and ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | no | length 1..100; pattern `^[\w\.-]+$` | The name associated with the repository. |
| `repositoryId` | string | no |  | The ID associated with the repository. |

### RepositoryNameRequiredException

- Kind: structure (error, client)
- A repository name is required, but was not specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### RepositoryNamesRequiredException

- Kind: structure (error, client)
- At least one repository name object is required, but was not specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### RepositoryNotAssociatedWithPullRequestException

- Kind: structure (error, client)
- The repository does not contain any pull requests with that pull request ID. Use GetPullRequest to verify the correct repository name for the pull request ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### RepositoryTrigger

- Kind: structure
- Information about a trigger for a repository.<br>Note:<br>If you want to receive notifications about repository events, consider using notifications instead of triggers. For more information, see [Configuring notifications for repository events](https://docs.aws.amazon.com/codecommit/latest/userguide/how-to-repository-email.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the trigger. |
| `destinationArn` | string | yes |  | The ARN of the resource that is the target for a trigger (for example, the ARN of a topic in Amazon SNS). |
| `customData` | string | no |  | Any custom data associated with the trigger to be included in the information sent to the target of the trigger. |
| `branches` | list<string> | no |  | The branches to be included in the trigger configuration. If you specify an empty array, the trigger applies to all branches.<br>Note:<br>Although no content is required in the array, you must include the array itself. |
| `events` | list<[RepositoryTriggerEventEnum](shapes-2.md#repositorytriggereventenum)> | yes |  | The repository events that cause the trigger to run actions in another service, such as sending a notification through Amazon SNS.<br>Note:<br>The valid value "all" cannot be used with any other values. |

### RepositoryTriggerBranchNameListRequiredException

- Kind: structure (error, client)
- At least one branch name is required, but was not specified in the trigger configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### RepositoryTriggerDestinationArnRequiredException

- Kind: structure (error, client)
- A destination ARN for the target service for the trigger is required, but was not specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### RepositoryTriggerEventEnum

- Kind: enum

| Value | Description |
|---|---|
| `all` |  |
| `updateReference` |  |
| `createReference` |  |
| `deleteReference` |  |

### RepositoryTriggerEventsListRequiredException

- Kind: structure (error, client)
- At least one event for the trigger is required, but was not specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### RepositoryTriggerExecutionFailure

- Kind: structure
- A trigger failed to run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `trigger` | string | no |  | The name of the trigger that did not run. |
| `failureMessage` | string | no |  | Message information about the trigger that did not run. |

### RepositoryTriggerNameRequiredException

- Kind: structure (error, client)
- A name for the trigger is required, but was not specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### RepositoryTriggersListRequiredException

- Kind: structure (error, client)
- The list of triggers for the repository is required, but was not specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### ResourceArnRequiredException

- Kind: structure (error, client)
- A valid Amazon Resource Name (ARN) for an CodeCommit resource is required. For a list of valid resources in CodeCommit, see [CodeCommit Resources and Operations](https://docs.aws.amazon.com/codecommit/latest/userguide/auth-and-access-control-iam-access-control-identity-based.html#arn-formats) in the CodeCommit User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### RestrictedSourceFileException

- Kind: structure (error, client)
- The commit cannot be created because one of the changes specifies copying or moving a .gitkeep file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### RevisionIdRequiredException

- Kind: structure (error, client)
- A revision ID is required, but was not provided.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### RevisionNotCurrentException

- Kind: structure (error, client)
- The revision ID provided in the request does not match the current revision ID. Use GetPullRequest to retrieve the current revision ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### SameFileContentException

- Kind: structure (error, client)
- The file was not added or updated because the content of the file is exactly the same as the content of that file in the repository and branch that you specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### SamePathRequestException

- Kind: structure (error, client)
- The commit cannot be created because one or more changes in this commit duplicate actions in the same file path. For example, you cannot make the same delete request to the same file in the same file path twice, or make a delete request and a move request to the same file as part of the same commit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### SetFileModeEntry

- Kind: structure
- Information about the file mode changes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filePath` | string | yes |  | The full path to the file, including the name of the file. |
| `fileMode` | [FileModeTypeEnum](shapes-1.md#filemodetypeenum) | yes |  | The file mode for the file. |

### SortByEnum

- Kind: enum

| Value | Description |
|---|---|
| `repositoryName` |  |
| `lastModifiedDate` |  |

### SourceAndDestinationAreSameException

- Kind: structure (error, client)
- The source branch and destination branch for the pull request are the same. You must specify different branches for the source and destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### SourceFileOrContentRequiredException

- Kind: structure (error, client)
- The commit cannot be created because no source files or file content have been specified for the commit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### SourceFileSpecifier

- Kind: structure
- Information about a source file that is part of changes made in a commit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filePath` | string | yes |  | The full path to the file, including the name of the file. |
| `isMove` | boolean | no | model default `false` | Whether to remove the source file from the parent commit. |

### SubModule

- Kind: structure
- Returns information about a submodule reference in a repository folder.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `commitId` | string | no |  | The commit ID that contains the reference to the submodule. |
| `absolutePath` | string | no |  | The fully qualified path to the folder that contains the reference to the submodule. |
| `relativePath` | string | no |  | The relative path of the submodule from the folder where the query originated. |

### SymbolicLink

- Kind: structure
- Returns information about a symbolic link in a repository folder.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `blobId` | string | no |  | The blob ID that contains the information about the symbolic link. |
| `absolutePath` | string | no |  | The fully qualified path to the folder that contains the symbolic link. |
| `relativePath` | string | no |  | The relative path of the symbolic link from the folder where the query originated. |
| `fileMode` | [FileModeTypeEnum](shapes-1.md#filemodetypeenum) | no |  | The file mode permissions of the blob that cotains information about the symbolic link. |

### TagKeysListRequiredException

- Kind: structure (error, client)
- A list of tag keys is required. The list cannot be empty or null.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### TagPolicyException

- Kind: structure (error, client)
- The tag policy is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### TagsMapRequiredException

- Kind: structure (error, client)
- A map of tags is required.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### Target

- Kind: structure
- Returns information about a target for a pull request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository that contains the pull request. |
| `sourceReference` | string | yes |  | The branch of the repository that contains the changes for the pull request. Also known as the source branch. |
| `destinationReference` | string | no |  | The branch of the repository where the pull request changes are merged. Also known as the destination branch. |

### TargetRequiredException

- Kind: structure (error, client)
- A pull request target is required. It cannot be empty or null. A pull request target must contain the full values for the repository name, source branch, and destination branch for the pull request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### TargetsRequiredException

- Kind: structure (error, client)
- An array of target objects is required. It cannot be empty or null.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### TipOfSourceReferenceIsDifferentException

- Kind: structure (error, client)
- The tip of the source branch in the destination repository does not match the tip of the source branch specified in your request. The pull request might have been updated. Make sure that you have the latest changes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### TipsDivergenceExceededException

- Kind: structure (error, client)
- The divergence between the tips of the provided commit specifiers is too great to determine whether there might be any merge conflicts. Locally compare the specifiers using `git diff` or a diff tool.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### TitleRequiredException

- Kind: structure (error, client)
- A pull request title is required. It cannot be empty or null.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### TooManyTagsException

- Kind: structure (error, client)
- The maximum number of tags for an CodeCommit resource has been exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

### UserInfo

- Kind: structure
- Information about the user who made a specified commit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | The name of the user who made the specified commit. |
| `email` | string | no |  | The email address associated with the user who made the commit, if any. |
| `date` | string | no |  | The date when the specified commit was commited, in timestamp format with GMT offset. |

### ValidationException

- Kind: structure (error, client)
- The specified input is either not valid, or it could not be validated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  | Any message associated with the exception. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codecommit/service/2015-04-13/codecommit-2015-04-13.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
