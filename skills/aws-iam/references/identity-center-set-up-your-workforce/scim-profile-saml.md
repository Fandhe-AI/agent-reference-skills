---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/scim-profile-saml.html
---

# SCIM profile and SAML 2.0 implementation

## Signature / Usage

Both SCIM and SAML are important considerations for configuring IAM Identity Center.

### SAML 2.0 implementation

IAM Identity Center supports identity federation with [SAML (Security Assertion Markup Language)](https://wiki.oasis-open.org/security) 2.0. This allows IAM Identity Center to authenticate identities from external identity providers (IdPs). SAML 2.0 is an open standard used for securely exchanging SAML assertions. SAML 2.0 passes information about a user between a SAML authority (called an identity provider or IdP), and a SAML consumer (called a service provider or SP). The IAM Identity Center service uses this information to provide federated single sign-on. Single sign-on allows users to access AWS accounts and configured applications based on their existing identity provider credentials.

IAM Identity Center adds SAML IdP capabilities to your IAM Identity Center store, AWS Managed Microsoft AD, or to an external identity provider. Users can then single sign-on into services that support SAML, including the AWS Management Console and third-party applications such as Microsoft 365, Concur, and Salesforce.

The SAML protocol however doesn't provide a way to query the IdP to learn about users and groups. Therefore, you must make IAM Identity Center aware of those users and groups by provisioning them into IAM Identity Center.

### SCIM profile

IAM Identity Center provides support for the System for Cross-domain Identity Management (SCIM) v2.0 standard. SCIM keeps your IAM Identity Center identities in sync with identities from your IdP. This includes any provisioning, updates, and deprovisioning of users between your IdP and IAM Identity Center.

For more information about how to implement SCIM, see [Provision users and groups from an external identity provider using SCIM](https://docs.aws.amazon.com/singlesignon/latest/userguide/provision-automatically.html). For additional details about IAM Identity Center’s SCIM implementation, see the [IAM Identity Center SCIM Implementation Developer Guide](https://docs.aws.amazon.com/singlesignon/latest/developerguide/what-is-scim.html).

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

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/scim-profile-saml.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/scim-profile-saml.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/gs-okta.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the page describes the SAML 2.0 implementation of IAM Identity Center, and the borrowed snippet shows a SAML attribute statement.

## Related

- [identity-center-set-up-your-workforce](./README.md)
- [Using SAML and SCIM identity federation with external identity providers](./other-idps.md)
- [Provision users and groups from an external identity provider using SCIM](./provision-automatically.md)
