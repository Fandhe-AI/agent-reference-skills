---
source: https://docs.cloud.google.com/apigee/docs/api-platform/antipatterns/oauth-long-expiration
---

# Antipattern: long expiration times for OAuth tokens

A long expiration time for an access token or refresh token in the OAuthV2 policy widens the window of vulnerability if a token leaks, and lets tokens accumulate in the persistent store, which can degrade performance over time. This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately).

## Signature / Usage

### Antipattern 1: 10-day access and refresh tokens

These examples show what to avoid; they open a long window for a leaked token.

```xml
<OAuthV2 name="OAuth-GenerateAccessToken">
    <Operation>GenerateAccessToken</Operation>
    <ExpiresIn>864000000</ExpiresIn> <!-- 10 days -->
    <RefreshTokenExpiresIn>864000000</RefreshTokenExpiresIn> <!-- 10 days -->
    <SupportedGrantTypes>
      <GrantType>authorization_code</GrantType>
    </SupportedGrantTypes>
    <GenerateResponse enabled="true"/>
</OAuthV2>
```

### Antipattern 2: 200-day refresh token

```xml
<OAuthV2 name="OAuth-GenerateAccessToken">
  <Operation>GenerateAccessToken</Operation>
  <ExpiresIn>1800000</ExpiresIn> <!-- 30 minutes -->
  <RefreshTokenExpiresIn>17280000000</RefreshTokenExpiresIn> <!-- 200 days -->
  <SupportedGrantTypes>
    <GrantType>authorization_code</GrantType>
  </SupportedGrantTypes>
  <GenerateResponse enabled="true"/>
</OAuthV2>
```

## Options / Props

| Setting | Guidance in the source |
|---------|------------------------|
| Access token lifetime (`<ExpiresIn>`) | Short; a good starting point is 30 minutes, probably 30 minutes or less, and substantially shorter than the refresh token lifetime |
| Refresh token lifetime (`<RefreshTokenExpiresIn>`) | Start with 24 hours; make it a multiple of the access token lifetime, for example 24 hours or 7 days, as the user experience requires |

## Notes

- Example 2 impact: at 10 requests/second the API can generate as many as 864,000 tokens a day, and 200-day refresh tokens accumulate in the data store for their whole lifetime. In Apigee hybrid, excessive token accumulation may also contribute to disk space exhaustion in the persistence layer.
- Apigee supports the client credentials, password, implicit and authorization code grant types in the OAuthV2 policy, plus custom grants (including Token Exchange, IETF RFC 8693). The OAuth and OAuthV2 policy documentation belongs to `gcp-apigee`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/antipatterns/oauth-long-expiration (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [antipatterns-overview.md](./antipatterns-overview.md)
