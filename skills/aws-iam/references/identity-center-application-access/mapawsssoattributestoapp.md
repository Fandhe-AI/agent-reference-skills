---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/mapawsssoattributestoapp.html
---

# Map attributes in your application to IAM Identity Center attributes

## Signature / Usage

Some service providers require custom SAML assertions to pass additional data about your user sign-ins. In that case, use the following procedure to specify how your applications user attributes should map to corresponding attributes in IAM Identity Center.

**To map application attributes to attributes in IAM Identity Center**

1. Open the [IAM Identity Center console](https://console.aws.amazon.com/singlesignon).

1. Choose **Applications**.

1. In the list of applications, choose the application where you want to map attributes.

1. On the application details page, choose the **Actions** and then choose **Edit attribute mapping**.

1. Choose **Add new attribute mapping**.

1. In the first text box, enter the application attribute.

1. In the second text box, enter the attribute in IAM Identity Center that you want to map to the application attribute. For example, you might want to map the application attribute **Username** to the IAM Identity Center user attribute **email**. To see the list of allowed user attributes in IAM Identity Center, see the table in [Attribute mappings between IAM Identity Center and External Identity Providers directory](https://docs.aws.amazon.com/singlesignon/latest/userguide/attributemappingsconcept.html).

1. In the third column of the table, choose the appropriate format for the attribute from the menu.

1. Choose **Save changes**.

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/gs-okta.html

```xml
<saml:AttributeStatement>
<saml:Attribute Name="https://aws.amazon.com/SAML/Attributes/AccessControl:CostCenter">
<saml:AttributeValue>blue
</saml:AttributeValue>
</saml:Attribute>
</saml:AttributeStatement>
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/mapawsssoattributestoapp.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/mapawsssoattributestoapp.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/gs-okta.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the borrowed SAML `AttributeStatement` shows an attribute that a SAML 2.0 application receives in the assertion, which is what the attribute mapping on this page controls.

## Related

- [identity-center-application-access](./README.md)
- [Single sign-on access to SAML 2.0 and OAuth 2.0 applications](./customermanagedapps-saml2-oauth2.md)
- [Understand application properties in the IAM Identity Center console](./appproperties.md)
- [Assign user access to applications in the IAM Identity Center console](./assignuserstoapp.md)
