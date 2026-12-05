---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/tutorials.html
---

# IAM Identity Center identity source tutorials

## Signature / Usage

You can connect your existing identity source in your AWS Organizations management account to [an organization instance of IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/what-is.html). If you do not have an existing identity provider, you can create and manage users directly in the default IAM Identity Center directory. You can have one identity source per organization. 

The tutorials in this section describe how to set up an organization instance of IAM Identity Center with a commonly used identity source, create an administrative user, and if you are using IAM Identity Center to manage access to AWS accounts, create and configure permission sets. If you’re using IAM Identity Center for application access only, you do not need to use permission sets.

These tutorials do not describe how to set up account instances of IAM Identity Center. You can use account instances to assign users and groups to applications, but you cannot use this instance type to manage user access to AWS accounts. For more information, see [Account instances of IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/account-instances-identity-center.html). 

> [!NOTE]
> Before starting any of these tutorials, enable IAM Identity Center. For more information, see [Enable IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/enable-identity-center.html).

**Topics**
- [Using Active Directory as an identity source](https://docs.aws.amazon.com/singlesignon/latest/userguide/gs-ad.html)
- [Setting up SCIM provisioning between CyberArk and IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/cyberark-idp.html)
- [Configure SAML and SCIM with Google Workspace and IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/gs-gwp.html)
- [Using IAM Identity Center to connect with your JumpCloud Directory Platform](https://docs.aws.amazon.com/singlesignon/latest/userguide/jumpcloud-idp.html)
- [Configure SAML and SCIM with Microsoft Entra ID and IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/idp-microsoft-entra.html)
- [Configure SAML and SCIM with Okta and IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/gs-okta.html)
- [Setting up SCIM provisioning between OneLogin and IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/onelogin-idp.html)
- [Using Ping Identity products with IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/pingidentity.html)
- [Configure user access with the default IAM Identity Center directory](https://docs.aws.amazon.com/singlesignon/latest/userguide/quick-start-default-idc.html)
- [Video tutorials](https://docs.aws.amazon.com/singlesignon/latest/userguide/tutorials.html#w2aac15c31)

### Video tutorials

As an additional resource, you can use these video tutorials to learn more about setting up external identity providers:
- [Migrating between external identity providers in AWS IAM Identity Center](https://www.youtube.com/watch?v=A87tSiBdSnU)
- [Federating your existing AWS IAM Identity Center instance with Microsoft Entra ID](https://www.youtube.com/watch?v=iSCuTJNeN6c)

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

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/tutorials.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/tutorials.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/gs-okta.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the page covers identity sources and external identity provider tutorials, and the borrowed snippet shows the SAML attribute statement that the provider tutorials use to pass attributes for access control.
- Distance: this page describes IAM Identity Center only; for GitHub Actions OIDC federation see github-docs, and for organization administration of other vendors see anthropic-admin-platform and openai-platform-ops.

## Related

- [identity-center-getting-started](./README.md)
- [Confirm your identity sources in IAM Identity Center](./confirm-identity-source.md)
- [Using Active Directory as an identity source](./gs-ad.md)
