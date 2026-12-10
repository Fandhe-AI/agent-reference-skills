---
source: https://vite.dev/guide/features#webassembly
---

# WebAssembly

Vite supports importing pre-compiled `.wasm` files either directly as an ES module, or with `?init` for explicit control over instantiation.

## Signature / Usage

ESM integration: Vite reads the module's imports and exports from the binary, instantiates it, and re-exposes its exports as named ES module exports.

```js
import { add } from './add.wasm'

console.log(add(1, 2)) // 3
```

Manual initialization with `?init` (default export is an init function returning a Promise of `WebAssembly.Instance`):

```js
import init from './example.wasm?init'

init().then((instance) => {
  instance.exports.test()
})
```

The init function can take an importObject passed to `WebAssembly.instantiate` as its second argument:

```js
init({
  imports: {
    someFunc: () => {
      /* ... */
    },
  },
}).then(() => {
  /* ... */
})
```

Accessing the `Module` object (e.g. to instantiate multiple times) via an explicit URL import:

```js
import wasmUrl from 'foo.wasm?url'

const main = async () => {
  const responsePromise = fetch(wasmUrl)
  const { module, instance } =
    await WebAssembly.instantiateStreaming(responsePromise)
  /* ... */
}

main()
```

TypeScript declaration file `add.d.wasm.ts` (requires `allowArbitraryExtensions` in `tsconfig.json`):

```ts
export function add(a: number, b: number): number
```

Source phase imports (static and dynamic forms) give the compiled `WebAssembly.Module` without instantiating it:

```js
import source mod from './example.wasm'

// `mod` is a `WebAssembly.Module`; instantiate it whenever (and however) you like
const instance = await WebAssembly.instantiate(mod)
instance.exports.test()
```

```js
import source mod from './example.wasm'

const instance = await WebAssembly.instantiate(mod, {
  './imports.js': {
    someFunc: () => {
      /* ... */
    },
  },
})
```

```js
const mod = await import.source('./example.wasm')
```

## Notes

- If the WebAssembly module declares imports, Vite resolves them from JavaScript modules: each import's module name is an import specifier (resolved relative to the `.wasm` file) and requested members are wired into the instance automatically.
- Follows the WebAssembly/ES Module Integration proposal. Because instantiation is asynchronous, a directly imported `.wasm` file behaves as an async module and requires top-level `await` support.
- Without `allowArbitraryExtensions` TypeScript reports errors like `Module '"*.wasm"' has no exported member 'add'`; with it enabled TypeScript looks for `{filename}.d.wasm.ts`.
- In production builds, `.wasm` files smaller than `assetsInlineLimit` are inlined as base64 strings; otherwise they are treated as a static asset and fetched on demand.
- Modules are compiled with the JS String Builtins and Imported String Constants proposals enabled, matching the WebAssembly/ES Module Integration loader.
- Source phase imports (Vite 8.4+, TC39 source phase imports proposal) return the `WebAssembly.Module` and leave instantiation to you, so you can satisfy the module's own imports and instantiate it as many times as needed. The docs state that this will be the recommended alternative to `?init` once TypeScript 7.1 is released as stable.
- For SSR builds only Node.js compatible runtimes are supported: direct `.wasm` imports, source phase imports, and `.wasm?init` rely on `node:fs`.
- Source: https://vite.dev/guide/features#webassembly (docs at tag `v8.4.2`, fetched 2026-12-10)

## Related

- [Static Assets](./static-assets.md)
- [build.assetsInlineLimit](../config-build/build-assets-inline-limit.md)
