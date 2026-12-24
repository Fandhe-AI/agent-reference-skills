---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-identity-source-idp.html
---

# External identity providers

## Signature / Usage

With IAM Identity Center, you can connect your existing workforce identities from external identity providers (IdPs) through the Security Assertion Markup Language (SAML) 2.0 and System for Cross-Domain Identity Management (SCIM) protocols. This enables your users to sign in to the AWS access portal with their corporate credentials. They can then navigate to their assigned accounts, roles, and applications hosted in external IdPs.

For example, you can connect an external IdP such as Okta or Microsoft Entra ID, to IAM Identity Center. Your users can then sign in to the AWS access portal with their existing Okta or Microsoft Entra ID credentials. To control what your users can do once they've signed in, you can assign them access permissions centrally across all the accounts and applications in your AWS organization. In addition, developers can simply sign in to the AWS Command Line Interface (AWS CLI) using their existing credentials, and benefit from automatic short-term credential generation and rotation.

If you are using a self-managed directory in Active Directory or an AWS Managed Microsoft AD, see [Microsoft AD directory](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-identity-source-ad.html).

> [!NOTE]
> The SAML protocol does not provide a way to query the IdP to learn about users and groups. Therefore, you must make IAM Identity Center aware of those users and groups by provisioning them into IAM Identity Center.

### Provisioning when users come from an external IdP

When using an external IdP, you must provision all applicable users and groups into IAM Identity Center before you can make any assignments to AWS accounts or applications. To do this, you can configure [Provision users and groups from an external identity provider using SCIM](https://docs.aws.amazon.com/singlesignon/latest/userguide/provision-automatically.html) for your users and groups, or use [Manual provisioning](https://docs.aws.amazon.com/singlesignon/latest/userguide/provision-automatically.html#provision-manually). Regardless of how you provision users, IAM Identity Center redirects the AWS Management Console, command line interface, and application authentication to your external IdP. IAM Identity Center then grants access to those resources based on policies you create in IAM Identity Center. For more information about provisioning, see [User and group provisioning](https://docs.aws.amazon.com/singlesignon/latest/userguide/users-groups-provisioning.html#user-group-provision).

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/gs-okta.html

```
<saml:AttributeStatement>
<saml:Attribute Name="https://aws.amazon.com/SAML/Attributes/AccessControl:CostCenter">
<saml:AttributeValue>blue
</saml:AttributeValue>
</saml:Attribute>
</saml:AttributeStatement>
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-identity-source-idp.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-identity-source-idp.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/gs-okta.html (retrieved 2026-12-24): the source page has no code, so a snippet from a related page of this skill is borrowed; the page covers external identity providers that federate with SAML 2.0, and the borrowed snippet shows a SAML attribute statement sent by an external identity provider.
- Distance: this page describes IAM Identity Center only; for GitHub Actions OIDC federation see github-docs, and for organization administration of other vendors see anthropic-admin-platform and openai-platform-ops.

## Related

- [identity-center-set-up-your-workforce](./README.md)
- [Supported user and group attributes in IAM Identity Center](./manage-your-identity-source-attribute-use.md)
- [How to connect to an external identity provider](./how-to-connect-idp.md)
- [Connect multiple external identity providers](./connect-multiple-idps.md)
