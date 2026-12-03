---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_enable_cliapi.html
---

# Assign MFA devices in the AWS CLI or AWS API

## Signature / Usage

You can use AWS CLI commands or AWS API operations to enable a virtual MFA device for an IAM user. You cannot enable an MFA device for the AWS account root user with the AWS CLI, AWS API, Tools for Windows PowerShell, or any other command line tool. However, you can use the AWS Management Console to enable an MFA device for the root user.

When you enable an MFA device from the AWS Management Console, the console performs multiple steps for you. If you instead create a virtual device using the AWS CLI, Tools for Windows PowerShell, or AWS API, then you must perform the steps manually and in the correct order. For example, to create a virtual MFA device, you must create the IAM object and extract the code as either a string or a QR code graphic. Then you must sync the device and associate it with an IAM user. See the **Examples** section of [New-IAMVirtualMFADevice](https://docs.aws.amazon.com/powershell/latest/reference/Index.html?page=New-IAMVirtualMFADevice.html&tocid=New-IAMVirtualMFADevice) for more details. For a physical device, you skip the creation step and go directly to syncing the device and associating it with the user.

You can attach tags to your IAM resources, including virtual MFA devices, to identify, organize, and control access to them. You can tag virtual MFA devices only when you use the AWS CLI or AWS API.

An IAM user using the SDK or CLI can enable an additional MFA device by calling [`EnableMFADevice`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_EnableMFADevice.html) or deactivate an existing MFA device by calling [`DeactivateMFADevice`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeactivateMFADevice.html). To do this successfully, they must first call [`GetSessionToken`](https://docs.aws.amazon.com/STS/latest/APIReference/API_GetSessionToken.html) and submit MFA codes with an existing MFA device. This call returns temporary security credentials that can then be used to sign API operations that require MFA authentication. For an example request and response, see [`GetSessionToken`—temporary credentials for users in untrusted environments](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_request.html#api_getsessiontoken).

**To create the virtual device entity in IAM to represent a virtual MFA device**  
These commands provide an ARN for the device that is used in place of a serial number in many of the following commands.
- AWS CLI: [`aws iam create-virtual-mfa-device`](https://docs.aws.amazon.com/cli/latest/reference/iam/create-virtual-mfa-device.html)
- AWS API: [`CreateVirtualMFADevice`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateVirtualMFADevice.html)

**To enable an MFA device for use with AWS**  
These commands synchronize the device with AWS and associate it with a user. If the device is virtual, use the ARN of the virtual device as the serial number.

> [!IMPORTANT]
> Submit your request immediately after generating the authentication codes. If you generate the codes and then wait too long to submit the request, the MFA device successfully associates with the user but the MFA device becomes out of sync. This happens because time-based one-time passwords (TOTP) expire after a short period of time. If this happens, you can resynchronize the device using the commands described below.
- AWS CLI: [`aws iam enable-mfa-device`](https://docs.aws.amazon.com/cli/latest/reference/iam/enable-mfa-device.html)
- AWS API: [`EnableMFADevice`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_EnableMFADevice.html)

**To deactivate a device**  
Use these commands to disassociate the device from the user and deactivate it. If the device is virtual, use the ARN of the virtual device as the serial number. You must also separately delete the virtual device entity.
- AWS CLI: [`aws iam deactivate-mfa-device`](https://docs.aws.amazon.com/cli/latest/reference/iam/deactivate-mfa-device.html)
- AWS API: [`DeactivateMFADevice`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeactivateMFADevice.html)

**To list virtual MFA device entities**  
Use these commands to list virtual MFA device entities.
- AWS CLI: [`aws iam list-virtual-mfa-devices`](https://docs.aws.amazon.com/cli/latest/reference/iam/list-virtual-mfa-devices.html)
- AWS API: [`ListVirtualMFADevices`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListVirtualMFADevices.html)

**To tag a virtual MFA device**  
Use these commands to tag a virtual MFA device.
- AWS CLI: [`aws iam tag-mfa-device`](https://docs.aws.amazon.com/cli/latest/reference/iam/tag-mfa-device.html)
- AWS API: [`TagMFADevice`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_TagMFADevice.html)

**To list tags for a virtual MFA device**  
Use these commands to list the tags attached to a virtual MFA device.
- AWS CLI: [`aws iam list-mfa-device-tags`](https://docs.aws.amazon.com/cli/latest/reference/iam/list-mfa-device-tags.html)
- AWS API: [`ListMFADeviceTags`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListMFADeviceTags.html)

**To untag a virtual MFA device**  
Use these commands to remove tags attached to a virtual MFA device.
- AWS CLI: [`aws iam untag-mfa-device`](https://docs.aws.amazon.com/cli/latest/reference/iam/untag-mfa-device.html)
- AWS API: [`UntagMFADevice`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_UntagMFADevice.html)

**To resynchronize an MFA device**  
Use these commands if the device is generating codes that are not accepted by AWS. If the device is virtual, use the ARN of the virtual device as the serial number.
- AWS CLI: [`aws iam resync-mfa-device`](https://docs.aws.amazon.com/cli/latest/reference/iam/resync-mfa-device.html)
- AWS API: [`ResyncMFADevice`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ResyncMFADevice.html)

**To delete a virtual MFA device entity in IAM**  
After the device is disassociated from the user, you can delete the device entity.
- AWS CLI: [`aws iam delete-virtual-mfa-device`](https://docs.aws.amazon.com/cli/latest/reference/iam/delete-virtual-mfa-device.html)
- AWS API: [`DeleteVirtualMFADevice`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteVirtualMFADevice.html)

**To recover a virtual MFA device that is lost or not working**  
Sometimes, a user's device that hosts the virtual MFA app is lost, replaced, or not working. When this happens, the user can't recover it on their own. The user must contact an administrator to deactivate the device. For more information, see [Recover an MFA protected identity in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_lost-or-broken.html).

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_sample-code.html

```
aws sts get-session-token \
    --duration-seconds {{900}} \
    --serial-number {{"YourMFADeviceSerialNumber"}} \
    --token-code {{123456}}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_enable_cliapi.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_enable_cliapi.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa_sample-code.html (retrieved 2026-12-02): the AWS CLI call that gets temporary credentials with an MFA device (`aws sts get-session-token`), the follow-up of enabling a virtual MFA device from the AWS CLI.
- The procedures include commands that deactivate and delete MFA devices (`aws iam deactivate-mfa-device`, `aws iam delete-virtual-mfa-device`); they remove the device from the IAM user.

## Related

- [identities](./README.md)
- [AWS Multi-factor authentication in IAM](./id-credentials-mfa.md)
- [Assign a virtual MFA device in the AWS Management Console](./id-credentials-mfa-enable-virtual.md)
- [Sample code: Requesting credentials with multi-factor authentication](./id-credentials-mfa-sample-code.md)
