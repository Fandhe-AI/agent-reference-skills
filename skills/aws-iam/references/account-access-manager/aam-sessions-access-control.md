---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/aam-sessions-access-control.html
---

# Sessions and access control

## Signature / Usage

### Understanding sessions

Users who access AWS accounts using assignments in account access manager initiate the following session types:

1. **IAM role session** - The IAM role a user assumes is a temporary credential for access to AWS resources with a default duration of 1 hour.

1. **Account access portal session** – Users initiate this session when using the account access portal. It is managed as an [application session](https://docs.aws.amazon.com/singlesignon/latest/userguide/authconcept.html) by IAM Identity Center.

1. **AWS access portal session (also called [user interactive session](https://docs.aws.amazon.com/singlesignon/latest/userguide/authconcept.html))** – This session is managed by IAM Identity Center.

1. **External identity source (IdP or Microsoft AD) session** – This session is applicable when the IAM Identity Center instance is connected to an external identity source for authentication.

For more information about user interactive and application sessions in IAM Identity Center including session duration, see [Understanding authentication sessions in IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/authconcept.html) in the *AWS IAM Identity Center User Guide*.

### Revoke user access

To revoke user access assumed through account access manager role assignments, see [Revoke user access](https://docs.aws.amazon.com/singlesignon/latest/userguide/revoke-user-permissions.html) in the *AWS IAM Identity Center User Guide*.

### Attribute-based access control

You can configure your identity provider (IdP) to send attributes as session tags through SAML assertions by setting the attribute name to `https://aws.amazon.com/SAML/Attributes/AccessControl:TagKey`, where {{TagKey}} is the session tag key you want to populate. IAM Identity Center passes the attribute name and value from the IdP through for policy evaluation.

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/aam-prepare-roles.html

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "AccountAccessManagerIAMRoleTrustPolicyStatement",
      "Effect": "Allow",
      "Principal": {
        "Service": "account-access.amazonaws.com"
      },
      "Action": [
        "sts:AssumeRole",
        "sts:SetContext"
      ],
      "Condition": {
        "StringEquals": {
          "aws:SourceAccount": "<your-account-id>",
          "aws:SourceArn": "arn:aws:account-access:<region>:<your-account-id>:application/<application-id>"
        }
      }
    }
  ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/aam-sessions-access-control.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/aam-sessions-access-control.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/aam-prepare-roles.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the page describes sessions of IAM roles assigned through account access manager, and the borrowed trust policy shows how those roles allow account access manager to assume them.

## Related

- [account-access-manager](./README.md)
- [View or search account assignments](./aam-view-assignments.md)
- [Getting started with the account access portal](./aam-get-started-with-aam-portal.md)
- [Getting started with account access manager](./account-access-manager-getting-started.md)
