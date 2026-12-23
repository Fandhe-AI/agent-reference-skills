# redirect

Creates an HTTP redirect `Response` with a `Location` header. Defaults to `302 Found`. Use inside loaders or actions to send the user to another URL.

## Signature / Usage

```typescript
function redirect(url: string, init?: number | ResponseInit): Response
```

```typescript
import { redirect } from "react-router";

export async function loader({ request }: Route.LoaderArgs) {
  if (!isLoggedIn(request)) {
    throw redirect("/login");
  }
  // continue with loader logic
}
```

Custom status code:

```typescript
throw redirect("/new-location", 301);
```

Custom headers:

```typescript
return redirect("/dashboard", {
  headers: { "Set-Cookie": "session=abc; Path=/" },
});
```

## Notes

- Defaults to status `302 Found`; pass `301`, `303`, `307`, or `308` as needed
- Can be `throw`n or `return`ed from a loader/action
- Performs client-side navigation (uses `history.pushState`); use `redirectDocument` for a full page reload
- Accepts absolute URLs and can navigate to external domains — applications should validate any user-supplied redirect inputs to avoid open-redirect vulnerabilities
- Available in **Framework Mode** and **Data Mode** only (not Declarative Mode)
- 8.5.5 ([CHANGELOG](https://github.com/remix-run/react-router/blob/react-router@8.5.5/CHANGELOG.md), [PR #15932](https://github.com/remix-run/react-router/pull/15932)): redirect and navigation targets that begin with three or more slashes, or with a backslash after the first two slashes, are rejected. Protocol-relative destinations must be exactly `//` followed by a host, as before (`//example.com/path` still works when passed explicitly). Scheme-prefixed destinations with extra slashes, such as `https:///example.com/path`, are rejected as external navigations
- 8.5.2 ([CHANGELOG](https://github.com/remix-run/react-router/blob/react-router@8.5.5/CHANGELOG.md), [PR #15753](https://github.com/remix-run/react-router/pull/15753)): `redirect()`, `redirectDocument()` and `replace()` no longer set `status: 302` on the `ResponseInit` passed to them

## Related

- [redirectDocument](./redirectDocument.md)
- [replace](./replace.md)
- [data](./data.md)
