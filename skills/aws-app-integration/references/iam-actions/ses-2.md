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

### API operations and the actions they authorize (continued)

| Operation | SDK client | IAM actions |
|---|---|---|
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
| `CreateEmailIdentity` | not listed | `ses:CreateEmailIdentity`, `ses:TagResource` |
| `CreateEmailIdentityPolicy` | not listed | `ses:CreateEmailIdentityPolicy` |
| `CreateEmailTemplate` | not listed | `ses:CreateEmailTemplate`, `ses:TagResource` |
| `CreateExportJob` | not listed | `ses:CreateExportJob` |
| `CreateImportJob` | not listed | `ses:CreateImportJob` |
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
| `GetImportJob` | not listed | `ses:GetImportJob` |
| `GetMessageInsights` | not listed | `ses:GetMessageInsights` |
| `GetMultiRegionEndpoint` | not listed | `ses:GetMultiRegionEndpoint` |
| `GetReputationEntity` | not listed | `ses:GetReputationEntity` |
| `GetSuppressedDestination` | not listed | `ses:GetSuppressedDestination` |
| `GetTenant` | not listed | `ses:GetTenant` |
| `ListConfigurationSets` | not listed | `ses:ListConfigurationSets` |
| `ListContactLists` | not listed | `ses:ListContactLists` |
| `ListContacts` | not listed | `ses:ListContacts` |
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
| `UpdateReputationEntityCustomerManagedStatus` | not listed | `ses:UpdateReputationEntityCustomerManagedStatus` |
| `UpdateReputationEntityPolicy` | not listed | `ses:UpdateReputationEntityPolicy` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pinpoint-email.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_ses.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_mailmanager.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_sesv2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there, except the rows of "API operations and the actions they authorize" named under "Checked against the actions table" below. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/ses/latest/dg/control-user-access.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/ses/latest/dg/control-user-access.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- The documentation lists this prefix in 4 sections; this page merges them (union of resource types and condition keys per action).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- Checked against the actions table: the rows marked "differs by API" are copied as written because the entry applies to several APIs whose actions differ; the actions table links some of the listed actions to an operation of another API. `CreateConfigurationSet` (SDK client not listed) applies to the APIs `pinpoint-email`, `ses`, `sesv2`; checked mapping: `ses`: `ses:CreateConfigurationSet`; `pinpoint-email`, `sesv2`: as written | `CreateCustomVerificationEmailTemplate` (SDK client not listed) applies to the APIs `ses`, `sesv2`; checked mapping: `ses`: `ses:CreateCustomVerificationEmailTemplate`; `sesv2`: as written | `SendEmail` (SDK client not listed) applies to the APIs `pinpoint-email`, `ses`, `sesv2`; checked mapping: `ses`: `ses:SendEmail`; `sesv2`: `ses:SendEmail`; `pinpoint-email`: as written. The API reference pages generated from the service models show the checked mapping for each API.
- Other parts of this prefix: [ses-1.md](ses-1.md).

## Related

- [README](README.md)
