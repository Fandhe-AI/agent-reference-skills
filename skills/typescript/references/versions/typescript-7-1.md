---
source: https://devblogs.microsoft.com/typescript/announcing-typescript-7-1/
---

# TypeScript 7.1

TypeScript 7.1 adds import attributes in ambient module declarations, source phase imports, `es2026`, content mappers, a new programmatic API, `--disableDynamicImportExtensionRewriting` and experimental WebAssembly (wasip1) support, along with memory and build-speed optimizations.

## Signature / Usage

```sh
npm install -D typescript
```

Ambient module declarations can require import attributes:

```ts
declare module "*" with { type: "css" } {
    const content: CSSStyleSheet;
    export default content;
}

declare module "*" with { type: "text" } {
    const content: string;
    export default content;
}

declare module "*" with { type: "bytes" } {
    const content: Uint8Array;
    export default content;
}
```

Source phase imports (static and dynamic):

```ts
import source SomeModule from "some-module";
```

```ts
import source SuperFastThing from "./super-fast-thing.wasm";
import { WASI } from "node:wasi";

const wasi = new WASI({ /*...*/ });
const fastThingInstance = await WebAssembly.instantiate(SuperFastThing, {
    wasi_snapshot_preview1: wasi.wasiImport
});

wasi.start(fastThingInstance);
```

```ts
const SuperFastThing = await import.source("./super-fast-thing.wasm");
const fastThingInstance = await WebAssembly.instantiate(SuperFastThing, {
    // ...
});
```

Content mappers (registered in `tsconfig.json`) only run from the command line with `--runExternalCode`:

```sh
tsc --runExternalCode
```

## Options / Props

| Item | Description |
|------|-------------|
| `declare module "*" with { type: "..." }` | Import attributes in ambient module declarations; an import without the required attributes is an error, and the type follows the attributes. |
| `import source` / `import.source()` | Source phase imports. Imported modules have the type `AbstractModuleSource`, a new global type in `lib.esnext.d.ts`. Require `--module` `esnext`, `nodenext` or `preserve`, and the `esnext` option in `--lib` or `--target`. |
| `--target es2026` / `--lib es2026` | Stable target and lib option. |
| `--disableDynamicImportExtensionRewriting` | Opts out of the runtime helper that `--rewriteRelativeImportExtensions` emits for non-literal dynamic `import()` / `require()` calls; static rewriting stays enabled. |
| `--runExternalCode` | Required for `tsc` to execute content mappers. |
| `contentMappers` | New `tsconfig.json` field. |
| `@typescript/typescript-wasip1-wasm` | Experimental package containing `lib/tsc.wasm`, usable as a library (for example `instantiateWasm`) or as a WASI command (`wasmtime`, `wasmer`, `wazero`). |

Stabilized in `--lib es2026`:

| API | Members |
|-----|---------|
| `Math` | `sumPrecise()` |
| `Iterator` | `concat()` |
| `JSON` | `rawJSON()`, a `parse()` overload for parsing with original text |
| `Error` | `isError()` |
| `Map.prototype` / `WeakMap.prototype` | `getOrInsert()`, `getOrInsertComputed()` |
| `Uint8Array` | `prototype.toBase64()`, `prototype.setFromBase64()`, `prototype.toHex()`, `prototype.setFromHex()`, `fromHex()`, `fromBase64()` |
| `Array` | `fromAsync()` |

Proposed library methods now in `--lib esnext`: `Promise.allKeyed`, `Promise.allSettledKeyed`, `Iterator.zip`, `Iterator.zipKeyed`, `Iterator.prototype.chunks`, `Iterator.prototype.join`, `Iterator.prototype.includes`.

## Notes

- Source: https://devblogs.microsoft.com/typescript/announcing-typescript-7-1/ (retrieved 2026-12-23).
- Imports matching these ambient declarations are not validated against files on disk. The declarations are not part of the built-in libraries; the announcement recommends that libraries not ship them and that end users declare them in their own projects.
- Source imports of JavaScript files have little use so far, and many environments and tools do not support them yet.
- With `--rewriteRelativeImportExtensions`, a dynamic path import combined with content mappers that specify `outputExtensions` and an `include` filter triggers a new error. With `--disableDynamicImportExtensionRewriting`, you are responsible for writing the correct path.
- Performance: the announcement reports memory reductions of 26.6% to 49.2% on the projects it measured, plus build-speed optimizations.

### lib.d.ts

Types generated for the DOM may have an impact on type-checking your codebase.

### Stronger checks when using distributive type parameters

In each branch of a distributive conditional type, the type parameter is now treated as a new subtype of the original that has no relation with other types constrained to the original. Code that relied on the old behavior needs to drop an unnecessary constraint or add further conditional checks.

```ts
type Show<A extends number, B extends A> = `${B} extends ${A}`;

type Issue<A extends number, B extends A> =
    A extends B ?
        never :
        Show<A, B>;
//              ~
// error!
// Type 'B' does not satisfy the constraint 'A'.
//   'B' is only assignable to the non-distributed 'A', but 'A' has been distributed here.
```

### Error reporting under `--skipLibCheck`

Conflicting declarations now consistently error in all contributing sites, so some projects with errors previously fully silenced by `--skipLibCheck` now see declaration conflict errors in non-`.d.ts` files. Source: https://github.com/microsoft/TypeScript/blob/v7.1.2/tsc/CHANGES.md (retrieved 2026-12-23).

## Related

- [TypeScript 7.1 API](./typescript-7-1-api.md)
- [TypeScript 7.0 (native Go port)](./typescript-7-0.md)
- [Content mappers](../content-mappers/introduction.md)
- [tsc CLI Options](../project-config/compiler-options-cli.md)
