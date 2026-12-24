---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_q.html
---

# Amazon Q IAM actions, resources and condition keys (`q`)

## Signature / Usage

Use `q:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `q` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/id-based-policy-examples-users.html (lines 235-245 of its Markdown twin https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/id-based-policy-examples-users.md, retrieved 2026-12-17, verbatim: a policy example from the service's own documentation):

```json
{
   "Version":"2012-10-17",
   "Statement": [
       {
         "Sid": "AllowAmazonQConsoleToCode",
         "Effect": "Allow",
         "Action": "q:GenerateCodeFromCommands",
         "Resource": "*"
       }
   ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `q:AssignSeats` | Grants permission to assign seats in the account's Kiro credit pool to users | Write | not listed | not listed |
| `q:AssociateConnectorResource` | Grants permission to associate an AWS resource with an Amazon Q connector | Write | not listed | not listed |
| `q:AssociateCrewAccess` | Grants permission to grant a user in the account's Kiro Profile access to a team Crew identity | Write | not listed | not listed |
| `q:AssociateEnterpriseManagementResource` | Grants permission to associate a Kiro enterprise management resource with a target | Write | not listed | not listed |
| `q:AssociateLoginDomain` | Grants permission to associate a login domain with an Amazon Q Developer Profile | Write | profile\* | `aws:ResourceTag/${TagKey}` |
| `q:BatchDescribeGroups` | Grants permission to describe multiple groups for an Amazon Q Developer Profile | Read | profile\* | `aws:ResourceTag/${TagKey}` |
| `q:BatchDescribeUsers` | Grants permission to describe multiple users for an Amazon Q Developer Profile | Read | profile\* | `aws:ResourceTag/${TagKey}` |
| `q:BatchGetGroups` | Grants permission to get multiple groups for an Amazon Q Developer Profile | Read | profile\* | `aws:ResourceTag/${TagKey}` |
| `q:BatchGetUsers` | Grants permission to get multiple users for an Amazon Q Developer Profile | Read | profile\* | `aws:ResourceTag/${TagKey}` |
| `q:CreateArtifact` | Grants permission to create an artifact with Amazon Q | Write | not listed | not listed |
| `q:CreateAssignment` | Grants permission to create a user or group assignment for an Amazon Q Developer Profile | Write | profile\* | `aws:ResourceTag/${TagKey}`, `identitystore:GroupId`, `identitystore:UserId` |
| `q:CreateAuthGrant` | Grants permission to create OAuth user in Amazon Q | Write | not listed | not listed |
| `q:CreateCrewApiKey` | Grants permission to create an API key for a team Crew identity | Write | not listed | not listed |
| `q:CreateCrewIdentity` | Grants permission to create a team Crew identity in the account's Kiro Profile | Write | not listed | not listed |
| `q:CreateEnterpriseManagementResource` | Grants permission to create a Kiro enterprise management resource | Write | not listed | not listed |
| `q:CreateOAuthAppConnection` | Grants permission to register an OAuth application in Amazon Q | Write | not listed | not listed |
| `q:CreatePlugin` | Grants permission to create and configure a third party plugin in Amazon Q | Write | plugin\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `q:CreatePrivateConnection` | Grants permission to create a Kiro private connection to a server in a VPC for a Kiro Profile | Write | profile\* | `aws:ResourceTag/${TagKey}` |
| `q:CreateScimAccessToken` | Grants permission to create a SCIM access token for an Amazon Q Developer Profile | Write | profile\* | `aws:ResourceTag/${TagKey}` |
| `q:CreateVpcConnection` | Grants permission to create a VPC connection for a Kiro Profile | Write | profile\* | `aws:ResourceTag/${TagKey}` |
| `q:DeleteAssignment` | Grants permission to delete a user or group assignment for an Amazon Q Developer Profile | Write | profile\* | `aws:ResourceTag/${TagKey}`, `identitystore:GroupId`, `identitystore:UserId` |
| `q:DeleteConversation` | Grants permission to delete a conversation with Amazon Q | Write | not listed | not listed |
| `q:DeleteCrewApiKey` | Grants permission to delete an API key of a team Crew identity | Write | not listed | not listed |
| `q:DeleteCrewIdentity` | Grants permission to delete a team Crew identity | Write | not listed | not listed |
| `q:DeleteEnterpriseManagementResource` | Grants permission to delete a Kiro enterprise management resource | Write | not listed | not listed |
| `q:DeleteEnterpriseManagementResourceDraft` | Grants permission to delete the draft of a Kiro enterprise management resource | Write | not listed | not listed |
| `q:DeleteEnterpriseManagementResourceFile` | Grants permission to delete a file from the draft of a Kiro enterprise management resource | Write | not listed | not listed |
| `q:DeleteOAuthAppConnection` | Grants permission to delete an OAuth application in Amazon Q | Write | not listed | not listed |
| `q:DeletePlugin` | Grants permission to delete a configured plugin in Amazon Q | Write | plugin\* | `aws:ResourceTag/${TagKey}` |
| `q:DeletePrivateConnection` | Grants permission to delete a Kiro private connection | Write | not listed | not listed |
| `q:DeleteScimAccessToken` | Grants permission to delete a SCIM access token for an Amazon Q Developer Profile | Write | profile\* | `aws:ResourceTag/${TagKey}` |
| `q:DeleteSeats` | Grants permission to remove unassigned seats from the account's Kiro credit pool | Write | not listed | not listed |
| `q:DeleteVpcConnection` | Grants permission to delete a Kiro VPC connection | Write | not listed | not listed |
| `q:DisassociateCrewAccess` | Grants permission to revoke a user's access to a team Crew identity | Write | not listed | not listed |
| `q:DisassociateEnterpriseManagementResource` | Grants permission to disassociate a Kiro enterprise management resource from a target | Write | not listed | not listed |
| `q:DisassociateLoginDomain` | Grants permission to disassociate a login domain from an Amazon Q Developer Profile | Write | profile\* | `aws:ResourceTag/${TagKey}` |
| `q:DiscoverVpc` | Grants permission to discover the VPC details that a VPC connection for a Kiro Profile can use | Write | profile\* | `aws:ResourceTag/${TagKey}` |
| `q:GenerateCodeFromCommands` | Grants permission to generate code from CLI commands in Amazon Q | Read | not listed | not listed |
| `q:GenerateCodeRecommendations` | Grants permission to generate code recommendations in Amazon Q | Read | not listed | not listed |
| `q:GetArtifact` | Grants permission to view an Amazon Q artifact | Read | not listed | not listed |
| `q:GetArtifactActionResult` | Grants permission to view results of an action in an Amazon Q artifact | Read | not listed | not listed |
| `q:GetConnector` | Grants permission to view information about a specific Amazon Q connector | Read | not listed | not listed |
| `q:GetConversation` | Grants permission to get individual messages associated with a specific conversation with Amazon Q | Read | not listed | not listed |
| `q:GetCrewIdentity` | Grants permission to get the details of a team Crew identity in the account's Kiro Profile | Read | not listed | not listed |
| `q:GetEffectiveEnterpriseManagementResource` | Grants permission to preview the combined policy and configuration that a subject would receive from a Kiro enterprise management resource | Read | not listed | not listed |
| `q:GetEnterpriseManagementResource` | Grants permission to get the details of a Kiro enterprise management resource | Read | not listed | not listed |
| `q:GetEnterpriseManagementResourceFile` | Grants permission to get a file of a Kiro enterprise management resource | Read | not listed | not listed |
| `q:GetIdentityMetadata` | Grants permission to Amazon Q to get the identity metadata | Read | not listed | not listed |
| `q:GetPaymentModelEligibility` | Grants permission to view the payment model and subscription options available to the account for Kiro | Read | not listed | not listed |
| `q:GetPlugin` | Grants permission to view information about a specific configured Amazon Q plugin | Read | plugin\* | `aws:ResourceTag/${TagKey}` |
| `q:GetPrivateConnection` | Grants permission to get the details of a Kiro private connection | Read | not listed | not listed |
| `q:GetPrivateConnectionOptions` | Grants permission to get the options for creating Kiro private connections, such as the supported Availability Zones and the connection limit | Read | not listed | not listed |
| `q:GetTroubleshootingResults` | Grants permission to get troubleshooting results with Amazon Q | Read | not listed | not listed |
| `q:GetVpcConnection` | Grants permission to get the details of a Kiro VPC connection | Read | not listed | not listed |
| `q:ListAssignments` | Grants permission to list the users and groups subscribed to a Kiro tier or assigned to the account's Kiro credit pool | List | not listed | not listed |
| `q:ListConversations` | Grants permission to list individual conversations associated with a specific Amazon Q user | Read | not listed | not listed |
| `q:ListCreditPurchases` | Grants permission to list the credit purchases for the account's Kiro credit pool | List | not listed | not listed |
| `q:ListCrewAccess` | Grants permission to list the users granted access to a team Crew identity | List | not listed | not listed |
| `q:ListCrewApiKeys` | Grants permission to list the API keys of a team Crew identity | List | not listed | not listed |
| `q:ListCrewIdentities` | Grants permission to list the team Crew identities in the account's Kiro Profile | List | not listed | not listed |
| `q:ListDashboardMetrics` | Grants permission to read metrics to populate Amazon Q dashboard | List | not listed | not listed |
| `q:ListEnterpriseManagementResourceFiles` | Grants permission to list the files of a Kiro enterprise management resource | List | not listed | not listed |
| `q:ListEnterpriseManagementResourceRevisions` | Grants permission to list the revisions of a Kiro enterprise management resource | List | not listed | not listed |
| `q:ListEnterpriseManagementResources` | Grants permission to list enterprise management resources | List | not listed | not listed |
| `q:ListGroups` | Grants permission to list groups for an Amazon Q Developer Profile | List | profile\* | `aws:ResourceTag/${TagKey}` |
| `q:ListLoginDomains` | Grants permission to list login domains for an Amazon Q Developer Profile | List | profile\* | `aws:ResourceTag/${TagKey}` |
| `q:ListPluginProviders` | Grants permission to list available plugins in Amazon Q | List | not listed | not listed |
| `q:ListPlugins` | Grants permission to list configured plugins in Amazon Q | List | plugin\* | `aws:ResourceTag/${TagKey}` |
| `q:ListPrivateConnections` | Grants permission to list Kiro private connections | List | not listed | not listed |
| `q:ListScimAccessTokens` | Grants permission to list SCIM access tokens for an Amazon Q Developer Profile | List | profile\* | `aws:ResourceTag/${TagKey}` |
| `q:ListTagsForResource` | Grants permission to list all tags associated with an Amazon Q resource | List | plugin | `aws:ResourceTag/${TagKey}` |
| `q:ListUsageLimits` | Grants permission to list the credit usage limits for the account's Kiro credit pool, groups, and users | List | not listed | not listed |
| `q:ListUsers` | Grants permission to list users for an Amazon Q Developer Profile | List | profile\* | `aws:ResourceTag/${TagKey}` |
| `q:ListVpcConnections` | Grants permission to list Kiro VPC connections | List | not listed | not listed |
| `q:PassRequest` | Grants permission to allow Amazon Q to perform actions on your behalf | Write | not listed | not listed |
| `q:PerformArtifactAction` | Grants permission to perform an action in an Amazon Q artifact | Write | not listed | not listed |
| `q:PublishEnterpriseManagementResource` | Grants permission to publish the draft of a Kiro enterprise management resource as a new revision | Write | not listed | not listed |
| `q:PurchaseCredits` | Grants permission to purchase credits for the account's Kiro credit pool | Write | not listed | not listed |
| `q:PutEnterpriseManagementResourceFiles` | Grants permission to write files to the draft of a Kiro enterprise management resource | Write | not listed | not listed |
| `q:RejectConnector` | Grants permission to reject a connection request for an Amazon Q connector | Write | not listed | not listed |
| `q:RestoreEnterpriseManagementResource` | Grants permission to restore an earlier revision of a Kiro enterprise management resource | Write | not listed | not listed |
| `q:RotateCrewApiKey` | Grants permission to issue a replacement API key for a team Crew identity | Write | not listed | not listed |
| `q:SendEvent` | Grants permission to trigger asynchronous Amazon Q actions | Write | not listed | not listed |
| `q:SendMessage` | Grants permission to send a message to Amazon Q | Write | not listed | not listed |
| `q:SetUsageLimit` | Grants permission to set or remove a credit usage limit for a Kiro credit pool, group, or user | Write | not listed | not listed |
| `q:StartConversation` | Grants permission to start a conversation with Amazon Q | Write | not listed | not listed |
| `q:StartTroubleshootingAnalysis` | Grants permission to start a troubleshooting analysis with Amazon Q | Write | not listed | not listed |
| `q:StartTroubleshootingResolutionExplanation` | Grants permission to start a troubleshooting resolution explanation with Amazon Q | Write | not listed | not listed |
| `q:TagResource` | Grants permission to associate tags with an Amazon Q resource | Tagging, Write | plugin, profile | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `q:UntagResource` | Grants permission to remove tags associated with an Amazon Q resource | Tagging, Write | plugin, profile | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `q:UpdateAssignment` | Grants permission to update a user or group assignment for an Amazon Q Developer Profile | Write | profile\* | `aws:ResourceTag/${TagKey}`, `identitystore:GroupId`, `identitystore:UserId` |
| `q:UpdateAuthGrant` | Grants permission to update OAuth user in Amazon Q | Write | not listed | not listed |
| `q:UpdateConversation` | Grants permission to update a conversation with Amazon Q | Write | not listed | not listed |
| `q:UpdateCrewIdentity` | Grants permission to update the description of a team Crew identity | Write | not listed | not listed |
| `q:UpdateCrewWorkloadIdentity` | Grants permission to link an IAM workload identity to a team Crew identity, or replace the one it has | Write | not listed | not listed |
| `q:UpdateEnterpriseManagementResource` | Grants permission to update the details of a Kiro enterprise management resource | Write | not listed | not listed |
| `q:UpdateOAuthAppConnection` | Grants permission to update an OAuth application in Amazon Q | Write | not listed | not listed |
| `q:UpdatePlugin` | Grants permission to update a third party plugin in Amazon Q | Write | plugin\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `q:UpdatePrivateConnectionCertificate` | Grants permission to replace the certificates that a Kiro private connection trusts | Write | not listed | not listed |
| `q:UpdateTroubleshootingCommandResult` | Grants permission to update a troubleshooting command result with Amazon Q | Write | not listed | not listed |
| `q:UsePlugin` | Grants permission to use Amazon Q plugins | Write | plugin\* | `aws:ResourceTag/${TagKey}` |
| `q:ValidateEnterpriseManagementResource` | Grants permission to validate the content of a Kiro enterprise management resource | Read | not listed | not listed |
| `q:VerifyOAuthAppConnection` | Grants permission to verify an OAuth application in Amazon Q | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `plugin` | `arn:${Partition}:qdeveloper:${Region}:${Account}:plugin/${Identifier}` | `aws:ResourceTag/${TagKey}` |
| `profile` | `arn:${Partition}:codewhisperer:${Region}:${Account}:profile/${Identifier}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the Amazon Q resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |
| `identitystore:GroupId` | Filters access by IAM Identity Center Group ID | ArrayOfString |
| `identitystore:UserId` | Filters access by IAM Identity Center User ID | ArrayOfString |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_q.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/id-based-policy-examples-users.html (retrieved 2026-12-17 as the Markdown twin https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/id-based-policy-examples-users.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
