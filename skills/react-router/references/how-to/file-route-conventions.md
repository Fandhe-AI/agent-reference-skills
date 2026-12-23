# File Route Conventions

The `@react-router/fs-routes` package enables file-system based routing where filenames in `app/routes/` automatically map to URL paths.

**Available in:** Framework mode only.

## Signature / Usage

1. Install: `npm i @react-router/fs-routes`
2. Use `flatRoutes()` in `app/routes.ts`
3. Name files following the conventions below

```ts
// app/routes.ts
import { type RouteConfig } from "@react-router/dev/routes";
import { flatRoutes } from "@react-router/fs-routes";

export default flatRoutes() satisfies RouteConfig;
```

| Filename | URL |
|---|---|
| `_index.tsx` | `/` |
| `about.tsx` | `/about` |
| `concerts.$city.tsx` | `/concerts/:city` |
| `concerts._index.tsx` | `/concerts` |
| `_auth.login.tsx` | `/login` (nested under `_auth.tsx` layout) |
| `concerts_.mine.tsx` | `/concerts/mine` (no layout nesting) |
| `($lang)._index.tsx` | `/` or `/:lang` |
| `$.tsx` | catch-all |
| `sitemap[.]xml.tsx` | `/sitemap.xml` |

```tsx
// Folder routes: app/routes/concerts.$city/route.tsx
export async function loader({ params }) {
  return fakeDb.getAllConcertsForCity(params.city);
}
```

### Ignoring route files

Use `ignoredRouteFiles` to exclude routes with [minimatch](https://www.npmjs.com/package/minimatch) globs. Paths are relative to the app directory. The following example ignores `app/routes/home.tsx` and the folder route at `app/routes/staff/route.tsx`.

```tsx filename=app/routes.ts
import { type RouteConfig } from "@react-router/dev/routes";
import { flatRoutes } from "@react-router/fs-routes";

export default flatRoutes({
  ignoredRouteFiles: ["routes/home.tsx", "routes/staff"],
}) satisfies RouteConfig;
```

For a folder route, the glob matches the folder path itself. On Windows, escape the backslashes in folder paths, as in ``String.raw`routes\\staff` ``.

Set `rootDirectory` to look for routes in another directory. Globs are still relative to the app directory, so the following example looks for routes in `app/file-routes` and ignores `app/file-routes/home.tsx`.

```tsx filename=app/routes.ts
import { type RouteConfig } from "@react-router/dev/routes";
import { flatRoutes } from "@react-router/fs-routes";

export default flatRoutes({
  rootDirectory: "file-routes",
  ignoredRouteFiles: ["file-routes/home.tsx"],
}) satisfies RouteConfig;
```

## Notes

- Supported extensions: `.js`, `.jsx`, `.ts`, `.tsx`
- Files inside a folder route (other than `route.tsx`) are NOT treated as routes
- For catch-all routes, return `data({}, 404)` from the loader for a proper 404 response
- Configure `ignoredRouteFiles` or `rootDirectory` options in `flatRoutes()` as needed
- 8.5.4 ([CHANGELOG](https://github.com/remix-run/react-router/blob/react-router@8.5.5/CHANGELOG.md), [PR #15879](https://github.com/remix-run/react-router/pull/15879)): ordinary filenames that end in `_index`, such as `search_index.tsx`, are not treated as index routes
- Source: https://reactrouter.com/how-to/file-route-conventions (docs/how-to/file-route-conventions.md at tag react-router@8.5.5: https://github.com/remix-run/react-router/blob/react-router@8.5.5/docs/how-to/file-route-conventions.md)

## Related

- [./resource-routes.md](./resource-routes.md)
- [./route-module-type-safety.md](./route-module-type-safety.md)
