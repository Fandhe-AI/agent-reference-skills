---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/security-creds.html
---

# AWS security credentials

## Signature / Usage

When you interact with AWS, you specify your AWS *security credentials* to verify who you are and whether you have permission to access the resources that you are requesting. AWS uses the security credentials to authenticate and authorize your requests.

For example, if you want to download a protected file from an Amazon Simple Storage Service (Amazon S3) bucket, your credentials must allow that access. If your credentials don't show you are authorized to download the file, AWS denies your request. However, your AWS security credentials aren't required for you to download a file in an Amazon S3 bucket that is publicly shared.

There are different types of users in AWS, each with their own security credentials:
- **Account owner (root user)** — The user who created the AWS account and has full access.
- **AWS IAM Identity Center users** — Users managed in AWS IAM Identity Center.
- **Federated principals** — Users from external identity providers who are granted temporary access to AWS through federation. For more information about federated identities, see [Identity providers and federation into AWS](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers.html).
- **IAM users** — Individual users created within the AWS Identity and Access Management (IAM) service.

Users have either long-term or temporary security credentials. Root user, IAM user, and access keys have long-term security credentials that do not expire. To protect long-term credentials have processes in place to [manage access keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_access-keys.html), [change passwords](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_passwords.html), and [enable MFA](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa.html).

