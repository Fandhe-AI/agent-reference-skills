# プラグイン

## 概要

Enforce conventions that built-in rules do not cover (for example, banning specific functions or imports) with community plugins or your own plugins. Plugins come in 2 forms:

- **GritQL**: write what the code you want to find looks like. Needs little code and uses little memory. However, it runs on every file even when the pattern cannot match, and it cannot use the semantic model or file paths. Targets JavaScript / TypeScript (default), CSS, and JSON
- **JavaScript**: a JavaScript / TypeScript module. It can use the syntax tree, the semantic model, and file paths, but the same rule takes substantially more code than in GritQL. Memory cannot be limited, and a slow plugin slows down all of Biome. Targets JavaScript / TypeScript and their derivatives (JSX etc.). It is a **Developer Preview**, and breaking changes may occur even in patch releases

For the JavaScript plugin API see `reference/javascript-plugins.md`, for distribution as an npm package see `guides/publish-packages.md`, for how to write GritQL see `reference/gritql.md`, and for GritQL examples see `recipes/gritql-plugins.md`.

## Community plugins

npm packages containing GritQL / JavaScript rules. Install one and enable it with `plugins` (see `guides/publish-packages.md` for the steps). They are third-party, and the Biome team takes no responsibility for maintaining them or their content. To add one to the list, open a PR against `src/content/plugins.yaml` in the website repository.

The list at website commit `b83164e00b` (descriptions as written there):

| Plugin | Description | Repository |
|------|------|------|
| biome-plugin-padding | Define rules for blank lines between adjacent JavaScript and TypeScript statements and let Biome add or remove them automatically. A Biome alternative to ESLint Stylistic’s @stylistic/padding-line-between-statements. | https://github.com/Alexandrsv/biome-plugin-padding |
| biome-plugin-boundaries | Set which folders can import from which, and get an error when a file breaks the rule. | https://github.com/bbehjoo/biome-plugin-boundaries |

## Writing a GritQL plugin

Write a GritQL snippet in a file with the `.grit` extension:

```grit
`$fn($args)` where {
    $fn <: `Object.assign`,
    register_diagnostic(
        span = $fn,
        message = "Prefer object spread instead of `Object.assign()`"
    )
}
```

A pattern inside backticks matches code that looks the same, and `$fn` / `$args` capture any code at that position. Add the path to the top-level `plugins`:

```json
{
  "plugins": ["./no-object-assign.grit"]
}
```

It runs with `biome lint` / `biome check`, and diagnostics appear in the same format as for other rules.

### register_diagnostic()

| Argument | Required | Description |
|------|------|------|
| span | ○ | Code to highlight (usually a variable captured by the pattern) |
| message | ○ | Message to display |
| severity | ✕ | `"hint"` / `"info"` / `"warn"` / `"error"`. Default `"error"` |
| fix_kind | ✕ | Safety of the fix (`"safe"` / `"unsafe"`). Effective only together with `=>`. Default unsafe |

