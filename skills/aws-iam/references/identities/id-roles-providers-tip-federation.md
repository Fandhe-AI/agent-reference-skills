---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation.html
---

# TIP for IAM federation

## Signature / Usage

Trusted identity propagation (TIP) for IAM federation attaches identity context to role sessions created through SAML or OpenID Connect (OIDC) federation. You configure TIP on an IAM identity provider by selecting a Subject source, an optional Subject type, and optional runtime claims.

For how TIP works across supported identity sources, see [Trusted identity propagation with IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html). This page explains the IAM federation-specific configuration, propagation, authorization, and audit behavior.

### How TIP for IAM federation uses identity information

When you enable TIP for IAM federation, you select one SAML assertion field or OIDC token claim as the Subject. The Subject identifies the human user or workload. You can optionally configure a fixed or mapped Subject type and map up to 10 additional values as runtime claims. For complete definitions and context keys, see [TIP context keys and runtime claims for IAM federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_context_keys.html).

> [!NOTE]
> You can use the identifier and attributes to manage access to AWS resources through IAM policies and data grants. AWS uses them to authorize requests, record activity in AWS CloudTrail and service logs, calculate fees, and enable you to allocate costs to users. The identifier and attributes travel with requests to the AWS accounts and Regions your federated users access. AWS may also process them in default Regions required to fulfill a request.
> These context keys do not constitute your content. AWS recommends that you do not include personally identifying, confidential, or sensitive information in the configured Subject or runtime claims. Consider selecting an opaque, immutable identifier as the Subject.

### Regional availability

TIP for IAM federation is available in supported Commercial AWS Regions, AWS China Regions, AWS GovCloud (US) Regions, and the AWS European Sovereign Cloud (Germany) Region.

### Why use TIP for IAM federation

TIP for IAM federation applies TIP to role sessions created through SAML or OIDC federation. You can carry selected identity-provider claims from the current federation session and optionally use AWS IAM Identity Center as the directory for supported group-based access without changing the IAM federation path.

### How TIP for IAM federation works

1. You configure TIP when you create an IAM SAML or OIDC identity provider or add TIP to an existing provider. You choose the Subject and any optional Subject type or runtime claims.

1. When a human user or workload federates, AWS STS validates the SAML assertion or OIDC token and attaches the configured identity context to the role session.

