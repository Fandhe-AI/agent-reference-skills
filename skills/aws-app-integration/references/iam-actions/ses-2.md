---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pinpoint-email.html
---

# Amazon Pinpoint Email Service / Amazon SES / Amazon Simple Email Service - Mail Manager / Amazon Simple Email Service v2 IAM actions, resources and condition keys (`ses`) (part 2/2)

## Signature / Usage

Use `ses:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `ses` from the Service Authorization Reference. This prefix is split into 2 pages; each page continues the tables of the previous one.

Snippet taken from https://docs.aws.amazon.com/ses/latest/dg/control-user-access.html (lines 172-184 of its Markdown twin https://docs.aws.amazon.com/ses/latest/dg/control-user-access.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
  "Version":"2012-10-17",
  "Statement":[
    {
      "Effect":"Allow",
      "Action":[
        "ses:SendEmail",
        "ses:SendRawEmail"
      ],
      "Resource":"*"
    }
  ]
}
```

## Options / Props

### Actions (continued)

#### Amazon Simple Email Service v2 (`list_sesv2`) (continued)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sesv2.html

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `ses:UpdateReputationEntityPolicy` | Grants permission to assign a reputation policy | Write | reputation-policy\*, tenant\* | `aws:ResourceTag/${TagKey}`, `ses:ApiVersion` |
| `ses:ApplyTrackingConfigurationOverrides` | Grants permission to apply tracking configuration overrides when sending email | Permissions management, Write | not listed | `ses:ClickTrackingEnabled`, `ses:OpenTrackingEnabled` |
| `ses:ReplicateEmailIdentityDkimSigningKey` | Grants permission to replicate email identity DKIM signing key | Permissions management, Write | identity\* | `aws:ResourceTag/${TagKey}`, `ses:ReplicaRegion` |

### Resource types

#### Amazon Pinpoint Email Service (`list_pinpoint-email`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pinpoint-email.html

| Resource type | ARN | Condition keys |
|---|---|---|
| `configuration-set` | `arn:${Partition}:ses:${Region}:${Account}:configuration-set/${ConfigurationSetName}` | `aws:ResourceTag/${TagKey}` |
| `dedicated-ip-pool` | `arn:${Partition}:ses:${Region}:${Account}:dedicated-ip-pool/${DedicatedIPPool}` | `aws:ResourceTag/${TagKey}` |
| `deliverability-test-report` | `arn:${Partition}:ses:${Region}:${Account}:deliverability-test-report/${ReportId}` | `aws:ResourceTag/${TagKey}` |
| `identity` | `arn:${Partition}:ses:${Region}:${Account}:identity/${IdentityName}` | `aws:ResourceTag/${TagKey}` |

#### Amazon SES (`list_ses`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ses.html

| Resource type | ARN | Condition keys |
|---|---|---|
| `configuration-set` | `arn:${Partition}:ses:${Region}:${Account}:configuration-set/${ConfigurationSetName}` | not listed |
| `custom-verification-email-template` | `arn:${Partition}:ses:${Region}:${Account}:custom-verification-email-template/${TemplateName}` | not listed |
| `identity` | `arn:${Partition}:ses:${Region}:${Account}:identity/${IdentityName}` | not listed |
| `template` | `arn:${Partition}:ses:${Region}:${Account}:template/${TemplateName}` | not listed |

#### Amazon Simple Email Service - Mail Manager (`list_mailmanager`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_mailmanager.html

| Resource type | ARN | Condition keys |
|---|---|---|
| `addon-instance` | `arn:${Partition}:ses:${Region}:${Account}:addon-instance/${AddonInstanceId}` | `aws:ResourceTag/${TagKey}` |
| `addon-subscription` | `arn:${Partition}:ses:${Region}:${Account}:addon-subscription/${AddonSubscriptionId}` | `aws:ResourceTag/${TagKey}` |
| `mailmanager-address-list` | `arn:${Partition}:ses:${Region}:${Account}:mailmanager-address-list/${AddressListId}` | `aws:ResourceTag/${TagKey}` |
| `mailmanager-archive` | `arn:${Partition}:ses:${Region}:${Account}:mailmanager-archive/${ArchiveId}` | `aws:ResourceTag/${TagKey}` |
| `mailmanager-ingress-point` | `arn:${Partition}:ses:${Region}:${Account}:mailmanager-ingress-point/${IngressPointId}` | `aws:ResourceTag/${TagKey}`, `ses:MailManagerIngressPointType` |
| `mailmanager-rule-set` | `arn:${Partition}:ses:${Region}:${Account}:mailmanager-rule-set/${RuleSetId}` | `aws:ResourceTag/${TagKey}` |
| `mailmanager-smtp-relay` | `arn:${Partition}:ses:${Region}:${Account}:mailmanager-smtp-relay/${RelayId}` | `aws:ResourceTag/${TagKey}` |
| `mailmanager-traffic-policy` | `arn:${Partition}:ses:${Region}:${Account}:mailmanager-traffic-policy/${TrafficPolicyId}` | `aws:ResourceTag/${TagKey}` |

#### Amazon Simple Email Service v2 (`list_sesv2`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sesv2.html

