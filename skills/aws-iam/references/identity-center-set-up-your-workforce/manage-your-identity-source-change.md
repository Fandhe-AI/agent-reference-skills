---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-identity-source-change.html
---

# Change your identity source

## Signature / Usage

The following procedure describes how to change from a directory that IAM Identity Center provides (the default Identity Center directory) to Active Directory or an external identity provider, or the other way around. Before you proceed, review the information in [Considerations for changing your identity source](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-identity-source-considerations.html). To complete this procedure, you'll need an Organization instance of IAM Identity Center. For more information, see [Organization and account instances of IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/identity-center-instances.html).

> [!WARNING]
> Depending on your current deployment, this change removes any user and group assignments that you configured in IAM Identity Center. This change will also remove permission set IAM roles from your AWS accounts. As a result, you may need to update your resource policies, and should ensure this will not disrupt your access to AWS KMS keys and Amazon EKS clusters. To learn more, see [Referencing permission sets in resource policies, Amazon EKS Cluster config maps, and AWS KMS key policies](https://docs.aws.amazon.com/singlesignon/latest/userguide/referencingpermissionsets.html).
>
> When this occurs, all users and groups, including the administrative user in IAM Identity Center, will lose single sign-on access to their AWS accounts and applications.

**To change your identity source**

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. Choose **Settings**.

1. On the **Settings** page, choose the **Identity source** tab. Choose **Actions**, and then choose **Change identity source**.

1. Under **Choose identity source**, select the source that you want to change to, and then choose **Next**.

   If you are changing to Active Directory, choose the available directory from the menu on the next page.

   > [!IMPORTANT]
   > Changing your identity source to Active Directory deletes users and groups from the Identity Center directory. This change also removes any assignments that you configured in IAM Identity Center. Changing your identity source from Active Directory to the Identity Center directory or an external identity provider (IdP) retains your users, groups, memberships, and assignments.

   > [!NOTE]
   > If you replicated IAM Identity Center to additional Regions and want to change your identity source to Active Directory, you must remove all additional Regions first. Multi-Region support is not available for instances that use Active Directory as the identity source. For more information, see [Using IAM Identity Center across multiple AWS Regions](https://docs.aws.amazon.com/singlesignon/latest/userguide/multi-region-iam-identity-center.html)

   If you are switching to an external identity provider, we recommend that you follow the steps in [How to connect to an external identity provider](https://docs.aws.amazon.com/singlesignon/latest/userguide/how-to-connect-idp.html).

1. After you read the disclaimer and are ready to proceed, type **ACCEPT**.

1. Choose **Change identity source**. If you are changing your identity source to Active Directory, proceed to the next step.

1. Changing your identity source to Active Directory takes you to the **Settings** page. On the **Settings** page, do either of the following:
   - Choose **Start guided setup**. For information about how to complete the guided setup process, see [Guided setup](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-sync-configurable-ADsync.html#manage-sync-guided-setup-configurable-ADsync).

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/reconcile-auto-provisioning.html

```
aws identitystore list-groups \
  --region {{REGION}} \
  --identity-store-id {{IDENTITY_STORE_ID}}
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-identity-source-change.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-identity-source-change.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Omitted: the second option of the last step (choosing Manage sync under Actions in the Identity source section to configure the sync scope), because the source writes its emphasis markers with a space inside, which fails the repository markdown lint.
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/reconcile-auto-provisioning.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; changing the identity source can remove group assignments, and the borrowed snippet shows the list-groups command used to check the groups before and after the change.
- Source inconsistency: the IMPORTANT note here says that changing from Active Directory to the Identity Center directory or an external IdP retains users, groups, memberships, and assignments, while how-to-connect-idp (https://docs.aws.amazon.com/singlesignon/latest/userguide/how-to-connect-idp.html, retrieved 2026-12-02) still says that changing the source "to or from Active Directory removes all existing user and group assignments". The removal applies to a change to Active Directory; the how-to-connect-idp wording is kept verbatim in its own page.

## Related

- [identity-center-set-up-your-workforce](./README.md)
- [Considerations for changing your identity source](./manage-your-identity-source-considerations.md)
- [Supported user and group attributes in IAM Identity Center](./manage-your-identity-source-attribute-use.md)
