---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-sync-add-users-groups-configurable-ADsync.html
---

# Add users and groups to your sync scope

## Signature / Usage

### First-time Active Directory to IAM Identity Center sync setup

If you are synchronizing your users and groups from Active Directory into IAM Identity Center for the first time, follow these steps. Alternatively, you can follow steps outlined in [Change your identity source](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-identity-source-change.html) to change your identity source from IAM Identity Center to Active Directory.

#### Guided setup

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

   > [!NOTE]
   > Make sure that the IAM Identity Center console is using one of the AWS Regions where your AWS Managed Microsoft AD directory is located before you move to the next step.

1. Choose **Settings**.

1. At the top of the page, in the notification message, choose **Start guided setup**.

1. In **Step 1 – *optional*: Configure attribute mappings**, review the default user and group attribute mappings. If no changes are required, choose **Next**. If changes are required, make the changes, and then choose **Save changes**.

1. In **Step 2 – *optional*: Configure sync scope**, choose the **Users** tab. Then, enter the exact username of the user that you want to add to your sync scope and choose **Add**. Next, choose the **Groups** tab. Enter the exact group name of the group that you want to add to your sync scope and choose **Add**. Then, choose **Next**. If you want to add users and groups to your sync scope later, make no changes and choose **Next**.

1. In **Step 3: Review and save configuration**, confirm your **Attribute mappings** in **Step 1: Attribute mappings** and your **Users and groups** in **Step 2: Sync scope**. Choose **Save configuration**. This takes you to the **Manage Sync** page.

### Add users and groups to your sync scope

> [!NOTE]
> When adding groups to your sync scope, sync groups directly from the trusted on-premises domain rather than from groups in the AWS Managed Microsoft AD domain. Groups synced directly from the trusted domain contain actual user objects that IAM Identity Center can access and synchronize successfully.

Add your Active Directory users and groups to IAM Identity Center by following these steps.

**To add users**

1. Open the [IAM Identity Center console.](https://console.aws.amazon.com/singlesignon)

1. Choose **Settings**.

1. On the **Settings** page, choose the **Identity source** tab, choose **Actions**, and then choose **Manage Sync**.

1. On the **Manage Sync** page, choose the **Users** tab, and then choose **Add users and groups**.

1. On the **Users** tab, under **User**, enter the exact user name and choose **Add**.

1. Under **Added Users and Groups**, review the user that you want to add.

1. Choose **Submit**.

1. In the navigation pane, choose **Users**. If the user that you specified doesn't display in the list, choose the refresh icon to update the list of users.

**To add groups**

1. Open the [IAM Identity Center console.](https://console.aws.amazon.com/singlesignon)

1. Choose **Settings**.

1. On the **Settings** page, choose the **Identity source** tab, choose **Actions**, and then choose **Manage Sync**.

1. On the **Manage Sync** page, choose the **Groups** tab, and then choose **Add users and groups**.

1. Choose the **Groups** tab. Under **Group**, enter the exact group name and choose **Add**.

1. Under **Added Users and Groups**, review the group that you want to add.

1. Choose **Submit**.

1. In the navigation pane, choose **Groups**. If the group that you specified doesn't display in the list, choose the refresh icon to update the list of groups.

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/logging-ad-sync-errors.html

```
{
    "sync_profile_name": "EXAMPLE-PROFILE-NAME",
    "error" : {
        "error_code": "ConflictError",
        "error_message": "The source entity has a username conflict with the sync target. Please verify that the source identity has a unique username in the target."
    },
    "sync_source": {
        "arn": "arn:aws:ds:us-east-1:111122223333:directory/d-123456",
        "domain": "EXAMPLE.com"
    },
    "sync_target": {
        "arn": "arn:aws:identitystore::111122223333:identitystore/d-123456"
    },
    "source_entity_id": "SID-1234",
    "source_entity_type": "USER",
    "eventTimestamp": "1683355579981"
}
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-sync-add-users-groups-configurable-ADsync.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-sync-add-users-groups-configurable-ADsync.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-sync-configurable-ADsync.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-sync-configurable-ADsync.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "First-time Active Directory to IAM Identity Center sync setup" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/logging-ad-sync-errors.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the page describes adding users and groups to the sync scope, and the borrowed snippet shows a configurable AD sync error log for a username conflict (a page in another category of this skill).

## Related

- [identity-center-set-up-your-workforce](./README.md)
- [manage-sync-remove-users-groups-configurable-adsync](./manage-sync-remove-users-groups-configurable-adsync.md)
- [manage-sync-pause-resume-sync-configurable-adsync](./manage-sync-pause-resume-sync-configurable-adsync.md)
- [how-it-works-configurable-adsync](./how-it-works-configurable-adsync.md)
- [provision-users-from-ad-configurable-adsync](./provision-users-from-ad-configurable-adsync.md)
