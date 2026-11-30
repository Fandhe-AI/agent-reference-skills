---
source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/message-template-intro
---

# Message Template Functions: UUID, Random, Regex Text and Null-Coalescing

Message template functions that generate values (`createUuid()`, `randomLong()`, `xeger()`) or pick the first non-null variable (`firstnonnull()`). This page applies to **Apigee** and **Apigee hybrid** (Apigee Edge is documented separately).

## Signature / Usage

### createUuid()

Generates and returns a UUID. It takes no arguments.

```text
createUuid()
```

```text
{createUuid()}
```

Sample result:

```text
ec3ca9be-d1e1-4ef4-aee4-4a58f3130db8
```

### randomLong()

Returns a random long integer.

```text
randomLong(args)
```

```text
{randomLong()}
```

Results in something like this:

```text
5211338197474042880
```

### xeger()

Generates a text string that matches a regular expression. This example generates a seven digit string with no zeros:

```text
xeger(regex)
```

Adapted (not in the official docs): the spaces inside the parentheses were removed.

```text
xeger('[1-9]{7}')
```

Example result:

```text
9857253
```

### firstnonnull()

Returns the value of the left-most, non-null argument.

```text
firstnonnull(var1,varnn\>)
```

## Options / Props

### Function arguments

| Function | Argument | Description |
|----------|----------|-------------|
| `createUuid()` | None | - |
| `randomLong(args)` | none | Returns a random long integer, as computed by the Java SecureRandom class. |
| `randomLong(args)` | first | Treated as the minimum value of the computation. |
| `randomLong(args)` | second | Treated as the maximum value of the computation. |
| `xeger(regex)` | `regex` | A regular expression. |
| `firstnonnull(var1,varn)` | `var1` | A context variable. |
| `firstnonnull(var1,varn)` | `varn` | One or more context variables. Set the right-most argument to a string to provide a fallback value, used if none of the left-hand arguments are set. |

### firstnonnull() examples

| Template | Var1 | Var2 | Var3 | Result |
|----------|------|------|------|--------|
| `{firstnonnull(var1,var2)}` | Not set | `foo` | N/A | `foo` |
| `{firstnonnull(var1,var2)}` | `foo` | `bar` | N/A | `foo` |
| `{firstnonnull(var1,var2)}` | `foo` | Not set | N/A | `foo` |
| `{firstnonnull(var1,var2,var3)}` | `foo` | `bar` | `baz` | `foo` |
| `{firstnonnull(var1,var2,var3)}` | Not set | `bar` | `baz` | `bar` |
| `{firstnonnull(var1,var2,var3)}` | Not set | Not set | `baz` | `baz` |
| `{firstnonnull(var1,var2,var3)}` | Not set | Not set | Not set | `null` |
| `{firstnonnull(var1)}` | Not set | N/A | N/A | `null` |
| `{firstnonnull(var1)}` | `foo` | N/A | N/A | `foo` |
| `{firstnonnull(var1,var2)}` | `""` | `bar` | N/A | `""` |
| `{firstnonnull(var1,var2,'fallback value')}` | `null` | `null` | `fallback value` | `fallback value` |

## Notes

- Source: https://docs.cloud.google.com/apigee/docs/api-platform/reference/message-template-intro (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Spaces are not allowed anywhere within function expressions; the source's own `xeger( '[1-9]{7}' )` example contains spaces, which contradicts that rule. It is copied verbatim and not verified against a running Apigee environment.
- The source writes the `firstnonnull` syntax as `firstnonnull(var1,varnn\>)` (an HTML-escaping artifact); the argument table above uses `varn` as the source's argument text does.
- `randomLong()` is described as using the Java SecureRandom class; the source does not give the range for the one- and two-argument forms beyond "minimum" and "maximum".
- Corrected from the official docs: the example was `xeger( '[1-9]{7}' )`; spaces are not allowed anywhere in function expressions (message-template-overview.md), so it is `xeger('[1-9]{7}')`.

## Related

- [message-template-overview.md](./message-template-overview.md)
- [message-template-functions-hash-string.md](./message-template-functions-hash-string.md)
- [message-template-functions-xpath-jsonpath.md](./message-template-functions-xpath-jsonpath.md)
