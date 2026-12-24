---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_context_keys.html
---

# TIP context keys and runtime claims for IAM federation

## Signature / Usage

Trusted identity propagation (TIP) for IAM federation attaches identity context to role sessions created through SAML or OpenID Connect (OIDC) federation. The context identifies the end user, which can be a human user or workload, and the authenticating external identity provider. It can also include selected claims for the current federation session. AWS represents each value with a context key, such as `aws:OriginIdentity/Subject`. This page defines these keys and their value sources. It also explains which values are required or optional, how AWS preserves the context through supported workflows, and where customers can use or inspect the context.

**Preview release**  
Agent and workload identity is in preview release for AWS Identity and Access Management (IAM) and is subject to change.

Role sessions that carry an agent or workload identity also have `aws:OriginIdentity/*` keys. Agent and workload identity is a separate feature from IAM federation: AWS Security Token Service (AWS STS) attaches the identity after an AWS service, such as Amazon Elastic Kubernetes Service (Amazon EKS), attests the workload. On these sessions, `aws:OriginIdentity/Issuer` is the ARN of the workload identity provider, not an OIDC issuer or a SAML signing-key hash, and `aws:OriginIdentity/SubjectType` is always `workload`. The session carries `aws:OriginIdentity/WorkloadIdentityTemplateArn` instead of `aws:OriginIdentity/FederatedProviderArn`. For these keys, see [Condition keys for agent and workload identity](https://docs.aws.amazon.com/IAM/latest/UserGuide/workload-identity-condition-keys.html).

For the shared TIP model and other ways to establish TIP context, see [Trusted identity propagation with IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html). For IAM federation configuration procedures, see [Configure TIP for an IAM identity provider](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_configure.html). For Region and partition availability, see [Regional availability for TIP for IAM federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation.html#id_roles_providers_tip_federation_regional_availability).

### Understand the context established through IAM federation

TIP context can contain core origin identity, optional identity provider runtime claims, and directory references for group-based access. The following table identifies these three categories, the keys or namespaces used for each category, and what each category represents.

Values enter TIP context in three ways:
- **Identity-provider-supplied values:** The customer selects a SAML assertion field or OIDC token claim. The identity provider supplies its value during federation. AWS STS validates the SAML assertion or OIDC token before attaching the selected value. This applies to Subject, mapped Subject type, and runtime claims.
- **Customer-configured values and associations:** The customer can configure a fixed Subject type or associate an IAM Identity Center instance with the IAM identity provider.
- **AWS-derived values:** AWS derives Issuer and the identity provider account from the configured IAM identity provider used for federation. When that account belongs to an AWS organization, AWS derives the identity provider organization ID. AWS derives the identity store ARN from the associated IAM Identity Center instance. On the IAM federation path, AWS STS records `aws:OriginIdentity/InitialAWSSessionIssueTime` when it creates the initial TIP session. AWS derives `aws:OriginIdentity/InitialAWSSessionAge` for policy evaluation on requests made with a session that carries this issue time.

Every IAM federation session with TIP context contains Subject, Issuer, the federated provider ARN, the identity provider account, and `aws:OriginIdentity/InitialAWSSessionIssueTime`. Subject type and runtime claims are optional. The identity provider organization ID is present only when the identity provider account belongs to an AWS organization. Directory context is included only when group-based access is configured. AWS derives `aws:OriginIdentity/InitialAWSSessionAge` for requests made with a session that carries the initial session issue time.

**Preview release**  
Agent and workload identity is in preview release for AWS Identity and Access Management (IAM) and is subject to change.

An agent or workload identity session also contains Subject and Issuer, and for an account-level template, the identity provider account. It contains WorkloadIdentityTemplateArn instead of FederatedProviderArn.

### Identify the originator and identity provider

Core origin identity identifies the end user that started the workflow, the external identity provider used for federation, and the AWS ownership boundary for the corresponding IAM identity provider. Subject identifies the end user. Issuer and FederatedProviderArn identify the external identity provider and IAM identity provider resource. IdentityProviderAccount identifies the AWS account that owns the IAM identity provider. IdentityProviderOrgID identifies that account's AWS organization when the account belongs to one.

> [!IMPORTANT]
> `aws:OriginIdentity/IdentityProviderAccount` and `aws:OriginIdentity/IdentityProviderOrgID` are AWS-derived ownership keys. They identify the AWS account that owns the IAM identity provider and, when applicable, the AWS organization that contains that account. AWS STS uses these values to determine the [TIP propagation boundary](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html#id_roles_providers_tip_propagation). Customers do not configure these values, and callers cannot change them after AWS STS attaches them to the session.

The following table lists each core origin identity key, when it appears, what it identifies, and where its value comes from.

The selected Subject source must be present. Choose a source that is stable and unique within the identity provider. The value must meet the [source-value requirements](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_context_keys.html#id_roles_providers_tip_federation_context_keys_meet_source_value_requirements). For source-selection guidance, see [Configure TIP for a SAML provider](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_configure_saml.html) or [Configure TIP for an OIDC provider](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_configure_oidc.html).

If you do not configure Subject type, AWS STS does not attach `aws:OriginIdentity/SubjectType`.

### Evaluate the age of the initial IAM federation session

These keys are available only for TIP context established through IAM federation. They remain available when that IAM federation context propagates through supported role assumptions. TIP context established directly through IAM Identity Center or IAM Roles Anywhere, and agent and workload identity sessions, do not include this key pair. `aws:OriginIdentity/InitialAWSSessionIssueTime` identifies when the initial IAM federation session was issued. `aws:OriginIdentity/InitialAWSSessionAge` identifies how old that initial session is when a request is evaluated. These are AWS-derived system keys. Customers do not configure them as runtime-claim mappings.

The following table shows when each key is present, what it represents, and how AWS produces the value.

Within the [TIP propagation boundary](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html#id_roles_providers_tip_propagation), the issue time does not reset when the session assumes another role. AWS STS propagates the original `aws:OriginIdentity/InitialAWSSessionIssueTime` value, and AWS derives a new `aws:OriginIdentity/InitialAWSSessionAge` value for each request made with the resulting session. Outside the boundary, AWS STS does not propagate the TIP context, so neither key is available from that context.

Use date [condition operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html) with `aws:OriginIdentity/InitialAWSSessionIssueTime`. Use numeric condition operators with `aws:OriginIdentity/InitialAWSSessionAge`. A positive date or numeric condition does not match a request that omits the tested key. A `Deny` statement that uses a negated operator can also match a request that omits the key. Add a `Null` condition with the value `false` when the `Deny` should apply only to requests that contain the key.

### Map identity provider runtime claims

Runtime-claim mappings attach optional, session-specific identity provider values to TIP context. Each mapping has a required source and an optional target-key suffix:
- A required source field in a SAML assertion or claim in an OIDC token
- An optional target-key suffix that determines the resulting TIP context key

Each runtime context key uses this format:

```
aws:TransactionContext/IdentityProvider/<TargetKey>
```

The customer selects the source and can optionally specify a target-key suffix. If `TargetKey` is omitted, IAM uses `SourceKey` as the target-key suffix. If `TargetKey` is provided, it can differ from `SourceKey`. The identity provider supplies the source value during federation. AWS STS verifies the assertion or token and attaches the value under the resulting runtime context key.

When you configure TIP through an IAM API, CLI, or SDK, `KeyDefinitionList` in the `ContextProvider` request parameter defines the runtime-claim mappings. The following table lists the runtime-specific members, what each member controls, and whether it is required.

For the reserved source-key values that select standard SAML assertion fields, see [Configure TIP for a SAML provider](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_configure_saml.html#id_roles_providers_tip_federation_configure_saml-create-programmatically).

IAM applies the same character requirements to every source and target key in `ContextProvider`: the required Subject source, the optional Subject type source, each runtime-claim source, and each optional runtime-claim target suffix. In API, AWS CLI, and AWS SDK requests, these values are represented by `SubjectSourceKey`, `SubjectTypeSourceKey`, `KeyDefinitionList[].SourceKey`, and `KeyDefinitionList[].TargetKey`.

Each supplied key must contain 1 to 128 characters. It can contain only ASCII letters and digits, single spaces, and the characters `_ . : / = + - @ #`. It cannot start or end with a space or contain two consecutive spaces.

IAM reserves the effective target-key suffixes `subject`, `subjecttype`, `identitystorearn`, `identitycenterinstancearn`, and `identitycentersessionid`, in any capitalization. The effective suffix is `TargetKey` when you provide it and `SourceKey` when you omit `TargetKey`.

Runtime claims are optional and do not replace the required Subject. Each `SourceKey` must be unique without regard to case. Each effective target-key suffix must also be unique without regard to case.

### Meet source-value requirements

The Subject, a mapped Subject type, and each mapped runtime claim must contain a single value. AWS STS accepts strings, numbers, and Boolean values and represents accepted numbers and Boolean values as strings. A value can contain up to 128 characters. Most emoji and some less common characters count as two or more characters toward this limit.

A value can contain letters, accent marks, vowel signs, numbers, symbols, and punctuation marks from any script, except `*` and `?`. Symbols include emoji and currency signs. The characters in IAM Identity Center user names and email addresses meet this requirement unless they include `*` or `?`.

A value that contains a space can contain only letters, numbers, spaces, and the characters `_`, `.`, `:`, `/`, `=`, `+`, `-`, and `@`. It cannot include any other symbol or punctuation mark, or a separate accent mark or vowel sign, such as the signs used in Devanagari, Tamil, and Thai. For a runtime claim, this requirement also applies to a value that contains another Unicode separator character, such as the no-break space or the line separator. In a Subject, the only separator allowed is the ASCII space (U\+0020), and a Subject cannot start or end with a space.

For example, AWS STS accepts `mary_major@example.com`, `Carlos Salazar`, `María García`, and `carlos.salazar#1`. It rejects `Carlos Salazar #1` and `Mary O'Major` because a value that contains a space cannot contain `#` or an apostrophe.

No value can contain `*`, `?`, control characters, formatting characters, private-use characters, or unassigned code points. For example, AWS STS rejects emoji that are combined with a zero-width joiner, such as `👨‍💻`.

AWS STS does not normalize values. A value written with a single accented character, such as `é` (U\+00E9), is different from the same text written with a separate accent mark (`e` followed by U\+0301). Policy conditions compare the exact characters, so write condition values in the same form that your identity provider sends.

For an OIDC token, AWS STS flattens an object claim nested one level into `<claim>/<member>` sources. For example, you can map `org/team` from `"org": {"team": "payments"}`. The object claim itself is not a mappable value and is treated as absent. AWS STS rejects a mapped object nested more than one level deep. It also rejects a flattened key that collides with another claim of the same name, even when neither claim is mapped.

AWS STS rejects the federation request with `InvalidIdentityToken` in these cases:
- The required Subject source is absent.
- A configured mapped Subject type source is absent.
- A configured source is present but empty or contains only whitespace or space separators.
- A configured source contains multiple values, exceeds 128 characters, uses an unsupported type, or contains a character that is not allowed.
- The Subject starts or ends with a space or contains a separator character other than a space.
- A mapped Subject type has a value other than `user` or `workload`.
- A claim mapped to a target key ending in `IssueTime`, with that capitalization, does not contain an integer.
- A target key matches, without regard to case, the `Age` key derived from another target key ending in `IssueTime`, such as `loginAge` when the token also supplies a claim mapped to `loginIssueTime`.

An absent optional runtime claim is omitted from the session. A present optional runtime claim that violates a requirement causes the federation request to fail.

TIP context shares the capacity of the AWS STS session token with other session data; it does not have a separate fixed aggregate runtime-claim quota in the IAM service model. If the combined session content is too large, the federation request fails with `PackedPolicyTooLarge`.

Customer-selected runtime claims use `aws:TransactionContext/IdentityProvider/*`. They do not use the `aws:OriginIdentity/*` namespace reserved for core origin identity.

### Resolve group membership through directory context

When you configure TIP for a SAML or OIDC provider, you can select **Allow granting permissions to groups** to associate the provider with an IAM Identity Center instance. For the selection and setup procedure, see [Configure group-based access for TIP](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_configure_group_access.html). TIP then includes directory context that supported AWS services use to resolve the Subject and evaluate group-based access.

The following table identifies the directory context keys, what each key represents, and where its value comes from.

These values are not identity provider claim mappings. They connect the propagated Subject to the directory used by supported AWS services. The Subject value must match the corresponding user's **Username** in IAM Identity Center so that the AWS service can resolve group membership.

When group-based access is configured, `aws:IdentityCenterInstanceArn` and `aws:IdentityStoreArn` are available for evaluation in applicable IAM policy conditions. Use these keys to restrict access to the expected IAM Identity Center instance or identity store. A `StringEquals` condition that tests either key does not match when the request does not contain that key.

### See the resulting TIP context

The following examples distinguish the identity provider input, customer configuration, AWS-derived values, and resulting context. They do not include directory context because group-based access is not configured. For complete configuration requests, see [Configure TIP for a SAML provider](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_configure_saml.html) or [Configure TIP for an OIDC provider](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_configure_oidc.html).

#### OIDC workload example

**Identity provider input.** An OIDC provider issues a token that AWS STS verifies. The token contains the following claims:

```json
{
  "sub": "workload-1234567890",
  "environment": "production"
}
```

**Customer configuration.** The customer selects `sub` as the Subject, configures the fixed Subject type `workload`, and maps `environment` to the target-key suffix `environment`.

**AWS-derived context.** AWS derives the Issuer, federated provider ARN, identity provider account, and identity provider organization ID from the configured OIDC provider and its owning account. The customer does not configure these values as runtime-claim mappings. AWS STS also records the initial AWS session issue time.

**Resulting TIP context.** AWS STS attaches:

```
aws:OriginIdentity/Subject = "workload-1234567890"
aws:OriginIdentity/Issuer = "idp.example.com"
aws:OriginIdentity/FederatedProviderArn = "arn:aws:iam::111122223333:oidc-provider/idp.example.com"
aws:OriginIdentity/IdentityProviderAccount = "111122223333"
aws:OriginIdentity/IdentityProviderOrgID = "o-a1b2c3d4e5"
aws:OriginIdentity/SubjectType = "workload"
aws:OriginIdentity/InitialAWSSessionIssueTime = "1790000000"
aws:TransactionContext/IdentityProvider/environment = "production"
```

#### SAML user example

**Identity provider input.** A SAML provider sends `user@example.com` in `Subject/NameID` and includes a `department` assertion attribute with the single value `Finance`.

**Customer configuration.** The customer selects `Subject/NameID` as the Subject, configures the fixed Subject type `user`, and maps the `department` attribute to the target-key suffix `department`.

**AWS-derived context.** AWS derives the Issuer as the lowercase hexadecimal SHA-384 hash of the DER-encoded public key that it used to verify the assertion's signature. The value identifies the signing key, not the assertion's `<Issuer>` entity ID. AWS also derives the federated provider ARN and identity provider account from the configured SAML provider. The example account belongs to an AWS organization, so AWS derives the identity provider organization ID. AWS STS also records the initial AWS session issue time.

**Resulting TIP context.** AWS STS attaches:

```
aws:OriginIdentity/Subject = "user@example.com"
aws:OriginIdentity/Issuer = "0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef"
aws:OriginIdentity/FederatedProviderArn = "arn:aws:iam::111122223333:saml-provider/ExampleProvider"
aws:OriginIdentity/IdentityProviderAccount = "111122223333"
aws:OriginIdentity/IdentityProviderOrgID = "o-a1b2c3d4e5"
aws:OriginIdentity/SubjectType = "user"
aws:OriginIdentity/InitialAWSSessionIssueTime = "1790000000"
aws:TransactionContext/IdentityProvider/department = "Finance"
```

The examples do not show `aws:OriginIdentity/InitialAWSSessionAge` because AWS derives that key for requests made with the resulting session rather than storing it in TIP context.

### Preserve TIP context across the workflow

The following scenarios show when TIP context persists as a workflow uses additional IAM roles:
- **A federated session directly assumes another role.** An end user federates into Role A with TIP context and then uses that session to assume Role B. AWS STS first applies the [TIP propagation boundary](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html#id_roles_providers_tip_propagation). If Role B is within the boundary, AWS STS carries TIP context into the new role session without requiring a customer-authored Allow for `sts:SetContext`. An applicable explicit Deny for `sts:AssumeRole` or `sts:SetContext` causes the complete request to fail. If Role B is outside the boundary, AWS STS does not carry TIP context into the new session. The role assumption can still succeed if `sts:AssumeRole` is otherwise authorized.
- **An AWS service assumes an IAM service role.** An end user calls a supported AWS service with a TIP session. When the AWS service uses its own credentials to assume an [IAM service role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_for-service.html) for that workflow, AWS STS applies the [same TIP propagation boundary](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html#id_roles_providers_tip_propagation). Within the boundary, AWS STS reattaches the caller's TIP context to the service role credentials. Outside the boundary, the role assumption can still succeed, but the service role credentials do not contain TIP context.

When TIP context that originated through IAM federation propagates within the [TIP propagation boundary](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html#id_roles_providers_tip_propagation), AWS STS carries `aws:OriginIdentity/InitialAWSSessionIssueTime` unchanged. AWS STS does not carry `aws:OriginIdentity/InitialAWSSessionAge`. AWS derives an updated age for each request made with the resulting session.

TIP context has these properties:
- **Attached after validation:** AWS STS attaches identity-provider values only after validating the SAML assertion or OIDC token.
- **Immutable:** A downstream caller cannot change or remove an attached value.
- **Persistent within the TIP propagation boundary:** Supported workflows preserve the context as they use additional IAM roles within the [TIP propagation boundary](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html#id_roles_providers_tip_propagation).
- **Namespace-separated:** Core identity and runtime claims use different namespaces, so a runtime claim cannot replace the Subject or Issuer.

### Use and inspect TIP context

TIP context does not grant permissions by itself. Customers can use the context in IAM policy conditions and inspect it in AWS CloudTrail records.

#### Use TIP context in IAM policies

All AWS services can use TIP context when they evaluate an IAM policy for a request made with credentials that carry TIP context. If an AWS service uses an IAM service role, it must carry TIP context into the service role credentials before the context is available for policy evaluation.

For condition keys and policy examples, see [Control TIP for IAM federation with IAM policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_policies.html). To check which AWS services can use TIP context in IAM policies, see [AWS services that support TIP](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_services.html).

#### Inspect TIP context in AWS CloudTrail

AWS CloudTrail records TIP context in the federation event that creates the TIP session. For later requests, supported events can include the context carried by the role session.

The following table shows the CloudTrail location for each TIP context category.

For event paths, recipient accounts, personal-information disclosure, CloudTrail surfaces, retention, redaction, policy safeguards, and logging examples, see [Logging TIP activity with AWS CloudTrail](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_cloudtrail.html).

## Options / Props

### Understand the context established through IAM federation

| Context category | Keys or namespace | What it represents | 
| --- | --- | --- | 
| Core origin identity | `aws:OriginIdentity/*` | The end user that originated the workflow, the authenticating identity provider, the AWS account that owns the IAM identity provider, the AWS organization that contains that account when applicable, and the optional Subject type | 
| Initial session context | `aws:OriginIdentity/InitialAWSSessionIssueTime`<br />`aws:OriginIdentity/InitialAWSSessionAge` | When the initial IAM federation session was issued and how old that session is when a request is evaluated | 
| Identity provider runtime claims | `aws:TransactionContext/IdentityProvider/*` | Additional session-specific values that the identity provider supplies from sources selected by the customer | 
| Directory context | `aws:IdentityCenterInstanceArn` and `aws:IdentityStoreArn` | References to the IAM Identity Center instance and identity store that supported AWS services use to resolve the Subject's group membership | 

### Identify the originator and identity provider

| Context key | Presence | What it identifies | Value source | 
| --- | --- | --- | --- | 
| `aws:OriginIdentity/Subject` | Every IAM federation session with TIP context | The end user that started the workflow | The identity provider supplies the value from the customer-selected SAML assertion field or OIDC token claim. AWS STS validates the assertion or token before attaching the selected value. | 
| `aws:OriginIdentity/Issuer` | Every IAM federation session with TIP context | The external identity provider that authenticated the Subject | AWS derives the value from the identity provider used for federation. For OIDC federation, `aws:OriginIdentity/Issuer` is the OIDC token's `iss` claim without the `https://` prefix. AWS preserves the host, path, and any trailing slash. For SAML federation, `aws:OriginIdentity/Issuer` is the lowercase hexadecimal SHA-384 hash of the DER-encoded public key that AWS used to verify the SAML assertion's signature. The resulting value identifies the signing key, not the SAML assertion Issuer element. | 
| `aws:OriginIdentity/FederatedProviderArn` | Every IAM federation session with TIP context | The IAM identity provider through which the identity entered AWS | AWS derives the ARN from the IAM identity provider used for federation. | 
| `aws:OriginIdentity/IdentityProviderAccount` | Every IAM federation session with TIP context | The AWS account that owns the IAM identity provider used for federation | AWS derives the account ID from the validated IAM identity provider ARN. When AWS STS carries TIP context within the [TIP propagation boundary](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html#id_roles_providers_tip_propagation), this value remains unchanged through role chains and AWS service workflows that use an IAM service role. | 
| `aws:OriginIdentity/IdentityProviderOrgID` | When the identity provider account belongs to an AWS organization | The AWS organization that contains the account that owns the IAM identity provider | AWS derives the organization ID from the identity provider account. The key is absent when that account does not belong to an AWS organization. When AWS STS carries TIP context within the [TIP propagation boundary](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html#id_roles_providers_tip_propagation), this value remains unchanged through role chains and AWS service workflows that use an IAM service role. | 
| `aws:OriginIdentity/SubjectType` | Optional | Whether the end user is a `user` or `workload` | The customer configures `user` or `workload` as a fixed value, or selects a SAML assertion field or OIDC token claim. For a mapped value, the identity provider supplies the value and AWS STS validates the assertion or token before attaching it. | 

### Evaluate the age of the initial IAM federation session

| Context key | Presence | What it represents | Value source and behavior | 
| --- | --- | --- | --- | 
| `aws:OriginIdentity/InitialAWSSessionIssueTime` | Every IAM federation session with TIP context | When AWS STS created the initial TIP session | AWS STS records the value as whole epoch seconds during initial federation. AWS STS carries the value unchanged when TIP context propagates through supported role assumptions within the [TIP propagation boundary](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html#id_roles_providers_tip_propagation). | 
| `aws:OriginIdentity/InitialAWSSessionAge` | Requests made with a session that carries `aws:OriginIdentity/InitialAWSSessionIssueTime`, including role chaining from that session. Absent when AWS STS evaluates the role trust policy for the initial `AssumeRoleWithSAML` or `AssumeRoleWithWebIdentity` request, and when an AWS service assumes a role with an extracted context assertion. | The number of seconds since the initial TIP session was issued | AWS derives the value for each of those requests. The value is not stored in the role session or propagated to another role session. | 

### Map identity provider runtime claims

| `ContextProvider` member | Purpose | Requirement | 
| --- | --- | --- | 
| `KeyDefinitionList` | Contains the runtime-claim mappings | Optional; up to 10 entries | 
| `KeyDefinitionList[].SourceKey` | Identifies the source field in a SAML assertion or claim in an OIDC token | Required for each mapping; 1 to 128 characters | 
| `KeyDefinitionList[].TargetKey` | Supplies the suffix appended to `aws:TransactionContext/IdentityProvider/` | Optional. If omitted, IAM uses `SourceKey`. If provided, it must contain 1 to 128 characters; an empty value is invalid. | 

### Resolve group membership through directory context

| Context key | What it identifies | Value source | 
| --- | --- | --- | 
| `aws:IdentityCenterInstanceArn` | The IAM Identity Center instance associated with the IAM identity provider | The customer selects the IAM Identity Center instance. IAM stores the provider association. AWS STS attaches the instance ARN to the TIP session. | 
| `aws:IdentityStoreArn` | The identity store associated with that IAM Identity Center instance | IAM derives and stores the identity store ARN from the selected instance. AWS STS attaches it to the TIP session. | 

### Inspect TIP context in AWS CloudTrail

| TIP context category | AWS CloudTrail location | 
| --- | --- | 
| Core origin identity | `userIdentity.onBehalfOf` | 
| Identity provider runtime claims | `userIdentity.transactionContext.IdentityProvider` | 
| Directory context | `userIdentity.onBehalfOf.identityCenterInstanceArn` and `userIdentity.onBehalfOf.identityStoreArn` | 

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_context_keys.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_context_keys.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-01)

## Related

- [identities](./README.md)
- [Trusted identity propagation with IAM](./id-roles-providers-tip.md)
- [TIP for IAM federation](./id-roles-providers-tip-federation.md)
- [Getting started with TIP for IAM federation](./id-roles-providers-tip-federation-getting-started.md)
- [Configure TIP for an IAM identity provider](./id-roles-providers-tip-federation-configure.md)
- [Configure TIP for a SAML provider](./id-roles-providers-tip-federation-configure-saml.md)
- [Configure TIP for an OIDC provider](./id-roles-providers-tip-federation-configure-oidc.md)
- [Configure group-based access for TIP](./id-roles-providers-tip-federation-configure-group-access.md)
- [Control TIP for IAM federation with IAM policies](./id-roles-providers-tip-federation-policies.md)
- [Logging TIP activity with AWS CloudTrail](./id-roles-providers-tip-cloudtrail.md)
- [AWS services that support TIP](./id-roles-providers-tip-services.md)
