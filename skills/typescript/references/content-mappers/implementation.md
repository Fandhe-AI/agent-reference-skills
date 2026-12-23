---
source: https://www.typescriptlang.org/docs/handbook/content-mappers/implementation.html
---

# Implementing content mappers

A content mapper is a child process spawned by the TypeScript compiler that receives and responds to JSON-RPC messages over STDIO. It can be written in any language but must be provided as a Node.js package whose `package.json` describes how to launch it.

## Signature / Usage

The manifest in the mapper's `package.json`:

```jsonc
{
  "name": "@vue/content-mapper",
  "version": "1.0.0",
  "typescript": {
    "contentMapper": {
      "exec": ["node", "dist/server.js"],
      "compilerOptions": ["module", "jsx", "jsxImportSource"],
      "extensions": [".vue"],
      "dynamicConfig": true
    }
  }
}
```

`outputExtensions` maps source extensions to emitted ones:

```jsonc
{
  "name": "ember-content-mapper",
  "typescript": {
    "contentMapper": {
      "exec": ["node", "server.js"],
      "outputExtensions": {
        ".gts": ".js"
      }
    }
  }
}
```

### `initialize`

```ts
/** Parameters for the initialize request. */
export interface InitializeParams {
    /** BCP 47 locale for mapper-authored diagnostic messages, when configured. */
    locale?: string;
    /** Coordinate spaces accepted by the host. */
    positionEncodings: PositionEncoding[];
}

/** Coordinate space for mappings and diagnostics: UTF-8 byte offsets or UTF-16 code unit offsets. */
export type PositionEncoding = "utf-8" | "utf-16";
```

```ts
/** Response to the initialize request. */
export interface InitializeResult {
    positionEncoding: PositionEncoding;
    /**
     * Prefix for mapper-authored diagnostic codes. It must not be whitespace-only or, ignoring case, typescript, tsc,
     * or a native source extension without its leading dot.
     */
    diagnosticSource: string;
}
```

### `openProject`

```ts
/** Parameters for the openProject request. */
export interface OpenProjectParams {
    /** Absolute project configuration file name, or an empty string when there is none. */
    configFileName: string;
    /** Opaque, process-local project handle assigned by the host. */
    projectHandle: string;
    /** Mapper entry's options from the project's contentMappers configuration. */
    options?: Record<string, unknown>;
    /** Project's effective compiler options, serialized by the host. */
    compilerOptions: CompilerOptions;
}
```

```ts
/**
 * Response to an openProject request. Only mappers declaring dynamicConfig may return a non-empty configIdentity or
 * watchedFiles.
 */
export interface OpenProjectResult {
    /**
     * Stable fingerprint of all dynamic configuration affecting transforms. It must be non-empty for dynamicConfig
     * mappers; otherwise it must be empty or omitted.
     */
    configIdentity?: string;
    /** Absolute file names whose changes may alter configIdentity or transform output. */
    watchedFiles?: string[];
    /** Diagnostics reporting invalid mapper options. */
    optionDiagnostics?: OptionDiagnosticResult[];
}

export interface OptionDiagnosticResult {
    /** Property names and array indices relative to the mapper entry's options object. */
    path: (string | number)[];
    messageText: string;
    code: number;
}
```

### `transform`

```ts
/** Parameters for the transform request. */
export interface TransformParams {
    /** Absolute name of the content-mapped source file. */
    fileName: string;
    /** Original source text. */
    content: string;
    /** Handle for the project configuration opened for this transform. */
    projectHandle: string;
}
```

```ts
/** Canonical output for one input file, with optional mapper diagnostics and supplemental compiler inputs. */
export interface TransformResult extends MappedOutput {
    /** Mapper-authored errors in original-source coordinates. */
    diagnostics?: Diagnostic[];
    /** Additional unnamed compiler inputs associated with this source file. */
    supplemental?: SupplementalOutput[];
}

/** Virtual source text and its mapping to the original input. */
export interface MappedOutput {
    /** Virtual source text. */
    text: string;
    /** Extension determining the virtual source file's syntax. */
    extension: ".js" | ".jsx" | ".mjs" | ".cjs" | ".ts" | ".tsx" | ".mts" | ".cts" | ".json";
    /**
     * Span map tuples in the selected position encoding. Absent, null, or empty mappings describe fully synthesized
     * output.
     */
    mappings?: SpanMapSegment[] | null;
    diagnosticDirectives?: DiagnosticDirectives;
}
```

