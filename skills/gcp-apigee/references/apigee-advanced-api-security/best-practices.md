---
source: https://docs.cloud.google.com/apigee/docs/api-security/best-practices
---

# Advanced API Security best practices and securing APIs with Apigee

Best practices for Advanced API Security (client IP resolution, preserving X-Forwarded-For headers), merged with the Architecture Center guidance on securing applications and APIs with Apigee plus Cloud Armor, reCAPTCHA (WAAP) and Cloud CDN. Applies to Apigee and Apigee hybrid for the Advanced API Security part; Apigee Edge is documented separately.

## Signature / Usage

### Configure client IP resolution

If the default client IP resolution algorithm does not work for your use case, customize it per environment so Advanced API Security finds the appropriate client IP for each request and resolution is consistent. Client IP resolution also requires preserving X-Forwarded-For request headers.

### Preserve X-Forwarded-For request headers

Many platforms can strip XFF headers for security, which is not recommended with Advanced API Security: its machine learning algorithms need the IP address information to identify abuse traffic and to calculate security scores. To determine whether your platform strips XFF headers, make a call like this and check whether the first response line is `"name": "(not set)",` (which means the platform strips them).

Adapted (not in the official docs): the URL is single-quoted (and the `\(` `\)` escapes dropped) because the unquoted `&` would end the command in a shell and run the rest in the background.

```bash
curl 'https://apigee.googleapis.com/v1/organizations/ORG/environments/ENV/stats/x_forwarded_for_ip?select=avg(total_response_time)&timeRange=9/24/2018%2000:00~10/25/2018%2000:00&timeUnit=day' \
 -H "Authorization: Bearer $TOKEN"
```

### Architecture best practices (Architecture Center)

1. Use Apigee as a proxy (facade) layer: Apigee is provisioned in a Google Cloud project and the runtime is peered in a tenant project using VPC Network Peering; use Cloud Interconnect for a private connection to the data center instead of the internet. Apigee reaches GKE backends over RFC 1918 internal IP addresses within the peered network and third-party services through Apigee NAT IP address provisioning.
2. Add Cloud Armor as a WAF layer on the external Application Load Balancer (WAF, DDoS protection, OWASP Top 10 mitigation); rejected requests get an error message and status code.
3. Use WAAP (Cloud Armor + reCAPTCHA + Apigee) for enterprise use cases where API calls come from websites and mobile applications; apps load the reCAPTCHA libraries to generate a token sent with each request. Cloud Armor can deny with a 403; Apigee checks API keys / access tokens and can send a 403.
4. Use Cloud CDN for caching: enable it on the load balancer that serves traffic for Apigee; Cloud CDN checks the cache first, and responses flowing back are cached.

## Options / Props

### Apigee policies for securing APIs

| Policy type | Policy | Security use case |
|---|---|---|
| Traffic management | SpikeArrest | Rate limiting of requests sent to the backend |
| Traffic management | Quota | Enforces quotas (number of API calls) per consumer |
| Traffic management | ResponseCache | Caches responses, reducing requests to the backend |
| Message-level protection | OASValidation | Validates requests or responses against an OpenAPI 3.0 Specification (JSON or YAML) |
| Message-level protection | SOAPMessageValidation | Validates XML messages against a schema and SOAP messages against a WSDL; checks that JSON and XML messages are well formed |
| Message-level protection | JSONThreatProtection | Limits on JSON structures such as arrays and strings |
| Message-level protection | XMLThreatProtection | Evaluates message content and detects corrupt or malformed messages before parsing |
| Message-level protection | RegularExpressionProtection | Rejects content when a predefined regular expression is true |
| Security | BasicAuthentication | Base64 encodes and decodes user credentials |
| Security | VerifyAPIKey | Only allows applications with approved API keys associated with your API products |
| Security | OAuthV2 | OAuth 2.0 grant type operations; generates and validates access tokens |
| Security | JWS and JWT policies | Generates, verifies and decodes JSON Web Tokens and JSON Web Signatures |
| Security | HMAC | Computes and verifies HMAC for authentication and application-level integrity checks |
| Security | SAMLAssertion | Validates signed SAML assertions; generates SAML assertions for outbound XML requests |
| Security | CORS | Sets cross-origin resource sharing headers for APIs consumed by web applications |

### Security points by actor

| Actor | Mechanisms |
|---|---|
| Users | OAuth 2.0, IP address access control |
| Applications | API keys, OAuth 2.0, TLS |
| Developers and partners | SSO, RBAC |
| APIs | OAuth 2.0, OpenID Connect, quotas, spike arrest, threat protection |
| API team | IAM RBAC, federated logic, data masking, audit logs |
| Backend | Private networking, mutual TLS, IP address access control |

## Notes

- The Architecture Center page recommends Cloud Armor for IP address-based and geo-based access control; where that is not possible, use the AccessControl policy. Keystore management lets you configure the keystore and truststore for TLS handshakes between Apigee and your backend.
- API products bundle operations (an API proxy plus resource paths, optionally limited by HTTP methods and quota) and control access through API keys defined in developer apps; the source's example restricts a mobile app to POST on `/v1/payments`.
- The initial architecture in the source (payments and accounts services in a data center, money-transfer service in Google Cloud behind an external Application Load Balancer) is unlikely to scale, to protect from malicious attacks, or to have consistent security and logging practices.
- The source also shows architecture diagrams and numbered request flows for each variant.
- Corrected from the official docs: the original command was `curl https://apigee.googleapis.com/v1/organizations/ORG/environments/ENV/stats/x_forwarded_for_ip?select=avg\(total_response_time\)&timeRange=9/24/2018%2000:00~10/25/2018%2000:00&timeUnit=day \`; the URL is now quoted so `&` is not interpreted by the shell. The source's `timeRange` values are old example dates; adjust them to a recent range.
- Distance line: Cloud Armor, Cloud CDN and the load balancer are covered by `gcp-security` and `gcp-load-balancing`; VPC Network Peering and Cloud Interconnect by `gcp-networking`; reCAPTCHA by `gcp-sdp-fraud-defense`; design guidance in general by `gcp-architecture`.
- Source: https://docs.cloud.google.com/apigee/docs/api-security/best-practices (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/architecture/best-practices-securing-applications-and-apis-using-apigee (retrieved 2026-11-30; merged into this page; CC BY 4.0, code samples Apache 2.0)

## Related

- [abuse-detection.md](./abuse-detection.md)
- [aas-apigee-overview.md](./aas-apigee-overview.md)
- [security-actions.md](./security-actions.md)
