---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-sync-remove-users-groups-configurable-ADsync.html
---

# Remove users and groups from your sync scope

## Signature / Usage

For more information about what happens when you remove users and groups from your sync scope, see [How configurable AD sync works](https://docs.aws.amazon.com/singlesignon/latest/userguide/how-it-works-configurable-ADsync.html).

**To remove users**

1. Open the [IAM Identity Center console.](https://console.aws.amazon.com/singlesignon)

1. Choose **Settings**.

1. On the **Settings** page, choose the **Identity source** tab, choose **Actions**, and then choose **Manage Sync**.

1. Choose the **Users** tab.

1. Under **Users in sync scope**, select the check box beside the user that you want to delete. To delete all users, select the check box beside **Username**.

1. Choose **Remove**.

**To remove groups**

1. Open the [IAM Identity Center console.](https://console.aws.amazon.com/singlesignon)

1. Choose **Settings**.

1. On the **Settings** page, choose the **Identity source** tab, choose **Actions**, and then choose **Manage Sync**.

1. Choose the **Groups** tab.

1. Under **Groups in sync scope**, select the check box beside the user that you want to delete. To delete all groups, select the check box beside **Group name**.

1. Choose **Remove**.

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

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-sync-remove-users-groups-configurable-ADsync.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-sync-remove-users-groups-configurable-ADsync.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/logging-ad-sync-errors.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the page describes removing users and groups from the sync scope, and the borrowed snippet shows a configurable AD sync error log for a username conflict (a page in another category of this skill).

## Related

- [identity-center-set-up-your-workforce](./README.md)
- [manage-sync-add-users-groups-configurable-adsync](./manage-sync-add-users-groups-configurable-adsync.md)
- [manage-sync-pause-resume-sync-configurable-adsync](./manage-sync-pause-resume-sync-configurable-adsync.md)
- [how-it-works-configurable-adsync](./how-it-works-configurable-adsync.md)
- [provision-users-from-ad-configurable-adsync](./provision-users-from-ad-configurable-adsync.md)
