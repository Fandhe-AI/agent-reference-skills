---
source: https://firebase.google.com/docs/reference/rules/rules.Number
---

# Number, Integer and Float

`Number` is a value of type `Integer` (signed 64-bit) or `Float` (64-bit IEEE).

## Signature / Usage

```
int("2") == 2
int(2.0) == 2
```

```
float("2.2") == 2.2
float(2) == 2.0
```

## Options / Props

| Item | Integer | Float |
| --- | --- | --- |
| Comparison | `==`, `!=`, `>`, `<`, `>=`, `<=` | Same |
| Arithmetic | `+`, `-`, `/`, `*`, `%` | Same |
| Negation | `-x` | `-x` |
| Conversion | `int()` from a string or float | `float()` from a string or integer |

## Notes

- An integer becomes a float when the other operand of a comparison or calculation is a float.
- In a rule, test the type with `value is int`, `value is float` or `value is number`.
- Source: https://firebase.google.com/docs/reference/rules/rules.Integer (operators and int(), retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/reference/rules/rules.Float (operators and float(), retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/reference/rules/rules.Number (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [math](./math.md)
- [Data validation](../rules/data-validation.md)
