---
source: https://docs.aws.amazon.com/singlesignon/latest/userguide/use-cases-across-regions.html
---

# Availability of IAM Identity Center use cases in the primary and additional Regions

## Signature / Usage

### AWS CloudTrail events of IAM Identity Center in the primary and additional Region

In AWS CloudTrail, you can audit actions that IAM Identity Center users and administrators take across all enabled AWS Regions of your IAM Identity Center instance. The AWS CloudTrail events are emitted and logged in the Region where the action takes place. For more information, see [Logging and monitoring in IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/security-logging-and-monitoring.html).

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/replicate-to-additional-region.html

```bash
aws sso-admin describe-region \
    --instance-arn arn:aws:sso:::instance/ssoins-1234567890abcdef \
    --region-name eu-west-1
```

## Options / Props

### Availability of IAM Identity Center use cases in the primary and additional Regions

| Feature | Regional availability |
| --- | --- |
| Workforce directory with a user portal | |
| User access to the AWS access portal including portal sign-in and global sessions (one sign-in for all Regions) | All enabled Regions |
| Display of all assigned accounts | All enabled Regions |
| Display of all assigned applications (regardless of where the applications were created) | All enabled Regions |
| Read access to users, groups, and memberships in the AWS Console or via Identity Store APIs | All enabled Regions |
| Revoke user sessions | All enabled Regions |
| Automatic synchronization of users and groups from an external identity source (such as external IdP through SCIM API or Identity Store API). This row applies only to external identity providers. | Primary Region only |
| Configure automatic identity provisioning with SCIM | Primary Region only |
| Configure SAML SSO with an external IdP | Primary Region only - read access through the console in all enabled Regions |
| Create/update/delete operations on users, groups and group memberships via the console or Identity Store APIs. | Primary Region only. When using the Identity Center directory, these operations are available through the IAM Identity Center console and Identity Store API in the primary Region. When using an external IdP with SCIM provisioning, write operations are blocked in the console (except disable/enable user access and delete user). Additional Regions: read-only access. |
| User data plane operations (password reset, MFA device management) via the AWS access portal (Identity Center directory only) | All enabled Regions (applies only when using the Identity Center directory as the identity source) |
| Multi-account access | |
| Access assigned accounts via the AWS access portal, AWS CLI, and shortcut links | All enabled Regions |
| Manage multi-account permission sets and their assignments in the console and APIs (including temporary elevated access) | Primary Region only |
| Access to applications and AWS services | |
| Deploy AWS managed applications through the application console and APIs | All enabled Regions – subject to applications' regional availability and support for deployment in additional Regions |
| Create customer managed applications through the Identity Center console and APIs | All enabled Regions |
| Manage application metadata and assignments in the console and APIs | Application's connected IAM Identity Center Region |
| Launch applications from the AWS access portal or directly via an application link or bookmark | All enabled Regions |
| SSO to Amazon EC2 instances | All enabled Regions |
| Trusted identity propagation | |
| Create a trusted token issuer | Primary Region only |
| Trusted identity propagation with AWS managed applications | All enabled Regions - see Notes on cross-Region propagation |
| Other administrative features | |
| All other administrative features such as Region management, KMS key management, instance management, and session management (except session revocation) | Primary Region only - read access available in all enabled Regions for some data (permission set assignments excluded) |

### IAM Identity Center service APIs supported in additional AWS Regions

| API | Functionality in additional Regions |
| --- | --- |
| [Identity Center API](https://docs.aws.amazon.com/singlesignon/latest/APIReference/Welcome.html) | +  Application management read/write operations <br />+  Instance read operations <br />+  Permission set and account assignment read operations |
| [Identity Store API](https://docs.aws.amazon.com/singlesignon/latest/IdentityStoreAPIReference/welcome.html) | Read operations |
| [OIDC API](https://docs.aws.amazon.com/singlesignon/latest/OIDCAPIReference/Welcome.html) | All operations are supported |
| [Access Portal API](https://docs.aws.amazon.com/singlesignon/latest/PortalAPIReference/Welcome.html) | All operations are supported |
| [SCIM API](https://docs.aws.amazon.com/singlesignon/latest/developerguide/what-is-scim.html) | No operation is supported |

## Notes

- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/use-cases-across-regions.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/use-cases-across-regions.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13)
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/api-support-in-additional-regions.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/api-support-in-additional-regions.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "IAM Identity Center service APIs supported in additional AWS Regions" (decision 2026-12-02).
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/cloudtrail-events.html (Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/cloudtrail-events.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-13): merged as "AWS CloudTrail events of IAM Identity Center in the primary and additional Region" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/replicate-to-additional-region.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; it is the AWS CLI command that checks the status of an additional Region.

- Corrected from the official docs: the Identity Center API row listed "Any write operations other than application related" as a supported operation. This contradicts the "Primary Region only" rows above (permission set management, instance management, and other administrative features), so it is not carried over: in additional Regions the Identity Center API supports application management read/write operations, instance read operations, and permission set and account assignment read operations; other write operations are available only in the primary Region.
- Corrected from the official docs: the trusted identity propagation row states that applications that propagate identity context to each other must be in the same Region. Other pages of the same guide (`multi-region-application-use.md`, `multi-region-iam-identity-center.md`) state that, with a multi-Region instance and a multi-Region customer managed KMS key, identity context can be propagated across the replicated Regions. Treat the same-Region requirement as applying to configurations without cross-Region trusted identity propagation.

## Related

- [identity-center-aws-access-portal](./README.md)
- [Using IAM Identity Center across multiple AWS Regions](./multi-region-iam-identity-center.md)
- [Workforce access through an additional Region](./multi-region-workforce-access.md)
- [Resiliency design and Regional behavior](./resiliency-regional-behavior.md)
