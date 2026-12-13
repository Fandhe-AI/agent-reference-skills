---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds-db.html
---

# Amazon RDS IAM Authentication IAM actions, resources and condition keys (`rds-db`)

## Signature / Usage

Use `rds-db:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `rds-db` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.IAMDBAuth.IAMPolicy.html (lines 18-31 of its Markdown twin https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.IAMDBAuth.IAMPolicy.md, retrieved 2026-12-14, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "rds-db:connect"
            ],
            "Resource": [
                "arn:aws:rds-db:us-east-2:{{111122223333}}:dbuser:db-ABCDEFGHIJKL01234/db_user"
            ]
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `rds-db:connect` | Grants permission to connect to an RDS database from an IAM role or user | Permissions management, Write | db-user\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `db-user` | `arn:${Partition}:rds-db:${Region}:${Account}:dbuser:${DbiResourceId}/${DbUserName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the parent RDS DB instance or Aurora DB cluster of the db-user | String |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_rds-db.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.IAMDBAuth.IAMPolicy.html (retrieved 2026-12-14 as the Markdown twin https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.IAMDBAuth.IAMPolicy.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
