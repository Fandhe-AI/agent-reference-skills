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
| `q:AssociateConnectorResource` | Grants permission to associate an AWS resource with an Amazon Q connector | Write | not listed | not listed |
| `q:AssociateLoginDomain` | Grants permission to associate a login domain with an Amazon Q Developer Profile | Write | profile\* | `aws:ResourceTag/${TagKey}` |
| `q:BatchDescribeGroups` | Grants permission to describe multiple groups for an Amazon Q Developer Profile | Read | profile\* | `aws:ResourceTag/${TagKey}` |
| `q:BatchDescribeUsers` | Grants permission to describe multiple users for an Amazon Q Developer Profile | Read | profile\* | `aws:ResourceTag/${TagKey}` |
| `q:BatchGetGroups` | Grants permission to get multiple groups for an Amazon Q Developer Profile | Read | profile\* | `aws:ResourceTag/${TagKey}` |
| `q:BatchGetUsers` | Grants permission to get multiple users for an Amazon Q Developer Profile | Read | profile\* | `aws:ResourceTag/${TagKey}` |
| `q:CreateArtifact` | Grants permission to create an artifact with Amazon Q | Write | not listed | not listed |
| `q:CreateAssignment` | Grants permission to create a user or group assignment for an Amazon Q Developer Profile | Write | profile\* | `aws:ResourceTag/${TagKey}`, `identitystore:GroupId`, `identitystore:UserId` |
| `q:CreateAuthGrant` | Grants permission to create OAuth user in Amazon Q | Write | not listed | not listed |
| `q:CreateOAuthAppConnection` | Grants permission to register an OAuth application in Amazon Q | Write | not listed | not listed |
| `q:CreatePlugin` | Grants permission to create and configure a third party plugin in Amazon Q | Write | plugin\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `q:CreateScimAccessToken` | Grants permission to create a SCIM access token for an Amazon Q Developer Profile | Write | profile\* | `aws:ResourceTag/${TagKey}` |
| `q:DeleteAssignment` | Grants permission to delete a user or group assignment for an Amazon Q Developer Profile | Write | profile\* | `aws:ResourceTag/${TagKey}`, `identitystore:GroupId`, `identitystore:UserId` |
| `q:DeleteConversation` | Grants permission to delete a conversation with Amazon Q | Write | not listed | not listed |
| `q:DeleteOAuthAppConnection` | Grants permission to delete an OAuth application in Amazon Q | Write | not listed | not listed |
| `q:DeletePlugin` | Grants permission to delete a configured plugin in Amazon Q | Write | plugin\* | `aws:ResourceTag/${TagKey}` |
| `q:DeleteScimAccessToken` | Grants permission to delete a SCIM access token for an Amazon Q Developer Profile | Write | profile\* | `aws:ResourceTag/${TagKey}` |
| `q:DisassociateLoginDomain` | Grants permission to disassociate a login domain from an Amazon Q Developer Profile | Write | profile\* | `aws:ResourceTag/${TagKey}` |
| `q:GenerateCodeFromCommands` | Grants permission to generate code from CLI commands in Amazon Q | Read | not listed | not listed |
| `q:GenerateCodeRecommendations` | Grants permission to generate code recommendations in Amazon Q | Read | not listed | not listed |
| `q:GetArtifact` | Grants permission to view an Amazon Q artifact | Read | not listed | not listed |
| `q:GetArtifactActionResult` | Grants permission to view results of an action in an Amazon Q artifact | Read | not listed | not listed |
| `q:GetConnector` | Grants permission to view information about a specific Amazon Q connector | Read | not listed | not listed |
| `q:GetConversation` | Grants permission to get individual messages associated with a specific conversation with Amazon Q | Read | not listed | not listed |
| `q:GetIdentityMetadata` | Grants permission to Amazon Q to get the identity metadata | Read | not listed | not listed |
| `q:GetPlugin` | Grants permission to view information about a specific configured Amazon Q plugin | Read | plugin\* | `aws:ResourceTag/${TagKey}` |
| `q:GetTroubleshootingResults` | Grants permission to get troubleshooting results with Amazon Q | Read | not listed | not listed |
| `q:ListConversations` | Grants permission to list individual conversations associated with a specific Amazon Q user | Read | not listed | not listed |
| `q:ListDashboardMetrics` | Grants permission to read metrics to populate Amazon Q dashboard | List | not listed | not listed |
| `q:ListGroups` | Grants permission to list groups for an Amazon Q Developer Profile | List | profile\* | `aws:ResourceTag/${TagKey}` |
| `q:ListLoginDomains` | Grants permission to list login domains for an Amazon Q Developer Profile | List | profile\* | `aws:ResourceTag/${TagKey}` |
| `q:ListPluginProviders` | Grants permission to list available plugins in Amazon Q | List | not listed | not listed |
| `q:ListPlugins` | Grants permission to list configured plugins in Amazon Q | List | plugin\* | `aws:ResourceTag/${TagKey}` |
| `q:ListScimAccessTokens` | Grants permission to list SCIM access tokens for an Amazon Q Developer Profile | List | profile\* | `aws:ResourceTag/${TagKey}` |
| `q:ListTagsForResource` | Grants permission to list all tags associated with an Amazon Q resource | List | plugin | `aws:ResourceTag/${TagKey}` |
| `q:ListUsers` | Grants permission to list users for an Amazon Q Developer Profile | List | profile\* | `aws:ResourceTag/${TagKey}` |
| `q:PassRequest` | Grants permission to allow Amazon Q to perform actions on your behalf | Write | not listed | not listed |
| `q:PerformArtifactAction` | Grants permission to perform an action in an Amazon Q artifact | Write | not listed | not listed |
| `q:RejectConnector` | Grants permission to reject a connection request for an Amazon Q connector | Write | not listed | not listed |
| `q:SendEvent` | Grants permission to trigger asynchronous Amazon Q actions | Write | not listed | not listed |
| `q:SendMessage` | Grants permission to send a message to Amazon Q | Write | not listed | not listed |
| `q:StartConversation` | Grants permission to start a conversation with Amazon Q | Write | not listed | not listed |
| `q:StartTroubleshootingAnalysis` | Grants permission to start a troubleshooting analysis with Amazon Q | Write | not listed | not listed |
| `q:StartTroubleshootingResolutionExplanation` | Grants permission to start a troubleshooting resolution explanation with Amazon Q | Write | not listed | not listed |
| `q:TagResource` | Grants permission to associate tags with an Amazon Q resource | Tagging, Write | plugin, profile | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `q:UntagResource` | Grants permission to remove tags associated with an Amazon Q resource | Tagging, Write | plugin, profile | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `q:UpdateAssignment` | Grants permission to update a user or group assignment for an Amazon Q Developer Profile | Write | profile\* | `aws:ResourceTag/${TagKey}`, `identitystore:GroupId`, `identitystore:UserId` |
| `q:UpdateAuthGrant` | Grants permission to update OAuth user in Amazon Q | Write | not listed | not listed |
| `q:UpdateConversation` | Grants permission to update a conversation with Amazon Q | Write | not listed | not listed |
| `q:UpdateOAuthAppConnection` | Grants permission to update an OAuth application in Amazon Q | Write | not listed | not listed |
| `q:UpdatePlugin` | Grants permission to update a third party plugin in Amazon Q | Write | plugin\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `q:UpdateTroubleshootingCommandResult` | Grants permission to update a troubleshooting command result with Amazon Q | Write | not listed | not listed |
| `q:UsePlugin` | Grants permission to use Amazon Q plugins | Write | plugin\* | `aws:ResourceTag/${TagKey}` |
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

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_q.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/id-based-policy-examples-users.html (retrieved 2026-12-17 as the Markdown twin https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/id-based-policy-examples-users.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