| Resource type | ARN | Condition keys |
|---|---|---|
| `configuration-set` | `arn:${Partition}:ses:${Region}:${Account}:configuration-set/${ConfigurationSetName}` | `aws:ResourceTag/${TagKey}` |
| `contact-list` | `arn:${Partition}:ses:${Region}:${Account}:contact-list/${ContactListName}` | `aws:ResourceTag/${TagKey}` |
| `custom-verification-email-template` | `arn:${Partition}:ses:${Region}:${Account}:custom-verification-email-template/${TemplateName}` | `aws:ResourceTag/${TagKey}` |
| `dedicated-ip-pool` | `arn:${Partition}:ses:${Region}:${Account}:dedicated-ip-pool/${DedicatedIPPool}` | `aws:ResourceTag/${TagKey}` |
| `deliverability-test-report` | `arn:${Partition}:ses:${Region}:${Account}:deliverability-test-report/${ReportId}` | `aws:ResourceTag/${TagKey}` |
| `export-job` | `arn:${Partition}:ses:${Region}:${Account}:export-job/${ExportJobId}` | not listed |
| `identity` | `arn:${Partition}:ses:${Region}:${Account}:identity/${IdentityName}` | `aws:ResourceTag/${TagKey}` |
| `import-job` | `arn:${Partition}:ses:${Region}:${Account}:import-job/${ImportJobId}` | not listed |
| `mailmanager-archive` | `arn:${Partition}:ses:${Region}:${Account}:mailmanager-archive/${ArchiveId}` | `aws:ResourceTag/${TagKey}` |
| `multi-region-endpoint` | `arn:${Partition}:ses:${Region}:${Account}:multi-region-endpoint/${EndpointName}` | `aws:ResourceTag/${TagKey}` |
| `reputation-policy` | `arn:${Partition}:ses:${Region}:aws:reputation-policy/${ReputationPolicyName}` | not listed |
| `template` | `arn:${Partition}:ses:${Region}:${Account}:template/${TemplateName}` | `aws:ResourceTag/${TagKey}` |
| `tenant` | `arn:${Partition}:ses:${Region}:${Account}:tenant/${TenantName}/${TenantId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

#### Amazon Pinpoint Email Service (`list_pinpoint-email`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pinpoint-email.html

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters actions based on the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters actions based on tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters actions based on the presence of tag keys in the request | ArrayOfString |
| `ses:ApiVersion` | Filters actions based on the SES API version | String |
| `ses:FeedbackAddress` | Filters actions based on the "Return-Path" address, which specifies where bounces and complaints are sent by email feedback forwarding | String |
| `ses:FromAddress` | Filters actions based on the "From" address of a message | String |
| `ses:FromDisplayName` | Filters actions based on the "From" address that is used as the display name of a message | String |
| `ses:Recipients` | Filters actions based on the recipient addresses of a message, which include the "To", "CC", and "BCC" addresses | ArrayOfString |

#### Amazon SES (`list_ses`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ses.html

| Condition key | Description | Type |
|---|---|---|
| `ses:ApiVersion` | Filters actions based on the SES API version | String |
| `ses:FeedbackAddress` | Filters actions based on the "Return-Path" address, which specifies where bounces and complaints are sent by email feedback forwarding | String |
| `ses:FromAddress` | Filters actions based on the "From" address of a message | String |
| `ses:FromDisplayName` | Filters actions based on the "From" address that is used as the display name of a message | String |
| `ses:Recipients` | Filters actions based on the recipient addresses of a message, which include the "To", "CC", and "BCC" addresses | ArrayOfString |

#### Amazon Simple Email Service - Mail Manager (`list_mailmanager`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_mailmanager.html

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |
| `ses:AddonSubscriptionArn` | Filters access by SES Addon Subscription ARN | ARN |
| `ses:MailManagerIngressPointType` | Filters access by SES Mail Manager ingress point type, for example OPEN or AUTH | String |
| `ses:MailManagerRuleSetArn` | Filters access by SES Mail Manager rule set ARN | ARN |
| `ses:MailManagerTrafficPolicyArn` | Filters access by SES Mail Manager traffic policy ARN | ARN |

#### Amazon Simple Email Service v2 (`list_sesv2`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sesv2.html

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |
| `ses:ApiVersion` | Filters access by the SES API version | String |
| `ses:ClickTrackingEnabled` | Filters access by the click tracking override value specified in configuration overrides | String |
| `ses:ConfigurationSetOptions` | Filters access by the configuration set options included in the request | ArrayOfString |
| `ses:ExportSourceType` | Filters access by the export source type | String |
| `ses:FeedbackAddress` | Filters access by the "Return-Path" address, which specifies where bounces and complaints are sent by email feedback forwarding | String |
| `ses:FromAddress` | Filters access by the "From" address of a message | String |
| `ses:FromDisplayName` | Filters access by the "From" address that is used as the display name of a message | String |
| `ses:MultiRegionEndpointId` | Filters access by the multi-region endpoint ID that is used to send email | String |
| `ses:OpenTrackingEnabled` | Filters access by the open tracking override value specified in configuration overrides | String |
| `ses:Recipients` | Filters access by the recipient addresses of a message, which include the "To", "CC", and "BCC" addresses | ArrayOfString |
| `ses:ReplicaRegion` | Filters access by the replica regions for Replicating domain DKIM signing key | ArrayOfString |
| `ses:TenantName` | Filters access by the tenant name that is used to send email | String |

### API operations and the actions they authorize

#### Amazon Pinpoint Email Service (`list_pinpoint-email`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pinpoint-email.html

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateConfigurationSet` | not listed | `ses:CreateConfigurationSet`, `ses:TagResource` (differs by API; see Notes) |
| `CreateConfigurationSetEventDestination` | not listed | `ses:CreateConfigurationSetEventDestination`, `iam:PassRole` |
| `CreateDedicatedIpPool` | not listed | `ses:CreateDedicatedIpPool`, `ses:TagResource` |
| `CreateDeliverabilityTestReport` | not listed | `ses:CreateDeliverabilityTestReport`, `ses:TagResource` |
| `CreateEmailIdentity` | not listed | `ses:CreateEmailIdentity`, `ses:TagResource` |
| `DeleteConfigurationSet` | not listed | `ses:DeleteConfigurationSet` |
| `DeleteConfigurationSetEventDestination` | not listed | `ses:DeleteConfigurationSetEventDestination` |
| `DeleteDedicatedIpPool` | not listed | `ses:DeleteDedicatedIpPool` |
| `DeleteEmailIdentity` | not listed | `ses:DeleteEmailIdentity` |
| `GetAccount` | not listed | `ses:GetAccount` |
| `GetBlacklistReports` | not listed | `ses:GetBlacklistReports` |
| `GetConfigurationSet` | not listed | `ses:GetConfigurationSet` |
| `GetConfigurationSetEventDestinations` | not listed | `ses:GetConfigurationSetEventDestinations` |
| `GetDedicatedIp` | not listed | `ses:GetDedicatedIp` |
| `GetDedicatedIps` | not listed | `ses:GetDedicatedIps` |
| `GetDeliverabilityDashboardOptions` | not listed | `ses:GetDeliverabilityDashboardOptions` |
| `GetDeliverabilityTestReport` | not listed | `ses:GetDeliverabilityTestReport` |
| `GetDomainDeliverabilityCampaign` | not listed | `ses:GetDomainDeliverabilityCampaign` |
| `GetDomainStatisticsReport` | not listed | `ses:GetDomainStatisticsReport` |
| `GetEmailIdentity` | not listed | `ses:GetEmailIdentity` |
| `ListConfigurationSets` | not listed | `ses:ListConfigurationSets` |
| `ListDedicatedIpPools` | not listed | `ses:ListDedicatedIpPools` |
| `ListDeliverabilityTestReports` | not listed | `ses:ListDeliverabilityTestReports` |
| `ListDomainDeliverabilityCampaigns` | not listed | `ses:ListDomainDeliverabilityCampaigns` |
| `ListEmailIdentities` | not listed | `ses:ListEmailIdentities` |
| `ListTagsForResource` | not listed | `ses:ListTagsForResource` |
| `PutAccountDedicatedIpWarmupAttributes` | not listed | `ses:PutAccountDedicatedIpWarmupAttributes` |
| `PutAccountSendingAttributes` | not listed | `ses:PutAccountSendingAttributes` |
| `PutConfigurationSetDeliveryOptions` | not listed | `ses:PutConfigurationSetDeliveryOptions` |
| `PutConfigurationSetReputationOptions` | not listed | `ses:PutConfigurationSetReputationOptions` |
| `PutConfigurationSetSendingOptions` | not listed | `ses:PutConfigurationSetSendingOptions` |
| `PutConfigurationSetTrackingOptions` | not listed | `ses:PutConfigurationSetTrackingOptions` |
| `PutDedicatedIpInPool` | not listed | `ses:PutDedicatedIpInPool` |
| `PutDedicatedIpWarmupAttributes` | not listed | `ses:PutDedicatedIpWarmupAttributes` |
| `PutDeliverabilityDashboardOption` | not listed | `ses:PutDeliverabilityDashboardOption` |
| `PutEmailIdentityDkimAttributes` | not listed | `ses:PutEmailIdentityDkimAttributes` |
| `PutEmailIdentityFeedbackAttributes` | not listed | `ses:PutEmailIdentityFeedbackAttributes` |
| `PutEmailIdentityMailFromAttributes` | not listed | `ses:PutEmailIdentityMailFromAttributes` |
| `SendEmail` | not listed | `ses:SendEmail`, `ses:SendRawEmail`, `ses:SendTemplatedEmail` (differs by API; see Notes) |
| `TagResource` | not listed | `ses:TagResource` |
| `UntagResource` | not listed | `ses:UntagResource` |
| `UpdateConfigurationSetEventDestination` | not listed | `ses:UpdateConfigurationSetEventDestination`, `iam:PassRole` |