To simplify managing root user credentials across member accounts in AWS Organizations, you can centrally secure the root user credentials of your AWS accounts managed using AWS Organizations. [Centrally manage root access for member accounts](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user.html#id_root-user-access-management) lets you centrally remove and prevent long-term root user credential recovery, preventing unintended root access at scale.

IAM roles, users in AWS IAM Identity Center, and AWS STS federated user principals have temporary security credentials. Temporary security credentials expire after a defined period of time. Signing out does not invalidate credentials that have already been issued; to stop their use before they expire, you must explicitly remove permissions or revoke them. Temporary credentials work almost identically to long-term credentials, with the following differences:
- Temporary security credentials are *short-term*, as the name implies. They can be configured to last for anywhere from a few minutes to several hours. After the credentials expire, AWS no longer recognizes them or allows any kind of access from API requests made with them.
- Temporary security credentials are not stored with the user but are generated dynamically and provided to the user when requested. When (or even before) the temporary security credentials expire, the user can request new credentials, as long as the user requesting them still has permissions to do so.

As a result, temporary credentials have the following advantages over long-term credentials:
- You do not have to distribute or embed long-term AWS security credentials with an application.
- You can provide access to your AWS resources to users without having to define an AWS identity for them. Temporary credentials are the basis for [roles and identity federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles.html).
- The temporary security credentials have a limited lifetime, so you do not have to update them or explicitly revoke them when they're no longer needed. After temporary security credentials expire, they cannot be reused. You can specify how long the credentials are valid, up to a maximum limit.

### Security considerations

We recommend that you consider the following information when determining the security provisions for your AWS account:
- When you create an AWS account, we create the account root user. The credentials of the root user (account owner) allow full access to all resources in the account. The first task you perform with the root user is to grant another user administrative permissions to your AWS account so that you minimize the usage of the root user.
- Multi-factor authentication (MFA) provides an extra level of security for users who can access your AWS account. For additional security, we recommend that you require MFA on the AWS account root user credentials and all IAM users. For more information, see [AWS Multi-factor authentication in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa.html).
- AWS requires different types of security credentials, depending on how you access AWS and what type of AWS user you are. For example, you use sign-in credentials for the AWS Management Console while you use access keys to make programmatic calls to AWS. For help determining your user type and sign-in page, see [What is AWS Sign-In](https://docs.aws.amazon.com/signin/latest/userguide/what-is-sign-in.html) in the *AWS Sign-In User Guide*.
- You can't attach identity-based policies to the root user to deny it access to resources explicitly. Other policy types can still limit the root user, such as an AWS Organizations [service control policy (SCP)](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_type-auth.html) and a resource control policy (RCP) (see `references/access-management/access-policies.md`).
  - Note: the source states "You can only use an AWS Organizations service control policy (SCP) to limit the permissions of the root user"; this page states the narrower, accurate form above.
- If you forget or lose your root user password, you must have access to the email address associated with your account in order to reset it.
- If you lose your root user access keys, you must be able to sign in to your account as the root user to create new ones.
- Do not use the root user for your everyday tasks. Use it to perform the tasks that only the root user can perform. For the complete list of tasks that require you to sign in as the root user, see [Tasks that require root user credentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user.html#root-user-tasks).
- Security credentials are account-specific. If you have access to multiple AWS accounts, you have separate credentials for each account.
- [Policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html) determine what actions a user, role, or member of a user group can perform, on which AWS resources, and under what conditions. Using policies you can securely control access to AWS services and resources in your AWS account. If you must modify or revoke permissions in response to a security event, you delete or modify the policies instead of making changes directly to the identity.
- Be sure to save the sign-in credentials for your *Emergency Access* IAM user and any access keys you created for programmatic access in a secure location. If you lose your access keys, you must sign in to your account to create new ones.
- We strongly recommend that you use temporary credentials provided by IAM roles and federated principals instead of the long-term credentials provided by IAM users and access keys.

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/security-iam-awsmanpol.html

```json
{
	"Version":"2012-10-17",
	"Statement": [
		{
			"Sid": "DenyAllOtherActionsOnAnyResource",
			"Effect": "Deny",
			"NotAction": [
				"iam:DeleteAccessKey",
				"iam:DeleteSigningCertificate",
				"iam:DeleteLoginProfile",
				"iam:DeactivateMFADevice",
				"iam:ListAccessKeys",
				"iam:ListSigningCertificates",
				"iam:GetLoginProfile",
				"iam:ListMFADevices",
				"iam:GetUser",
				"iam:GetAccessKeyLastUsed"
			],
						  
			"Resource": "*"
		},
		{
			"Sid": "DenyDeletingRootUserCredentialsOnNonRootUserResource",
			"Effect": "Deny",
			"Action": [
				"iam:DeleteAccessKey",
				"iam:DeleteSigningCertificate",
				"iam:DeleteLoginProfile",
				"iam:DeactivateMFADevice",
				"iam:ListAccessKeys",
				"iam:ListSigningCertificates",
				"iam:GetLoginProfile",
				"iam:ListMFADevices",
				"iam:GetUser",
				"iam:GetAccessKeyLastUsed"
			],
						  
			"NotResource": "arn:aws:iam::*:root"
		}
	]
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/security-creds.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/security-creds.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/security-iam-awsmanpol.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the page describes root user long-term credentials and centrally managing root access for member accounts, and the borrowed policy is the `IAMDeleteRootUserCredentials` AWS managed policy used for that.
- Source inconsistency: the source says temporary security credentials expire "after a defined period of time or when the user ends their session"; the IAM documentation on disabling permissions for temporary credentials (https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_disable-perms.html, see `references/identities/id-credentials-temp-control-access-disable-perms.md`) states they are valid until they expire, and that stopping their use earlier requires changing permissions or revoking them. This page therefore omits the sign-out clause.
- Caution: the borrowed policy is an AWS managed policy shown as published; its `"Resource": "*"` / `NotAction` Deny statements are intentionally broad and must not be narrowed or replaced: root-task policies are the AWS managed policy that `sts:AssumeRoot` requires as `TaskPolicyArn` (a customer managed policy cannot substitute).

## Related

- [security](./README.md)
- [Programmatic access with AWS security credentials](./security-creds-programmatic-access.md)
- [AWS security audit guidelines](./security-audit-guide.md)
- [AWS managed policies for AWS Identity and Access Management, IAM Access Analyzer, and account access manager](./security-iam-awsmanpol.md)
- [AWS account root user](../identities/id-root-user.md)
- [AWS Multi-factor authentication in IAM](../identities/id-credentials-mfa.md)
- [Temporary security credentials in IAM](../identities/id-credentials-temp.md)
