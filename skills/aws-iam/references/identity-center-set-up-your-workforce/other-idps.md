---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/other-idps.html
---

# Using SAML and SCIM identity federation with external identity providers

## Signature / Usage

IAM Identity Center implements the following standards-based protocols for identity federation:
- SAML 2.0 for user authentication
- SCIM for provisioning

Any identity provider (IdP) that implements these standard protocols is expected to interoperate successfully with IAM Identity Center, with the following special considerations:
- **SAML**
  - IAM Identity Center requires a SAML nameID format of email address (that is, `urn:oasis:names:tc:SAML:1.1:nameid-format:emailAddress`).
  - The value of the nameID field in assertions must be an RFC 2822 ([https://tools.ietf.org/html/rfc2822](https://tools.ietf.org/html/rfc2822)) addr-spec compliant (“`name@domain.com`”) string ([https://tools.ietf.org/html/rfc2822\#section-3.4.1](https://tools.ietf.org/html/rfc2822#section-3.4.1)).
  - The SAML assertion's `Subject` `NameID` value must exactly match the **Username** of a user provisioned in IAM Identity Center. Sign-in fails if IAM Identity Center cannot match the `NameID` to a **Username**, even when the external IdP authenticates the user successfully.
  - The metadata file cannot be over 75000 characters.
  - The metadata must contain an entityId, X509 certificate, and SingleSignOnService as part of the sign-in URL.
  - An encryption key is not supported.
  - IAM Identity Center does not support signing SAML authentication requests that it sends to external IdPs.
  - Optionally, you can enable user re-authentication in IAM Identity Center so that IAM Identity Center sends `ForceAuthn="true"` in the SAML `AuthnRequest` to ask your IdP to re-authenticate the user. Your IdP must honor `ForceAuthn` for users to be prompted. This applies only to SP-initiated sign-ins that start from the AWS access portal. For more information, see [Require user re-authentication](https://docs.aws.amazon.com/singlesignon/latest/userguide/require-user-reauthentication.html).
  - The IdP has to support multiple assertion consumer service (ACS) URLs if you plan to replicate IAM Identity Center to additional Regions, and fully take advantage of the benefits of a multi-Region IAM Identity Center. For more information, see [Using IAM Identity Center across multiple AWS Regions](https://docs.aws.amazon.com/singlesignon/latest/userguide/multi-region-iam-identity-center.html). Using a single ACS URL may affect the user experience in additional Regions. Your primary Region will continue to function normally. For more information about the user experience in additional Regions with a single ACS URL, see [Using AWS managed applications without multiple ACS URLs](https://docs.aws.amazon.com/singlesignon/latest/userguide/multi-region-workforce-access.html#aws-app-use-without-multiple-acs-urls) and [AWS account access resiliency without multiple ACS URLs](https://docs.aws.amazon.com/singlesignon/latest/userguide/multi-region-failover.html#account-access-resiliency-without-multiple-acs-url).
- **SCIM**
  - The IAM Identity Center SCIM implementation is based on SCIM [RFC 7642](https://tools.ietf.org/html/rfc7642), [RFC 7643](https://tools.ietf.org/html/rfc7643), [RFC 7644](https://tools.ietf.org/html/rfc7644), and [RFC 9865](https://www.rfc-editor.org/rfc/rfc9865.html), and the interoperability requirements laid out in the March 2020 draft of the [FastFed Basic SCIM Profile 1.0](https://openid.net/specs/fastfed-scim-1_0-02.html#rfc.section.4). Any differences between these documents and the current implementation in IAM Identity Center are described in the [Supported API operations](https://docs.aws.amazon.com/singlesignon/latest/developerguide/supported-apis.html) section of the *IAM Identity Center SCIM Implementation Developer Guide*.

IdPs that do not conform to the standards and considerations mentioned above are not supported. Please contact your IdP for questions or clarifications regarding the conformance of their products to these standards and considerations.

If you have any issues connecting your IdP to IAM Identity Center, we recommend that you check:
- AWS CloudTrail logs by filtering on the event name **ExternalIdPDirectoryLogin**
- IdP-specific logs and/or debug logs
- [Troubleshooting IAM Identity Center issues](https://docs.aws.amazon.com/singlesignon/latest/userguide/troubleshooting.html)

> [!NOTE]
> Some IdPs, such as the ones in the [IAM Identity Center identity source tutorials](https://docs.aws.amazon.com/singlesignon/latest/userguide/tutorials.html), offer a simplified configuration experience for IAM Identity Center in the form of an “application” or “connector” built specifically for IAM Identity Center. If your IdP provides this option, we recommend that you use it, being careful to choose the item that’s built specifically for IAM Identity Center. Other items called “AWS”, “AWS federation”, or similar generic "AWS" names may use other federation approaches and/or endpoints, and may not work as expected with IAM Identity Center.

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

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/other-idps.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/other-idps.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/gs-okta.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the page describes the SAML 2.0 requirements for external identity providers, and the borrowed snippet shows a SAML attribute statement.
- Distance: this page describes IAM Identity Center only; for GitHub Actions OIDC federation see github-docs, and for organization administration of other vendors see anthropic-admin-platform and openai-platform-ops.

## Related

- [identity-center-set-up-your-workforce](./README.md)
- [How to connect to an external identity provider](./how-to-connect-idp.md)
- [SCIM profile and SAML 2.0 implementation](./scim-profile-saml.md)
