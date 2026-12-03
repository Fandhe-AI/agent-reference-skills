---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_create_saml_relying-party.html
---

# Configure your SAML 2.0 IdP with relying party trust and adding claims

## Signature / Usage

When you create an IAM identity provider and role for SAML access, you are telling AWS about the external identity provider (IdP) and what its users are allowed to do. Your next step is to then tell the IdP about AWS as a service provider. This is called adding *relying party trust* between your IdP and AWS. The exact process for adding relying party trust depends on what IdP you're using. For details, see the documentation for your identity management software. 

Many IdPs allow you to specify a URL from which the IdP can read an XML document that contains relying party information and certificates. For AWS, use the sign-in endpoint URL. The following example shows the URL format with the optional `region-code`.

 `https://{{region-code}}.signin.aws.amazon.com/static/saml-metadata.xml` 

If SAML encryption is required, the URL must include the unique identifier AWS assigns to your SAML provider, which you can find on the Identity provider detail page. The following example shows a regional sign-in URL that includes a unique identifier.

 `https://{{region-code}}.signin.aws.amazon.com/static/saml/{{IdP-ID}}/saml-metadata.xml` 

For a list of possible {{region-code}} values, see the **Region** column in [AWS Sign-In endpoints](https://docs.aws.amazon.com/general/latest/gr/signin-service.html). For the AWS value, you can also use the non-Regional endpoint `https://signin.aws.amazon.com/static/saml-metadata.xml`.

If you can't specify a URL directly, then download the XML document from the preceding URL and import it into your IdP software. 

You also need to create appropriate claim rules in your IdP that specify AWS as a relying party. When the IdP sends a SAML response to the AWS endpoint, it includes a SAML *assertion* that contains one or more *claims*. A claim is information about the user and its groups. A claim rule maps that information into SAML attributes. This lets you make sure that SAML authentication responses from your IdP contain the necessary attributes that AWS uses in IAM policies to check permissions for SAML federated principals. For more information, see the following topics:
- [Overview of the role to allow SAML-federated access to your AWS resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_saml.html#CreatingSAML-configuring-role). This topic discusses using SAML-specific keys in IAM policies and how to use them to restrict permissions for SAML federated principals.
- [Configure SAML assertions for the authentication response](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_create_saml_assertions.html). This topic discusses how to configure SAML claims that include information about the user. The claims are bundled into a SAML assertion and included in the SAML response that is sent to AWS. You must ensure that the information needed by AWS policies is included in the SAML assertion in a form that AWS can recognize and use.
- [Integrate third-party SAML solution providers with AWS](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_saml_3rd-party.html). This topic provides links to documentation provided by third-party organizations about how to integrate identity solutions with AWS. 

> [!NOTE]
> To improve federation resiliency, we recommend that you configure your IdP and AWS federation to support multiple SAML sign-in endpoints. For details, see the AWS Security Blog article [How to use regional SAML endpoints for failover](https://aws.amazon.com/blogs/security/how-to-use-regional-saml-endpoints-for-failover).

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_create_saml_assertions.html

```xml
<Attribute Name="https://aws.amazon.com/SAML/Attributes/Role">
  <AttributeValue>arn:aws:iam::{{account-number}}:role/{{role-name1}},arn:aws:iam::{{account-number}}:saml-provider/{{provider-name}}</AttributeValue>
  <AttributeValue>arn:aws:iam::{{account-number}}:role/{{role-name2}},arn:aws:iam::{{account-number}}:saml-provider/{{provider-name}}</AttributeValue>
  <AttributeValue>arn:aws:iam::{{account-number}}:role/{{role-name3}},arn:aws:iam::{{account-number}}:saml-provider/{{provider-name}}</AttributeValue>
</Attribute>
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_create_saml_relying-party.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_create_saml_relying-party.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Corrected from the official docs: the source says "https://signin.aws.amazon.com/saml"; https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_enable-console-saml.html and https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_saml.html (retrieved 2026-12-02) give the non-Regional SAML metadata document as `https://signin.aws.amazon.com/static/saml-metadata.xml`.
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_create_saml_assertions.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the page covers the relying party trust between the IdP and AWS, and the borrowed fence is the SAML `Role` attribute that the claim rules of the IdP add to the assertion.

## Related

- [identities](./README.md)
- [SAML 2.0 federation](./id-roles-providers-saml.md)
- [Create a SAML identity provider in IAM](./id-roles-providers-create-saml.md)
- [Configure SAML assertions for the authentication response](./id-roles-providers-create-saml-assertions.md)
