---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/addusers.html
---

# Add users to your Identity Center directory

## Signature / Usage

Users and groups that you create in your Identity Center directory are available in IAM Identity Center only. Use the following procedure to add users to your Identity Center directory. Alternatively, you can call the AWS API operation [CreateUser](https://docs.aws.amazon.com/singlesignon/latest/IdentityStoreAPIReference/API_CreateUser.html) to add users.

### Console

**To add a user**

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. Choose **Users**.

1. Choose **Add user** and provide the following required information:

   1. **Username** – This user name is required to sign in to the AWS access portal and cannot be changed later. It must be between 1 and 100 characters.

   1. **Password** – You can either send an email with the password setup instructions (this is the default option) or generate a one-time password. If you are creating an administrative user and you choose to send an email, make sure that you specify an email address that you can access.

      1. **Send an email to this user with password setup instructions** – This option automatically sends the user an email addressed from Amazon Web Services, with the subject line **Invitation to join AWS IAM Identity Center**. The email invites the user on behalf of your company to access the IAM Identity Center AWS access portal, and registers a password. The email invitation will expire in seven days. If this happens, you can resend the email by choosing **Reset password**, and then choosing **Send an email to the user with instructions for resetting the password**. Before the user accepts the invitation, you will see **Send email verification link**, which is meant to verify their email address. However, this step is optional and will disappear after the user accepts the invitation and registers a password.

         > [!NOTE]
         > In certain Regions, IAM Identity Center sends emails to users using Amazon Simple Email Service from another AWS Region. For information about how emails are sent, see [Cross-Region emails with Amazon SES](https://docs.aws.amazon.com/singlesignon/latest/userguide/regions.html#cross-region-calls).
         >
         > All emails sent by the IAM Identity Center service will come from either the address ` no-reply@signin.aws.com` or ` no-reply@login.awsapps.com`. We recommend that you configure your email system so that it accepts emails from these sender email addresses and does not handle them as junk or spam.

      1. **Generate a one-time password that you can share with this user** – This option provides you with the AWS access portal URL and password details that you can manually send to the user from your email address. The user will need to verify their email address. You can initiate the process by choosing **Send email verification link**. The email verification link will expire in seven days. If this happens, you can resend the email verification link by choosing **Reset password**, and then choosing **Generate a one-time password and share the password with the user**.

   1. **Email address** – The email address must be unique.

   1. **Confirm email address**

   1. **First name** – You must enter a name here for automatic provisioning to work. For more information, see [Provision users and groups from an external identity provider using SCIM](https://docs.aws.amazon.com/singlesignon/latest/userguide/provision-automatically.html).

   1. **Last name** – You must enter a name here for automatic provisioning to work.

   1. **Display name**

      > [!NOTE]
      > (Optional) If applicable, you can specify values for additional attributes such as the user's **Microsoft 365 immutable ID** to help provide the user with single sign-on access to certain business applications.

1. Choose **Next**.

1. If applicable, select one or more groups to which you want to add the user, and choose **Next**.

1. Review the information that you specified for **Step 1: Specify user details** and **Step 2: Add user to groups - optional**. Choose **Edit** by either step to make any changes. After you confirm that the correct information is specified for both steps, choose **Add user**.

### AWS CLI

**To add a user**

The following `create-user` command creates a new user in your Identity Center directory.

```
aws identitystore create-user \
    --identity-store-id d-1234567890 \
    --user-name johndoe \
    --name "GivenName=John,FamilyName=Doe" \
    --display-name "John Doe" \
    --emails "Type=work,Value=johndoe@example.com"
```

Output:

```
{
    "UserId": "1234567890-abcdef",
    "IdentityStoreId": "d-1234567890"
}
```

> [!NOTE]
> When you create users with the `create-user` CLI command or the [CreateUser](https://docs.aws.amazon.com/singlesignon/latest/IdentityStoreAPIReference/API_CreateUser.html) API operation, the users do not have passwords. You can update the settings in IAM Identity Center to send these users a verification email after their first attempt to sign on so they can set up a password. If you do not enable this setting, you must generate a one-time password and share it with the user. For more information, see [Email one-time password to users created with API or CLI](https://docs.aws.amazon.com/singlesignon/latest/userguide/userswithoutpwd.html).

> [!NOTE]
> If you use trusted identity propagation with an IAM identity provider, a user that you add in the IAM Identity Center console can sign in to the AWS access portal with an IAM Identity Center credential. The console sets up an IAM Identity Center password for the user whether you choose to send the user an email with password setup instructions or to generate a one-time password that you share with the user. If you want your users to sign in only through your IAM identity provider, don't enable IAM Identity Center password-based sign-in for these users. For more information, see [Trusted identity propagation with an IAM identity provider](https://docs.aws.amazon.com/singlesignon/latest/userguide/simplified-tip-enabling.html#tip-iam-federation).

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/addusers.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/addusers.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- The final note (trusted identity propagation) follows both the Console and AWS CLI tabs in the source and applies to users added in the console.

## Related

- [identity-center-set-up-your-workforce](./README.md)
- [addgroups](./addgroups.md)
- [adduserstogroups](./adduserstogroups.md)
- [deletegroups](./deletegroups.md)
- [deleteusers](./deleteusers.md)
- [removeusersfromgroups](./removeusersfromgroups.md)
- [edituser](./edituser.md)
- [manage-your-identity-source-sso](./manage-your-identity-source-sso.md)
