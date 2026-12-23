# Type Testing

Vitest supports type-level testing via `expectTypeOf` and `assertType`. Files matching `*.test-d.ts` are automatically recognized as type tests.

## Signature / Usage

```bash
vitest --typecheck
```

```json
// package.json
{
  "scripts": {
    "test:types": "vitest --typecheck"
  }
}
```

Use `typecheck.include` in the config to customize the match pattern.

```ts
import { expectTypeOf } from 'vitest'

expectTypeOf(42).toBeNumber()
expectTypeOf('hello').toBeString()
expectTypeOf(true).toBeBoolean()
expectTypeOf(undefined).toBeUndefined()
expectTypeOf(null).toBeNull()
expectTypeOf({}).toBeObject()
expectTypeOf([]).toBeArray()
expectTypeOf(() => {}).toBeFunction()
```

```ts
import { assertType } from 'vitest'

const answer = 42
assertType<number>(answer)

// @ts-expect-error answer is not a string
assertType<string>(answer)
```

## Notes

- Type equality / extension checks:

```ts
expectTypeOf<string>().toEqualTypeOf<string>()
expectTypeOf<string>().toExtend<string | number>()

// function parameters / return values
expectTypeOf(fn).parameter(0).toBeString()
expectTypeOf(fn).returns.toBeNumber()
```

- Negation:

```ts
expectTypeOf<string>().not.toBeNumber()
```

- How it works: Vitest internally invokes `tsc` or `vue-tsc` and parses the results. Files are statically analyzed only, never executed.
- Test names are not evaluated: a dynamic name, `test.each`, or `test.for` is displayed as is. A call is collected as a test only if its first argument is a string, a template string, a number, a variable, a property like `MyClass.name`, or a condition (`a ? b : c`, `a ?? b`, `a || b`) of those, so `test(getName(), () => {})` is not collected. A name that is not a literal is displayed as its source code, so a test name pattern cannot match it.
- Enabling type checking prints a warning that the feature is experimental. Set the `VITEST_DISABLE_EXPERIMENTAL_LOG` environment variable to hide it (5.1.1):

```bash
VITEST_DISABLE_EXPERIMENTAL_LOG=true vitest --typecheck
```

- Best practices:
  - Using type arguments gives clearer error messages than relying on inference: `expectTypeOf(value).toEqualTypeOf<Expected>()`
  - Combine with `@ts-expect-error` to also catch typos in a runtime test
  - `--allowOnly` and `-t` flags also work with type tests
- Source: https://vitest.dev/guide/testing-types and https://vitest.dev/config/typecheck (Vitest v5.1.2)

## Related

- [Config](./config.md)
- [CLI](./cli.md)
