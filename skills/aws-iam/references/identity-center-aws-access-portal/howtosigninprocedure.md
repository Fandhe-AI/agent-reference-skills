---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/howtosigninprocedure.html
---

# Confirm users can sign in to the AWS access portal

## Signature / Usage

The following steps are for IAM Identity Center administrator to confirm that the IAM Identity Center user can sign in to the AWS access portal and access the AWS account.

**Sign in to the AWS access portal**

1. Do either of the following to sign in to the AWS Management Console.

   - **New to AWS (root user)** – Sign in as the account owner by choosing **Root user** and entering your AWS account email address. On the next page, enter your password.
   - **Already using AWS (IAM credentials)** – Sign in with your IAM credentials and select an admin role.

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. In the navigation pane, choose **Dashboard**.

1. On the **Dashboard** page, under **Settings summary**, choose the AWS access portal URL.

1. Sign in by using either of the following:

   - If you are using Active Directory or an external identity provider (IdP) as your identity source, sign in by using the credentials of the Active Directory or IdP user.
   - If you are using the default Identity Center directory as your identity source, sign in by using the username that you specified when you created the user and the new password that you specified for the user.

1. In the **Accounts** tab, locate your AWS account and expand it.

1. The roles available to you are displayed. For example, if you are assigned both the **AdministratorAccess** permission set and **Billing** permissions sets, those roles are displayed in the AWS access portal. Choose the IAM role name you want to use for the session.

1. If you are redirected to the AWS Management Console you successfully finished setting up access to the AWS account.

   > [!NOTE]
   > If you do not see any **AWS accounts** listed, it is likely that the user hasn't yet been assigned to a permission set for that account. For instructions on assigning users to a permission set, see [Assign user or group access to AWS accounts](https://docs.aws.amazon.com/singlesignon/latest/userguide/assignusers.html).

Now that you've confirmed that you can sign in using IAM Identity Center credentials, switch to the browser that you used to sign into the AWS Management Console and sign out from your root user or IAM user credentials.

> [!IMPORTANT]
> We strongly recommend that you use the credentials of the IAM Identity Center administrative user when you sign in to the AWS access portal to perform administrative tasks instead of using IAM user or root user credentials. Safeguard your root user credentials and use them to perform the tasks that only the root user can perform. To enable other users to access your accounts and applications, and to administer IAM Identity Center, create and assign permission sets only through IAM Identity Center.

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

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/howtosigninprocedure.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/howtosigninprocedure.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/sign-in-events-examples.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; it is the CloudTrail `CredentialChallenge` event that IAM Identity Center emits when a user signs in to the AWS access portal with a password.

## Related

- [identity-center-aws-access-portal](./README.md)
- [Setting up and using the AWS access portal](./using-the-portal.md)
- [Signing in to the AWS access portal](./howtosignin.md)
