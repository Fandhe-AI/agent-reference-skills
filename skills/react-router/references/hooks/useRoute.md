# unstable_useRoute

Returns the current route's `handle`, `loaderData`, and `actionData`, or those of a matched route identified by `routeId`. Available in Framework and Data modes.

## Signature / Usage

```tsx
function useRoute<Args extends UseRouteArgs>(
  ...args: Args
): UseRouteResult<Args>
```

```tsx
import { unstable_useRoute as useRoute } from "react-router";

let currentRoute = useRoute();
let rootRoute = useRoute("root");

// A registered non-root route may not currently be matched:
let dashboard = useRoute("routes/dashboard");
if (dashboard) {
  console.log(dashboard.handle, dashboard.loaderData);
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `routeId` | `string` | Optional route ID (`args`). Omit it to read the current route; pass it to infer the fields from registered route module types. Without an ID, the fields are typed as `unknown` |

Returns an object with the route's `handle`, `loaderData`, and `actionData`, or `undefined` if the specified route is not matched. Individual fields can be `undefined` when the handle or data is unavailable.

## Notes

- Experimental (`unstable_`): subject to breaking changes in minor/patch releases; watch release notes closely
- Source: https://reactrouter.com/api/hooks/useRoute (docs/api/hooks/useRoute.md at tag react-router@8.5.5: https://github.com/remix-run/react-router/blob/react-router@8.5.5/docs/api/hooks/useRoute.md)

## Related

- [useRouteLoaderData](./useRouteLoaderData.md)
- [useLoaderData](./useLoaderData.md)
- [useMatches](./useMatches.md)
