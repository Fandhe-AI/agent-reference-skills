---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/troubleshoot_mfa-fido.html
---

# Troubleshoot Passkeys and FIDO Security Keys

## Signature / Usage

Use the information here to help you diagnose common issues that you might encounter when working with FIDO2 security keys.

### I can't enable my FIDO security key

Consult the following solutions depending on your status as an IAM user or system administrator

#### IAM users

If you can't enable your FIDO security key, check the following:
- Are you using a supported configuration?

  IAM supports FIDO2 security devices that connect to your devices through USB, Bluetooth, or NFC. IAM also supports platform authenticators such as TouchID or FaceID. IAM does not support local passkey registration for Windows Hello. To create and use passkeys, Windows users should use [cross-device authentication](https://passkeys.dev/docs/reference/terms/#cross-device-authentication-cda) where you use a passkey from one device like a mobile device or hardware security key to sign in on another device like a laptop.

  For information on devices and browsers you can use with WebAuthn and AWS, see [Supported configurations for using passkeys and security keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_fido_supported_configurations.html).
- Are you using any browser plugins?

  AWS does not support the use of plugins to add WebAuthn browser support. Instead, use a browser that offers native support of the WebAuthn standard.

  Even if you're using a supported browser, you may have a plugin that is incompatible with WebAuthn. An incompatible plugin may prevent you from enabling and using your FIDO-compliant security key. Disable any plugins that might be incompatible and restart your browser. Then, retry enabling the FIDO security key.
- Do you have the appropriate permissions?

  If you don't have any of the above compatibility issues, you may not have the appropriate permissions. Contact your system administrator. 

#### System administrators

If your IAM users can't enable their FIDO security keys despite using a supported configuration, check their permissions. For a detailed example, see [IAM tutorial: Permit users to manage their credentials and MFA settings](https://docs.aws.amazon.com/IAM/latest/UserGuide/tutorial_users-self-manage-mfa-and-creds.html).

### I can't sign in using my FIDO security key

If you can't sign in to the AWS Management Console using your FIDO security key, first see [Supported configurations for using passkeys and security keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_fido_supported_configurations.html). If you're using a supported configuration but cannot sign in, contact your system administrator for assistance. 

### I lost or broke my FIDO security key

Up to **eight** MFA devices of any combination of the [currently supported MFA types](https://aws.amazon.com/iam/features/mfa/) can be assigned to a user. With multiple MFA devices, you only need one MFA device to sign in to the AWS Management Console. Replacing a FIDO security key is similar to replacing a hardware TOTP token. If you lose or break any type of MFA device, see [Recover an MFA protected identity in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_lost-or-broken.html).

### Other issues

If you have an issue with FIDO security keys that is not covered here, do one of the following:
- IAM users: Contact your system administrator.
- AWS account root users: Contact [AWS Support](https://aws.amazon.com/premiumsupport/).

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_enable_fido.html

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
            "Resource": "*",
            "Condition": {
                "BoolIfExists": {
                    "aws:MultiFactorAuthPresent": "false"
                }
            }
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/troubleshoot_mfa-fido.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/troubleshoot_mfa-fido.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_enable_fido.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because the page says that a security key cannot be enabled without the appropriate permissions, and the borrowed policy lets an IAM user manage their own MFA devices.

## Related

- [README](./README.md)
- [Troubleshoot IAM policies](./troubleshoot-policies.md)
- [Troubleshoot IAM roles](./troubleshoot-roles.md)
