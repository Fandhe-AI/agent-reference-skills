---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/gt_IAM.html
---

# Using IAM with global tables

## Signature / Usage

> [!IMPORTANT]
> This documentation is for version 2017.11.29 (Legacy) of global tables, which should be avoided for new global tables. Customers should use [Global Tables version 2019.11.21 (Current)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GlobalTables.html) when possible, as it provides greater flexibility, higher efficiency and consumes less write capacity than 2017.11.29 (Legacy).
> To determine which version you are using, see [Determining the version of a global table](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_versions.html#globaltables.DetermineVersion). To update existing global tables from version 2017.11.29 (Legacy) to version 2019.11.21 (Current), see [DynamoDB global tables versions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_versions.html).

When you create a global table for the first time, Amazon DynamoDB automatically creates an AWS Identity and Access Management (IAM) service-linked role for you. This role is named [``](https://console.aws.amazon.com/iam/home#/policies/arn:aws:iam::aws:policy/aws-service-role/DynamoDBReplicationServiceRolePolicy), and it allows DynamoDB to manage cross-Region replication for global tables on your behalf. Don't delete this service-linked role. If you do, then all of your global tables will no longer function.

For more information about service-linked roles, see [Using service-linked roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/using-service-linked-roles.html) in the *IAM User Guide*.

To create and maintain global tables in DynamoDB, you must have the `dynamodb:CreateGlobalTable` permission to access each of the following:
- The replica table that you want to add.
- Each existing replica that's already part of the global table.
- The global table itself.

To update the settings (`UpdateGlobalTableSettings`) for a global table in DynamoDB, you must have the `dynamodb:UpdateGlobalTableSettings`, `dynamodb:DescribeLimits`, `application-autoscaling:DeleteScalingPolicy`, and `application-autoscaling:DeregisterScalableTarget` permissions.

The `application-autoscaling:DeleteScalingPolicy` and `application-autoscaling:DeregisterScalableTarget` permissions are required when updating an existing scaling policy. This is so that the global tables service can remove the old scaling policy before attaching the new policy to the table or secondary index.

If you use an IAM policy to manage access to one replica table, you should apply an identical policy to all other replicas within that global table. This practice helps you maintain a consistent permissions model across all of the replica tables.

By using identical IAM policies on all replicas in a global table, you can also avoid granting unintended read and write access to your global table data. For example, consider a user who has access to only one replica in a global table. If that user can write to this replica, DynamoDB propagates the write to all of the other replica tables. In effect, the user can (indirectly) write to all of the other replicas in the global table. This scenario can be avoided by using consistent IAM policies on all of the replica tables.

### Example: Allow the CreateGlobalTable action

Before you can add a replica to a global table, you must have the `dynamodb:CreateGlobalTable` permission for the global table and for each of its replica tables.

The following IAM policy grants permissions to allow the `CreateGlobalTable` action on all tables.

#### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": ["dynamodb:CreateGlobalTable"],
            "Resource": "*"
        }
    ]
}
```

### Example: Allow the UpdateGlobalTableSettings, DescribeLimits, application-autoscaling:DeleteScalingPolicy, and application-autoscaling:DeregisterScalableTarget actions

To update the settings (`UpdateGlobalTableSettings`) for a global table in DynamoDB, you must have the `dynamodb:UpdateGlobalTableSettings`, `dynamodb:DescribeLimits`, `application-autoscaling:DeleteScalingPolicy`, and `application-autoscaling:DeregisterScalableTarget` permissions.

The following IAM policy grants permissions to allow the `UpdateGlobalTableSettings` action on all tables.

#### JSON

Adapted (not in the official docs): the action `dynamodb:UpdateGlobalTable` is replaced with `dynamodb:UpdateGlobalTableSettings`, the action that the `UpdateGlobalTableSettings` operation requires.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "dynamodb:UpdateGlobalTableSettings",
                "dynamodb:DescribeLimits",
                "application-autoscaling:DeleteScalingPolicy",
                "application-autoscaling:DeregisterScalableTarget"
            ],
            "Resource": "*"
        }
    ]
}
```

### Example: Allow the CreateGlobalTable action for a specific global table name with replicas allowed in certain regions only

The following IAM policy grants permissions to allow the `CreateGlobalTable` action to create a global table named `Customers` with replicas in two Regions.

#### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "dynamodb:CreateGlobalTable",
            "Resource": [
                "arn:aws:dynamodb::123456789012:global-table/Customers",
                "arn:aws:dynamodb:us-east-1:123456789012:table/Customers",
                "arn:aws:dynamodb:us-west-1:123456789012:table/Customers"
            ]
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/gt_IAM.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/gt_IAM.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Caution: the Markdown twin renders the service-linked role name in the first paragraph as an empty link text; the `globaltables-security` page of the `working-with-global-tables` category (retrieved 2026-12-02) names the replication service-linked role as `AWSServiceRoleForDynamoDBReplication`.
- Caution: both example policies that use `"Resource": "*"` apply to all tables; narrow the `Resource` element to specific tables and Regions for real use.
- Corrected from the official docs: the source says "`dynamodb:UpdateGlobalTable`"; the Service Authorization Reference (https://docs.aws.amazon.com/service-authorization/latest/reference/list_amazondynamodb.html, retrieved 2026-12-01) lists the action `dynamodb:UpdateGlobalTableSettings` for the `UpdateGlobalTableSettings` operation, as does the `iam-actions` category of this skill. This page uses `dynamodb:UpdateGlobalTableSettings` in the permission description, heading and example policy.
- Adapted (not in the official docs): in the `UpdateGlobalTableSettings` example policy, the action `dynamodb:UpdateGlobalTable` is replaced with `dynamodb:UpdateGlobalTableSettings`.
- This page describes version 2017.11.29 (Legacy) of global tables; the current version 2019.11.21 is described in the `working-with-global-tables` category of this skill.

## Related

- [Global tables: How it works](./globaltables-howitworks.md)
- [Creating a global table (Version 2017.11.29)](./globaltables-tutorial.md)
- [legacy-features](./README.md)
