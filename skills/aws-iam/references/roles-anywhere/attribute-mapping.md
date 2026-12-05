---
source: https://docs.aws.amazon.com/rolesanywhere/latest/userguide/attribute-mapping.html
---

# Certificate attribute mapping

## Signature / Usage

 IAM Roles Anywhere provides you with the capability to define a custom set of mapping rules, enabling you to specify which data are extracted from authenticating certificates as session tags for authorization policies. These customized attribute mappings are associated with a [profile](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-rolesanywhere-profile.html). 

 Attributes are data elements that come from specific fields in the certificate. You can use specifiers to represent one or more attributes. 

> [!NOTE]
> For information about session tag quotas, see [Session tagging operations](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_session-tags.html#id_session-tags_operations).

**Topics**
- [Default mapping behavior](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/attribute-mapping.html#attribute-mapping-default)
- [Put attribute mappings](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/put-attribute-mapping.html)
- [Delete attribute mappings](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/delete-attribute-mappings.html)
- [Attribute mapping and trust policy](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/attribute-mapping-and-trust-policy.html)

### Default mapping behavior

The following attributes are mapped by default when you create a profile. The default mapping rules are as follows: 
- `x509Subject`: maps all supported Relative Distinguished Names (RDNs) from an authenticating certificate's Subject into distinct `PrincipalTag` elements in the session.
- `x509Issuer`: maps all supported Relative Distinguished Names (RDNs) from an authenticating certificate's Issuer into distinct `PrincipalTag` elements in the session.
- `x509SAN (Subject Alternative Name)`: maps the **first** value of the following types: `DNS Names`, `Directory Name (DN)`, and `URI Names`

 To view your current mappings associated with a profile, using the following command: 

```bash
$ aws rolesanywhere get-profile --profile-id {{PROFILE_ID}}
```

 Default mapping rules in a JSON format: 

```json
"attributeMappings": [
  {
    "mappingRules": [
        {
            "specifier": "*"
        }
    ],
    "certificateField": "x509Issuer"
  },
  {
    "mappingRules": [
        {
            "specifier": "DNS"
        },
        {
            "specifier": "URI"
        },
        {
            "specifier": "Name/*"
        }
    ],
    "certificateField": "x509SAN"
  },
  {
    "mappingRules": [
        {
            "specifier": "*"
        }
    ],
    "certificateField": "x509Subject"
  }
]
```

> [!NOTE]
> If you see `*` as a specifier, it signifies the default behavior, which maps all recognizable RDNs for `x509Subject`, `x509Issuer` and `x509SAN/Name`. However, `*` does not have a defined behavior in the context of `x509SAN/URI`, `x509SAN/DNS`, or `x509SAN/`. The specifier `Name/` represents the first recognizable attribute of the `Directory Name`. Both `Name` and `Name/` are equivalent to `Name/*` and will be displayed as `Name/*`in the mapping rule.

### Mapping identities to your workloads with IAM Roles Anywhere

A key element to using IAM Roles Anywhere is managing how identities are assigned to workloads. Certificates are issued to compute instances (servers, containers), in which the identity is encoded as the `Subject` of the certificate. The subject may be a simple Common Name (CN), a Fully Qualified Distinguished Name (FQDN), that contains information about organizational structure, or a simple hostname. Alternatively, a standard such as [SPIFFE](https://spiffe.io) could be used to create a hierarchical namespace for the workload identities.

IAM Roles Anywhere lets the workload use the certificate to obtain temporary credentials instead of issuing Access Key IDs and Secret Access Keys, and the identity in the subject is encoded in the session credentials in a way that can be used in resource policies. For example, if a certificate has a `Subject` with `CN=Alice`, the value is added to the session as a `PrincipalTag`: `aws:PrincipalTag/x509Subject/CN`. 

The fields Subject, Issuer and Subject Alternative Name (SAN) are extracted from x509 tickets and used as elements of the PrincipalTags. Tags that start with the prefix x509Subject are usually followed by the suffix /CN used to identify the subject’s common name. Tags starting with the prefix x509Issuer are usually followed by /C, /O, /OU, /ST, /L, and /CN in order to identify the issuer’s country, organization, organization unit, state, locality and common name respectively. Tags starting with x509SAN prefix are followed by /DNS, /URI or /CN to identify the subject alternative name’s DNS, URI or common name of the subject alternative name respectively. These are some of the different ways x509 fields are implemented as PrincipalTags for use in identity mapping. 

## Notes

- Source: https://docs.aws.amazon.com/rolesanywhere/latest/userguide/attribute-mapping.html (Markdown twin https://docs.aws.amazon.com/rolesanywhere/latest/userguide/attribute-mapping.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-04)
- Source: https://docs.aws.amazon.com/rolesanywhere/latest/userguide/workload-identities.html (Markdown twin https://docs.aws.amazon.com/rolesanywhere/latest/userguide/workload-identities.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-04): merged as "Mapping identities to your workloads with IAM Roles Anywhere" (decision 2026-12-02).
- Corrected from the official docs: the source says "** first**"; the emphasis marker is moved so that the emphasis does not start with a space (MD037).

<!-- markdownlint-disable-file MD037 -->

## Related

- [roles-anywhere](./README.md)
- [Put attribute mappings](./put-attribute-mapping.md)
- [Delete attribute mappings](./delete-attribute-mappings.md)
- [Attribute mapping and trust policy](./attribute-mapping-and-trust-policy.md)
- [The IAM Roles Anywhere trust model](./trust-model.md)
