---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_outbound.html
---

# Federating AWS identities to external services

## Signature / Usage

IAM outbound identity federation enables your AWS workloads to securely access external services without storing long-term credentials. Your AWS workloads can request short-lived JSON Web Tokens (JWTs) from AWS Security Token Service (AWS STS) by calling the [GetWebIdentityToken](https://docs.aws.amazon.com/STS/latest/APIReference/API_GetWebIdentityToken.html) API. These tokens are cryptographically signed, publicly verifiable and contain a comprehensive set of claims that assert your AWS workload's identity to external services. You can use these tokens with a wide range of third-party cloud providers, SaaS platforms, and self-hosted applications. External services verify the token's authenticity using AWS's verification keys published at well-known endpoints and use the information in the tokens to make authentication and authorization decisions.

By default, `sub` identifies the IAM principal that requests the token. When credentials that contain [trusted identity propagation (TIP)](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip.html) context call `GetWebIdentityToken`, AWS STS includes each applicable `origin_identity` and `transaction_context` claim from that context in the resulting JWT, regardless of `SubjectMode`. Setting `SubjectMode` to `OriginIdentity` places the TIP Subject in `sub`. The `principal_id` claim identifies the requesting IAM principal. With `OriginIdentity`, the caller can also request Scope values that the external service interprets according to its own authorization model.

Outbound identity federation eliminates the need to store long-term credentials such as API keys or passwords in your application code or environment variables, improving your security posture.

You can control access to token generation and enforce token properties such as signing algorithms, permitted audiences, duration, subject selection, and Scope values using IAM policies.

All token requests are logged in AWS CloudTrail, providing complete audit trails for security monitoring and compliance reporting. You can also customize tokens with tags that appear as custom claims, enabling external services to implement fine-grained, attribute-based access control.

For instructions on setting up outbound federation, see [Getting started with outbound identity federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_outbound_getting_started.html). For more information about token contents, see [Understanding token claims](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_outbound_token_claims.html). For instructions on controlling which workloads can request tokens, see [Controlling access with IAM policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_outbound_policies.html). To use these tokens to assume a role in a different AWS partition, see [Federating AWS identities across AWS partitions](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_outbound_cross_partition.html).

### Common use cases

Using outbound identity federation, your AWS workloads can securely:
- Access resources and services in external cloud providers. For example, a Lambda function processing data can write results to an external cloud provider's storage service or query their database.
- Integrate with external software-as-a-service (SaaS) providers for analytics, data processing, monitoring etc. For example, your Lambda functions can send metrics to observability platforms.
- Authenticate with your own applications hosted on AWS, external cloud providers or on-premises data centers, enabling secure hybrid and multi-cloud architectures. For example, your AWS workloads can interact with containerized applications running in your on-premises Kubernetes cluster.

### How It Works

The following diagram shows the authentication flow for outbound identity federation: your workload requests a token from AWS STS, sends the token to the external service, and the external service verifies the token before granting access. The numbered steps after the diagram describe each stage in detail.

The authentication flow works as follows:

1. The Lambda function calls the [GetWebIdentityToken](https://docs.aws.amazon.com/STS/latest/APIReference/API_GetWebIdentityToken.html) API to request a JSON Web Token (JWT) from AWS Security Token Service (AWS STS). The request can include optional `SubjectMode` and Scope values.

1. AWS STS validates and authorizes the request, then returns a signed JWT to the Lambda function. The token contains the applicable AWS identity and session-context claims, the selected identity in `sub`, and, when requested and accepted, a Scope value in the top-level `scope` claim.

1. The Lambda function sends the JWT to the external service.

1. The external service extracts the issuer URL from the token, verifies it matches a known trusted issuer, and fetches AWS's verification keys and metadata from the OIDC discovery endpoint.

1. The external service uses the verification keys to verify the token's signature and validates claims such as expiration, issuer, audience, and subject. It also validates any AWS identity, session-context, `subject_mode`, and `scope` claims used by its authorization model.

1. After successful validation, the external service grants access according to the identity and claims in the token.

### Verification key rotation

AWS automatically rotates the keys that sign and verify your account's tokens. During automatic rotation, AWS publishes the public key for a new signing key in your issuer's JSON Web Key Set (JWKS) before it signs any token with the new key. It also keeps publishing the old public key until the tokens signed with the old key expire. External services that fetch keys from your JWKS keep working through rotation. If an external service caches the JWKS, it should fetch the JWKS again when its cached copy expires or when it sees an unknown key ID (`kid`). For guidelines on caching keys, see [Cache verification keys and metadata](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_outbound_getting_started.html#cache-verification-keys).

If you disable outbound identity federation and then enable it again, your account gets new keys. Until cached copies of the old keys expire, external services might fail to verify new tokens. If that happens, wait and try again with a new token. The wait can take up to a few hours. If verification keeps failing after that, make sure that the external service has refreshed its cached keys for your issuer.

### Outbound identity federation and identities for agents and workloads

**Preview release**  
Agent and workload identity is in preview release for AWS Identity and Access Management (IAM) and is subject to change.

AWS Security Token Service (AWS STS) also issues JSON Web Tokens (JWTs) through GetWebIdentityToken for workloads under a workload identity provider that uses the Secure Production Identity Framework for Everyone (SPIFFE) scheme. This operation uses the same `sts:GetWebIdentityToken` action, but the token's issuer is your workload identity provider, not your AWS account's outbound federation issuer, and it identifies your workload, not an IAM role. When a workload's role session carries an agent or workload identity, the workload can call GetWebIdentityToken with `TokenType` set to `JWT_SVID`. The response is a JSON Web Token SPIFFE Verifiable Identity Document (JWT-SVID), a JWT that follows the SPIFFE standard. A workload with an agent or workload identity can also call GetCertificate to get an X.509 SPIFFE Verifiable Identity Document (X.509-SVID).

Use outbound identity federation when the external service only needs to know which AWS account or role is calling. Use a JWT-SVID when the service must tell individual workloads apart, or when it already trusts SPIFFE identities, such as a service mesh.

A role session that carries an agent or workload identity can't use `SubjectMode` `OriginIdentity`. AWS STS rejects the request with a `ValidationException`. To get a token whose subject is the workload, set `TokenType` to `JWT_SVID`.

**Roles that already use outbound identity federation**  
A JWT-SVID uses the same IAM action, `sts:GetWebIdentityToken`, as outbound identity federation. If a role's policy already allows that action, a workload that uses the role can request JWT-SVIDs for its own identity without a new grant. A role can get a JWT-SVID only for the identity that its own session carries. You don't need to turn on outbound identity federation for the account to get JWT-SVIDs. To control JWT-SVID requests separately, add a condition on `sts:TokenType`, whose values are `AWSIdentity` and `JWT_SVID`.

For more information, see [Authenticate to services outside AWS](https://docs.aws.amazon.com/IAM/latest/UserGuide/workload-identity-authenticate-external.html).

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_outbound_getting_started.html

```bash
aws iam enable-outbound-web-identity-federation
```

## Options / Props

### Outbound identity federation and identities for agents and workloads

|  | Outbound identity federation token | JWT-SVID for an agent or workload | 
| --- | --- | --- | 
| Identifies | The IAM role session | The workload, such as `spiffe://corp.example.com/payments/checkout` | 
| `sub` claim | The ARN of the IAM principal that requested the token, such as the role ARN | The workload identifier, the same value as `aws:OriginIdentity/Subject` | 
| Issuer and signing keys | Your AWS account's issuer URL. Each account has its own | Your workload identity provider. Each provider has its own issuer URL and its own keys, ES384 and RS256. | 
| Custom claims from tags | Supported | Not supported | 
| Lifetime | Set by `DurationSeconds` | 60–3,600 seconds, and never longer than the remaining role session | 
| Available to | Any role session with permission | Only a role session that carries an agent or workload identity | 
| What it proves | The call comes from this AWS account and role | The call comes from this specific workload | 
| Best for | The external service needs to know your account or role | The external service needs to tell individual workloads apart, or already uses SPIFFE | 

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_outbound.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_outbound.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_outbound_getting_started.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the page introduces outbound identity federation, and the borrowed fence is the AWS CLI command that enables it for the account.
- The figure of the authentication flow is not reproduced; the numbered steps that describe the flow stay as in the source.
- Distance: GitHub Actions workflow setup is covered by the github-docs skill, and Claude Console / OpenAI organization administration by anthropic-admin-platform / openai-platform-ops; this page covers only the AWS IAM side.

## Related

- [identities](./README.md)
- [Getting started with outbound identity federation](./id-roles-providers-outbound-getting-started.md)
- [Understanding token claims](./id-roles-providers-outbound-token-claims.md)
- [Controlling access with IAM policies](./id-roles-providers-outbound-policies.md)
- [Trusted identity propagation with IAM](./id-roles-providers-tip.md)
- [Federating AWS identities across AWS partitions](./id-roles-providers-outbound-cross-partition.md)
- [Setting up cross-partition identity federation](./id-roles-providers-outbound-cross-partition-setup.md)
- [Controls for cross-partition identity federation](./id-roles-providers-outbound-cross-partition-controls.md)
- [Auditing cross-partition identity federation](./id-roles-providers-outbound-cross-partition-auditing.md)
