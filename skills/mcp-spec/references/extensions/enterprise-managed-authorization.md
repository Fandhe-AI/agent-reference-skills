---
source: https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization
---

# Enterprise-Managed Authorization

The `io.modelcontextprotocol/enterprise-managed-authorization` extension lets organizations control MCP server access centrally through their existing identity provider (IdP) instead of each employee authorizing each MCP server individually.

## Signature / Usage

Client declares support in per-request capabilities:

```jsonc
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "...",
  "params": {
    // Other fields...
    "_meta": {
      // Other fields...
      "io.modelcontextprotocol/clientCapabilities": {
        "extensions": {
          "io.modelcontextprotocol/enterprise-managed-authorization": {},
        },
      },
    },
  },
}
```

Flow: the client obtains an Identity Assertion JWT Authorization Grant (ID-JAG) from the enterprise IdP, then exchanges it for an access token at the MCP server's Authorization Server.

```mermaid
sequenceDiagram
    participant UA as Browser
    participant C as MCP Client
    participant IdP as Enterprise IdP
    participant MAS as MCP Authorization Server
    participant MRS as MCP Resource Server

    C-->>UA: Redirect to IdP
    UA->>IdP: Redirect to IdP
    Note over IdP: User Logs In
    IdP-->>UA: IdP Authorization Code
    UA->>C: IdP Authorization Code
    C->>IdP: Token Request with IdP Authorization Code
    IdP-->>C: ID Token

    C->>IdP: Exchange ID Token for ID-JAG
    note over IdP: Evaluate Policy
    IdP-->>C: Responds with ID-JAG
    C->>MAS: Token Request with ID-JAG
    note over MAS: Validate ID-JAG
    MAS-->>C: MCP Access Token

    loop
    C->>MRS: Call MCP API with Access Token
    MRS-->>C: MCP Response with Data
    end
```

## Options / Props

### Token requests

The ID-JAG request is an RFC 8693 Token Exchange sent to the enterprise IdP's token endpoint:

| Parameter | Value |
| --- | --- |
| `requested_token_type` | `urn:ietf:params:oauth:token-type:id-jag` |
| `subject_token` / `subject_token_type` | The Identity Assertion and its type. SAML clients can instead exchange the assertion for a Refresh Token and send that. |
| `audience` | The issuer identifier of the MCP Authorization Server |
| `resource` | The resource identifier of the MCP Server. Optional. If included, the access token issued for the ID-JAG is audience-restricted to that MCP Server. If omitted, behavior depends on the authorization server (for example a default resource, or an `invalid_target` error). |

The ID-JAG is then exchanged for an access token at the MCP Authorization Server's token endpoint using the `urn:ietf:params:oauth:grant-type:jwt-bearer` grant.

### Implementation support

The source lists products with public documentation for at least one role. The list is not comprehensive: a missing product or an empty cell does not mean that a role is unsupported. Labels are the vendor's own release label: Available, Early access, Experimental.

