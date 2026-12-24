---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_timestream-influxdb.html
---

# Amazon Timestream InfluxDB IAM actions, resources and condition keys (`timestream-influxdb`)

## Signature / Usage

Use `timestream-influxdb:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `timestream-influxdb` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/timestream/latest/developerguide/timestream-for-influx-security-db-secrets.html (lines 120-148 of its Markdown twin https://docs.aws.amazon.com/timestream/latest/developerguide/timestream-for-influx-security-db-secrets.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 2 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "secretsmanager:DescribeSecret",
                "secretsmanager:GetSecretValue",
                "secretsmanager:PutSecretValue",
                "secretsmanager:UpdateSecretVersionStage"
            ],
            "Resource": "arn:aws:secretsmanager:us-east-2:111122223333:secret:MySecret"
        },
        {
            "Effect": "Allow",
            "Action": [
                "secretsmanager:GetRandomPassword"
            ],
            "Resource": "*"
        },
        {
            "Action": [
                "timestream-influxdb:GetDbInstance"
            ],
            "Resource": "arn:aws:timestream-influxdb:us-east-2:111122223333:db-instance/MyDbInstance",
            "Effect": "Allow"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `timestream-influxdb:CreateDbBackup` | Grants permission to create a Timestream InfluxDB Backup for a DbInstance or DbCluster | Write | db-backup\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `timestream-influxdb:CreateDbCluster` | Grants permission to create a new Timestream InfluxDB Cluster | Write | db-parameter-group | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `timestream-influxdb:CreateDbInstance` | Grants permission to create a new Timestream InfluxDB instance | Write | db-parameter-group | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `timestream-influxdb:CreateDbParameterGroup` | Grants permission to create a new Timestream InfluxDB parameter group | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `timestream-influxdb:DeleteDbBackup` | Grants permission to delete a Timestream InfluxDB backup | Write | db-backup\* | `aws:ResourceTag/${TagKey}` |
| `timestream-influxdb:DeleteDbCluster` | Grants permission to delete a Timestream InfluxDB Cluster | Write | db-cluster\* | `aws:ResourceTag/${TagKey}` |
| `timestream-influxdb:DeleteDbInstance` | Grants permission to delete a Timestream InfluxDB instance | Write | db-instance\* | `aws:ResourceTag/${TagKey}` |
| `timestream-influxdb:GetDbBackup` | Grants permission to get information about a Timestream InfluxDB Backup | Read | db-backup\* | `aws:ResourceTag/${TagKey}` |
| `timestream-influxdb:GetDbCluster` | Grants permission to get information about a Timestream InfluxDB Cluster | Read | db-cluster\* | `aws:ResourceTag/${TagKey}` |
| `timestream-influxdb:GetDbInstance` | Grants permission to get information about a Timestream InfluxDB instance | Read | db-instance\* | `aws:ResourceTag/${TagKey}` |
| `timestream-influxdb:GetDbParameterGroup` | Grants permission to get information about a Timestream InfluxDB parameter group | Read | db-parameter-group\* | `aws:ResourceTag/${TagKey}` |
| `timestream-influxdb:ListDbBackups` | Grants permission to list information about all Timestream InfluxDB backups in the account | List | not listed | not listed |
| `timestream-influxdb:ListDbClusters` | Grants permission to list information about all Timestream InfluxDB clusters in the account | List | not listed | not listed |
| `timestream-influxdb:ListDbInstances` | Grants permission to list information about all Timestream InfluxDB instances in the account | List | not listed | not listed |
| `timestream-influxdb:ListDbInstancesForCluster` | Grants permission to list information about all Timestream InfluxDB Instances belonging to a cluster | Read | db-cluster\* | `aws:ResourceTag/${TagKey}` |
| `timestream-influxdb:ListDbParameterGroups` | Grants permission to list information about all Timestream InfluxDB parameter groups | List | not listed | not listed |
| `timestream-influxdb:ListTagsForResource` | Grants permission to list tags for a Timestream InfluxDB resource | Read | db-backup, db-cluster, db-instance, db-parameter-group | `aws:ResourceTag/${TagKey}` |
| `timestream-influxdb:RebootDbCluster` | Grants permission to reboot a Timestream InfluxDB Cluster | Write | db-cluster\*, db-instance | `aws:ResourceTag/${TagKey}` |
| `timestream-influxdb:RebootDbInstance` | Grants permission to reboot a Timestream InfluxDB instance | Write | db-instance\* | `aws:ResourceTag/${TagKey}` |
| `timestream-influxdb:RestoreFromDbBackup` | Grants permission to restore from a Timestream InfluxDB backup | Write | db-backup\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `timestream-influxdb:RestoreMode` |
| `timestream-influxdb:TagResource` | Grants permission to tag a Timestream InfluxDB resource | Tagging, Write | db-backup, db-cluster, db-instance, db-parameter-group | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `timestream-influxdb:UntagResource` | Grants permission to untag a Timestream InfluxDB resource | Tagging, Write | db-backup, db-cluster, db-instance, db-parameter-group | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `timestream-influxdb:UpdateDbCluster` | Grants permission to update a Timestream InfluxDB Cluster | Write | db-cluster\*, db-parameter-group | `aws:ResourceTag/${TagKey}` |
| `timestream-influxdb:UpdateDbInstance` | Grants permission to update a Timestream InfluxDB instance | Write | db-instance\*, db-parameter-group | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `db-backup` | `arn:${Partition}:timestream-influxdb:${Region}:${Account}:db-backup/${DbBackupId}` | `aws:ResourceTag/${TagKey}` |
| `db-cluster` | `arn:${Partition}:timestream-influxdb:${Region}:${Account}:db-cluster/${DbClusterId}` | `aws:ResourceTag/${TagKey}` |
| `db-instance` | `arn:${Partition}:timestream-influxdb:${Region}:${Account}:db-instance/${DbInstanceIdentifier}` | `aws:ResourceTag/${TagKey}` |
| `db-parameter-group` | `arn:${Partition}:timestream-influxdb:${Region}:${Account}:db-parameter-group/${DbParameterGroupIdentifier}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a tag key and value pair that is allowed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by a tag key and value pair of a resource | String |
| `aws:TagKeys` | Filters access by a list of tag keys that are allowed in the request | ArrayOfString |
| `timestream-influxdb:RestoreMode` | Filters access by the restore mode specified in the request | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateDbBackup` | not listed | `timestream-influxdb:CreateDbBackup`, `timestream-influxdb:TagResource` |
| `CreateDbCluster` | not listed | `timestream-influxdb:CreateDbCluster`, `timestream-influxdb:CreateDbInstance`, `timestream-influxdb:CreateDbParameterGroup`, `timestream-influxdb:TagResource` |
| `CreateDbInstance` | not listed | `timestream-influxdb:CreateDbInstance`, `timestream-influxdb:TagResource` |
| `CreateDbParameterGroup` | not listed | `timestream-influxdb:CreateDbParameterGroup`, `timestream-influxdb:TagResource` |
| `DeleteDbBackup` | not listed | `timestream-influxdb:DeleteDbBackup` |
| `DeleteDbCluster` | not listed | `timestream-influxdb:DeleteDbCluster`, `timestream-influxdb:DeleteDbInstance` |
| `DeleteDbInstance` | not listed | `timestream-influxdb:DeleteDbInstance` |
| `GetDbBackup` | not listed | `timestream-influxdb:GetDbBackup` |
| `GetDbCluster` | not listed | `timestream-influxdb:GetDbCluster` |
| `GetDbInstance` | not listed | `timestream-influxdb:GetDbInstance` |
| `GetDbParameterGroup` | not listed | `timestream-influxdb:GetDbParameterGroup` |
| `ListDbBackups` | not listed | `timestream-influxdb:ListDbBackups` |
| `ListDbClusters` | not listed | `timestream-influxdb:ListDbClusters` |
| `ListDbInstances` | not listed | `timestream-influxdb:ListDbInstances` |
| `ListDbInstancesForCluster` | not listed | `timestream-influxdb:ListDbInstancesForCluster` |
| `ListDbParameterGroups` | not listed | `timestream-influxdb:ListDbParameterGroups` |
| `ListTagsForResource` | not listed | `timestream-influxdb:ListTagsForResource` |
| `RebootDbCluster` | not listed | `timestream-influxdb:RebootDbCluster`, `timestream-influxdb:RebootDbInstance` |
| `RebootDbInstance` | not listed | `timestream-influxdb:RebootDbInstance` |
| `RestoreFromDbBackup` | not listed | `timestream-influxdb:RestoreFromDbBackup` |
| `TagResource` | not listed | `timestream-influxdb:TagResource` |
| `UntagResource` | not listed | `timestream-influxdb:UntagResource` |
| `UpdateDbCluster` | not listed | `timestream-influxdb:UpdateDbCluster`, `timestream-influxdb:UpdateDbInstance` |
| `UpdateDbInstance` | not listed | `timestream-influxdb:UpdateDbInstance` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_timestream-influxdb.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/timestream/latest/developerguide/timestream-for-influx-security-db-secrets.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/timestream/latest/developerguide/timestream-for-influx-security-db-secrets.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 120-148 the Markdown twin wraps 2 placeholder values of the policy example in double curly braces (for example `{{MySecret}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
