# JavaScript plugin API

The API that Biome provides to JavaScript plugins (JavaScript or TypeScript modules that export lint rules): rules, queries, rule context, semantic model, diagnostics and fixes, kind sets, tree traversal, and trivia. Import everything from `@biomejs/runtime/plugin`. JavaScript plugins are in the **Developer Preview** stage: breaking changes can happen in patch releases, and some features are missing. They support JavaScript, TypeScript, and their variants such as JSX; to lint CSS or JSON, use a GritQL plugin.

## Signature / Usage

```ts
import { ast, defineRule } from "@biomejs/runtime/plugin";

export const noDebugger = defineRule({
  query: ast("JS_DEBUGGER_STATEMENT"),
  run(node) {
    // Inspect the node and report diagnostics.
  },
});
```

Export the rule with `export const`; the export name is the rule name, which is also what a `lint/plugin/<name>` suppression comment uses.

## Options / Props

### Rules and queries

| API | Type | Description |
| --- | --- | --- |
| `defineRule` | `(rule: { query: Query, run: (node, ctx) => void }) => Rule` | Defines a lint rule. Biome calls `run` for each node that matches `query`. With a `grit` query it can also be called with a token |
| `ast` | `(...kinds: string[], options?: { semantic?: boolean }) => AstQuery` | Selects nodes by one or more syntax kinds (such as `"JS_CALL_EXPRESSION"`). `{ semantic: true }` as the last argument makes `ctx.model` available |
| `grit` | `(pattern: string, options?: { semantic?: boolean }) => GritQuery` | Selects the nodes and tokens that a GritQL pattern matches. `run` is called once per match |

Find a node's syntax kind with `biome inspect file` or the playground syntax view. Kinds are usually all caps (the `debugger` statement is `JS_DEBUGGER_STATEMENT`).

`grit` query rules:

- When a pattern matches a sequence of nodes (such as sibling statements), `run` is called for each node in the sequence. The sequence must match exactly: `` `foo(); bar()` `` does not match a list that also contains `baz();`.
- The query cannot contain a rewrite (`=>`); report violations from `run` instead. The plugin fails to load if the pattern is invalid or contains a rewrite. The pattern must target JavaScript; patterns that declare another target language are not supported.
- Variables captured by the pattern (such as `$args`) are not exposed to `run`.

```ts
import { defineRule, grit } from "@biomejs/runtime/plugin"

export const noConsole = defineRule({
    query: grit("`console.log($args)`", { semantic: true }),
    run(node, { model }) {
      // Inspect the bindings of the logged arguments if needed.
    }
})
```

### Rule context (`ctx`)

`run(node, ctx)`: `node` is the node that matched the query, `ctx` is a `RuleContext`.

| Property | Type | Description |
| --- | --- | --- |
| `ctx.filePath` | `string` | Absolute path of the file being linted |
| `ctx.sourceType` | `JsFileSource` | How the file was parsed: JavaScript or TypeScript, module or script, and whether the code is embedded in another file (Astro, Vue, Svelte, ...) |
| `ctx.model` | `SemanticModel` | Bindings and references of the analyzed source. Only available when the query passes `{ semantic: true }` |

### Semantic model

Methods of `ctx.model` (`SemanticModel`):

