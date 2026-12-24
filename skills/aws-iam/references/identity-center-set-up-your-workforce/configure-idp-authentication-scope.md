---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/configure-idp-authentication-scope.html
---

# Configure authentication scope for an external identity provider

## Signature / Usage

Each external IdP has an authentication scope, which controls which users can sign in through that IdP. The authentication scope applies only to sign-in. It doesn't affect automatic provisioning.

You can choose one of the following options:
- Restrict – Only users that this IdP provisioned can sign in through it. Users that other IdPs provisioned can't sign in through this IdP. Users that you create in the IAM Identity Center console or with the Identity Store API (for example, with the AWS CLI or an AWS SDK) also can't sign in through it.
- Do not restrict – This IdP can sign in any user in your instance whose username matches the `NameID` that the IdP sends. This includes users that other IdPs provisioned and users that aren't connected to an IdP.

  For example, IdP A provisioned `jane@example.com`, and IdP B is set to Do not restrict. If someone signs in to IdP B with an account whose `NameID` is `jane@example.com`, IAM Identity Center signs them in as Jane, with Jane's permissions.

> [!NOTE]
> If you set every IdP to Restrict, users that you create in the IAM Identity Center console or with the Identity Store API can't sign in. To keep their access, set at least one IdP to Do not restrict, or provision these users through one of your IdPs.

### Default authentication scope
- Your first IdP – The authentication scope is set to Do not restrict by default, so adding another IdP doesn't change how your existing users sign in.
- Each additional IdP – The authentication scope is set to Restrict by default. You can change this setting when you add the IdP or at any time after that.

### Users without a connected IdP

Some users in your IAM Identity Center instance aren't connected to an IdP:
- Users that you create in IAM Identity Center – You created these users in the IAM Identity Center console or with the Identity Store API (for example, with the AWS CLI or an AWS SDK). The **Identity provider** column shows **Identity Center directory** for these users.
- Users shown as Unknown provider – An IdP provisioned these users before you removed that IdP, or the user's IdP is still connected but isn't yet linked to a provisioning configuration. The **Identity provider** column shows **Unknown provider** for these users. Users whose IdP is still connected don't need any change.

These users can sign in only through an IdP that has its authentication scope set to Do not restrict. If every IdP is set to Restrict, these users can't sign in. To keep their access, provision them through one of your IdPs. For more information, see [Move a user to a different IdP](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-users-groups-multiple-idps.html#move-user-different-idp).

### How the authentication scope affects sign-in

IdP-initiated sign-in – When a user starts sign-in from the IdP's portal or app dashboard, IAM Identity Center checks the authentication scope of the IdP that sent the SAML assertion:
- If the IdP is set to Restrict, IAM Identity Center signs in the user only if that IdP provisioned the user. Otherwise, sign-in fails.
- If the IdP is set to Do not restrict, IAM Identity Center signs in the user whose username matches the `NameID` in the SAML assertion, whichever IdP provisioned the user.

Service provider (SP)-initiated sign-in – When a user starts sign-in from the AWS access portal, the AWS CLI, or an AWS service, the user enters their username on the IAM Identity Center sign-in page. IAM Identity Center then chooses which IdP to redirect the user to. Users can't choose an IdP.
- Users that an IdP provisioned – IAM Identity Center redirects these users to the IdP that provisioned them, whatever that IdP's authentication scope is.
- Users that aren't connected to an IdP – IAM Identity Center redirects these users to the first IdP that you added that has its authentication scope set to Do not restrict. If every IdP is set to Restrict, these users can't sign in.

#### Example

IdP A is your first IdP, and IdP B is an IdP that you added as a second external IdP. Both IdPs use their default authentication scope: IdP A is set to Do not restrict, and IdP B is set to Restrict. The following table shows how each type of user can sign in.

| User | Sign in from IdP A | Sign in from IdP B | Sign in from the AWS access portal / AWS CLI / AWS managed apps |
| --- | --- | --- | --- |
| User that IdP A provisioned | Signs in | Fails | Redirected to IdP A |
| User that IdP B provisioned | Signs in | Signs in | Redirected to IdP B |
| User that isn't connected to an IdP | Signs in | Fails | Redirected to IdP A |

If you set IdP A's authentication scope to Restrict, IdP A can no longer sign in users that IdP B provisioned. Users that aren't connected to an IdP also can't sign in.

### Security considerations

An IdP that has its authentication scope set to Do not restrict can sign in users that other IdPs provisioned. This means that IAM Identity Center trusts that IdP to sign in any user in your instance. We recommend that you set the authentication scope to Restrict for each IdP that you don't fully control. After you add another IdP, review the authentication scope of your first IdP.

To see which IdP signed in a user, check the `IdentityProviderId` field in the AWS CloudTrail sign-in event. You can also check the **Identity provider** column on the **Active sessions** tab of the user's details page in the IAM Identity Center console.

Set an IdP to Do not restrict only when it must sign in users that another IdP provisioned, or users that aren't connected to an IdP.

> [!IMPORTANT]
> Before you change your last IdP that's set to Do not restrict, or remove it, provision every user that isn't connected to an IdP from one of your IdPs. Otherwise, these users can't sign in. For steps, see [Move a user to a different IdP](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-users-groups-multiple-idps.html#move-user-different-idp).

### Change the authentication scope

**To change the authentication scope for an external identity provider**

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon/).

1. In the left navigation pane, choose **Settings**.

1. On the **Settings** page, choose the **Identity source** tab, and then choose the IdP.

1. Under **User sign-in configurations**, choose **Edit configurations**.

1. Under **Authentication scope**, choose **Restrict** or **Do not restrict**.

1. Review any warning that the console displays, and then choose **Save changes**.

Existing sessions continue until they expire. When you change an IdP to Restrict, end active sessions that this IdP started for users it didn't provision.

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

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/configure-idp-authentication-scope.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/configure-idp-authentication-scope.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/sign-in-events-examples.html (retrieved 2026-12-24): the source page has no code, so a snippet from a related page of this skill is borrowed; the event includes the `IdentityProviderId` field that the page says to check.

## Related

- [identity-center-set-up-your-workforce](./README.md)
- [Connect multiple external identity providers](./connect-multiple-idps.md)
- [How users sign in with multiple external identity providers](./sign-in-multiple-idps.md)
- [Manage users and groups with multiple IdPs](./manage-users-groups-multiple-idps.md)
- [View and end active sessions for your workforce users](../identity-center-workforce-access/end-active-sessions.md)
