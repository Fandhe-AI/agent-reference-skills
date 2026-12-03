---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/enable-fido-mfa-for-root.html
---

# Enable a passkey or security key for the root user (console)

## Signature / Usage

You can configure and enable a passkey for your root user from the AWS Management Console only, not from the AWS CLI or AWS API.

**To enable a passkey or security key for your root user (console)**

1. Open the [AWS Management Console](https://console.aws.amazon.com/) and sign in using your root user credentials.

   For instructions, see [Sign in to the AWS Management Console as the root user](https://docs.aws.amazon.com/signin/latest/userguide/introduction-to-root-user-sign-in-tutorial.html) in the *AWS Sign-In User Guide*.

1. On the right side of the navigation bar, choose your account name, and then choose **Security credentials**.  

1. On your root user **My security credentials** page, under **Multi-factor authentication (MFA)**, choose **Assign MFA device**.

1. On the **MFA device name** page, enter a **Device name**, choose **Passkey or Security Key**, and then choose **Next**.

1. On **Set up device**, set up your passkey. Create a passkey with biometric data like your face or fingerprint, with a device pin, or by inserting the FIDO security key into your computer's USB port and tapping it.

1. Follow the instructions on your browser to choose a passkey provider or where you want to store your passkey to use across your devices.

1. Choose **Continue**.

You have now registered your passkey for use with AWS. The next time you use your root user credentials to sign in, you must authenticate with your passkey to complete the sign-in process.

For help troubleshooting issues with your FIDO security key, see [Troubleshoot Passkeys and FIDO Security Keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/troubleshoot_mfa-fido.html).

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user-privileged-task.html

   ```bash
   aws sts assume-root \
     --target-principal {{111122223333}} \
     --task-policy-arn arn={{arn:aws:iam::aws:policy/root-task/IAMDeleteRootUserCredentials}} \
     --duration-seconds {{900}}
   ```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/enable-fido-mfa-for-root.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/enable-fido-mfa-for-root.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user-privileged-task.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the borrowed command launches a centralized-root-access session scoped by task-policy-arn, and the donor page lists deactivating multi-factor authentication (MFA) among the root user credentials that its Delete root user credentials task removes from a member account.
- Figure not reproduced: the source page has an image (Security credentials in the navigation menu); the steps above describe the same screen.

## Related

- [identities](./README.md)
- [Multi-factor authentication for AWS account root user](./enable-mfa-for-root.md)
- [Enable a virtual MFA device for the root user (console)](./enable-virt-mfa-for-root.md)
