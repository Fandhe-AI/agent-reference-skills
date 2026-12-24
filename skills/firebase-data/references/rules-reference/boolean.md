---
source: https://firebase.google.com/docs/reference/rules/rules.Boolean
---

# Boolean

Primitive type with the values `true` and `false`.

## Signature / Usage

```
// Short-circuits at 'true' so someFunction() will never run
true || someFunction()

// Short-circuits at 'false' so someFunction() will never run
false && someFunction()

// someFunction() will always run
false || someFunction()
```

```
bool("true") == true
```

## Options / Props

| Operation | Expression |
| --- | --- |
| Equal, not equal | `x == y`, `x != y` |
| AND | `x && y` |
| OR | `x \|\| y` |
| NOT | `!x` |
| From a string | `bool("true")` |

## Notes

- Evaluation stops as soon as the result is known. Put a cheap check such as `request.auth != null` before a `get()` call.
- Source: https://firebase.google.com/docs/reference/rules/rules.Boolean (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [cloud.firestore variables and functions](./firestore.md)
- [Rules behavior](../rules/rules-behavior.md)
