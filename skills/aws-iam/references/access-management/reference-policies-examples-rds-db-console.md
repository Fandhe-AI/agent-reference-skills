---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_rds_db-console.html
---

# Amazon RDS: Allows restoring RDS databases, programmatically and in the console

## Signature / Usage

This example shows how you might create an identity-based policy that allows restoring RDS databases. This policy defines permissions for programmatic and console access.

### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "ec2:Describe*",
                "rds:CreateDBParameterGroup",
                "rds:CreateDBSnapshot",
                "rds:DeleteDBSnapshot",
                "rds:Describe*",
                "rds:DownloadDBLogFilePortion",
                "rds:List*",
                "rds:ModifyDBInstance",
                "rds:ModifyDBParameterGroup",
                "rds:ModifyOptionGroup",
                "rds:RebootDBInstance",
                "rds:RestoreDBInstanceFromDBSnapshot",
                "rds:RestoreDBInstanceToPointInTime"
            ],
            "Resource": "*"
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_rds_db-console.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_rds_db-console.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Caution: the policy uses wildcard actions (`ec2:Describe*`, `rds:Describe*`, `rds:List*`); it is an intentionally broad official example, so review the granted actions before use.
- Caution: the single statement allows write and delete actions (for example `rds:DeleteDBSnapshot`, `rds:ModifyDBInstance`, `rds:RebootDBInstance`) on `"Resource": "*"`; it is an intentionally broad official example, so scope it to the DB resources you intend to restore before real use.

## Related

- [access-management](./README.md)
- [Amazon RDS: Allows full RDS database access within a specific Region](./reference-policies-examples-rds-region.md)
- [Amazon RDS: Allows tag owners full access to RDS resources that they have tagged](./reference-policies-examples-rds-tag-owner.md)
- [Example IAM identity-based policies](./access-policies-examples.md)
