# AWS CodeCommit API (codecommit)

| Name | Description | Path |
|---|---|---|
| `AssociateApprovalRuleTemplateWithRepository` | Creates an association between an approval rule template and a specified repository. | [operations-1.md](operations-1.md#associateapprovalruletemplatewithrepository) |
| `BatchAssociateApprovalRuleTemplateWithRepositories` | Creates an association between an approval rule template and one or more specified repositories. | [operations-1.md](operations-1.md#batchassociateapprovalruletemplatewithrepositories) |
| `BatchDescribeMergeConflicts` | Returns information about one or more merge conflicts in the attempted merge of two commit specifiers using the squash ... | [operations-1.md](operations-1.md#batchdescribemergeconflicts) |
| `BatchDisassociateApprovalRuleTemplateFromRepositories` | Removes the association between an approval rule template and one or more specified repositories. | [operations-1.md](operations-1.md#batchdisassociateapprovalruletemplatefromrepositories) |
| `BatchGetCommits` | Returns information about the contents of one or more commits in a repository. | [operations-1.md](operations-1.md#batchgetcommits) |
| `BatchGetRepositories` | Returns information about one or more repositories. | [operations-1.md](operations-1.md#batchgetrepositories) |
| `CreateApprovalRuleTemplate` | Creates a template for approval rules that can then be associated with one or more repositories in your Amazon Web ... | [operations-1.md](operations-1.md#createapprovalruletemplate) |
| `CreateBranch` | Creates a branch in a repository and points the branch to a commit. | [operations-1.md](operations-1.md#createbranch) |
| `CreateCommit` | Creates a commit for a repository on the tip of a specified branch. | [operations-1.md](operations-1.md#createcommit) |
| `CreatePullRequest` | Creates a pull request in the specified repository. | [operations-1.md](operations-1.md#createpullrequest) |
| `CreatePullRequestApprovalRule` | Creates an approval rule for a pull request. | [operations-1.md](operations-1.md#createpullrequestapprovalrule) |
| `CreateRepository` | Creates a new, empty repository. | [operations-1.md](operations-1.md#createrepository) |
| `CreateUnreferencedMergeCommit` | Creates an unreferenced commit that represents the result of merging two branches using a specified merge strategy. | [operations-1.md](operations-1.md#createunreferencedmergecommit) |
| `DeleteApprovalRuleTemplate` | Deletes a specified approval rule template. | [operations-1.md](operations-1.md#deleteapprovalruletemplate) |
| `DeleteBranch` | Deletes a branch from a repository, unless that branch is the default branch for the repository. | [operations-1.md](operations-1.md#deletebranch) |
| `DeleteCommentContent` | Deletes the content of a comment made on a change, file, or commit in a repository. | [operations-1.md](operations-1.md#deletecommentcontent) |
| `DeleteFile` | Deletes a specified file from a specified branch. | [operations-1.md](operations-1.md#deletefile) |
| `DeletePullRequestApprovalRule` | Deletes an approval rule from a specified pull request. | [operations-1.md](operations-1.md#deletepullrequestapprovalrule) |
| `DeleteRepository` | Deletes a repository. | [operations-1.md](operations-1.md#deleterepository) |
| `DescribeMergeConflicts` | Returns information about one or more merge conflicts in the attempted merge of two commit specifiers using the squash ... | [operations-1.md](operations-1.md#describemergeconflicts) |
| `DescribePullRequestEvents` | Returns information about one or more pull request events. | [operations-1.md](operations-1.md#describepullrequestevents) |
| `DisassociateApprovalRuleTemplateFromRepository` | Removes the association between a template and a repository so that approval rules based on the template are not ... | [operations-1.md](operations-1.md#disassociateapprovalruletemplatefromrepository) |
| `EvaluatePullRequestApprovalRules` | Evaluates whether a pull request has met all the conditions specified in its associated approval rules. | [operations-1.md](operations-1.md#evaluatepullrequestapprovalrules) |
| `GetApprovalRuleTemplate` | Returns information about a specified approval rule template. | [operations-1.md](operations-1.md#getapprovalruletemplate) |
| `GetBlob` | Returns the base-64 encoded content of an individual blob in a repository. | [operations-1.md](operations-1.md#getblob) |
| `GetBlobDifferences` | Returns a structured, line-level diff between two blob versions in a repository. | [operations-1.md](operations-1.md#getblobdifferences) |
| `GetBranch` | Returns information about a repository branch, including its name and the last commit ID. | [operations-1.md](operations-1.md#getbranch) |
| `GetComment` | Returns the content of a comment made on a change, file, or commit in a repository. | [operations-1.md](operations-1.md#getcomment) |
| `GetCommentReactions` | Returns information about reactions to a specified comment ID. | [operations-1.md](operations-1.md#getcommentreactions) |
| `GetCommentsForComparedCommit` | Returns information about comments made on the comparison between two commits. | [operations-1.md](operations-1.md#getcommentsforcomparedcommit) |
| `GetCommentsForPullRequest` | Returns comments made on a pull request. | [operations-1.md](operations-1.md#getcommentsforpullrequest) |
| `GetCommit` | Returns information about a commit, including commit message and committer information. | [operations-1.md](operations-1.md#getcommit) |
| `GetDifferences` | Returns information about the differences in a valid commit specifier (such as a branch, tag, HEAD, commit ID, or other ... | [operations-1.md](operations-1.md#getdifferences) |
| `GetFile` | Returns the base-64 encoded contents of a specified file and its metadata. | [operations-1.md](operations-1.md#getfile) |
| `GetFolder` | Returns the contents of a specified folder in a repository. | [operations-1.md](operations-1.md#getfolder) |
| `GetMergeCommit` | Returns information about a specified merge commit. | [operations-1.md](operations-1.md#getmergecommit) |
| `GetMergeConflicts` | Returns information about merge conflicts between the before and after commit IDs for a pull request in a repository. | [operations-1.md](operations-1.md#getmergeconflicts) |
| `GetMergeOptions` | Returns information about the merge options available for merging two specified branches. | [operations-1.md](operations-1.md#getmergeoptions) |
| `GetPullRequest` | Gets information about a pull request in a specified repository. | [operations-1.md](operations-1.md#getpullrequest) |
| `GetPullRequestApprovalStates` | Gets information about the approval states for a specified pull request. | [operations-1.md](operations-1.md#getpullrequestapprovalstates) |
| `GetPullRequestOverrideState` | Returns information about whether approval rules have been set aside (overridden) for a pull request, and if so, the ... | [operations-1.md](operations-1.md#getpullrequestoverridestate) |
| `GetRepository` | Returns information about a repository. | [operations-1.md](operations-1.md#getrepository) |
| `GetRepositoryTriggers` | Gets information about triggers configured for a repository. | [operations-1.md](operations-1.md#getrepositorytriggers) |
| `ListApprovalRuleTemplates` | Lists all approval rule templates in the specified Amazon Web Services Region in your Amazon Web Services account. | [operations-1.md](operations-1.md#listapprovalruletemplates) |
| `ListAssociatedApprovalRuleTemplatesForRepository` | Lists all approval rule templates that are associated with a specified repository. | [operations-1.md](operations-1.md#listassociatedapprovalruletemplatesforrepository) |
| `ListBranches` | Gets information about one or more branches in a repository. | [operations-1.md](operations-1.md#listbranches) |
| `ListFileCommitHistory` | Retrieves a list of commits and changes to a specified file. | [operations-1.md](operations-1.md#listfilecommithistory) |
| `ListPullRequests` | Returns a list of pull requests for a specified repository. | [operations-1.md](operations-1.md#listpullrequests) |
| `ListRepositories` | Gets information about one or more repositories. | [operations-1.md](operations-1.md#listrepositories) |
| `ListRepositoriesForApprovalRuleTemplate` | Lists all repositories associated with the specified approval rule template. | [operations-1.md](operations-1.md#listrepositoriesforapprovalruletemplate) |
| `ListTagsForResource` | Gets information about Amazon Web Servicestags for a specified Amazon Resource Name (ARN) in CodeCommit. | [operations-1.md](operations-1.md#listtagsforresource) |
| `MergeBranchesByFastForward` | Merges two branches using the fast-forward merge strategy. | [operations-1.md](operations-1.md#mergebranchesbyfastforward) |
| `MergeBranchesBySquash` | Merges two branches using the squash merge strategy. | [operations-1.md](operations-1.md#mergebranchesbysquash) |
| `MergeBranchesByThreeWay` | Merges two specified branches using the three-way merge strategy. | [operations-1.md](operations-1.md#mergebranchesbythreeway) |
| `MergePullRequestByFastForward` | Attempts to merge the source commit of a pull request into the specified destination branch for that pull request at ... | [operations-1.md](operations-1.md#mergepullrequestbyfastforward) |
| `MergePullRequestBySquash` | Attempts to merge the source commit of a pull request into the specified destination branch for that pull request at ... | [operations-2.md](operations-2.md#mergepullrequestbysquash) |
| `MergePullRequestByThreeWay` | Attempts to merge the source commit of a pull request into the specified destination branch for that pull request at ... | [operations-2.md](operations-2.md#mergepullrequestbythreeway) |
| `OverridePullRequestApprovalRules` | Sets aside (overrides) all approval rule requirements for a specified pull request. | [operations-2.md](operations-2.md#overridepullrequestapprovalrules) |
| `PostCommentForComparedCommit` | Posts a comment on the comparison between two commits. | [operations-2.md](operations-2.md#postcommentforcomparedcommit) |
| `PostCommentForPullRequest` | Posts a comment on a pull request. | [operations-2.md](operations-2.md#postcommentforpullrequest) |
| `PostCommentReply` | Posts a comment in reply to an existing comment on a comparison between commits or a pull request. | [operations-2.md](operations-2.md#postcommentreply) |
| `PutCommentReaction` | Adds or updates a reaction to a specified comment for the user whose identity is used to make the request. | [operations-2.md](operations-2.md#putcommentreaction) |
| `PutFile` | Adds or updates a file in a branch in an CodeCommit repository, and generates a commit for the addition in the ... | [operations-2.md](operations-2.md#putfile) |
| `PutRepositoryTriggers` | Replaces all triggers for a repository. | [operations-2.md](operations-2.md#putrepositorytriggers) |
| `TagResource` | Adds or updates tags for a resource in CodeCommit. | [operations-2.md](operations-2.md#tagresource) |
| `TestRepositoryTriggers` | Tests the functionality of repository triggers by sending information to the trigger target. | [operations-2.md](operations-2.md#testrepositorytriggers) |
| `UntagResource` | Removes tags for a resource in CodeCommit. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateApprovalRuleTemplateContent` | Updates the content of an approval rule template. | [operations-2.md](operations-2.md#updateapprovalruletemplatecontent) |
| `UpdateApprovalRuleTemplateDescription` | Updates the description for a specified approval rule template. | [operations-2.md](operations-2.md#updateapprovalruletemplatedescription) |
| `UpdateApprovalRuleTemplateName` | Updates the name of a specified approval rule template. | [operations-2.md](operations-2.md#updateapprovalruletemplatename) |
| `UpdateComment` | Replaces the contents of a comment. | [operations-2.md](operations-2.md#updatecomment) |
| `UpdateDefaultBranch` | Sets or changes the default branch name for the specified repository. | [operations-2.md](operations-2.md#updatedefaultbranch) |
| `UpdatePullRequestApprovalRuleContent` | Updates the structure of an approval rule created specifically for a pull request. | [operations-2.md](operations-2.md#updatepullrequestapprovalrulecontent) |
| `UpdatePullRequestApprovalState` | Updates the state of a user's approval on a pull request. | [operations-2.md](operations-2.md#updatepullrequestapprovalstate) |
| `UpdatePullRequestDescription` | Replaces the contents of the description of a pull request. | [operations-2.md](operations-2.md#updatepullrequestdescription) |
| `UpdatePullRequestStatus` | Updates the status of a pull request. | [operations-2.md](operations-2.md#updatepullrequeststatus) |
| `UpdatePullRequestTitle` | Replaces the title of a pull request. | [operations-2.md](operations-2.md#updatepullrequesttitle) |
| `UpdateRepositoryDescription` | Sets or changes the comment or description for a repository. | [operations-2.md](operations-2.md#updaterepositorydescription) |
| `UpdateRepositoryEncryptionKey` | Updates the Key Management Service encryption key used to encrypt and decrypt a CodeCommit repository. | [operations-2.md](operations-2.md#updaterepositoryencryptionkey) |
| `UpdateRepositoryName` | Renames a repository. | [operations-2.md](operations-2.md#updaterepositoryname) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `codecommit`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `codecommit`. | [shapes-2.md](shapes-2.md) |
