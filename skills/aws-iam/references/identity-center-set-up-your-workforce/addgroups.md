---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/addgroups.html
---

# Add groups to your Identity Center directory

## Signature / Usage

Use the following procedure to add groups to your Identity Center directory. Alternatively, you can call the AWS API operation [CreateGroup](https://docs.aws.amazon.com/singlesignon/latest/IdentityStoreAPIReference/API_CreateGroup.html) to add groups.

### Console

**To add a group**

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. Choose **Groups**.

1. Choose **Create group**.

1. Enter a **Group name** and **Description - * optional***. The description should provide details on what permissions have been or will be assigned to the group. Under **Add users to group - *optional***, locate the users you want to add as members. Then select the check box next to each of them.

1. Choose **Create group**.

### AWS CLI

**To add a group**

The following `create-group` command creates a new group in your Identity Center directory.

```
aws identitystore create-group \
    --identity-store-id d-1234567890 \
    --display-name "Developers" \
    --description "Group that contains all developers"
```

Output:

```
{
    "GroupId": "1a2b3c4d-5e6f-7g8h-9i0j-1k2l3m4n5o6p",
    "IdentityStoreId": "d-1234567890"
}
```

After you add this group to your Identity Center directory, you can assign single sign-on access to the group. For more information, see [Assign user or group access to AWS accounts](https://docs.aws.amazon.com/singlesignon/latest/userguide/assignusers.html).

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/addgroups.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/addgroups.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)

## Related

- [identity-center-set-up-your-workforce](./README.md)
- [addusers](./addusers.md)
- [adduserstogroups](./adduserstogroups.md)
- [deletegroups](./deletegroups.md)
- [deleteusers](./deleteusers.md)
- [removeusersfromgroups](./removeusersfromgroups.md)
- [edituser](./edituser.md)
- [manage-your-identity-source-sso](./manage-your-identity-source-sso.md)
