# matchPath

Performs pattern matching on a URL pathname and returns information about the match.

## Signature / Usage

```typescript
function matchPath<Path extends string>(
  pattern: PathPattern<Path> | Path,
  pathname: string,
): PathMatch<ParamParseKey<Path>> | null
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `pattern` | `PathPattern<Path> \| Path` | The pattern to match against the URL pathname. A plain string is treated as a pattern with `caseSensitive: false` and `end: true`; a `PathPattern` object allows finer control |
| `pathname` | `string` | The URL pathname to match against the pattern |

Returns a `PathMatch` object if the pattern matches, or `null` otherwise.

## Notes

- Throws if the pattern contains more than 12 optional (`?`) markers
- Available in **Framework Mode**, **Data Mode**, and **Declarative Mode** (all three modes)
- 8.5.0 ([CHANGELOG](https://github.com/remix-run/react-router/blob/react-router@8.5.1/packages/react-router/CHANGELOG.md), [PR #15425](https://github.com/remix-run/react-router/pull/15425)): fixed `matchPath` not treating a static segment as optional when it contains characters outside `[\w-]`
- 8.5.3 ([CHANGELOG](https://github.com/remix-run/react-router/blob/react-router@8.5.5/CHANGELOG.md), [PR #15827](https://github.com/remix-run/react-router/pull/15827)): rejects excessively large optional route path combinations
- 8.5.5 ([CHANGELOG](https://github.com/remix-run/react-router/blob/react-router@8.5.5/CHANGELOG.md), [PR #15939](https://github.com/remix-run/react-router/pull/15939)): optional segments in route definitions are also limited to 12, but a route's count includes the optional segments of its parent routes
- Source: https://reactrouter.com/api/utils/matchPath (docs/api/utils/matchPath.md at tag react-router@8.5.5: https://github.com/remix-run/react-router/blob/react-router@8.5.5/docs/api/utils/matchPath.md)

## Related

- [matchRoutes](./matchRoutes.md)
- [generatePath](./generatePath.md)
