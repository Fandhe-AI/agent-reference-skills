---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/removeusersfromgroups.html
---

# Remove users from groups

## Signature / Usage

Use the following procedure to remove members from a group. Alternatively, you can call the AWS API operation [DeleteGroupMembership](https://docs.aws.amazon.com/singlesignon/latest/IdentityStoreAPIReference/API_DeleteGroupMembership.html) to remove a user from a group.

### Console

**To remove a user from a group**

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. Choose **Groups**.

1. Choose the group you want to update.

1. On the group details page, under the **Users in this group**, choose the users to remove.

1. Choose **Remove users from group**.

1. On the **Remove users** dialog box, choose **Remove users from group** to verify you want to remove the users access to the account and applications that are assigned to the group.

### AWS CLI

**To remove a user from a group**

The following `delete-group-membership` command removes a membership from a group.

Adapted (not in the official docs): added the missing line continuation (" \") after delete-group-membership so that --identity-store-id and --membership-id are part of the same command.

```
aws identitystore delete-group-membership \
    --identity-store-id d-1234567890 \
    --membership-id a1b2c3d4-5678-90ab-cdef-EXAMPLE33333
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/removeusersfromgroups.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/removeusersfromgroups.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Adapted (not in the official docs): the delete-group-membership example lacks a line continuation before --identity-store-id; --identity-store-id and --membership-id are required parameters of aws identitystore delete-group-membership (see `aws identitystore delete-group-membership help`), so " \" was added.
- Caution: the delete-group-membership example removes the membership, so the user loses the access that is assigned to the group.

## Related

- [identity-center-set-up-your-workforce](./README.md)
- [addusers](./addusers.md)
- [addgroups](./addgroups.md)
- [adduserstogroups](./adduserstogroups.md)
- [deletegroups](./deletegroups.md)
- [deleteusers](./deleteusers.md)
- [edituser](./edituser.md)
- [manage-your-identity-source-sso](./manage-your-identity-source-sso.md)