GritQL [built-in functions](https://docs.grit.io/language/functions#built-in-functions) are also available.

### Rewriting (fixable code action)

Rewrite matched code with the `=>` operator (as of 2.5.0 it is a fixable code action for JS / CSS / JSON):

```grit
`console.log($msg)` as $call where {
    register_diagnostic(
        span = $call,
        message = "Use console.info instead of console.log.",
        severity = "warn",
        fix_kind = "safe"
    ),
    $call => `console.info($msg)`
}
```

- `--write` なしでは提案として表示されるのみ
- `--write` で `fix_kind = "safe"` の書き換えを適用
- `--write --unsafe` で unsafe な書き換えも適用
- `fix_kind` 省略時は unsafe 扱い

### Specifying the target language

The default is JavaScript / TypeScript. Declare CSS / JSON at the top of the file:

```grit
language css;

`$selector { $props }` where {
    $props <: contains `color: $color` as $rule,
    not $selector <: r"\.color-.*",
    register_diagnostic(
        span = $rule,
        message = "Don't set explicit colors. Use `.color-*` classes instead."
    )
}
```

## Writing a JavaScript plugin

Export a lint rule from a `.js` / `.ts` file. When writing in TypeScript, install `@biomejs/runtime`, which provides the types.

```ts
import { ast, defineRule, registerDiagnostic } from "@biomejs/runtime/plugin";

export const noObjectAssign = defineRule({
  query: ast("JS_CALL_EXPRESSION"),
  run(node) {
    const callee = node.callee;
    if (callee?.text === "Object.assign") {
      registerDiagnostic(callee, "error", "Prefer object spread instead of `Object.assign()`");
    }
  },
});
```

`defineRule()` creates a rule from `query`, which selects the syntax nodes to inspect, and `run`, which Biome calls for each node. Find syntax node names (such as `JS_CALL_EXPRESSION`) with `biome inspect file` or the syntax view of the playground. Add the path to `plugins`:

```json
{
  "plugins": ["./no-object-assign.ts"]
}
```

### Reporting diagnostics

`registerDiagnostic()` takes 4 arguments:

- The node to highlight (pass a token or a trivia piece to highlight only that part)
- Severity (`"information"` / `"warning"` / `"error"`, etc. The spelling differs from GritQL's `"info"` / `"warn"`)
- Message
- Optional fix

### Suggesting fixes

Create a mutation with `createMutation()`, add edits, and pass it to `registerDiagnostic()` together with the message and `kind` (`"safe"` / `"unsafe"`):

```ts
import { ast, createMutation, defineRule, registerDiagnostic } from "@biomejs/runtime/plugin";

export const noDebugger = defineRule({
  query: ast("JS_DEBUGGER_STATEMENT"),
  run(node) {
    const mutation = createMutation(node);
    mutation.removeNode(node);
    registerDiagnostic(node, "warning", "Unexpected debugger statement.", {
      mutation,
      message: "Remove the debugger statement.",
      kind: "safe",
    });
  },
});
```

Fixes are applied the same way as for GritQL plugins and built-in rules (`--write` for safe, `--write --unsafe` for unsafe as well).

## Restricting to specific files

By default, a plugin runs on every file Biome lints. An element of `plugins` can be an object `{ path, includes }`, and `includes` accepts globs and negation (`!`) (added in 2.5.0):

```json
{
  "plugins": [
    {
      "path": "./react-plugin.grit",
      "includes": ["src/components/**"]
    },
    {
      "path": "./ts-only-plugin.grit",
      "includes": ["src/**/*.ts", "!src/**/*.test.ts"]
    }
  ]
}
```

`includes` 設定時は、1 つ以上の肯定パターンに一致し、否定パターンで除外されないファイルでのみ実行。

## Loading plugins from a shared configuration

When a configuration `extends` a shared configuration, plugin paths inside the shared configuration are resolved from the directory of the extending configuration. To load a plugin bundled with the shared configuration, set `resolutionKind` to `"config"`:

```json
{
  "plugins": [
    {
      "path": "./plugins/no-object-assign.grit",
      "resolutionKind": "config"
    }
  ]
}
```

```json
{
  "extends": ["./biome.shared.jsonc"]
}
```

The plugin path is resolved from the directory of `biome.shared.jsonc`. Globs in `includes` are still resolved from the directory of `biome.json`.

## Checking enabled plugins

`biome inspect plugins` lists the plugins enabled by the configuration and the files each plugin runs on. It also prints the rule names of GritQL plugins (used for suppression). `--path` narrows the output to the plugins that apply to a single file. To run only your own plugins, use `lint --only=plugin` or `check --only=plugin`.

## Suppressing diagnostics

As with built-in rules, you can suppress diagnostics with a `lint/plugin` suppression comment (see `analyzer/suppressions.md`). To suppress only a specific plugin, add its name: for GritQL, the file name without the `.grit` extension; for JavaScript, the exported rule name:

```js
// biome-ignore lint/plugin/no-object-assign: spread syntax is not available in this environment
const options = Object.assign({}, defaults, overrides);
```

Writing only `lint/plugin` suppresses all plugins.

## Notes

- Source: https://biomejs.dev/guides/plugins/ (biomejs/website commit 7e55b3de, release 2.6.10, fetched 2026-12-10). Successor to the old URL `/linter/plugins/` (as of commit 49293f2 / 2.5.15); covers JavaScript plugins in addition to GritQL
- Verified on 2.6.10: GritQL plugins (including `range()`) and JavaScript plugins (`ast()` / `grit()` queries, `--write` application of `createMutation` + `removeNode`) work as described above, and `lint --only=plugin` runs only your own plugins. `biome inspect plugins` lists JavaScript plugins by file name only and does not print rule names ("Biome doesn't run JavaScript plugins during inspection")
- The JavaScript plugin code examples on the official page have been checked against the 2.6.10 type definitions of `@biomejs/runtime/plugin`. Official examples that disagree with the type definitions (the nonexistent kind `JS_DEBUGGER`, and `JsDebuggerStatement`, which cannot be imported as a value) are recorded in the Notes of `reference/javascript-plugins.md`
- `severity` of `register_diagnostic()` is `"info"` / `"warn"`, and `registerDiagnostic()` in JavaScript takes `"information"` / `"warning"` (`"fatal"` is also accepted)

- Community plugins list: https://github.com/biomejs/website/blob/b83164e00b/src/content/plugins.yaml (retrieved 2026-12-23)

### 2.6.x での変更

Source: [`@biomejs/biome` CHANGELOG (tag 2.6.7 pin)](https://github.com/biomejs/biome/blob/%40biomejs/biome%402.6.7/packages/%40biomejs/biome/CHANGELOG.md). Each item has been checked against the CHANGELOG text. Section headings and PRs are given per item. Confirmed that the 2.6.10 type definitions of `@biomejs/runtime` have no `semantic` export, only the `{ semantic: true }` form of `grit` / `ast`.

- 2.6.2 (Minor Changes): the object-form plugin entry gained a `resolutionKind` option (`"config"` / `"project"`, `project` when omitted) ([#10711](https://github.com/biomejs/biome/pull/10711)). A Grit `range()` pattern can narrow syntax nodes by the range `start_line` / `start_column` / `end_line` / `end_column` ([#11713](https://github.com/biomejs/biome/pull/11713)). Named Grit rules, rule presets, and configuration can be distributed through a package with a manifest ([#11408](https://github.com/biomejs/biome/pull/11408), `guides/publish-packages.md`). `biome inspect plugins` can list resolved rules per plugin ([#11634](https://github.com/biomejs/biome/pull/11634))
- 2.6.2: プラグイン `includes` のグロブは、設定ファイルのあるディレクトリからの相対パスで照合される（`files.includes` / `overrides[].includes` と同じ。[#12264](https://github.com/biomejs/biome/pull/12264)）
- 2.6.7（Patch Changes）: JavaScript プラグインに `grit()` クエリが追加された（[#12952](https://github.com/biomejs/biome/pull/12952)）。構文 kind を `ast()` で列挙する代わりに GritQL パターンで `run()` に渡すノードを選べ、Grit クエリのプラグインも semantic model を要求できる
- 2.6.7（破壊的）: JavaScript プラグイン API の `semantic()` クエリ関数が削除された（[#13066](https://github.com/biomejs/biome/pull/13066)）。semantic model が必要なルールは `ast()` に `{ semantic: true }` を渡す（`grit()` も同じオプションを受け付ける）。`semantic()` を使う既存プラグインは書き換えが必要

## Related

- [JavaScript plugin API](../reference/javascript-plugins.md)
- [Publish packages](../guides/publish-packages.md)
- [GritQL reference](../reference/gritql.md)
- [GritQL plugin recipes](../recipes/gritql-plugins.md)