| Method | Type | Description |
| --- | --- | --- |
| `binding` | `(reference: AnyJsIdentifierReference) => Binding \| undefined` | Resolves an identifier use to its binding, respecting shadowing. `undefined` for configured globals and unresolved references |
| `asBinding` | `(node: AnyJsIdentifierBinding) => Binding \| undefined` | Binding introduced by a declaration's identifier node. `undefined` when the model does not track the declaration |
| `allBindings` | `() => readonly Binding[]` | All tracked bindings, including nested scopes. Same-named declarations can introduce separate bindings |
| `allExportedBindings` | `() => readonly Binding[]` | Bindings marked as exported, each once even with several export sites. Order unspecified. Re-exports that introduce no local binding are not included |
| `hasExports` | `() => boolean` | Whether the model tracks at least one exported binding (not a check for export syntax: an empty export, a re-export without a local binding, or an exported literal can leave it `false`) |
| `scopes` | `() => readonly Scope[]` | All scopes, including the global scope |
| `globalScope` | `() => Scope` | Outermost scope (also for an empty file). It has no parent and is unrelated to `allGlobalReferences()` |
| `scope` | `(node: AnyJsAstNode) => Scope \| undefined` | Most specific scope containing the node's trimmed source range. `undefined` for an empty node |
| `scopeHoistedTo` | `(node: AnyJsAstNode) => Scope \| undefined` | Scope a declaration's identifier was hoisted to, if recorded. Can differ from the scope containing its source text |
| `allGlobalReferences` | `() => readonly GlobalReference[]` | References resolved to configured globals. Locally shadowed names resolve to local bindings instead |
| `allUnresolvedReferences` | `() => readonly UnresolvedReference[]` | References that resolve to neither a local binding nor a configured global |
| `isGlobalReference` | `(reference: AnyJsIdentifierReference) => boolean` | Whether an identifier use resolves to a configured global |
| `isUnresolvedReference` | `(reference: AnyJsIdentifierReference) => boolean` | Whether an identifier use has no local binding or configured global. A reference to a later declaration can still resolve |
| `isImported` | `(node: AnyJsIdentifierBinding \| AnyJsIdentifierReference) => boolean` | Whether a declaration is imported, or a reference resolves to an imported declaration. `false` when a reference has no local binding |
| `isExported` | `(node: AnyJsIdentifierBinding \| AnyJsIdentifierReference) => boolean` | Whether a declaration is exported, or a reference resolves to an exported declaration. `false` when a reference has no local binding |

`Binding`:

| Method | Type | Description |
| --- | --- | --- |
| `syntax` | `() => AnyJsIdentifierBinding` | Identifier node introducing the binding (not the enclosing statement). Usable in diagnostics and fixes |
| `declarationKind` | `() => "class" \| "enum" \| "function" \| "generic" \| "hoistedValue" \| "import" \| "importType" \| "interface" \| "module" \| "namespace" \| "type" \| "unknown" \| "using" \| "value"` | How the binding was declared (not the syntax kind of its identifier) |
| `exports` | `() => readonly (AnyJsIdentifierBinding \| AnyJsIdentifierReference)[]` | Identifier nodes at the tracked export sites. A directly exported declaration yields its identifier binding; an export specifier yields the local identifier reference, not its exported alias |
| `exportRanges` | `() => readonly { readonly start: number; readonly end: number }[]` | Source ranges of the export sites. Offsets count UTF-8 bytes (inclusive start, exclusive end), not JavaScript string indices |
| `scope` | `() => Scope` | Scope containing the declaration's identifier. For hoisted declarations use `ctx.model.scopeHoistedTo(binding.syntax())` |
| `allReferences` | `() => readonly Reference[]` | All references resolving to this binding (reads and writes) |
| `allReads` | `() => readonly Reference[]` | References classified as reads |
| `allWrites` | `() => readonly Reference[]` | References classified as writes |
| `isImported` | `() => boolean` | Whether declared by an import |
| `isExported` | `() => boolean` | Whether exported from the source |

`Reference`, `Scope`, `GlobalReference`, `UnresolvedReference`:

