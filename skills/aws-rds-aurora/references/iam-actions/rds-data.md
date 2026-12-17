---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds-data.html
---

# Amazon RDS Data API IAM actions, resources and condition keys (`rds-data`)

## Signature / Usage

Use `rds-data:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `rds-data` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/data-api.access.html (lines 19-43 of its Markdown twin https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/data-api.access.md, retrieved 2026-12-14, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 2 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "SecretsManagerDbCredentialsAccess",
            "Effect": "Allow",
            "Action": [
                "secretsmanager:GetSecretValue"
            ],
            "Resource": "arn:aws:secretsmanager:*:*:secret:rds-db-credentials/*"
        },
        {
            "Sid": "RDSDataServiceAccess",
            "Effect": "Allow",
            "Action": [
                "rds-data:BatchExecuteStatement",
                "rds-data:BeginTransaction",
                "rds-data:CommitTransaction",
                "rds-data:ExecuteStatement",
                "rds-data:RollbackTransaction"
            ],
            "Resource": "arn:aws:rds:us-east-2:111122223333:cluster:prod"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `rds-data:BatchExecuteStatement` | Grants permission to run a batch SQL statement over an array of data | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `rds-data:BeginTransaction` | Grants permission to start a SQL transaction | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `rds-data:CommitTransaction` | Grants permission to end a SQL transaction started with the BeginTransaction operation and commits the changes | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `rds-data:ExecuteSql` | Grants permission to run one or more SQL statements. This operation is deprecated. Use the BatchExecuteStatement or ExecuteStatement operation | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `rds-data:ExecuteStatement` | Grants permission to run a SQL statement against a database | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `rds-data:RollbackTransaction` | Grants permission to perform a rollback of a transaction. Rolling back a transaction cancels its changes | Write | cluster\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `cluster` | `arn:${Partition}:rds:${Region}:${Account}:cluster:${DbClusterInstanceName}` | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys associated with the resource | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `BatchExecuteStatement` | not listed | `rds-data:BatchExecuteStatement` |
| `BeginTransaction` | not listed | `rds-data:BeginTransaction` |
| `CommitTransaction` | not listed | `rds-data:CommitTransaction` |
| `ExecuteSql` | not listed | `rds-data:ExecuteSql` |
| `ExecuteStatement` | not listed | `rds-data:ExecuteStatement` |
| `RollbackTransaction` | not listed | `rds-data:RollbackTransaction` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds-data.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/data-api.access.html (retrieved 2026-12-14 as the Markdown twin https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/data-api.access.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 19-43 the Markdown twin wraps 2 placeholder values of the policy example in double curly braces (for example `{{arn:aws:secretsmanager:*:*:secret:rds-db-credentials/*}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
