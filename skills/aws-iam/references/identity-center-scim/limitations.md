---
source: https://docs.aws.amazon.com/singlesignon/latest/developerguide/limitations.html
---

# Limitations from SCIM specification

## Signature / Usage

The IAM Identity Center SCIM implementation supports only a subset of the SCIM specifications. This section lists the limitations that the IAM Identity Center SCIM implementation has in comparison to the SCIM specifications. These include the following:
- **Filter limitations** – Only `eq` with `and` is supported. We currently do not support any other filters.
- **Endpoint limitations** – Some SCIM protocol endpoints are not supported, such as `/Me`, `/Bulk`, and `/Search`. IAM Identity Center supports `/ServiceProviderConfig.` However, `/Schemas` and `/ResourceTypes` are currently supported.
- **Attribute limitations** – IAM Identity Center currently does not support multi-valued attributes in general for users. Examples include multiple emails, addresses, and phone numbers.
- **Functionality limitations** – The `PatchGroup` API doesn't support `remove all` or `replace` operations.

In addition, IAM Identity Center also has some attributes that are not supported. The following tables describe which attributes are currently supported.

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/developerguide/creategroup.html

```
POST https://scim.us-east-1.amazonaws.com/{tenant_id}/scim/v2/Groups
User-Agent: Mozilla/5.0
Authorization: Bearer <bearer_token>

{
    "externalId": "701984",
    "displayName": "Group Bar",
    "members": [
        {
            "value": "9067729b3d-94f1e0b3-c394-48d5-8ab1-2c122a167074",
            "$ref": "../Users/9067729b3d-94f1e0b3-c394-48d5-8ab1-2c122a167074",
            "type": "User"
        }
    ]
}
```

### What is the IAM Identity Center SCIM implementation?

This reference guide helps software developers build custom integrations to provision (synchronize) users and groups into AWS IAM Identity Center using the System for Cross-domain Identity Management (SCIM) v2.0 protocol. This guide will also be useful to IT administrators who need to understand or debug an existing SCIM implementation.

> [!NOTE]
> IAM Identity Center uses the `sso` and `identitystore` API namespaces.

