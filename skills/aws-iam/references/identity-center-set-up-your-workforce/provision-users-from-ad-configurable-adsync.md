---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/provision-users-from-ad-configurable-ADsync.html
---

# IAM Identity Center configurable AD sync

## Signature / Usage

IAM Identity Center configurable Active Directory (AD) sync enables you to explicitly configure the identities in Microsoft Active Directory that are automatically synchronized into IAM Identity Center and control the synchronization process.
- With this sync method, you can do the following:
  - Control data boundaries by explicitly defining the users and groups in Microsoft Active Directory that are automatically synchronized into IAM Identity Center. You can [add users and groups](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-sync-add-users-groups-configurable-ADsync.html) or [remove users and groups](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-sync-remove-users-groups-configurable-ADsync.html) to change the scope of the sync at any time.
  - Assign synchronized users and groups single sign-on [access to AWS accounts](https://docs.aws.amazon.com/singlesignon/latest/userguide/useraccess.html) or [access to applications](https://docs.aws.amazon.com/singlesignon/latest/userguide/assignuserstoapp.html). The applications can be AWS managed applications or customer managed applications.
  - Control the synchronization process by [pausing and resuming the sync](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-sync-pause-resume-sync-configurable-ADsync.html) as needed. This helps you regulate the load on production systems.

### Prerequisites and considerations

Before you use configurable AD sync, be aware of the following prerequisites and considerations:
- **Specifying users and groups in Active Directory to sync**

  Before you can use IAM Identity Center to assign new users and groups access to AWS accounts and to AWS managed applications or customer managed applications, you must specify the users and groups in Active Directory to sync, and then sync them into IAM Identity Center.
  - **Configurable AD sync** – IAM Identity Center doesn't search your domain controller directly for users and groups. Instead, you must first specify the list of users and groups to sync. You can configure this list, also known as the *sync scope*, in one of the following ways, depending on whether you have users and groups that are already synced into IAM Identity Center, or you have new users and groups that you are syncing for the first time by using configurable AD sync.
    - Existing users and groups: If you have users and groups that are already synced into IAM Identity Center, the sync scope in configurable AD sync is prepopulated with a list of those users and groups. To assign new users or groups, you must specifically add them to the sync scope. For more information, see [Add users and groups to your sync scope](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-sync-add-users-groups-configurable-ADsync.html).
    - New users and groups: If you want to assign new users and groups access to AWS accounts and to applications, you must specify which users and groups to add to the sync scope in configurable AD sync before you can use IAM Identity Center to make the assignment. For more information, see [Add users and groups to your sync scope](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-sync-add-users-groups-configurable-ADsync.html).
- **Making assignments to nested groups in Active Directory**

  Groups that are members of other groups are called *nested groups* (or child groups).
  - **Configurable AD sync** – Using configurable AD sync to make assignments to a group in Active Directory that contains nested groups might increase the scope of users who have access to AWS accounts or to applications. In this case, the assignment applies to all users, including those in nested groups. For example, if you assign access to Group A, and Group B is a member of Group A, members of Group B also inherit this access.
- **Updating automated workflows**

  If you have automated workflows that use the IAM Identity Center identity store API actions and IAM Identity Center assignment API actions to assign new users and groups access to accounts and to applications, and to sync them into IAM Identity Center, you must adjust those workflows by April 15, 2022 so that they function as expected with configurable AD sync. Configurable AD sync changes the order in which user and group assignment and provisioning occur, and the way in which queries are performed.
  - **Configurable AD sync** – Provisioning occurs first, and it is not automatically performed. Instead, you must first explicitly add users and groups to the identity store by adding them to your sync scope. For information about the recommended steps for automating your sync configuration for configurable AD sync, see [Automate your sync configuration for configurable AD sync](https://docs.aws.amazon.com/singlesignon/latest/userguide/automate-sync-configuration-configurable-ADsync.html).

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

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/provision-users-from-ad-configurable-ADsync.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/provision-users-from-ad-configurable-ADsync.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/logging-ad-sync-errors.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the page describes configurable AD sync, and the borrowed snippet shows a configurable AD sync error log (a page in another category of this skill).

## Related

- [identity-center-set-up-your-workforce](./README.md)
- [Attribute mappings between IAM Identity Center and External Identity Providers directory](./attributemappingsconcept.md)
- [How configurable AD sync works](./how-it-works-configurable-adsync.md)