| Method | Type | Description |
| --- | --- | --- |
| `Reference.syntax` | `() => AnyJsIdentifierReference` | Identifier node at the reference site |
| `Reference.binding` | `() => Binding \| undefined` | Binding this reference resolves to |
| `Reference.scope` | `() => Scope` | Scope containing this identifier use |
| `Reference.isRead` / `Reference.isWrite` | `() => boolean` | Whether the model classifies the reference as a read / write |
| `Scope.syntax` | `() => AnyJsAstNode` | Syntax node associated with the scope (module, function, block) |
| `Scope.isGlobalScope` | `() => boolean` | Whether this is the outermost scope |
| `Scope.parent` | `() => Scope \| undefined` | Immediately enclosing scope; `undefined` for the global scope |
| `Scope.children` | `() => readonly Scope[]` | Immediate child scopes, without descendants |
| `Scope.ancestors` | `() => readonly Scope[]` | This scope followed by its enclosing scopes, ending with the global scope |
| `Scope.bindings` | `() => readonly Binding[]` | Bindings declared in or hoisted to this scope (parents and children excluded) |
| `Scope.getBinding` | `(name: string) => Binding \| undefined` | Looks up a binding in this scope only (parents not searched). Unicode escapes are decoded; for a TypeScript name with both type and value bindings, the value binding is preferred |
| `GlobalReference.syntax` | `() => AnyJsIdentifierReference` | Identifier node that uses the configured global |
| `GlobalReference.isRead` / `GlobalReference.isWrite` | `() => boolean` | Read / write classification |
| `UnresolvedReference.syntax` | `() => AnyJsIdentifierReference` | Identifier node whose name could not be resolved |

### Diagnostics and fixes

| API | Type | Description |
| --- | --- | --- |
| `registerDiagnostic` | `(element: JsAstNode \| JsAstToken \| TriviaPiece, severity: Severity, message: string, fix?: CodeFix) => void` | Reports a diagnostic. `severity` is `"hint"`, `"information"`, `"warning"`, `"error"`, or `"fatal"`. Nodes and tokens are highlighted without their leading and trailing trivia. Throws a `TypeError` if `element` is a token or trivia piece not part of the analyzed source (such as one from `factory.token`) |
| `CodeFix` | `{ mutation: JsMutation, message: string, kind: "safe" \| "unsafe" }` | Suggested edit. `--write` applies `"safe"` fixes; `--write --unsafe` also applies `"unsafe"` ones |
| `createMutation` | `(node: AnyJsAstNode) => JsMutation` | Collects the edits of one code fix for the source `node` comes from. Adding edits does not change the source or existing nodes |
| `JsMutation.replaceNode` | `(previous: AnyJsAstNode, next: AnyJsAstNode) => void` | Replaces a node, keeping its leading and trailing comments and whitespace. `next` can be an existing node or one created by a field-update method such as `withValueToken()` |
| `JsMutation.replaceToken` | `(previous: JsAstToken, next: JsAstToken) => void` | Replaces a token (keeps trivia). Pass token objects from `node.token(field)`, not the strings of token fields |
| `JsMutation.replaceElement` | `(previous: JsAstElement, next: JsAstElement) => void` | Replaces a node with a node, or a token with a token (keeps trivia). Useful with `childrenWithTokens()` |
| `JsMutation.removeNode` | `(node: AnyJsAstNode) => void` | Removes a node and its leading and trailing comments and whitespace. Adjacent commas and separators are not removed |
| `JsMutation.removeToken` | `(token: JsAstToken) => void` | Removes a token and its trivia |
| `JsMutation.removeElement` | `(element: JsAstElement) => void` | Removes a node or token and its trivia. Useful with `childrenWithTokens()` |
| `factory.token` | `(kind: JsTokenKind, text?: string) => JsAstToken` | Creates a replacement token. Keywords and punctuation have a fixed spelling, so `text` can be omitted; for identifiers and literals pass the text, including string quotes. The text is used as written |

```ts
import { ast, createMutation, defineRule, factory, registerDiagnostic } from "@biomejs/runtime/plugin";

const keyword = factory.token("LET_KW");
const name = factory.token("IDENT", "newName");
const message = factory.token("JS_STRING_LITERAL", '"hello"');

const mutation = createMutation(statement);
mutation.removeNode(statement);
```

Building a fix:

