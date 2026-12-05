---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/edituser.html
---

# Edit Identity Center directory user properties

## Signature / Usage

Use the following procedure to edit the properties of a user in your Identity Center directory. Alternatively, you can call the AWS API operation [UpdateUser](https://docs.aws.amazon.com/singlesignon/latest/IdentityStoreAPIReference/API_UpdateUser.html) to update user properties.

### Console

**To edit user properties in IAM Identity Center**

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. Choose **Users**.

1. Choose the user that you want to edit.

1. On the user **Profile** page, next to **Profile details**, choose **Edit**.

1. On the **Edit profile details** page, update the properties as needed. Then, choose **Save changes** .

   > [!NOTE]
   > (Optional) You can modify additional attributes such as **Employee number** and **Office 365 Immutable ID** to help map the user's identity in IAM Identity Center with certain business applications that users need to use.

   > [!NOTE]
   > The **Email address** attribute is an editable field and the value you provide must be unique.

### AWS CLI

**To edit user properties in IAM Identity Center**

The following `update-user` command updates the user's nickname.

```
aws identitystore update-user \
    --identity-store-id d-1234567890 \
    --user-id a1b2c3d4-5678-90ab-cdef-EXAMPLE11111 \
    --operations '{"AttributePath":"nickName","AttributeValue":"Johnny"}'
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/edituser.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/edituser.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Source inconsistency: the official sample passes `--operations` a single JSON object, while the Identity Store model (`UpdateUser` `Operations` is `list<AttributeOperation>`, 1..100 items; see [identitystore operations](../api/identitystore/operations-1.md)) and the AWS CLI reference (https://docs.aws.amazon.com/cli/latest/reference/identitystore/update-user.html) type it as a list, so a list form such as `'[{"AttributePath":"nickName","AttributeValue":"Johnny"}]'` is expected to pass CLI parameter validation. The sample above is kept verbatim.

## Related

- [identity-center-set-up-your-workforce](./README.md)
- [addusers](./addusers.md)
- [addgroups](./addgroups.md)
- [adduserstogroups](./adduserstogroups.md)
- [deletegroups](./deletegroups.md)
- [deleteusers](./deleteusers.md)
- [removeusersfromgroups](./removeusersfromgroups.md)
- [manage-your-identity-source-sso](./manage-your-identity-source-sso.md)
