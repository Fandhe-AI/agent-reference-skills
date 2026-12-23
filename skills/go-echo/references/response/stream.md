# Stream

Sends an arbitrary data stream with a given content type, `io.Reader`, and status code.

## Signature / Usage

```go
Context#Stream(code int, contentType string, r io.Reader) error
```

```go
func(c *echo.Context) error {
	f, err := os.Open("<PATH_TO_IMAGE>")
	if err != nil {
		return err
	}
	defer f.Close()
	return c.Stream(http.StatusOK, "image/png", f)
}
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| code | int | HTTP status code to send |
| contentType | string | MIME type of the stream, e.g. `image/png` |
| r | io.Reader | Source to copy into the response body |

## Notes

- Since v5.5.0, the status is sent with the first write, so a read error before the first chunk reaches the error handler instead of producing an empty success response. Source: https://github.com/labstack/echo/releases/tag/v5.5.0 and https://github.com/labstack/echo/blob/v5.5.0/context.go (fetched 2026-12-23).
- Behavior change in v5.5.0: if the reader flushes `c.Response()` before returning its first chunk, the response is sent with status 200 instead of the status passed to `Stream`. Source: https://github.com/labstack/echo/releases/tag/v5.5.0 (fetched 2026-12-23).

## Related

- [Blob](./blob.md)
- [File](./file.md)
