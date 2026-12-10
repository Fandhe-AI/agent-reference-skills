# preferredRegion (deprecated)

> **Deprecated**: `preferredRegion` is deprecated. Remove the `preferredRegion` export from route files.

Specifies the preferred deployment region for a route segment; the value is passed to the deployment platform.

## Signature / Usage

```tsx filename="layout.tsx | page.tsx | route.ts"
export const preferredRegion = // string || string[]
```

## Options / Props

| Value | Description |
|------|-------------|
| `string` | Deploy the route to a single specific region, e.g. `'iad1'`. |
| `string[]` | Deploy the route to **all** listed regions (not a single choice), e.g. `['iad1', 'sfo1']`. |

On Vercel, regions were previously only honored when `runtime = 'edge'` was set (now deprecated), and accept: `'auto'` (default, uses the default region), `'global'` (prefer all available regions), `'home'` (prefer the home region). An unsupported value throws an error.

## Notes

- If unspecified, inherits from the nearest parent layout; the root layout defaults to `'auto'`. Route Handlers use only their own export.
- Source: https://nextjs.org/docs/app/api-reference/file-conventions/route-segment-config/preferredRegion (v16.5.1)
- A child segment's value overrides the parent — values are not merged.
- Exact behavior and available region codes are platform-specific; consult your deployment platform's documentation.

## Related

- [runtime](./runtime.md)
- [Route Segment Config overview](../route-segment-config.md)
