---
source: https://firebase.google.com/docs/reference/rules/rules.math
---

# math

Mathematical functions with the `math.` prefix.

## Signature / Usage

```
math.abs(-1) == 1
math.abs(1) == 1
```

```
math.ceil(2.0) == 2
math.ceil(2.1) == 3
math.ceil(2.7) == 3
```

```
math.round(1.9) == 2
math.round(2.4) == 2
math.round(2.5) == 3
```

```
math.pow(2, 2) == 4
math.pow(1.5, 2) == 2.25
math.pow(4, 0.5) == 2
```

## Options / Props

| Function | Returns | Description |
| --- | --- | --- |
| `abs(num)` | number | Absolute value |
| `ceil(num)`, `floor(num)`, `round(num)` | Integer | Up, down, nearest |
| `isInfinite(num)` | Boolean | Positive or negative infinity |
| `isNaN(num)` | Boolean | Not a number |
| `pow(base, exponent)` | Float | Power |
| `sqrt(num)` | Float | Square root |

## Notes

- Corrected: the official text describes `isNaN()` with the text of `isInfinite()` ("±∞"). Its return value says that it tests for a value that is not a number.
- Omitted: the official examples write `∞` and `NaN` as arguments. The language reference has no such literals.
- Source: https://firebase.google.com/docs/reference/rules/rules.math (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Number, Integer and Float](./number.md)
