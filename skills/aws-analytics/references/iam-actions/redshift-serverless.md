---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_redshift-serverless.html
---

# Amazon Redshift Serverless IAM actions, resources and condition keys (`redshift-serverless`)

## Signature / Usage

Use `redshift-serverless:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `redshift-serverless` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/redshift/latest/mgmt/serverless-express-permissions.html (lines 41-50 of its Markdown twin https://docs.aws.amazon.com/redshift/latest/mgmt/serverless-express-permissions.md, retrieved 2026-12-24, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 2 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": ["redshift-serverless:GetCredentials", "redshift-serverless:DbConnect"],
      "Resource": "arn:aws:redshift-serverless:us-east-1:123456789012:workgroup/express/express-default"
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `redshift-serverless:ConvertRecoveryPointToSnapshot` | Grants permission to convert a recovery point to a snapshot | Write | recoveryPoint\*, snapshot\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `redshift-serverless:CreateCustomDomainAssociation` | Grants permission to create a custom domain association in Amazon Redshift Serverless | Write | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `redshift-serverless:CreateEndpointAccess` | Grants permission to create an Amazon Redshift Serverless managed VPC endpoint | Write | endpointAccess\* | not listed |
| `redshift-serverless:CreateNamespace` | Grants permission to create an Amazon Redshift Serverless namespace | Write | namespace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `redshift-serverless:CreateReservation` | Grants permission to purchase a capacity reservation according to a specific reservation offering, for a specified number of RPUs | Write | not listed | not listed |
| `redshift-serverless:CreateRoleAssociation` | Grants permission to associate an IAM principal with an Amazon Redshift system-defined role on Amazon Redshift Serverless with express configuration | Write | expressConfiguration\* | `aws:ResourceTag/${TagKey}`, `redshift-serverless:roleType` |
| `redshift-serverless:CreateScheduledAction` | Grants permission to create a scheduled action for a specified Amazon Redshift Serverless namespace | Write | namespace\* | `aws:ResourceTag/${TagKey}` |
| `redshift-serverless:CreateSnapshot` | Grants permission to create a snapshot of all databases in a namespace | Write | namespace\*, snapshot\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `redshift-serverless:CreateSnapshotCopyConfiguration` | Grants permission to create a snapshot copy configuration for a specified Amazon Redshift Serverless namespace | Write | namespace\* | `aws:ResourceTag/${TagKey}` |
| `redshift-serverless:CreateUsageLimit` | Grants permission to create a usage limit for a specified Amazon Redshift Serverless usage type | Write | not listed | not listed |
| `redshift-serverless:CreateWorkgroup` | Grants permission to create a workgroup in Amazon Redshift Serverless | Write | workgroup\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `redshift-serverless:DeleteCustomDomainAssociation` | Grants permission to delete a custom domain association | Write | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `redshift-serverless:DeleteEndpointAccess` | Grants permission to delete an Amazon Redshift Serverless managed VPC endpoint | Write | endpointAccess\* | not listed |
| `redshift-serverless:DeleteNamespace` | Grants permission to delete a namespace from Amazon Redshift Serverless | Write | namespace\* | `aws:ResourceTag/${TagKey}` |
| `redshift-serverless:DeleteResourcePolicy` | Grants permission to delete the specified resource policy | Write | not listed | not listed |
| `redshift-serverless:DeleteRoleAssociation` | Grants permission to remove the association between an IAM principal and an Amazon Redshift system-defined role on Amazon Redshift Serverless with express configuration | Write | expressConfiguration\* | `aws:ResourceTag/${TagKey}`, `redshift-serverless:roleType` |
| `redshift-serverless:DeleteScheduledAction` | Grants permission to delete a scheduled action from Amazon Redshift Serverless | Write | not listed | not listed |
| `redshift-serverless:DeleteSnapshot` | Grants permission to delete a snapshot from Amazon Redshift Serverless | Write | snapshot\* | `aws:ResourceTag/${TagKey}` |
| `redshift-serverless:DeleteSnapshotCopyConfiguration` | Grants permission to delete a snapshot copy configuration for a Amazon Redshift Serverless namespace | Write | not listed | not listed |
| `redshift-serverless:DeleteUsageLimit` | Grants permission to delete a usage limit from Amazon Redshift Serverless | Write | not listed | not listed |
| `redshift-serverless:DeleteWorkgroup` | Grants permission to delete a workgroup | Write | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `redshift-serverless:GetCredentials` | Grants permission to get a database user name and temporary password with temporary authorization to log on to Amazon Redshift Serverless | Write | expressConfiguration, workgroup | `aws:ResourceTag/${TagKey}` |
| `redshift-serverless:GetCustomDomainAssociation` | Grants permission to get information about a specific custom domain association | Read | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `redshift-serverless:GetEndpointAccess` | Grants permission to create an Amazon Redshift Serverless managed VPC endpoint | Read | endpointAccess\* | not listed |
| `redshift-serverless:GetExpressConfiguration` | Grants permission to get the configuration of Amazon Redshift Serverless with express configuration | Read | not listed | not listed |
| `redshift-serverless:GetIdentityCenterAuthToken` | Grants permission to get an authorized token for Identity Center users to access Redshift Serverless workgroups | Read | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `redshift-serverless:GetManagedWorkgroup` | Grants permission to create a Amazon Redshift Managed Serverless workgroup with the specified configuration settings | Read | managed-workgroup\* | not listed |
| `redshift-serverless:GetNamespace` | Grants permission to get information about a namespace in Amazon Redshift Serverless | Read | namespace\* | `aws:ResourceTag/${TagKey}` |
| `redshift-serverless:GetRecoveryPoint` | Grants permission to get information about a recovery point | Read | recoveryPoint\* | `aws:ResourceTag/${TagKey}` |
| `redshift-serverless:GetReservation` | Grants permission to get a particular reservation object | Read | not listed | not listed |
| `redshift-serverless:GetReservationOffering` | Grants permission to get a particular reservation offering | Read | not listed | not listed |
| `redshift-serverless:GetResourcePolicy` | Grants permission to get a resource policy | Read | not listed | not listed |
| `redshift-serverless:GetScheduledAction` | Grants permission to get information about a specific scheduled action | Read | not listed | not listed |
| `redshift-serverless:GetSnapshot` | Grants permission to get information about a specific snapshot | Read | snapshot\* | `aws:ResourceTag/${TagKey}` |
| `redshift-serverless:GetTableRestoreStatus` | Grants permission to get table restore status about a specific snapshot | Read | not listed | not listed |
| `redshift-serverless:GetTrack` | Grants permission to get information about a track in Amazon Redshift Serverless | Read | not listed | not listed |
| `redshift-serverless:GetUsageLimit` | Grants permission to get information about a usage limit in Amazon Redshift Serverless | Read | not listed | not listed |
| `redshift-serverless:GetWorkgroup` | Grants permission to get information about a specific workgroup | Read | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `redshift-serverless:ListCustomDomainAssociations` | Grants permission to list custom domain associations in Amazon Redshift Serverless | List | not listed | not listed |
| `redshift-serverless:ListEndpointAccess` | Grants permission to list EndpointAccess objects and relevant information | List | endpointAccess\* | not listed |
| `redshift-serverless:ListManagedWorkgroups` | Grants permission to list managed workgroups in Amazon Redshift Serverless | List | not listed | not listed |
| `redshift-serverless:ListNamespaces` | Grants permission to list namespaces in Amazon Redshift Serverless | List | not listed | not listed |
| `redshift-serverless:ListRecoveryPoints` | Grants permission to list an array of recovery points | List | recoveryPoint\* | `aws:ResourceTag/${TagKey}` |
| `redshift-serverless:ListReservationOfferings` | Grants permission to list all available capacity reservation offerings | List | not listed | not listed |
| `redshift-serverless:ListReservations` | Grants permission to list all reservations | List | not listed | not listed |
| `redshift-serverless:ListRoleAssociations` | Grants permission to list the role associations on Amazon Redshift Serverless with express configuration | List | expressConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `redshift-serverless:ListScheduledActions` | Grants permission to list scheduled actions | List | not listed | not listed |
| `redshift-serverless:ListSnapshotCopyConfigurations` | Grants permission to list SnapshotCopyConfiguration objects and relevant information | List | namespace | `aws:ResourceTag/${TagKey}` |
| `redshift-serverless:ListSnapshots` | Grants permission to list snapshots | List | snapshot\* | `aws:ResourceTag/${TagKey}` |
| `redshift-serverless:ListTableRestoreStatus` | Grants permission to list table restore status | List | not listed | not listed |
| `redshift-serverless:ListTagsForResource` | Grants permission to list the tags assigned to a resource | List | expressConfiguration, namespace, workgroup | `aws:ResourceTag/${TagKey}` |
| `redshift-serverless:ListTracks` | Grants permission to list tracks available in Amazon Redshift Serverless | List | not listed | not listed |
| `redshift-serverless:ListUsageLimits` | Grants permission to list all usage limits within Amazon Redshift Serverless | List | not listed | not listed |
| `redshift-serverless:ListWorkgroups` | Grants permission to list workgroups in Amazon Redshift Serverless | List | not listed | not listed |
| `redshift-serverless:PutResourcePolicy` | Grants permission to create or update a resource policy | Write | not listed | not listed |
| `redshift-serverless:RestoreFromRecoveryPoint` | Grants permission to restore the data from a recovery point | Write | recoveryPoint\* | `aws:ResourceTag/${TagKey}` |
| `redshift-serverless:RestoreFromSnapshot` | Grants permission to restore a namespace from a snapshot | Write | snapshot\* | `aws:ResourceTag/${TagKey}` |
| `redshift-serverless:RestoreTableFromRecoveryPoint` | Grants permission to restore a table from a recovery point | Write | namespace\*, recoveryPoint\* | `aws:ResourceTag/${TagKey}` |
| `redshift-serverless:RestoreTableFromSnapshot` | Grants permission to restore a table from a snapshot | Write | namespace\*, snapshot\* | `aws:ResourceTag/${TagKey}` |
| `redshift-serverless:TagResource` | Grants permission to assign one or more tags to a resource | Tagging, Write | expressConfiguration, namespace, recoveryPoint, snapshot, workgroup | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `redshift-serverless:UntagResource` | Grants permission to remove a tag or set of tags from a resource | Tagging, Write | expressConfiguration, namespace, recoveryPoint, snapshot, workgroup | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `redshift-serverless:UpdateCustomDomainAssociation` | Grants permission to update a certificate associated with a custom domain | Write | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `redshift-serverless:UpdateEndpointAccess` | Grants permission to update an Amazon Redshift Serverless managed VPC endpoint | Write | endpointAccess\* | not listed |
| `redshift-serverless:UpdateExpressConfiguration` | Grants permission to update the configuration of Amazon Redshift Serverless with express configuration | Write | not listed | not listed |
| `redshift-serverless:UpdateLakehouseConfiguration` | Grants permission to manage Amazon Redshift federated permissions | Write | namespace\* | `aws:ResourceTag/${TagKey}` |
| `redshift-serverless:UpdateNamespace` | Grants permission to update a namespace with the specified configuration settings | Write | namespace\* | `aws:ResourceTag/${TagKey}` |
| `redshift-serverless:UpdateScheduledAction` | Grants permission to update a scheduled action | Write | not listed | not listed |
| `redshift-serverless:UpdateSnapshot` | Grants permission to update a snapshot | Write | snapshot\* | `aws:ResourceTag/${TagKey}` |
| `redshift-serverless:UpdateSnapshotCopyConfiguration` | Grants permission to update a snapshot copy configuration for a Amazon Redshift Serverless namespace | Write | not listed | not listed |
| `redshift-serverless:UpdateUsageLimit` | Grants permission to update a usage limit in Amazon Redshift Serverless | Write | not listed | not listed |
| `redshift-serverless:UpdateWorkgroup` | Grants permission to update an Amazon Redshift Serverless workgroup with the specified configuration settings | Write | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `redshift-serverless:DbConnect` | Grants permission to connect to Amazon Redshift Serverless with express configuration through the regional endpoint | Write | expressConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `redshift-serverless:DescribeOneTimeCredit` | Grants permission to see on the Amazon Redshift Serverless console the remaining number of free trial credits and their expiration date | Read | not listed | not listed |
| `redshift-serverless:ListAutonomicsDenylist` | Grants permission to list the resources that are denylisted from global autonomics decisions for a specified workgroup | Read | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `redshift-serverless:UpdateAutonomicsDenylist` | Grants permission to add or remove resources from the global autonomics denylist for a specified workgroup | Write | workgroup\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `endpointAccess` | `arn:${Partition}:redshift-serverless:${Region}:${Account}:managedvpcendpoint/${EndpointAccessId}` | not listed |
| `expressConfiguration` | `arn:${Partition}:redshift-serverless:${Region}:${Account}:workgroup/express/express-default` | `aws:ResourceTag/${TagKey}` |
| `managed-workgroup` | `arn:${Partition}:redshift-serverless:${Region}:${Account}:managed-workgroup/${ManagedWorkgroupName}` | not listed |
| `namespace` | `arn:${Partition}:redshift-serverless:${Region}:${Account}:namespace/${NamespaceId}` | `aws:ResourceTag/${TagKey}` |
| `recoveryPoint` | `arn:${Partition}:redshift-serverless:${Region}:${Account}:recoverypoint/${RecoveryPointId}` | `aws:ResourceTag/${TagKey}` |
| `snapshot` | `arn:${Partition}:redshift-serverless:${Region}:${Account}:snapshot/${SnapshotId}` | `aws:ResourceTag/${TagKey}` |
| `workgroup` | `arn:${Partition}:redshift-serverless:${Region}:${Account}:workgroup/${WorkgroupId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |
| `redshift-serverless:endpointAccessId` | Filters access by the endpoint access identifier | String |
| `redshift-serverless:managedWorkgroupName` | Filters access by the managed workgroup identifier | String |
| `redshift-serverless:namespaceId` | Filters access by the namespace identifier | String |
| `redshift-serverless:recoveryPointId` | Filters access by the recovery point identifier | String |
| `redshift-serverless:roleType` | Filters access by the system-defined role in a role association request | String |
| `redshift-serverless:snapshotId` | Filters access by the snapshot identifier | String |
| `redshift-serverless:tableRestoreRequestId` | Filters access by the table restore request identifier | String |
| `redshift-serverless:workgroupId` | Filters access by the workgroup identifier | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `ConvertRecoveryPointToSnapshot` | not listed | `redshift-serverless:ConvertRecoveryPointToSnapshot`, `redshift-serverless:TagResource` |
| `CreateCustomDomainAssociation` | not listed | `redshift-serverless:CreateCustomDomainAssociation` |
| `CreateEndpointAccess` | not listed | `redshift-serverless:CreateEndpointAccess` |
| `CreateNamespace` | not listed | `redshift-serverless:CreateNamespace`, `redshift-serverless:TagResource`, `iam:PassRole` |
| `CreateReservation` | not listed | `redshift-serverless:CreateReservation` |
| `CreateRoleAssociation` | not listed | `redshift-serverless:CreateRoleAssociation` |
| `CreateScheduledAction` | not listed | `redshift-serverless:CreateScheduledAction`, `redshift-serverless:CreateSnapshot`, `iam:PassRole` |
| `CreateSnapshot` | not listed | `redshift-serverless:CreateSnapshot`, `redshift-serverless:TagResource` |
| `CreateSnapshotCopyConfiguration` | not listed | `redshift-serverless:CreateSnapshotCopyConfiguration` |
| `CreateUsageLimit` | not listed | `redshift-serverless:CreateUsageLimit` |
| `CreateWorkgroup` | not listed | `redshift-serverless:CreateWorkgroup`, `redshift-serverless:TagResource` |
| `DeleteCustomDomainAssociation` | not listed | `redshift-serverless:DeleteCustomDomainAssociation` |
| `DeleteEndpointAccess` | not listed | `redshift-serverless:DeleteEndpointAccess` |
| `DeleteNamespace` | not listed | `redshift-serverless:DeleteNamespace` |
| `DeleteResourcePolicy` | not listed | `redshift-serverless:DeleteResourcePolicy` |
| `DeleteRoleAssociation` | not listed | `redshift-serverless:DeleteRoleAssociation` |
| `DeleteScheduledAction` | not listed | `redshift-serverless:DeleteScheduledAction` |
| `DeleteSnapshot` | not listed | `redshift-serverless:DeleteSnapshot` |
| `DeleteSnapshotCopyConfiguration` | not listed | `redshift-serverless:DeleteSnapshotCopyConfiguration` |
| `DeleteUsageLimit` | not listed | `redshift-serverless:DeleteUsageLimit` |
| `DeleteWorkgroup` | not listed | `redshift-serverless:DeleteWorkgroup` |
| `GetCredentials` | not listed | `redshift-serverless:GetCredentials` |
| `GetCustomDomainAssociation` | not listed | `redshift-serverless:GetCustomDomainAssociation` |
| `GetEndpointAccess` | not listed | `redshift-serverless:GetEndpointAccess` |
| `GetExpressConfiguration` | not listed | `redshift-serverless:GetExpressConfiguration` |
| `GetIdentityCenterAuthToken` | not listed | `redshift-serverless:GetIdentityCenterAuthToken` |
| `GetNamespace` | not listed | `redshift-serverless:GetNamespace` |
| `GetRecoveryPoint` | not listed | `redshift-serverless:GetRecoveryPoint` |
| `GetReservation` | not listed | `redshift-serverless:GetReservation` |
| `GetReservationOffering` | not listed | `redshift-serverless:GetReservationOffering` |
| `GetResourcePolicy` | not listed | `redshift-serverless:GetResourcePolicy` |
| `GetScheduledAction` | not listed | `redshift-serverless:GetScheduledAction` |
| `GetSnapshot` | not listed | `redshift-serverless:GetSnapshot` |
| `GetTableRestoreStatus` | not listed | `redshift-serverless:GetTableRestoreStatus` |
| `GetTrack` | not listed | `redshift-serverless:GetTrack` |
| `GetUsageLimit` | not listed | `redshift-serverless:GetUsageLimit` |
| `GetWorkgroup` | not listed | `redshift-serverless:GetWorkgroup` |
| `ListCustomDomainAssociations` | not listed | `redshift-serverless:ListCustomDomainAssociations` |
| `ListEndpointAccess` | not listed | `redshift-serverless:ListEndpointAccess` |
| `ListManagedWorkgroups` | not listed | `redshift-serverless:ListManagedWorkgroups` |
| `ListNamespaces` | not listed | `redshift-serverless:ListNamespaces` |
| `ListRecoveryPoints` | not listed | `redshift-serverless:ListRecoveryPoints` |
| `ListReservationOfferings` | not listed | `redshift-serverless:ListReservationOfferings` |
| `ListReservations` | not listed | `redshift-serverless:ListReservations` |
| `ListRoleAssociations` | not listed | `redshift-serverless:ListRoleAssociations` |
| `ListScheduledActions` | not listed | `redshift-serverless:ListScheduledActions` |
| `ListSnapshotCopyConfigurations` | not listed | `redshift-serverless:ListSnapshotCopyConfigurations` |
| `ListSnapshots` | not listed | `redshift-serverless:ListSnapshots` |
| `ListTableRestoreStatus` | not listed | `redshift-serverless:ListTableRestoreStatus` |
| `ListTagsForResource` | not listed | `redshift-serverless:ListTagsForResource` |
| `ListTracks` | not listed | `redshift-serverless:ListTracks` |
| `ListUsageLimits` | not listed | `redshift-serverless:ListUsageLimits` |
| `ListWorkgroups` | not listed | `redshift-serverless:ListWorkgroups` |
| `PutResourcePolicy` | not listed | `redshift-serverless:PutResourcePolicy` |
| `RestoreFromRecoveryPoint` | not listed | `redshift-serverless:RestoreFromRecoveryPoint` |
| `RestoreFromSnapshot` | not listed | `redshift-serverless:RestoreFromSnapshot` |
| `RestoreTableFromRecoveryPoint` | not listed | `redshift-serverless:RestoreTableFromRecoveryPoint` |
| `RestoreTableFromSnapshot` | not listed | `redshift-serverless:RestoreTableFromSnapshot` |
| `TagResource` | not listed | `redshift-serverless:TagResource` |
| `UntagResource` | not listed | `redshift-serverless:UntagResource` |
| `UpdateCustomDomainAssociation` | not listed | `redshift-serverless:UpdateCustomDomainAssociation` |
| `UpdateEndpointAccess` | not listed | `redshift-serverless:UpdateEndpointAccess` |
| `UpdateExpressConfiguration` | not listed | `redshift-serverless:UpdateExpressConfiguration` |
| `UpdateLakehouseConfiguration` | not listed | `redshift-serverless:UpdateLakehouseConfiguration`, `iam:PassRole`, `redshift:AssociateDataShareConsumer`, `redshift:DeregisterNamespace`, `redshift:RegisterNamespace` |
| `UpdateNamespace` | not listed | `redshift-serverless:UpdateNamespace`, `iam:PassRole` |
| `UpdateScheduledAction` | not listed | `redshift-serverless:CreateSnapshot`, `redshift-serverless:UpdateScheduledAction`, `iam:PassRole` |
| `UpdateSnapshot` | not listed | `redshift-serverless:UpdateSnapshot` |
| `UpdateSnapshotCopyConfiguration` | not listed | `redshift-serverless:UpdateSnapshotCopyConfiguration` |
| `UpdateUsageLimit` | not listed | `redshift-serverless:UpdateUsageLimit` |
| `UpdateWorkgroup` | not listed | `redshift-serverless:UpdateWorkgroup` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_redshift-serverless.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/redshift/latest/mgmt/serverless-express-permissions.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/redshift/latest/mgmt/serverless-express-permissions.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 41-50 the Markdown twin wraps 2 placeholder values of the policy example in double curly braces (for example `{{us-east-1}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
