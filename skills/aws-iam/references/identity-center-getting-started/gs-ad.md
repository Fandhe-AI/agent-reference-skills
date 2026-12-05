---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/gs-ad.html
---

# Using Active Directory as an identity source

## Signature / Usage

If you are managing users in either your AWS Managed Microsoft AD directory using Directory Service or your self-managed directory in Active Directory (AD), you can change your IAM Identity Center identity source to work with those users. We recommend that you consider connecting this identity source when you enable IAM Identity Center and choose your identity source. Doing this before you create any users and groups in the default Identity Center directory will help you avoid the additional configuration that is required if you change your identity source later. 

To use Active Directory as your identity source, your configuration must meet the following prerequisites:
- If you are using AWS Managed Microsoft AD, you must enable IAM Identity Center in the same AWS Region where your AWS Managed Microsoft AD directory is set up. IAM Identity Center stores the assignment data in the same Region as the directory. To administer IAM Identity Center, you might need to switch to the Region where IAM Identity Center is configured. Also, note that the AWS access portal uses the same access URL as your directory.
- Use an Active Directory residing in the management account:

  You must have an existing AD Connector or AWS Managed Microsoft AD directory set up in AWS Directory Service, and it must reside within your AWS Organizations management account. You can connect only one AD Connector directory or one directory in AWS Managed Microsoft AD at a time. If you need to support multiple domains or forests, use AWS Managed Microsoft AD. For more information, see:
  - [Connect a directory in AWS Managed Microsoft AD to IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/connectawsad.html)
  - [Connect a self-managed directory in Active Directory to IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/connectonpremad.html)
- Use an Active Directory residing in the delegated administrator account:

  If you plan to enable an IAM Identity Center delegated administrator and use Active Directory as your IAM Identity Center identity source, you can use an existing AD Connector or AWS Managed Microsoft AD directory set up in AWS Directory residing in the delegated admin account. 

  If you decide to change the IAM Identity Center identity source from any other source to Active Directory, or change it from Active Directory to any other source, the directory must reside in (be owned by) the IAM Identity Center delegated administrator member account if one exists; otherwise, it must be in the management account.

This tutorial guides you through the basic set up for using Active Directory as an IAM Identity Center identity source.

### Step 1: Connect Active Directory and specify a user

If you are already using Active Directory, the following topics will help you prepare to connect your directory to IAM Identity Center.

**AWS Managed Microsoft AD**

1. Review the guidance in [Microsoft AD directory](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-identity-source-ad.html).

1. Follow the steps in [Connect a directory in AWS Managed Microsoft AD to IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/connectawsad.html).

1. Configure Active Directory to synchronize the user to whom you want to grant administrative permissions into IAM Identity Center. For more information, see [Synchronize an administrative user into IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/get-started-connect-id-source-ad-idp-specify-user.html#sync-admin-user-from-ad).

**Self-managed directory in Active Directory**

1. Review the guidance in [Microsoft AD directory](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-identity-source-ad.html).

1. Follow the steps in [Connect a self-managed directory in Active Directory to IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/connectonpremad.html).

1. Configure Active Directory to synchronize the user to whom you want to grant administrative permissions into IAM Identity Center. For more information, see [Synchronize an administrative user into IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/get-started-connect-id-source-ad-idp-specify-user.html#sync-admin-user-from-ad).

### Step 2: Synchronize an administrative user into IAM Identity Center

After you connect your directory to IAM Identity Center, you can specify a user to whom you want to grant administrative permissions, and then synchronize that user from your directory into IAM Identity Center.

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. Choose **Settings**.

1. On the **Settings** page, choose the **Identity source** tab, choose **Actions**, and then choose **Manage Sync**.

1. On the **Manage Sync** page, choose the **Users** tab, and then choose **Add users and groups**.

1. On the **Users** tab, under **User**, enter the exact username and choose **Add**.

1. Under **Added Users and Groups**, do the following:

   1. Confirm that the user to whom you want to grant administrative permissions is specified.

   1. Select the check box to the left of the username.

   1. Choose **Submit**.

1. In the **Manage sync** page, the user that you specified appears in the **Users in sync scope** list.

1. In the navigation pane, choose **Users**.

1. On the **Users** page, it might take some time for the user that you specified to appear in the list. Choose the refresh icon to update the list of users. 

At this point, your user doesn't have access to the management account. You will set up administrative access to this account by creating an administrative permission set and assigning the user to that permission set. For more information, see [Create a permission set](https://docs.aws.amazon.com/singlesignon/latest/userguide/howtocreatepermissionset.html).

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/logging-ad-sync-errors.html

```
{
    "sync_profile_name": "EXAMPLE-PROFILE-NAME",
    "error" : {
        "error_code": "InvalidDirectoryCredentials", 
        "error_message": "The password for your AD directory has expired. Please reset the password to allow Identity Sync to access the directory." 
    },
    "sync_source": {
        "arn": "arn:aws:ds:us-east-1:123456789:directory/d-123456",
        "domain": "EXAMPLE.com" 
    },
    "eventTimestamp": "1683355579981"
}
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/gs-ad.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/gs-ad.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/get-started-connect-id-source-ad-idp-specify-user.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/get-started-connect-id-source-ad-idp-specify-user.md; retrieved 2026-12-05): the text under "Step 1: Connect Active Directory and specify a user" is taken verbatim from this page of the same guide.
- Corrected from the official docs: the source says "(#sync-admin-user-from-ad)"; https://docs.aws.amazon.com/singlesignon/latest/userguide/gs-ad.html (rendered page, retrieved 2026-12-05) shows "Step 1: Connect Active Directory and specify a user" as a collapsed section before Step 2, which the Markdown twin of this page dropped; Step 1 is restored from the Markdown twin of https://docs.aws.amazon.com/singlesignon/latest/userguide/get-started-connect-id-source-ad-idp-specify-user.html (retrieved 2026-12-05), and its relative link is written as the absolute URL https://docs.aws.amazon.com/singlesignon/latest/userguide/get-started-connect-id-source-ad-idp-specify-user.html#sync-admin-user-from-ad, the target the rendered gs-ad page uses.
- The rendered Step 1 of this page also has the Note "If you plan to connect an AWS Managed Microsoft AD directory or a self-managed directory in Active Directory and you are not using RADIUS MFA with AWS Directory Service, enable MFA in IAM Identity Center."; it is not in the Markdown twin named above and is kept here in Notes only. The twin's sentence on SAMBA4-based Simple AD and its other lines that are not on the rendered gs-ad page are not reproduced.
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/logging-ad-sync-errors.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; Step 2 of the page synchronizes users from Active Directory into IAM Identity Center, and the borrowed snippet shows an Active Directory sync error event log from the logging page of the same guide (a page in another category of this skill).

## Related

- [identity-center-getting-started](./README.md)
- [IAM Identity Center identity source tutorials](./tutorials.md)
- [Setting up SCIM provisioning between CyberArk and IAM Identity Center](./cyberark-idp.md)
