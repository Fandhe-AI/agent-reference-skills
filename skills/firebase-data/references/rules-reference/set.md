---
source: https://firebase.google.com/docs/reference/rules/rules.Set
---

# Set

Unordered collection without duplicates. There is no literal; create a set with `List.toSet()`.

## Signature / Usage

```
// Create a set and check its size
['a','b'].toSet().size() == 2
```

```
['a','b'].toSet().difference(['a','c'].toSet()) == ['b'].toSet()
```

```
['a','b'].toSet().intersection(['a','c'].toSet()) == ['a'].toSet()
```

```
['a','b'].toSet().union(['a','c'].toSet()) == ['a', 'b', 'c'].toSet()
```

```
['a','b'].toSet().hasAll(['a','c']) == false
['d','e','f'].toSet().hasAll(['d','e']) == true
```

```
['a','b'].toSet().hasOnly(['a','c']) == false
['a','b'].toSet().hasOnly(['a','b']) == true
```

## Options / Props

| Member | Returns | Description |
| --- | --- | --- |
| `x == y` | Boolean | Compares two sets |
| `v in x` | Boolean | The value exists in the set |
| `difference(set)` | Set | Items of the calling set that are not in the argument |
| `intersection(set)` | Set | Items in both |
| `union(set)` | Set | Items of both |
| `hasAll(set or list)` | Boolean | Contains all items of the argument |
| `hasAny(set or list)` | Boolean | Contains at least one item of the argument |
| `hasOnly(set or list)` | Boolean | Contains only items of the argument |
| `size()` | Integer | Number of items |

## Notes

- `intersection()` returns an empty set (`size() == 0`) when the sets have no common items. `difference()` returns an empty set when all items of the calling set are in the argument, for example when the sets are identical. Without common items, it returns all items of the calling set.
- Corrected: the return text of `difference()` on the official page swaps the two sets. Its example shows that the result has the items of the calling set.
- Source: https://firebase.google.com/docs/reference/rules/rules.Set (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [List](./list.md)
- [MapDiff](./map-diff.md)