- You are responsible for the validity of the resulting code (removing an argument does not remove its comma).
- Replacements keep the original's leading and trailing comments and whitespace; removals delete them.
- Edits to the same node, or to a node and its children, can overwrite each other; combine them into one replacement.
- Finish adding edits before registering the fix. A registered mutation cannot be changed or attached to another diagnostic.
- Nodes, tokens, and unfinished mutations can be kept between `run()` calls, but report a fix only for the source the mutation was created from.

### Kind sets

Build each set once at module scope and reuse it in every `run()`: a set checks any number of kinds in constant time, instead of one string comparison per kind.

| API | Type | Description |
| --- | --- | --- |
| `nodeKinds` | `<K extends keyof JsNodeByKind>(...kinds: K[]) => NodeKindSet<K>` | Set of node kinds (same names as `ast`). Pass kinds as separate arguments, not an array. No arguments gives an empty set. Throws a `TypeError` for an unknown name or a token kind |
| `tokenKinds` | `<K extends JsAstToken["kind"]>(...kinds: K[]) => TokenKindSet<K>` | Set of token kinds, such as `"IDENT"` or `"LET_KW"`, including `"EOF"`, `"ERROR_TOKEN"`, and trivia kinds such as `"WHITESPACE"` and `"COMMENT"`. Throws a `TypeError` for an unknown name or a node kind |
| `NodeKindSet.has` | `(element: JsAstElement \| undefined) => boolean` | `true` if `element` is a node whose kind is in the set; `false` for tokens and `undefined`. Throws a `TypeError` for anything else (kind strings, `null`). Narrows the TypeScript type |
| `TokenKindSet.has` | `(element: JsAstElement \| undefined) => boolean` | `true` if `element` is a token whose kind is in the set; `false` for nodes and `undefined`. Throws a `TypeError` for anything else |
| `NodeKindSet.union` | `(other: NodeKindSet) => NodeKindSet` | New set with the kinds of both. `other` must come from `nodeKinds()`; a token set, kind name, array, or a wrong argument count throws a `TypeError` |
| `TokenKindSet.union` | `(other: TokenKindSet) => TokenKindSet` | Same for token sets |

The two set types are separate (`CALLS.union(LOOSE_EQUALITY)` is rejected by TypeScript and throws at runtime). A set's type records exactly the kinds it was built with, so a helper accepting any set must be generic (`K extends keyof JsNodeByKind` with `NodeKindSet<K>`; for token sets `K extends JsAstToken["kind"]` with `TokenKindSet<K>`).

```ts
import { ast, defineRule, nodeKinds, tokenKinds, registerDiagnostic } from "@biomejs/runtime/plugin"

const CALLS = nodeKinds("JS_CALL_EXPRESSION", "JS_NEW_EXPRESSION");
const CALLS_AND_IMPORTS = CALLS.union(nodeKinds("JS_IMPORT_CALL_EXPRESSION"));
const LOOSE_EQUALITY = tokenKinds("EQ2", "NEQ");

export const kindSets = defineRule({
    query: ast("JS_EXPRESSION_STATEMENT"),
    run(statement, ctx) {
      const expression = statement.expression;
      if (!expression) return;
      if (CALLS.has(expression)) {
        registerDiagnostic(expression, "information", `${expression.kind} is in CALLS.`)
      }
      for (const element of expression.childrenWithTokens()) {
        if (LOOSE_EQUALITY.has(element)) {
          registerDiagnostic(expression, "warning", `${element.text} is in LOOSE_EQUALITY.`)
        }
      }
    }
})
```

### Traversal

`node.descendants()` and `node.walk()` search inside Biome and create JavaScript objects only for matching nodes, which is much faster than walking with `children()`. Neither includes or visits the node you call it on, and there is no token variant.

