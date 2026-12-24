---
source: https://www.typescriptlang.org/docs/handbook/2/modules.html
---

# Modules (handbook chapter)

How JavaScript handles communicating across file boundaries: what counts as a module, ES Module and CommonJS syntax, module resolution, and module output options. Detailed option semantics live in the modules category.

## Signature / Usage

```ts
// ES module exports / imports
export default function helloWorld() {
  console.log("Hello, world!");
}
export const pi = 3.14;

import helloWorld from "./hello.js";
import { pi as π } from "./maths.js";
import * as math from "./maths.js";
import "./maths.js";

// Type-only imports
import type { Cat, Dog } from "./animal.js";
import { createCatName, type Cat as CatAlias } from "./animal.js";

// Force a file to be a module
export {};

// ES module syntax with CommonJS behavior
import fs = require("fs");
```

```ts
// CommonJS
module.exports = { pi: 3.14, absolute };
const { squareTwo } = require("./maths");
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `module` | compiler option | Module code generation / loader format |
| `moduleResolution` | compiler option | Strategy for resolving import strings to files |
| `target` | compiler option | Which JS features are downleveled |
| `esModuleInterop` | compiler option | Reduces friction between CommonJS default imports and ES namespace imports (always enabled as of 7.0) |
| `outFile` | compiler option | TypeScript 6.0 and below: joins script-file outputs into one file |

## Notes

- Any file with a top-level `import` or `export` (or top-level `await`) is a module; otherwise it is a script whose declarations are global. Load script files with multiple `<script>` tags in the correct order, or bundle them with a build tool.
- Three concerns: syntax, module resolution (module names/paths to files), and module output target.
- `import type` can only import types; inline `type` modifiers (TypeScript 4.5) mark individual imports. Together they let Babel, swc or esbuild know what imports can be removed.
- Side-effect import `import "./maths.js"` evaluates the file without binding names.
- Output: `target` selects which JS features are downleveled; `module` selects the module loader format (the page shows ES2020, CommonJS, UMD emit of the same file; ES2020 output equals the input).
- The source names two primary resolution strategies: `nodenext` (Node.js ESM and CJS; the source says it is implied when `module` is a Node mode, but per the TSConfig Reference `module` `node16` / `node18` imply `node16`) and `bundler` (the default; supports package.json `exports` / `imports` without requiring extensions on relative imports).
- Resolution flags named by the source: `moduleResolution`, `paths`, `rootDirs`, `customConditions`.
- Namespaces pre-date ES Modules; not deprecated per the source, but ES Modules are recommended.

- Deprecated (6.0) / Removed (7.0): `module: amd | umd | systemjs | none` (the page's UMD emit example is no longer supported), `moduleResolution: node` / `node10` and `classic`, `baseUrl`, `esModuleInterop: false` and `allowSyntheticDefaultImports: false`, `outFile` (removed in 6.0 per the announcement; deprecated in 6.0 and removed in 7.0 per the TSConfig Reference), and the legacy `module Foo {}` namespace keyword. Recommended replacements: `nodenext` or `bundler` resolution. Source: TypeScript 6.0 announcement (https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/) and 7.0 announcement (https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/).
- Default changed (6.0): `module` defaults to `esnext`. Source: https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/. In the 7.1.2 source an unset `module` follows `target` (`es2022` with the default `target`; see [modules.md](../tsconfig/modules.md)).
- Source: https://www.typescriptlang.org/docs/handbook/2/modules.html (retrieved 2026-12-24, TypeScript-Website `0f42ac7`)
- Deprecated (6.0): the import assertions keyword `assert` (`import x from "./a.json" assert { type: "json" }`); use `with { type: "json" }` import attributes. The 6.0 release notes (https://www.typescriptlang.org/docs/handbook/release-notes/typescript-6-0.html) heading spells it `asserts`; TypeScript 5.3 release notes (https://www.typescriptlang.org/docs/handbook/release-notes/typescript-5-3.html) give the keyword as `assert`. Not to be confused with `asserts` in assertion functions.

## Related

- [Basics](./basics.md)
- [Type Declarations](./type-declarations.md)
