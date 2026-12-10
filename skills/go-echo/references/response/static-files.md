# Static Files

Serves static assets (images, JS, CSS, PDFs, fonts) from the filesystem or an embedded `fs.FS`, either as a whole directory prefix or a single file route.

## Signature / Usage

```go
Echo#Static(prefix, root string)
Echo#StaticFS(prefix string, fs fs.FS)
Echo#File(path, file string)
```

```go
// Serve files from "assets" under "/static/*"
e := echo.New()
e.Static("/static", "assets")
// Request: /static/js/main.js -> serves assets/js/main.js
```

```go
// Serve an embedded filesystem
//go:embed "assets/images"
var images embed.FS

func main() {
	e := echo.New()
	e.StaticFS("/images", echo.MustSubFS(images, "assets/images"))
	sc := echo.StartConfig{Address: ":1323"}
	if err := sc.Start(context.Background(), e); err != nil {
		e.Logger.Error("failed to start server", "error", err)
	}
}
```

```go
// Serve a single file (e.g. an index page)
e.File("/", "public/index.html")
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| prefix | string | URL path prefix that maps to `root` |
| root | string | Directory (relative to `Echo#Filesystem`) to serve files from |
| fs | fs.FS | Filesystem implementation to serve from, e.g. `embed.FS` via `echo.MustSubFS` |
| path | string | Route path that serves a single file (`Echo#File`) |
| file | string | File to serve for `path` (`Echo#File`) |

## Notes

- By default Echo uses `os.DirFS(".")` rooted at the current working directory; customize via `e.Filesystem = os.DirFS("assets")`.
- Avoid leading slashes in file paths passed to `Static`/`StaticFS`/`File` when using most `fs.FS` implementations; use relative paths instead.
- `echo.MustSubFS` roots an `fs.FS` (e.g. an `embed.FS`) at the correct subdirectory before passing it to `StaticFS`.
- Since v5.4.0 (v4.16.0): paths with `.`, `..`, or empty segments (such as `/assets//app.js`) return 404. File names with non-default escaping (such as `%2C`, `%40`, or lowercase hex) need `Config.EnablePathUnescapingStaticFiles` (v5) for `Echo#Static` / `Echo#StaticFS`, or `StaticConfig.EnablePathUnescaping` for the middleware. These options decode encoded slashes as well, so do not combine them with route-based access control for subdirectories.
- A dedicated Static middleware is also available for more advanced serving scenarios (e.g. index files, browsing).
- Since v5.4.3, a static route-guard bypass involving encoded empty path segments (non-default path-matching or unescaping configurations) is fixed: raw and decoded request paths and wildcard boundaries are validated, and correctly escaped filenames and static prefixes such as `/assets*` are preserved (GHSA-v97q-3xf5-rj74). Source: https://github.com/labstack/echo/releases/tag/v5.4.3 (fetched 2026-11-14).
- Since v5.4.7, `Static`, `StaticFS`, `Group.Static` and `Group.StaticFS` with a prefix without a trailing slash register `prefix/*` (plus `prefix` for the redirect to `prefix/`) instead of `prefix*`, and return the `RouteInfo` of `prefix/*`. Before the fix, `/assetsadmin/private.txt` was served from `<root>/admin/private.txt` for `e.Static("/assets", root)`, bypassing a guard on `/assets/admin` (GHSA-76qj-xf66-r429). File names that only start with the prefix (for example `/img-logo.png` for `e.Static("/img-", dir)`) are no longer served, which supersedes the v5.4.3 remark above about prefixes such as `/assets*`. Source: https://github.com/labstack/echo/releases/tag/v5.4.7 (fetched 2026-12-10).

## Related

- [File (response)](./file.md)
- [Templates](./templates.md)
