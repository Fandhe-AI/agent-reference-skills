---
source: https://developers.cloudflare.com/workers/runtime-apis/nodejs/dns/
---

# dns

`node:dns` provides name resolution via DNS over HTTPS using Cloudflare DNS at 1.1.1.1.

## Signature / Usage

```js
import dns from "node:dns";

const addresses = await dns.promises.resolve4("cloudflare.com");
console.log(addresses);
```

## Notes

- All `node:dns` functions are available, except `lookupService`, which throws a "Not implemented" error when called. (Earlier versions of the official page also listed `lookup` and `resolve` as not implemented.)
- DNS requests execute a subrequest and count toward the Worker's subrequest limit.
- Status: partially supported.
- The official example previously called `dns.promises.resolve4("cloudflare.com", "NS")`, which this page had corrected; the official page now shows `resolve4("cloudflare.com")` without the extra argument.
- Node.js docs: https://nodejs.org/api/dns.html
- Source: https://developers.cloudflare.com/workers/runtime-apis/nodejs/dns/ (cloudflare-docs production 9849621, fetched 2026-12-10)

## Related

- [Node.js compatibility](./overview.md)
- [net](./net.md)
