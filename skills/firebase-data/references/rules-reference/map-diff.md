---
source: https://firebase.google.com/docs/reference/rules/rules.MapDiff
---

# MapDiff

Result of `Map.diff()`. All functions return a `Set` of keys.

## Signature / Usage

```
// Compare two Map objects and return whether the key "a" has been
// affected; that is, key "a" was added or removed, or its value was updated.
request.resource.data.diff(resource.data).affectedKeys().hasOnly(["a"]);
```

```
{"a":1}.diff({}).addedKeys() == ["a"].toSet()
```

```
({"a":0, "c":0, "u":0}).diff({"r":0, "c":1, "u": 0}).affectedKeys() ==
     ["a", "r", "c"].toSet()
```

```
{"a":0}.diff({"a":1, "b":4}).changedKeys() == ["a"].toSet()
```

```
{}.diff({"a":1}).removedKeys() == ["a"].toSet()
```

```
{"a": 0}.diff({"a":0}).unchangedKeys() == ["a"].toSet()
```

## Options / Props

For `after.diff(before)`:

| Function | Keys |
| --- | --- |
| `addedKeys()` | In `after`, not in `before` |
| `removedKeys()` | In `before`, not in `after` |
| `changedKeys()` | In both, with different values |
| `affectedKeys()` | Added, removed and changed keys |
| `unchangedKeys()` | In both, with equal values |

## Notes

- Call `diff()` on the new data (`request.resource.data`) and pass the old data (`resource.data`). In the other order, added and removed keys are swapped.
- `affectedKeys().hasOnly([...])` is the usual way to limit the fields that an update can change.
- Source: https://firebase.google.com/docs/reference/rules/rules.MapDiff (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Map](./map.md)
- [Set](./set.md)
- [Data validation](../rules/data-validation.md)
