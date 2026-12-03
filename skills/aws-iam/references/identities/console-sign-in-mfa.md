---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/console_sign-in-mfa.html
---

# MFA enabled sign-in

## Signature / Usage

Users who are configured with [multi-factor authentication (MFA)](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa.html) devices must use their MFA devices to sign in to the AWS Management Console. After the user enters their sign-in credentials, AWS checks the user's account to see if MFA is required for that user.

> [!IMPORTANT]
> If you use access key and secret key credentials for direct AWS Management Console access with the AWS STS [`GetFederationToken`](https://docs.aws.amazon.com/STS/latest/APIReference/API_GetFederationToken.html) API call, MFA will NOT be required. For more information, see [Using access keys and secret key credentials for console access](https://docs.aws.amazon.com/IAM/latest/UserGuide/securing_access-keys.html#console-access-security-keys).

The following topics provide information on how users complete signing in when MFA is required.

**Topics**
- [Multiple MFA devices enabled](https://docs.aws.amazon.com/IAM/latest/UserGuide/console_sign-in-mfa.html#console_sign-in-multiple-mfa)
- [FIDO security key](https://docs.aws.amazon.com/IAM/latest/UserGuide/console_sign-in-mfa.html#console_sign-in-mfa-fido)
- [Virtual MFA device](https://docs.aws.amazon.com/IAM/latest/UserGuide/console_sign-in-mfa.html#console_sign-in-mfa-virtual)
- [Hardware TOTP token](https://docs.aws.amazon.com/IAM/latest/UserGuide/console_sign-in-mfa.html#console_sign-in-mfa-hardware)

### Multiple MFA devices enabled

If a user signs in to the AWS Management Console as an AWS account root user or IAM user with multiple MFA devices enabled for that account, they only need to use one MFA device to sign in. After the user authenticates with the user’s password, they select which MFA device type they would like to use to finish authenticating. Then the user is prompted to authenticate with the type of device that they selected.

### FIDO security key

If MFA is required for the user, a second sign-in page appears. The user needs to tap the FIDO security key.

> [!NOTE]
> Google Chrome users should not choose any of the available options on the pop-up that asks to **Verify your identity with amazon.com**. You only need to tap on the security key.

Unlike other MFA devices, FIDO security keys do not go out of sync. Administrators can deactivate a FIDO security key if it's lost or broken. For more information, see [Deactivating MFA devices (console)](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_disable.html#deactive-mfa-console).

For information on browsers that support WebAuthn and FIDO-compliant devices that AWS supports, see [Supported configurations for using passkeys and security keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_fido_supported_configurations.html).

### Virtual MFA device

If MFA is required for the user, a second sign-in page appears. In the **MFA code** box, the user must enter the numeric code provided by the MFA application.

If the MFA code is correct, the user can access the AWS Management Console. If the code is incorrect, the user can try again with another code.

A virtual MFA device can go out of sync. If a user cannot sign in to the AWS Management Console after several tries, the user is prompted to synchronize the virtual MFA device. The user can follow the on-screen prompts to synchronize the virtual MFA device. For information about how you can synchronize a device on behalf of a user in your AWS account, see [Resynchronize virtual and hardware MFA devices](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_sync.html).

### Hardware TOTP token

If MFA is required for the user, a second sign-in page appears. In the **MFA code** box, the user must enter the numeric code provided by a hardware TOTP token.

If the MFA code is correct, the user can access the AWS Management Console. If the code is incorrect, the user can try again with another code.

A hardware TOTP token can go out of sync. If a user can't sign in to the AWS Management Console after several tries, the user is prompted to synchronize the MFA token device. The user can follow the on-screen prompts to synchronize the MFA token device. For information about how you can synchronize a device on behalf of a user in your AWS account, see [Resynchronize virtual and hardware MFA devices](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_sync.html).

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users_sign-in.html

```
https://{{My_AWS_Account_ID}}.signin.aws.amazon.com/console/
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/console_sign-in-mfa.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/console_sign-in-mfa.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_users_sign-in.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the page describes console sign-in for IAM users with MFA, and the borrowed fence is the account sign-in URL format that IAM users use.

## Related

- [identities](./README.md)
- [How IAM users sign in to AWS](./id-users-sign-in.md)
- [Create an IAM user in your AWS account](./id-users-create.md)
