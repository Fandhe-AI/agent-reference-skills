---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/resetpassword-accessportal.html
---

# Resetting your AWS access portal user password

## Signature / Usage

The AWS access portal provides [IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/what-is.html) users with single sign-on access to all their assigned AWS accounts and cloud applications through a web portal. The AWS access portal is different from the [AWS Management Console](https://docs.aws.amazon.com/awsconsolehelpdocs/latest/gsg/learn-whats-new.html), which is a collection of service consoles for managing AWS resources.

Use this procedure to reset your IAM Identity Center user password for the AWS access portal. Learn more about [User types](https://docs.aws.amazon.com/signin/latest/userguide/user-types-list.html) in the *AWS Sign-In User Guide*.

**Considerations**  
The reset your password functionality for your AWS access portal is only available for users of Identity Center instances that are using Identity Center directory or [AWS Managed Microsoft AD](https://docs.aws.amazon.com/singlesignon/latest/userguide/gs-ad.html) as their identity source. If your user is connected to an external identity provider or [AD Connector](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/directory_ad_connector.html), user password resets must be done from the external identity provider or connected Active Directory.

- If your identity source is an **IAM Identity Center directory**, see [Password requirements when managing identities in IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/password-requirements.html).
- If your identity source is an **AWS Managed Microsoft AD**, see [Password requirements when resetting a password in AWS Managed Microsoft AD](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/ms_ad_password_policies.html#how_password_policies_applied).

**To reset your password to the AWS access portal**

1. Open a web browser and go to the sign-in page for your AWS access portal.

   If you do not have your AWS access portal URL, check your email. You should have been emailed an invitation to join AWS IAM Identity Center that includes a specific sign-in URL to the AWS access portal. Alternatively, your administrator might have directly provided you with a one-time password and the AWS access portal URL. If you cannot locate this information, ask your administrator to send it to you.

   For more information about signing into the AWS access portal, see [Sign in to the AWS access portal](https://docs.aws.amazon.com/signin/latest/userguide/iam-id-center-sign-in-tutorial.html) in the *AWS Sign-In User Guide*.

1. Enter your **Username**, and then choose **Next**.

1. Under **Password**, choose **Forgot password**.

   Verify your **Username** and enter the characters for the provided image to confirm that you are not a robot. Then choose **Next**. You might need to disable ad blocker software if you cannot enter characters.

1. A message appears to confirm that a reset password email was sent. Choose **Continue**.

1. You'll receive an email from `no-reply@signin.aws` with the subject **Password reset requested**. In your email, choose **Reset password**.

1. On the **Reset password** page, verify your **Username**, specify a new password for the AWS access portal, and then choose **Set new password**.

1. You'll receive an email from `no-reply@signin.aws` with the subject line **Password updated**.

> [!NOTE]
> An administrator can reset your password by either sending an email to you with instructions for resetting your password or generating a one-time password and sharing it with you. If you are an administrator, see [Reset the IAM Identity Center user password for an end user](https://docs.aws.amazon.com/singlesignon/latest/userguide/reset-password-for-user.html).

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/sign-in-events-examples.html

Adapted (not in the official docs): removed the trailing comma after `"accessKeyId":""` so the example is valid JSON.

```
{
   "eventVersion":"1.08",
   "userIdentity":{
      "type":"Unknown",
      "arn":"",
      "accountId":"111122223333",
      "accessKeyId":""
   },
   "eventTime":"2020-12-08T18:56:15Z",
   "eventSource":"signin.amazonaws.com",
   "eventName":"CredentialChallenge",
   "awsRegion":"us-east-1",
   "sourceIPAddress":"203.0.113.0",
   "userAgent":"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/87.0.4280.66 Safari/537.36",
   "requestParameters":null,
   "responseElements":null,
   "additionalEventData":{
      "AuthWorkflowID":"adbf67c4-8188-4e2b-8527-fe539e328fa7",
      "CredentialType":"PASSWORD",
      "UserName":"bobsmith@example.com"
   },
   "requestID":"f54848ea-b1aa-402f-bf0d-a54561a2ffcc",
   "eventID":"d96f1d6c-dbd9-4a0b-9a45-6a2b66078c78",
   "readOnly":false,
   "eventType":"AwsServiceEvent",
   "managementEvent":true,
   "eventCategory":"Management",
   "recipientAccountId":"111122223333",
   "serviceEventDetails":{
      "CredentialChallenge":"Success"
   }
}
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/resetpassword-accessportal.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/resetpassword-accessportal.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/sign-in-events-examples.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; it is a CloudTrail `CredentialChallenge` event for a password credential sign-in to the AWS access portal that succeeded (`"CredentialChallenge":"Success"`). Corrected from the previous description: it is not a failed-sign-in event, and it only illustrates the event format that CloudTrail records for password sign-ins.
- Adapted from the official docs: the trailing comma after `"accessKeyId":""` was removed to make the JSON valid.

## Related

- [identity-center-aws-access-portal](./README.md)
- [Signing in to the AWS access portal](./howtosignin.md)
- [Use the AWS access portal](./access-portal-for-workforce-users.md)
