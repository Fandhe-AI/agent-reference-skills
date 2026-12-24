---
source: https://firebase.google.com/docs/reference/rules/rules.Map
---

# Map

Key-value mapping with string keys, such as `resource.data` and `request.auth.token`.

## Signature / Usage

```
// "c" is not a key in the supplied Map, returns default value 7.
{"a": 3,"b": 2}.get("c", 7) == 7

// Default result can be any type, e.g. a list such as [1, 1].
{"a": [2, 7], "b": [9, 12]}.get("c", [1, 1]) == [1, 1]

// Return a list on a successful match.
{"a": [2, 7],"b": [9, 12]}.get("b", [1, 1]) == [9, 12]

// For nested Maps, use list ["a", "b"] to specify lookup on sub-key "b".
{"a": {"b": 1},"c": 2}.get(["a", "b"], 7) == 1
```

## Options / Props

| Member | Returns | Description |
| --- | --- | --- |
| `x == y` | Boolean | Compares two maps |
| `x[k]`, `x.k` | value | Value of the key |
| `k in x` | Boolean | The key exists |
| `diff(map)` | MapDiff | Compares the map with another map |
| `get(key, default)` | value | Value, or the default when the key does not exist; a list of keys reads a nested map |
| `keys()` | List | Keys |
| `size()` | Integer | Number of entries |
| `values()` | List | Values |

## Notes

- `get()` requires the default value. Use it for optional fields and custom claims.
- Source: https://firebase.google.com/docs/reference/rules/rules.Map (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [MapDiff](./map-diff.md)
- [Data validation](../rules/data-validation.md)
