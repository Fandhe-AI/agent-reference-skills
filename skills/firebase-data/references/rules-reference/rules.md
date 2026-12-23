---
source: https://firebase.google.com/docs/reference/rules/rules
---

# Security Rules reference index

Types and functions of the Security Rules language for Cloud Firestore and Cloud Storage.

## Signature / Usage

Snippet taken from https://firebase.google.com/docs/reference/rules/rules.MapDiff

```
// Compare two Map objects and return whether the key "a" has been
// affected; that is, key "a" was added or removed, or its value was updated.
request.resource.data.diff(resource.data).affectedKeys().hasOnly(["a"]);
```

## Options / Props

### Types

| Type | Members | Page |
| --- | --- | --- |
| `Boolean` | `&&`, `\|\|`, `!`, `bool()` | [boolean.md](./boolean.md) |
| `Integer`, `Float`, `Number` | Arithmetic, comparison, `int()`, `float()` | [number.md](./number.md) |
| `String` | `lower`, `matches`, `replace`, `size`, `split`, `toUtf8`, `trim`, `upper`, `string()` | [string.md](./string.md) |
| `Bytes` | `size`, `toBase64`, `toHexString` | [bytes.md](./bytes.md) |
| `List` | `concat`, `hasAll`, `hasAny`, `hasOnly`, `join`, `removeAll`, `size`, `toSet` | [list.md](./list.md) |
| `Set` | `difference`, `hasAll`, `hasAny`, `hasOnly`, `intersection`, `size`, `union` | [set.md](./set.md) |
| `Map` | `diff`, `get`, `keys`, `size`, `values` | [map.md](./map.md) |
| `MapDiff` | `addedKeys`, `affectedKeys`, `changedKeys`, `removedKeys`, `unchangedKeys` | [map-diff.md](./map-diff.md) |
| `Path` | `bind`, `path()` | [path.md](./path.md) |
| `Duration` | `nanos`, `seconds` | [duration.md](./duration.md) |
| `Timestamp` | `date`, `day`, `dayOfWeek`, `dayOfYear`, `hours`, `minutes`, `month`, `nanos`, `seconds`, `time`, `toMillis`, `year` | [timestamp.md](./timestamp.md) |
| `LatLng` | `distance`, `latitude`, `longitude` | [latlng.md](./latlng.md) |

### Namespaces

| Namespace | Functions | Page |
| --- | --- | --- |
| `debug` | `debug()` (Firestore emulator only) | [debug.md](./debug.md) |
| `duration` | `abs`, `time`, `value` | [duration.md](./duration.md) |
| `firestore` | `exists`, `existsAfter`, `get`, `getAfter`, `request`, `resource` | [firestore.md](./firestore.md) |
| `hashing` | `crc32`, `crc32c`, `md5`, `sha256` | [hashing.md](./hashing.md) |
| `latlng` | `value` | [latlng.md](./latlng.md) |
| `math` | `abs`, `ceil`, `floor`, `isInfinite`, `isNaN`, `pow`, `round`, `sqrt` | [math.md](./math.md) |
| `timestamp` | `date`, `value` | [timestamp.md](./timestamp.md) |

## Notes

- The interfaces are data types common to all products that use Security Rules. The namespaces hold what is specific to a product or context.
- Realtime Database rules use another language. See the `database` category of this skill.
- The official reference lists `LatLng`, `latlng`, `Timestamp` and `timestamp` twice, with and without a trailing `_` in the URL. The texts are the same, so each pair is one page here.
- Source: https://firebase.google.com/docs/reference/rules/index-all (member index, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/reference/rules/rules (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [cloud.firestore variables and functions](./firestore.md)
- [Rules REST API](./rest.md)
- [Rules language](../rules/rules-language.md)
