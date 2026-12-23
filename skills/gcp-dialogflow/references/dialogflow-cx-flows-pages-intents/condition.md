---
source: https://docs.cloud.google.com/dialogflow/cx/docs/reference/condition
---

# Dialogflow CX condition syntax

Syntax for conditions in routes. When a condition evaluates to true, the associated route is called when the route is evaluated. Conditions can use parameter values, sentiment values, comparison operators, boolean operators and system functions. The simplest condition is the boolean constant `true`, which forces a route to be called.

## Signature / Usage

### Operators

- Comparison operators: HAS (`:`), EQUALS (`=`), NOT_EQUALS (`!=`), LESS_THAN (`<`), LESS_THAN_EQUALS (`<=`), GREATER_THAN (`>`), GREATER_THAN_EQUALS (`>=`).
- Boolean operators: `AND` (expressions are evaluated iteratively; short-circuited if any expression evaluates to false), `OR` (short-circuited if any expression evaluates to true), `NOT` (negates the expression).

### Comparison rules

The left hand side must be a parameter reference:

```text
$a = 5
```

HAS (`:`) performs a substring search. If `$a` is "hello world", this is true:

```text
$a : "hello"
```

Strings with spaces on the right hand side need double quotes. If `$a` is "hello world", this is true:

```text
$a = "hello world"
```

`<`, `<=`, `>`, `>=` compare strings lexicographically. If `$a` is "abc", this is true:

```text
$a > "aaa"
```

### Boolean operators

```text
$a > 0 AND $a < 100
```

```text
$a = 0 OR $a > 5
```

```text
NOT $a <= 0
```

### Boolean constants

The boolean constants are `true` and `false`; use the condition `true` to force a route to be called upon evaluation.

```text
true
false
```

### System functions

A 10% probability of being true:

```text
$sys.func.RAND() < 0.1
```

For a list session parameter `list` with value \[1, 2, 3\], both are true:

```text
$sys.func.CONTAIN($session.params.list, 1) = true
$sys.func.COUNT($session.params.list) = 3
```

### Compound expressions

```text
(NOT ($a > 1 AND $b < 100)) OR $c = 50
```

Without parentheses you cannot mix `OR` and `AND`:

```text
$a=1 AND $b=2 AND $c=3  // VALID
$a=1 OR $b=2 OR $c=3    // VALID
$a=1 OR $b=2 AND $c=3   // INVALID
($a=1 OR $b=2) AND $c=3 // VALID
```

### Parameter references

Current page's form is filled:

```text
$page.params.status = "FINAL"
```

A form parameter was filled on the previous conversational turn:

```text
$page.params.parameter-id.status = "UPDATED"
```

A numerical session parameter is between 1 and 10:

```text
$session.params.parameter-id >= 1 AND $session.params.parameter-id <= 10
```

The second value of a list session parameter equals "hello":

```text
$session.params.parameter-id[1] = "hello"
```

### Request-scoped sentiment references

```text
$request.sentiment.score < 0
$request.sentiment.score > 0
$request.sentiment.magnitude > 3.6
$request.sentiment.succeeded = true
$request.sentiment.succeeded = false
```

## Notes

- The right hand side is type casted to the type of the left hand side before comparing. HAS (`:`) for anything other than strings is treated as EQUALS (`=`).
- Compare string parameters to `""` to check for an empty string; compare any parameter to `null` to check that it has not been set.
- Boolean operators must be uppercase and must not be part of a quoted string.
- Examples such as `$a, $b, $c` are short references to aid description; see the parameter and sentiment reference syntax for full forms.
- Request-scoped sentiment parameters let the agent tailor responses based on sentiment analysis results.
- Source inconsistency: the handler page writes the random function as `$sys.func.rand()`; this page writes `$sys.func.RAND()`.
- System functions are listed at https://docs.cloud.google.com/dialogflow/cx/docs/reference/system-functions and parameter references in the parameters guide (not part of this category).
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/reference/condition (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

### System function limits

- `$sys.func.SPLIT` and `$sys.func.SUBSTITUTE` use RE2 regular expression syntax (https://github.com/google/re2/wiki/Syntax) instead of Java regular expressions: lookarounds, backreferences and the `\Z` anchor aren't supported (use `\z`), and patterns that compile to more than 10,000 instructions fail with an error (release notes, December 2, 2026).
- `$sys.func.SUBSTITUTE`, `$sys.func.JOIN` and `$sys.func.CONCATENATE` fail when the output would exceed 1,000,000 characters. `SUBSTITUTE` also fails if the replacement string's `$` character count multiplied by a match length exceeds 1,000,000 characters, even if the expanded output would fit (release notes, December 14, 2026).
- Source: https://docs.cloud.google.com/dialogflow/docs/release-notes (release notes, December 2 and 14, 2026; retrieved 2026-12-24)

## Related

- [handler.md](./handler.md)
- [page.md](./page.md)
