---
source: https://www.typescriptlang.org/tsconfig/#Backwards_Compatibility_6253
---

# Backwards Compatibility options

Nine legacy compiler options kept for backward compatibility. All of them were deprecated in TypeScript 5.0, stopped having any effect in 5.5, and have been removed.

## Signature / Usage

```json
{
  "compilerOptions": {
    "verbatimModuleSyntax": true
  }
}
```

Replace `importsNotUsedAsValues` / `preserveValueImports` with `verbatimModuleSyntax` rather than setting any option on this page.

## Options / Props

| Option | Default | Allowed | Description |
| --- | --- | --- | --- |
| `charset` | — | — | No longer supported. In early versions, manually set the text encoding for reading files. (Deprecated badge) |
| `importsNotUsedAsValues` | — | `remove`, `preserve`, `error` | Specify emit/checking behavior for imports that are only used for types. (Deprecated badge) |
| `keyofStringsOnly` | — | — | Make keyof only return strings instead of string, numbers or symbols. Legacy option. (Deprecated badge) |
| `noImplicitUseStrict` | — | — | Disable adding 'use strict' directives in emitted JavaScript files. (Deprecated badge) |
| `noStrictGenericChecks` | — | — | Disable strict checking of generic signatures in function types. (Deprecated badge) |
| `out` | — | — | Deprecated setting. Use `outFile` instead. (Deprecated badge) |
| `preserveValueImports` | — | — | Preserve unused imported values in the JavaScript output that would otherwise be removed. (Deprecated badge) |
| `suppressExcessPropertyErrors` | — | — | Disable reporting of excess property errors during the creation of object literals. (Deprecated badge) |
| `suppressImplicitAnyIndexErrors` | — | — | Suppress `noImplicitAny` errors when indexing objects that lack index signatures. (Deprecated badge) |

## Notes

- The Default column is copied from the rendered `/tsconfig/` page; "—" means the page shows no default for that option.
- Deprecated (5.0) / No effect (5.5) / Error (6.0): `charset`, `importsNotUsedAsValues`, `noImplicitUseStrict`, `noStrictGenericChecks`, `keyofStringsOnly`, `suppressExcessPropertyErrors`, `suppressImplicitAnyIndexErrors`, `out`, `preserveValueImports` (TypeScript 5.5 release notes, "Disabling Features Deprecated in TypeScript 5.0"; also deprecated then: `target: ES3`, `prepend` in project references, implicitly OS-specific `newLine`). In 5.5 they could still be specified but no longer had any effect; since 6.0 specifying them is an error. In 5.0 to 5.4 `"ignoreDeprecations": "5.0"` silenced the warnings.
- Removed: the option texts for `keyofStringsOnly`, `noImplicitUseStrict`, `noStrictGenericChecks`, `suppressExcessPropertyErrors` and `suppressImplicitAnyIndexErrors` say "This option has been removed from TypeScript and only applies to TypeScript 5.x and below." None of the nine options is declared in the 7.1.2 compiler (https://github.com/microsoft/TypeScript/blob/v7.1.2/tsc/internal/tsoptions/declarations_generated.go).
- Before the page dropped their defaults, it listed `utf8` for `charset` and `remove` for `importsNotUsedAsValues`.
- `charset`: today TypeScript assumes UTF-8 encoding and detects UTF-16 (BE and LE) or UTF-8 BOMs.
- `importsNotUsedAsValues` and `preserveValueImports`: deprecated in favor of `verbatimModuleSyntax`. `importsNotUsedAsValues` values: `remove` (drop imports only referencing types), `preserve` (keep all imports, may preserve side effects), `error` (preserve all imports but error when a value import is only used as a type). `preserveValueImports` kept imports TypeScript could not see being used (e.g. `eval`, or Svelte/Vue code).
- `keyofStringsOnly`: made `keyof` return `string` rather than `string | number` for types with a string index signature, to keep pre-TypeScript 2.9 behavior.
- `noImplicitUseStrict`: by default a `"use strict";` prologue is emitted for module files with non-ES6 targets; this setting disabled it ("You shouldn't need this").
- `noStrictGenericChecks`: removed the check that unifies type parameters when comparing two generic function types (e.g. `a = b` between `<T, U>(x: T, y: U) => [T, U]` and `<S>(x: S, y: S) => [S, S]`).
- `out`: computes the final file location in an unpredictable way; use `outFile` instead (which was itself deprecated in 6.0 and removed in 7.0; see the emit page).
- `suppressExcessPropertyErrors` was added to help migrate to the stricter object literal checks of TypeScript 1.6; use `// @ts-ignore` for one-off cases. `suppressImplicitAnyIndexErrors` is described as a drastic approach; `// @ts-ignore` is recommended instead.
- Source: https://www.typescriptlang.org/tsconfig/ (retrieved 2026-12-24; TypeScript 7.1, TypeScript-Website `0f42ac7`)

`verbatimModuleSyntax` replacement example from the official page:

```ts
import type { A } from "a";
import { b, type c, type d } from "bcd";
```

## Related

- [interop-constraints](./interop-constraints.md)
- [emit](./emit.md)
- [type-checking](./type-checking.md)
