---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/saml-scim-multiple-idps.html
---

# Using SAML and SCIM with multiple external identity providers

## Signature / Usage

When you connect multiple external IdPs, the requirements in [Using SAML and SCIM identity federation](https://docs.aws.amazon.com/singlesignon/latest/userguide/other-idps.html) apply to each IdP. The following additional protocol requirements apply.

### SAML
- Same service provider metadata for every IdP – All IdPs use the same IAM Identity Center service provider metadata, including the ACS URLs and issuer URL.
- Unique issuer for each IdP – IAM Identity Center identifies which IdP sent a SAML assertion by its issuer. The IdP issuer URL of each IdP must be different.
- SAML subject must match the username – For each IdP, make sure that the attribute the IdP sends as the SAML `Subject NameID` is the same attribute that you map to **Username** in the IdP's SCIM configuration. If they differ, sign-in fails.
- SAML certificates – Each IdP can have up to two SAML certificates at a time, so you can rotate a certificate without downtime. For more information, see [Change an external identity provider's metadata](https://docs.aws.amazon.com/singlesignon/latest/userguide/how-to-change-idp-metadata.html).

### SCIM
- SCIM endpoint and access tokens for each IdP – Each IdP has its own SCIM endpoint and up to two access tokens. To manage an IdP's access tokens, see [Generate an access token](https://docs.aws.amazon.com/singlesignon/latest/userguide/generate-token.html), [Rotate an access token](https://docs.aws.amazon.com/singlesignon/latest/userguide/rotate-token.html), or [Delete an access token](https://docs.aws.amazon.com/singlesignon/latest/userguide/delete-token.html).
- Provisioning isolation – When you add a second IdP, IAM Identity Center turns on provisioning isolation for all connected IdPs, including IdPs that already provision users. Each IdP's automatic provisioning can read, update, and delete only the users and groups that it provisioned. Users and groups that another IdP provisioned, or that aren't linked to an IdP, aren't visible to it. If you remove IdPs until only one remains, provisioning isolation turns off. This change takes effect immediately and can't be undone, so the console asks you to confirm it before it proceeds.
- Unique users and groups across IdPs – If an IdP tries to provision a user or group whose username, email address, or group name already exists in IAM Identity Center, the SCIM request fails with a conflict error. This includes users and groups that aren't linked to an IdP.
- Group membership – A group can contain only users that the same IdP provisioned. To give users from different IdPs the same access, assign each IdP's group to the same permission set or application.
- Shared rate limits – SCIM throttling limits apply to the instance and are shared by all connected IdPs. To run large provisioning syncs from several IdPs, stagger them or contact AWS Support to raise the limits. For more information, see [Quotas and limits in IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/limits.html).
- Stop provisioning from an IdP – To stop an IdP from provisioning users and groups to IAM Identity Center, delete its SCIM access tokens. This doesn't affect sign-in. The IdP stays connected, and the users and groups that it already provisioned remain in IAM Identity Center. These users can still sign in through the IdP. Changes that you make in the IdP afterward, such as adding users or changing group memberships, aren't synchronized to IAM Identity Center. For more information, see [Delete an access token](https://docs.aws.amazon.com/singlesignon/latest/userguide/delete-token.html).

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-users-groups-multiple-idps.html

```bash
aws identitystore describe-user \
    --identity-store-id d-1234567890 \
    --user-id 94482488-3041-7026-18f3-be45837cd0e4
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/saml-scim-multiple-idps.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/saml-scim-multiple-idps.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-users-groups-multiple-idps.html (retrieved 2026-12-24): the source page has no code, so a snippet from a related page of this skill is borrowed; provisioning isolation is decided by the IdP that provisioned a user, and the borrowed command displays it.

## Related

- [identity-center-set-up-your-workforce](./README.md)
- [Connect multiple external identity providers](./connect-multiple-idps.md)
- [Connect an additional external identity provider](./connect-additional-idp.md)
- [Using SAML and SCIM identity federation with external identity providers](./other-idps.md)
- [Provision users and groups from an external identity provider using SCIM](./provision-automatically.md)
- [Quotas and limits in IAM Identity Center](../identity-center-getting-started/limits.md)
