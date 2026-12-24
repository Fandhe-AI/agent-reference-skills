---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ds.html
---

# AWS Directory Service IAM actions, resources and condition keys (`ds`)

## Signature / Usage

Use `ds:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `ds` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/directoryservice/latest/admin-guide/IAM_Auth_Access_Overview.html (lines 78-87 of its Markdown twin https://docs.aws.amazon.com/directoryservice/latest/admin-guide/IAM_Auth_Access_Overview.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
   "Version":"2012-10-17",
   "Statement":[
      {
         "Effect":"Allow",
         "Action":"ds:Describe*",
         "Resource":"*"
      }
   ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `ds:AcceptSharedDirectory` | Grants permission to accept a directory sharing request that was sent from the directory owner account | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:AddIpRoutes` | Grants permission to add a CIDR address block to correctly route traffic to and from your Microsoft AD on Amazon Web Services | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:AddRegion` | Grants permission to add two domain controllers in the specified Region for the specified directory | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:AddTagsToResource` | Grants permission to add or overwrite one or more tags for the specified Amazon Directory Services directory | Tagging, Write | directory\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `ds:CancelSchemaExtension` | Grants permission to cancel an in-progress schema extension to a Microsoft AD directory | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:ConnectDirectory` | Grants permission to create an AD Connector to connect to an on-premises directory | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `ds:CreateAlias` | Grants permission to create an alias for a directory and assigns the alias to the directory | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:CreateComputer` | Grants permission to create a computer account in the specified directory, and joins the computer to the directory | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:CreateConditionalForwarder` | Grants permission to create a conditional forwarder associated with your AWS directory | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:CreateDirectory` | Grants permission to create a Simple AD directory | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `ds:CreateHybridAD` | Grants permission to create a Hybrid Managed AD directory | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `ds:CreateLogSubscription` | Grants permission to create a subscription to forward real time Directory Service domain controller security logs to the specified CloudWatch log group in your AWS account | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:CreateMicrosoftAD` | Grants permission to create a Microsoft AD in the AWS cloud | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `ds:CreateSnapshot` | Grants permission to create a snapshot of a Simple AD or Microsoft AD directory in the AWS cloud | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:CreateTrust` | Grants permission to initiate the creation of the AWS side of a trust relationship between a Microsoft AD in the AWS cloud and an external domain | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:DeleteADAssessment` | Grants permission to delete a directory assessment | Write | not listed | not listed |
| `ds:DeleteConditionalForwarder` | Grants permission to delete a conditional forwarder that has been set up for your AWS directory | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:DeleteDirectory` | Grants permission to delete an AWS Directory Service directory | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:DeleteLogSubscription` | Grants permission to delete the specified log subscription | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:DeleteSnapshot` | Grants permission to delete a directory snapshot | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:DeleteTrust` | Grants permission to delete an existing trust relationship between your Microsoft AD in the AWS cloud and an external domain | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:DeregisterCertificate` | Grants permission to delete from the system the certificate that was registered for a secured LDAP connection | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:DeregisterEventTopic` | Grants permission to remove the specified directory as a publisher to the specified SNS topic | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:DescribeADAssessment` | Grants permission to describe a directory assessment | Read | not listed | not listed |
| `ds:DescribeCAEnrollmentPolicy` | Grants permission to describe the ca enrollment status of a specified directory | Read | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:DescribeCertificate` | Grants permission to display information about the certificate registered for a secured LDAP connection | Read | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:DescribeClientAuthenticationSettings` | Grants permission to retrieve information about the type of client authentication for the specified directory, if the type is specified. If no type is specified, information about all client authentication types that are supported for the specified directory is retrieved. Currently, only SmartCard is supported | Read | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:DescribeConditionalForwarders` | Grants permission to obtain information about the conditional forwarders for this account | Read | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:DescribeDirectories` | Grants permission to obtain information about the directories that belong to this account | List | not listed | not listed |
| `ds:DescribeDirectoryDataAccess` | Grants permission to describe the Directory Service Data API status for the specified directory | Read | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:DescribeDomainControllers` | Grants permission to provide information about any domain controllers in your directory | Read | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:DescribeEventTopics` | Grants permission to obtain information about which SNS topics receive status messages from the specified directory | Read | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:DescribeHybridADUpdate` | Grants permission to describe the updates of a specified hybrid directory | Read | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:DescribeLDAPSSettings` | Grants permission to describe the status of LDAP security for the specified directory | Read | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:DescribeRegions` | Grants permission to provide information about the Regions that are configured for multi-Region replication | Read | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:DescribeSettings` | Grants permission to retrieve information about the configurable settings for the specified directory | Read | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:DescribeSharedDirectories` | Grants permission to return the shared directories in your account | Read | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:DescribeSnapshots` | Grants permission to obtain information about the directory snapshots that belong to this account | Read | not listed | not listed |
| `ds:DescribeTrusts` | Grants permission to obtain information about the trust relationships for this account | Read | not listed | not listed |
| `ds:DescribeUpdateDirectory` | Grants permission to describe the updates of a directory for a particular update type | Read | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:DisableCAEnrollmentPolicy` | Grants permission to disable the ca enrollment of a specified directory | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:DisableClientAuthentication` | Grants permission to disable alternative client authentication methods for the specified directory | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:DisableDirectoryDataAccess` | Grants permission to disable the Directory Service Data API for the specified directory | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:DisableLDAPS` | Grants permission to deactivate LDAP secure calls for the specified directory | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:DisableRadius` | Grants permission to disable multi-factor authentication (MFA) with the Remote Authentication Dial In User Service (RADIUS) server for an AD Connector directory | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:DisableSso` | Grants permission to disable single-sign on for a directory | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:EnableCAEnrollmentPolicy` | Grants permission to enable the ca enrollment of a specified directory | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:EnableClientAuthentication` | Grants permission to enable alternative client authentication methods for the specified directory | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:EnableDirectoryDataAccess` | Grants permission to enable the Directory Service Data API for the specified directory | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:EnableLDAPS` | Grants permission to activate the switch for the specific directory to always use LDAP secure calls | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:EnableRadius` | Grants permission to enable multi-factor authentication (MFA) with the Remote Authentication Dial In User Service (RADIUS) server for an AD Connector directory | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:EnableSso` | Grants permission to enable single-sign on for a directory | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:GetDirectoryLimits` | Grants permission to obtain directory limit information for the current region | Read | not listed | not listed |
| `ds:GetSnapshotLimits` | Grants permission to obtain the manual snapshot limits for a directory | Read | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:ListADAssessments` | Grants permission to list directory assessments | List | not listed | not listed |
| `ds:ListCertificates` | Grants permission to list all the certificates registered for a secured LDAP connection, for the specified directory | List | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:ListIpRoutes` | Grants permission to list the address blocks that you have added to a directory | Read | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:ListLogSubscriptions` | Grants permission to list the active log subscriptions for the AWS account | Read | not listed | not listed |
| `ds:ListSchemaExtensions` | Grants permission to list all schema extensions applied to a Microsoft AD Directory | List | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:ListTagsForResource` | Grants permission to list all tags on an Amazon Directory Services directory | Read | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:RegisterCertificate` | Grants permission to register a certificate for secured LDAP connection | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:RegisterEventTopic` | Grants permission to associate a directory with an SNS topic | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:RejectSharedDirectory` | Grants permission to reject a directory sharing request that was sent from the directory owner account | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:RemoveIpRoutes` | Grants permission to remove IP address blocks from a directory | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:RemoveRegion` | Grants permission to stop all replication and removes the domain controllers from the specified Region. You cannot remove the primary Region with this operation | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:RemoveTagsFromResource` | Grants permission to remove tags from an Amazon Directory Services directory | Tagging, Write | directory\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `ds:ResetUserPassword` | Grants permission to reset the password for any user in your AWS Managed Microsoft AD or Simple AD directory | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:RestoreFromSnapshot` | Grants permission to restore a directory using an existing directory snapshot | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:ShareDirectory` | Grants permission to share a specified directory in your AWS account (directory owner) with another AWS account (directory consumer). With this operation you can use your directory from any AWS account and from any Amazon VPC within an AWS Region | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:StartADAssessment` | Grants permission to start a directory assessment | Write | not listed | not listed |
| `ds:StartSchemaExtension` | Grants permission to apply a schema extension to a Microsoft AD directory | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:UnshareDirectory` | Grants permission to stop the directory sharing between the directory owner and consumer accounts | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:UpdateConditionalForwarder` | Grants permission to update a conditional forwarder that has been set up for your AWS directory | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:UpdateDirectorySetup` | Grants permission to update the directory for a particular update type | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:UpdateHybridAD` | Grants permission to update configurations for a specified hybrid directory | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:UpdateNumberOfDomainControllers` | Grants permission to add or remove domain controllers to or from the directory. Based on the difference between current value and new value (provided through this API call), domain controllers will be added or removed. It may take up to 45 minutes for any new domain controllers to become fully active once the requested number of domain controllers is updated. During this time, you cannot make another update request | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:UpdateRadius` | Grants permission to update the Remote Authentication Dial In User Service (RADIUS) server information for an AD Connector directory | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:UpdateSettings` | Grants permission to update the configurable settings for the specified directory | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:UpdateTrust` | Grants permission to update the trust that has been set up between your AWS Managed Microsoft AD directory and an on-premises Active Directory | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:VerifyTrust` | Grants permission to verify a trust relationship between your Microsoft AD in the AWS cloud and an external domain | Read | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:AccessDSData` | Grants permission to access directory data using the Directory Service Data API | Permissions management, Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:AuthorizeApplication` | Grants permission to authorize an application for your AWS Directory | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:CheckAlias` | Grants permission to verify that the alias is available for use | Read | not listed | not listed |
| `ds:CreateIdentityPoolDirectory` | Grants permission to create an IdentityPool Directory in the AWS cloud | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `ds:DisableRoleAccess` | Grants permission to disable AWS Management Console access for identity in your AWS Directory | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:EnableRoleAccess` | Grants permission to enable AWS Management Console access for identity in your AWS Directory | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:GetAuthorizedApplicationDetails` | Grants permission to retrieve the details of the authorized applications on a directory | Read | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:ListAuthorizedApplications` | Grants permission to obtain the AWS applications authorized for a directory | Read | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:UnauthorizeApplication` | Grants permission to unauthorize an application from your AWS Directory | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:UpdateAuthorizedApplication` | Grants permission to update an authorized application for your AWS Directory | Write | directory\* | `aws:ResourceTag/${TagKey}` |
| `ds:UpdateDirectory` | Grants permission to update the configurations like service account credentials or DNS server IP addresses for the specified directory | Write | directory\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `directory` | `arn:${Partition}:ds:${Region}:${Account}:directory/${DirectoryId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the value of the request to AWS DS | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the AWS DS Resource being acted upon | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AcceptSharedDirectory` | not listed | `ds:AcceptSharedDirectory` |
| `AddIpRoutes` | not listed | `ds:AddIpRoutes` |
| `AddRegion` | not listed | `ds:AddRegion` |
| `AddTagsToResource` | not listed | `ds:AddTagsToResource` |
| `CancelSchemaExtension` | not listed | `ds:CancelSchemaExtension` |
| `ConnectDirectory` | not listed | `ds:AddTagsToResource`, `ds:ConnectDirectory` |
| `CreateAlias` | not listed | `ds:CreateAlias` |
| `CreateComputer` | not listed | `ds:CreateComputer` |
| `CreateConditionalForwarder` | not listed | `ds:CreateConditionalForwarder` |
| `CreateDirectory` | not listed | `ds:AddTagsToResource`, `ds:CreateDirectory` |
| `CreateHybridAD` | not listed | `ds:AddTagsToResource`, `ds:CreateHybridAD` |
| `CreateLogSubscription` | not listed | `ds:CreateLogSubscription` |
| `CreateMicrosoftAD` | not listed | `ds:AddTagsToResource`, `ds:CreateMicrosoftAD` |
| `CreateSnapshot` | not listed | `ds:CreateSnapshot` |
| `CreateTrust` | not listed | `ds:CreateTrust` |
| `DeleteADAssessment` | not listed | `ds:DeleteADAssessment` |
| `DeleteConditionalForwarder` | not listed | `ds:DeleteConditionalForwarder` |
| `DeleteDirectory` | not listed | `ds:DeleteDirectory` |
| `DeleteLogSubscription` | not listed | `ds:DeleteLogSubscription` |
| `DeleteSnapshot` | not listed | `ds:DeleteSnapshot` |
| `DeleteTrust` | not listed | `ds:DeleteTrust` |
| `DeregisterCertificate` | not listed | `ds:DeregisterCertificate` |
| `DeregisterEventTopic` | not listed | `ds:DeregisterEventTopic` |
| `DescribeADAssessment` | not listed | `ds:DescribeADAssessment` |
| `DescribeCAEnrollmentPolicy` | not listed | `ds:DescribeCAEnrollmentPolicy` |
| `DescribeCertificate` | not listed | `ds:DescribeCertificate` |
| `DescribeClientAuthenticationSettings` | not listed | `ds:DescribeClientAuthenticationSettings` |
| `DescribeConditionalForwarders` | not listed | `ds:DescribeConditionalForwarders` |
| `DescribeDirectories` | not listed | `ds:DescribeDirectories` |
| `DescribeDirectoryDataAccess` | not listed | `ds:DescribeDirectoryDataAccess` |
| `DescribeDomainControllers` | not listed | `ds:DescribeDomainControllers` |
| `DescribeEventTopics` | not listed | `ds:DescribeEventTopics` |
| `DescribeHybridADUpdate` | not listed | `ds:DescribeHybridADUpdate` |
| `DescribeLDAPSSettings` | not listed | `ds:DescribeLDAPSSettings` |
| `DescribeRegions` | not listed | `ds:DescribeRegions` |
| `DescribeSettings` | not listed | `ds:DescribeSettings` |
| `DescribeSharedDirectories` | not listed | `ds:DescribeSharedDirectories` |
| `DescribeSnapshots` | not listed | `ds:DescribeSnapshots` |
| `DescribeTrusts` | not listed | `ds:DescribeTrusts` |
| `DescribeUpdateDirectory` | not listed | `ds:DescribeUpdateDirectory` |
| `DisableCAEnrollmentPolicy` | not listed | `ds:DisableCAEnrollmentPolicy` |
| `DisableClientAuthentication` | not listed | `ds:DisableClientAuthentication` |
| `DisableDirectoryDataAccess` | not listed | `ds:DisableDirectoryDataAccess` |
| `DisableLDAPS` | not listed | `ds:DisableLDAPS` |
| `DisableRadius` | not listed | `ds:DisableRadius` |
| `DisableSso` | not listed | `ds:DisableSso` |
| `EnableCAEnrollmentPolicy` | not listed | `ds:EnableCAEnrollmentPolicy` |
| `EnableClientAuthentication` | not listed | `ds:EnableClientAuthentication` |
| `EnableDirectoryDataAccess` | not listed | `ds:EnableDirectoryDataAccess` |
| `EnableLDAPS` | not listed | `ds:EnableLDAPS` |
| `EnableRadius` | not listed | `ds:EnableRadius` |
| `EnableSso` | not listed | `ds:EnableSso` |
| `GetDirectoryLimits` | not listed | `ds:GetDirectoryLimits` |
| `GetSnapshotLimits` | not listed | `ds:GetSnapshotLimits` |
| `ListADAssessments` | not listed | `ds:ListADAssessments` |
| `ListCertificates` | not listed | `ds:ListCertificates` |
| `ListIpRoutes` | not listed | `ds:ListIpRoutes` |
| `ListLogSubscriptions` | not listed | `ds:ListLogSubscriptions` |
| `ListSchemaExtensions` | not listed | `ds:ListSchemaExtensions` |
| `ListTagsForResource` | not listed | `ds:ListTagsForResource` |
| `RegisterCertificate` | not listed | `ds:RegisterCertificate` |
| `RegisterEventTopic` | not listed | `ds:RegisterEventTopic` |
| `RejectSharedDirectory` | not listed | `ds:RejectSharedDirectory` |
| `RemoveIpRoutes` | not listed | `ds:RemoveIpRoutes` |
| `RemoveRegion` | not listed | `ds:RemoveRegion` |
| `RemoveTagsFromResource` | not listed | `ds:RemoveTagsFromResource` |
| `ResetUserPassword` | not listed | `ds:ResetUserPassword` |
| `RestoreFromSnapshot` | not listed | `ds:RestoreFromSnapshot` |
| `ShareDirectory` | not listed | `ds:ShareDirectory` |
| `StartADAssessment` | not listed | `ds:StartADAssessment` |
| `StartSchemaExtension` | not listed | `ds:StartSchemaExtension` |
| `UnshareDirectory` | not listed | `ds:UnshareDirectory` |
| `UpdateConditionalForwarder` | not listed | `ds:UpdateConditionalForwarder` |
| `UpdateDirectorySetup` | not listed | `ds:UpdateDirectorySetup` |
| `UpdateHybridAD` | not listed | `ds:UpdateHybridAD` |
| `UpdateNumberOfDomainControllers` | not listed | `ds:UpdateNumberOfDomainControllers` |
| `UpdateRadius` | not listed | `ds:UpdateRadius` |
| `UpdateSettings` | not listed | `ds:UpdateSettings` |
| `UpdateTrust` | not listed | `ds:UpdateTrust` |
| `VerifyTrust` | not listed | `ds:VerifyTrust` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ds.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/directoryservice/latest/admin-guide/IAM_Auth_Access_Overview.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/directoryservice/latest/admin-guide/IAM_Auth_Access_Overview.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
