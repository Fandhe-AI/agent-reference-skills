# unstable_responseStatus

Sets the status of the response for the current request. Use it from server functions, loaders, actions, resource routes, and middleware (before calling `next()`), for example to return a 4xx status when a form submission fails validation. Available in Data and Framework modes (RSC).

## Signature / Usage

```tsx
function responseStatus(status: number): void
```

```tsx
"use server";
import { unstable_responseStatus } from "react-router";

export async function subscribe(formData: FormData) {
  if (!formData.get("email")) {
    unstable_responseStatus(400);
    return { error: "Email is required" };
  }
  // ...
}
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `status` | `number` | The HTTP status code, from 200 to 599 excluding redirects and statuses without a body (204, 205) |

No return value.

## Notes

- Experimental (`unstable_`): subject to breaking changes in minor/patch releases; watch release notes closely
- The status replaces the one React Router would use for the route's response. It doesn't apply to redirects, to errors (when a loader, action, or middleware throws, the error's status is used), or to a `Response` that middleware returns or throws, which keeps its own status. Use `redirect()` to redirect
- Throws once the response has been created, which includes while server components render
- 8.5.4 ([CHANGELOG](https://github.com/remix-run/react-router/blob/react-router@8.5.5/CHANGELOG.md), [PR #15729](https://github.com/remix-run/react-router/pull/15729)): added
- Source: https://reactrouter.com/api/rsc/responseStatus (docs/api/rsc/responseStatus.md at tag react-router@8.5.5: https://github.com/remix-run/react-router/blob/react-router@8.5.5/docs/api/rsc/responseStatus.md)

## Related

- [unstable_responseHeaders](./responseHeaders.md)
- [redirect](../utils/redirect.md)
