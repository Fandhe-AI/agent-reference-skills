---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/understanding-sign-in-events.html
---

# Understanding IAM Identity Center sign-in events

## Signature / Usage

AWS CloudTrail records successful and unsuccessful sign-in events for all IAM Identity Center identity sources. IAM Identity Center, Active Directory (AD Connector and AWS Managed Microsoft AD), and external identity provider (IdP) sourced identities include additional sign-in events that are captured each time a user is prompted to solve a specific credential challenge or factor, in addition to the status of that particular credential verification request. Only after a user has completed all required credential challenges will the user be signed in, which will result in a `UserAuthentication` event being logged.

The following table captures each of the IAM Identity Center sign-in CloudTrail event names, their purpose, and applicability to different identity sources.

| Event name | Event purpose | Identity source applicability |
| --- | --- | --- |
| CredentialChallenge | Used to notify that IAM Identity Center has requested the user to solve a specific credential challenge and specifies the CredentialType that was required (For example, PASSWORD or TOTP). | Native IAM Identity Center users, AD Connector, AWS Managed Microsoft AD, and external IdPs |
| CredentialVerification | Used to notify that the user has attempted to solve a specific CredentialChallenge request and specifies whether that credential succeeded or failed. | Native IAM Identity Center users, AD Connector, AWS Managed Microsoft AD, and external IdPs |
| UserAuthentication | Used to notify that all authentication requirements the user was challenged with have been successfully completed and that the user was successfully signed in. Users failing to successfully complete the required credential challenges will result in no UserAuthentication event being logged. | All identity sources |

The following table captures additional useful event data fields contained within specific sign-in CloudTrail events.

| Field | Event purpose | Sign-in event applicability | Example values |
| --- | --- | --- | --- |
| AuthWorkflowID | Used to correlate all events emitted across an entire sign-in sequence. For each user sign-in, multiple events may be emitted by IAM Identity Center.  | CredentialChallenge, CredentialVerification, UserAuthentication | "AuthWorkflowID": "9de74b32-8362-4a01-a524-de21df59fd83" |
| CredentialType | Used to specify the credential or factor that was challenged. UserAuthentication events will include all of the CredentialType values that were successfully verified across the user's sign-in sequence. | CredentialChallenge, CredentialVerification, UserAuthentication | CredentialType": "PASSWORD" or "CredentialType": "PASSWORD,TOTP" (possible values include: PASSWORD, TOTP, WEBAUTHN, EXTERNAL\_IDP, RESYNC\_TOTP, EMAIL\_OTP) |
| IdentityProviderId | Identifies the external IdP configuration associated with the credential event. Included when the configuration identifier is available. | CredentialChallenge, CredentialVerification | "IdentityProviderId": "12345678-90ab-4cde-8f01-234567890abc" |
| DeviceEnrollmentRequired | Used to specify that the user was required to register an MFA device during sign-in, and that the user successfully completed that request. | UserAuthentication | "DeviceEnrollmentRequired": "true" |
| LoginTo | Used to specify the redirect location following a successful sign-in sequence. | UserAuthentication | "LoginTo": "https://mydirectory.awsapps.com/start/....." |

**CloudTrail events in the IAM Identity Center sign-in flows**  
The following diagram describes the sign-in flow and the CloudTrail events that Sign-in emits.

The diagram shows a **password sign-in** flow and a **federated sign-in** flow.

 The **password sign-in** flow, which consists of steps 1–8, demonstrates the steps during the username and password sign-in process. IAM Identity Center sets `additionalEventData.CredentialType` to "`PASSWORD`", and IAM Identity Center goes through the credentials challenge-response cycle, retrying as needed.

 The number of steps depends on the type of [login and the presence of the multi-factor authentication (MFA)](https://docs.aws.amazon.com/singlesignon/latest/userguide/enable-mfa.html). The initial process results in three or five CloudTrail events with `UserAuthentication` ending the sequence for a successful authentication. Unsuccessful password authentication attempts result in additional CloudTrail events as the IAM Identity Center re-issues `CredentialChallenge` for regular or, if enabled, MFA authentication.

 The password sign-in flow also covers the scenario where an IAM Identity Center user newly-created with a `CreateUser` API call signs in with a one-time password (OTP). The credential type in this scenario is “`EMAIL_OTP`”.

 The **federated sign-in** flow, consisting of steps 1a, 2a, and 8, demonstrates the main steps during the federated authentication process where a [SAML assertion is provided by an identity provider](https://docs.aws.amazon.com/singlesignon/latest/userguide/scim-profile-saml.html), validated by IAM Identity Center, and if successful, results in `UserAuthentication`. IAM Identity Center doesn't invoke the internal MFA authentication sequence in steps 3 – 7 because an external, federated identity provider is responsible for all user credential authentication.

For sign-in with an external identity provider, IAM Identity Center records `CredentialChallenge` only when it prepares an outbound redirect to the IdP and `CredentialVerification` when it verifies the SAML response. These events have `CredentialType` set to `EXTERNAL_IDP`. For examples, see [Successful sign-in when authenticating with an external identity provider](https://docs.aws.amazon.com/singlesignon/latest/userguide/sign-in-events-examples.html#sign-in-events-examples-2).

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/sign-in-events-examples.html

```
{
   "eventVersion":"1.08",
   "userIdentity":{
      "type":"IdentityCenterUser",
      "arn":"",
      "accountId":"111122223333",
      "accessKeyId":"",
      "onBehalfOf": {
         "userId": "94d00cd8-e9e6-4810-b177-b08e84725435",
         "identityStoreArn": "arn:aws:identitystore::111122223333:identitystore/d-1234567890"
      },
      "credentialId" : "8f761cae-883d-4a3d-af67-3abf46488f71"
   },
   "eventTime":"2020-12-07T20:33:58Z",
   "eventSource":"signin.amazonaws.com",
   "eventName":"CredentialChallenge",
   "awsRegion":"us-east-1",
   "sourceIPAddress":"203.0.113.0",
   "userAgent":"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/87.0.4280.66 Safari/537.36",
   "requestParameters":null,
   "responseElements":null,
   "additionalEventData":{
      "AuthWorkflowID":"9de74b32-8362-4a01-a524-de21df59fd83",
      "UserName":"bobsmith@example.com",
      "CredentialType":"PASSWORD"
   },
   "requestID":"5be44ffb-6946-4f47-acaf-1adebd4afead",
   "eventID":"27ea7725-c1fd-4355-bdba-d0e628e0e604",
   "readOnly":false,
   "eventType":"AwsServiceEvent",
   "managementEvent":true,
   "eventCategory":"Management",
   "serviceEventDetails":{
      "CredentialChallenge":"Success"
   }
}
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/understanding-sign-in-events.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/understanding-sign-in-events.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/sign-in-events-examples.html (retrieved 2026-12-02): the page explains the CloudTrail sign-in events of IAM Identity Center, and the borrowed block is an example sign-in event (`CredentialType` `PASSWORD`).
- The diagram of the sign-in flow that the source shows after "CloudTrail events in the IAM Identity Center sign-in flows" is not reproduced; the text that describes it is kept.
- Corrected from the official docs: the source writes `userIdentity.additionalEventData.CredentialType`; in the page's own example event (and `sign-in-events-examples.md`) `additionalEventData` is a top-level element of the event, so the path is `additionalEventData.CredentialType`.

## Related

- [identity-center-security](./README.md)
- [Understanding CloudTrail events for IAM Identity Center](./understanding-sso-entries.md)
- [Username in sign-in CloudTrail events](./username-sign-in-cloudtrail-events.md)
