---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds-data.html
---

# Amazon RDS Data API IAM actions, resources and condition keys (`rds-data`)

## Signature / Usage

Use `rds-data:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `rds-data` from the Service Authorization Reference.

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
- No policy example: the 2 policy example(s) naming `rds-data:` found in the AWS documentation contain values that look like credentials (matched by the secret-pattern check of this repository and neither a documented AWS example credential nor marked `EXAMPLE`), so none is shown.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
