---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/how-it-works-configurable-ADsync.html
---

# How configurable AD sync works

## Signature / Usage

IAM Identity Center refreshes the AD-based identity data in the identity store by using the following process. To learn more about the prerequisites, see [Prerequisites and considerations](https://docs.aws.amazon.com/singlesignon/latest/userguide/provision-users-from-ad-configurable-ADsync.html#prerequisites-configurable-ADsync).

### Creation

After you connect your self-managed directory in Active Directory or your AWS Managed Microsoft AD directory that is managed by Directory Service to IAM Identity Center, you can explicitly configure the Active Directory users and groups that you want to sync into the IAM Identity Center identity store. The identities that you choose will be synchronized every three hours or so into the IAM Identity Center identity store. Depending on the size of your directory, the sync process might take longer.

Groups that are members of other groups (called *nested groups* or *child groups*) are also written to the identity store.

You can only assign access to new users or groups after they are synchronized into the IAM Identity Center identity store.

### Update

The identity data in the IAM Identity Center identity store stays fresh by periodically reading data from the source directory in Active Directory. IAM Identity Center syncs data from your Active Directory every hour in a sync cycle by default. It may take 30 minutes to 2 hours for the data to sync into IAM Identity Center, based on the size of your Active Directory.

User and group objects that are in the sync scope and their memberships are created or updated in IAM Identity Center to map to the corresponding objects in the source directory in Active Directory.
It may take one sync cycle for any attribute updates you make in Active Directory to reflect in IAM Identity Center.

You can also update the subset of users and groups that you synchronize into the IAM Identity Center identity store. You can choose to add new users or groups to this subset, or remove them. Any identities that you add are synchronized at the next scheduled sync. Identities that you remove from the subset will stop being updated in the IAM Identity Center identity store. Any user who isn't synchronized for more than 28 days will be disabled in the IAM Identity Center identity store. The corresponding user objects will be automatically disabled in the IAM Identity Center identity store during the next sync cycle, unless they are part of another group that is still part of the sync scope.

### Deletion

Users and groups are deleted from the IAM Identity Center identity store when the corresponding user or group objects are deleted from the source directory in Active Directory. Alternatively, you can explicitly delete user objects from the IAM Identity Center identity store by using the IAM Identity Center console. If you use the IAM Identity Center console, you must also remove the users from the sync scope to ensure that they aren't re-synced back into IAM Identity Center during the next sync cycle.

You can also pause and restart synchronization at any time. If you pause synchronization for more than 28 days, all your users will be disabled.

### Configure attribute mappings for your sync

For more information about available attributes, see [Attribute mappings between IAM Identity Center and External Identity Providers directory](https://docs.aws.amazon.com/singlesignon/latest/userguide/attributemappingsconcept.html).

**To configure attribute mappings in IAM Identity Center to your directory**

1. Open the [IAM Identity Center console.](https://console.aws.amazon.com/singlesignon)

1. Choose **Settings**.

1. On the **Settings** page, choose the **Identity source** tab, choose **Actions**, and then choose **Manage Sync**.

1. Under **Manage Sync**, choose **View attribute mapping**.

1. Under **Active Directory user attributes**, configure **IAM Identity Center identity store attributes** and **Active Directory user attributes**. For example, you might want to map the IAM Identity Center identity store attribute `email` to the Active Directory user directory attribute `${objectguid}`.

   > [!NOTE]
   > Under **Group attributes**, **IAM Identity Center identity store attributes** and **Active Directory group attributes** cannot be changed.

1. Choose **Save changes**. This returns you to the **Manage Sync** page.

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

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/how-it-works-configurable-ADsync.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/how-it-works-configurable-ADsync.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-sync-configure-attribute-mapping-configurable-ADsync.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-sync-configure-attribute-mapping-configurable-ADsync.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Configure attribute mappings for your sync" (decision 2026-12-02).
- Omitted: one sentence of the Update section (the one on which user attributes are updated, which names the Attributes for access control section of the console), because the source writes its emphasis markers with a space inside, which fails the repository markdown lint.
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/logging-ad-sync-errors.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the page describes how configurable AD sync creates and updates users, and the borrowed snippet shows a configurable AD sync error log for a username conflict (a page in another category of this skill).

## Related

- [identity-center-set-up-your-workforce](./README.md)
- [IAM Identity Center configurable AD sync](./provision-users-from-ad-configurable-adsync.md)