The IAM Identity Center SCIM implementation is based on SCIM [RFC 7642](https://tools.ietf.org/html/rfc7642), [RFC 7643](https://tools.ietf.org/html/rfc7643), [RFC 7644](https://tools.ietf.org/html/rfc7644), and [RFC 9865](https://www.rfc-editor.org/rfc/rfc9865.html), and the interoperability requirements laid out in the March 2020 draft of the [FastFed Basic SCIM Profile 1.0](https://openid.net/specs/fastfed-scim-1_0-02.html#rfc.section.4). Any differences between these documents and the current implementation in IAM Identity Center are described in the [Supported API operations](https://docs.aws.amazon.com/singlesignon/latest/developerguide/supported-apis.html) section of this guide.

The following sections contain examples of API requests and responses currently supported in the IAM Identity Center SCIM implementation, along with important notes and constraints to consider in your design.

Before you begin, we recommend that you first review [Considerations for using automatic provisioning](https://docs.aws.amazon.com/singlesignon/latest/userguide/provision-automatically.html#auto-provisioning-considerations) in the *IAM Identity Center User Guide*. That topic instructs you how to use SCIM to enable automatic provisioning in IAM Identity Center. You will need to follow those instructions to retrieve your SCIM endpoint and access token.

### Making API Requests

IAM Identity Center SCIM implementation supports the bearer HTTP authentication scheme. An access token (also known as a bearer token) must be passed in the HTTP Authorization header of each request to your SCIM endpoint. See [Considerations for using automatic provisioning](https://docs.aws.amazon.com/singlesignon/latest/userguide/provision-automatically.html#auto-provisioning-considerations) in the *IAM Identity Center User Guide* for instructions on generating and retrieving your access token.

Other authentication schemes described in the SCIM specifications are not supported at this time.

## Options / Props

**User attributes – Single valued**

| Attribute | Subattributes (if applicable) | Supported |
| --- | --- | --- |
| userName |  | Yes |
| name | formatted | Yes |
|  | familyName | Yes |
|  | givenName | Yes |
|  | middleName | Yes |
|  | honorificPrefix | Yes |
|  | honorificSuffix | Yes |
| displayName |  | Yes |
| nickName |  | Yes |
| profileUrl |  | Yes |
| title |  | Yes |
| userType |  | Yes |
| preferredLanguage |  | Yes |
| locale |  | Yes |
| timezone |  | Yes |
| active |  | Yes |
| password |  | No |

**User attributes – Multi-valued**

| Attribute | Subattributes (if applicable) | Supported |
| --- | --- | --- |
| emails |  | Partial (single value only) |
|  | display | No |
|  | type | Yes |
|  | values | Yes |
|  | primary | Yes |
| phoneNumbers |  | Partial (single value only) |
|  | display | No |
|  | type | Yes |
|  | values | Yes |
| ims |  | No |
| photos |  | No |
| addresses |  | Yes (single value only) |
|  | formatted | Yes |
|  | streetAddress | Yes |
|  | locality | Yes |
|  | region | Yes |
|  | postalCode | Yes |
|  | Country | Yes |
| groups |  | No |
| entitlements |  | No |
| roles |  | Yes |
| x509Certificates |  | No |

**Group resource schema attributes – Single value**

| Attribute | Supported |
| --- | --- |
| displayName | Yes |

**Group resource schema attributes – Multi-value**

| Attribute | Subattributes (if applicable) | Supported |
| --- | --- | --- |
| members |  | Yes, but cannot be read in a response |
|  | value | Yes |
|  | type | Yes |
|  | $ref | Yes |
|  | display | No |

The [GetGroup](https://docs.aws.amazon.com/singlesignon/latest/developerguide/getgroup.html) and [ListGroups](https://docs.aws.amazon.com/singlesignon/latest/developerguide/listgroups.html) return an empty member list. To see group information for a certain member, call [ListGroups](https://docs.aws.amazon.com/singlesignon/latest/developerguide/listgroups.html) with a member filter.

**Enterprise user schema extension attributes – Single value**

| Attribute | Subattributes (if applicable) | Supported |
| --- | --- | --- |
| employeeNumber |  | Yes |
| costCenter |  | Yes |
| organization |  | Yes |
| division |  | Yes |
| department |  | Yes |
| manager | value | Yes |
|  | $ref | Yes |
|  | displayName | No |

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/developerguide/limitations.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/developerguide/limitations.md; retrieved 2026-12-02; guide Document history latest entry 2024-02-07)
- Source: https://docs.aws.amazon.com/singlesignon/latest/developerguide/what-is-scim.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/developerguide/what-is-scim.md; retrieved 2026-12-02; guide Document history latest entry 2024-02-07): merged as "What is the IAM Identity Center SCIM implementation?" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/singlesignon/latest/developerguide/making-api-requests.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/developerguide/making-api-requests.md; retrieved 2026-12-02; guide Document history latest entry 2024-02-07): merged as "Making API Requests" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/developerguide/creategroup.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the borrowed request shows the bearer `Authorization` header and the `displayName` / `members` body of a SCIM CreateGroup call.
- Distance: this page covers the IAM Identity Center SCIM implementation for AWS; other vendors' organization administration is covered by the `anthropic-admin-platform` / `openai-platform-ops` skills, and GitHub Actions OIDC federation by the `github-docs` skill.

## Related

- [identity-center-scim](./README.md)
- [CreateUser](./createuser.md)
- [CreateGroup](./creategroup.md)
- [ListUsers](./listusers.md)
- [ListGroups](./listgroups.md)
- [PatchGroup](./patchgroup.md)
- [ListSchemas](./listschemas.md)
- [ServiceProviderConfig](./serviceproviderconfig.md)
