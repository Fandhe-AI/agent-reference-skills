---
source: https://firebase.google.com/docs/reference/rules/rules.Path
---

# Path

Location of a resource, for example the argument of `get()` and `exists()`.

## Signature / Usage

```
/path/to/resource
```

```
path("path/to/resource")
```

```
// Make the path '/path/something/another' by binding a map
(/path/$(foo)/$(bar)).bind({"foo": "something", "bar": "another"})
```

## Options / Props

| Member | Description |
| --- | --- |
| `path(string)` | Converts a string to a path |
| `x == y` | Compares two paths |
| `x[f]`, `x.f` | Value of the binding field `f` |
| `x[i]` | Value at the index `i` |
| `bind(map)` | Replaces the bindings of the path with the values of a map |

## Notes

- A raw path starts with `/`.
- Source: https://firebase.google.com/docs/reference/rules/rules.Path (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [cloud.firestore variables and functions](./firestore.md)
- [Rules language](../rules/rules-language.md)
