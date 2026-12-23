# DefaultBinder

`echo.DefaultBinder` is the built-in `Echo#Binder` implementation used by `Context#Bind`. It also exposes standalone functions to bind a single source (body, query, path, or headers) without pulling in the other sources.

## Signature / Usage

```go
echo.BindBody(c, &payload)
echo.BindQueryParams(c, &payload)
echo.BindPathValues(c, &payload)
echo.BindHeaders(c, &payload)
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `echo.BindBody` | `func(c *echo.Context, i any) error` | Binds only the request body (`json`/`xml` tags) |
| `echo.BindQueryParams` | `func(c *echo.Context, i any) error` | Binds only query parameters (`query` tags) |
| `echo.BindPathValues` | `func(c *echo.Context, i any) error` | Binds only path parameters (`param` tags) |
| `echo.BindHeaders` | `func(c *echo.Context, i any) error` | Binds only header values (`header` tags) |

## Notes

- Use these functions when you need to bind from a single source explicitly instead of the combined precedence order applied by `Context#Bind`.
- `echo.DefaultBinder` is assigned to `Echo#Binder` by default; a custom binder can wrap it to add or replace behavior.
- Since v5.4.5, `BindHeaders` no longer panics on nil or empty header value slices. Since v5.4.1, binding supports OpenAPI date formats. Source: https://github.com/labstack/echo/releases/tag/v5.4.5 and https://github.com/labstack/echo/releases/tag/v5.4.1 (fetched 2026-11-14).
- Since v5.4.7, binding path, query, header or form data into a map whose value type is not `string`, `[]string` or `any` returns an error (`400 Bad Request`) instead of skipping the values, and named string types no longer panic. Source: https://github.com/labstack/echo/releases/tag/v5.4.7 (fetched 2026-12-10).
- Since v5.5.0, `BindBody` matches the request media type case-insensitively. Source: https://github.com/labstack/echo/releases/tag/v5.5.0 and https://github.com/labstack/echo/blob/v5.5.0/bind.go (fetched 2026-12-23).
- Since v5.5.0, binding into an embedded scalar pointer such as ``struct { *Identifier `query:"id"` }`` no longer panics; a nil embedded pointer is allocated during binding. Source: https://github.com/labstack/echo/releases/tag/v5.5.0 and https://github.com/labstack/echo/blob/v5.5.0/bind.go (fetched 2026-12-23).

## Related

- [Bind](./bind.md)
- [Custom Binder](./custom-binder.md)
- [Fluent Binder](./fluent-binder.md)