| Method | Type | Description |
| --- | --- | --- |
| `node.descendants` | `<K extends keyof JsNodeByKind>(kinds: NodeKindSet<K>) => readonly JsNodeByKind[K][]` | New array of the nodes inside `node` whose kind is in `kinds`, in source order. Each call creates new node objects. `kinds` must come from `nodeKinds()` (a kind string, array, or `tokenKinds()` set throws a `TypeError`) |
| `node.walk` | `<K extends keyof JsNodeByKind>(kinds: NodeKindSet<K>, enter: (node: JsNodeByKind[K]) => unknown, exit?: (node: JsNodeByKind[K]) => void) => void` | Visits the matching nodes in source order. `enter` runs before the nodes inside a match, `exit` (same object) after them. If `enter` returns exactly `false`, the nodes inside are skipped and `exit` is not called for that match; any other return value continues. A throw in a callback stops the walk and propagates. Throws a `TypeError` if `kinds` is not a node kind set or `enter` / `exit` is not a function |

```js
import { ast, defineRule, nodeKinds, registerDiagnostic } from "@biomejs/runtime/plugin"

const CALLS = nodeKinds("JS_CALL_EXPRESSION");

export const calls = defineRule({
    query: ast("JS_MODULE"),
    run(root) {
      for (const call of root.descendants(CALLS)) {
        registerDiagnostic(call, "information", "Found a call.")
      }
    }
})
```

Use `walk()` instead of `descendants()` when you need to know how matches nest (for example a stack of enclosing functions or JSX elements).

### Trivia

