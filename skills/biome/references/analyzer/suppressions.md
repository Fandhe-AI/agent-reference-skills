# 抑制（Suppressions）

Source: https://biomejs.dev/guides/suppressions

## 概要

When Biome is wrong, or you have a legitimate reason to break a rule, use a suppression comment to make it ignore specific code and to record the reason. To disable a rule everywhere, disable it in the configuration (`linter/introduction.md`). Suppressions are for exceptions. The suppression engine is shared by the linter, assist, and the formatter.

## 抑制コメントの構文

```
// biome-ignore <category>[/<group>[/<rule>]]: <reason>
```

Three elements:

1. `biome-ignore` — sets the scope (next line / whole file / range)
2. What to ignore (e.g. `lint/suspicious/noDebugger`)
3. The reason (after the colon; required)

Write the comment in each language's syntax (`/* biome-ignore ... */` for CSS, `<!-- biome-ignore ... -->` for HTML).

## 3つの抑制パターン

### 1. インライン抑制（次行限定）

```javascript
// biome-ignore lint/suspicious/noDebugger: needed to debug the payment flow
debugger;  // 抑制される
debugger;  // 抑制されない
```

### 2. ファイルレベル抑制（`biome-ignore-all`）

Place at the very top of the file (for generated code). Applies to the whole file.

```javascript
// biome-ignore-all lint/suspicious/noDebugger: this file is generated
debugger;  // 抑制される
debugger;  // 抑制される
```

If placed anywhere other than the top, it is reported as unused (`suppression/unused` diagnostic).

### 3. 範囲抑制（`biome-ignore-start` / `biome-ignore-end`）

```javascript
// biome-ignore-start lint/suspicious/noDoubleEquals: legacy comparison logic
a == b;  // 抑制される
c == d;  // 抑制される
// biome-ignore-end lint/suspicious/noDoubleEquals: legacy comparison logic
e == f;  // not suppressed
```

Each `start` requires a matching `end`. Ranges for different rules can overlap.

## What to ignore

Append a group and rule name, separated by slashes, to the category (`lint` / `assist` / `syntax` / `format`) to be more specific. Use the most specific form you can. If unsure, copy the diagnostic category shown on the rule's documentation page or in the diagnostic.

| Comment | What is ignored |
| --- | --- |
| `biome-ignore lint: <reason>` | All lint rules |
| `biome-ignore lint/suspicious: <reason>` | All rules in the `suspicious` group |
| `biome-ignore lint/suspicious/noDebugger: <reason>` | `noDebugger` only |
| `biome-ignore assist/source/useSortedKeys: <reason>` | Only the assist action `useSortedKeys` |
| `biome-ignore format: <reason>` | The formatter |
| `biome-ignore syntax: <reason>` | Syntax diagnostics |
| `biome-ignore lint/plugin: <reason>` | All plugins |
| `biome-ignore lint/plugin/myPlugin: <reason>` | Only the GritQL plugin `myPlugin.grit` (the name is the file name without the `.grit` extension) |
| `biome-ignore lint/plugin/myRule: <reason>` | Only the rule `myRule` exported by a JavaScript plugin |

Plugin diagnostics can also be suppressed at top level (`biome-ignore-all`) and by range (`biome-ignore-start` / `biome-ignore-end`).

```javascript
// biome-ignore lint/plugin/preferObjectSpread: reason
Object.assign({}, foo);

// biome-ignore lint/plugin: reason
Object.assign({}, foo);
```

### Rule values

Some rules let you ignore a single value by specifying it in parentheses (check the rule's documentation page for support): `biome-ignore lint/style/useNamingConvention(foo): reason`; `lint/correctness/useExhaustiveDependencies(user)` ignores only the `user` dependency.

## Suppressing from the editor

When the editor shows a Biome diagnostic, its quick fixes include actions that insert a suppression comment (next line / whole file). To hide them, turn off `source.suppressRule.inline.biome` for next-line suppression and `source.suppressRule.topLevel.biome` for whole-file suppression.

## Suppressing all existing violations

When adopting Biome in an existing project or enabling a new rule produces a large number of diagnostics, you can suppress all current violations and fix them over time:

```bash
biome lint --suppress --reason="TODO: fix after adopting Biome"
```

A `biome-ignore` comment with a reason is added above each violation. New code is checked as usual, and searching for the reason finds the remaining ones.

## Cleaning up unused suppressions

When a suppression comment no longer hides anything (for example the code was fixed), Biome reports it as unused. Remove the comment.

## Notes

- In 2.6 the official `/analyzer/suppressions` moved to `/guides/suppressions` and the page structure changed (this skill keeps the directory name `analyzer/`). The "What to ignore" table and the editor and `--suppress` sections were added
- `lint --suppress --reason` exists in the 2.6.10 CLI (`reference/cli.md`)
- Source: https://biomejs.dev/guides/suppressions/ (website commit 7e55b3de, 2.6.10, retrieved 2026-12-10)
