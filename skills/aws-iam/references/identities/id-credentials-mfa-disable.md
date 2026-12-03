---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_disable.html
---

# Deactivate an MFA device

## Signature / Usage

If you are having trouble signing in with a multi-factor authentication (MFA) device as an IAM user, contact your administrator for help.

As an administrator, you can deactivate the device for another IAM user. This allows the user to sign in without using MFA. You might do this as a temporary solution while the MFA device is replaced, or if the device is temporarily unavailable. However, we recommend that you enable a new device for the user as soon as possible. To learn how to enable a new MFA device, see [AWS Multi-factor authentication in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa.html).

> [!NOTE]
> If you use the API or AWS CLI to delete a user from your AWS account, you must deactivate or delete the user's MFA device. You make this change as part of the process of removing the user. For more information about removing users, see [Remove or deactivate an IAM user](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users_remove.html).

**Topics**
- [Deactivating MFA devices (console)](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_disable.html#deactive-mfa-console)
- [Deactivating MFA devices (AWS CLI)](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_disable.html#deactivate-mfa-cli)
- [Deactivating MFA devices (AWS API)](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_disable.html#deactivate-mfa-api)

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_enable_physical.html

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "AllowManageOwnUserMFA",
            "Effect": "Allow",
            "Action": [
                "iam:DeactivateMFADevice",
                "iam:EnableMFADevice",
                "iam:GetUser",
                "iam:ListMFADevices",
                "iam:ResyncMFADevice"
            ],
            "Resource": "arn:aws:iam::*:user/${aws:username}"
        },
        {
            "Sid": "DenyAllExceptListedIfNoMFA",
            "Effect": "Deny",
            "NotAction": [
                "iam:EnableMFADevice",
                "iam:GetUser",
                "iam:ListMFADevices",
                "iam:ResyncMFADevice"
            ],
            "Resource": "arn:aws:iam::*:user/${aws:username}",
            "Condition": {
                "BoolIfExists": {
                    "aws:MultiFactorAuthPresent": "false"
                }
            }
        }
    ]
}
```

### Deactivating MFA devices (console)

**To deactivate an MFA device for another IAM user (console)**

1. Sign in to the AWS Management Console and open the IAM console at [https://console.aws.amazon.com/iam/](https://console.aws.amazon.com/iam/).

1. In the navigation pane, choose **Users**.

1. To deactivate the MFA device for a user, choose the name of the user whose MFA you want to remove.

1. Choose the **Security credentials** tab.

1. Under **Multi-factor authentication (MFA)**, choose the radio button next to the MFA device, choose **Remove**, and then choose **Remove**.

   The device is removed from AWS. It cannot be used to sign in or authenticate requests until it is reactivated and associated with an AWS user or AWS account root user.

**To deactivate the MFA device for your AWS account root user (console)**

1. Sign in to the [IAM console](https://console.aws.amazon.com/iam/) as the account owner by choosing **Root user** and entering your AWS account email address. On the next page, enter your password.

   > [!NOTE]
   > As the root user, you can't sign in to the **Sign in as IAM user** page. If you see the **Sign in as IAM user** page, choose **Sign in using root user email** near the bottom of the page. For help signing in as the root user, see [Signing in to the AWS Management Console as the root user](https://docs.aws.amazon.com/signin/latest/userguide/introduction-to-          root-user-sign-in-tutorial.html) in the *AWS Sign-In User Guide*.

1. On the right side of the navigation bar, choose on your account name, and then choose **Security credentials**. If necessary, choose **Continue to Security credentials**.  

1. In the **Multi-factor authentication (MFA)** section, choose the radio button next the MFA device that you want to deactivate and choose **Remove**.

1. Choose **Remove**.

   The MFA device is deactivated for the AWS account. Check the email that is associated with your AWS account for a confirmation message from Amazon Web Services. The email informs you that your Amazon Web Services multi-factor authentication (MFA) has been deactivated. The message will come from `@amazon.com` or `@aws.amazon.com`.

> [!NOTE]
> Unassigned virtual MFA devices in your AWS account are deleted when you’re adding new virtual MFA devices either via the AWS Management Console or during the sign-in process. Unassigned virtual MFA devices are devices in your account but not used by account root user or IAM users for the sign-in process. They’re deleted so new virtual MFA devices can be added to your account. It also allows you to reuse device names.

### Deactivating MFA devices (AWS CLI)

**To deactivate an MFA device for an IAM user (AWS CLI)**
- Run this command: [`aws iam deactivate-mfa-device`](https://docs.aws.amazon.com/cli/latest/reference/iam/deactivate-mfa-device.html)

### Deactivating MFA devices (AWS API)

**To deactivate an MFA device for an IAM user (AWS API)**
- Call this operation: [`DeactivateMFADevice`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeactivateMFADevice.html)

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_disable.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_disable.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_enable_physical.html (retrieved 2026-12-02): the MFA self-management policy, which includes `iam:DeactivateMFADevice` used to deactivate an MFA device.
- The procedures deactivate an MFA device (`aws iam deactivate-mfa-device`, `DeactivateMFADevice`), which removes the MFA protection of the identity.
- Images in the source page are not reproduced.

## Related

- [identities](./README.md)
- [AWS Multi-factor authentication in IAM](./id-credentials-mfa.md)
- [Recover an MFA protected identity in IAM](./id-credentials-mfa-lost-or-broken.md)
