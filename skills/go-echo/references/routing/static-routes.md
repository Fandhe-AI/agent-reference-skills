# Static Routes (Overview)

Beyond dynamic handlers, `Echo`/`Group` can register routes that serve files directly from a filesystem (`Static`, `StaticFS`) or a single file (`File`), instead of invoking a handler function.

## Signature / Usage

```go
func (e *Echo) Static(pathPrefix, fsRoot string, middleware ...MiddlewareFunc) RouteInfo
func (e *Echo) StaticFS(pathPrefix string, filesystem fs.FS, middleware ...MiddlewareFunc) RouteInfo
func (e *Echo) File(path, file string, middleware ...MiddlewareFunc) RouteInfo
```

```go
e := echo.New()
e.Static("/static", "assets") // /static/js/main.js -> assets/js/main.js
```

## Notes

- These registrations participate in the same radix-tree routing and match-type priority as regular routes (see [Match Types](./match-types.md)).
- Since v5.4.0, paths with `.`, `..` or empty segments return 404, and non-default escaping in file names needs `Config.EnablePathUnescapingStaticFiles`; see [Static Files](../response/static-files.md).
- Full options, embedded-filesystem usage (`StaticFS` with `echo.MustSubFS`), and the `Echo#Filesystem` default are documented in [Static Files](../response/static-files.md).
- Since v5.4.3, a static route-guard bypass involving encoded empty path segments (non-default path-matching or unescaping configurations) is fixed: raw and decoded request paths and wildcard boundaries are validated, and correctly escaped filenames and static prefixes such as `/assets*` are preserved (GHSA-v97q-3xf5-rj74). Source: https://github.com/labstack/echo/releases/tag/v5.4.3 (fetched 2026-11-14).
- Since v5.4.7, `Static`, `StaticFS`, `Group.Static` and `Group.StaticFS` with a prefix without a trailing slash register `prefix/*` (plus `prefix` for the redirect to `prefix/`) instead of `prefix*`, and return the `RouteInfo` of `prefix/*`. Before the fix, `/assetsadmin/private.txt` was served from `<root>/admin/private.txt` for `e.Static("/assets", root)`, bypassing a guard on `/assets/admin` (GHSA-76qj-xf66-r429). File names that only start with the prefix (for example `/img-logo.png` for `e.Static("/img-", dir)`) are no longer served, which supersedes the v5.4.3 remark above about prefixes such as `/assets*`. Source: https://github.com/labstack/echo/releases/tag/v5.4.7 (fetched 2026-12-10).

## Related

- [Static Files](../response/static-files.md)
- [Match Types](./match-types.md)
- [Groups](./groups.md)
