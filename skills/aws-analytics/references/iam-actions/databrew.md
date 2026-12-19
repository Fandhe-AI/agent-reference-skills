---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_databrew.html
---

# AWS Glue DataBrew IAM actions, resources and condition keys (`databrew`)

## Signature / Usage

Use `databrew:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `databrew` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/databrew/latest/dg/security_iam_id-based-policy-examples.html (lines 91-110 of its Markdown twin https://docs.aws.amazon.com/databrew/latest/dg/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
   "Version":"2012-10-17",
   "Statement": [
      {
         "Sid": "DeleteResourceInConsole",
         "Effect": "Allow",
         "Action": "databrew:DeleteProject",
         "Resource": "*"
       },
       {
         "Sid": "DenyDeleteProjectIfAdminTag",
         "Effect": "Deny",
         "Action": "databrew:DeleteProject",
         "Resource": "arn:aws:databrew:*:*:project/*",
         "Condition": {
            "StringEquals": {"aws:ResourceTag/Owner": "admin"}
         }
      }
   ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `databrew:BatchDeleteRecipeVersion` | Grants permission to delete one or more recipe versions | Write | Recipe\* | `aws:ResourceTag/${TagKey}` |
| `databrew:CreateDataset` | Grants permission to create a dataset | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `databrew:CreateProfileJob` | Grants permission to create a profile job | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `databrew:CreateProject` | Grants permission to create a project | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `databrew:CreateRecipe` | Grants permission to create a recipe | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `databrew:CreateRecipeJob` | Grants permission to create a recipe job | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `databrew:CreateRuleset` | Grants permission to create a ruleset | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `databrew:CreateSchedule` | Grants permission to create a schedule | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `databrew:DeleteDataset` | Grants permission to delete a dataset | Write | Dataset\* | `aws:ResourceTag/${TagKey}` |
| `databrew:DeleteJob` | Grants permission to delete a job | Write | Job\* | `aws:ResourceTag/${TagKey}` |
| `databrew:DeleteProject` | Grants permission to delete a project | Write | Project\* | `aws:ResourceTag/${TagKey}` |
| `databrew:DeleteRecipeVersion` | Grants permission to delete a recipe version | Write | Recipe\* | `aws:ResourceTag/${TagKey}` |
| `databrew:DeleteRuleset` | Grants permission to delete a ruleset | Write | Ruleset\* | `aws:ResourceTag/${TagKey}` |
| `databrew:DeleteSchedule` | Grants permission to delete a schedule | Write | Schedule\* | `aws:ResourceTag/${TagKey}` |
| `databrew:DescribeDataset` | Grants permission to view details about a dataset | Read | Dataset\* | `aws:ResourceTag/${TagKey}` |
| `databrew:DescribeJob` | Grants permission to view details about a job | Read | Job\* | `aws:ResourceTag/${TagKey}` |
| `databrew:DescribeJobRun` | Grants permission to view details about job run for a given job | Read | Job\* | `aws:ResourceTag/${TagKey}` |
| `databrew:DescribeProject` | Grants permission to view details about a project | Read | Project\* | `aws:ResourceTag/${TagKey}` |
| `databrew:DescribeRecipe` | Grants permission to view details about a recipe | Read | Recipe\* | `aws:ResourceTag/${TagKey}` |
| `databrew:DescribeRuleset` | Grants permission to view details about a ruleset | Read | Ruleset\* | `aws:ResourceTag/${TagKey}` |
| `databrew:DescribeSchedule` | Grants permission to view details about a schedule | Read | Schedule\* | `aws:ResourceTag/${TagKey}` |
| `databrew:ListDatasets` | Grants permission to list datasets in your account | Read | not listed | not listed |
| `databrew:ListJobRuns` | Grants permission to list job runs for a given job | Read | Job\* | `aws:ResourceTag/${TagKey}` |
| `databrew:ListJobs` | Grants permission to list jobs in your account | Read | not listed | not listed |
| `databrew:ListProjects` | Grants permission to list projects in your account | Read | not listed | not listed |
| `databrew:ListRecipeVersions` | Grants permission to list versions in your recipe | Read | Recipe\* | `aws:ResourceTag/${TagKey}` |
| `databrew:ListRecipes` | Grants permission to list recipes in your account | Read | not listed | not listed |
| `databrew:ListRulesets` | Grants permission to list rulesets in your account | Read | not listed | not listed |
| `databrew:ListSchedules` | Grants permission to list schedules in your account | Read | not listed | not listed |
| `databrew:ListTagsForResource` | Grants permission to retrieve tags associated with a resource | Read | Dataset, Job, Project, Recipe, Ruleset, Schedule | `aws:ResourceTag/${TagKey}` |
| `databrew:PublishRecipe` | Grants permission to publish a major verison of a recipe | Write | Recipe\* | `aws:ResourceTag/${TagKey}` |
| `databrew:SendProjectSessionAction` | Grants permission to submit an action to the interactive session for a project | Write | Project\* | `aws:ResourceTag/${TagKey}` |
| `databrew:StartJobRun` | Grants permission to start running a job | Write | Job\* | `aws:ResourceTag/${TagKey}` |
| `databrew:StartProjectSession` | Grants permission to start an interactive session for a project | Write | Project\* | `aws:ResourceTag/${TagKey}` |
| `databrew:StopJobRun` | Grants permission to stop a job run for a job | Write | Job\* | `aws:ResourceTag/${TagKey}` |
| `databrew:TagResource` | Grants permission to add tags to a resource | Tagging, Write | Dataset, Job, Project, Recipe, Ruleset, Schedule | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `databrew:UntagResource` | Grants permission to remove tags associated with a resource | Tagging, Write | Dataset, Job, Project, Recipe, Ruleset, Schedule | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `databrew:UpdateDataset` | Grants permission to modify a dataset | Write | Dataset\* | `aws:ResourceTag/${TagKey}` |
| `databrew:UpdateProfileJob` | Grants permission to modify a profile job | Write | Job\* | `aws:ResourceTag/${TagKey}` |
| `databrew:UpdateProject` | Grants permission to modify a project | Write | Project\* | `aws:ResourceTag/${TagKey}` |
| `databrew:UpdateRecipe` | Grants permission to modify a recipe | Write | Recipe\* | `aws:ResourceTag/${TagKey}` |
| `databrew:UpdateRecipeJob` | Grants permission to modify a recipe job | Write | Job\* | `aws:ResourceTag/${TagKey}` |
| `databrew:UpdateRuleset` | Grants permission to modify a ruleset | Write | Ruleset\* | `aws:ResourceTag/${TagKey}` |
| `databrew:UpdateSchedule` | Grants permission to modify a schedule | Write | Schedule\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `Dataset` | `arn:${Partition}:databrew:${Region}:${Account}:dataset/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `Job` | `arn:${Partition}:databrew:${Region}:${Account}:job/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `Project` | `arn:${Partition}:databrew:${Region}:${Account}:project/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `Recipe` | `arn:${Partition}:databrew:${Region}:${Account}:recipe/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `Ruleset` | `arn:${Partition}:databrew:${Region}:${Account}:ruleset/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `Schedule` | `arn:${Partition}:databrew:${Region}:${Account}:schedule/${ResourceId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `BatchDeleteRecipeVersion` | not listed | `databrew:BatchDeleteRecipeVersion` |
| `CreateDataset` | not listed | `databrew:CreateDataset`, `databrew:TagResource` |
| `CreateProfileJob` | not listed | `databrew:CreateProfileJob`, `databrew:TagResource`, `iam:PassRole` |
| `CreateProject` | not listed | `databrew:CreateProject`, `databrew:TagResource`, `iam:PassRole` |
| `CreateRecipe` | not listed | `databrew:CreateRecipe`, `databrew:TagResource` |
| `CreateRecipeJob` | not listed | `databrew:CreateRecipeJob`, `databrew:TagResource`, `iam:PassRole` |
| `CreateRuleset` | not listed | `databrew:CreateRuleset`, `databrew:TagResource` |
| `CreateSchedule` | not listed | `databrew:CreateSchedule`, `databrew:TagResource` |
| `DeleteDataset` | not listed | `databrew:DeleteDataset` |
| `DeleteJob` | not listed | `databrew:DeleteJob` |
| `DeleteProject` | not listed | `databrew:DeleteProject` |
| `DeleteRecipeVersion` | not listed | `databrew:DeleteRecipeVersion` |
| `DeleteRuleset` | not listed | `databrew:DeleteRuleset` |
| `DeleteSchedule` | not listed | `databrew:DeleteSchedule` |
| `DescribeDataset` | not listed | `databrew:DescribeDataset` |
| `DescribeJob` | not listed | `databrew:DescribeJob` |
| `DescribeJobRun` | not listed | `databrew:DescribeJobRun` |
| `DescribeProject` | not listed | `databrew:DescribeProject` |
| `DescribeRecipe` | not listed | `databrew:DescribeRecipe` |
| `DescribeRuleset` | not listed | `databrew:DescribeRuleset` |
| `DescribeSchedule` | not listed | `databrew:DescribeSchedule` |
| `ListDatasets` | not listed | `databrew:ListDatasets` |
| `ListJobRuns` | not listed | `databrew:ListJobRuns` |
| `ListJobs` | not listed | `databrew:ListJobs` |
| `ListProjects` | not listed | `databrew:ListProjects` |
| `ListRecipeVersions` | not listed | `databrew:ListRecipeVersions` |
| `ListRecipes` | not listed | `databrew:ListRecipes` |
| `ListRulesets` | not listed | `databrew:ListRulesets` |
| `ListSchedules` | not listed | `databrew:ListSchedules` |
| `ListTagsForResource` | not listed | `databrew:ListTagsForResource` |
| `PublishRecipe` | not listed | `databrew:PublishRecipe` |
| `SendProjectSessionAction` | not listed | `databrew:SendProjectSessionAction` |
| `StartJobRun` | not listed | `databrew:StartJobRun` |
| `StartProjectSession` | not listed | `databrew:StartProjectSession` |
| `StopJobRun` | not listed | `databrew:StopJobRun` |
| `TagResource` | not listed | `databrew:TagResource` |
| `UntagResource` | not listed | `databrew:UntagResource` |
| `UpdateDataset` | not listed | `databrew:UpdateDataset` |
| `UpdateProfileJob` | not listed | `databrew:UpdateProfileJob`, `iam:PassRole` |
| `UpdateProject` | not listed | `databrew:UpdateProject`, `iam:PassRole` |
| `UpdateRecipe` | not listed | `databrew:UpdateRecipe` |
| `UpdateRecipeJob` | not listed | `databrew:UpdateRecipeJob`, `iam:PassRole` |
| `UpdateRuleset` | not listed | `databrew:UpdateRuleset` |
| `UpdateSchedule` | not listed | `databrew:UpdateSchedule` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_databrew.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/databrew/latest/dg/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/databrew/latest/dg/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