#### Amazon SES (`list_ses`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ses.html

| Operation | SDK client | IAM actions |
|---|---|---|
| `CloneReceiptRuleSet` | not listed | `ses:CloneReceiptRuleSet` |
| `CreateConfigurationSet` | not listed | `ses:CreateConfigurationSet`, `ses:TagResource` (differs by API; see Notes) |
| `CreateConfigurationSetEventDestination` | not listed | `ses:CreateConfigurationSetEventDestination`, `iam:PassRole` |
| `CreateConfigurationSetTrackingOptions` | not listed | `ses:CreateConfigurationSetTrackingOptions` |
| `CreateCustomVerificationEmailTemplate` | not listed | `ses:CreateCustomVerificationEmailTemplate`, `ses:TagResource` (differs by API; see Notes) |
| `CreateReceiptFilter` | not listed | `ses:CreateReceiptFilter` |
| `CreateReceiptRule` | not listed | `ses:CreateReceiptRule`, `iam:PassRole` |
| `CreateReceiptRuleSet` | not listed | `ses:CreateReceiptRuleSet` |
| `CreateTemplate` | not listed | `ses:CreateTemplate` |
| `DeleteConfigurationSet` | not listed | `ses:DeleteConfigurationSet` |
| `DeleteConfigurationSetEventDestination` | not listed | `ses:DeleteConfigurationSetEventDestination` |
| `DeleteConfigurationSetTrackingOptions` | not listed | `ses:DeleteConfigurationSetTrackingOptions` |
| `DeleteCustomVerificationEmailTemplate` | not listed | `ses:DeleteCustomVerificationEmailTemplate` |
| `DeleteIdentity` | not listed | `ses:DeleteIdentity` |
| `DeleteIdentityPolicy` | not listed | `ses:DeleteIdentityPolicy` |
| `DeleteReceiptFilter` | not listed | `ses:DeleteReceiptFilter` |
| `DeleteReceiptRule` | not listed | `ses:DeleteReceiptRule` |
| `DeleteReceiptRuleSet` | not listed | `ses:DeleteReceiptRuleSet` |
| `DeleteTemplate` | not listed | `ses:DeleteTemplate` |
| `DeleteVerifiedEmailAddress` | not listed | `ses:DeleteVerifiedEmailAddress` |
| `DescribeActiveReceiptRuleSet` | not listed | `ses:DescribeActiveReceiptRuleSet` |
| `DescribeConfigurationSet` | not listed | `ses:DescribeConfigurationSet` |
| `DescribeReceiptRule` | not listed | `ses:DescribeReceiptRule` |
| `DescribeReceiptRuleSet` | not listed | `ses:DescribeReceiptRuleSet` |
| `GetAccountSendingEnabled` | not listed | `ses:GetAccountSendingEnabled` |
| `GetCustomVerificationEmailTemplate` | not listed | `ses:GetCustomVerificationEmailTemplate` |
| `GetIdentityDkimAttributes` | not listed | `ses:GetIdentityDkimAttributes` |
| `GetIdentityMailFromDomainAttributes` | not listed | `ses:GetIdentityMailFromDomainAttributes` |
| `GetIdentityNotificationAttributes` | not listed | `ses:GetIdentityNotificationAttributes` |
| `GetIdentityPolicies` | not listed | `ses:GetIdentityPolicies` |
| `GetIdentityVerificationAttributes` | not listed | `ses:GetIdentityVerificationAttributes` |
| `GetSendQuota` | not listed | `ses:GetSendQuota` |
| `GetSendStatistics` | not listed | `ses:GetSendStatistics` |
| `GetTemplate` | not listed | `ses:GetTemplate` |
| `ListConfigurationSets` | not listed | `ses:ListConfigurationSets` |
| `ListCustomVerificationEmailTemplates` | not listed | `ses:ListCustomVerificationEmailTemplates` |
| `ListIdentities` | not listed | `ses:ListIdentities` |
| `ListIdentityPolicies` | not listed | `ses:ListIdentityPolicies` |
| `ListReceiptFilters` | not listed | `ses:ListReceiptFilters` |
| `ListReceiptRuleSets` | not listed | `ses:ListReceiptRuleSets` |
| `ListTemplates` | not listed | `ses:ListTemplates` |
| `ListVerifiedEmailAddresses` | not listed | `ses:ListVerifiedEmailAddresses` |
| `PutConfigurationSetDeliveryOptions` | not listed | `ses:PutConfigurationSetDeliveryOptions` |
| `PutIdentityPolicy` | not listed | `ses:PutIdentityPolicy` |
| `ReorderReceiptRuleSet` | not listed | `ses:ReorderReceiptRuleSet` |
| `SendCustomVerificationEmail` | not listed | `ses:SendCustomVerificationEmail` |
| `SendEmail` | not listed | `ses:SendEmail`, `ses:SendRawEmail`, `ses:SendTemplatedEmail` (differs by API; see Notes) |
| `SendTemplatedEmail` | not listed | `ses:SendTemplatedEmail` |
| `SetActiveReceiptRuleSet` | not listed | `ses:SetActiveReceiptRuleSet` |
| `SetIdentityDkimEnabled` | not listed | `ses:SetIdentityDkimEnabled` |
| `SetIdentityFeedbackForwardingEnabled` | not listed | `ses:SetIdentityFeedbackForwardingEnabled` |
| `SetIdentityHeadersInNotificationsEnabled` | not listed | `ses:SetIdentityHeadersInNotificationsEnabled` |
| `SetIdentityMailFromDomain` | not listed | `ses:SetIdentityMailFromDomain` |
| `SetIdentityNotificationTopic` | not listed | `ses:SetIdentityNotificationTopic` |
| `SetReceiptRulePosition` | not listed | `ses:SetReceiptRulePosition` |
| `TestRenderTemplate` | not listed | `ses:TestRenderTemplate` |
| `UpdateAccountSendingEnabled` | not listed | `ses:UpdateAccountSendingEnabled` |
| `UpdateConfigurationSetEventDestination` | not listed | `ses:UpdateConfigurationSetEventDestination`, `iam:PassRole` |
| `UpdateConfigurationSetReputationMetricsEnabled` | not listed | `ses:UpdateConfigurationSetReputationMetricsEnabled` |
| `UpdateConfigurationSetSendingEnabled` | not listed | `ses:UpdateConfigurationSetSendingEnabled` |
| `UpdateConfigurationSetTrackingOptions` | not listed | `ses:UpdateConfigurationSetTrackingOptions` |
| `UpdateCustomVerificationEmailTemplate` | not listed | `ses:UpdateCustomVerificationEmailTemplate` |
| `UpdateReceiptRule` | not listed | `ses:UpdateReceiptRule`, `iam:PassRole` |
| `UpdateTemplate` | not listed | `ses:UpdateTemplate` |
| `VerifyDomainDkim` | not listed | `ses:VerifyDomainDkim` |
| `VerifyDomainIdentity` | not listed | `ses:VerifyDomainIdentity` |
| `VerifyEmailAddress` | not listed | `ses:VerifyEmailAddress` |
| `VerifyEmailIdentity` | not listed | `ses:VerifyEmailIdentity` |

