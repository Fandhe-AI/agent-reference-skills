---
source: https://docs.cloud.google.com/api-gateway/docs/path-templating
---

# Understand path templating

API Gateway routes incoming requests by path template. A template has three components: exact match, single wildcard match and double wildcard match. This page also covers URL-encoded slashes, adjacent slashes, syntax rules and limits.

## Signature / Usage

### Exact match

A templated path without any `*` or `**` wildcard segments becomes an exact path match. Here the gateway accepts only `/shelves`:

```text
...
paths:
  /shelves:
    get:
      summary: List shelves
...
```

### Single wildcard matching

A variable `{var}` (or, in OpenAPI 2.0 only, `{var=*}`) matches one path segment of at least one character, with an optional trailing slash. For variable expansion, all characters except `[-_.~/0-9a-zA-Z]` are percent-encoded.

```text
...
paths:
  /shelves/{shelf}/books/{book}:
    get:
      summary: Retrieve a book
...
```

The gateway accepts requests that match this regular expression:

```text
^/shelves/[^/]+/books/[^/]+/?$
```

### Double wildcard matching

A variable `{var=**}` matches all characters including `/`, zero or more characters, with an optional trailing slash.

OpenAPI 2.0:

```text
...
paths:
  /shelves/{shelf=*}/books/{book=**}:
    get:
      summary: Retrieve a book
...
```

OpenAPI 3.x:

```text
...
paths:
  /shelves/{shelf}/books/{book}:
    get:
      summary: Retrieve a book
      parameters:
      - name: shelf
        in: path
        schema:
          type: string
      - name: book
        in: path
        schema:
          type: string
        x-google-parameter:
          pattern: '**'
...
```

Corresponding regular expression, where `book` matches any characters including slashes:

```text
^/shelves/[^/]+/books/.*/?$
```

### URL-encoded forward slashes

Adapted (not in the official docs): fixed the indentation of the source example (operations, `responses` and `security` were nested at inconsistent depths) so it is valid YAML; field names and values are unchanged.

```yaml
securityDefinitions:
  api_key:
    type: "apiKey"
    name: "key"
    in: "query"
paths:
  /shelves/{shelf}:
    get:
      parameters:
      - in: path
        name: shelf
        type: string
        required: true
        description: Shelf ID.
      summary: List shelves
      operationId: GetShelf
      responses:
        '200':
          description: A successful response
          schema:
            type: string
  /shelves/{shelf}/books/{book}:
    get:
      parameters:
      - in: path
        name: shelf
        type: string
        required: true
        description: Shelf ID.
      - in: path
        name: book
        type: string
        required: true
        description: Book ID
      summary: Retrieve a book
      operationId: GetBook
      responses:
        '200':
          description: A successful response
          schema:
            type: string
      security:
      - api_key: []
```

## Options / Props

### Syntax rules

| Rule | Valid | Invalid |
|---|---|---|
| Variable names begin with a letter or `_`, and contain only letters, numbers, `_`, `.` and `-` | `{my_var}`, `{var-1}`, `{var.name}` | `{1var}`, `{my var}` |
| A path segment cannot mix a parameter and literal characters | `/prefix/{var}` | `/prefix-{var}`, `/{var}suffix` |
| Only exception: a custom method suffix starting with `:` in the last segment | `/{var}:customMethod` | `/{var}:customMethod/suffix` |
| No multiple parameters per segment | `/{var1}/{var2}` | `/{var1}{var2}` |
| No nested parameters | `/{var}` | `/{{var}}` |
| Double wildcard segments only in the last path segment | `/prefix/{var=**}`, `/prefix/**` | `/{var=**}/suffix`, `/**/suffix` |

### Limits

| Limit | Value |
|---|---|
| Number of parameters per path | 60 |
| Variable name length | 100 |
| Path length (with or without templating) | 512 |

## Notes

- Corrected from the official docs: the example began its second path and several nested keys at inconsistent indentation (for example `responses:` indented deeper than `operationId:`, and `/shelves/{shelf}/books/{book}:` and `security:` outside the `paths`/operation levels); the indentation was repaired.
- OpenAPI 3.x: `/shelves/{shelf=*}/books/{book=*}` syntax is not supported and is rejected. Double wildcard `{var=**}` syntax is not supported in OpenAPI 3.x; use `x-google-parameter` with `pattern: '**'`. In OpenAPI 2.0, double wildcard variables can only be in the last segment, so `/shelves/{shelf=**}/books/{book=**}` is not allowed.
- URL-encoded slashes (`%2F`) are not treated as slashes (RFC 3986): `%2Fshelves` does not match `/shelves`. Warning (source): if your backend treats `%2F` as a slash after the gateway matched a template, requests may match unexpected operations and cause over-privileged access. In the example, `/shelves/shelf_1%2Fbooks%2Fbook_2` is processed by the gateway as `GetShelf` with no API key check, but a backend that normalizes `%2F` may process it as `GetBook`.
- Multiple adjacent slashes are not normalized by the gateway (RFC 3986): `/shelves///` is not matched or forwarded as `/shelves/`. Warning (source): if your backend merges adjacent slashes, requests may match unexpected gateway operations and cause over-privileged access.
- The first four blocks are fragments (they contain `...` in the source), so they are shown in `text` fences.
- Source: https://docs.cloud.google.com/api-gateway/docs/path-templating (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [oasv3-extensions.md](./oasv3-extensions.md)
- [oasv2-extensions.md](./oasv2-extensions.md)
- [openapi-limitations.md](./openapi-limitations.md)
- [passing-data.md](./passing-data.md)
