---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/adduserstogroups.html
---

# Add users to groups

## Signature / Usage

Use the following procedure to add users as members of a group that you previously created in your Identity Center directory. Alternatively, you can call the AWS API operation [CreateGroupMembership](https://docs.aws.amazon.com/singlesignon/latest/IdentityStoreAPIReference/API_CreateGroupMembership.html) to add a user as a member of a group.

### Console

**To add a user as a member of a group**

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. Choose **Groups**.

1. Choose the **group name** that you want to update.

1. On the group details page, under **Users in this group**, choose **Add users to group**.

1. On the **Add users to group** page, under **Other users**, locate the users you want to add as members. Then, select the check box next to each of them.

1. Choose **Add users**.

### AWS CLI

**To add a user as a member of a group**

The following `create-group-membership` command adds a user to a group in your Identity Center directory.

Adapted (not in the official docs): removed the trailing space after the line continuation ("\") so that --identity-store-id and the following options are part of the same command.

```
aws identitystore create-group-membership \
    --identity-store-id d-1234567890 \
    --group-id a1b2c3d4-5678-90ab-cdef-EXAMPLE22222 \
    --member-id UserId=a1b2c3d4-5678-90ab-cdef-EXAMPLE11111
```

Output:

```
{
    "MembershipId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
    "IdentityStoreId": "d-1234567890"
}
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/adduserstogroups.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/adduserstogroups.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Adapted (not in the official docs): the create-group-membership example has a space after the line-continuation backslash, which ends the command in a shell; the space was removed (--identity-store-id is a required parameter of aws identitystore create-group-membership, see `aws identitystore create-group-membership help`).

## Related

- [identity-center-set-up-your-workforce](./README.md)
- [addusers](./addusers.md)
- [addgroups](./addgroups.md)
- [deletegroups](./deletegroups.md)
- [deleteusers](./deleteusers.md)
- [removeusersfromgroups](./removeusersfromgroups.md)
- [edituser](./edituser.md)
- [manage-your-identity-source-sso](./manage-your-identity-source-sso.md)
