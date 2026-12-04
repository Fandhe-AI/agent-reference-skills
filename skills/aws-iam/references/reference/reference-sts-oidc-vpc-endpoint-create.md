---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_sts_oidc_vpc_endpoint_create.html
---

# Create a VPC endpoint for AWS STS OIDC discovery

## Signature / Usage

AWS Security Token Service (AWS STS) OIDC discovery is a pair of public endpoints that serve the metadata and verification keys relying parties need to validate JSON Web Tokens (JWTs) issued by [outbound identity federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_outbound.html).

When you enable outbound identity federation, AWS STS publishes an account-specific issuer URL. This URL hosts two OpenID Connect (OIDC) discovery endpoints. Relying parties fetch these endpoints to obtain the metadata and public keys they need to verify the JWTs that [GetWebIdentityToken](https://docs.aws.amazon.com/STS/latest/APIReference/API_GetWebIdentityToken.html) issues:
- `{issuer_url}/.well-known/openid-configuration` — The OIDC discovery document
- `{issuer_url}/.well-known/jwks.json` — The JSON Web Key Set (JWKS) that contains the token signature verification keys

By default, reaching these endpoints from your VPC requires an internet gateway, NAT device, VPN connection, or connection. To keep this traffic on the AWS network instead, create an interface VPC endpoint for the STS OIDC discovery endpoint.

> [!NOTE]
> The STS OIDC discovery endpoint serves only the two endpoints listed above. It does not serve any AWS STS API operation. To call `GetWebIdentityToken`, `AssumeRole`, or any other AWS STS operation privately, use the `com.amazonaws.{{region}}.sts` endpoint service. See [Create a VPC endpoint for AWS STS](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_sts_vpc_endpoint_create.html).

### Choosing the right endpoint service

Outbound identity federation uses two distinct network paths. Most workloads that both mint and verify tokens need both endpoint services.

You do not need the STS OIDC discovery endpoint if the only party that verifies your tokens is an external service outside AWS. That service fetches your issuer URL over the public internet, and its traffic does not enter your VPC.

### Considerations

Consider the following before you create an interface VPC endpoint for STS OIDC discovery.
- **VPC endpoint policies are not supported.** Both discovery APIs serve publicly available data, and the STS OIDC discovery endpoint does not enforce VPC endpoint policies. Use security groups and subnet placement to control which resources can reach the endpoint.
- **Only two paths are served.** The endpoint accepts HTTPS `GET` requests to `/.well-known/openid-configuration` and `/.well-known/jwks.json` only. All other paths and methods return an error.

### Creating an interface VPC endpoint for STS OIDC discovery

You can create a VPC endpoint for the STS OIDC discovery endpoint using either the Amazon Virtual Private Cloud console or the AWS Command Line Interface. For more information, see [Access an AWS service using an interface VPC endpoint](https://docs.aws.amazon.com/vpc/latest/privatelink/create-interface-endpoint.html) in the *Amazon VPC User Guide*.

Create a VPC endpoint for STS OIDC discovery using the following service name:
- `com.amazonaws.{{region}}.sts-oidc`

If you enable private DNS for the endpoint, you can send requests to `sts-oidc.{{region}}.amazonaws.com` and they will resolve to the endpoint's network interfaces within your VPC.

### Sending requests through the endpoint

When a relying party in your VPC needs to verify a JWT, it fetches the OIDC discovery document and JWKS from the issuer URL. The issuer hostname (for example, `{{uuid}}.tokens.sts.global.api.aws`) uses a different domain than the endpoint (`sts-oidc.{{region}}.amazonaws.com`), so it does not resolve to the VPC endpoint by default.

To route requests for the issuer hostname through the endpoint, create an Amazon Route 53 private hosted zone for your issuer hostname and add an alias record that points to the VPC endpoint. After you create the hosted zone, resources in the VPC resolve the issuer hostname to the endpoint's network interfaces. Standard OIDC libraries can then fetch the discovery documents with no code changes. For more information about creating a private hosted zone, see [Working with private hosted zones](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/hosted-zones-private.html) in the *Amazon Route 53 Developer Guide*.

> [!NOTE]
> The endpoint service is regional, but a single endpoint serves discovery requests for any issuer UUID in the partition. Create endpoints in the Regions where your verifiers run; you do not need one per issuer account.

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_outbound_token_claims.html

```
{
  "iss": "https://abc123-def456-ghi789-jkl012.tokens.sts.global.api.aws",
  "aud": "https://api.example.com",
  "sub": "arn:aws:iam::123456789012:role/DataProcessingRole",
  "iat": 1700000000,
  "exp": 1700000900,
  "jti": "xyz123-def456-ghi789-jkl012",
  "https://sts.amazonaws.com/": {
    "aws_account": "123456789012",
    "source_region": "us-east-1",
    "org_id": "o-abc1234567",
    "ou_path": "o-a1b2c3d4e5/r-ab12/ou-ab12-11111111/ou-ab12-22222222/",
    "principal_tags": {
      "environment": "production",
      "team": "data-engineering",
      "cost-center": "engineering"
    },
    "lambda_source_function_arn": "arn:aws:lambda:us-east-1:123456789012:function:process-data",
    "request_tags": {
      "job-id": "job-2024-001",
      "priority": "high",
      "data-classification": "sensitive"
    }
  }
}
```

## Options / Props

### Choosing the right endpoint service

| Task | Endpoint service | Authentication | 
| --- | --- | --- | 
| Mint a JWT (sts:GetWebIdentityToken) | com.amazonaws.{{region}}.sts | AWS SigV4 | 
| Read /.well-known/openid-configuration | com.amazonaws.{{region}}.sts-oidc | None (unauthenticated) | 
| Read /.well-known/jwks.json | com.amazonaws.{{region}}.sts-oidc | None (unauthenticated) | 

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_sts_oidc_vpc_endpoint_create.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_sts_oidc_vpc_endpoint_create.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_outbound_token_claims.html (retrieved 2026-12-02): the source page has no code; the `iss` claim of the JWT that this page's relying parties verify is the account-specific issuer hostname (`<uuid>.tokens.sts.global.api.aws`) discussed under "Sending requests through the endpoint". The donor page is in the `identities` category.
- The STS OIDC discovery endpoint does not support VPC endpoint policies, as the page states; use security groups and subnet placement to control access.
- Distance: external-service OIDC federation from GitHub Actions is covered by the github-docs skill, and Claude Console / OpenAI organization administration by anthropic-admin-platform / openai-platform-ops; this page covers only the AWS IAM / AWS STS side.

## Related

- [reference](./README.md)
- [Interface VPC endpoints](./reference-interface-vpc-endpoints.md)
- [Control access to AWS STS with VPC endpoint policies](./reference-sts-vpc-endpoint-policies.md)
- [Understanding token claims](../identities/id-roles-providers-outbound-token-claims.md)
