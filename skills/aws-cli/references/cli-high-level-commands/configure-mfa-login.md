---
source: https://docs.aws.amazon.com/cli/latest/reference/configure/mfa-login.html
---


# mfa-login

## Signature / Usage

### Description

This command gets temporary AWS security credentials for use with the AWS CLI and SDK, and places them in an AWS profile. It will use a long-lived IAM user access key, and the MFA code from either a virtual TOTP MFA device, or a hardware OTP authenticator to call STS get-session-token to get the temporary credentials. If no default profile exists, the command will prompt you to provide your AWS credentials first.

Note: This command currently supports only hardware or software based one-time password (OTP) authenticators. Passkeys and U2F devices are not currently supported.

### Synopsis

```bash
aws configure mfa-login [--profile profile-name] [--update-profile profile-to-update] [--duration-seconds seconds] [--serial-number mfa-serial-number]
```

### Examples

**Example 1: To create a new profile with temporary MFA credentials**

The following `mfa-login` example creates a new profile with temporary credentials obtained using MFA authentication.

```bash
aws configure mfa-login
```

Output:

```
MFA serial number or ARN: arn:aws:iam::123456789012:mfa/MFADeviceName
MFA token code: 123456
Profile to update [session-MFADeviceName]:
Temporary credentials written to profile 'session-MFADeviceName'
Credentials will expire at 2023-05-19 18:06:10 UTC
To use these credentials, specify --profile session-MFADeviceName when running AWS CLI commands
```

**Example 2: To create credentials when no default profile exists**

The following `mfa-login` example prompts you for your AWS credentials first if you don’t have a default profile configured.

```bash
aws configure mfa-login
```

Output:

```
No default profile found. Please provide your AWS credentials:
AWS Access Key ID: AKIAIOSFODNN7EXAMPLE
AWS Secret Access Key: wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY
MFA serial number or ARN: arn:aws:iam::123456789012:mfa/MFADeviceName
MFA token code: 123456
Profile to update [session-MFADeviceName]:
Temporary credentials written to profile 'session-MFADeviceName'
Credentials will expire at 2023-05-19 18:06:10 UTC
To use these credentials, specify --profile session-MFADeviceName when running AWS CLI commands
```

**Example 3: To update an existing profile with temporary MFA credentials**

The following `mfa-login` example updates an existing profile with temporary credentials obtained using MFA authentication.

```bash
aws configure mfa-login \
    --profile myprofile \
    --update-profile mfaprofile
```

Output:

```
MFA token code: 123456
Temporary credentials written to profile 'mfaprofile'
Credentials will expire at 2023-05-19 18:06:10 UTC
To use these credentials, specify --profile mfaprofile when running AWS CLI commands
```

**Note:** This command currently supports only hardware or software based one-time password (OTP) authenticators. Passkeys and U2F devices are not currently supported with this command.

For more information, see [Using Multi-Factor Authentication (MFA) in AWS](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa.html) in the *AWS IAM User Guide*.

### Examples

**Example 1: To create a new profile with temporary MFA credentials**

The following `mfa-login` example creates a new profile with temporary credentials obtained using MFA authentication.

```bash
aws configure mfa-login
```

Output:

```
MFA serial number or ARN: arn:aws:iam::123456789012:mfa/user
MFA token code: 123456
Profile to update [session-12345]:
Temporary credentials written to profile 'session-12345'
Credentials will expire at 2023-05-19 18:06:10 UTC
To use these credentials, specify --profile session-12345 when running AWS CLI commands
```

For more information, see [AWS Multi-factor authentication in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa.html) in the *IAM User Guide*.

**Example 2: To update an existing profile with temporary MFA credentials**

The following `mfa-login` example updates an existing profile with temporary credentials obtained using MFA authentication.

```bash
aws configure mfa-login \
    --profile myprofile \
    --update-profile mytemp
```

Output:

```
MFA token code: 123456
Temporary credentials written to profile 'mytemp'
Credentials will expire at 2023-05-19 18:06:10 UTC
To use these credentials, specify --profile mytemp when running AWS CLI commands
```

For more information, see [AWS Multi-factor authentication in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa.html) in the *IAM User Guide*.

**Example 3: To create credentials when no default profile exists**

The following `mfa-login` example prompts you for your AWS credentials first if you don’t have a default profile configured.

```bash
aws configure mfa-login
```

Output:

```
No default profile found. Please provide your AWS credentials:
AWS Access Key ID: AKIAIOSFODNN7EXAMPLE
AWS Secret Access Key: wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY
MFA serial number or ARN: arn:aws:iam::123456789012:mfa/user
MFA token code: 123456
Profile to update [session-12345]:
Temporary credentials written to profile 'session-12345'
Credentials will expire at 2023-05-19 18:06:10 UTC
To use these credentials, specify --profile session-12345 when running AWS CLI commands
```

**Note:** This command currently supports only hardware or software based one-time password (OTP) authenticators. Passkeys and U2F devices are not currently supported.

For more information, see [AWS Multi-factor authentication in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa.html) in the *IAM User Guide*.

## Options / Props

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--update-profile` | string | no | The profile to update with temporary credentials. If not provided, a default name will be generated. |
| `--duration-seconds` | integer | no | The duration, in seconds, that the credentials should remain valid. Minimum is 900 seconds (15 minutes), maximum is 129600 seconds (36 hours). |
| `--serial-number` | string | no | The ARN or serial number of the MFA device associated with the IAM user. If not provided, will use the mfa_serial from the profile configuration. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/configure/mfa-login.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/configure/mfa-login.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are listed in the Options / Props table; the source lists them as prose, not as a table.
- The example keys and account IDs are the AWS placeholder values from the source. The source page repeats the Examples section with different placeholders; both are kept in source order.

## Related

- [cli-high-level-commands](./README.md)
- [configure-add-model](./configure-add-model.md)
- [configure-agent-toolkit](./configure-agent-toolkit.md)
- [configure-export-credentials](./configure-export-credentials.md)
- [configure-get](./configure-get.md)
- [configure-import](./configure-import.md)
- [configure-list](./configure-list.md)
- [configure-list-profiles](./configure-list-profiles.md)
- [configure-set](./configure-set.md)
- [configure-sso](./configure-sso.md)
- [configure-sso-session](./configure-sso-session.md)
