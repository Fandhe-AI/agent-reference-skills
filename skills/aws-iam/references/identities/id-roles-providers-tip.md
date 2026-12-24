---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html
---

# Trusted identity propagation with IAM

## Signature / Usage

Multiple human users or workloads can use the same IAM role. The role determines what the session can do, but the role alone does not identify the human user or workload throughout an AWS workflow. This makes it difficult to authorize or audit activity based on the identity behind the shared role.

Trusted identity propagation (TIP) attaches identity context from a trusted source when AWS creates a role session. The context identifies the human user or workload that started the request. After AWS attaches the context, callers cannot change it during the lifetime of the role session.

Trusted sources include configured external identity providers for AWS IAM federation and X.509 certificates validated against configured trust anchors for IAM Roles Anywhere.

Use this page to understand TIP across these identity sources and choose the applicable access path. Each path has its own configuration, permissions, verification procedure, and availability. For IAM federation availability, see [Regional availability for TIP for IAM federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation.html#id_roles_providers_tip_federation_regional_availability).

**Topics**
- [Why use TIP](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html#id_roles_providers_tip_why)
- [How TIP works](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html#id_roles_providers_tip_how)
- [Understand where TIP context propagates](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html#id_roles_providers_tip_propagation)
- [Control background role sessions](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html#id_roles_providers_tip_background)
- [Choose how to establish TIP context](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html#id_roles_providers_tip_choose)
- [Understand TIP context](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html#id_roles_providers_tip_context)
- [Use TIP context](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html#id_roles_providers_tip_use)
- [Related information](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html#id_roles_providers_tip_related)
- [TIP for IAM federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation.html)
- [Trusted identity propagation with IAM Roles Anywhere](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_rolesanywhere.html)
- [Logging TIP activity with AWS CloudTrail](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_cloudtrail.html)
- [AWS services that support TIP](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_services.html)

### Why use TIP

TIP helps you:
- Make access-control decisions based on the human user or workload that originated the workflow.
- Carry selected identity attributes that [supported AWS services](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_services.html) can use for authorization decisions.
- Attribute CloudTrail events that contain TIP context to the human user or workload that originated the request.
- Preserve TIP context through role assumptions within the same AWS organization, or within the same standalone account. This includes a TIP session assuming another role and a supported AWS service assuming an [IAM service role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_for-service.html).

> [!IMPORTANT]
> TIP context does not grant permissions. IAM policies and supported AWS services determine how to use the context. The IAM principal remains subject to the applicable authorization policies.

### How TIP works

1. You configure a supported identity source and any source-specific settings used to establish TIP context.

1. A human user or workload establishes a role session through IAM federation or IAM Roles Anywhere.

1. AWS validates the applicable source evidence and attaches the supported identity context when it creates the role session.

1. When a TIP session assumes another IAM role, AWS Security Token Service (AWS STS) applies the [TIP propagation boundary](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html#id_roles_providers_tip_propagation). If the role is within that boundary, AWS STS carries TIP context into the new role session. The caller cannot change the context.

1. When a supported AWS service uses its own credentials to assume an [IAM service role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_for-service.html), AWS STS applies the [same TIP propagation boundary](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html#id_roles_providers_tip_propagation) and reattaches TIP context when the service role is within it.

1. IAM policies and service-specific authorization models can use TIP context when the AWS service supports the applicable context.

1. AWS CloudTrail can record the context for requests to AWS services that support TIP context logging.

For example, a GitHub Actions workload can use OIDC federation to assume a shared IAM role. TIP can attach the repository, workflow, and run identity to the role session so supported authorization and CloudTrail records can identify the workload behind the role. For a complete IAM federation walkthrough, see [Getting started with TIP for IAM federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_getting_started.html).

### Understand where TIP context propagates

TIP sessions include context keys that identify an origin account. For IAM federation, this is the account that contains the IAM SAML or OIDC identity provider used to create the TIP session. If the origin account belongs to an AWS organization, the TIP session also includes that organization as the origin organization. If the origin account does not belong to an organization, the TIP session does not carry origin organization information.

> [!IMPORTANT]
> For IAM federation, `aws:OriginIdentity/IdentityProviderAccount` identifies the origin account, and `aws:OriginIdentity/IdentityProviderOrgID` identifies the origin organization when that value is present. AWS STS uses these AWS-derived values to determine where TIP context can propagate.

For IAM Identity Center, the TIP propagation boundary applies to context that carries `aws:OriginIdentity/Subject`. The TIP propagation boundary does not apply to IAM Identity Center context that identifies the user only by `identitystore:UserId`. AWS STS can carry that context into a role session outside the account and organization boundary that the following table shows.

The origin account and the account that owns the target role determine whether AWS STS carries TIP context. The following table shows the behavior.

When a supported AWS service assumes an [IAM service role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_for-service.html) on your behalf, AWS STS uses the origin account and, when present, the origin organization in the TIP context to apply this boundary. AWS STS does not use the AWS service principal's account.

This boundary applies to role assumptions that create new session credentials. A direct request to an AWS resource in an account that belongs to another AWS organization uses the original session credentials and does not create another role session. For direct cross-organization resource access, IAM can evaluate [supported TIP condition keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html#id_roles_providers_tip_context) carried in the request when an applicable resource policy references those keys.

### Control background role sessions

Some supported AWS services perform work for a user or workload after the initiating session would normally expire, such as a long-running job. For this background work, the AWS service extracts the TIP context from the initiating session and binds the resulting context assertion to a job resource. The job resource is an ARN or identifier that the integrated AWS service chooses.

When the AWS service later uses that context assertion to assume a role, AWS STS sets `aws:BackgroundJobResource` to the bound job resource while it authorizes the `AssumeRole` request. You can use the key in the role trust policy to limit which jobs can obtain role credentials with TIP context.

`aws:BackgroundJobResource` is a single-valued String key. It is present only when the context assertion is bound to a background job. For TIP context from IAM federation or IAM Roles Anywhere, and for IAM Identity Center context that carries `aws:OriginIdentity/Subject`, the key is present only when AWS STS attaches the assertion's TIP context within the [TIP propagation boundary](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html#id_roles_providers_tip_propagation). For IAM Identity Center context that identifies the user only by `identitystore:UserId`, the key remains present outside the boundary. AWS STS does not add the key to the resulting role session, so requests made with the resulting credentials do not contain it. When the AWS service renews the context assertion, the job binding stays the same.

The following role trust policy statement denies `sts:AssumeRole` when the context assertion is bound to a job outside an approved path. `ArnNotLike` also matches a request without `aws:BackgroundJobResource`, so the statement also denies role assumptions that have no background-job binding. Add the statement to the trust policy of the role that the AWS service assumes:

```json
{
  "Sid": "DenyUnapprovedBackgroundJobs",
  "Effect": "Deny",
  "Principal": "*",
  "Action": "sts:AssumeRole",
  "Condition": {
    "ArnNotLike": {
      "aws:BackgroundJobResource": "arn:aws:service:*:111122223333:job/approved-*"
    }
  }
}
```

Replace the service, account, resource type, and path with the format that the integrated AWS service uses. If the service uses an identifier rather than an ARN, use a string condition operator, such as `StringNotLike`.

For TIP context from IAM federation or IAM Roles Anywhere, and for IAM Identity Center context that carries `aws:OriginIdentity/Subject`, when the role is outside the [TIP propagation boundary](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html#id_roles_providers_tip_propagation), AWS STS drops the TIP context and `aws:BackgroundJobResource` is absent. This statement then also denies role assumptions for approved jobs, which would otherwise succeed without TIP context. To allow those role assumptions, add the `Null` condition described in the next paragraph. For IAM Identity Center context that identifies the user only by `identitystore:UserId`, the key remains present outside the boundary, so the statement evaluates the bound job as it does within the boundary.

To deny only role assumptions that are bound to an unapproved job, add a `Null` condition set to `false` for `aws:BackgroundJobResource` to the same statement. Role assumptions without a background-job binding are then evaluated by the role's other trust policy statements.

This key controls which job can use a context assertion to obtain role credentials. It does not set how long the context assertion or the role credentials remain valid. For age-based authorization of TIP context from IAM federation, see [Evaluate the age of the initial IAM federation session](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_context_keys.html#id_roles_providers_tip_federation_context_keys_evaluate_initial_session_age).

### Choose how to establish TIP context

The way that TIP context enters an AWS workflow depends on the identity source and integration. The following table lists the supported access paths and where to start.

### Understand TIP context

TIP context uses a common set of core identity keys across the documented paths. `aws:OriginIdentity/Subject` identifies the human user or workload that started the request. `aws:OriginIdentity/SubjectType` indicates whether the Subject represents a `user` or `workload`. `aws:OriginIdentity/Issuer` identifies the source that issued the identity. `aws:OriginIdentity/IdentityProviderAccount` identifies the AWS account where the identity provider that established the origin identity is configured. When available, `aws:OriginIdentity/IdentityProviderOrgID` identifies the AWS organization that contains that account. These account and organization values determine the [TIP propagation boundary](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html#id_roles_providers_tip_propagation) for later role assumptions. For IAM federation and IAM Roles Anywhere, `aws:OriginIdentity/FederatedProviderArn` identifies the configured IAM identity provider or trust anchor used to establish the identity.

Additional context depends on the access path. IAM federation can include customer-selected SAML attributes or OIDC claims under `aws:TransactionContext/IdentityProvider/*`. Verify source-specific values, propagation behavior, and availability in the applicable setup guide.

For source-specific TIP context guidance, see:
- **AWS IAM federation:** [TIP context keys and runtime claims for IAM federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_context_keys.html)

### Use TIP context

You can use TIP context for:
- **Authorization:** Use supported TIP context keys in IAM policy conditions or service-specific authorization models while retaining the IAM principal boundary established by the applicable identity, trust, or resource policy.
- **Audit:** Review TIP context in AWS CloudTrail to identify the human user or workload behind a request. For event fields, request paths, recipient accounts, and safeguards, see [Logging TIP activity with AWS CloudTrail](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_cloudtrail.html).

**Optional outbound use.** If a workload calls an external service through IAM outbound identity federation, it can call the `GetWebIdentityToken` API operation to request a signed JSON Web Token that contains applicable TIP context. In the JWT, AWS STS represents applicable origin identity and transaction context as `origin_identity` and `transaction_context` claims under the `https://sts.amazonaws.com/` namespace. The JWT claim set is not a one-to-one copy of the customer-facing IAM context keys. TIP does not send context outside AWS automatically. For the outbound flow, see [Federating AWS identities to external services](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_outbound.html). For claim names and presence rules, see [TIP and Scope claims](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_outbound_token_claims.html#outbound-token-claims-tip-scope).

For current downstream support after credentials contain TIP context, see [AWS services that support TIP](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_services.html).

### Related information
- [Trusted identity propagation in IAM Identity Center](https://docs.aws.amazon.com/singlesignon/latest/userguide/trustedidentitypropagation-overview.html)
- [TIP for IAM federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation.html)
  - [Getting started with TIP for IAM federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_getting_started.html)
  - [Configure TIP for an IAM identity provider](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_configure.html)
  - [TIP context keys and runtime claims for IAM federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_context_keys.html)
  - [Control TIP for IAM federation with IAM policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_policies.html)
- [Trusted identity propagation with IAM Roles Anywhere](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_rolesanywhere.html)
- [Logging TIP activity with AWS CloudTrail](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_cloudtrail.html)
- [AWS services that support TIP](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_services.html)

## Options / Props

### Understand where TIP context propagates

| Origin account | Account that owns the target role | Result | 
| --- | --- | --- | 
| Belongs to an AWS organization | The origin account or another account in the same AWS organization | AWS STS carries TIP context into the new role session. | 
| Belongs to an AWS organization | A standalone account or an account in a different AWS organization | AWS STS drops TIP context at the time of the new role assumption. The role assumption can still succeed if the applicable IAM permissions and the target role's trust policy allow the request. | 
| Does not belong to an AWS organization | The origin account | AWS STS carries TIP context into the new role session. | 
| Does not belong to an AWS organization | Any other account | AWS STS drops TIP context at the time of the new role assumption. The role assumption can still succeed if the applicable IAM permissions and the target role's trust policy allow the request. | 

### Choose how to establish TIP context

| TIP path | Use this path when | Guidance | 
| --- | --- | --- | 
| IAM federation | A human user or workload creates a role session through a configured SAML or OpenID Connect (OIDC) identity provider. | [TIP for IAM federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation.html) | 

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-01)

## Related

- [identities](./README.md)
- [Identity providers and federation into AWS](./id-roles-providers.md)
- [OIDC federation](./id-roles-providers-oidc.md)
- [SAML 2.0 federation](./id-roles-providers-saml.md)
