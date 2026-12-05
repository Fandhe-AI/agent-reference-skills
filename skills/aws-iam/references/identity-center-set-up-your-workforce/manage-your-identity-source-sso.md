---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-identity-source-sso.html
---

# Manage users in the Identity Center directory

## Signature / Usage

IAM Identity Center provides the following capabilities for your users and groups:

- Create your users and groups.
- Add your users as members to the groups.
- Assign the groups with the desired level of access to your AWS accounts and applications.

To manage users and groups in the IAM Identity Center store, AWS supports the API operations listed in [Identity Center Actions](https://docs.aws.amazon.com/singlesignon/latest/IdentityStoreAPIReference/API_Operations.html).

### Provisioning when users are in IAM Identity Center

When you create users and groups directly in IAM Identity Center, provisioning is automatic. These identities are immediately available for use in making assignments and for use by applications. For more information, see [User and group provisioning](https://docs.aws.amazon.com/singlesignon/latest/userguide/users-groups-provisioning.html#user-group-provision).

### Changing your identity source

If you prefer to manage users in AWS Managed Microsoft AD, you can stop using your Identity Center directory at any time and instead connect IAM Identity Center to your directory in Microsoft AD by using Directory Service. For more information, see considerations for [Changing your identity source to Active Directory](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-identity-source-considerations.html#changing-to-active-directory).

If you prefer to manage users in an external identity provider (IdP), you can connect IAM Identity Center to your IdP and enable automatic provisioning. For more information, see considerations for [Changing from IAM Identity Center to an external IdP](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-identity-source-considerations.html#changing-from-idc-and-idp).

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/addusers.html

```
aws identitystore create-user \
    --identity-store-id d-1234567890 \
    --user-name johndoe \
    --name "GivenName=John,FamilyName=Doe" \
    --display-name "John Doe" \
    --emails "Type=work,Value=johndoe@example.com"
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-identity-source-sso.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-identity-source-sso.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/addusers.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the page overviews creating users and groups in the Identity Center directory, and the borrowed snippet is the create-user example for that step.
- Omitted: the Topics link list (page navigation).

## Related

- [identity-center-set-up-your-workforce](./README.md)
- [addusers](./addusers.md)
- [addgroups](./addgroups.md)
- [adduserstogroups](./adduserstogroups.md)
- [deletegroups](./deletegroups.md)
- [deleteusers](./deleteusers.md)
- [removeusersfromgroups](./removeusersfromgroups.md)
- [edituser](./edituser.md)