| Product | Issues ID-JAGs | Accepts ID-JAGs | Notes |
| --- | --- | --- | --- |
| Athenz | Available | Available | Open source. ZTS issues ID-JAGs through token exchange and accepts them through the JWT bearer grant. |
| Auth0 | - | Early access | Cross App Access for Resource Apps, early access on Enterprise, B2B Pro, and B2B Essential plans. Auth0 validates ID-JAGs from an external OIDC or SAML enterprise connection. |
| AuthPlane | - | Available | Self-hosted authorization server for MCP. Accepts ID-JAGs through the JWT bearer grant, enabled by default since v0.2.0. |
| Descope | Available | Available | Agentic Identity Hub issues ID-JAGs for agents through token exchange. As the MCP server's authorization server, Descope validates ID-JAGs against per-tenant trusted issuers and returns Descope access tokens. |
| Janssen Project | Available | Available | Since 2.2.0, off by default behind the `identity_assertion_authz_grant` feature flag, targeting draft revision 04. |
| Keycloak | - | Experimental | Accepting role since 26.7.0 behind the `identity-assertion-jwt` feature flag. The guide targets draft revision 01. |
| Okta | Available | Available | Cross App Access (XAA). Issuing is included in Okta SSO for Identity Engine orgs, capped at 250 ID-JAGs per user per resource app per month. Higher volume requires Okta for AI Agents. Custom authorization servers accept Okta-issued ID-JAGs through the JWT bearer grant with Okta for AI Agents. |
| Ping Identity | Available | Available | PingFederate 13.1 and later. Issues ID-JAGs through token exchange on an SP connection and accepts them on an OAuth assertion grant IdP connection. |
| Scalekit | - | Early access | Enterprise plan. Scalekit enables XAA per workspace on request. |
| Stytch | - | Available | Connected Apps in B2B projects exchange an ID-JAG from an external workforce IdP for a Stytch access token through the JWT bearer grant. |
| ThunderID | Available | Available | Open-source IAM project of LF Decentralized Trust, 1.0 and later. Ships a dedicated Enterprise-Managed Authorization guide covering both roles. |
| WorkOS AuthKit | - | Early access | WorkOS enables Cross App Access per environment on request, with no server code changes needed after that. Not supported with Standalone MCP Auth. |

Server frameworks that accept ID-JAGs include Cloudflare's `workers-oauth-provider` (experimental `enterpriseManagedAuthorization` option since 0.7.0) and FastMCP 4.0 and later (beta). Vendor documentation links are on the source page.

## Notes

- Source: https://raw.githubusercontent.com/modelcontextprotocol/modelcontextprotocol/aa5ff743903c20d5e6af50f16eeb0418705ea063/docs/extensions/auth/enterprise-managed-authorization.mdx (`main` commit `aa5ff74`, retrieved 2026-12-26; unversioned site path `/extensions/`). The normative specification is in the ext-auth repository (`specification/stable/enterprise-managed-authorization/2026-07-28/`, not reproduced here); the source page also references SEP-990.
- Key aspects: centralized policy at the IdP, single sign-on, policy enforcement before token issuance (group membership, role assignments, conditional access), and centralized revocation: when an administrator revokes an employee's access, the IdP stops issuing ID-JAGs for that employee to any MCP client, but access tokens already issued keep working until they expire or are revoked.
- Client requirements, as listed in the source: declare support; support SSO and save the Identity Assertion (OpenID ID Token or SAML assertion); request an ID-JAG from the enterprise IdP's token endpoint and exchange it at the MCP Authorization Server's token endpoint (see Token requests), without redirecting the user to the MCP Authorization Server's authorization endpoint; support organization-level IdP configuration; handle scope errors gracefully.
- Servers: use an authorization server that accepts ID-JAGs (see Implementation support); optionally publish a resource descriptor for IdP admin consoles.
- MCP Authorization Servers: advertise support by adding `urn:ietf:params:oauth:grant-profile:id-jag` to `authorization_grant_profiles_supported` and `urn:ietf:params:oauth:grant-type:jwt-bearer` to `grant_types_supported` in the metadata; validate ID-JAGs (JWT signature against the IdP JWKS, audience, issuer, expiration); map IdP claims (scope and resource information) to permissions; for account linking use the subject claim as the primary stable identifier and fall back to the email claim for pre-existing accounts.
- Typically requires client-level support from the organization's IT team in addition to the MCP client application. Extensions are opt-in and never active by default.
- ID-JAG is defined in the IETF `draft-ietf-oauth-identity-assertion-authz-grant`; implementations track different draft revisions, so check each vendor's documentation for the revision it targets.
- Spec requirements here; concrete OAuth provider implementations are in better-auth and supabase.

## Related

- [Authorization Extensions](./auth-extensions.md)
- [OAuth Client Credentials](./oauth-client-credentials.md)
- [Extension Client Matrix](./client-matrix.md)
