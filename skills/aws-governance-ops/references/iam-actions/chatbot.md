---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_chatbot.html
---

# AWS Chatbot IAM actions, resources and condition keys (`chatbot`)

## Signature / Usage

Use `chatbot:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `chatbot` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/chatbot/latest/adminguide/security_iam_service-with-iam-id-based-policies.html (lines 84-116 of its Markdown twin https://docs.aws.amazon.com/chatbot/latest/adminguide/security_iam_service-with-iam-id-based-policies.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "AllChatbotPermissions",
            "Action": [
                "cloudwatch:Describe*",
                "cloudwatch:Get*",
                "cloudwatch:List*",
                "logs:Get*",
                "logs:List*",
                "logs:Describe*",
                "logs:TestMetricFilter",
                "logs:FilterLogEvents",
                "sns:Get*",
                "sns:List*"
            ],
            "Effect": "Allow",
            "Resource": "*"
        },
            {
            "Sid": "AllSlackPermissions",
            "Effect": "Allow",
            "Action": [
                "chatbot:Describe*",
                "chatbot:UpdateSlackChannelConfiguration",
                "chatbot:CreateSlackChannelConfiguration",
                "chatbot:DeleteSlackChannelConfiguration"
            ],
            "Resource": "*"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `chatbot:AssociateToConfiguration` | Grants permission to associate a resource with a configuration | Write | ChatbotConfiguration\*, custom-action\* | `aws:ResourceTag/${TagKey}` |
| `chatbot:CreateChimeWebhookConfiguration` | Grants permission to create an AWS Chatbot Chime Webhook Configuration | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `chatbot:CreateCustomAction` | Grants permission to create a custom action | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `chatbot:CreateMicrosoftTeamsChannelConfiguration` | Grants permission to create an AWS Chatbot Microsoft Teams Channel Configuration | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `chatbot:CreateSlackChannelConfiguration` | Grants permission to create an AWS Chatbot Slack Channel Configuration | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `chatbot:DeleteChimeWebhookConfiguration` | Grants permission to delete an AWS Chatbot Chime Webhook Configuration | Write | ChatbotConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `chatbot:DeleteCustomAction` | Grants permission to delete a custom action | Write | custom-action\* | `aws:ResourceTag/${TagKey}` |
| `chatbot:DeleteMicrosoftTeamsChannelConfiguration` | Grants permission to delete an AWS Chatbot Microsoft Teams Channel Configuration | Write | ChatbotConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `chatbot:DeleteMicrosoftTeamsConfiguredTeam` | Grants permission to delete the Microsoft Teams configured with AWS Chatbot in an AWS account | Write | not listed | not listed |
| `chatbot:DeleteMicrosoftTeamsUserIdentity` | Grants permission to delete an AWS Chatbot Microsoft Teams User Identity | Write | not listed | not listed |
| `chatbot:DeleteSlackChannelConfiguration` | Grants permission to delete an AWS Chatbot Slack Channel Configuration | Write | ChatbotConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `chatbot:DeleteSlackUserIdentity` | Grants permission to delete an AWS Chatbot Slack User Identity | Write | not listed | not listed |
| `chatbot:DeleteSlackWorkspaceAuthorization` | Grants permission to delete the Slack workspace authorization with AWS Chatbot, associated with an AWS account | Write | not listed | not listed |
| `chatbot:DescribeChimeWebhookConfigurations` | Grants permission to list all AWS Chatbot Chime Webhook Configurations in an AWS Account | Read | not listed | not listed |
| `chatbot:DescribeSlackChannelConfigurations` | Grants permission to list all AWS Chatbot Slack Channel Configurations in an AWS account | Read | not listed | not listed |
| `chatbot:DescribeSlackChannels` | Grants permission to list all public Slack channels in the Slack workspace connected to the AWS Account onboarded with AWS Chatbot service | Read | not listed | not listed |
| `chatbot:DescribeSlackUserIdentities` | Grants permission to describe AWS Chatbot Slack User Identities | Read | not listed | not listed |
| `chatbot:DescribeSlackWorkspaces` | Grants permission to list all authorized Slack workspaces connected to the AWS Account onboarded with AWS Chatbot service | Read | not listed | not listed |
| `chatbot:DisassociateFromConfiguration` | Grants permission to disassociate a resource from a configuration | Write | ChatbotConfiguration\*, custom-action\* | `aws:ResourceTag/${TagKey}` |
| `chatbot:GetAccountPreferences` | Grants permission to retrieve AWS Chatbot account preferences | Read | not listed | not listed |
| `chatbot:GetCustomAction` | Grants permission to get a custom action | Read | custom-action\* | `aws:ResourceTag/${TagKey}` |
| `chatbot:GetMicrosoftTeamsChannelConfiguration` | Grants permission to get a single AWS Chatbot Microsoft Teams Channel Configurations in an AWS account | Read | not listed | `aws:ResourceTag/${TagKey}` |
| `chatbot:GetMicrosoftTeamsOauthParameters` | Grants permission to generate OAuth parameters to request Microsoft Teams OAuth code to be used by the AWS Chatbot service | Read | not listed | not listed |
| `chatbot:GetSlackOauthParameters` | Grants permission to generate OAuth parameters to request Slack OAuth code to be used by the AWS Chatbot service | Read | not listed | not listed |
| `chatbot:ListAssociations` | Grants permission to list resources associated with a configuration | Read | ChatbotConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `chatbot:ListCustomActions` | Grants permission to list custom actions | List | not listed | not listed |
| `chatbot:ListMicrosoftTeamsChannelConfigurations` | Grants permission to list all AWS Chatbot Microsoft Teams Channel Configurations in an AWS account | Read | not listed | not listed |
| `chatbot:ListMicrosoftTeamsConfiguredTeams` | Grants permission to list all Microsoft Teams connected to the AWS Account onboarded with AWS Chatbot service | Read | not listed | not listed |
| `chatbot:ListMicrosoftTeamsUserIdentities` | Grants permission to describe AWS Chatbot Microsoft Teams User Identities | Read | not listed | not listed |
| `chatbot:ListTagsForResource` | Grants permission to List all tags associated with the AWS Chatbot Channel Configuration | Read | not listed | not listed |
| `chatbot:RedeemMicrosoftTeamsOauthCode` | Grants permission to redeem previously generated parameters with Microsoft APIs, to acquire OAuth tokens to be used by the AWS Chatbot service | Write | not listed | not listed |
| `chatbot:RedeemSlackOauthCode` | Grants permission to redeem previously generated parameters with Slack API, to acquire OAuth tokens to be used by the AWS Chatbot service | Write | not listed | not listed |
| `chatbot:TagResource` | Grants permission to create tags on AWS Chatbot Channel Configuration | Tagging, Write | ChatbotConfiguration, custom-action | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `chatbot:UntagResource` | Grants permission to remove tags on AWS Chatbot Channel Configuration | Tagging, Write | ChatbotConfiguration, custom-action | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `chatbot:UpdateAccountPreferences` | Grants permission to update AWS Chatbot account preferences | Write | not listed | not listed |
| `chatbot:UpdateChimeWebhookConfiguration` | Grants permission to update an AWS Chatbot Chime Webhook Configuration | Write | ChatbotConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `chatbot:UpdateCustomAction` | Grants permission to update a custom action | Write | custom-action\* | `aws:ResourceTag/${TagKey}` |
| `chatbot:UpdateMicrosoftTeamsChannelConfiguration` | Grants permission to update an AWS Chatbot Microsoft Teams Channel Configuration | Write | ChatbotConfiguration\* | `aws:ResourceTag/${TagKey}` |
| `chatbot:UpdateSlackChannelConfiguration` | Grants permission to update an AWS Chatbot Slack Channel Configuration | Write | ChatbotConfiguration\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `ChatbotConfiguration` | `arn:${Partition}:chatbot::${Account}:chat-configuration/${ConfigurationType}/${ChatbotConfigurationName}` | `aws:ResourceTag/${TagKey}` |
| `custom-action` | `arn:${Partition}:chatbot::${Account}:custom-action/${ActionName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateToConfiguration` | not listed | `chatbot:AssociateToConfiguration` |
| `CreateChimeWebhookConfiguration` | not listed | `chatbot:CreateChimeWebhookConfiguration`, `chatbot:TagResource`, `iam:PassRole` |
| `CreateCustomAction` | not listed | `chatbot:CreateCustomAction`, `chatbot:TagResource` |
| `CreateMicrosoftTeamsChannelConfiguration` | not listed | `chatbot:CreateMicrosoftTeamsChannelConfiguration`, `chatbot:TagResource`, `iam:PassRole` |
| `CreateSlackChannelConfiguration` | not listed | `chatbot:CreateSlackChannelConfiguration`, `chatbot:TagResource`, `iam:PassRole` |
| `DeleteChimeWebhookConfiguration` | not listed | `chatbot:DeleteChimeWebhookConfiguration` |
| `DeleteCustomAction` | not listed | `chatbot:DeleteCustomAction` |
| `DeleteMicrosoftTeamsChannelConfiguration` | not listed | `chatbot:DeleteMicrosoftTeamsChannelConfiguration` |
| `DeleteMicrosoftTeamsConfiguredTeam` | not listed | `chatbot:DeleteMicrosoftTeamsConfiguredTeam` |
| `DeleteMicrosoftTeamsUserIdentity` | not listed | `chatbot:DeleteMicrosoftTeamsUserIdentity` |
| `DeleteSlackChannelConfiguration` | not listed | `chatbot:DeleteSlackChannelConfiguration` |
| `DeleteSlackUserIdentity` | not listed | `chatbot:DeleteSlackUserIdentity` |
| `DeleteSlackWorkspaceAuthorization` | not listed | `chatbot:DeleteSlackWorkspaceAuthorization` |
| `DescribeChimeWebhookConfigurations` | not listed | `chatbot:DescribeChimeWebhookConfigurations` |
| `DescribeSlackChannelConfigurations` | not listed | `chatbot:DescribeSlackChannelConfigurations` |
| `DescribeSlackUserIdentities` | not listed | `chatbot:DescribeSlackUserIdentities` |
| `DescribeSlackWorkspaces` | not listed | `chatbot:DescribeSlackWorkspaces` |
| `DisassociateFromConfiguration` | not listed | `chatbot:DisassociateFromConfiguration` |
| `GetAccountPreferences` | not listed | `chatbot:GetAccountPreferences` |
| `GetCustomAction` | not listed | `chatbot:GetCustomAction` |
| `GetMicrosoftTeamsChannelConfiguration` | not listed | `chatbot:GetMicrosoftTeamsChannelConfiguration` |
| `ListAssociations` | not listed | `chatbot:ListAssociations` |
| `ListCustomActions` | not listed | `chatbot:ListCustomActions` |
| `ListMicrosoftTeamsChannelConfigurations` | not listed | `chatbot:ListMicrosoftTeamsChannelConfigurations` |
| `ListMicrosoftTeamsConfiguredTeams` | not listed | `chatbot:ListMicrosoftTeamsConfiguredTeams` |
| `ListMicrosoftTeamsUserIdentities` | not listed | `chatbot:ListMicrosoftTeamsUserIdentities` |
| `ListTagsForResource` | not listed | `chatbot:ListTagsForResource` |
| `TagResource` | not listed | `chatbot:TagResource` |
| `UntagResource` | not listed | `chatbot:UntagResource` |
| `UpdateAccountPreferences` | not listed | `chatbot:UpdateAccountPreferences` |
| `UpdateChimeWebhookConfiguration` | not listed | `chatbot:UpdateChimeWebhookConfiguration`, `iam:PassRole` |
| `UpdateCustomAction` | not listed | `chatbot:UpdateCustomAction` |
| `UpdateMicrosoftTeamsChannelConfiguration` | not listed | `chatbot:UpdateMicrosoftTeamsChannelConfiguration`, `iam:PassRole` |
| `UpdateSlackChannelConfiguration` | not listed | `chatbot:UpdateSlackChannelConfiguration`, `iam:PassRole` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_chatbot.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/chatbot/latest/adminguide/security_iam_service-with-iam-id-based-policies.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/chatbot/latest/adminguide/security_iam_service-with-iam-id-based-policies.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
