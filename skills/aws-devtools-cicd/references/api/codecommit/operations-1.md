---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codecommit/service/2015-04-13/codecommit-2015-04-13.json
---

# AWS CodeCommit operations (codecommit) (part 1/2)

## Signature / Usage

Operations of `codecommit` (sdkId `CodeCommit`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociateApprovalRuleTemplateWithRepository`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: CodeCommit_20150413.AssociateApprovalRuleTemplateWithRepository
```

## Options / Props

### `AssociateApprovalRuleTemplateWithRepository`

- Creates an association between an approval rule template and a specified repository. Then, the next time a pull request is created in the repository where the destination reference (if specified) matches the destination reference (branch) for the pull request, an approval rule that matches the template conditions is automatically created for that pull request. If no destination references are specified in the template, an approval rule that matches the template contents is created for all pull requests in that repository.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.AssociateApprovalRuleTemplateWithRepository`
- CLI: `aws codecommit associate-approval-rule-template-with-repository`
- boto3: `associate_approval_rule_template_with_repository` (client `codecommit`)
- IAM actions: `codecommit:AssociateApprovalRuleTemplateWithRepository`

Request (`AssociateApprovalRuleTemplateWithRepositoryInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `approvalRuleTemplateName` | string | yes | length 1..100 | The name for the approval rule template. |
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository that you want to associate with the template. |

Response: none

Errors: [`ApprovalRuleTemplateDoesNotExistException`](shapes-1.md#approvalruletemplatedoesnotexistexception), [`ApprovalRuleTemplateNameRequiredException`](shapes-1.md#approvalruletemplatenamerequiredexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidApprovalRuleTemplateNameException`](shapes-1.md#invalidapprovalruletemplatenameexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`MaximumRuleTemplatesAssociatedWithRepositoryException`](shapes-2.md#maximumruletemplatesassociatedwithrepositoryexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception)

### `BatchAssociateApprovalRuleTemplateWithRepositories`

- Creates an association between an approval rule template and one or more specified repositories.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.BatchAssociateApprovalRuleTemplateWithRepositories`
- CLI: `aws codecommit batch-associate-approval-rule-template-with-repositories`
- boto3: `batch_associate_approval_rule_template_with_repositories` (client `codecommit`)
- IAM actions: `codecommit:BatchAssociateApprovalRuleTemplateWithRepositories`

Request (`BatchAssociateApprovalRuleTemplateWithRepositoriesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `approvalRuleTemplateName` | string | yes | length 1..100 | The name of the template you want to associate with one or more repositories. |
| `repositoryNames` | list<string> | yes |  | The names of the repositories you want to associate with the template.<br>Note:<br>The length constraint limit is for each string in the array. The array itself can be empty. |

Response (`BatchAssociateApprovalRuleTemplateWithRepositoriesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `associatedRepositoryNames` | list<string> |  | A list of names of the repositories that have been associated with the template. |
| `errors` | list<[BatchAssociateApprovalRuleTemplateWithRepositoriesError](shapes-1.md#batchassociateapprovalruletemplatewithrepositorieserror)> |  | A list of any errors that might have occurred while attempting to create the association between the template and the repositories. |

Errors: [`ApprovalRuleTemplateDoesNotExistException`](shapes-1.md#approvalruletemplatedoesnotexistexception), [`ApprovalRuleTemplateNameRequiredException`](shapes-1.md#approvalruletemplatenamerequiredexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidApprovalRuleTemplateNameException`](shapes-1.md#invalidapprovalruletemplatenameexception), [`MaximumRepositoryNamesExceededException`](shapes-2.md#maximumrepositorynamesexceededexception), [`RepositoryNamesRequiredException`](shapes-2.md#repositorynamesrequiredexception)

### `BatchDescribeMergeConflicts`

- Returns information about one or more merge conflicts in the attempted merge of two commit specifiers using the squash or three-way merge strategy.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.BatchDescribeMergeConflicts`
- CLI: `aws codecommit batch-describe-merge-conflicts`
- boto3: `batch_describe_merge_conflicts` (client `codecommit`)
- IAM actions: `codecommit:BatchDescribeMergeConflicts`

Request (`BatchDescribeMergeConflictsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository that contains the merge conflicts you want to review. |
| `destinationCommitSpecifier` | string | yes |  | The branch, tag, HEAD, or other fully qualified reference used to identify a commit (for example, a branch name or a full commit ID). |
| `sourceCommitSpecifier` | string | yes |  | The branch, tag, HEAD, or other fully qualified reference used to identify a commit (for example, a branch name or a full commit ID). |
| `mergeOption` | [MergeOptionTypeEnum](shapes-2.md#mergeoptiontypeenum) | yes |  | The merge option or strategy you want to use to merge the code. |
| `maxMergeHunks` | integer | no |  | The maximum number of merge hunks to include in the output. |
| `maxConflictFiles` | integer | no |  | The maximum number of files to include in the output. |
| `filePaths` | list<string> | no |  | The path of the target files used to describe the conflicts. If not specified, the default is all conflict files. |
| `conflictDetailLevel` | [ConflictDetailLevelTypeEnum](shapes-1.md#conflictdetailleveltypeenum) | no |  | The level of conflict detail to use. If unspecified, the default FILE_LEVEL is used, which returns a not-mergeable result if the same file has differences in both branches. If LINE_LEVEL is specified, a conflict is considered not mergeable if the same file in both branches has differences on the same line. |
| `conflictResolutionStrategy` | [ConflictResolutionStrategyTypeEnum](shapes-1.md#conflictresolutionstrategytypeenum) | no |  | Specifies which branch to use when resolving conflicts, or whether to attempt automatically merging two versions of a file. The default is NONE, which requires any conflicts to be resolved manually before the merge operation is successful. |
| `nextToken` | string | no |  | An enumeration token that, when provided in a request, returns the next batch of the results. |

Response (`BatchDescribeMergeConflictsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `conflicts` | list<[Conflict](shapes-2.md#conflict)> |  | A list of conflicts for each file, including the conflict metadata and the hunks of the differences between the files. |
| `nextToken` | string |  | An enumeration token that can be used in a request to return the next batch of the results. |
| `errors` | list<[BatchDescribeMergeConflictsError](shapes-1.md#batchdescribemergeconflictserror)> |  | A list of any errors returned while describing the merge conflicts for each file. |
| `destinationCommitId` | string |  | The commit ID of the destination commit specifier that was used in the merge evaluation. |
| `sourceCommitId` | string |  | The commit ID of the source commit specifier that was used in the merge evaluation. |
| `baseCommitId` | string |  | The commit ID of the merge base. |

Errors: [`CommitDoesNotExistException`](shapes-1.md#commitdoesnotexistexception), [`CommitRequiredException`](shapes-1.md#commitrequiredexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidCommitException`](shapes-1.md#invalidcommitexception), [`InvalidConflictDetailLevelException`](shapes-1.md#invalidconflictdetaillevelexception), [`InvalidConflictResolutionStrategyException`](shapes-1.md#invalidconflictresolutionstrategyexception), [`InvalidContinuationTokenException`](shapes-1.md#invalidcontinuationtokenexception), [`InvalidMaxConflictFilesException`](shapes-1.md#invalidmaxconflictfilesexception), [`InvalidMaxMergeHunksException`](shapes-1.md#invalidmaxmergehunksexception), [`InvalidMergeOptionException`](shapes-1.md#invalidmergeoptionexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`MaximumFileContentToLoadExceededException`](shapes-2.md#maximumfilecontenttoloadexceededexception), [`MaximumItemsToCompareExceededException`](shapes-2.md#maximumitemstocompareexceededexception), [`MergeOptionRequiredException`](shapes-2.md#mergeoptionrequiredexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception), [`TipsDivergenceExceededException`](shapes-2.md#tipsdivergenceexceededexception)

### `BatchDisassociateApprovalRuleTemplateFromRepositories`

- Removes the association between an approval rule template and one or more specified repositories.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.BatchDisassociateApprovalRuleTemplateFromRepositories`
- CLI: `aws codecommit batch-disassociate-approval-rule-template-from-repositories`
- boto3: `batch_disassociate_approval_rule_template_from_repositories` (client `codecommit`)
- IAM actions: `codecommit:BatchDisassociateApprovalRuleTemplateFromRepositories`

Request (`BatchDisassociateApprovalRuleTemplateFromRepositoriesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `approvalRuleTemplateName` | string | yes | length 1..100 | The name of the template that you want to disassociate from one or more repositories. |
| `repositoryNames` | list<string> | yes |  | The repository names that you want to disassociate from the approval rule template.<br>Note:<br>The length constraint limit is for each string in the array. The array itself can be empty. |

Response (`BatchDisassociateApprovalRuleTemplateFromRepositoriesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `disassociatedRepositoryNames` | list<string> |  | A list of repository names that have had their association with the template removed. |
| `errors` | list<[BatchDisassociateApprovalRuleTemplateFromRepositoriesError](shapes-1.md#batchdisassociateapprovalruletemplatefromrepositorieserror)> |  | A list of any errors that might have occurred while attempting to remove the association between the template and the repositories. |

Errors: [`ApprovalRuleTemplateDoesNotExistException`](shapes-1.md#approvalruletemplatedoesnotexistexception), [`ApprovalRuleTemplateNameRequiredException`](shapes-1.md#approvalruletemplatenamerequiredexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidApprovalRuleTemplateNameException`](shapes-1.md#invalidapprovalruletemplatenameexception), [`MaximumRepositoryNamesExceededException`](shapes-2.md#maximumrepositorynamesexceededexception), [`RepositoryNamesRequiredException`](shapes-2.md#repositorynamesrequiredexception)

### `BatchGetCommits`

- Returns information about the contents of one or more commits in a repository.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.BatchGetCommits`
- CLI: `aws codecommit batch-get-commits`
- boto3: `batch_get_commits` (client `codecommit`)
- IAM actions: `codecommit:BatchGetCommits`

Request (`BatchGetCommitsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `commitIds` | list<string> | yes |  | The full commit IDs of the commits to get information about.<br>Note:<br>You must supply the full SHA IDs of each commit. You cannot use shortened SHA IDs. |
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository that contains the commits. |

Response (`BatchGetCommitsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `commits` | list<[Commit](shapes-2.md#commit)> |  | An array of commit data type objects, each of which contains information about a specified commit. |
| `errors` | list<[BatchGetCommitsError](shapes-1.md#batchgetcommitserror)> |  | Returns any commit IDs for which information could not be found. For example, if one of the commit IDs was a shortened SHA ID or that commit was not found in the specified repository, the ID returns an error object with more information. |

Errors: [`CommitIdsLimitExceededException`](shapes-1.md#commitidslimitexceededexception), [`CommitIdsListRequiredException`](shapes-1.md#commitidslistrequiredexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception)

### `BatchGetRepositories`

- Returns information about one or more repositories.<br>Note:<br>The description field for a repository accepts all HTML characters and all valid Unicode characters. Applications that do not HTML-encode the description and display it in a webpage can expose users to potentially malicious code. Make sure that you HTML-encode the description field in any application that uses this API to display the repository description on a webpage.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.BatchGetRepositories`
- CLI: `aws codecommit batch-get-repositories`
- boto3: `batch_get_repositories` (client `codecommit`)
- IAM actions: `codecommit:BatchGetRepositories`

Request (`BatchGetRepositoriesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryNames` | list<string> | yes |  | The names of the repositories to get information about.<br>Note:<br>The length constraint limit is for each string in the array. The array itself can be empty. |

Response (`BatchGetRepositoriesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `repositories` | list<[RepositoryMetadata](shapes-2.md#repositorymetadata)> |  | A list of repositories returned by the batch get repositories operation. |
| `repositoriesNotFound` | list<string> |  | Returns a list of repository names for which information could not be found. |
| `errors` | list<[BatchGetRepositoriesError](shapes-1.md#batchgetrepositorieserror)> |  | Returns information about any errors returned when attempting to retrieve information about the repositories. |

Errors: [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`MaximumRepositoryNamesExceededException`](shapes-2.md#maximumrepositorynamesexceededexception), [`RepositoryNamesRequiredException`](shapes-2.md#repositorynamesrequiredexception)

### `CreateApprovalRuleTemplate`

- Creates a template for approval rules that can then be associated with one or more repositories in your Amazon Web Services account. When you associate a template with a repository, CodeCommit creates an approval rule that matches the conditions of the template for all pull requests that meet the conditions of the template. For more information, see AssociateApprovalRuleTemplateWithRepository.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.CreateApprovalRuleTemplate`
- CLI: `aws codecommit create-approval-rule-template`
- boto3: `create_approval_rule_template` (client `codecommit`)
- IAM actions: `codecommit:CreateApprovalRuleTemplate`

Request (`CreateApprovalRuleTemplateInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `approvalRuleTemplateName` | string | yes | length 1..100 | The name of the approval rule template. Provide descriptive names, because this name is applied to the approval rules created automatically in associated repositories. |
| `approvalRuleTemplateContent` | string | yes | length 1..3000 | The content of the approval rule that is created on pull requests in associated repositories. If you specify one or more destination references (branches), approval rules are created in an associated repository only if their destination references (branches) match those specified in the template.<br>Note:<br>When you create the content of the approval rule template, you can specify approvers in an approval pool in one of two ways:<br>- CodeCommitApprovers: This option only requires an Amazon Web Services account and a resource. It can be used for both IAM users and federated access users whose name matches the provided resource name. This is a very powerful option that offers a great deal of flexibility. For example, if you specify the Amazon Web Services account 123456789012 and Mary_Major, all of the following are counted as approvals coming from that user:<br>- An IAM user in the account (arn:aws:iam::123456789012:user/Mary_Major)<br>- A federated user identified in IAM as Mary_Major (arn:aws:sts::123456789012:federated-user/Mary_Major)<br>This option does not recognize an active session of someone assuming the role of CodeCommitReview with a role session name of Mary_Major (arn:aws:sts::123456789012:assumed-role/CodeCommitReview/Mary_Major) unless you include a wildcard (\*Mary_Major).<br>- Fully qualified ARN: This option allows you to specify the fully qualified Amazon Resource Name (ARN) of the IAM user or role.<br>For more information about IAM ARNs, wildcards, and formats, see [IAM Identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_identifiers.html) in the IAM User Guide. |
| `approvalRuleTemplateDescription` | string | no | length 0..1000 | The description of the approval rule template. Consider providing a description that explains what this template does and when it might be appropriate to associate it with repositories. |

Response (`CreateApprovalRuleTemplateOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `approvalRuleTemplate` | [ApprovalRuleTemplate](shapes-1.md#approvalruletemplate) |  | The content and structure of the created approval rule template. |

Errors: [`ApprovalRuleTemplateContentRequiredException`](shapes-1.md#approvalruletemplatecontentrequiredexception), [`ApprovalRuleTemplateNameAlreadyExistsException`](shapes-1.md#approvalruletemplatenamealreadyexistsexception), [`ApprovalRuleTemplateNameRequiredException`](shapes-1.md#approvalruletemplatenamerequiredexception), [`InvalidApprovalRuleTemplateContentException`](shapes-1.md#invalidapprovalruletemplatecontentexception), [`InvalidApprovalRuleTemplateDescriptionException`](shapes-1.md#invalidapprovalruletemplatedescriptionexception), [`InvalidApprovalRuleTemplateNameException`](shapes-1.md#invalidapprovalruletemplatenameexception), [`NumberOfRuleTemplatesExceededException`](shapes-2.md#numberofruletemplatesexceededexception)

### `CreateBranch`

- Creates a branch in a repository and points the branch to a commit.<br>Note:<br>Calling the create branch operation does not set a repository's default branch. To do this, call the update default branch operation.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.CreateBranch`
- CLI: `aws codecommit create-branch`
- boto3: `create_branch` (client `codecommit`)
- IAM actions: `codecommit:CreateBranch`

Request (`CreateBranchInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository in which you want to create the new branch. |
| `branchName` | string | yes | length 1..256 | The name of the new branch to create. |
| `commitId` | string | yes |  | The ID of the commit to point the new branch to. |

Response: none

Errors: [`BranchNameExistsException`](shapes-1.md#branchnameexistsexception), [`BranchNameRequiredException`](shapes-1.md#branchnamerequiredexception), [`CommitDoesNotExistException`](shapes-1.md#commitdoesnotexistexception), [`CommitIdRequiredException`](shapes-1.md#commitidrequiredexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidBranchNameException`](shapes-1.md#invalidbranchnameexception), [`InvalidCommitIdException`](shapes-1.md#invalidcommitidexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception)

### `CreateCommit`

- Creates a commit for a repository on the tip of a specified branch.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.CreateCommit`
- CLI: `aws codecommit create-commit`
- boto3: `create_commit` (client `codecommit`)
- IAM actions: `codecommit:CreateCommit`

Request (`CreateCommitInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository where you create the commit. |
| `branchName` | string | yes | length 1..256 | The name of the branch where you create the commit. |
| `parentCommitId` | string | no |  | The ID of the commit that is the parent of the commit you create. Not required if this is an empty repository. |
| `authorName` | string | no |  | The name of the author who created the commit. This information is used as both the author and committer for the commit. |
| `email` | string | no |  | The email address of the person who created the commit. |
| `commitMessage` | string | no |  | The commit message you want to include in the commit. Commit messages are limited to 256 KB. If no message is specified, a default message is used. |
| `keepEmptyFolders` | boolean | no | model default `false` | If the commit contains deletions, whether to keep a folder or folder structure if the changes leave the folders empty. If true, a ..gitkeep file is created for empty folders. The default is false. |
| `putFiles` | list<[PutFileEntry](shapes-2.md#putfileentry)> | no |  | The files to add or update in this commit. |
| `deleteFiles` | list<[DeleteFileEntry](shapes-1.md#deletefileentry)> | no |  | The files to delete in this commit. These files still exist in earlier commits. |
| `setFileModes` | list<[SetFileModeEntry](shapes-2.md#setfilemodeentry)> | no |  | The file modes to update for files in this commit. |

Response (`CreateCommitOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `commitId` | string |  | The full commit ID of the commit that contains your committed file changes. |
| `treeId` | string |  | The full SHA-1 pointer of the tree information for the commit that contains the commited file changes. |
| `filesAdded` | list<[FileMetadata](shapes-1.md#filemetadata)> |  | The files added as part of the committed file changes. |
| `filesUpdated` | list<[FileMetadata](shapes-1.md#filemetadata)> |  | The files updated as part of the commited file changes. |
| `filesDeleted` | list<[FileMetadata](shapes-1.md#filemetadata)> |  | The files deleted as part of the committed file changes. |

Errors: [`BranchDoesNotExistException`](shapes-1.md#branchdoesnotexistexception), [`BranchNameIsTagNameException`](shapes-1.md#branchnameistagnameexception), [`BranchNameRequiredException`](shapes-1.md#branchnamerequiredexception), [`CommitMessageLengthExceededException`](shapes-1.md#commitmessagelengthexceededexception), [`DirectoryNameConflictsWithFileNameException`](shapes-1.md#directorynameconflictswithfilenameexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`FileContentAndSourceFileSpecifiedException`](shapes-1.md#filecontentandsourcefilespecifiedexception), [`FileContentSizeLimitExceededException`](shapes-1.md#filecontentsizelimitexceededexception), [`FileDoesNotExistException`](shapes-1.md#filedoesnotexistexception), [`FileEntryRequiredException`](shapes-1.md#fileentryrequiredexception), [`FileModeRequiredException`](shapes-1.md#filemoderequiredexception), [`FileNameConflictsWithDirectoryNameException`](shapes-1.md#filenameconflictswithdirectorynameexception), [`FilePathConflictsWithSubmodulePathException`](shapes-1.md#filepathconflictswithsubmodulepathexception), [`FolderContentSizeLimitExceededException`](shapes-1.md#foldercontentsizelimitexceededexception), [`InvalidBranchNameException`](shapes-1.md#invalidbranchnameexception), [`InvalidDeletionParameterException`](shapes-1.md#invaliddeletionparameterexception), [`InvalidEmailException`](shapes-1.md#invalidemailexception), [`InvalidFileModeException`](shapes-1.md#invalidfilemodeexception), [`InvalidParentCommitIdException`](shapes-1.md#invalidparentcommitidexception), [`InvalidPathException`](shapes-1.md#invalidpathexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`MaximumFileEntriesExceededException`](shapes-2.md#maximumfileentriesexceededexception), [`NameLengthExceededException`](shapes-2.md#namelengthexceededexception), [`NoChangeException`](shapes-2.md#nochangeexception), [`ParentCommitDoesNotExistException`](shapes-2.md#parentcommitdoesnotexistexception), [`ParentCommitIdOutdatedException`](shapes-2.md#parentcommitidoutdatedexception), [`ParentCommitIdRequiredException`](shapes-2.md#parentcommitidrequiredexception), [`PathRequiredException`](shapes-2.md#pathrequiredexception), [`PutFileEntryConflictException`](shapes-2.md#putfileentryconflictexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception), [`RestrictedSourceFileException`](shapes-2.md#restrictedsourcefileexception), [`SamePathRequestException`](shapes-2.md#samepathrequestexception), [`SourceFileOrContentRequiredException`](shapes-2.md#sourcefileorcontentrequiredexception)

### `CreatePullRequest`

- Creates a pull request in the specified repository.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.CreatePullRequest`
- CLI: `aws codecommit create-pull-request`
- boto3: `create_pull_request` (client `codecommit`)
- IAM actions: `codecommit:CreatePullRequest`

Request (`CreatePullRequestInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `title` | string | yes | length 0..150 | The title of the pull request. This title is used to identify the pull request to other users in the repository. |
| `description` | string | no | length 0..10240 | A description of the pull request. |
| `targets` | list<[Target](shapes-2.md#target)> | yes |  | The targets for the pull request, including the source of the code to be reviewed (the source branch) and the destination where the creator of the pull request intends the code to be merged after the pull request is closed (the destination branch). |
| `clientRequestToken` | string | no |  | A unique, client-generated idempotency token that, when provided in a request, ensures the request cannot be repeated with a changed parameter. If a request is received with the same parameters and a token is included, the request returns information about the initial request that used that token.<br>Note:<br>The Amazon Web ServicesSDKs prepopulate client request tokens. If you are using an Amazon Web ServicesSDK, an idempotency token is created for you. |

Response (`CreatePullRequestOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `pullRequest` | [PullRequest](shapes-2.md#pullrequest) |  | Information about the newly created pull request. |

Errors: [`ClientRequestTokenRequiredException`](shapes-1.md#clientrequesttokenrequiredexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`IdempotencyParameterMismatchException`](shapes-1.md#idempotencyparametermismatchexception), [`InvalidClientRequestTokenException`](shapes-1.md#invalidclientrequesttokenexception), [`InvalidDescriptionException`](shapes-1.md#invaliddescriptionexception), [`InvalidReferenceNameException`](shapes-1.md#invalidreferencenameexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`InvalidTargetException`](shapes-1.md#invalidtargetexception), [`InvalidTargetsException`](shapes-1.md#invalidtargetsexception), [`InvalidTitleException`](shapes-1.md#invalidtitleexception), [`MaximumOpenPullRequestsExceededException`](shapes-2.md#maximumopenpullrequestsexceededexception), [`MultipleRepositoriesInPullRequestException`](shapes-2.md#multiplerepositoriesinpullrequestexception), [`ReferenceDoesNotExistException`](shapes-2.md#referencedoesnotexistexception), [`ReferenceNameRequiredException`](shapes-2.md#referencenamerequiredexception), [`ReferenceTypeNotSupportedException`](shapes-2.md#referencetypenotsupportedexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception), [`SourceAndDestinationAreSameException`](shapes-2.md#sourceanddestinationaresameexception), [`TargetRequiredException`](shapes-2.md#targetrequiredexception), [`TargetsRequiredException`](shapes-2.md#targetsrequiredexception), [`TitleRequiredException`](shapes-2.md#titlerequiredexception)

### `CreatePullRequestApprovalRule`

- Creates an approval rule for a pull request.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.CreatePullRequestApprovalRule`
- CLI: `aws codecommit create-pull-request-approval-rule`
- boto3: `create_pull_request_approval_rule` (client `codecommit`)
- IAM actions: `codecommit:CreatePullRequestApprovalRule`

Request (`CreatePullRequestApprovalRuleInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pullRequestId` | string | yes |  | The system-generated ID of the pull request for which you want to create the approval rule. |
| `approvalRuleName` | string | yes | length 1..100 | The name for the approval rule. |
| `approvalRuleContent` | string | yes | length 1..3000 | The content of the approval rule, including the number of approvals needed and the structure of an approval pool defined for approvals, if any. For more information about approval pools, see the CodeCommit User Guide.<br>Note:<br>When you create the content of the approval rule, you can specify approvers in an approval pool in one of two ways:<br>- CodeCommitApprovers: This option only requires an Amazon Web Services account and a resource. It can be used for both IAM users and federated access users whose name matches the provided resource name. This is a very powerful option that offers a great deal of flexibility. For example, if you specify the Amazon Web Services account 123456789012 and Mary_Major, all of the following would be counted as approvals coming from that user:<br>- An IAM user in the account (arn:aws:iam::123456789012:user/Mary_Major)<br>- A federated user identified in IAM as Mary_Major (arn:aws:sts::123456789012:federated-user/Mary_Major)<br>This option does not recognize an active session of someone assuming the role of CodeCommitReview with a role session name of Mary_Major (arn:aws:sts::123456789012:assumed-role/CodeCommitReview/Mary_Major) unless you include a wildcard (\*Mary_Major).<br>- Fully qualified ARN: This option allows you to specify the fully qualified Amazon Resource Name (ARN) of the IAM user or role.<br>For more information about IAM ARNs, wildcards, and formats, see [IAM Identifiers](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_identifiers.html) in the IAM User Guide. |

Response (`CreatePullRequestApprovalRuleOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `approvalRule` | [ApprovalRule](shapes-2.md#approvalrule) |  | Information about the created approval rule. |

Errors: [`ApprovalRuleContentRequiredException`](shapes-1.md#approvalrulecontentrequiredexception), [`ApprovalRuleNameAlreadyExistsException`](shapes-1.md#approvalrulenamealreadyexistsexception), [`ApprovalRuleNameRequiredException`](shapes-1.md#approvalrulenamerequiredexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidApprovalRuleContentException`](shapes-1.md#invalidapprovalrulecontentexception), [`InvalidApprovalRuleNameException`](shapes-1.md#invalidapprovalrulenameexception), [`InvalidPullRequestIdException`](shapes-1.md#invalidpullrequestidexception), [`NumberOfRulesExceededException`](shapes-2.md#numberofrulesexceededexception), [`PullRequestAlreadyClosedException`](shapes-2.md#pullrequestalreadyclosedexception), [`PullRequestDoesNotExistException`](shapes-2.md#pullrequestdoesnotexistexception), [`PullRequestIdRequiredException`](shapes-2.md#pullrequestidrequiredexception)

### `CreateRepository`

- Creates a new, empty repository.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.CreateRepository`
- CLI: `aws codecommit create-repository`
- boto3: `create_repository` (client `codecommit`)
- IAM actions: `codecommit:CreateRepository`, `codecommit:TagResource`

Request (`CreateRepositoryInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the new repository to be created.<br>Note:<br>The repository name must be unique across the calling Amazon Web Services account. Repository names are limited to 100 alphanumeric, dash, and underscore characters, and cannot include certain characters. For more information about the limits on repository names, see [Quotas](https://docs.aws.amazon.com/codecommit/latest/userguide/limits.html) in the CodeCommit User Guide. The suffix .git is prohibited. |
| `repositoryDescription` | string | no | length 0..1000 | A comment or description about the new repository.<br>Note:<br>The description field for a repository accepts all HTML characters and all valid Unicode characters. Applications that do not HTML-encode the description and display it in a webpage can expose users to potentially malicious code. Make sure that you HTML-encode the description field in any application that uses this API to display the repository description on a webpage. |
| `tags` | map<string, string> | no |  | One or more tag key-value pairs to use when tagging this repository. |
| `kmsKeyId` | string | no | pattern `^[a-zA-Z0-9:/_-]+$` | The ID of the encryption key. You can view the ID of an encryption key in the KMS console, or use the KMS APIs to programmatically retrieve a key ID. For more information about acceptable values for kmsKeyID, see [KeyId](https://docs.aws.amazon.com/kms/latest/APIReference/API_Decrypt.html#KMS-Decrypt-request-KeyId) in the Decrypt API description in the Key Management Service API Reference.<br>If no key is specified, the default `aws/codecommit` Amazon Web Services managed key is used. |

Response (`CreateRepositoryOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `repositoryMetadata` | [RepositoryMetadata](shapes-2.md#repositorymetadata) |  | Information about the newly created repository. |

Errors: [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyInvalidIdException`](shapes-1.md#encryptionkeyinvalididexception), [`EncryptionKeyInvalidUsageException`](shapes-1.md#encryptionkeyinvalidusageexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidRepositoryDescriptionException`](shapes-1.md#invalidrepositorydescriptionexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`InvalidSystemTagUsageException`](shapes-1.md#invalidsystemtagusageexception), [`InvalidTagsMapException`](shapes-1.md#invalidtagsmapexception), [`OperationNotAllowedException`](shapes-2.md#operationnotallowedexception), [`RepositoryLimitExceededException`](shapes-2.md#repositorylimitexceededexception), [`RepositoryNameExistsException`](shapes-2.md#repositorynameexistsexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception), [`TagPolicyException`](shapes-2.md#tagpolicyexception), [`TooManyTagsException`](shapes-2.md#toomanytagsexception)

### `CreateUnreferencedMergeCommit`

- Creates an unreferenced commit that represents the result of merging two branches using a specified merge strategy. This can help you determine the outcome of a potential merge. This API cannot be used with the fast-forward merge strategy because that strategy does not create a merge commit.<br>Note:<br>This unreferenced merge commit can only be accessed using the GetCommit API or through git commands such as git fetch. To retrieve this commit, you must specify its commit ID or otherwise reference it.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.CreateUnreferencedMergeCommit`
- CLI: `aws codecommit create-unreferenced-merge-commit`
- boto3: `create_unreferenced_merge_commit` (client `codecommit`)
- IAM actions: `codecommit:CreateUnreferencedMergeCommit`

Request (`CreateUnreferencedMergeCommitInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository where you want to create the unreferenced merge commit. |
| `sourceCommitSpecifier` | string | yes |  | The branch, tag, HEAD, or other fully qualified reference used to identify a commit (for example, a branch name or a full commit ID). |
| `destinationCommitSpecifier` | string | yes |  | The branch, tag, HEAD, or other fully qualified reference used to identify a commit (for example, a branch name or a full commit ID). |
| `mergeOption` | [MergeOptionTypeEnum](shapes-2.md#mergeoptiontypeenum) | yes |  | The merge option or strategy you want to use to merge the code. |
| `conflictDetailLevel` | [ConflictDetailLevelTypeEnum](shapes-1.md#conflictdetailleveltypeenum) | no |  | The level of conflict detail to use. If unspecified, the default FILE_LEVEL is used, which returns a not-mergeable result if the same file has differences in both branches. If LINE_LEVEL is specified, a conflict is considered not mergeable if the same file in both branches has differences on the same line. |
| `conflictResolutionStrategy` | [ConflictResolutionStrategyTypeEnum](shapes-1.md#conflictresolutionstrategytypeenum) | no |  | Specifies which branch to use when resolving conflicts, or whether to attempt automatically merging two versions of a file. The default is NONE, which requires any conflicts to be resolved manually before the merge operation is successful. |
| `authorName` | string | no |  | The name of the author who created the unreferenced commit. This information is used as both the author and committer for the commit. |
| `email` | string | no |  | The email address for the person who created the unreferenced commit. |
| `commitMessage` | string | no |  | The commit message for the unreferenced commit. |
| `keepEmptyFolders` | boolean | no | model default `false` | If the commit contains deletions, whether to keep a folder or folder structure if the changes leave the folders empty. If this is specified as true, a .gitkeep file is created for empty folders. The default is false. |
| `conflictResolution` | [ConflictResolution](shapes-2.md#conflictresolution) | no |  | If AUTOMERGE is the conflict resolution strategy, a list of inputs to use when resolving conflicts during a merge. |

Response (`CreateUnreferencedMergeCommitOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `commitId` | string |  | The full commit ID of the commit that contains your merge results. |
| `treeId` | string |  | The full SHA-1 pointer of the tree information for the commit that contains the merge results. |

Errors: [`CommitDoesNotExistException`](shapes-1.md#commitdoesnotexistexception), [`CommitMessageLengthExceededException`](shapes-1.md#commitmessagelengthexceededexception), [`CommitRequiredException`](shapes-1.md#commitrequiredexception), [`ConcurrentReferenceUpdateException`](shapes-1.md#concurrentreferenceupdateexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`FileContentSizeLimitExceededException`](shapes-1.md#filecontentsizelimitexceededexception), [`FileModeRequiredException`](shapes-1.md#filemoderequiredexception), [`FolderContentSizeLimitExceededException`](shapes-1.md#foldercontentsizelimitexceededexception), [`InvalidCommitException`](shapes-1.md#invalidcommitexception), [`InvalidConflictDetailLevelException`](shapes-1.md#invalidconflictdetaillevelexception), [`InvalidConflictResolutionException`](shapes-1.md#invalidconflictresolutionexception), [`InvalidConflictResolutionStrategyException`](shapes-1.md#invalidconflictresolutionstrategyexception), [`InvalidEmailException`](shapes-1.md#invalidemailexception), [`InvalidFileModeException`](shapes-1.md#invalidfilemodeexception), [`InvalidMergeOptionException`](shapes-1.md#invalidmergeoptionexception), [`InvalidPathException`](shapes-1.md#invalidpathexception), [`InvalidReplacementContentException`](shapes-1.md#invalidreplacementcontentexception), [`InvalidReplacementTypeException`](shapes-1.md#invalidreplacementtypeexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`ManualMergeRequiredException`](shapes-1.md#manualmergerequiredexception), [`MaximumConflictResolutionEntriesExceededException`](shapes-2.md#maximumconflictresolutionentriesexceededexception), [`MaximumFileContentToLoadExceededException`](shapes-2.md#maximumfilecontenttoloadexceededexception), [`MaximumItemsToCompareExceededException`](shapes-2.md#maximumitemstocompareexceededexception), [`MergeOptionRequiredException`](shapes-2.md#mergeoptionrequiredexception), [`MultipleConflictResolutionEntriesException`](shapes-2.md#multipleconflictresolutionentriesexception), [`NameLengthExceededException`](shapes-2.md#namelengthexceededexception), [`PathRequiredException`](shapes-2.md#pathrequiredexception), [`ReplacementContentRequiredException`](shapes-2.md#replacementcontentrequiredexception), [`ReplacementTypeRequiredException`](shapes-2.md#replacementtyperequiredexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception), [`TipsDivergenceExceededException`](shapes-2.md#tipsdivergenceexceededexception)

### `DeleteApprovalRuleTemplate`

- Deletes a specified approval rule template. Deleting a template does not remove approval rules on pull requests already created with the template.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.DeleteApprovalRuleTemplate`
- CLI: `aws codecommit delete-approval-rule-template`
- boto3: `delete_approval_rule_template` (client `codecommit`)
- IAM actions: `codecommit:DeleteApprovalRuleTemplate`

Request (`DeleteApprovalRuleTemplateInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `approvalRuleTemplateName` | string | yes | length 1..100 | The name of the approval rule template to delete. |

Response (`DeleteApprovalRuleTemplateOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `approvalRuleTemplateId` | string |  | The system-generated ID of the deleted approval rule template. If the template has been previously deleted, the only response is a 200 OK. |

Errors: [`ApprovalRuleTemplateInUseException`](shapes-1.md#approvalruletemplateinuseexception), [`ApprovalRuleTemplateNameRequiredException`](shapes-1.md#approvalruletemplatenamerequiredexception), [`InvalidApprovalRuleTemplateNameException`](shapes-1.md#invalidapprovalruletemplatenameexception)

### `DeleteBranch`

- Deletes a branch from a repository, unless that branch is the default branch for the repository.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.DeleteBranch`
- CLI: `aws codecommit delete-branch`
- boto3: `delete_branch` (client `codecommit`)
- IAM actions: `codecommit:DeleteBranch`

Request (`DeleteBranchInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository that contains the branch to be deleted. |
| `branchName` | string | yes | length 1..256 | The name of the branch to delete. |

Response (`DeleteBranchOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `deletedBranch` | [BranchInfo](shapes-1.md#branchinfo) |  | Information about the branch deleted by the operation, including the branch name and the commit ID that was the tip of the branch. |

Errors: [`BranchNameRequiredException`](shapes-1.md#branchnamerequiredexception), [`DefaultBranchCannotBeDeletedException`](shapes-1.md#defaultbranchcannotbedeletedexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidBranchNameException`](shapes-1.md#invalidbranchnameexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception)

### `DeleteCommentContent`

- Deletes the content of a comment made on a change, file, or commit in a repository.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.DeleteCommentContent`
- CLI: `aws codecommit delete-comment-content`
- boto3: `delete_comment_content` (client `codecommit`)
- IAM actions: `codecommit:DeleteCommentContent`

Request (`DeleteCommentContentInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `commentId` | string | yes |  | The unique, system-generated ID of the comment. To get this ID, use GetCommentsForComparedCommit or GetCommentsForPullRequest. |

Response (`DeleteCommentContentOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `comment` | [Comment](shapes-1.md#comment) |  | Information about the comment you just deleted. |

Errors: [`CommentDeletedException`](shapes-1.md#commentdeletedexception), [`CommentDoesNotExistException`](shapes-1.md#commentdoesnotexistexception), [`CommentIdRequiredException`](shapes-1.md#commentidrequiredexception), [`InvalidCommentIdException`](shapes-1.md#invalidcommentidexception)

### `DeleteFile`

- Deletes a specified file from a specified branch. A commit is created on the branch that contains the revision. The file still exists in the commits earlier to the commit that contains the deletion.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.DeleteFile`
- CLI: `aws codecommit delete-file`
- boto3: `delete_file` (client `codecommit`)
- IAM actions: `codecommit:DeleteFile`

Request (`DeleteFileInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository that contains the file to delete. |
| `branchName` | string | yes | length 1..256 | The name of the branch where the commit that deletes the file is made. |
| `filePath` | string | yes |  | The fully qualified path to the file that to be deleted, including the full name and extension of that file. For example, /examples/file.md is a fully qualified path to a file named file.md in a folder named examples. |
| `parentCommitId` | string | yes |  | The ID of the commit that is the tip of the branch where you want to create the commit that deletes the file. This must be the HEAD commit for the branch. The commit that deletes the file is created from this commit ID. |
| `keepEmptyFolders` | boolean | no | model default `false` | If a file is the only object in the folder or directory, specifies whether to delete the folder or directory that contains the file. By default, empty folders are deleted. This includes empty folders that are part of the directory structure. For example, if the path to a file is dir1/dir2/dir3/dir4, and dir2 and dir3 are empty, deleting the last file in dir4 also deletes the empty folders dir4, dir3, and dir2. |
| `commitMessage` | string | no |  | The commit message you want to include as part of deleting the file. Commit messages are limited to 256 KB. If no message is specified, a default message is used. |
| `name` | string | no |  | The name of the author of the commit that deletes the file. If no name is specified, the user's ARN is used as the author name and committer name. |
| `email` | string | no |  | The email address for the commit that deletes the file. If no email address is specified, the email address is left blank. |

Response (`DeleteFileOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `commitId` | string |  | The full commit ID of the commit that contains the change that deletes the file. |
| `blobId` | string |  | The blob ID removed from the tree as part of deleting the file. |
| `treeId` | string |  | The full SHA-1 pointer of the tree information for the commit that contains the delete file change. |
| `filePath` | string |  | The fully qualified path to the file to be deleted, including the full name and extension of that file. |

Errors: [`BranchDoesNotExistException`](shapes-1.md#branchdoesnotexistexception), [`BranchNameIsTagNameException`](shapes-1.md#branchnameistagnameexception), [`BranchNameRequiredException`](shapes-1.md#branchnamerequiredexception), [`CommitMessageLengthExceededException`](shapes-1.md#commitmessagelengthexceededexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`FileDoesNotExistException`](shapes-1.md#filedoesnotexistexception), [`InvalidBranchNameException`](shapes-1.md#invalidbranchnameexception), [`InvalidEmailException`](shapes-1.md#invalidemailexception), [`InvalidParentCommitIdException`](shapes-1.md#invalidparentcommitidexception), [`InvalidPathException`](shapes-1.md#invalidpathexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`NameLengthExceededException`](shapes-2.md#namelengthexceededexception), [`ParentCommitDoesNotExistException`](shapes-2.md#parentcommitdoesnotexistexception), [`ParentCommitIdOutdatedException`](shapes-2.md#parentcommitidoutdatedexception), [`ParentCommitIdRequiredException`](shapes-2.md#parentcommitidrequiredexception), [`PathRequiredException`](shapes-2.md#pathrequiredexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception)

### `DeletePullRequestApprovalRule`

- Deletes an approval rule from a specified pull request. Approval rules can be deleted from a pull request only if the pull request is open, and if the approval rule was created specifically for a pull request and not generated from an approval rule template associated with the repository where the pull request was created. You cannot delete an approval rule from a merged or closed pull request.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.DeletePullRequestApprovalRule`
- CLI: `aws codecommit delete-pull-request-approval-rule`
- boto3: `delete_pull_request_approval_rule` (client `codecommit`)
- IAM actions: `codecommit:DeletePullRequestApprovalRule`

Request (`DeletePullRequestApprovalRuleInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pullRequestId` | string | yes |  | The system-generated ID of the pull request that contains the approval rule you want to delete. |
| `approvalRuleName` | string | yes | length 1..100 | The name of the approval rule you want to delete. |

Response (`DeletePullRequestApprovalRuleOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `approvalRuleId` | string |  | The ID of the deleted approval rule.<br>Note:<br>If the approval rule was deleted in an earlier API call, the response is 200 OK without content. |

Errors: [`ApprovalRuleNameRequiredException`](shapes-1.md#approvalrulenamerequiredexception), [`CannotDeleteApprovalRuleFromTemplateException`](shapes-1.md#cannotdeleteapprovalrulefromtemplateexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidApprovalRuleNameException`](shapes-1.md#invalidapprovalrulenameexception), [`InvalidPullRequestIdException`](shapes-1.md#invalidpullrequestidexception), [`PullRequestAlreadyClosedException`](shapes-2.md#pullrequestalreadyclosedexception), [`PullRequestDoesNotExistException`](shapes-2.md#pullrequestdoesnotexistexception), [`PullRequestIdRequiredException`](shapes-2.md#pullrequestidrequiredexception)

### `DeleteRepository`

- Deletes a repository. If a specified repository was already deleted, a null repository ID is returned.<br>Important:<br>Deleting a repository also deletes all associated objects and metadata. After a repository is deleted, all future push calls to the deleted repository fail.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.DeleteRepository`
- CLI: `aws codecommit delete-repository`
- boto3: `delete_repository` (client `codecommit`)
- IAM actions: `codecommit:DeleteRepository`

Request (`DeleteRepositoryInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository to delete. |

Response (`DeleteRepositoryOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `repositoryId` | string |  | The ID of the repository that was deleted. |

Errors: [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception)

### `DescribeMergeConflicts`

- Returns information about one or more merge conflicts in the attempted merge of two commit specifiers using the squash or three-way merge strategy. If the merge option for the attempted merge is specified as FAST_FORWARD_MERGE, an exception is thrown.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.DescribeMergeConflicts`
- CLI: `aws codecommit describe-merge-conflicts`
- boto3: `describe_merge_conflicts` (client `codecommit`)
- IAM actions: `codecommit:DescribeMergeConflicts`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxMergeHunks`

Request (`DescribeMergeConflictsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository where you want to get information about a merge conflict. |
| `destinationCommitSpecifier` | string | yes |  | The branch, tag, HEAD, or other fully qualified reference used to identify a commit (for example, a branch name or a full commit ID). |
| `sourceCommitSpecifier` | string | yes |  | The branch, tag, HEAD, or other fully qualified reference used to identify a commit (for example, a branch name or a full commit ID). |
| `mergeOption` | [MergeOptionTypeEnum](shapes-2.md#mergeoptiontypeenum) | yes |  | The merge option or strategy you want to use to merge the code. |
| `maxMergeHunks` | integer | no |  | The maximum number of merge hunks to include in the output. |
| `filePath` | string | yes |  | The path of the target files used to describe the conflicts. |
| `conflictDetailLevel` | [ConflictDetailLevelTypeEnum](shapes-1.md#conflictdetailleveltypeenum) | no |  | The level of conflict detail to use. If unspecified, the default FILE_LEVEL is used, which returns a not-mergeable result if the same file has differences in both branches. If LINE_LEVEL is specified, a conflict is considered not mergeable if the same file in both branches has differences on the same line. |
| `conflictResolutionStrategy` | [ConflictResolutionStrategyTypeEnum](shapes-1.md#conflictresolutionstrategytypeenum) | no |  | Specifies which branch to use when resolving conflicts, or whether to attempt automatically merging two versions of a file. The default is NONE, which requires any conflicts to be resolved manually before the merge operation is successful. |
| `nextToken` | string | no |  | An enumeration token that, when provided in a request, returns the next batch of the results. |

Response (`DescribeMergeConflictsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `conflictMetadata` | [ConflictMetadata](shapes-2.md#conflictmetadata) |  | Contains metadata about the conflicts found in the merge. |
| `mergeHunks` | list<[MergeHunk](shapes-2.md#mergehunk)> |  | A list of merge hunks of the differences between the files or lines. |
| `nextToken` | string |  | An enumeration token that can be used in a request to return the next batch of the results. |
| `destinationCommitId` | string |  | The commit ID of the destination commit specifier that was used in the merge evaluation. |
| `sourceCommitId` | string |  | The commit ID of the source commit specifier that was used in the merge evaluation. |
| `baseCommitId` | string |  | The commit ID of the merge base. |

Errors: [`CommitDoesNotExistException`](shapes-1.md#commitdoesnotexistexception), [`CommitRequiredException`](shapes-1.md#commitrequiredexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`FileDoesNotExistException`](shapes-1.md#filedoesnotexistexception), [`InvalidCommitException`](shapes-1.md#invalidcommitexception), [`InvalidConflictDetailLevelException`](shapes-1.md#invalidconflictdetaillevelexception), [`InvalidConflictResolutionStrategyException`](shapes-1.md#invalidconflictresolutionstrategyexception), [`InvalidContinuationTokenException`](shapes-1.md#invalidcontinuationtokenexception), [`InvalidMaxMergeHunksException`](shapes-1.md#invalidmaxmergehunksexception), [`InvalidMergeOptionException`](shapes-1.md#invalidmergeoptionexception), [`InvalidPathException`](shapes-1.md#invalidpathexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`MaximumFileContentToLoadExceededException`](shapes-2.md#maximumfilecontenttoloadexceededexception), [`MaximumItemsToCompareExceededException`](shapes-2.md#maximumitemstocompareexceededexception), [`MergeOptionRequiredException`](shapes-2.md#mergeoptionrequiredexception), [`PathRequiredException`](shapes-2.md#pathrequiredexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception), [`TipsDivergenceExceededException`](shapes-2.md#tipsdivergenceexceededexception)

### `DescribePullRequestEvents`

- Returns information about one or more pull request events.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.DescribePullRequestEvents`
- CLI: `aws codecommit describe-pull-request-events`
- boto3: `describe_pull_request_events` (client `codecommit`)
- IAM actions: `codecommit:DescribePullRequestEvents`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`DescribePullRequestEventsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pullRequestId` | string | yes |  | The system-generated ID of the pull request. To get this ID, use ListPullRequests. |
| `pullRequestEventType` | [PullRequestEventType](shapes-2.md#pullrequesteventtype) | no |  | Optional. The pull request event type about which you want to return information. |
| `actorArn` | string | no |  | The Amazon Resource Name (ARN) of the user whose actions resulted in the event. Examples include updating the pull request with more commits or changing the status of a pull request. |
| `nextToken` | string | no |  | An enumeration token that, when provided in a request, returns the next batch of the results. |
| `maxResults` | integer | no |  | A non-zero, non-negative integer used to limit the number of returned results. The default is 100 events, which is also the maximum number of events that can be returned in a result. |

Response (`DescribePullRequestEventsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `pullRequestEvents` | list<[PullRequestEvent](shapes-2.md#pullrequestevent)> |  | Information about the pull request events. |
| `nextToken` | string |  | An enumeration token that can be used in a request to return the next batch of the results. |

Errors: [`ActorDoesNotExistException`](shapes-1.md#actordoesnotexistexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidActorArnException`](shapes-1.md#invalidactorarnexception), [`InvalidContinuationTokenException`](shapes-1.md#invalidcontinuationtokenexception), [`InvalidMaxResultsException`](shapes-1.md#invalidmaxresultsexception), [`InvalidPullRequestEventTypeException`](shapes-1.md#invalidpullrequesteventtypeexception), [`InvalidPullRequestIdException`](shapes-1.md#invalidpullrequestidexception), [`PullRequestDoesNotExistException`](shapes-2.md#pullrequestdoesnotexistexception), [`PullRequestIdRequiredException`](shapes-2.md#pullrequestidrequiredexception)

### `DisassociateApprovalRuleTemplateFromRepository`

- Removes the association between a template and a repository so that approval rules based on the template are not automatically created when pull requests are created in the specified repository. This does not delete any approval rules previously created for pull requests through the template association.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.DisassociateApprovalRuleTemplateFromRepository`
- CLI: `aws codecommit disassociate-approval-rule-template-from-repository`
- boto3: `disassociate_approval_rule_template_from_repository` (client `codecommit`)
- IAM actions: `codecommit:DisassociateApprovalRuleTemplateFromRepository`

Request (`DisassociateApprovalRuleTemplateFromRepositoryInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `approvalRuleTemplateName` | string | yes | length 1..100 | The name of the approval rule template to disassociate from a specified repository. |
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository you want to disassociate from the template. |

Response: none

Errors: [`ApprovalRuleTemplateDoesNotExistException`](shapes-1.md#approvalruletemplatedoesnotexistexception), [`ApprovalRuleTemplateNameRequiredException`](shapes-1.md#approvalruletemplatenamerequiredexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidApprovalRuleTemplateNameException`](shapes-1.md#invalidapprovalruletemplatenameexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception)

### `EvaluatePullRequestApprovalRules`

- Evaluates whether a pull request has met all the conditions specified in its associated approval rules.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.EvaluatePullRequestApprovalRules`
- CLI: `aws codecommit evaluate-pull-request-approval-rules`
- boto3: `evaluate_pull_request_approval_rules` (client `codecommit`)
- IAM actions: `codecommit:EvaluatePullRequestApprovalRules`

Request (`EvaluatePullRequestApprovalRulesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pullRequestId` | string | yes |  | The system-generated ID of the pull request you want to evaluate. |
| `revisionId` | string | yes |  | The system-generated ID for the pull request revision. To retrieve the most recent revision ID for a pull request, use GetPullRequest. |

Response (`EvaluatePullRequestApprovalRulesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `evaluation` | [Evaluation](shapes-1.md#evaluation) |  | The result of the evaluation, including the names of the rules whose conditions have been met (if any), the names of the rules whose conditions have not been met (if any), whether the pull request is in the approved state, and whether the pull request approval rule has been set aside by an override. |

Errors: [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidPullRequestIdException`](shapes-1.md#invalidpullrequestidexception), [`InvalidRevisionIdException`](shapes-1.md#invalidrevisionidexception), [`PullRequestDoesNotExistException`](shapes-2.md#pullrequestdoesnotexistexception), [`PullRequestIdRequiredException`](shapes-2.md#pullrequestidrequiredexception), [`RevisionIdRequiredException`](shapes-2.md#revisionidrequiredexception), [`RevisionNotCurrentException`](shapes-2.md#revisionnotcurrentexception)

### `GetApprovalRuleTemplate`

- Returns information about a specified approval rule template.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.GetApprovalRuleTemplate`
- CLI: `aws codecommit get-approval-rule-template`
- boto3: `get_approval_rule_template` (client `codecommit`)
- IAM actions: `codecommit:GetApprovalRuleTemplate`

Request (`GetApprovalRuleTemplateInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `approvalRuleTemplateName` | string | yes | length 1..100 | The name of the approval rule template for which you want to get information. |

Response (`GetApprovalRuleTemplateOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `approvalRuleTemplate` | [ApprovalRuleTemplate](shapes-1.md#approvalruletemplate) |  | The content and structure of the approval rule template. |

Errors: [`ApprovalRuleTemplateDoesNotExistException`](shapes-1.md#approvalruletemplatedoesnotexistexception), [`ApprovalRuleTemplateNameRequiredException`](shapes-1.md#approvalruletemplatenamerequiredexception), [`InvalidApprovalRuleTemplateNameException`](shapes-1.md#invalidapprovalruletemplatenameexception)

### `GetBlob`

- Returns the base-64 encoded content of an individual blob in a repository.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.GetBlob`
- CLI: `aws codecommit get-blob`
- boto3: `get_blob` (client `codecommit`)
- IAM actions: `codecommit:GetBlob`

Request (`GetBlobInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository that contains the blob. |
| `blobId` | string | yes |  | The ID of the blob, which is its SHA-1 pointer. |

Response (`GetBlobOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `content` | blob |  | The content of the blob, usually a file. |

Errors: [`BlobIdDoesNotExistException`](shapes-1.md#blobiddoesnotexistexception), [`BlobIdRequiredException`](shapes-1.md#blobidrequiredexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`FileTooLargeException`](shapes-1.md#filetoolargeexception), [`InvalidBlobIdException`](shapes-1.md#invalidblobidexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception)

### `GetBlobDifferences`

- Returns a structured, line-level diff between two blob versions in a repository. The diff is returned as an ordered list of hunks, where each hunk represents a contiguous run of changed lines together with any surrounding unchanged context lines.<br>Results are paginated. Use `MaxResults` and `NextToken` to retrieve additional pages.<br>For the typical usage workflow, see GetDifferences.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.GetBlobDifferences`
- CLI: `aws codecommit get-blob-differences`
- boto3: `get_blob_differences` (client `codecommit`)
- IAM actions: `codecommit:GetBlobDifferences`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `hunks`, pageSize `MaxResults`

Request (`GetBlobDifferencesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository that contains the blobs to compare. |
| `afterBlobId` | string | yes |  | The ID of the "after" (destination) blob in the diff. Typically the value of `afterBlob.blobId` from a `Difference` object returned by GetDifferences. |
| `beforeBlobId` | string | no |  | The ID of the "before" (source) blob in the diff. Typically the value of `beforeBlob.blobId` from a `Difference` object returned by GetDifferences.<br>If you do not specify a value, the operation returns a diff against an empty before-state. This is equivalent to treating the file as newly added. |
| `contextLines` | integer | no |  | The number of unchanged lines of context to include before and after each block of changes in a hunk. Valid values are 0 through 20. Defaults to `3`. |
| `ignoreWhitespace` | boolean | no |  | Specifies whether to ignore whitespace-only changes when computing the diff. When `true`, the operation treats lines that differ only in whitespace as unchanged. Defaults to `false`. |
| `MaxResults` | integer | no |  | The maximum number of `DiffHunk` entries to return in a single response page. Defaults to `100`. |
| `NextToken` | string | no |  | An enumeration token that returns the next batch of results when present in a request. |

Response (`GetBlobDifferencesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `hunks` | list<[DiffHunk](shapes-1.md#diffhunk)> | length 0..1000 | An ordered list of diff hunks. Each hunk represents a contiguous run of changed and adjacent context lines. The list is empty when the blobs are identical or when the content is binary. The list is also empty when a paginated request has already returned all hunks in earlier pages, in which case `NextToken` is also `null`. |
| `isBinary` | boolean |  | Specifies whether the operation treated the diff content as binary. When `true`, the operation does not compute a line-level diff and `hunks` is empty. |
| `beforeBlobSize` | long | model default `0` | The size, in bytes, of the blob identified by `beforeBlobId`. Returns `0` when you do not specify `beforeBlobId`. |
| `afterBlobSize` | long | model default `0` | The size, in bytes, of the blob identified by `afterBlobId`. |
| `NextToken` | string |  | An enumeration token that can be used in a request to return the next batch of `DiffHunk` entries. `null` when the response contains the final page of the diff. |

Errors: [`BlobIdDoesNotExistException`](shapes-1.md#blobiddoesnotexistexception), [`BlobIdRequiredException`](shapes-1.md#blobidrequiredexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`FileTooLargeException`](shapes-1.md#filetoolargeexception), [`InvalidBlobIdException`](shapes-1.md#invalidblobidexception), [`InvalidContinuationTokenException`](shapes-1.md#invalidcontinuationtokenexception), [`InvalidMaxResultsException`](shapes-1.md#invalidmaxresultsexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception), [`ValidationException`](shapes-2.md#validationexception)

### `GetBranch`

- Returns information about a repository branch, including its name and the last commit ID.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.GetBranch`
- CLI: `aws codecommit get-branch`
- boto3: `get_branch` (client `codecommit`)
- IAM actions: `codecommit:GetBranch`

Request (`GetBranchInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | no | length 1..100; pattern `^[\w\.-]+$` | The name of the repository that contains the branch for which you want to retrieve information. |
| `branchName` | string | no | length 1..256 | The name of the branch for which you want to retrieve information. |

Response (`GetBranchOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `branch` | [BranchInfo](shapes-1.md#branchinfo) |  | The name of the branch. |

Errors: [`BranchDoesNotExistException`](shapes-1.md#branchdoesnotexistexception), [`BranchNameRequiredException`](shapes-1.md#branchnamerequiredexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidBranchNameException`](shapes-1.md#invalidbranchnameexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception)

### `GetComment`

- Returns the content of a comment made on a change, file, or commit in a repository.<br>Note:<br>Reaction counts might include numbers from user identities who were deleted after the reaction was made. For a count of reactions from active identities, use GetCommentReactions.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.GetComment`
- CLI: `aws codecommit get-comment`
- boto3: `get_comment` (client `codecommit`)
- IAM actions: `codecommit:GetComment`

Request (`GetCommentInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `commentId` | string | yes |  | The unique, system-generated ID of the comment. To get this ID, use GetCommentsForComparedCommit or GetCommentsForPullRequest. |

Response (`GetCommentOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `comment` | [Comment](shapes-1.md#comment) |  | The contents of the comment. |

Errors: [`CommentDeletedException`](shapes-1.md#commentdeletedexception), [`CommentDoesNotExistException`](shapes-1.md#commentdoesnotexistexception), [`CommentIdRequiredException`](shapes-1.md#commentidrequiredexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidCommentIdException`](shapes-1.md#invalidcommentidexception)

### `GetCommentReactions`

- Returns information about reactions to a specified comment ID. Reactions from users who have been deleted will not be included in the count.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.GetCommentReactions`
- CLI: `aws codecommit get-comment-reactions`
- boto3: `get_comment_reactions` (client `codecommit`)
- IAM actions: `codecommit:GetCommentReactions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`GetCommentReactionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `commentId` | string | yes |  | The ID of the comment for which you want to get reactions information. |
| `reactionUserArn` | string | no |  | Optional. The Amazon Resource Name (ARN) of the user or identity for which you want to get reaction information. |
| `nextToken` | string | no |  | An enumeration token that, when provided in a request, returns the next batch of the results. |
| `maxResults` | integer | no |  | A non-zero, non-negative integer used to limit the number of returned results. The default is the same as the allowed maximum, 1,000. |

Response (`GetCommentReactionsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `reactionsForComment` | list<[ReactionForComment](shapes-2.md#reactionforcomment)> |  | An array of reactions to the specified comment. |
| `nextToken` | string |  | An enumeration token that can be used in a request to return the next batch of the results. |

Errors: [`CommentDeletedException`](shapes-1.md#commentdeletedexception), [`CommentDoesNotExistException`](shapes-1.md#commentdoesnotexistexception), [`CommentIdRequiredException`](shapes-1.md#commentidrequiredexception), [`InvalidCommentIdException`](shapes-1.md#invalidcommentidexception), [`InvalidContinuationTokenException`](shapes-1.md#invalidcontinuationtokenexception), [`InvalidMaxResultsException`](shapes-1.md#invalidmaxresultsexception), [`InvalidReactionUserArnException`](shapes-1.md#invalidreactionuserarnexception)

### `GetCommentsForComparedCommit`

- Returns information about comments made on the comparison between two commits.<br>Note:<br>Reaction counts might include numbers from user identities who were deleted after the reaction was made. For a count of reactions from active identities, use GetCommentReactions.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.GetCommentsForComparedCommit`
- CLI: `aws codecommit get-comments-for-compared-commit`
- boto3: `get_comments_for_compared_commit` (client `codecommit`)
- IAM actions: `codecommit:GetCommentsForComparedCommit`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`GetCommentsForComparedCommitInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository where you want to compare commits. |
| `beforeCommitId` | string | no |  | To establish the directionality of the comparison, the full commit ID of the before commit. |
| `afterCommitId` | string | yes |  | To establish the directionality of the comparison, the full commit ID of the after commit. |
| `nextToken` | string | no |  | An enumeration token that when provided in a request, returns the next batch of the results. |
| `maxResults` | integer | no |  | A non-zero, non-negative integer used to limit the number of returned results. The default is 100 comments, but you can configure up to 500. |

Response (`GetCommentsForComparedCommitOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `commentsForComparedCommitData` | list<[CommentsForComparedCommit](shapes-2.md#commentsforcomparedcommit)> |  | A list of comment objects on the compared commit. |
| `nextToken` | string |  | An enumeration token that can be used in a request to return the next batch of the results. |

Errors: [`CommitDoesNotExistException`](shapes-1.md#commitdoesnotexistexception), [`CommitIdRequiredException`](shapes-1.md#commitidrequiredexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidCommitIdException`](shapes-1.md#invalidcommitidexception), [`InvalidContinuationTokenException`](shapes-1.md#invalidcontinuationtokenexception), [`InvalidMaxResultsException`](shapes-1.md#invalidmaxresultsexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception)

### `GetCommentsForPullRequest`

- Returns comments made on a pull request.<br>Note:<br>Reaction counts might include numbers from user identities who were deleted after the reaction was made. For a count of reactions from active identities, use GetCommentReactions.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.GetCommentsForPullRequest`
- CLI: `aws codecommit get-comments-for-pull-request`
- boto3: `get_comments_for_pull_request` (client `codecommit`)
- IAM actions: `codecommit:GetCommentsForPullRequest`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`GetCommentsForPullRequestInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pullRequestId` | string | yes |  | The system-generated ID of the pull request. To get this ID, use ListPullRequests. |
| `repositoryName` | string | no | length 1..100; pattern `^[\w\.-]+$` | The name of the repository that contains the pull request. Requirement is conditional: `repositoryName` must be specified when `beforeCommitId` and `afterCommitId` are included. |
| `beforeCommitId` | string | no |  | The full commit ID of the commit in the destination branch that was the tip of the branch at the time the pull request was created. Requirement is conditional: `beforeCommitId` must be specified when `repositoryName` is included. |
| `afterCommitId` | string | no |  | The full commit ID of the commit in the source branch that was the tip of the branch at the time the comment was made. Requirement is conditional: `afterCommitId` must be specified when `repositoryName` is included. |
| `nextToken` | string | no |  | An enumeration token that, when provided in a request, returns the next batch of the results. |
| `maxResults` | integer | no |  | A non-zero, non-negative integer used to limit the number of returned results. The default is 100 comments. You can return up to 500 comments with a single request. |

Response (`GetCommentsForPullRequestOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `commentsForPullRequestData` | list<[CommentsForPullRequest](shapes-2.md#commentsforpullrequest)> |  | An array of comment objects on the pull request. |
| `nextToken` | string |  | An enumeration token that can be used in a request to return the next batch of the results. |

Errors: [`CommitDoesNotExistException`](shapes-1.md#commitdoesnotexistexception), [`CommitIdRequiredException`](shapes-1.md#commitidrequiredexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidCommitIdException`](shapes-1.md#invalidcommitidexception), [`InvalidContinuationTokenException`](shapes-1.md#invalidcontinuationtokenexception), [`InvalidMaxResultsException`](shapes-1.md#invalidmaxresultsexception), [`InvalidPullRequestIdException`](shapes-1.md#invalidpullrequestidexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`PullRequestDoesNotExistException`](shapes-2.md#pullrequestdoesnotexistexception), [`PullRequestIdRequiredException`](shapes-2.md#pullrequestidrequiredexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception), [`RepositoryNotAssociatedWithPullRequestException`](shapes-2.md#repositorynotassociatedwithpullrequestexception)

### `GetCommit`

- Returns information about a commit, including commit message and committer information.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.GetCommit`
- CLI: `aws codecommit get-commit`
- boto3: `get_commit` (client `codecommit`)
- IAM actions: `codecommit:GetCommit`

Request (`GetCommitInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository to which the commit was made. |
| `commitId` | string | yes |  | The commit ID. Commit IDs are the full SHA ID of the commit. |

Response (`GetCommitOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `commit` | [Commit](shapes-2.md#commit) |  | A commit data type object that contains information about the specified commit. |

Errors: [`CommitIdDoesNotExistException`](shapes-1.md#commitiddoesnotexistexception), [`CommitIdRequiredException`](shapes-1.md#commitidrequiredexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidCommitIdException`](shapes-1.md#invalidcommitidexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception)

### `GetDifferences`

- Returns information about the differences in a valid commit specifier (such as a branch, tag, HEAD, commit ID, or other fully qualified reference). Results can be limited to a specified path.<br>For line-level diff details, pass the `beforeBlob.blobId` and `afterBlob.blobId` values from a `Difference` object to GetBlobDifferences.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.GetDifferences`
- CLI: `aws codecommit get-differences`
- boto3: `get_differences` (client `codecommit`)
- IAM actions: `codecommit:GetDifferences`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`GetDifferencesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository where you want to get differences. |
| `beforeCommitSpecifier` | string | no |  | The branch, tag, HEAD, or other fully qualified reference used to identify a commit (for example, the full commit ID). Optional. If not specified, all changes before the `afterCommitSpecifier` value are shown. If you do not use `beforeCommitSpecifier` in your request, consider limiting the results with `maxResults`. |
| `afterCommitSpecifier` | string | yes |  | The branch, tag, HEAD, or other fully qualified reference used to identify a commit. |
| `beforePath` | string | no |  | The file path in which to check for differences. Limits the results to this path. Can also be used to specify the previous name of a directory or folder. If `beforePath` and `afterPath` are not specified, differences are shown for all paths. |
| `afterPath` | string | no |  | The file path in which to check differences. Limits the results to this path. Can also be used to specify the changed name of a directory or folder, if it has changed. If not specified, differences are shown for all paths. |
| `MaxResults` | integer | no |  | A non-zero, non-negative integer used to limit the number of returned results. |
| `NextToken` | string | no |  | An enumeration token that, when provided in a request, returns the next batch of the results. |

Response (`GetDifferencesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `differences` | list<[Difference](shapes-1.md#difference)> |  | A data type object that contains information about the differences, including whether the difference is added, modified, or deleted (A, D, M). |
| `NextToken` | string |  | An enumeration token that can be used in a request to return the next batch of the results. |

Errors: [`CommitDoesNotExistException`](shapes-1.md#commitdoesnotexistexception), [`CommitRequiredException`](shapes-1.md#commitrequiredexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidCommitException`](shapes-1.md#invalidcommitexception), [`InvalidCommitIdException`](shapes-1.md#invalidcommitidexception), [`InvalidContinuationTokenException`](shapes-1.md#invalidcontinuationtokenexception), [`InvalidMaxResultsException`](shapes-1.md#invalidmaxresultsexception), [`InvalidPathException`](shapes-1.md#invalidpathexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`PathDoesNotExistException`](shapes-2.md#pathdoesnotexistexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception)

### `GetFile`

- Returns the base-64 encoded contents of a specified file and its metadata.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.GetFile`
- CLI: `aws codecommit get-file`
- boto3: `get_file` (client `codecommit`)
- IAM actions: `codecommit:GetFile`

Request (`GetFileInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository that contains the file. |
| `commitSpecifier` | string | no |  | The fully quaified reference that identifies the commit that contains the file. For example, you can specify a full commit ID, a tag, a branch name, or a reference such as refs/heads/main. If none is provided, the head commit is used. |
| `filePath` | string | yes |  | The fully qualified path to the file, including the full name and extension of the file. For example, /examples/file.md is the fully qualified path to a file named file.md in a folder named examples. |

Response (`GetFileOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `commitId` | string |  | The full commit ID of the commit that contains the content returned by GetFile. |
| `blobId` | string |  | The blob ID of the object that represents the file content. |
| `filePath` | string |  | The fully qualified path to the specified file. Returns the name and extension of the file. |
| `fileMode` | [FileModeTypeEnum](shapes-1.md#filemodetypeenum) |  | The extrapolated file mode permissions of the blob. Valid values include strings such as EXECUTABLE and not numeric values.<br>Note:<br>The file mode permissions returned by this API are not the standard file mode permission values, such as 100644, but rather extrapolated values. See the supported return values. |
| `fileSize` | long | model default `0` | The size of the contents of the file, in bytes. |
| `fileContent` | blob | length 0..6291456 | The base-64 encoded binary data object that represents the content of the file. |

Errors: [`CommitDoesNotExistException`](shapes-1.md#commitdoesnotexistexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`FileDoesNotExistException`](shapes-1.md#filedoesnotexistexception), [`FileTooLargeException`](shapes-1.md#filetoolargeexception), [`InvalidCommitException`](shapes-1.md#invalidcommitexception), [`InvalidPathException`](shapes-1.md#invalidpathexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`PathRequiredException`](shapes-2.md#pathrequiredexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception)

### `GetFolder`

- Returns the contents of a specified folder in a repository.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.GetFolder`
- CLI: `aws codecommit get-folder`
- boto3: `get_folder` (client `codecommit`)
- IAM actions: `codecommit:GetFolder`

Request (`GetFolderInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository. |
| `commitSpecifier` | string | no |  | A fully qualified reference used to identify a commit that contains the version of the folder's content to return. A fully qualified reference can be a commit ID, branch name, tag, or reference such as HEAD. If no specifier is provided, the folder content is returned as it exists in the HEAD commit. |
| `folderPath` | string | yes |  | The fully qualified path to the folder whose contents are returned, including the folder name. For example, /examples is a fully-qualified path to a folder named examples that was created off of the root directory (/) of a repository. |

Response (`GetFolderOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `commitId` | string |  | The full commit ID used as a reference for the returned version of the folder content. |
| `folderPath` | string |  | The fully qualified path of the folder whose contents are returned. |
| `treeId` | string |  | The full SHA-1 pointer of the tree information for the commit that contains the folder. |
| `subFolders` | list<[Folder](shapes-1.md#folder)> |  | The list of folders that exist under the specified folder, if any. |
| `files` | list<[File](shapes-1.md#file)> |  | The list of files in the specified folder, if any. |
| `symbolicLinks` | list<[SymbolicLink](shapes-2.md#symboliclink)> |  | The list of symbolic links to other files and folders in the specified folder, if any. |
| `subModules` | list<[SubModule](shapes-2.md#submodule)> |  | The list of submodules in the specified folder, if any. |

Errors: [`CommitDoesNotExistException`](shapes-1.md#commitdoesnotexistexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`FolderDoesNotExistException`](shapes-1.md#folderdoesnotexistexception), [`InvalidCommitException`](shapes-1.md#invalidcommitexception), [`InvalidPathException`](shapes-1.md#invalidpathexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`PathRequiredException`](shapes-2.md#pathrequiredexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception)

### `GetMergeCommit`

- Returns information about a specified merge commit.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.GetMergeCommit`
- CLI: `aws codecommit get-merge-commit`
- boto3: `get_merge_commit` (client `codecommit`)
- IAM actions: `codecommit:GetMergeCommit`

Request (`GetMergeCommitInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository that contains the merge commit about which you want to get information. |
| `sourceCommitSpecifier` | string | yes |  | The branch, tag, HEAD, or other fully qualified reference used to identify a commit (for example, a branch name or a full commit ID). |
| `destinationCommitSpecifier` | string | yes |  | The branch, tag, HEAD, or other fully qualified reference used to identify a commit (for example, a branch name or a full commit ID). |
| `conflictDetailLevel` | [ConflictDetailLevelTypeEnum](shapes-1.md#conflictdetailleveltypeenum) | no |  | The level of conflict detail to use. If unspecified, the default FILE_LEVEL is used, which returns a not-mergeable result if the same file has differences in both branches. If LINE_LEVEL is specified, a conflict is considered not mergeable if the same file in both branches has differences on the same line. |
| `conflictResolutionStrategy` | [ConflictResolutionStrategyTypeEnum](shapes-1.md#conflictresolutionstrategytypeenum) | no |  | Specifies which branch to use when resolving conflicts, or whether to attempt automatically merging two versions of a file. The default is NONE, which requires any conflicts to be resolved manually before the merge operation is successful. |

Response (`GetMergeCommitOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `sourceCommitId` | string |  | The commit ID of the source commit specifier that was used in the merge evaluation. |
| `destinationCommitId` | string |  | The commit ID of the destination commit specifier that was used in the merge evaluation. |
| `baseCommitId` | string |  | The commit ID of the merge base. |
| `mergedCommitId` | string |  | The commit ID for the merge commit created when the source branch was merged into the destination branch. If the fast-forward merge strategy was used, there is no merge commit. |

Errors: [`CommitDoesNotExistException`](shapes-1.md#commitdoesnotexistexception), [`CommitRequiredException`](shapes-1.md#commitrequiredexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidCommitException`](shapes-1.md#invalidcommitexception), [`InvalidConflictDetailLevelException`](shapes-1.md#invalidconflictdetaillevelexception), [`InvalidConflictResolutionStrategyException`](shapes-1.md#invalidconflictresolutionstrategyexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception)

### `GetMergeConflicts`

- Returns information about merge conflicts between the before and after commit IDs for a pull request in a repository.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.GetMergeConflicts`
- CLI: `aws codecommit get-merge-conflicts`
- boto3: `get_merge_conflicts` (client `codecommit`)
- IAM actions: `codecommit:GetMergeConflicts`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxConflictFiles`

Request (`GetMergeConflictsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository where the pull request was created. |
| `destinationCommitSpecifier` | string | yes |  | The branch, tag, HEAD, or other fully qualified reference used to identify a commit (for example, a branch name or a full commit ID). |
| `sourceCommitSpecifier` | string | yes |  | The branch, tag, HEAD, or other fully qualified reference used to identify a commit (for example, a branch name or a full commit ID). |
| `mergeOption` | [MergeOptionTypeEnum](shapes-2.md#mergeoptiontypeenum) | yes |  | The merge option or strategy you want to use to merge the code. |
| `conflictDetailLevel` | [ConflictDetailLevelTypeEnum](shapes-1.md#conflictdetailleveltypeenum) | no |  | The level of conflict detail to use. If unspecified, the default FILE_LEVEL is used, which returns a not-mergeable result if the same file has differences in both branches. If LINE_LEVEL is specified, a conflict is considered not mergeable if the same file in both branches has differences on the same line. |
| `maxConflictFiles` | integer | no |  | The maximum number of files to include in the output. |
| `conflictResolutionStrategy` | [ConflictResolutionStrategyTypeEnum](shapes-1.md#conflictresolutionstrategytypeenum) | no |  | Specifies which branch to use when resolving conflicts, or whether to attempt automatically merging two versions of a file. The default is NONE, which requires any conflicts to be resolved manually before the merge operation is successful. |
| `nextToken` | string | no |  | An enumeration token that, when provided in a request, returns the next batch of the results. |

Response (`GetMergeConflictsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `mergeable` | boolean | model default `false` | A Boolean value that indicates whether the code is mergeable by the specified merge option. |
| `destinationCommitId` | string |  | The commit ID of the destination commit specifier that was used in the merge evaluation. |
| `sourceCommitId` | string |  | The commit ID of the source commit specifier that was used in the merge evaluation. |
| `baseCommitId` | string |  | The commit ID of the merge base. |
| `conflictMetadataList` | list<[ConflictMetadata](shapes-2.md#conflictmetadata)> |  | A list of metadata for any conflicting files. If the specified merge strategy is FAST_FORWARD_MERGE, this list is always empty. |
| `nextToken` | string |  | An enumeration token that can be used in a request to return the next batch of the results. |

Errors: [`CommitDoesNotExistException`](shapes-1.md#commitdoesnotexistexception), [`CommitRequiredException`](shapes-1.md#commitrequiredexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidCommitException`](shapes-1.md#invalidcommitexception), [`InvalidConflictDetailLevelException`](shapes-1.md#invalidconflictdetaillevelexception), [`InvalidConflictResolutionStrategyException`](shapes-1.md#invalidconflictresolutionstrategyexception), [`InvalidContinuationTokenException`](shapes-1.md#invalidcontinuationtokenexception), [`InvalidDestinationCommitSpecifierException`](shapes-1.md#invaliddestinationcommitspecifierexception), [`InvalidMaxConflictFilesException`](shapes-1.md#invalidmaxconflictfilesexception), [`InvalidMergeOptionException`](shapes-1.md#invalidmergeoptionexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`InvalidSourceCommitSpecifierException`](shapes-1.md#invalidsourcecommitspecifierexception), [`MaximumFileContentToLoadExceededException`](shapes-2.md#maximumfilecontenttoloadexceededexception), [`MaximumItemsToCompareExceededException`](shapes-2.md#maximumitemstocompareexceededexception), [`MergeOptionRequiredException`](shapes-2.md#mergeoptionrequiredexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception), [`TipsDivergenceExceededException`](shapes-2.md#tipsdivergenceexceededexception)

### `GetMergeOptions`

- Returns information about the merge options available for merging two specified branches. For details about why a merge option is not available, use GetMergeConflicts or DescribeMergeConflicts.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.GetMergeOptions`
- CLI: `aws codecommit get-merge-options`
- boto3: `get_merge_options` (client `codecommit`)
- IAM actions: `codecommit:GetMergeOptions`

Request (`GetMergeOptionsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository that contains the commits about which you want to get merge options. |
| `sourceCommitSpecifier` | string | yes |  | The branch, tag, HEAD, or other fully qualified reference used to identify a commit (for example, a branch name or a full commit ID). |
| `destinationCommitSpecifier` | string | yes |  | The branch, tag, HEAD, or other fully qualified reference used to identify a commit (for example, a branch name or a full commit ID). |
| `conflictDetailLevel` | [ConflictDetailLevelTypeEnum](shapes-1.md#conflictdetailleveltypeenum) | no |  | The level of conflict detail to use. If unspecified, the default FILE_LEVEL is used, which returns a not-mergeable result if the same file has differences in both branches. If LINE_LEVEL is specified, a conflict is considered not mergeable if the same file in both branches has differences on the same line. |
| `conflictResolutionStrategy` | [ConflictResolutionStrategyTypeEnum](shapes-1.md#conflictresolutionstrategytypeenum) | no |  | Specifies which branch to use when resolving conflicts, or whether to attempt automatically merging two versions of a file. The default is NONE, which requires any conflicts to be resolved manually before the merge operation is successful. |

Response (`GetMergeOptionsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `mergeOptions` | list<[MergeOptionTypeEnum](shapes-2.md#mergeoptiontypeenum)> |  | The merge option or strategy used to merge the code. |
| `sourceCommitId` | string |  | The commit ID of the source commit specifier that was used in the merge evaluation. |
| `destinationCommitId` | string |  | The commit ID of the destination commit specifier that was used in the merge evaluation. |
| `baseCommitId` | string |  | The commit ID of the merge base. |

Errors: [`CommitDoesNotExistException`](shapes-1.md#commitdoesnotexistexception), [`CommitRequiredException`](shapes-1.md#commitrequiredexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidCommitException`](shapes-1.md#invalidcommitexception), [`InvalidConflictDetailLevelException`](shapes-1.md#invalidconflictdetaillevelexception), [`InvalidConflictResolutionStrategyException`](shapes-1.md#invalidconflictresolutionstrategyexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`MaximumFileContentToLoadExceededException`](shapes-2.md#maximumfilecontenttoloadexceededexception), [`MaximumItemsToCompareExceededException`](shapes-2.md#maximumitemstocompareexceededexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception), [`TipsDivergenceExceededException`](shapes-2.md#tipsdivergenceexceededexception)

### `GetPullRequest`

- Gets information about a pull request in a specified repository.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.GetPullRequest`
- CLI: `aws codecommit get-pull-request`
- boto3: `get_pull_request` (client `codecommit`)
- IAM actions: `codecommit:GetPullRequest`

Request (`GetPullRequestInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pullRequestId` | string | yes |  | The system-generated ID of the pull request. To get this ID, use ListPullRequests. |

Response (`GetPullRequestOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `pullRequest` | [PullRequest](shapes-2.md#pullrequest) |  | Information about the specified pull request. |

Errors: [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidPullRequestIdException`](shapes-1.md#invalidpullrequestidexception), [`PullRequestDoesNotExistException`](shapes-2.md#pullrequestdoesnotexistexception), [`PullRequestIdRequiredException`](shapes-2.md#pullrequestidrequiredexception)

### `GetPullRequestApprovalStates`

- Gets information about the approval states for a specified pull request. Approval states only apply to pull requests that have one or more approval rules applied to them.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.GetPullRequestApprovalStates`
- CLI: `aws codecommit get-pull-request-approval-states`
- boto3: `get_pull_request_approval_states` (client `codecommit`)
- IAM actions: `codecommit:GetPullRequestApprovalStates`

Request (`GetPullRequestApprovalStatesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pullRequestId` | string | yes |  | The system-generated ID for the pull request. |
| `revisionId` | string | yes |  | The system-generated ID for the pull request revision. |

Response (`GetPullRequestApprovalStatesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `approvals` | list<[Approval](shapes-1.md#approval)> |  | Information about users who have approved the pull request. |

Errors: [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidPullRequestIdException`](shapes-1.md#invalidpullrequestidexception), [`InvalidRevisionIdException`](shapes-1.md#invalidrevisionidexception), [`PullRequestDoesNotExistException`](shapes-2.md#pullrequestdoesnotexistexception), [`PullRequestIdRequiredException`](shapes-2.md#pullrequestidrequiredexception), [`RevisionIdRequiredException`](shapes-2.md#revisionidrequiredexception)

### `GetPullRequestOverrideState`

- Returns information about whether approval rules have been set aside (overridden) for a pull request, and if so, the Amazon Resource Name (ARN) of the user or identity that overrode the rules and their requirements for the pull request.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.GetPullRequestOverrideState`
- CLI: `aws codecommit get-pull-request-override-state`
- boto3: `get_pull_request_override_state` (client `codecommit`)
- IAM actions: `codecommit:GetPullRequestOverrideState`

Request (`GetPullRequestOverrideStateInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pullRequestId` | string | yes |  | The ID of the pull request for which you want to get information about whether approval rules have been set aside (overridden). |
| `revisionId` | string | yes |  | The system-generated ID of the revision for the pull request. To retrieve the most recent revision ID, use GetPullRequest. |

Response (`GetPullRequestOverrideStateOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `overridden` | boolean | model default `false` | A Boolean value that indicates whether a pull request has had its rules set aside (TRUE) or whether all approval rules still apply (FALSE). |
| `overrider` | string |  | The Amazon Resource Name (ARN) of the user or identity that overrode the rules and their requirements for the pull request. |

Errors: [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidPullRequestIdException`](shapes-1.md#invalidpullrequestidexception), [`InvalidRevisionIdException`](shapes-1.md#invalidrevisionidexception), [`PullRequestDoesNotExistException`](shapes-2.md#pullrequestdoesnotexistexception), [`PullRequestIdRequiredException`](shapes-2.md#pullrequestidrequiredexception), [`RevisionIdRequiredException`](shapes-2.md#revisionidrequiredexception)

### `GetRepository`

- Returns information about a repository.<br>Note:<br>The description field for a repository accepts all HTML characters and all valid Unicode characters. Applications that do not HTML-encode the description and display it in a webpage can expose users to potentially malicious code. Make sure that you HTML-encode the description field in any application that uses this API to display the repository description on a webpage.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.GetRepository`
- CLI: `aws codecommit get-repository`
- boto3: `get_repository` (client `codecommit`)
- IAM actions: `codecommit:GetRepository`

Request (`GetRepositoryInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository to get information about. |

Response (`GetRepositoryOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `repositoryMetadata` | [RepositoryMetadata](shapes-2.md#repositorymetadata) |  | Information about the repository. |

Errors: [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception)

### `GetRepositoryTriggers`

- Gets information about triggers configured for a repository.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.GetRepositoryTriggers`
- CLI: `aws codecommit get-repository-triggers`
- boto3: `get_repository_triggers` (client `codecommit`)
- IAM actions: `codecommit:GetRepositoryTriggers`

Request (`GetRepositoryTriggersInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository for which the trigger is configured. |

Response (`GetRepositoryTriggersOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `configurationId` | string |  | The system-generated unique ID for the trigger. |
| `triggers` | list<[RepositoryTrigger](shapes-2.md#repositorytrigger)> |  | The JSON block of configuration information for each trigger. |

Errors: [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception)

### `ListApprovalRuleTemplates`

- Lists all approval rule templates in the specified Amazon Web Services Region in your Amazon Web Services account. If an Amazon Web Services Region is not specified, the Amazon Web Services Region where you are signed in is used.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.ListApprovalRuleTemplates`
- CLI: `aws codecommit list-approval-rule-templates`
- boto3: `list_approval_rule_templates` (client `codecommit`)
- IAM actions: `codecommit:ListApprovalRuleTemplates`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListApprovalRuleTemplatesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no |  | An enumeration token that, when provided in a request, returns the next batch of the results. |
| `maxResults` | integer | no |  | A non-zero, non-negative integer used to limit the number of returned results. |

Response (`ListApprovalRuleTemplatesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `approvalRuleTemplateNames` | list<string> |  | The names of all the approval rule templates found in the Amazon Web Services Region for your Amazon Web Services account. |
| `nextToken` | string |  | An enumeration token that allows the operation to batch the next results of the operation. |

Errors: [`InvalidContinuationTokenException`](shapes-1.md#invalidcontinuationtokenexception), [`InvalidMaxResultsException`](shapes-1.md#invalidmaxresultsexception)

### `ListAssociatedApprovalRuleTemplatesForRepository`

- Lists all approval rule templates that are associated with a specified repository.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.ListAssociatedApprovalRuleTemplatesForRepository`
- CLI: `aws codecommit list-associated-approval-rule-templates-for-repository`
- boto3: `list_associated_approval_rule_templates_for_repository` (client `codecommit`)
- IAM actions: `codecommit:ListAssociatedApprovalRuleTemplatesForRepository`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListAssociatedApprovalRuleTemplatesForRepositoryInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository for which you want to list all associated approval rule templates. |
| `nextToken` | string | no |  | An enumeration token that, when provided in a request, returns the next batch of the results. |
| `maxResults` | integer | no |  | A non-zero, non-negative integer used to limit the number of returned results. |

Response (`ListAssociatedApprovalRuleTemplatesForRepositoryOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `approvalRuleTemplateNames` | list<string> |  | The names of all approval rule templates associated with the repository. |
| `nextToken` | string |  | An enumeration token that allows the operation to batch the next results of the operation. |

Errors: [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidContinuationTokenException`](shapes-1.md#invalidcontinuationtokenexception), [`InvalidMaxResultsException`](shapes-1.md#invalidmaxresultsexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception)

### `ListBranches`

- Gets information about one or more branches in a repository.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.ListBranches`
- CLI: `aws codecommit list-branches`
- boto3: `list_branches` (client `codecommit`)
- IAM actions: `codecommit:ListBranches`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `branches`

Request (`ListBranchesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository that contains the branches. |
| `nextToken` | string | no |  | An enumeration token that allows the operation to batch the results. |

Response (`ListBranchesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `branches` | list<string> |  | The list of branch names. |
| `nextToken` | string |  | An enumeration token that returns the batch of the results. |

Errors: [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidContinuationTokenException`](shapes-1.md#invalidcontinuationtokenexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception)

### `ListFileCommitHistory`

- Retrieves a list of commits and changes to a specified file.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.ListFileCommitHistory`
- CLI: `aws codecommit list-file-commit-history`
- boto3: `list_file_commit_history` (client `codecommit`)
- IAM actions: `codecommit:ListFileCommitHistory`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListFileCommitHistoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository that contains the file. |
| `commitSpecifier` | string | no |  | The fully quaified reference that identifies the commit that contains the file. For example, you can specify a full commit ID, a tag, a branch name, or a reference such as `refs/heads/main`. If none is provided, the head commit is used. |
| `filePath` | string | yes |  | The full path of the file whose history you want to retrieve, including the name of the file. |
| `maxResults` | integer | no |  | A non-zero, non-negative integer used to limit the number of returned results. |
| `nextToken` | string | no |  | An enumeration token that allows the operation to batch the results. |

Response (`ListFileCommitHistoryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `revisionDag` | list<[FileVersion](shapes-2.md#fileversion)> |  | An array of FileVersion objects that form a directed acyclic graph (DAG) of the changes to the file made by the commits that changed the file. |
| `nextToken` | string |  | An enumeration token that can be used to return the next batch of results. |

Errors: [`CommitDoesNotExistException`](shapes-1.md#commitdoesnotexistexception), [`CommitRequiredException`](shapes-1.md#commitrequiredexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidCommitException`](shapes-1.md#invalidcommitexception), [`InvalidContinuationTokenException`](shapes-1.md#invalidcontinuationtokenexception), [`InvalidMaxResultsException`](shapes-1.md#invalidmaxresultsexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception), [`TipsDivergenceExceededException`](shapes-2.md#tipsdivergenceexceededexception)

### `ListPullRequests`

- Returns a list of pull requests for a specified repository. The return list can be refined by pull request status or pull request author ARN.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.ListPullRequests`
- CLI: `aws codecommit list-pull-requests`
- boto3: `list_pull_requests` (client `codecommit`)
- IAM actions: `codecommit:ListPullRequests`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListPullRequestsInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository for which you want to list pull requests. |
| `authorArn` | string | no |  | Optional. The Amazon Resource Name (ARN) of the user who created the pull request. If used, this filters the results to pull requests created by that user. |
| `pullRequestStatus` | [PullRequestStatusEnum](shapes-2.md#pullrequeststatusenum) | no |  | Optional. The status of the pull request. If used, this refines the results to the pull requests that match the specified status. |
| `nextToken` | string | no |  | An enumeration token that, when provided in a request, returns the next batch of the results. |
| `maxResults` | integer | no |  | A non-zero, non-negative integer used to limit the number of returned results. |

Response (`ListPullRequestsOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `pullRequestIds` | list<string> |  | The system-generated IDs of the pull requests. |
| `nextToken` | string |  | An enumeration token that allows the operation to batch the next results of the operation. |

Errors: [`AuthorDoesNotExistException`](shapes-1.md#authordoesnotexistexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidAuthorArnException`](shapes-1.md#invalidauthorarnexception), [`InvalidContinuationTokenException`](shapes-1.md#invalidcontinuationtokenexception), [`InvalidMaxResultsException`](shapes-1.md#invalidmaxresultsexception), [`InvalidPullRequestStatusException`](shapes-1.md#invalidpullrequeststatusexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception)

### `ListRepositories`

- Gets information about one or more repositories.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.ListRepositories`
- CLI: `aws codecommit list-repositories`
- boto3: `list_repositories` (client `codecommit`)
- IAM actions: `codecommit:ListRepositories`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `repositories`

Request (`ListRepositoriesInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no |  | An enumeration token that allows the operation to batch the results of the operation. Batch sizes are 1,000 for list repository operations. When the client sends the token back to CodeCommit, another page of 1,000 records is retrieved. |
| `sortBy` | [SortByEnum](shapes-2.md#sortbyenum) | no |  | The criteria used to sort the results of a list repositories operation. |
| `order` | [OrderEnum](shapes-2.md#orderenum) | no |  | The order in which to sort the results of a list repositories operation. |

Response (`ListRepositoriesOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `repositories` | list<[RepositoryNameIdPair](shapes-2.md#repositorynameidpair)> |  | Lists the repositories called by the list repositories operation. |
| `nextToken` | string |  | An enumeration token that allows the operation to batch the results of the operation. Batch sizes are 1,000 for list repository operations. When the client sends the token back to CodeCommit, another page of 1,000 records is retrieved. |

Errors: [`InvalidContinuationTokenException`](shapes-1.md#invalidcontinuationtokenexception), [`InvalidOrderException`](shapes-1.md#invalidorderexception), [`InvalidSortByException`](shapes-1.md#invalidsortbyexception)

### `ListRepositoriesForApprovalRuleTemplate`

- Lists all repositories associated with the specified approval rule template.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.ListRepositoriesForApprovalRuleTemplate`
- CLI: `aws codecommit list-repositories-for-approval-rule-template`
- boto3: `list_repositories_for_approval_rule_template` (client `codecommit`)
- IAM actions: `codecommit:ListRepositoriesForApprovalRuleTemplate`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListRepositoriesForApprovalRuleTemplateInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `approvalRuleTemplateName` | string | yes | length 1..100 | The name of the approval rule template for which you want to list repositories that are associated with that template. |
| `nextToken` | string | no |  | An enumeration token that, when provided in a request, returns the next batch of the results. |
| `maxResults` | integer | no |  | A non-zero, non-negative integer used to limit the number of returned results. |

Response (`ListRepositoriesForApprovalRuleTemplateOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `repositoryNames` | list<string> |  | A list of repository names that are associated with the specified approval rule template. |
| `nextToken` | string |  | An enumeration token that allows the operation to batch the next results of the operation. |

Errors: [`ApprovalRuleTemplateDoesNotExistException`](shapes-1.md#approvalruletemplatedoesnotexistexception), [`ApprovalRuleTemplateNameRequiredException`](shapes-1.md#approvalruletemplatenamerequiredexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidApprovalRuleTemplateNameException`](shapes-1.md#invalidapprovalruletemplatenameexception), [`InvalidContinuationTokenException`](shapes-1.md#invalidcontinuationtokenexception), [`InvalidMaxResultsException`](shapes-1.md#invalidmaxresultsexception)

### `ListTagsForResource`

- Gets information about Amazon Web Servicestags for a specified Amazon Resource Name (ARN) in CodeCommit. For a list of valid resources in CodeCommit, see [CodeCommit Resources and Operations](https://docs.aws.amazon.com/codecommit/latest/userguide/auth-and-access-control-iam-access-control-identity-based.html#arn-formats) in the CodeCommit User Guide.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.ListTagsForResource`
- CLI: `aws codecommit list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `codecommit`)
- IAM actions: `codecommit:ListTagsForResource`

Request (`ListTagsForResourceInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes |  | The Amazon Resource Name (ARN) of the resource for which you want to get information about tags, if any. |
| `nextToken` | string | no |  | An enumeration token that, when provided in a request, returns the next batch of the results. |

Response (`ListTagsForResourceOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `tags` | map<string, string> |  | A list of tag key and value pairs associated with the specified resource. |
| `nextToken` | string |  | An enumeration token that allows the operation to batch the next results of the operation. |

Errors: [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`InvalidResourceArnException`](shapes-1.md#invalidresourcearnexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`ResourceArnRequiredException`](shapes-2.md#resourcearnrequiredexception)

### `MergeBranchesByFastForward`

- Merges two branches using the fast-forward merge strategy.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.MergeBranchesByFastForward`
- CLI: `aws codecommit merge-branches-by-fast-forward`
- boto3: `merge_branches_by_fast_forward` (client `codecommit`)
- IAM actions: `codecommit:MergeBranchesByFastForward`

Request (`MergeBranchesByFastForwardInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository where you want to merge two branches. |
| `sourceCommitSpecifier` | string | yes |  | The branch, tag, HEAD, or other fully qualified reference used to identify a commit (for example, a branch name or a full commit ID). |
| `destinationCommitSpecifier` | string | yes |  | The branch, tag, HEAD, or other fully qualified reference used to identify a commit (for example, a branch name or a full commit ID). |
| `targetBranch` | string | no | length 1..256 | The branch where the merge is applied. |

Response (`MergeBranchesByFastForwardOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `commitId` | string |  | The commit ID of the merge in the destination or target branch. |
| `treeId` | string |  | The tree ID of the merge in the destination or target branch. |

Errors: [`BranchDoesNotExistException`](shapes-1.md#branchdoesnotexistexception), [`BranchNameIsTagNameException`](shapes-1.md#branchnameistagnameexception), [`BranchNameRequiredException`](shapes-1.md#branchnamerequiredexception), [`CommitDoesNotExistException`](shapes-1.md#commitdoesnotexistexception), [`CommitRequiredException`](shapes-1.md#commitrequiredexception), [`ConcurrentReferenceUpdateException`](shapes-1.md#concurrentreferenceupdateexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidBranchNameException`](shapes-1.md#invalidbranchnameexception), [`InvalidCommitException`](shapes-1.md#invalidcommitexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`InvalidTargetBranchException`](shapes-1.md#invalidtargetbranchexception), [`ManualMergeRequiredException`](shapes-1.md#manualmergerequiredexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception), [`TipsDivergenceExceededException`](shapes-2.md#tipsdivergenceexceededexception)

### `MergeBranchesBySquash`

- Merges two branches using the squash merge strategy.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.MergeBranchesBySquash`
- CLI: `aws codecommit merge-branches-by-squash`
- boto3: `merge_branches_by_squash` (client `codecommit`)
- IAM actions: `codecommit:MergeBranchesBySquash`

Request (`MergeBranchesBySquashInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository where you want to merge two branches. |
| `sourceCommitSpecifier` | string | yes |  | The branch, tag, HEAD, or other fully qualified reference used to identify a commit (for example, a branch name or a full commit ID). |
| `destinationCommitSpecifier` | string | yes |  | The branch, tag, HEAD, or other fully qualified reference used to identify a commit (for example, a branch name or a full commit ID). |
| `targetBranch` | string | no | length 1..256 | The branch where the merge is applied. |
| `conflictDetailLevel` | [ConflictDetailLevelTypeEnum](shapes-1.md#conflictdetailleveltypeenum) | no |  | The level of conflict detail to use. If unspecified, the default FILE_LEVEL is used, which returns a not-mergeable result if the same file has differences in both branches. If LINE_LEVEL is specified, a conflict is considered not mergeable if the same file in both branches has differences on the same line. |
| `conflictResolutionStrategy` | [ConflictResolutionStrategyTypeEnum](shapes-1.md#conflictresolutionstrategytypeenum) | no |  | Specifies which branch to use when resolving conflicts, or whether to attempt automatically merging two versions of a file. The default is NONE, which requires any conflicts to be resolved manually before the merge operation is successful. |
| `authorName` | string | no |  | The name of the author who created the commit. This information is used as both the author and committer for the commit. |
| `email` | string | no |  | The email address of the person merging the branches. This information is used in the commit information for the merge. |
| `commitMessage` | string | no |  | The commit message for the merge. |
| `keepEmptyFolders` | boolean | no | model default `false` | If the commit contains deletions, whether to keep a folder or folder structure if the changes leave the folders empty. If this is specified as true, a .gitkeep file is created for empty folders. The default is false. |
| `conflictResolution` | [ConflictResolution](shapes-2.md#conflictresolution) | no |  | If AUTOMERGE is the conflict resolution strategy, a list of inputs to use when resolving conflicts during a merge. |

Response (`MergeBranchesBySquashOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `commitId` | string |  | The commit ID of the merge in the destination or target branch. |
| `treeId` | string |  | The tree ID of the merge in the destination or target branch. |

Errors: [`BranchDoesNotExistException`](shapes-1.md#branchdoesnotexistexception), [`BranchNameIsTagNameException`](shapes-1.md#branchnameistagnameexception), [`BranchNameRequiredException`](shapes-1.md#branchnamerequiredexception), [`CommitDoesNotExistException`](shapes-1.md#commitdoesnotexistexception), [`CommitMessageLengthExceededException`](shapes-1.md#commitmessagelengthexceededexception), [`CommitRequiredException`](shapes-1.md#commitrequiredexception), [`ConcurrentReferenceUpdateException`](shapes-1.md#concurrentreferenceupdateexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`FileContentSizeLimitExceededException`](shapes-1.md#filecontentsizelimitexceededexception), [`FileModeRequiredException`](shapes-1.md#filemoderequiredexception), [`FolderContentSizeLimitExceededException`](shapes-1.md#foldercontentsizelimitexceededexception), [`InvalidBranchNameException`](shapes-1.md#invalidbranchnameexception), [`InvalidCommitException`](shapes-1.md#invalidcommitexception), [`InvalidConflictDetailLevelException`](shapes-1.md#invalidconflictdetaillevelexception), [`InvalidConflictResolutionException`](shapes-1.md#invalidconflictresolutionexception), [`InvalidConflictResolutionStrategyException`](shapes-1.md#invalidconflictresolutionstrategyexception), [`InvalidEmailException`](shapes-1.md#invalidemailexception), [`InvalidFileModeException`](shapes-1.md#invalidfilemodeexception), [`InvalidPathException`](shapes-1.md#invalidpathexception), [`InvalidReplacementContentException`](shapes-1.md#invalidreplacementcontentexception), [`InvalidReplacementTypeException`](shapes-1.md#invalidreplacementtypeexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`InvalidTargetBranchException`](shapes-1.md#invalidtargetbranchexception), [`ManualMergeRequiredException`](shapes-1.md#manualmergerequiredexception), [`MaximumConflictResolutionEntriesExceededException`](shapes-2.md#maximumconflictresolutionentriesexceededexception), [`MaximumFileContentToLoadExceededException`](shapes-2.md#maximumfilecontenttoloadexceededexception), [`MaximumItemsToCompareExceededException`](shapes-2.md#maximumitemstocompareexceededexception), [`MultipleConflictResolutionEntriesException`](shapes-2.md#multipleconflictresolutionentriesexception), [`NameLengthExceededException`](shapes-2.md#namelengthexceededexception), [`PathRequiredException`](shapes-2.md#pathrequiredexception), [`ReplacementContentRequiredException`](shapes-2.md#replacementcontentrequiredexception), [`ReplacementTypeRequiredException`](shapes-2.md#replacementtyperequiredexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception), [`TipsDivergenceExceededException`](shapes-2.md#tipsdivergenceexceededexception)

### `MergeBranchesByThreeWay`

- Merges two specified branches using the three-way merge strategy.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.MergeBranchesByThreeWay`
- CLI: `aws codecommit merge-branches-by-three-way`
- boto3: `merge_branches_by_three_way` (client `codecommit`)
- IAM actions: `codecommit:MergeBranchesByThreeWay`

Request (`MergeBranchesByThreeWayInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository where you want to merge two branches. |
| `sourceCommitSpecifier` | string | yes |  | The branch, tag, HEAD, or other fully qualified reference used to identify a commit (for example, a branch name or a full commit ID). |
| `destinationCommitSpecifier` | string | yes |  | The branch, tag, HEAD, or other fully qualified reference used to identify a commit (for example, a branch name or a full commit ID). |
| `targetBranch` | string | no | length 1..256 | The branch where the merge is applied. |
| `conflictDetailLevel` | [ConflictDetailLevelTypeEnum](shapes-1.md#conflictdetailleveltypeenum) | no |  | The level of conflict detail to use. If unspecified, the default FILE_LEVEL is used, which returns a not-mergeable result if the same file has differences in both branches. If LINE_LEVEL is specified, a conflict is considered not mergeable if the same file in both branches has differences on the same line. |
| `conflictResolutionStrategy` | [ConflictResolutionStrategyTypeEnum](shapes-1.md#conflictresolutionstrategytypeenum) | no |  | Specifies which branch to use when resolving conflicts, or whether to attempt automatically merging two versions of a file. The default is NONE, which requires any conflicts to be resolved manually before the merge operation is successful. |
| `authorName` | string | no |  | The name of the author who created the commit. This information is used as both the author and committer for the commit. |
| `email` | string | no |  | The email address of the person merging the branches. This information is used in the commit information for the merge. |
| `commitMessage` | string | no |  | The commit message to include in the commit information for the merge. |
| `keepEmptyFolders` | boolean | no | model default `false` | If the commit contains deletions, whether to keep a folder or folder structure if the changes leave the folders empty. If true, a .gitkeep file is created for empty folders. The default is false. |
| `conflictResolution` | [ConflictResolution](shapes-2.md#conflictresolution) | no |  | If AUTOMERGE is the conflict resolution strategy, a list of inputs to use when resolving conflicts during a merge. |

Response (`MergeBranchesByThreeWayOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `commitId` | string |  | The commit ID of the merge in the destination or target branch. |
| `treeId` | string |  | The tree ID of the merge in the destination or target branch. |

Errors: [`BranchDoesNotExistException`](shapes-1.md#branchdoesnotexistexception), [`BranchNameIsTagNameException`](shapes-1.md#branchnameistagnameexception), [`BranchNameRequiredException`](shapes-1.md#branchnamerequiredexception), [`CommitDoesNotExistException`](shapes-1.md#commitdoesnotexistexception), [`CommitMessageLengthExceededException`](shapes-1.md#commitmessagelengthexceededexception), [`CommitRequiredException`](shapes-1.md#commitrequiredexception), [`ConcurrentReferenceUpdateException`](shapes-1.md#concurrentreferenceupdateexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`FileContentSizeLimitExceededException`](shapes-1.md#filecontentsizelimitexceededexception), [`FileModeRequiredException`](shapes-1.md#filemoderequiredexception), [`FolderContentSizeLimitExceededException`](shapes-1.md#foldercontentsizelimitexceededexception), [`InvalidBranchNameException`](shapes-1.md#invalidbranchnameexception), [`InvalidCommitException`](shapes-1.md#invalidcommitexception), [`InvalidConflictDetailLevelException`](shapes-1.md#invalidconflictdetaillevelexception), [`InvalidConflictResolutionException`](shapes-1.md#invalidconflictresolutionexception), [`InvalidConflictResolutionStrategyException`](shapes-1.md#invalidconflictresolutionstrategyexception), [`InvalidEmailException`](shapes-1.md#invalidemailexception), [`InvalidFileModeException`](shapes-1.md#invalidfilemodeexception), [`InvalidPathException`](shapes-1.md#invalidpathexception), [`InvalidReplacementContentException`](shapes-1.md#invalidreplacementcontentexception), [`InvalidReplacementTypeException`](shapes-1.md#invalidreplacementtypeexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`InvalidTargetBranchException`](shapes-1.md#invalidtargetbranchexception), [`ManualMergeRequiredException`](shapes-1.md#manualmergerequiredexception), [`MaximumConflictResolutionEntriesExceededException`](shapes-2.md#maximumconflictresolutionentriesexceededexception), [`MaximumFileContentToLoadExceededException`](shapes-2.md#maximumfilecontenttoloadexceededexception), [`MaximumItemsToCompareExceededException`](shapes-2.md#maximumitemstocompareexceededexception), [`MultipleConflictResolutionEntriesException`](shapes-2.md#multipleconflictresolutionentriesexception), [`NameLengthExceededException`](shapes-2.md#namelengthexceededexception), [`PathRequiredException`](shapes-2.md#pathrequiredexception), [`ReplacementContentRequiredException`](shapes-2.md#replacementcontentrequiredexception), [`ReplacementTypeRequiredException`](shapes-2.md#replacementtyperequiredexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception), [`TipsDivergenceExceededException`](shapes-2.md#tipsdivergenceexceededexception)

### `MergePullRequestByFastForward`

- Attempts to merge the source commit of a pull request into the specified destination branch for that pull request at the specified commit using the fast-forward merge strategy. If the merge is successful, it closes the pull request.
- HTTP: `POST /` with `X-Amz-Target: CodeCommit_20150413.MergePullRequestByFastForward`
- CLI: `aws codecommit merge-pull-request-by-fast-forward`
- boto3: `merge_pull_request_by_fast_forward` (client `codecommit`)
- IAM actions: `codecommit:MergePullRequestByFastForward`

Request (`MergePullRequestByFastForwardInput`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pullRequestId` | string | yes |  | The system-generated ID of the pull request. To get this ID, use ListPullRequests. |
| `repositoryName` | string | yes | length 1..100; pattern `^[\w\.-]+$` | The name of the repository where the pull request was created. |
| `sourceCommitId` | string | no |  | The full commit ID of the original or updated commit in the pull request source branch. Pass this value if you want an exception thrown if the current commit ID of the tip of the source branch does not match this commit ID. |

Response (`MergePullRequestByFastForwardOutput`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `pullRequest` | [PullRequest](shapes-2.md#pullrequest) |  | Information about the specified pull request, including the merge. |

Errors: [`ConcurrentReferenceUpdateException`](shapes-1.md#concurrentreferenceupdateexception), [`EncryptionIntegrityChecksFailedException`](shapes-1.md#encryptionintegritychecksfailedexception), [`EncryptionKeyAccessDeniedException`](shapes-1.md#encryptionkeyaccessdeniedexception), [`EncryptionKeyDisabledException`](shapes-1.md#encryptionkeydisabledexception), [`EncryptionKeyNotFoundException`](shapes-1.md#encryptionkeynotfoundexception), [`EncryptionKeyUnavailableException`](shapes-1.md#encryptionkeyunavailableexception), [`InvalidCommitIdException`](shapes-1.md#invalidcommitidexception), [`InvalidPullRequestIdException`](shapes-1.md#invalidpullrequestidexception), [`InvalidRepositoryNameException`](shapes-1.md#invalidrepositorynameexception), [`ManualMergeRequiredException`](shapes-1.md#manualmergerequiredexception), [`PullRequestAlreadyClosedException`](shapes-2.md#pullrequestalreadyclosedexception), [`PullRequestApprovalRulesNotSatisfiedException`](shapes-2.md#pullrequestapprovalrulesnotsatisfiedexception), [`PullRequestDoesNotExistException`](shapes-2.md#pullrequestdoesnotexistexception), [`PullRequestIdRequiredException`](shapes-2.md#pullrequestidrequiredexception), [`ReferenceDoesNotExistException`](shapes-2.md#referencedoesnotexistexception), [`RepositoryDoesNotExistException`](shapes-2.md#repositorydoesnotexistexception), [`RepositoryNameRequiredException`](shapes-2.md#repositorynamerequiredexception), [`RepositoryNotAssociatedWithPullRequestException`](shapes-2.md#repositorynotassociatedwithpullrequestexception), [`TipOfSourceReferenceIsDifferentException`](shapes-2.md#tipofsourcereferenceisdifferentexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/codecommit/service/2015-04-13/codecommit-2015-04-13.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codecommit.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/codecommit/2015-04-13/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/codecommit/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
