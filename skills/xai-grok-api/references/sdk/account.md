---
source: https://docs.grok.com/developers/sdk/typescript/models-and-account
---

# Account

Inspect the active API key's name, permissions, and status with `client.account.apiKey()`.

## Signature / Usage

```typescript
const apiKeyInfo = await client.account.apiKey();
console.log(apiKeyInfo.name, apiKeyInfo.acls, apiKeyInfo.api_key_disabled);
```

## Notes

- Source: https://docs.grok.com/developers/sdk/typescript/models-and-account (retrieved 2026-12-07)

## Related

- [Models](https://docs.grok.com/developers/sdk/typescript/models-and-account)
- [Client configuration](./client-configuration.md)
