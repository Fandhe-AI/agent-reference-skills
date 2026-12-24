# ratelimit

| Name | Description | Path |
|------|-------------|------|
| Overview | Package overview, installation, and constructor options for `@upstash/ratelimit` | [overview.md](./overview.md) |
| Algorithms | Fixed Window, Sliding Window, and Token Bucket algorithm reference | [algorithms.md](./algorithms.md) |
| Methods | `limit()`, `blockUntilReady()`, `resetUsedTokens()`, `getRemaining()`, `setDynamicLimit()`, `getDynamicLimit()` | [methods.md](./methods.md) |
| Features | Ephemeral cache, timeout, analytics, multi-region, multiple limits, dynamic limits, custom rates | [features.md](./features.md) |
| Traffic Protection | Deny-list blocking by IP, user agent, country; auto IP deny list | [traffic-protection.md](./traffic-protection.md) |
| Redis Command Costs | Commands consumed per algorithm and feature for billing estimation | [costs.md](./costs.md) |
| Strapi Integration | `@upstash/strapi-plugin-upstash-ratelimit` setup and configuration | [integrations-strapi.md](./integrations-strapi.md) |
| Python SDK | `upstash-ratelimit` Python SDK: connectionless rate limiting with `FixedWindow` / `SlidingWindow` / `TokenBucket`, `limit()`, `block_until_ready()` | [python-sdk.md](./python-sdk.md) |
| Vite | Rate limit a Vite app's API routes (Express / Hono / Cloudflare Worker), `429` handling in React, identifiers, `trust proxy` caveat | [vite.md](./vite.md) |
