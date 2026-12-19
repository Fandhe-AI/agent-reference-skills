---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_timestream.html
---

# Amazon Timestream IAM actions, resources and condition keys (`timestream`)

## Signature / Usage

Use `timestream:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `timestream` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/timestream/latest/developerguide/security_iam_id-based-policy-examples.html (lines 418-429 of its Markdown twin https://docs.aws.amazon.com/timestream/latest/developerguide/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim except for the placeholder braces removed and the trailing slash of the database ARN removed, as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 1 placeholder value in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

Corrected from the source: the example's `Resource` ends with a trailing slash (`database/sampleDB/`), which does not match the `database` resource type ARN `arn:${Partition}:timestream:${Region}:${Account}:database/${DatabaseName}` in the Resource types table below; the slash is removed so the policy grants `timestream:ListTables`.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "timestream:ListTables"
            ],
            "Resource": "arn:aws:timestream:us-east-1:111122223333:database/sampleDB"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `timestream:CancelQuery` | Grants permission to cancel queries in your account | Write | not listed | not listed |
| `timestream:CreateBatchLoadTask` | Grants permission to create a batch load task in your account | Write | table\* | `aws:ResourceTag/${TagKey}` |
| `timestream:CreateDatabase` | Grants permission to create a database in your account | Write | database\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `timestream:CreateScheduledQuery` | Grants permission to create a scheduled query in your account | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `timestream:CreateTable` | Grants permission to create a table in your account | Write | table\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `timestream:DeleteDatabase` | Grants permission to delete a database in your account | Write | database\* | `aws:ResourceTag/${TagKey}` |
| `timestream:DeleteScheduledQuery` | Grants permission to delete a scheduled query in your account | Write | scheduled-query\* | `aws:ResourceTag/${TagKey}` |
| `timestream:DeleteTable` | Grants permission to delete a table in your account | Write | table\* | `aws:ResourceTag/${TagKey}` |
| `timestream:DescribeAccountSettings` | Grants permission to describe your account settings | Read | not listed | not listed |
| `timestream:DescribeBatchLoadTask` | Grants permission to describe a batch load task in your account | Read | not listed | not listed |
| `timestream:DescribeDatabase` | Grants permission to describe a database in your account | Read | database\* | `aws:ResourceTag/${TagKey}` |
| `timestream:DescribeEndpoints` | Grants permission to describe timestream endpoints | List | not listed | not listed |
| `timestream:DescribeScheduledQuery` | Grants permission to describe a scheduled query in your account | Read | scheduled-query\* | `aws:ResourceTag/${TagKey}` |
| `timestream:DescribeTable` | Grants permission to describe a table in your account | Read | table\* | `aws:ResourceTag/${TagKey}` |
| `timestream:ExecuteScheduledQuery` | Grants permission to execute a scheduled query in your account | Write | scheduled-query\* | `aws:ResourceTag/${TagKey}` |
| `timestream:GetAwsBackupStatus` | Grants permission to get Status of a Timestream Table Backup | Read | not listed | not listed |
| `timestream:GetAwsRestoreStatus` | Grants permission to get Status of a Timestream Table Restore | Read | not listed | not listed |
| `timestream:ListBatchLoadTasks` | Grants permission to list batch load tasks in your account | List | not listed | not listed |
| `timestream:ListDatabases` | Grants permission to list databases in your account | List | not listed | not listed |
| `timestream:ListMeasures` | Grants permission to list measures of a table in your account | List | table\* | `aws:ResourceTag/${TagKey}` |
| `timestream:ListScheduledQueries` | Grants permission to list scheduled queries in your account | List | not listed | not listed |
| `timestream:ListTables` | Grants permission to list tables in your account | List | database\* | `aws:ResourceTag/${TagKey}` |
| `timestream:ListTagsForResource` | Grants permission to list tags of a resource in your account | Read | database\*, scheduled-query\*, table\* | `aws:ResourceTag/${TagKey}` |
| `timestream:PrepareQuery` | Grants permission to issue prepare queries | Read | table\* | `aws:ResourceTag/${TagKey}` |
| `timestream:ResumeBatchLoadTask` | Grants permission to resume a batch load task in your account | Write | not listed | not listed |
| `timestream:Select` | Grants permission to issue 'select from table' queries | Read | table\* | `aws:ResourceTag/${TagKey}` |
| `timestream:SelectValues` | Grants permission to issue 'select 1' queries | Read | not listed | not listed |
| `timestream:StartAwsBackupJob` | Grants permission to start a Backup Job for a Timestream Table | Write | table\* | `aws:ResourceTag/${TagKey}` |
| `timestream:StartAwsRestoreJob` | Grants permission to start Restore Job for a Backup of Timestream Table | Write | table\* | `aws:ResourceTag/${TagKey}` |
| `timestream:TagResource` | Grants permission to add tags to a resource | Tagging, Write | database\*, scheduled-query\*, table\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `timestream:Unload` | Grants permission to issue Unload queries | Write | table\* | `aws:ResourceTag/${TagKey}` |
| `timestream:UntagResource` | Grants permission to remove a tag from a resource | Tagging, Write | database\*, scheduled-query\*, table\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `timestream:UpdateAccountSettings` | Grants permission to update your account settings | Write | not listed | not listed |
| `timestream:UpdateDatabase` | Grants permission to update a database in your account | Write | database\* | `aws:ResourceTag/${TagKey}` |
| `timestream:UpdateScheduledQuery` | Grants permission to update a scheduled query in your account | Write | scheduled-query\* | `aws:ResourceTag/${TagKey}` |
| `timestream:UpdateTable` | Grants permission to update a table in your account | Write | table\* | `aws:ResourceTag/${TagKey}` |
| `timestream:WriteRecords` | Grants permission to ingest data to a table in your account | Write | table\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `database` | `arn:${Partition}:timestream:${Region}:${Account}:database/${DatabaseName}` | `aws:ResourceTag/${TagKey}` |
| `scheduled-query` | `arn:${Partition}:timestream:${Region}:${Account}:scheduled-query/${ScheduledQueryName}` | `aws:ResourceTag/${TagKey}` |
| `table` | `arn:${Partition}:timestream:${Region}:${Account}:database/${DatabaseName}/table/${TableName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CancelQuery` | `timestream-query` | `timestream:CancelQuery` |
| `CreateScheduledQuery` | `timestream-query` | `timestream:CreateScheduledQuery`, `timestream:TagResource`, `iam:PassRole` |
| `DeleteScheduledQuery` | `timestream-query` | `timestream:DeleteScheduledQuery` |
| `DescribeAccountSettings` | `timestream-query` | `timestream:DescribeAccountSettings` |
| `DescribeEndpoints` | `timestream-query` | `timestream:DescribeEndpoints` |
| `DescribeScheduledQuery` | `timestream-query` | `timestream:DescribeScheduledQuery` |
| `ExecuteScheduledQuery` | `timestream-query` | `timestream:ExecuteScheduledQuery` |
| `ListScheduledQueries` | `timestream-query` | `timestream:ListScheduledQueries` |
| `ListTagsForResource` | `timestream-query` | `timestream:ListTagsForResource` |
| `PrepareQuery` | `timestream-query` | `timestream:Select` |
| `Query` | `timestream-query` | `timestream:DescribeTable`, `timestream:ListDatabases`, `timestream:ListMeasures`, `timestream:ListTables`, `timestream:Select`, `timestream:SelectValues`, `timestream:Unload` |
| `TagResource` | `timestream-query` | `timestream:TagResource` |
| `UntagResource` | `timestream-query` | `timestream:UntagResource` |
| `UpdateAccountSettings` | `timestream-query` | `timestream:UpdateAccountSettings`, `iam:PassRole` |
| `UpdateScheduledQuery` | `timestream-query` | `timestream:UpdateScheduledQuery` |
| `CreateBatchLoadTask` | `timestream-write` | `timestream:CreateBatchLoadTask`, `timestream:WriteRecords` |
| `CreateDatabase` | `timestream-write` | `timestream:CreateDatabase`, `timestream:TagResource` |
| `CreateTable` | `timestream-write` | `timestream:CreateTable`, `timestream:TagResource` |
| `DeleteDatabase` | `timestream-write` | `timestream:DeleteDatabase` |
| `DeleteTable` | `timestream-write` | `timestream:DeleteTable` |
| `DescribeBatchLoadTask` | `timestream-write` | `timestream:DescribeBatchLoadTask` |
| `DescribeDatabase` | `timestream-write` | `timestream:DescribeDatabase` |
| `DescribeEndpoints` | `timestream-write` | `timestream:DescribeEndpoints` |
| `DescribeTable` | `timestream-write` | `timestream:DescribeTable` |
| `ListBatchLoadTasks` | `timestream-write` | `timestream:ListBatchLoadTasks` |
| `ListDatabases` | `timestream-write` | `timestream:ListDatabases` |
| `ListTables` | `timestream-write` | `timestream:ListTables` |
| `ListTagsForResource` | `timestream-write` | `timestream:ListTagsForResource` |
| `TagResource` | `timestream-write` | `timestream:TagResource` |
| `UntagResource` | `timestream-write` | `timestream:UntagResource` |
| `UpdateDatabase` | `timestream-write` | `timestream:UpdateDatabase` |
| `UpdateTable` | `timestream-write` | `timestream:UpdateTable` |
| `WriteRecords` | `timestream-write` | `timestream:WriteRecords` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_timestream.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/timestream/latest/developerguide/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/timestream/latest/developerguide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 418-429 the Markdown twin wraps 1 placeholder value of the policy example in double curly braces (for example `{{111122223333}}`); only the braces were removed, leaving the values unchanged.
- Corrected from the official docs: the policy example's `Resource` had a trailing slash after the database name (`database/sampleDB/`); it is removed to match the `database` ARN format of the Service Authorization Reference (`.../database/${DatabaseName}`) in the Resource types table of this page.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 33 entries for this prefix (the rows of "API operations and the actions they authorize"). For 1 further operation of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.

## Related

- [README](README.md)
