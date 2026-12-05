---
source: https://docs.aws.amazon.com/rolesanywhere/latest/userguide/security_iam_troubleshoot.html
---

# Troubleshooting IAM Roles Anywhere identity and access

## Signature / Usage

Use the following information to help you diagnose and fix common issues that you might encounter when working with IAM Roles Anywhere and IAM.

**Topics**
- [I am not authorized to perform an action in IAM Roles Anywhere](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/security_iam_troubleshoot.html#security_iam_troubleshoot-no-permissions)
- [I am not authorized to perform iam:PassRole](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/security_iam_troubleshoot.html#security_iam_troubleshoot-passrole)
- [I want to view my access keys](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/security_iam_troubleshoot.html#security_iam_troubleshoot-access-keys)
- [I'm an administrator and want to allow others to access IAM Roles Anywhere](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/security_iam_troubleshoot.html#security_iam_troubleshoot-admin-delegate)
- [I want to allow people outside of my AWS account to access my IAM Roles Anywhere resources](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/security_iam_troubleshoot.html#security_iam_troubleshoot-cross-account-access)
- [Invalidating a IAM Roles Anywhere session](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/security_iam_troubleshoot.html#security_iam_troubleshoot-invalidate-session)

### I am not authorized to perform an action in IAM Roles Anywhere

If the AWS Management Console tells you that you're not authorized to perform an action, then you must contact your administrator for assistance. Your administrator is the person that provided you with your user name and password.

The following example error occurs when the `mateojackson` IAM user tries to use the console to view details about a fictional `{{my-example-widget}}` resource but does not have the fictional `rolesanywhere:{{GetWidget}}` permissions.

```text
User: arn:aws:iam::123456789012:user/mateojackson is not authorized to perform: rolesanywhere:{{GetWidget}} on resource: {{my-example-widget}}
```

In this case, Mateo asks his administrator to update his policies to allow him to access the `{{my-example-widget}}` resource using the `rolesanywhere:{{GetWidget}}` action.

### I am not authorized to perform iam:PassRole

If you receive an error that you're not authorized to perform the `iam:PassRole` action, your policies must be updated to allow you to pass a role to IAM Roles Anywhere.

Some AWS services allow you to pass an existing role to that service instead of creating a new service role or service-linked role. To do this, you must have permissions to pass the role to the service.

The following example error occurs when an IAM user named `marymajor` tries to use the console to perform an action in IAM Roles Anywhere. However, the action requires the service to have permissions that are granted by a service role. Mary does not have permissions to pass the role to the service.

```
User: arn:aws:iam::123456789012:user/marymajor is not authorized to perform: iam:PassRole
```

In this case, Mary's policies must be updated to allow her to perform the `iam:PassRole` action.

If you need help, contact your AWS administrator. Your administrator is the person who provided you with your sign-in credentials.

### I want to view my access keys

After you create your IAM user access keys, you can view your access key ID at any time. However, you can't view your secret access key again. If you lose your secret key, you must create a new access key pair. 

Access keys consist of two parts: an access key ID (for example, `AKIAIOSFODNN7EXAMPLE`) and a secret access key (for example, `wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY`). Like a user name and password, you must use both the access key ID and secret access key together to authenticate your requests. Manage your access keys as securely as you do your user name and password.

> [!IMPORTANT]
> Do not provide your access keys to a third party, even to help [find your canonical user ID](https://docs.aws.amazon.com/accounts/latest/reference/manage-acct-identifiers.html#FindCanonicalId). By doing this, you might give someone permanent access to your AWS account.

When you create an access key pair, you are prompted to save the access key ID and secret access key in a secure location. The secret access key is available only at the time you create it. If you lose your secret access key, you must add new access keys to your IAM user. You can have a maximum of two access keys. If you already have two, you must delete one key pair before creating a new one. To view instructions, see [Managing access keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_access-keys.html#Using_CreateAccessKey) in the *IAM User Guide*.

### I'm an administrator and want to allow others to access IAM Roles Anywhere

To allow others to access IAM Roles Anywhere, you must grant permission to the people or applications that need access. If you are using AWS IAM Identity Center to manage people and applications, you assign permission sets to users or groups to define their level of access. Permission sets automatically create and assign IAM policies to IAM roles that are associated with the person or application. For more information, see [Permission sets](https://docs.aws.amazon.com/singlesignon/latest/userguide/permissionsetsconcept.html) in the *AWS IAM Identity Center User Guide*.

If you are not using IAM Identity Center, you must create IAM entities (users or roles) for the people or applications that need access. You must then attach a policy to the entity that grants them the correct permissions in IAM Roles Anywhere. After the permissions are granted, provide the credentials to the user or application developer. They will use those credentials to access AWS. To learn more about creating IAM users, groups, policies, and permissions, see [IAM Identities](https://docs.aws.amazon.com/IAM/latest/UserGuide/id.html) and [Policies and permissions in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html) in the *IAM User Guide*.

### I want to allow people outside of my AWS account to access my IAM Roles Anywhere resources

You can create a role that users in other accounts or people outside of your organization can use to access your resources. You can specify who is trusted to assume the role. For services that support resource-based policies or access control lists (ACLs), you can use those policies to grant people access to your resources.

To learn more, consult the following:
- To learn whether IAM Roles Anywhere supports these features, see [How IAM Roles Anywhere works with IAM](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/security_iam_service-with-iam.html).
- To learn how to provide access to your resources across AWS accounts that you own, see [Providing access to an IAM user in another AWS account that you own](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_common-scenarios_aws-accounts.html) in the *IAM User Guide*.
- To learn how to provide access to your resources to third-party AWS accounts, see [Providing access to AWS accounts owned by third parties](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_common-scenarios_third-party.html) in the *IAM User Guide*.
- To learn how to provide access through identity federation, see [Providing access to externally authenticated users (identity federation)](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_common-scenarios_federated-users.html) in the *IAM User Guide*.
- To learn the difference between using roles and resource-based policies for cross-account access, see [Cross account resource access in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies-cross-account-resource-access.html) in the *IAM User Guide*.

### Invalidating a IAM Roles Anywhere session

You can invalidate a IAM Roles Anywhere session if you need to revoke access for certificates issued by AWS Private Certificate Authority (AWS Private CA) or another certificate authority.

**To invalidate a IAM Roles Anywhere session**

1. To get an updated certificate revocation list (CRL), do one of the following:
   - If you use AWS Private CA, revoke the certificate in AWS Private CA and obtain the CRL that it publishes (see the AWS Private CA documentation). The link to "Revoking IAM role session permissions" in the original page is a separate procedure for existing role sessions; see the note below.
   - If you use a different certificate authority:

     1. Follow their documentation for revoking certificate access and invalidating sessions.

     1. Request a new CRL from your certificate authority.

1. After you get your updated CRL, import it using one of the following:
   - The [ImportCrl](https://docs.aws.amazon.com/rolesanywhere/latest/APIReference/API_ImportCrl.html) API operation
   - The [import-crl](https://docs.aws.amazon.com/cli/latest/reference/rolesanywhere/import-crl.html) AWS CLI command

## Notes

- Source: https://docs.aws.amazon.com/rolesanywhere/latest/userguide/security_iam_troubleshoot.html (Markdown twin https://docs.aws.amazon.com/rolesanywhere/latest/userguide/security_iam_troubleshoot.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-04)
- The access key IDs in the examples are the placeholders of the AWS documentation (`AKIAIOSFODNN7EXAMPLE`); they are not real credentials.

- Corrected from the official docs: the original step 1 points to "Revoking IAM role session permissions" as the place to get a CRL. That IAM page covers revoking permissions of already-issued role sessions, not certificate revocation or CRL retrieval. Certificate revocation and CRL retrieval (AWS Private CA or another CA) and existing-session revocation are two separate procedures.
- Importing a CRL does not revoke credentials already issued. To revoke permissions of existing role sessions, use the separate role-session revocation operation described in [Revoking IAM role session permissions](../identities/id-roles-use-revoke-sessions.md).

## Related

- [roles-anywhere](./README.md)
- [Identity and access management for IAM Roles Anywhere](./security-iam.md)
- [How IAM Roles Anywhere works with IAM](./security-iam-service-with-iam.md)
