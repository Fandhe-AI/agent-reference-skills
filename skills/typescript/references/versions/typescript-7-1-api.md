---
source: https://devblogs.microsoft.com/typescript/announcing-typescript-7-1/
---

# TypeScript 7.1 API

TypeScript 7.1 ships a new programmatic API, organized into several entry points instead of one monolithic module.

## Signature / Usage

A batch compilation with explicit file names and command-line options (it does not load a `tsconfig.json` and does not support `--project`):

```ts
// Compile explicit filenames using command-line compiler options.

import { API, formatDiagnosticsWithColorAndContext, type Diagnostic } from "typescript/sync";

using api = new API();
const reportErrors = (diagnostics: readonly Diagnostic[]) => {
    console.log(formatDiagnosticsWithColorAndContext(diagnostics, api));
};

// Parse command-line filenames and compiler options, report any errors.
const commandLineArgs = process.argv.slice(2);
const parsedCommandLine = api.parseCommandLine(commandLineArgs);
if (parsedCommandLine.errors.length > 0) {
    reportErrors(parsedCommandLine.errors);
    process.exit(1);
}

// Create the program by resolving and parsing all files in the entry point.
using program = api.createProgram(parsedCommandLine.fileNames, parsedCommandLine.options);

// Collect and report any diagnostics from the program before emitting.
// You can customize whether any of these block reporting errors in subsequent passes if desired.
const diagnostics = [
    ...program.getGlobalDiagnostics(),
    ...program.getProgramDiagnostics(),
    ...program.getSyntacticDiagnostics(),
    ...program.getSemanticDiagnostics(),
];
if (diagnostics.length > 0) {
    reportErrors(diagnostics);
}

// Emit files - this respects the `noEmitOnError` option,
// so nothing will be emitted if an earlier step reported errors.
const emitResult = program.emit();
if (emitResult.diagnostics.length > 0) {
    reportErrors(emitResult.diagnostics);
}
```

`API`, `Program` and snapshot instances are disposable. Release them with `using` declarations or explicitly (for example `api.close()`, `program.dispose()` or `api[Symbol.dispose]()`); otherwise memory leaks on the Go side. A disposed object cannot be used again.

A snapshot is a version of all the projects and programs at a point in time. Create one with `api.createSnapshot` and derive new ones with `snapshot.update()`:

```ts
import { ScriptTarget } from "typescript/ast";
import { createFileSystemLayer, createFileSystemWithLib } from "typescript/fs";
import { API } from "typescript/sync";
import { resolve } from "node:path";

const fileName = resolve("snapshot-example.ts");

using api = new API();
using before = api.createSnapshot({
    fileSystem: createFileSystemWithLib([
        [fileName, 'export const answer: number = "forty-two";'],
    ]),
    createPrograms: [
        {
            rootFiles: [fileName],
            compilerOptions: {
                strict: true,
                noEmit: true,
                target: ScriptTarget.ES2022,
            },
        },
    ],
});

using beforeProgram = before.operation.createdPrograms[0];
console.log("before:", beforeProgram.getSemanticDiagnostics().length);

using after = before.update({
    fileSystem: createFileSystemLayer([
        [fileName, "export const answer: number = 42;"],
    ]),
    ensurePrograms: [beforeProgram.id],
});

using afterProgram = after.getProgram(beforeProgram.id);
if (!afterProgram) {
    throw new Error("The updated program was not found.");
}

console.log("after:", afterProgram.getSemanticDiagnostics().length);
console.log("before again:", beforeProgram.getSemanticDiagnostics().length);

// Outputs:
//  before: 1
//  after: 0
//  before again: 1
```

Virtual files and emit without writing to any file system (excerpt):

```ts
// ...

using snapshot = api.createSnapshot({
    fileSystem: createFileSystemWithLib([
        [
            mainFile,
            [
                'import { greeting } from "./generated.js";',
                "export const message: string = greeting;",
            ].join("\n"),
        ],
        [generatedFile, 'export const greeting = "Hello from memory!";'],
    ]),
    createPrograms: [
        {
            rootFiles: [mainFile],
            compilerOptions: {
                strict: true,
                module: ModuleKind.ESNext,
                moduleResolution: ModuleResolutionKind.Bundler,
                target: ScriptTarget.ES2022,
            },
        },
    ],
});

using program = snapshot.operation.createdPrograms[0];

// ...
// Get emit without writing files to any file system.
const emitResult = program.emitToString();
```

## Options / Props

| Entry point | Purpose |
|------|-------------|
| `typescript/sync` | A synchronous compiler client with compiler options, type-checker and program APIs |
| `typescript/async` | A Promise-based equivalent of the sync client |
| `typescript/fs` | Request-scoped full and layered filesystems |
| `typescript/ast` | Syntax tree node (AST) types and enums such as `SyntaxKind` and `ScriptTarget` |
| `typescript/ast/is` | Node type guards |
| `typescript/ast/factory` | `create*` and immutable `update*` functions |
| `typescript/wasm` | Experimental WebAssembly (wasip1) entry point, for when `@typescript/typescript-wasip1-wasm` is installed |

| File system function | Behavior |
|------|-------------|
| `createFileSystem(files)` | Defines a complete file system. Unlisted files are absent, unless explicitly mounted. |
| `createFileSystemWithLib(files)` | Defines a complete file system and mounts a read-only directory with the compiler's default libraries. |
| `createFileSystemLayer(files)` | Overrides selected files while falling back to the base snapshot's file system, or the host file system. |
| `createFileSystemFromSnapshot(oldSnapshot, extraFSLayer?)` | Reapplies the synthetic file system overrides from an earlier snapshot onto a newer snapshot, optionally layering additional changes on top. |

## Notes

- Source: https://devblogs.microsoft.com/typescript/announcing-typescript-7-1/ (retrieved 2026-12-23). The announcement says more thorough API documentation is still out for review.
- This is a different API from the TypeScript 6.0 one. In the published `typescript@7.1.2` package, `exports["."]` points to `./lib/version.cjs`, so `import ts from "typescript"` only provides version information. Tools written against the 6.0 API still need TypeScript 6.0 (see the side-by-side sample).
- The examples use `using` declarations. To compile them, the TypeScript 5.2 release notes say to set `lib` to include `esnext` or `esnext.disposable`, and `target` to `es2022` or below so that `using` is down-leveled for runtimes without native support (see [TypeScript 5.2](./typescript-5-2.md)). The 7.1 announcement does not state the settings for its examples; without `using`, call `api.close()` and `program.dispose()` explicitly. Source: https://www.typescriptlang.org/docs/handbook/release-notes/typescript-5-2.html (retrieved 2026-12-24).
- By default the API operates over the host file system. `removedPaths` can block requests from the underlying system.
- File watching must be done separately: pass file creations, deletions and modifications through the `fileNotifications` option of `snapshot.update()`; changes that are not in the host file system need another file system layer.
- `ensurePrograms` names the programs whose updates you want in the new snapshot; the current default is lazier. Do not mix objects derived from different snapshots' programs, projects or checkers.

## Related

- [TypeScript 7.1](./typescript-7-1.md)
- [Implementing content mappers](../content-mappers/implementation.md)
- [Integrating with Build Tools](../project-config/integrating-with-build-tools.md)