Comments, whitespace, and line breaks are trivia, attached to tokens. A token's leading trivia is everything between the previous token's trailing trivia and the token; its trailing trivia is everything after the token up to (not including) the next line break (a block comment that starts on the token's line is trailing even if it spans lines). So a comment on its own line is leading trivia of the next token, and a comment at the end of a line is trailing trivia of the previous token. `token.text` never includes trivia; `node.text` omits the trivia before the first and after the last token but keeps the trivia between tokens. Each call returns a new array of new objects.

| Method | Type | Description |
| --- | --- | --- |
| `node.leadingTrivia` | `() => readonly TriviaPiece[]` | Leading trivia of the node's first token. Empty for a node without tokens |
| `node.trailingTrivia` | `() => readonly TriviaPiece[]` | Trailing trivia of the node's last token |
| `token.leadingTrivia` | `() => readonly TriviaPiece[]` | Trivia before the token. Tokens from `factory.token()` have none |
| `token.trailingTrivia` | `() => readonly TriviaPiece[]` | Trivia after the token, up to the next line break outside a comment |
| `token.leadingComments` | `() => readonly TriviaPiece[]` | Comments of the leading trivia (no whitespace / line breaks) |
| `token.trailingComments` | `() => readonly TriviaPiece[]` | Comments of the trailing trivia |

Nodes do not have `leadingComments()` / `trailingComments()`; call them on one of the node's tokens (for example from `node.token(field)`).

`TriviaPiece` has read-only `kind` (`"newline"`, `"whitespace"`, `"singleLineComment"`, or `"multiLineComment"`), `text` (comments include their delimiters), `token` (the `JsAstToken` whose trivia contains it), and `isComment()` (`true` for either comment kind; narrows `kind` in TypeScript). Comments are classified by whether they contain a line break, not by syntax: a `//` comment and a one-line block comment are both `"singleLineComment"`. In files with syntax errors, text that the parser skipped is not in the trivia.

`registerDiagnostic` also accepts a token or a trivia piece to highlight only that part. It must come from the analyzed file; a token created with `factory.token()`, or a token / piece read from a node returned by a `withX()` method, throws a `TypeError`.

```js
import { ast, defineRule, registerDiagnostic } from "@biomejs/runtime/plugin"

export const noTrailingTodo = defineRule({
    query: ast("JS_VARIABLE_STATEMENT"),
    run(statement) {
      const semicolon = statement.token("semicolonToken");
      for (const comment of semicolon?.trailingComments() ?? []) {
        if (comment.text.includes("TODO")) {
          registerDiagnostic(comment, "warning", "Resolve this TODO.")
        }
      }
    }
})
```

## Notes

- Source: https://biomejs.dev/reference/javascript-plugins/ (biomejs/website commit 7e55b3de, release 2.6.10, fetched 2026-12-10). Types checked against the `@biomejs/runtime` 2.6.10 package (`plugin.d.ts`, `js_ast.d.ts`, `semantic.d.ts`, `diagnostics.d.ts`); `@biomejs/runtime` is the types package for TypeScript plugins (`import ... from "@biomejs/runtime/plugin"`); its runtime stub throws if imported outside Biome, and Biome itself provides the module when it loads a plugin.
- Measured with Biome 2.6.10: `ast`, `grit`, `nodeKinds` / `tokenKinds` + `has`, `walk`, `leadingComments`, `createMutation` + `removeNode` with `--write`, and `registerDiagnostic` on a comment piece all behave as documented. `biome inspect plugins` lists JavaScript plugins by file but not their rule names ("Biome doesn't run JavaScript plugins during inspection").
- Types from `.d.ts` that the official page does not spell out: `defineRule<N, C>(rule: Rule<N, C>): Rule<N, C>` where `Rule` has a required `query` and a required `run(node, context)`; `ast(...kinds, { semantic: true })` yields a `SemanticRuleContext` (with `model`), plain `ast(...)` a `RuleContext` (`filePath`, `sourceType`) without `model`; `JsFileSource` has `language` (`{ kind: "javascript" }` or `{ kind: "typescript", definitionFile }`), `variant` (`"standard"`, `"standardRestricted"`, `"jsx"`), `moduleKind` (`"module"`, `"script"`), `version` (`"es2022"`, `"esNext"`), and `embeddingKind` (`none` / `astro` / `vue` / `svelte` / `mdx`); `Severity` is `"hint" | "information" | "warning" | "error" | "fatal"`. Every node has `kind`, `text`, `parent`, `ancestors()`, `children()` (child nodes only, list containers included), `childrenWithTokens()` (nodes and tokens, no trivia), and `token(field)` (the token handle for a named token field such as `kindToken`; `undefined` when the token is absent, throws a `TypeError` for an unknown or non-token field). A token has `kind`, `text`, and `parent`. Node-specific fields (`callee`, `declaration`, ...) and `withX()` updaters are per-kind interfaces in `js_ast.d.ts`.
- Source inconsistency: the official "Find node names" example imports `JsDebuggerStatement` and calls `ast(JsDebuggerStatement.kind)`. In `@biomejs/runtime` 2.6.10, `JsDebuggerStatement` is a type-only interface, not a runtime value, and Biome 2.6.10 fails to load a plugin that imports it ("could not find export `JsDebuggerStatement`"). Use the string kind (`ast("JS_DEBUGGER_STATEMENT")`).
- Source inconsistency: the official `ast` example uses `ast("JS_CALL_EXPRESSION", "JS_DEBUGGER", ...)`. `"JS_DEBUGGER"` is not a key of `JsNodeByKind`; Biome 2.6.10 fails to load the plugin with `Unknown syntax kind "JS_DEBUGGER"`. The valid kind is `JS_DEBUGGER_STATEMENT`. The two official examples (`ast` and `ast` with `semantic: true`) are otherwise as documented.
- Migration (2.6.7): the `semantic()` query function was removed; pass `{ semantic: true }` to `ast()` / `grit()` instead. The `grit()` query was added in 2.6.7.
- A `grit` query's `run` receives a node or a token (`JsAstElement`). When the pattern matches a token, diagnostics can be reported on the token or on its `parent` node.
- This page documents the JavaScript plugin API only. GritQL plugins (`register_diagnostic()`, `=>` rewrites, other languages) are in the plugins guide, and the syntax of GritQL itself is in the GritQL reference.

## Related

- [Plugins](../linter/plugins.md)
- [Publish packages](../guides/publish-packages.md)
- [GritQL reference](./gritql.md)
- [GritQL plugin recipes](../recipes/gritql-plugins.md)
