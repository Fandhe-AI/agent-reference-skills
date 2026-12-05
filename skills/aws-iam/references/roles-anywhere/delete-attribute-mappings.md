---
source: https://docs.aws.amazon.com/rolesanywhere/latest/userguide/delete-attribute-mappings.html
---

# Delete attribute mappings

## Signature / Usage

### Delete attribute mappings (command line interface)

 `delete-attribute-mapping` enables you to delete mapping rules from your profile. When using that profile, the attribute specified by the deleted mapping rule will not be mapped from a certificate. 

 To delete a mapping rule, using the following command: 

Adapted (not in the official docs): removed the shell prompt "$" glued to the command (as written, "$aws" expands an unset shell variable and the command fails).

```bash
aws rolesanywhere delete-attribute-mapping \
        --certificate-field {{CERTIFICATE_FIELD}} \
        --specifiers {{SPECIFIERS}} \
        --profile-id {{PROFILE_ID}}
```

 The `CERTIFICATE_FIELD` can be in one of `x509Subject`, `x509Issuer` and `x509SAN`. The `SPECIFIER` is a string enforced by a standard (for example, OID) that exists in your current mapping rules. 

For example, to delete mapping rules for `x509Subject/CN` and `x509Subject/OU`, use the following command:

Adapted (not in the official docs): removed the shell prompt "$" glued to the command (as written, "$aws" expands an unset shell variable and the command fails).

```bash
aws rolesanywhere delete-attribute-mapping \
        --certificate-field x509Subject \
        --specifiers CN OU \
        --profile-id {{PROFILE_ID}}
```

### Delete attribute mappings (console)

1. Sign in to [IAM Roles Anywhere console](https://console.aws.amazon.com/rolesanywhere/home).

1. Scroll to find profile table and **choose the profile** to remove certificate attribute mappings.

1. Within profile detail page scroll towards **Certificate attribute mappings** section and choose **Manage mappings**.

1. Scroll to find the corresponding attribute mapping row and click on **Remove mapping** button associated with it.

1. Select **Save changes** to remove attribute mappings.

## Notes

- Source: https://docs.aws.amazon.com/rolesanywhere/latest/userguide/delete-attribute-mappings.html (Markdown twin https://docs.aws.amazon.com/rolesanywhere/latest/userguide/delete-attribute-mappings.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-04)
- Adapted (not in the official docs): removed the shell prompt "$" glued to the command (as written, "$aws" expands an unset shell variable and the command fails).
- Caution: `delete-attribute-mapping` deletes mapping rules from the profile; sessions created afterwards no longer carry the tags that those rules produced, which can change what the role trust policy and permission policies allow.

## Related

- [roles-anywhere](./README.md)
- [Certificate attribute mapping](./attribute-mapping.md)
- [Put attribute mappings](./put-attribute-mapping.md)
