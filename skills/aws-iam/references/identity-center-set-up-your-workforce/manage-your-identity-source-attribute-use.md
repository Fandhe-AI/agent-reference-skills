---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-identity-source-attribute-use.html
---

# Supported user and group attributes in IAM Identity Center

## Signature / Usage

This guide provides a reference for SCIM attribute support in IAM Identity Center. It lists which user and group attributes from the SCIM specification are supported in the IAM Identity Center identity store, and identifies specific attributes and sub-attributes that aren't supported.

Attributes are pieces of information that help you define and identify individual user or group objects, such as `name`, `email`, or `members`. IAM Identity Center supports most commonly used attributes through both manual entry and automatic SCIM provisioning.
- For information about the System for Cross-Domain Identity Management (SCIM) specification, see [https://tools.ietf.org/html/rfc7642](https://tools.ietf.org/html/rfc7642).
- For information about manual and automatic provisioning, see [Provisioning when users come from an external IdP](https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-identity-source-idp.html#provisioning-when-external-idp).
- For information about attribute mapping, see [Attribute mappings between IAM Identity Center and External Identity Providers directory](https://docs.aws.amazon.com/singlesignon/latest/userguide/attributemappingsconcept.html).

Because IAM Identity Center supports SCIM for automatic provisioning use cases, the Identity Center directory supports all of the same user and group attributes that are listed in the SCIM specification, with a few exceptions. The following sections describe which attributes aren't supported by IAM Identity Center.

### User objects not supported

All attributes from the SCIM user schema ([https://tools.ietf.org/html/rfc7643\#section-8.3](https://tools.ietf.org/html/rfc7643#section-8.3)) are supported in the IAM Identity Center identity store, except for the following:
- `password`
- `ims`
- `photos`
- `entitlements`
- `x509Certificates`

All sub-attributes for users are supported, except for the following:
- `'display'` sub-attribute of any multi-valued attribute (For example, `emails` or `phoneNumbers`)
- `'version'` sub-attribute of `'meta'` attribute

### Group objects not supported

All attributes from the SCIM group schema ([https://tools.ietf.org/html/rfc7643\#section-8.4](https://tools.ietf.org/html/rfc7643#section-8.4)) are supported.

All sub-attributes for groups are supported, except for the following:
- `'display'` sub-attribute of any multi-valued attribute (For example, members).

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/developerguide/createuser.html

```
POST https://scim.us-east-1.amazonaws.com/{tenant_id}/scim/v2/Users
User-Agent: Mozilla/5.0
Authorization: Bearer <bearer_token>

{
  "externalId": "701984",
  "userName": "bjensen",
  "name": {
    "formatted": "Ms. Barbara J Jensen, III",
    "familyName": "Jensen",
    "givenName": "Barbara",
    "middleName": "Jane",
    "honorificPrefix": "Ms.",
    "honorificSuffix": "III"
  },
  "displayName": "Babs Jensen",
  "nickName": "Babs",
  "profileUrl": "https://login.example.com/bjensen",
  "emails": [
    {
      "value": "bjensen@example.com",
      "type": "work",
      "primary": true
    }
  ],
  "addresses": [
    {
      "type": "work",
      "streetAddress": "100 Universal City Plaza",
      "locality": "Hollywood",
      "region": "CA",
      "postalCode": "91608",
      "country": "USA",
      "formatted": "100 Universal City Plaza Hollywood, CA 91608 USA",
      "primary": true
    }
  ],
  "phoneNumbers": [
    {
      "value": "555-555-5555",
      "type": "work"
    }
  ],
  "roles": [
    {
        "value": "Researcher",
        "type": "work",
        "primary": true
    }
  ],
  "userType": "Employee",
  "title": "Tour Guide",
  "preferredLanguage": "en-US",
  "locale": "en-US",
  "timezone": "America/Los_Angeles",
  "active": true,
  "urn:ietf:params:scim:schemas:extension:enterprise:2.0:User": {
    "employeeNumber": "701984",
    "costCenter": "4130",
    "organization": "Universal Studios",
    "division": "Theme Park",
    "department": "Tour Operations",
    "manager": {
      "value": "9067729b3d-ee533c18-538a-4cd3-a572-63fb863ed734",
      "$ref": "../Users/9067729b3d-ee533c18-538a-4cd3-a572-63fb863ed734"
    }
  }
}
```

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-identity-source-attribute-use.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/manage-your-identity-source-attribute-use.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/developerguide/createuser.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the page lists the SCIM user attributes that IAM Identity Center supports, and the borrowed snippet shows a SCIM create-user request that carries those attributes.
- Caution: in the borrowed snippet, {tenant_id} and <bearer_token> are placeholders; use the SCIM endpoint and access token shown by IAM Identity Center, and keep the access token secret.

## Related

- [identity-center-set-up-your-workforce](./README.md)
- [Change your identity source](./manage-your-identity-source-change.md)
- [External identity providers](./manage-your-identity-source-idp.md)
