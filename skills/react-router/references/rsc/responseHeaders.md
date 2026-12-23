# unstable_responseHeaders

Returns the outgoing response headers for the current request. Use it to set headers, such as `Set-Cookie`, from server functions, loaders, actions, resource routes, and middleware (before calling `next()`). It doesn't contain the incoming request headers; use `unstable_getRequest()` for those. Available in Data and Framework modes (RSC).

## Signature / Usage

```tsx
function responseHeaders(): Headers
```

```tsx
"use server";
import { unstable_responseHeaders } from "react-router";
import { themeCookie } from "./cookies.server";

export async function setTheme(formData: FormData) {
  let theme = String(formData.get("theme"));
  unstable_responseHeaders().append(
    "Set-Cookie",
    await themeCookie.serialize(theme),
  );
}
```

## Notes

- Experimental (`unstable_`): subject to breaking changes in minor/patch releases; watch release notes closely
- `set`, `append`, and `delete` calls are applied in order, on top of its other headers, to the response React Router creates for the route, so middleware sees them on the response from `next()`, and its changes stay on that response when it returns it
- A fresh `Response`, `data()`, or redirect that middleware returns or throws, before or after `next()`, keeps its own headers and status and doesn't get them, unless middleware copies them from the response `next()` returns
- Error responses React Router renders get them, with the error's status: for a thrown `Error`, or for a non-redirect `Response` or `data()` thrown on a UI route, which renders the route's `ErrorBoundary`
- `Set-Cookie` headers are always appended, so `set` and `delete` on `Set-Cookie` only affect the cookies set through `unstable_responseHeaders()`
- Headers React Router manages, such as `Content-Type`, `Content-Length`, and `Location`, can't be set. Writes throw once the response has been created, which includes while server components render
- 8.5.4 ([CHANGELOG](https://github.com/remix-run/react-router/blob/react-router@8.5.5/CHANGELOG.md), [PR #15729](https://github.com/remix-run/react-router/pull/15729)): added
- Source: https://reactrouter.com/api/rsc/responseHeaders (docs/api/rsc/responseHeaders.md at tag react-router@8.5.5: https://github.com/remix-run/react-router/blob/react-router@8.5.5/docs/api/rsc/responseHeaders.md)

## Related

- [unstable_responseStatus](./responseStatus.md)
- [unstable_matchRSCServerRequest](./matchRSCServerRequest.md)
- [React Server Components](../how-to/react-server-components.md)