#### Amazon Simple Email Service - Mail Manager (`list_mailmanager`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_mailmanager.html

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateAddonInstance` | not listed | `ses:CreateAddonInstance`, `ses:TagResource` |
| `CreateAddonSubscription` | not listed | `ses:CreateAddonSubscription`, `ses:TagResource` |
| `CreateAddressList` | not listed | `ses:CreateAddressList`, `ses:TagResource` |
| `CreateAddressListImportJob` | not listed | `ses:CreateAddressListImportJob` |
| `CreateArchive` | not listed | `ses:CreateArchive`, `ses:TagResource` |
| `CreateIngressPoint` | not listed | `ses:CreateIngressPoint`, `ses:TagResource` |
| `CreateRelay` | not listed | `ses:CreateRelay`, `ses:TagResource` |
| `CreateRuleSet` | not listed | `ses:CreateRuleSet`, `ses:TagResource`, `iam:PassRole` |
| `CreateTrafficPolicy` | not listed | `ses:CreateTrafficPolicy`, `ses:TagResource` |
| `DeleteAddonInstance` | not listed | `ses:DeleteAddonInstance` |
| `DeleteAddonSubscription` | not listed | `ses:DeleteAddonSubscription` |
| `DeleteAddressList` | not listed | `ses:DeleteAddressList` |
| `DeleteArchive` | not listed | `ses:DeleteArchive` |
| `DeleteIngressPoint` | not listed | `ses:DeleteIngressPoint` |
| `DeleteRelay` | not listed | `ses:DeleteRelay` |
| `DeleteRuleSet` | not listed | `ses:DeleteRuleSet` |
| `DeleteTrafficPolicy` | not listed | `ses:DeleteTrafficPolicy` |
| `DeregisterMemberFromAddressList` | not listed | `ses:DeregisterMemberFromAddressList` |
| `GetAddonInstance` | not listed | `ses:GetAddonInstance` |
| `GetAddonSubscription` | not listed | `ses:GetAddonSubscription` |
| `GetAddressList` | not listed | `ses:GetAddressList` |
| `GetAddressListImportJob` | not listed | `ses:GetAddressListImportJob` |
| `GetArchive` | not listed | `ses:GetArchive` |
| `GetArchiveExport` | not listed | `ses:GetArchiveExport` |
| `GetArchiveMessage` | not listed | `ses:GetArchiveMessage` |
| `GetArchiveMessageContent` | not listed | `ses:GetArchiveMessageContent` |
| `GetArchiveSearch` | not listed | `ses:GetArchiveSearch` |
| `GetArchiveSearchResults` | not listed | `ses:GetArchiveSearchResults` |
| `GetIngressPoint` | not listed | `ses:GetIngressPoint` |
| `GetMemberOfAddressList` | not listed | `ses:GetMemberOfAddressList` |
| `GetRelay` | not listed | `ses:GetRelay` |
| `GetRuleSet` | not listed | `ses:GetRuleSet` |
| `GetTrafficPolicy` | not listed | `ses:GetTrafficPolicy` |
| `ListAddonInstances` | not listed | `ses:ListAddonInstances` |
| `ListAddonSubscriptions` | not listed | `ses:ListAddonSubscriptions` |
| `ListAddressListImportJobs` | not listed | `ses:ListAddressListImportJobs` |
| `ListAddressLists` | not listed | `ses:ListAddressLists` |
| `ListArchiveExports` | not listed | `ses:ListArchiveExports` |
| `ListArchiveSearches` | not listed | `ses:ListArchiveSearches` |
| `ListArchives` | not listed | `ses:ListArchives` |
| `ListIngressPoints` | not listed | `ses:ListIngressPoints` |
| `ListMembersOfAddressList` | not listed | `ses:ListMembersOfAddressList` |
| `ListRelays` | not listed | `ses:ListRelays` |
| `ListRuleSets` | not listed | `ses:ListRuleSets` |
| `ListTagsForResource` | not listed | `ses:ListTagsForResource` |
| `ListTrafficPolicies` | not listed | `ses:ListTrafficPolicies` |
| `RegisterMemberToAddressList` | not listed | `ses:RegisterMemberToAddressList` |
| `StartAddressListImportJob` | not listed | `ses:StartAddressListImportJob` |
| `StartArchiveExport` | not listed | `ses:StartArchiveExport` |
| `StartArchiveSearch` | not listed | `ses:StartArchiveSearch` |
| `StopAddressListImportJob` | not listed | `ses:StopAddressListImportJob` |
| `StopArchiveExport` | not listed | `ses:StopArchiveExport` |
| `StopArchiveSearch` | not listed | `ses:StopArchiveSearch` |
| `TagResource` | not listed | `ses:TagResource` |
| `UntagResource` | not listed | `ses:UntagResource` |
| `UpdateArchive` | not listed | `ses:UpdateArchive` |
| `UpdateIngressPoint` | not listed | `ses:UpdateIngressPoint` |
| `UpdateRelay` | not listed | `ses:UpdateRelay` |
| `UpdateRuleSet` | not listed | `ses:UpdateRuleSet`, `iam:PassRole` |
| `UpdateTrafficPolicy` | not listed | `ses:UpdateTrafficPolicy` |

#### Amazon Simple Email Service v2 (`list_sesv2`)

Section of the Service Authorization Reference: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sesv2.html

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateEmailIdentityCertificate` | not listed | `ses:AssociateEmailIdentityCertificate` |
| `BatchGetMetricData` | not listed | `ses:BatchGetMetricData` |
| `CancelExportJob` | not listed | `ses:CancelExportJob` |
| `CreateConfigurationSet` | not listed | `ses:CreateConfigurationSet`, `ses:TagResource` (differs by API; see Notes) |
| `CreateConfigurationSetEventDestination` | not listed | `ses:CreateConfigurationSetEventDestination`, `iam:PassRole` |
| `CreateContact` | not listed | `ses:CreateContact` |
| `CreateContactList` | not listed | `ses:CreateContactList`, `ses:TagResource` |
| `CreateCustomVerificationEmailTemplate` | not listed | `ses:CreateCustomVerificationEmailTemplate`, `ses:TagResource` (differs by API; see Notes) |
| `CreateDedicatedIpPool` | not listed | `ses:CreateDedicatedIpPool`, `ses:TagResource` |
| `CreateDeliverabilityTestReport` | not listed | `ses:CreateDeliverabilityTestReport`, `ses:TagResource` |
| `CreateDnsSetupUrl` | not listed | `ses:CreateDnsSetupUrl` |
| `CreateEmailIdentity` | not listed | `ses:CreateEmailIdentity`, `ses:TagResource` |
| `CreateEmailIdentityPolicy` | not listed | `ses:CreateEmailIdentityPolicy` |
| `CreateEmailTemplate` | not listed | `ses:CreateEmailTemplate`, `ses:TagResource` |
| `CreateExportJob` | not listed | `ses:CreateExportJob` |
| `CreateImportJob` | not listed | `ses:CreateImportJob`, `ses:GetEmailAddressInsights`, `ses:GetSuppressedDestination` |
| `CreateMultiRegionEndpoint` | not listed | `ses:CreateMultiRegionEndpoint`, `ses:TagResource` |
| `CreateTenant` | not listed | `ses:CreateTenant`, `ses:TagResource` |
| `CreateTenantResourceAssociation` | not listed | `ses:CreateTenantResourceAssociation` |
| `DeleteConfigurationSet` | not listed | `ses:DeleteConfigurationSet` |
| `DeleteConfigurationSetEventDestination` | not listed | `ses:DeleteConfigurationSetEventDestination` |
| `DeleteContact` | not listed | `ses:DeleteContact` |
| `DeleteContactList` | not listed | `ses:DeleteContactList` |
| `DeleteCustomVerificationEmailTemplate` | not listed | `ses:DeleteCustomVerificationEmailTemplate` |
| `DeleteDedicatedIpPool` | not listed | `ses:DeleteDedicatedIpPool` |
| `DeleteEmailIdentity` | not listed | `ses:DeleteEmailIdentity` |
| `DeleteEmailIdentityPolicy` | not listed | `ses:DeleteEmailIdentityPolicy` |
| `DeleteEmailTemplate` | not listed | `ses:DeleteEmailTemplate` |
| `DeleteMultiRegionEndpoint` | not listed | `ses:DeleteMultiRegionEndpoint` |
| `DeleteSuppressedDestination` | not listed | `ses:DeleteSuppressedDestination` |
| `DeleteTenant` | not listed | `ses:DeleteTenant` |
| `DeleteTenantResourceAssociation` | not listed | `ses:DeleteTenantResourceAssociation` |
| `DisassociateEmailIdentityCertificate` | not listed | `ses:DisassociateEmailIdentityCertificate` |
| `GetAccount` | not listed | `ses:GetAccount` |
| `GetBlacklistReports` | not listed | `ses:GetBlacklistReports` |
| `GetConfigurationSet` | not listed | `ses:GetConfigurationSet` |
| `GetConfigurationSetEventDestinations` | not listed | `ses:GetConfigurationSetEventDestinations` |
| `GetContact` | not listed | `ses:GetContact` |
| `GetContactList` | not listed | `ses:GetContactList` |
| `GetCustomVerificationEmailTemplate` | not listed | `ses:GetCustomVerificationEmailTemplate` |
| `GetDedicatedIp` | not listed | `ses:GetDedicatedIp` |
| `GetDedicatedIpPool` | not listed | `ses:GetDedicatedIpPool` |
| `GetDedicatedIps` | not listed | `ses:GetDedicatedIps` |
| `GetDeliverabilityDashboardOptions` | not listed | `ses:GetDeliverabilityDashboardOptions` |
| `GetDeliverabilityTestReport` | not listed | `ses:GetDeliverabilityTestReport` |
| `GetDomainDeliverabilityCampaign` | not listed | `ses:GetDomainDeliverabilityCampaign` |
| `GetDomainStatisticsReport` | not listed | `ses:GetDomainStatisticsReport` |
| `GetEmailAddressInsights` | not listed | `ses:GetEmailAddressInsights` |
| `GetEmailIdentity` | not listed | `ses:GetEmailIdentity` |
| `GetEmailIdentityPolicies` | not listed | `ses:GetEmailIdentityPolicies` |
| `GetEmailTemplate` | not listed | `ses:GetEmailTemplate` |
| `GetExportJob` | not listed | `ses:GetExportJob` |
| `GetHealth` | not listed | `ses:GetHealth` |
| `GetImportJob` | not listed | `ses:GetImportJob` |
| `GetMessageInsights` | not listed | `ses:GetMessageInsights` |
| `GetMultiRegionEndpoint` | not listed | `ses:GetMultiRegionEndpoint` |
| `GetRecommendation` | not listed | `ses:GetRecommendation` |
| `GetReputationEntity` | not listed | `ses:GetReputationEntity` |
| `GetSuppressedDestination` | not listed | `ses:GetSuppressedDestination` |
| `GetTenant` | not listed | `ses:GetTenant` |
| `ListConfigurationSets` | not listed | `ses:ListConfigurationSets` |
| `ListContactLists` | not listed | `ses:ListContactLists` |
| `ListContacts` | not listed | `ses:GetContact`, `ses:ListContacts` |
| `ListCustomVerificationEmailTemplates` | not listed | `ses:ListCustomVerificationEmailTemplates` |
| `ListDedicatedIpPools` | not listed | `ses:ListDedicatedIpPools` |
| `ListDeliverabilityTestReports` | not listed | `ses:ListDeliverabilityTestReports` |
| `ListDomainDeliverabilityCampaigns` | not listed | `ses:ListDomainDeliverabilityCampaigns` |
| `ListEmailIdentities` | not listed | `ses:ListEmailIdentities` |
| `ListEmailIdentityCertificates` | not listed | `ses:ListEmailIdentityCertificates` |
| `ListEmailTemplates` | not listed | `ses:ListEmailTemplates` |
| `ListExportJobs` | not listed | `ses:ListExportJobs` |
| `ListImportJobs` | not listed | `ses:ListImportJobs` |
| `ListMultiRegionEndpoints` | not listed | `ses:ListMultiRegionEndpoints` |
| `ListRecommendationEvents` | not listed | `ses:ListRecommendationEvents` |
| `ListRecommendations` | not listed | `ses:ListRecommendations` |
| `ListReputationEntities` | not listed | `ses:ListReputationEntities` |
| `ListResourceTenants` | not listed | `ses:ListResourceTenants` |
| `ListSuppressedDestinations` | not listed | `ses:ListSuppressedDestinations` |
| `ListTagsForResource` | not listed | `ses:ListTagsForResource` |
| `ListTenantResources` | not listed | `ses:ListTenantResources` |
| `ListTenants` | not listed | `ses:ListTenants` |
| `PutAccountDedicatedIpWarmupAttributes` | not listed | `ses:PutAccountDedicatedIpWarmupAttributes` |
| `PutAccountDeliveryAttributes` | not listed | `ses:PutAccountDeliveryAttributes` |
| `PutAccountDetails` | not listed | `ses:PutAccountDetails` |
| `PutAccountPricingAttributes` | not listed | `ses:PutAccountPricingAttributes` |
| `PutAccountSendingAttributes` | not listed | `ses:PutAccountSendingAttributes` |
| `PutAccountSuppressionAttributes` | not listed | `ses:PutAccountSuppressionAttributes` |
| `PutAccountVdmAttributes` | not listed | `ses:PutAccountVdmAttributes` |
| `PutConfigurationSetArchivingOptions` | not listed | `ses:PutConfigurationSetArchivingOptions` |
| `PutConfigurationSetDeliveryOptions` | not listed | `ses:PutConfigurationSetDeliveryOptions` |
| `PutConfigurationSetReputationOptions` | not listed | `ses:PutConfigurationSetReputationOptions` |
| `PutConfigurationSetSendingOptions` | not listed | `ses:PutConfigurationSetSendingOptions` |
| `PutConfigurationSetSuppressionOptions` | not listed | `ses:PutConfigurationSetSuppressionOptions` |
| `PutConfigurationSetTrackingOptions` | not listed | `ses:PutConfigurationSetTrackingOptions` |
| `PutConfigurationSetVdmOptions` | not listed | `ses:PutConfigurationSetVdmOptions` |
| `PutDedicatedIpInPool` | not listed | `ses:PutDedicatedIpInPool` |
| `PutDedicatedIpPoolScalingAttributes` | not listed | `ses:PutDedicatedIpPoolScalingAttributes` |
| `PutDedicatedIpWarmupAttributes` | not listed | `ses:PutDedicatedIpWarmupAttributes` |
| `PutDeliverabilityDashboardOption` | not listed | `ses:PutDeliverabilityDashboardOption` |
| `PutEmailIdentityConfigurationSetAttributes` | not listed | `ses:PutEmailIdentityConfigurationSetAttributes` |
| `PutEmailIdentityDkimAttributes` | not listed | `ses:PutEmailIdentityDkimAttributes` |
| `PutEmailIdentityDkimSigningAttributes` | not listed | `ses:PutEmailIdentityDkimSigningAttributes` |
| `PutEmailIdentityFeedbackAttributes` | not listed | `ses:PutEmailIdentityFeedbackAttributes` |
| `PutEmailIdentityMailFromAttributes` | not listed | `ses:PutEmailIdentityMailFromAttributes` |
| `PutSuppressedDestination` | not listed | `ses:PutSuppressedDestination` |
| `PutTenantSuppressionAttributes` | not listed | `ses:PutTenantSuppressionAttributes` |
| `SendBulkEmail` | not listed | `ses:SendBulkEmail`, `ses:SendBulkTemplatedEmail` |
| `SendCustomVerificationEmail` | not listed | `ses:SendCustomVerificationEmail` |
| `SendEmail` | not listed | `ses:SendEmail`, `ses:SendRawEmail`, `ses:SendTemplatedEmail` (differs by API; see Notes) |
| `TagResource` | not listed | `ses:TagResource` |
| `TestRenderEmailTemplate` | not listed | `ses:TestRenderEmailTemplate` |
| `UntagResource` | not listed | `ses:UntagResource` |
| `UpdateConfigurationSet` | not listed | `ses:UpdateConfigurationSet` |
| `UpdateConfigurationSetEventDestination` | not listed | `ses:UpdateConfigurationSetEventDestination`, `iam:PassRole` |
| `UpdateContact` | not listed | `ses:UpdateContact` |
| `UpdateContactList` | not listed | `ses:UpdateContactList` |
| `UpdateCustomVerificationEmailTemplate` | not listed | `ses:UpdateCustomVerificationEmailTemplate` |
| `UpdateEmailIdentityPolicy` | not listed | `ses:UpdateEmailIdentityPolicy` |
| `UpdateEmailTemplate` | not listed | `ses:UpdateEmailTemplate` |
| `UpdateRecommendation` | not listed | `ses:UpdateRecommendation` |
| `UpdateReputationEntityCustomerManagedStatus` | not listed | `ses:UpdateReputationEntityCustomerManagedStatus` |
| `UpdateReputationEntityPolicy` | not listed | `ses:UpdateReputationEntityPolicy` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pinpoint-email.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_ses.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_mailmanager.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_sesv2.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there, except the rows of "API operations and the actions they authorize" named under "Checked against the actions table" below. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/ses/latest/dg/control-user-access.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/ses/latest/dg/control-user-access.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- The documentation lists this prefix in 4 sections (separate pages of the Service Authorization Reference). This page does not merge them: each table has one sub-table per section, headed by the section title and followed by the URL of its page, so an action, resource type or condition key that appears in several sections has one row per section with that section's own description, access level, resource types and condition keys.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- Checked against the actions table: the rows marked "differs by API" are copied as written because the entry applies to several APIs whose actions differ; the actions table links some of the listed actions to an operation of another API. `CreateConfigurationSet` (SDK client not listed) applies to the APIs `pinpoint-email`, `ses`, `sesv2`; checked mapping: `ses`: `ses:CreateConfigurationSet`; `pinpoint-email`, `sesv2`: as written | `CreateCustomVerificationEmailTemplate` (SDK client not listed) applies to the APIs `ses`, `sesv2`; checked mapping: `ses`: `ses:CreateCustomVerificationEmailTemplate`; `sesv2`: as written | `SendEmail` (SDK client not listed) applies to the APIs `pinpoint-email`, `ses`, `sesv2`; checked mapping: `ses`: `ses:SendEmail`; `sesv2`: `ses:SendEmail`; `pinpoint-email`: as written. The API reference pages generated from the service models show the checked mapping for each API.
- API operations without an entry: the "API operations defined by" section of the reference has 292 entries for this prefix (the rows of "API operations and the actions they authorize"). For 3 further operations of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.
- Other parts of this prefix: [ses-1.md](ses-1.md).

## Related

- [README](README.md)
