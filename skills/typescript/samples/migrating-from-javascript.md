---
source: https://www.typescriptlang.org/docs/handbook/migrating-from-javascript.html
---

# Migrating from JavaScript

Start a JS to TS migration with a bare-bones `tsconfig.json`, then convert CommonJS modules and tighten checks.

Adapted (not in the official docs): `rootDir` and `module` added so the config builds with TypeScript 6.0 and later and the `import =` / `export =` code below is allowed.

```json
{
  "compilerOptions": {
    "rootDir": "./src",
    "outDir": "./built",
    "allowJs": true,
    "target": "es2022",
    "module": "commonjs"
  },
  "include": ["./src/**/*"]
}
```

Adapted (not in the official docs): several short examples from the guide are combined into one block, with comments added and function bodies shortened; `foo` is renamed to `foo2` in the export example.

```ts
// Node/CommonJS: var foo = require("foo");
import foo = require("foo");

foo.doStuff();

// module.exports = foo;
function foo2() {
  // ...
}
export = foo2;

// Overloads for a function that inspects `arguments`
function myCoolFunction(f: (x: number) => void, nums: number[]): void;
function myCoolFunction(f: (x: number) => void, ...nums: number[]): void;
function myCoolFunction() {
  // ...
}

declare var maybeList: string[] | null;
maybeList!.length; // postfix `!` asserts non-null
```

## Notes

- Layout assumed by the source: `src/` holds the `.js` inputs, `built/` receives output, `tsconfig.json` at the project root; running `tsc` then produces `built/`.
- Rename `.js` to `.ts` (or `.tsx` for JSX) one file at a time; use `noEmitOnError` to stop emit on errors and `noImplicitAny`, `strictNullChecks`, `noImplicitThis` to tighten.
- For missing declarations install `@types/<package>` (the source shows `npm install --save-dev @types/lodash`), and make sure `moduleResolution` matches your environment (such as `bundler` or `nodenext`).
- The source says to choose a module system with `module` (such as `nodenext`, `esnext`, `preserve`, or `commonjs`). From 6.0 the default `module` is `esnext`, where `import foo = require("foo")` and `export = foo2` are not allowed; set `"module": "commonjs"` (or `nodenext`) explicitly to use them.
- The TypeScript example combines several short examples from the source into one block.
- The sample config does not set `moduleResolution`. The older `node` / `node10` value is deprecated in 6.0 and not supported in 7.0. With `"module": "commonjs"`, the 6.0 announcement describes `"moduleResolution": "bundler"` as often the most suitable upgrade path; for code that runs directly in Node.js, use `nodenext` for both settings. Source: https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/ (retrieved 2026-12-24).
- `"target": "es2022"` is the source's current value (earlier revisions used `es5`, which 7.0 no longer supports).
- The source's `tsconfig.json` has no `module` or `rootDir` setting. Without `rootDir`, TypeScript 7.1.2 reports TS5011 for this layout.
- Source: https://www.typescriptlang.org/docs/handbook/migrating-from-javascript.html (retrieved 2026-12-23, TypeScript-Website `0f42ac7`).
- The Gulp section of the source is intentionally not reproduced.
