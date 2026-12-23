---
source: https://firebase.google.com/docs/reference/rules/rules.List
---

# List

Ordered list. The items can have different types.

## Signature / Usage

```
['a', 'b'].hasOnly(['a', 'c']) == false
['a', 'b'].hasOnly(['a', 'b', 'c']) == true
['a', 'b'].hasOnly(['b', 'a']) == true
['a', 'a', 'b'].hasOnly(['a', 'b', 'b']) == true
['a', 'a', 'b'].hasOnly(['a', 'b', 'b', 'c']) == true
```

```
'a' in ['a','b'] == true
```

## Options / Props

| Member | Returns | Description |
| --- | --- | --- |
| `x == y` | Boolean | Compares two lists |
| `x[i]`, `x[i:j]` | value, List | Item, or range from `i` to `j` |
| `v in x` | Boolean | The value exists in the list |
| `concat(list)` | List | Adds the items of the other list at the end |
| `hasAll(list)` | Boolean | Contains all items of the other list |
| `hasAny(list)` | Boolean | Contains at least one item of the other list |
| `hasOnly(list)` | Boolean | All items are in the other list |
| `join(separator)` | String | Joins the items |
| `removeAll(list)` | List | Without the items of the other list |
| `size()` | Integer | Number of items |
| `toSet()` | Set | Unique items |

## Notes

- `hasOnly()` does not require all items of the argument. To demand an exact set of fields, combine `hasAll()` and `hasOnly()`.
- `toSet()` keeps the first of several equal items.
- Source: https://firebase.google.com/docs/reference/rules/rules.List (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Set](./set.md)
- [Map](./map.md)
- [Data validation](../rules/data-validation.md)
