---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/monitor-multiple-idps.html
---

# Monitor multiple external identity providers

## Signature / Usage

When you connect more than one external identity provider (IdP) to IAM Identity Center, check each IdP regularly so that your users can keep signing in and being provisioned. You can use the IAM Identity Center console to check the health of each IdP, and AWS CloudTrail to see which IdP authenticated a sign-in or made a provisioning request.

### IdP health status

On the **Identity source** tab, the **Identity providers** table shows a status icon next to the name of any IdP that needs attention. To see details, choose the icon. The icon appears in the following cases:
- The SAML certificate or automatic provisioning credentials expire soon. Rotate them before they expire.
- The IdP wasn't fully set up when you added it. Delete the IdP and add it again. Then provision the affected users through the IdP again.

### Logging with CloudTrail

AWS CloudTrail records which IdP authenticated each sign-in and which IdP made each provisioning request. To view these events, open **Event history** in the AWS CloudTrail console in the Region of your IAM Identity Center instance, and filter by **Event source** `signin.amazonaws.com` for sign-in events, or by **Event source** `identitystore-scim.amazonaws.com` for SCIM provisioning events.
- Find the IdP that authenticated a sign-in – In the `CredentialVerification` event, `IdentityProviderId` identifies the IdP. To match the ID to an IdP, open each IdP's details page in the IAM Identity Center console and compare it with the ID shown there.
- See the full sign-in sequence – Find the `UserAuthentication` event that has the same `AuthWorkflowID`.
- Find the IdP that made a provisioning request – SCIM events show which IdP's provisioning configuration made each request.

For more information, see [Understanding IAM Identity Center sign-in events](https://docs.aws.amazon.com/singlesignon/latest/userguide/understanding-sign-in-events.html) and [Logging IAM Identity Center API calls with AWS CloudTrail](https://docs.aws.amazon.com/singlesignon/latest/userguide/logging-using-cloudtrail.html).

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/sign-in-events-examples.html

```json
{
   "eventVersion":"1.08",
   "userIdentity":{
      "type":"IdentityCenterUser",
      "arn":"",
      "accountId":"111122223333",
      "accessKeyId":"",
      "onBehalfOf":{
         "userId":"94d00cd8-e9e6-4810-b177-b08e84725435",
         "identityStoreArn":"arn:aws:identitystore::111122223333:identitystore/d-1234567890"
      },
      "credentialId":"8f761cae-883d-4a3d-af67-3abf46488f71"
   },
   "eventTime":"2020-12-07T20:34:09Z",
   "eventSource":"signin.amazonaws.com",
   "eventName":"CredentialVerification",
   "awsRegion":"us-east-1",
   "sourceIPAddress":"203.0.113.0",
   "userAgent":"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/87.0.4280.66 Safari/537.36",
   "requestParameters":null,
   "responseElements":null,
   "additionalEventData":{
      "AuthWorkflowID":"9de74b32-8362-4a01-a524-de21df59fd83",
      "CredentialType":"EXTERNAL_IDP",
      "IdentityProviderId":"12345678-90ab-4cde-8f01-234567890abc"
   },
   "requestID":"f3cf52ad-fd3d-4889-8c15-f18d1a7c7393",
   "eventID":"9edb3230-d132-42ab-81ad-63634413c34f",
   "readOnly":false,
   "eventType":"AwsServiceEvent",
   "managementEvent":true,
   "eventCategory":"Management",
   "recipientAccountId":"111122223333",
   "serviceEventDetails":{
      "CredentialVerification":"Success"
   }
}
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/monitor-multiple-idps.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/monitor-multiple-idps.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/sign-in-events-examples.html (retrieved 2026-12-24): the source page has no code, so a snippet from a related page of this skill is borrowed; it is an example of the `CredentialVerification` event with the `IdentityProviderId` and `AuthWorkflowID` fields that the page describes.
- Corrected from the official docs: the source says to filter by **Event source** `signin.amazonaws.com` for both sign-in and provisioning events; https://docs.aws.amazon.com/singlesignon/latest/userguide/scim-logging-using-cloudtrail.html and https://docs.aws.amazon.com/singlesignon/latest/userguide/logging-using-cloudtrail.html (retrieved 2026-12-24) show that SCIM events have the event source `identitystore-scim.amazonaws.com`, so that filter excludes them.

## Related

- [identity-center-set-up-your-workforce](./README.md)
- [Connect multiple external identity providers](./connect-multiple-idps.md)
- [Understanding IAM Identity Center sign-in events](../identity-center-security/understanding-sign-in-events.md)
- [Logging IAM Identity Center API calls with AWS CloudTrail](../identity-center-security/logging-using-cloudtrail.md)
- [Logging IAM Identity Center SCIM API calls with AWS CloudTrail](../identity-center-security/scim-logging-using-cloudtrail.md)