1. When a TIP session assumes another IAM role, AWS STS applies the [TIP propagation boundary](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html#id_roles_providers_tip_propagation). If the target role is within that boundary, the new role session carries TIP context. If the target role is outside the boundary, the role assumption can still succeed, but the new role session does not contain TIP context.

1. When a supported AWS service uses its own credentials to assume an [IAM service role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_for-service.html), AWS STS applies the [same TIP propagation boundary](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html#id_roles_providers_tip_propagation) before reattaching TIP context to the service role session.

1. IAM policies and service-specific authorization models can use the context to authorize access to supported AWS services.

1. AWS CloudTrail can record the context for requests to AWS services that support TIP context logging.

> [!IMPORTANT]
> Before you enable TIP on an IAM identity provider that is already in use, confirm that the identity provider sends every required Subject and mapped Subject type value. A missing required source or a present invalid mapped value causes AWS STS to reject the federation request with `InvalidIdentityToken`. An absent optional runtime claim is omitted from the session. For the complete rules, see [Meet source-value requirements](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_context_keys.html#id_roles_providers_tip_federation_context_keys_meet_source_value_requirements).

For a worked SAML example, see [Getting started with TIP for IAM federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_getting_started.html). For setup instructions, see [Configure TIP for an IAM identity provider](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_configure.html). For current IAM policy and AWS CloudTrail support by AWS service, see [AWS services that support TIP](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_services.html).

### Understand TIP context from IAM federation

TIP context from IAM federation includes core origin identity and can include identity-provider runtime claims or directory references for group-based access. For key definitions, value sources, presence rules, mapping behavior, and limits, see [Understand the context established through IAM federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_context_keys.html#id_roles_providers_tip_federation_context_keys_understand_the_context_established_through_iam_federation).

### Use TIP with group-based access

TIP does not require IAM Identity Center. If a supported AWS service needs to make access decisions based on a human user's group membership, you can associate an IAM Identity Center instance with the IAM identity provider.

In the AWS IAM console, select **Allow granting permissions to groups** while configuring TIP. The external SAML or OIDC identity provider remains the authentication source. IAM Identity Center provides the directory that the supported AWS service uses to resolve the propagated Subject and group membership.

For instance selection, System for Cross-domain Identity Management (SCIM) provisioning, and verification, see [Configure group-based access for TIP](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_configure_group_access.html).

### Authorization

TIP adds identity context to the existing AWS authorization process. It does not grant permissions by itself. Policies can control:
- Who can add, change, or remove TIP configuration.
- Whether AWS STS can attach TIP context to a role session.
- Whether a caller using credentials that carry TIP context can assume particular IAM roles or access particular AWS resources.

When a policy identifies a specific originator, evaluate Subject together with Issuer. Before using TIP context in a policy for an AWS service, confirm that the credentials evaluated by the policy carry TIP context.

For policy requirements, governance controls, and examples, see [Control TIP for IAM federation with IAM policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_policies.html). For current AWS service support, see [AWS services that support TIP](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_services.html).

### Auditing

AWS CloudTrail can record TIP context for requests made with credentials that carry TIP context when the AWS service supports TIP context logging. Core origin identity appears in `userIdentity.onBehalfOf`. Runtime claims appear in `userIdentity.transactionContext.IdentityProvider`. The IAM role remains the AWS principal in the event.

For CloudTrail event fields, request paths, recipient accounts, safeguards, and TIP logging examples, see [Logging TIP activity with AWS CloudTrail](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_cloudtrail.html).

### Trusted identity propagation with IAM Roles Anywhere

IAM Roles Anywhere enables workloads running outside AWS to create role sessions by using X.509 certificates. To configure and use trusted identity propagation (TIP) for these workloads, see [Trusted identity propagation in the IAM Roles Anywhere User Guide](https://docs.aws.amazon.com/rolesanywhere/latest/userguide/trusted-identity-propagation.html).

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_getting_started.html

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "ReadExampleReportWithTIP",
      "Effect": "Allow",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::example-reports/reports/example.txt",
      "Condition": {
        "StringEquals": {
          "aws:OriginIdentity/Subject": "user@example.com",
          "aws:OriginIdentity/Issuer": "0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef",
          "aws:OriginIdentity/SubjectType": "user",
          "aws:TransactionContext/IdentityProvider/department": "Engineering"
        }
      }
    }
  ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_rolesanywhere.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_rolesanywhere.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01): merged as "Trusted identity propagation with IAM Roles Anywhere" (decision 2026-12-02).
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_getting_started.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the page overviews TIP for IAM federation, and the borrowed fence is an identity-based policy that allows `s3:GetObject` only when the attached TIP context (`aws:OriginIdentity/*`) matches.
- Caution: enabling TIP on an identity provider already in use can make AWS STS reject federation requests when a required Subject or mapped Subject type value is missing or invalid (see the Important note above).

## Related

- [identities](./README.md)
- [Trusted identity propagation with IAM](./id-roles-providers-tip.md)
- [Getting started with TIP for IAM federation](./id-roles-providers-tip-federation-getting-started.md)
- [Configure TIP for an IAM identity provider](./id-roles-providers-tip-federation-configure.md)
- [Configure TIP for a SAML provider](./id-roles-providers-tip-federation-configure-saml.md)
- [Configure TIP for an OIDC provider](./id-roles-providers-tip-federation-configure-oidc.md)
- [Configure group-based access for TIP](./id-roles-providers-tip-federation-configure-group-access.md)
- [TIP context keys and runtime claims for IAM federation](./id-roles-providers-tip-federation-context-keys.md)
- [Control TIP for IAM federation with IAM policies](./id-roles-providers-tip-federation-policies.md)
- [Logging TIP activity with AWS CloudTrail](./id-roles-providers-tip-cloudtrail.md)
- [AWS services that support TIP](./id-roles-providers-tip-services.md)
