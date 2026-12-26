# IP Restriction Middleware

Restricts access based on client IP addresses using allowlists and denylists. Supports CIDR notation.

## Signature / Usage

```ts
import { ipRestriction } from 'hono/ip-restriction'
import { getConnInfo } from '@hono/bun' // use the helper for your runtime

app.use('*', ipRestriction(getConnInfo, {
  denyList: ['192.168.2.0/24'],
  allowList: ['127.0.0.1', '::1'],
}))
```

### Function rules

A rule can also be a function. It receives an object with the client's `addr` and `type` (`'IPv4'` or `'IPv6'`) and returns `true` if the address matches. Function rules can be mixed with string rules in the same list, which is useful when the decision depends on more than an address range, for example an allowlist maintained elsewhere:

```ts
app.use(
  '*',
  ipRestriction(getConnInfo, {
    allowList: ['127.0.0.1', ({ addr }) => isAllowed(addr)],
  })
)
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `getConnInfo` | `(c: Context) => ConnInfo` | **Required.** Runtime-specific connection info helper |
| `options.denyList` | `(string \| (({ addr, type }) => boolean))[]` | IP addresses, ranges or function rules to block |
| `options.allowList` | `(string \| (({ addr, type }) => boolean))[]` | IP addresses, ranges or function rules to allow |
| `errorHandler` | `(remote, c) => Response \| Promise<Response>` | Optional custom error response when access is denied |

## Notes

- Supported IP formats: IPv4 static (`192.168.2.0`), IPv4 CIDR (`192.168.2.0/24`), IPv6 static (`::1`), IPv6 CIDR (`::1/10`), wildcard (`*`).
- Use the `getConnInfo` helper matching your runtime: `@hono/bun`, `@hono/deno`, `@hono/node-server/conninfo`, etc.
- `allowList` takes precedence over `denyList` when an IP matches both.
- IPv6 addresses are compared in canonical compressed form. Addresses passed in expanded form (e.g. `0000:0000::1`) are automatically normalized. This canonicalization was added in v4.12.21 to prevent bypass via non-canonical representations.
- Source: https://hono.dev/docs/middleware/builtin/ip-restriction (honojs/website@fd04aed, retrieved 2026-12-26)

## Related

- [Combine](./combine.md)
