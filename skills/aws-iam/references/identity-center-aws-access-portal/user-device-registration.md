---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/user-device-registration.html
---

# Registering your device for MFA

## Signature / Usage

For users in the Identity Center directory, use the following procedure within the AWS access portal to register your new device for multi-factor authentication (MFA).

> [!IMPORTANT]
> MFA in IAM Identity Center is currently not supported for [external identity providers](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-identity-source-idp.html).

### Before you begin

We recommend that you first download the appropriate Authenticator app onto your device before starting the steps in this procedure. For a list of apps that you can use for MFA devices, see [Virtual authenticator apps](https://docs.aws.amazon.com/singlesignon/latest/userguide/mfa-types.html#mfa-types-apps).

### Register your device

**To register your device for use with MFA**

1. Sign in to your AWS access portal. For more information, see [Signing in to the AWS access portal](https://docs.aws.amazon.com/singlesignon/latest/userguide/howtosignin.html).

1. Near the top-right of the page, choose **MFA devices**.

1. On the **Multi-factor authentication (MFA) devices** page, choose **Register device**.

   > [!NOTE]
   > If the **Register MFA device** option is grayed out, contact your administrator for assistance with registering your device.

1. On the **Register MFA device** page, select one of the following MFA device types, and follow the instructions:

   - **Authenticator app**

     1. On the **Set up the authenticator app** page, you might notice configuration information for the new MFA device, including a QR code graphic. The graphic is a representation of the secret key that is available for manual entry on devices that do not support QR codes.

     1. Using the physical MFA device, do the following:

        1. Open a compatible MFA authenticator app. For a list of tested apps that you can use with MFA devices, see [Virtual authenticator apps](https://docs.aws.amazon.com/singlesignon/latest/userguide/mfa-types.html#mfa-types-apps). If the MFA app supports multiple accounts (multiple MFA devices), choose the option to create a new account (a new MFA device).

        1. Determine whether the MFA app supports QR codes, and then do one of the following on the **Set up the authenticator app** page:

           1. Choose **Show QR code**, and then use the app to scan the QR code. For example, you might choose the camera icon or choose an option similar to **Scan code**. Then use the device's camera to scan the code.

           1. Choose **show secret key**, and then enter that secret key into your MFA app.

              > [!IMPORTANT]
              > When you configure an MFA device for IAM Identity Center, we recommend that you save a copy of the QR code or secret key *in a secure place*. This can help if you lose the phone or have to reinstall the MFA authenticator app. If either of those things happen, you can quickly reconfigure the app to use the same MFA configuration.

     1. On the **Set up the authenticator app** page, under **Authenticator code**, enter the one-time password that currently appears on the physical MFA device.

        > [!IMPORTANT]
        > Submit your request immediately after generating the code. If you generate the code and then wait too long to submit the request, the MFA device is successfully associated with your user, but the MFA device is out of sync. This happens because time-based one-time passwords (TOTP) expire after a short period of time. If this happens, you can sync the device again.

     1. Choose **Assign MFA**. The MFA device can now start generating one-time passwords and is now ready for use with AWS.
   - **Security key** or **Built-in authenticator**

     1. On the **Register your user's security key** page, follow the instructions provided by your browser or platform.

        > [!NOTE]
        > The experience varies based on the browser or platform. After your device is successfully registered, you can associate a friendly display name with your newly enrolled device. To to change the name, choose **Rename**, enter the new name, and then choose **Save**.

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
   "eventTime":"2020-12-09T01:24:02Z",
   "eventSource":"signin.amazonaws.com",
   "eventName":"CredentialChallenge",
   "awsRegion":"us-east-1",
   "sourceIPAddress":"203.0.113.0",
   "userAgent":"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/87.0.4280.66 Safari/537.36",
   "requestParameters":null,
   "responseElements":null,
   "additionalEventData":{
      "AuthWorkflowID":"76d8a26d-ad9c-41a4-90c3-d607cdd7155c",
      "CredentialType":"PASSWORD",
      "UserName":"bobsmith@example.com"
   },
   "requestID":"321f4b13-42b5-4005-a0f7-826cad26d159",
   "eventID":"8c707b0f-e45a-4a9c-bee2-ff68638d2f1b",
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

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/user-device-registration.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/user-device-registration.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/sign-in-events-examples.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; it is the CloudTrail `CredentialChallenge` event of a sign-in in which the user is required to register an MFA device.

## Related

- [identity-center-aws-access-portal](./README.md)
- [Use the AWS access portal](./access-portal-for-workforce-users.md)
- [Signing in to the AWS access portal](./howtosignin.md)
