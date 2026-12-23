---
source: https://www.typescriptlang.org/docs/handbook/2/type-declarations.html
---

# Type Declarations

How TypeScript provides types for un-typed JavaScript: `.d.ts` declaration files, built-in `lib.*.d.ts`, bundled types, DefinitelyTyped `@types`, and your own declarations.

## Signature / Usage

```sh
npm install --save-dev @types/react
```

```ts
// Quick-declare an untyped module as `any` in a .d.ts file
declare module "some-untyped-module";
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `target` | compiler option | Varies the default built-in `lib` declaration files |
| `lib` | compiler option | Fine-grained control of which built-in declaration files are available |

## Notes

- `.ts` files are implementation files (types and executable code, produce `.js`); `.d.ts` files contain only type information and produce no output.
- Built-in declarations are named `lib.[something].d.ts` and cover standardized JS APIs plus the DOM (`window`, `document`).
- `target` varies which `lib` files are included by default (e.g. with `target` `ES2020`, `Array.prototype.at` is an error because it is only available in `ES2022` or later); `lib` gives finer-grained control.
- External types come from: types bundled in an npm package, DefinitelyTyped published as `@types/<package>`, or your own declarations.

- TypeScript automatically resolves imported `@types` packages from `node_modules/@types`. For packages that provide global (ambient) types such as `@types/node` or `@types/jest`, add them to the `types` array in `tsconfig.json`. Changed (6.0): `types` now defaults to `[]`, so `@types` packages are no longer all included automatically; list the ones you need (e.g. `"types": ["node", "jest"]`) or use `"types": ["*"]` to restore the old behavior. Source: TypeScript 6.0 announcement, "types now defaults to []".
- Source: https://www.typescriptlang.org/docs/handbook/2/type-declarations.html (retrieved 2026-12-24, TypeScript-Website `0f42ac7`)

## Related

- [Modules (handbook chapter)](./modules.md)
- [Basics](./basics.md)
