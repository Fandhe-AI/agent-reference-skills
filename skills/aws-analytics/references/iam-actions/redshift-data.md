---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_redshift-data.html
---

# Amazon Redshift Data API IAM actions, resources and condition keys (`redshift-data`)

## Signature / Usage

Use `redshift-data:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `redshift-data` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/redshift/latest/mgmt/data-api-iam.html (lines 159-176 of its Markdown twin https://docs.aws.amazon.com/redshift/latest/mgmt/data-api-iam.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
"Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [ 
                "redshift-data:ExecuteStatement",
                "redshift-data:BatchExecuteStatement"
            ],
            "Resource": "*",
            "Condition": {
                "StringEquals": {
                    "redshift-data:session-owner-iam-userid": "${aws:userid}"
                }
            }
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `redshift-data:BatchExecuteStatement` | Grants permission to execute multiple queries under a single connection | Write | cluster, workgroup | `aws:ResourceTag/${TagKey}`, `redshift-data:glue-catalog-arn`, `redshift-data:session-owner-iam-userid` |
| `redshift-data:CancelStatement` | Grants permission to cancel a running query | Write | not listed | `redshift-data:statement-owner-iam-userid` |
| `redshift-data:DescribeStatement` | Grants permission to retrieve detailed information about a statement execution | Read | not listed | `redshift-data:statement-owner-iam-userid` |
| `redshift-data:DescribeTable` | Grants permission to retrieve metadata about a particular table | Read | cluster\*, workgroup\* | `aws:ResourceTag/${TagKey}` |
| `redshift-data:ExecuteStatement` | Grants permission to execute a query | Write | cluster, workgroup | `aws:ResourceTag/${TagKey}`, `redshift-data:glue-catalog-arn`, `redshift-data:session-owner-iam-userid` |
| `redshift-data:GetStagingBucketLocation` | Grants permission to get staging bucket location for a given managed workgroup | Read | managed-workgroup\* | not listed |
| `redshift-data:GetStatementResult` | Grants permission to fetch the result of a query | Read | not listed | `redshift-data:statement-owner-iam-userid` |
| `redshift-data:ListDatabases` | Grants permission to list databases for a given cluster | Read | cluster\*, workgroup\* | `aws:ResourceTag/${TagKey}` |
| `redshift-data:ListSchemas` | Grants permission to list schemas for a given cluster | Read | cluster\*, workgroup\* | `aws:ResourceTag/${TagKey}` |
| `redshift-data:ListSessions` | Grants permission to list sessions for a given principal | List | not listed | `redshift-data:session-owner-iam-userid` |
| `redshift-data:ListStatements` | Grants permission to list queries for a given principal | List | not listed | `redshift-data:statement-owner-iam-userid` |
| `redshift-data:ListTables` | Grants permission to list tables for a given cluster | List | cluster\*, workgroup\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `cluster` | `arn:${Partition}:redshift:${Region}:${Account}:cluster:${ClusterName}` | `aws:ResourceTag/${TagKey}` |
| `managed-workgroup` | `arn:${Partition}:redshift-serverless:${Region}:${Account}:managed-workgroup/${ManagedWorkgroupId}` | not listed |
| `workgroup` | `arn:${Partition}:redshift-serverless:${Region}:${Account}:workgroup/${WorkgroupId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:ResourceTag/${TagKey}` | Filters access by tag-value associated with the resource | String |
| `redshift-data:glue-catalog-arn` | Filters access by glue catalog arn | ARN |
| `redshift-data:session-owner-iam-userid` | Filters access by session owner iam userid | String |
| `redshift-data:statement-owner-iam-userid` | Filters access by statement owner iam userid | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `BatchExecuteStatement` | not listed | `redshift-data:BatchExecuteStatement` |
| `CancelStatement` | not listed | `redshift-data:CancelStatement` |
| `DescribeStatement` | not listed | `redshift-data:DescribeStatement` |
| `DescribeTable` | not listed | `redshift-data:DescribeTable` |
| `ExecuteStatement` | not listed | `redshift-data:ExecuteStatement` |
| `GetStatementResult` | not listed | `redshift-data:GetStatementResult` |
| `GetStatementResultV2` | not listed | `redshift-data:GetStatementResult` |
| `ListDatabases` | not listed | `redshift-data:ListDatabases` |
| `ListSchemas` | not listed | `redshift-data:ListSchemas` |
| `ListSessions` | not listed | `redshift-data:ListSessions` |
| `ListStatements` | not listed | `redshift-data:ListStatements` |
| `ListTables` | not listed | `redshift-data:ListTables` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_redshift-data.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/redshift/latest/mgmt/data-api-iam.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/redshift/latest/mgmt/data-api-iam.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