```ts
/** Mapper-authored error in original-source coordinates using the selected position encoding. */
export interface Diagnostic {
    messageText: string;
    start: number;
    length: number;
    code: number;
}
```

`SupplementalOutput` carries extra virtual files (for example one per script block):

```ts
export type SupplementalOutput = MappedOutput;
```

### `closeProject`

```ts
/** Parameters for the closeProject request. */
export interface CloseProjectParams {
    projectHandle: string;
}
```

### Diagnostic directives

```ts

/** Shared unused-expect diagnostics and compact diagnostic directive tuples. */
export interface DiagnosticDirectives {
    unusedExpectDirectiveDiagnostics: UnusedExpectDirectiveDiagnostic[];
    /** Directives with non-overlapping virtual ranges. */
    directives: MappedDiagnosticDirective[];
}

/** Diagnostic directive policy: 0 ignores diagnostics; 1 expects a diagnostic. */
export type DiagnosticDirectivePolicy = 0 | 1;

/** Diagnostic reported when an expect directive suppresses no diagnostic. */
export interface UnusedExpectDirectiveDiagnostic {
    code: number;
    messageText: string;
}

/**
 * [originalStart, originalLength, virtualStart, virtualEnd, policy, unusedExpectDirectiveIndex?]. Expect directives
 * require a valid original range. An omitted index selects the only shared unused-expect diagnostic and requires
 * exactly one such diagnostic.
 */
export type MappedDiagnosticDirective = [
    /** Original start offset. It is ignored for ignore directives if the original range is invalid. */
    originalStart: number,
    /** Original span length. It is ignored for ignore directives if the original range is invalid. */
    originalLength: number,
    /** Inclusive virtual start offset. */
    virtualStart: number,
    /** Exclusive virtual end offset, which must not precede the start. */
    virtualEnd: number,
    /** Diagnostic directive policy: 0 ignores diagnostics; 1 expects a diagnostic. */
    policy: DiagnosticDirectivePolicy,
    /** Index into unusedExpectDirectiveDiagnostics, used by expect directives. */
    unusedExpectDirectiveIndex?: number,
];
```

### Span mappings

```ts
/**
 * [virtualStart, virtualLength, originalStart, originalLength, kind, features?]. Segments must be ordered and disjoint
 * in virtual space and within both texts. Verbatim segments must contain identical text.
 */
export type SpanMapSegment = [
    /** Virtual start offset. */
    virtualStart: number,
    /** Virtual span length. */
    virtualLength: number,
    /** Original start offset. */
    originalStart: number,
    /** Original span length. */
    originalLength: number,
    /** Relationship between positions in a virtual span and its original span. */
    kind: SpanMapKind,
    /**
     * Language-service feature bitmask. Omitted means all features (1048575); 0 disables all features. Does not
     * suppress diagnostics.
     */
    features?: SpanMapFeature,
];
```

```ts
/** Relationship between positions in a virtual span and its original span. */
export enum SpanMapKind {
    /** Length-preserving segment whose interior positions map one-to-one. */
    Verbatim = 0,
    /** Segment mapped as a whole; interior positions clamp to its endpoints. */
    Atom = 1,
    /** Atom geometry whose virtual and original texts name the same logical entity. */
    Alias = 2,
}
```

```ts
/**
 * Language-service feature bitmask. Diagnostics and exact edit mapping do not use feature filtering. Named flags may be
 * combined.
 */
export enum SpanMapFeature {
    Hover = 1,
    SignatureHelp = 2,
    Completion = 4,
    Definition = 8,
    TypeDefinition = 16,
    Implementation = 32,
    References = 64,
    DocumentHighlights = 128,
    Rename = 256,
    CallHierarchy = 512,
    CodeActions = 1024,
    Formatting = 2048,
    InlayHints = 4096,
    SemanticTokens = 8192,
    FoldingRanges = 16384,
    SelectionRanges = 32768,
    LinkedEditing = 65536,
    AutoInsert = 131072,
    DocumentSymbols = 262144,
    CodeLens = 524288,
    None = 0,
    All = 1048575,
}
```

### API integration

```ts
const mapped = file.spanMap.virtualToOriginalPosition(10);
// { position, fidelity }
// See packages/typescript/src/ast/spanMap.ts for details.
```

### Editor extension

Activate the TypeScript extension and register the mapper:

```ts
const extension = vscode.extensions.getExtension("TypeScriptTeam.native-preview");
const tsAPI = await extension?.activate();

const registration = tsAPI?.registerContentMappers(
    "publisher.vue-language-features",
    [{ extensions: [".vue"] }],
);
```

