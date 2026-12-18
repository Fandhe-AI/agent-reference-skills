---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codecommit.html
---

# AWS CodeCommit IAM actions, resources and condition keys (`codecommit`)

## Signature / Usage

Use `codecommit:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `codecommit` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/codecommit/latest/userguide/customer-managed-policies.html (lines 80-92 of its Markdown twin https://docs.aws.amazon.com/codecommit/latest/userguide/customer-managed-policies.md, retrieved 2026-12-01, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 1 placeholder value in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
  "Version":"2012-10-17",
  "Statement" : [
    {
      "Effect" : "Allow",
      "Action" : [
        "codecommit:GitPull",
        "codecommit:GitPush"
      ],
      "Resource" : "arn:aws:codecommit:us-east-2:111122223333:MyDemoRepo"
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `codecommit:AssociateApprovalRuleTemplateWithRepository` | Grants permission to associate an approval rule template with a repository | Write | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:BatchAssociateApprovalRuleTemplateWithRepositories` | Grants permission to associate an approval rule template with multiple repositories in a single operation | Write | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:BatchDescribeMergeConflicts` | Grants permission to get information about multiple merge conflicts when attempting to merge two commits using either the three-way merge or the squash merge option | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:BatchDisassociateApprovalRuleTemplateFromRepositories` | Grants permission to remove the association between an approval rule template and multiple repositories in a single operation | Write | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:BatchGetCommits` | Grants permission to return information about one or more commits in an AWS CodeCommit repository | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:BatchGetRepositories` | Grants permission to get information about multiple repositories | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:CreateApprovalRuleTemplate` | Grants permission to create an approval rule template that will automatically create approval rules in pull requests that match the conditions defined in the template; does not grant permission to create approval rules for individual pull requests | Write | not listed | not listed |
| `codecommit:CreateBranch` | Grants permission to create a branch in an AWS CodeCommit repository with this API; does not control Git create branch actions | Write | repository\* | `aws:ResourceTag/${TagKey}`, `codecommit:References` |
| `codecommit:CreateCommit` | Grants permission to add, copy, move or update single or multiple files in a branch in an AWS CodeCommit repository, and generate a commit for the changes in the specified branch | Write | repository\* | `aws:ResourceTag/${TagKey}`, `codecommit:References` |
| `codecommit:CreatePullRequest` | Grants permission to create a pull request in the specified repository | Write | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:CreatePullRequestApprovalRule` | Grants permission to create an approval rule specific to an individual pull request; does not grant permission to create approval rule templates | Write | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:CreateRepository` | Grants permission to create an AWS CodeCommit repository | Write | repository\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `codecommit:CreateUnreferencedMergeCommit` | Grants permission to create an unreferenced commit that contains the result of merging two commits using either the three-way or the squash merge option; does not control Git merge actions | Write | repository\* | `aws:ResourceTag/${TagKey}`, `codecommit:References` |
| `codecommit:DeleteApprovalRuleTemplate` | Grants permission to delete an approval rule template | Write | not listed | not listed |
| `codecommit:DeleteBranch` | Grants permission to delete a branch in an AWS CodeCommit repository with this API; does not control Git delete branch actions | Write | repository\* | `aws:ResourceTag/${TagKey}`, `codecommit:References` |
| `codecommit:DeleteCommentContent` | Grants permission to delete the content of a comment made on a change, file, or commit in a repository | Write | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:DeleteFile` | Grants permission to delete a specified file from a specified branch | Write | repository\* | `aws:ResourceTag/${TagKey}`, `codecommit:References` |
| `codecommit:DeletePullRequestApprovalRule` | Grants permission to delete approval rule created for a pull request if the rule was not created by an approval rule template | Write | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:DeleteRepository` | Grants permission to delete an AWS CodeCommit repository | Write | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:DescribeMergeConflicts` | Grants permission to get information about specific merge conflicts when attempting to merge two commits using either the three-way or the squash merge option | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:DescribePullRequestEvents` | Grants permission to return information about one or more pull request events | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:DisassociateApprovalRuleTemplateFromRepository` | Grants permission to remove the association between an approval rule template and a repository | Write | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:EvaluatePullRequestApprovalRules` | Grants permission to evaluate whether a pull request is mergable based on its current approval state and approval rule requirements | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:GetApprovalRuleTemplate` | Grants permission to return information about an approval rule template | Read | not listed | not listed |
| `codecommit:GetBlob` | Grants permission to view the encoded content of an individual file in an AWS CodeCommit repository from the AWS CodeCommit console | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:GetBranch` | Grants permission to get details about a branch in an AWS CodeCommit repository with this API; does not control Git branch actions | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:GetComment` | Grants permission to get the content of a comment made on a change, file, or commit in a repository | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:GetCommentReactions` | Grants permission to get the reactions on a comment | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:GetCommentsForComparedCommit` | Grants permission to get information about comments made on the comparison between two commits | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:GetCommentsForPullRequest` | Grants permission to get comments made on a pull request | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:GetCommit` | Grants permission to return information about a commit, including commit message and committer information, with this API; does not control Git log actions | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:GetDifferences` | Grants permission to view information about the differences between valid commit specifiers such as a branch, tag, HEAD, commit ID, or other fully qualified reference | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:GetFile` | Grants permission to return the base-64 encoded contents of a specified file and its metadata | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:GetFolder` | Grants permission to return the contents of a specified folder in a repository | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:GetMergeCommit` | Grants permission to get information about a merge commit created by one of the merge options for pull requests that creates merge commits. Not all merge options create merge commits. This permission does not control Git merge actions | Read | repository\* | `aws:ResourceTag/${TagKey}`, `codecommit:References` |
| `codecommit:GetMergeConflicts` | Grants permission to get information about merge conflicts between the before and after commit IDs for a pull request in a repository | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:GetMergeOptions` | Grants permission to get information about merge options for pull requests that can be used to merge two commits; does not control Git merge actions | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:GetPullRequest` | Grants permission to get information about a pull request in a specified repository | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:GetPullRequestApprovalStates` | Grants permission to retrieve the current approvals on an inputted pull request | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:GetPullRequestOverrideState` | Grants permission to retrieve the current override state of a given pull request | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:GetRepository` | Grants permission to get information about an AWS CodeCommit repository | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:GetRepositoryTriggers` | Grants permission to get information about triggers configured for a repository | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:ListApprovalRuleTemplates` | Grants permission to list all approval rule templates in an AWS Region for the AWS account | List | not listed | not listed |
| `codecommit:ListAssociatedApprovalRuleTemplatesForRepository` | Grants permission to list approval rule templates that are associated with a repository | List | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:ListBranches` | Grants permission to list branches for an AWS CodeCommit repository with this API; does not control Git branch actions | List | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:ListFileCommitHistory` | Grants permission to list commits and changes to a specified file | List | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:ListPullRequests` | Grants permission to list pull requests for a specified repository | List | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:ListRepositories` | Grants permission to list information about AWS CodeCommit repositories in the current Region for your AWS account | List | not listed | not listed |
| `codecommit:ListRepositoriesForApprovalRuleTemplate` | Grants permission to list repositories that are associated with an approval rule template | List | not listed | not listed |
| `codecommit:ListTagsForResource` | Grants permission to list the resource attached to a CodeCommit resource ARN | List | repository | `aws:ResourceTag/${TagKey}` |
| `codecommit:MergeBranchesByFastForward` | Grants permission to merge two commits into the specified destination branch using the fast-forward merge option | Write | repository\* | `aws:ResourceTag/${TagKey}`, `codecommit:References` |
| `codecommit:MergeBranchesBySquash` | Grants permission to merge two commits into the specified destination branch using the squash merge option | Write | repository\* | `aws:ResourceTag/${TagKey}`, `codecommit:References` |
| `codecommit:MergeBranchesByThreeWay` | Grants permission to merge two commits into the specified destination branch using the three-way merge option | Write | repository\* | `aws:ResourceTag/${TagKey}`, `codecommit:References` |
| `codecommit:MergePullRequestByFastForward` | Grants permission to close a pull request and attempt to merge it into the specified destination branch for that pull request at the specified commit using the fast-forward merge option | Write | repository\* | `aws:ResourceTag/${TagKey}`, `codecommit:References` |
| `codecommit:MergePullRequestBySquash` | Grants permission to close a pull request and attempt to merge it into the specified destination branch for that pull request at the specified commit using the squash merge option | Write | repository\* | `aws:ResourceTag/${TagKey}`, `codecommit:References` |
| `codecommit:MergePullRequestByThreeWay` | Grants permission to close a pull request and attempt to merge it into the specified destination branch for that pull request at the specified commit using the three-way merge option | Write | repository\* | `aws:ResourceTag/${TagKey}`, `codecommit:References` |
| `codecommit:OverridePullRequestApprovalRules` | Grants permission to override all approval rules for a pull request, including approval rules created by a template | Write | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:PostCommentForComparedCommit` | Grants permission to post a comment on the comparison between two commits | Write | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:PostCommentForPullRequest` | Grants permission to post a comment on a pull request | Write | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:PostCommentReply` | Grants permission to post a comment in reply to a comment on a comparison between commits or a pull request | Write | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:PutCommentReaction` | Grants permission to post a reaction on a comment | Write | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:PutFile` | Grants permission to add or update a file in a branch in an AWS CodeCommit repository, and generate a commit for the addition in the specified branch | Write | repository\* | `aws:ResourceTag/${TagKey}`, `codecommit:References` |
| `codecommit:PutRepositoryTriggers` | Grants permission to create, update, or delete triggers for a repository | Write | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:TagResource` | Grants permission to attach resource tags to a CodeCommit resource ARN | Tagging, Write | repository | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `codecommit:TestRepositoryTriggers` | Grants permission to test the functionality of repository triggers by sending information to the trigger target | Write | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:UntagResource` | Grants permission to disassociate resource tags from a CodeCommit resource ARN | Tagging, Write | repository | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `codecommit:UpdateApprovalRuleTemplateContent` | Grants permission to update the content of approval rule templates; does not grant permission to update content of approval rules created specifically for pull requests | Write | not listed | not listed |
| `codecommit:UpdateApprovalRuleTemplateDescription` | Grants permission to update the description of approval rule templates | Write | not listed | not listed |
| `codecommit:UpdateApprovalRuleTemplateName` | Grants permission to update the name of approval rule templates | Write | not listed | not listed |
| `codecommit:UpdateComment` | Grants permission to update the contents of a comment if the identity matches the identity used to create the comment | Write | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:UpdateDefaultBranch` | Grants permission to change the default branch in an AWS CodeCommit repository | Write | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:UpdatePullRequestApprovalRuleContent` | Grants permission to update the content for approval rules created for a specific pull requests; does not grant permission to update approval rule content for rules created with an approval rule template | Write | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:UpdatePullRequestApprovalState` | Grants permission to update the approval state for pull requests | Write | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:UpdatePullRequestDescription` | Grants permission to update the description of a pull request | Write | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:UpdatePullRequestStatus` | Grants permission to update the status of a pull request | Write | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:UpdatePullRequestTitle` | Grants permission to update the title of a pull request | Write | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:UpdateRepositoryDescription` | Grants permission to change the description of an AWS CodeCommit repository | Write | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:UpdateRepositoryEncryptionKey` | Grants permission to change the AWS KMS encryption key used to encrypt and decrypt an AWS CodeCommit repository | Write | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:UpdateRepositoryName` | Grants permission to change the name of an AWS CodeCommit repository | Write | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:BatchGetPullRequests` | Grants permission to return information about one or more pull requests in an AWS CodeCommit repository | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:CancelUploadArchive` | Grants permission to cancel the uploading of an archive to a pipeline in AWS CodePipeline | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:GetBlobDifferences` | Grants permission to compute a structured, line-level diff between two blob versions in an AWS CodeCommit repository | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:GetCommitHistory` | Grants permission to get information about the history of commits in a repository | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:GetCommitsFromMergeBase` | Grants permission to get information about the difference between commits in the context of a potential merge | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:GetObjectIdentifier` | Grants permission to resolve blobs, trees, and commits to their identifier | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:GetReferences` | Grants permission to get details about references in an AWS CodeCommit repository; does not control Git reference actions | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:GetTree` | Grants permission to view the contents of a specified tree in an AWS CodeCommit repository from the AWS CodeCommit console | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:GetUploadArchiveStatus` | Grants permission to get status information about an archive upload to a pipeline in AWS CodePipeline | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:GitPull` | Grants permission to pull information from an AWS CodeCommit repository to a local repo | Read | repository\* | `aws:ResourceTag/${TagKey}` |
| `codecommit:GitPush` | Grants permission to push information from a local repo to an AWS CodeCommit repository | Write | repository\* | `aws:ResourceTag/${TagKey}`, `codecommit:References` |
| `codecommit:UploadArchive` | Grants permission to the service role for AWS CodePipeline to upload repository changes into a pipeline | Write | repository\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `repository` | `arn:${Partition}:codecommit:${Region}:${Account}:${RepositoryName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |
| `codecommit:References` | Filters access by Git reference to specified AWS CodeCommit actions | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateApprovalRuleTemplateWithRepository` | not listed | `codecommit:AssociateApprovalRuleTemplateWithRepository` |
| `BatchAssociateApprovalRuleTemplateWithRepositories` | not listed | `codecommit:BatchAssociateApprovalRuleTemplateWithRepositories` |
| `BatchDescribeMergeConflicts` | not listed | `codecommit:BatchDescribeMergeConflicts` |
| `BatchDisassociateApprovalRuleTemplateFromRepositories` | not listed | `codecommit:BatchDisassociateApprovalRuleTemplateFromRepositories` |
| `BatchGetCommits` | not listed | `codecommit:BatchGetCommits` |
| `BatchGetRepositories` | not listed | `codecommit:BatchGetRepositories` |
| `CreateApprovalRuleTemplate` | not listed | `codecommit:CreateApprovalRuleTemplate` |
| `CreateBranch` | not listed | `codecommit:CreateBranch` |
| `CreateCommit` | not listed | `codecommit:CreateCommit` |
| `CreatePullRequest` | not listed | `codecommit:CreatePullRequest` |
| `CreatePullRequestApprovalRule` | not listed | `codecommit:CreatePullRequestApprovalRule` |
| `CreateRepository` | not listed | `codecommit:CreateRepository`, `codecommit:TagResource` |
| `CreateUnreferencedMergeCommit` | not listed | `codecommit:CreateUnreferencedMergeCommit` |
| `DeleteApprovalRuleTemplate` | not listed | `codecommit:DeleteApprovalRuleTemplate` |
| `DeleteBranch` | not listed | `codecommit:DeleteBranch` |
| `DeleteCommentContent` | not listed | `codecommit:DeleteCommentContent` |
| `DeleteFile` | not listed | `codecommit:DeleteFile` |
| `DeletePullRequestApprovalRule` | not listed | `codecommit:DeletePullRequestApprovalRule` |
| `DeleteRepository` | not listed | `codecommit:DeleteRepository` |
| `DescribeMergeConflicts` | not listed | `codecommit:DescribeMergeConflicts` |
| `DescribePullRequestEvents` | not listed | `codecommit:DescribePullRequestEvents` |
| `DisassociateApprovalRuleTemplateFromRepository` | not listed | `codecommit:DisassociateApprovalRuleTemplateFromRepository` |
| `EvaluatePullRequestApprovalRules` | not listed | `codecommit:EvaluatePullRequestApprovalRules` |
| `GetApprovalRuleTemplate` | not listed | `codecommit:GetApprovalRuleTemplate` |
| `GetBlob` | not listed | `codecommit:GetBlob` |
| `GetBlobDifferences` | not listed | `codecommit:GetBlobDifferences` |
| `GetBranch` | not listed | `codecommit:GetBranch` |
| `GetComment` | not listed | `codecommit:GetComment` |
| `GetCommentReactions` | not listed | `codecommit:GetCommentReactions` |
| `GetCommentsForComparedCommit` | not listed | `codecommit:GetCommentsForComparedCommit` |
| `GetCommentsForPullRequest` | not listed | `codecommit:GetCommentsForPullRequest` |
| `GetCommit` | not listed | `codecommit:GetCommit` |
| `GetDifferences` | not listed | `codecommit:GetDifferences` |
| `GetFile` | not listed | `codecommit:GetFile` |
| `GetFolder` | not listed | `codecommit:GetFolder` |
| `GetMergeCommit` | not listed | `codecommit:GetMergeCommit` |
| `GetMergeConflicts` | not listed | `codecommit:GetMergeConflicts` |
| `GetMergeOptions` | not listed | `codecommit:GetMergeOptions` |
| `GetPullRequest` | not listed | `codecommit:GetPullRequest` |
| `GetPullRequestApprovalStates` | not listed | `codecommit:GetPullRequestApprovalStates` |
| `GetPullRequestOverrideState` | not listed | `codecommit:GetPullRequestOverrideState` |
| `GetRepository` | not listed | `codecommit:GetRepository` |
| `GetRepositoryTriggers` | not listed | `codecommit:GetRepositoryTriggers` |
| `ListApprovalRuleTemplates` | not listed | `codecommit:ListApprovalRuleTemplates` |
| `ListAssociatedApprovalRuleTemplatesForRepository` | not listed | `codecommit:ListAssociatedApprovalRuleTemplatesForRepository` |
| `ListBranches` | not listed | `codecommit:ListBranches` |
| `ListFileCommitHistory` | not listed | `codecommit:ListFileCommitHistory` |
| `ListPullRequests` | not listed | `codecommit:ListPullRequests` |
| `ListRepositories` | not listed | `codecommit:ListRepositories` |
| `ListRepositoriesForApprovalRuleTemplate` | not listed | `codecommit:ListRepositoriesForApprovalRuleTemplate` |
| `ListTagsForResource` | not listed | `codecommit:ListTagsForResource` |
| `MergeBranchesByFastForward` | not listed | `codecommit:MergeBranchesByFastForward` |
| `MergeBranchesBySquash` | not listed | `codecommit:MergeBranchesBySquash` |
| `MergeBranchesByThreeWay` | not listed | `codecommit:MergeBranchesByThreeWay` |
| `MergePullRequestByFastForward` | not listed | `codecommit:MergePullRequestByFastForward` |
| `MergePullRequestBySquash` | not listed | `codecommit:MergePullRequestBySquash` |
| `MergePullRequestByThreeWay` | not listed | `codecommit:MergePullRequestByThreeWay` |
| `OverridePullRequestApprovalRules` | not listed | `codecommit:OverridePullRequestApprovalRules` |
| `PostCommentForComparedCommit` | not listed | `codecommit:PostCommentForComparedCommit` |
| `PostCommentForPullRequest` | not listed | `codecommit:PostCommentForPullRequest` |
| `PostCommentReply` | not listed | `codecommit:PostCommentReply` |
| `PutCommentReaction` | not listed | `codecommit:PutCommentReaction` |
| `PutFile` | not listed | `codecommit:PutFile` |
| `PutRepositoryTriggers` | not listed | `codecommit:PutRepositoryTriggers` |
| `TagResource` | not listed | `codecommit:TagResource` |
| `TestRepositoryTriggers` | not listed | `codecommit:TestRepositoryTriggers` |
| `UntagResource` | not listed | `codecommit:UntagResource` |
| `UpdateApprovalRuleTemplateContent` | not listed | `codecommit:UpdateApprovalRuleTemplateContent` |
| `UpdateApprovalRuleTemplateDescription` | not listed | `codecommit:UpdateApprovalRuleTemplateDescription` |
| `UpdateApprovalRuleTemplateName` | not listed | `codecommit:UpdateApprovalRuleTemplateName` |
| `UpdateComment` | not listed | `codecommit:UpdateComment` |
| `UpdateDefaultBranch` | not listed | `codecommit:UpdateDefaultBranch` |
| `UpdatePullRequestApprovalRuleContent` | not listed | `codecommit:UpdatePullRequestApprovalRuleContent` |
| `UpdatePullRequestApprovalState` | not listed | `codecommit:UpdatePullRequestApprovalState` |
| `UpdatePullRequestDescription` | not listed | `codecommit:UpdatePullRequestDescription` |
| `UpdatePullRequestStatus` | not listed | `codecommit:UpdatePullRequestStatus` |
| `UpdatePullRequestTitle` | not listed | `codecommit:UpdatePullRequestTitle` |
| `UpdateRepositoryDescription` | not listed | `codecommit:UpdateRepositoryDescription` |
| `UpdateRepositoryEncryptionKey` | not listed | `codecommit:UpdateRepositoryEncryptionKey` |
| `UpdateRepositoryName` | not listed | `codecommit:TagResource`, `codecommit:UpdateRepositoryName` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codecommit.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/codecommit/latest/userguide/customer-managed-policies.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/codecommit/latest/userguide/customer-managed-policies.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 80-92 the Markdown twin wraps 1 placeholder value of the policy example in double curly braces (for example `{{111122223333}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
