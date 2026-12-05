---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/users-groups-provisioning.html
---

# Users, groups, and provisioning in IAM Identity Center

## Signature / Usage

IAM Identity Center enables you to control who can sign in and what resources they can access. A user must be provisioned to sign in. You can then assign access only to provisioned users or groups. Learn about users, groups, and provisioning in IAM Identity Center.

### Username and email address uniqueness

IAM Identity Center requires each user have a unique username. The username is the user’s primary identifier. The username does not have to match the user’s email address. IAM Identity Center requires that all usernames and email addresses for your users are non-NULL and unique.

### Groups

Groups are a logical combination of users that you define. You can create groups and add users to the groups. IAM Identity Center doesn't support nested groups (A group within a group). Groups are useful when assigning access to AWS accounts and applications. Rather than assign each user individually, you give permissions to a group. Later, as you add or remove users from a group, the user dynamically gets or loses access to accounts and applications that you assigned to the group.

### User and group provisioning

Provisioning is the process of making user and group information available for use by IAM Identity Center and AWS managed applications or customer managed applications. You can create users and groups directly in IAM Identity Center or connect your identity source to IAM Identity Center. With IAM Identity Center, you are able to assign users and groups access to connected applications and AWS accounts.

Provisioning in IAM Identity Center varies based on the identity source that you use. For more information, see [Manage your identity source](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-identity-source.html).

### User and group deprovisioning

Deprovisioning is the process of removing users and group information from IAM Identity Center.

If you’re using Active Directory or an external identity provider with IAM Identity Center, you should remove users and groups from these identity sources rather than IAM Identity Center. Deleting IAM Identity Center users and groups will not completely remove them if your identity source is Active Directory or an external identity provider.

If you need to deprovision IAM Identity Center users or groups, you should first [remove any assignments of permission sets](https://docs.aws.amazon.com/singlesignon/latest/userguide/howtoremovepermissionset.html) or applications to the users or groups you want to deprovision. Otherwise, you’ll have unassigned permission sets and application assignments in your IAM Identity Center.

### Monitor changes to users and groups

With IAM Identity Center Identity Store, you can receive events in Amazon EventBridge when users, groups, group memberships, or the identity store itself are created, updated, or deleted, so you can respond to changes as they happen. For more information, see [IAM Identity Center event notifications](https://docs.aws.amazon.com/singlesignon/latest/userguide/event-notifications.html).

### Set up your workforce in IAM Identity Center

IAM Identity Center is the AWS solution for connecting your workforce users to AWS managed applications such as Kiro and AWS Quick, and other AWS resources. You can connect your existing identity provider and synchronize users and groups from your directory, or create and manage your users directly in IAM Identity Center.

**Already using IAM for access to AWS accounts?**

You don’t need to make any changes to your current AWS account workflows to use IAM Identity Center for access to AWS managed applications. If you’re using [federation with IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers.html#id_roles_providers_iam) for AWS account access, your users can continue to access AWS accounts in the same way they always have, and you can continue to use your existing workflows to manage that access.

Choose the approach that best fits your organization's identity management strategy and existing infrastructure.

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

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/users-groups-provisioning.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/users-groups-provisioning.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/identities.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/identities.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "Set up your workforce in IAM Identity Center" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/addusers.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the page covers provisioning users and groups into IAM Identity Center, and the borrowed snippet shows the create-user command of the Identity Store CLI for creating a user directly in the Identity Center directory.

## Related

- [identity-center-set-up-your-workforce](./README.md)
- [Considerations for changing your identity source](./manage-your-identity-source-considerations.md)