Register a contribution for inferred projects:

```ts
const registration = tsAPI?.registerContentMappers(
    "publisher.vue-language-features",
    [{
        extensions: [".vue"],
        inferredProjectContribution: {
            options: { strictTemplates: true }, // corresponds to tsconfig.json contentMappers options
            manifest: {                         // corresponds to a content mapper's package.json
                name: "@vue/content-mapper",
                version: "1.0.0",
                exec: [process.execPath, mapperEntryPoint],
                cwd: extension.extensionUri,
                compilerOptions: ["module", "jsx", "jsxImportSource"],
                dynamicConfig: true,
            },
        },
    }],
);
```

Intercept language server responses:

```ts
const disposable = tsAPI.registerLspMiddleware(
  "textDocument/hover",
  async (result, { params }) => {
    // ... adjust hover response ...
  }
);

// ...

disposable.dispose();
```

## Options / Props

| Manifest field (`typescript.contentMapper`) | Description |
|------|-------------|
| `exec` | Command that spawns the mapper process. |
| `compilerOptions` | Compiler options that can affect the mapper's behavior. |
| `extensions` | Optional default file extensions. |
| `outputExtensions` | Optional mapping of output extensions. Projects using such mappers must enable `--rewriteRelativeImportExtensions`. |
| `dynamicConfig` | Must be `true` when the mapper reads project-specific configuration beyond the listed compiler options. |

## Notes

- Source: https://www.typescriptlang.org/docs/handbook/content-mappers/implementation.html (retrieved 2026-12-23). A JSON schema of the protocol types ships in the npm package as `schemas/contentmapper.schema.json`.
- **Security**: a mapper is an executable that runs during compilation (`--runExternalCode`) and in trusted editor workspaces.
- A mapper must send only responses, never requests or notifications. The protocol is to change only in backward-compatible ways after its official release.
- `initialize`: answer with one supported position encoding (use `utf-16` for mappers written in JavaScript / TypeScript) and a diagnostic source string that is not `typescript`, `tsc` or a TypeScript-supported extension.
- `openProject`: compiler options are the resolved values (for example `module` and `jsx` are numeric enums) and are sent only here. A `dynamicConfig` mapper must return a non-empty `configIdentity` and should return `watchedFiles`. One process must handle multiple projects, isolated by `projectHandle`.
- `closeProject`: respond with a null response.
- Transform diagnostics are treated as parse errors and block binding and type checking; do not use them for semantic errors.
- If a mapper crashes or breaks the protocol, TypeScript reports a diagnostic and treats the file as empty; after five failures in one project it stops trying.
- Supplemental files get compiler-assigned names that cannot be imported; imports inside them resolve relative to the original file's directory.
- Span map segments must be ordered and disjoint in virtual space. Gaps count as synthesized content. Edits (rename, code action, completion, formatting) are written back only through exact, length-preserving `Verbatim` mappings. Treat tuples as open-ended.
- Feature participation is decided statically during transformation; language server support is meant for verbatim ranges such as `<script>` blocks, not as a replacement for a full custom language server.
- Emit: virtual files are not emitted to JavaScript. With `--declaration`, `App.svelte` produces `App.d.svelte.ts` (or a name matching `outputExtensions`), and supplemental outputs produce `App.svelte.0.d.ts` and so on. Declaration maps are supported.
- Build / watch: transform identities (package name and version, `options`, listed compiler options, `configIdentity`) are recorded in `.tsbuildinfo`, so `--incremental`, `--build` and `--watch` work. Changing a static-config mapper locally does not change its identity; bump its `package.json` version or use `--force` / `--clean`.
- API: for a content-mapped `SourceFile`, `file.text` is the transformed text, `file.originalText` the original, and `file.spanMap` maps between them in UTF-16 positions; `file.supplementalSourceFileNames` lists supplemental files.
- Debugging: set `TS_CONTENT_MAPPER_DEBUG` on the CLI to log JSON-RPC and the mapper's STDERR; in the editor set the LSP log level to Trace. The Content Mapper Inspector VS Code extension shows virtual content and span mappings.
- Editor support: implement a companion extension so VS Code activates TypeScript when a mapped file is opened; if the mapper takes options, contribute a JSON schema for them through `contributes.jsonValidation`.

## Related

- [Content mappers](./introduction.md)
- [TypeScript 7.1 API](../versions/typescript-7-1-api.md)
