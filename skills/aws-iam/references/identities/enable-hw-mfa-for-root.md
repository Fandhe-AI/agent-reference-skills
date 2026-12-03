---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/enable-hw-mfa-for-root.html
---

# Enable a hardware TOTP token for the root user (console)

## Signature / Usage

You can configure and enable a physical MFA device for your root user from the AWS Management Console only, not from the AWS CLI or AWS API.

> [!NOTE]
> You might see different text, such as **Sign in using MFA** and **Troubleshoot your authentication device**. However, the same features are provided. In either case, if you cannot verify your account email address and phone number using alternative factors of authentication, contact [AWS Support](https://aws.amazon.com/forms/aws-mfa-support) to delete your MFA setting.

**To enable a hardware TOTP token for your root user (console)**

1. Open the [AWS Management Console](https://console.aws.amazon.com/) and sign in using your root user credentials.

   For instructions, see [Sign in to the AWS Management Console as the root user](https://docs.aws.amazon.com/signin/latest/userguide/introduction-to-root-user-sign-in-tutorial.html) in the *AWS Sign-In User Guide*.

1. On the right side of the navigation bar, choose your account name, and then choose **Security credentials**.  

1. Expand the **Multi-factor authentication (MFA)** section.

1. Choose **Assign MFA device**.

1. In the wizard, type a **Device name**, choose **Hardware TOTP token**, and then choose **Next**.

1. In the **Serial number** box, type the serial number that is found on the back of the MFA device.

1. In the **MFA code 1** box, type the six-digit number displayed by the MFA device. You might need to press the button on the front of the device to display the number.  

1. Wait 30 seconds while the device refreshes the code, and then type the next six-digit number into the **MFA code 2** box. You might need to press the button on the front of the device again to display the second number.

1. Choose **Add MFA**. The MFA device is now associated with the AWS account.

   > [!IMPORTANT]
   > Submit your request immediately after generating the authentication codes. If you generate the codes and then wait too long to submit the request, the MFA device successfully associates with the user but the MFA device becomes out of sync. This happens because time-based one-time passwords (TOTP) expire after a short period of time. If this happens, you can [resync the device](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_sync.html).

   The next time you use your root user credentials to sign in, you must type a code from the MFA device.

Adapted (not in the official docs): the source page has no code and the MFA registration steps are console-only, so the example below borrows the `IAMAuditRootUserCredentials` task policy from the centralized root access page to audit a member account's root MFA devices; it does not register or enable MFA.

   ```bash
   aws sts assume-root \
     --target-principal {{111122223333}} \
     --task-policy-arn arn={{arn:aws:iam::aws:policy/root-task/IAMAuditRootUserCredentials}} \
     --duration-seconds {{900}}
   ```

After the session starts, run [list-mfa-devices](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/list-mfa-devices.html) with the returned `SessionToken`, `AccessKeyId`, and `SecretAccessKey`.

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/enable-hw-mfa-for-root.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/enable-hw-mfa-for-root.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet adapted from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user-privileged-task.html (retrieved 2026-12-02): the source page has no code and registering MFA for the root user is console-only; the borrowed example uses the `IAMAuditRootUserCredentials` task policy listed on the donor page (the page's `IAMDeleteRootUserCredentials` example, which deletes root credentials, was removed as unrelated) to audit MFA devices of a member account's root user via `list-mfa-devices`. It applies only to member accounts under centralized root access and does not enable MFA.
- Figure not reproduced: the source page has an image (Security credentials in the navigation menu); the steps above describe the same screen.
- Figure not reproduced: the source page has an image (IAM Dashboard, MFA Device); the steps above describe the same screen.

## Related

- [identities](./README.md)
- [Enable a virtual MFA device for the root user (console)](./enable-virt-mfa-for-root.md)
- [Change the password for the AWS account root user](./root-user-password.md)
