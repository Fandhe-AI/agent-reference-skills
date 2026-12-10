# JavaScript/TypeScript ルールのソース

## Signature / Usage

Biome ルールと外部ルールの対応関係（Biome 2.6.10 の公式 Rule sources）。下の表は代表的な対応のみで、全件は公式ページの該当ソースの表を参照する。ルールは `biome.json` の `linter.rules` で有効化する。以下は公式ルールページの "How to configure" から:

```json title="biome.json"
{
	"linter": {
		"rules": {
			"suspicious": {
				"noConsole": "error"
			}
		}
	}
}
```

## Options / Props

### Biome 独自ルール

44 個の独自ルール（公式の Biome exclusive rules のうち JavaScript 向けのリンクを持つもの）。例: `noAccumulatingSpread`, `noEnum`, `noConstEnum`, `noBunModules`, `useReactCompiler`, `useTopLevelRegex`

### 他ソースからのルール

JavaScript 向けのリンクを持つ対応が 938 件、49 ソース（件数）: @convex-dev/eslint-plugin 11, @e18e/eslint-plugin 7, @eslint-react/eslint-plugin 24, @html-eslint/eslint-plugin 15, @mysticatea/eslint-plugin 2, @next/eslint-plugin-next 12, @react-native/eslint-plugin 2, @shadcn/lint 5, @stylistic/eslint-plugin 2, @tanstack/eslint-plugin-query 8, @vitest/eslint-plugin 27, Clippy 18, Deno Lint 12, ESLint 188, Oxlint 17, eslint-plugin-astro 39, eslint-plugin-barrel-files 3, eslint-plugin-better-tailwindcss 8, eslint-plugin-drizzle 2, eslint-plugin-import 19, eslint-plugin-import-access 1, eslint-plugin-jest 28, eslint-plugin-jsdoc 1, eslint-plugin-jsx-a11y 37, eslint-plugin-n 8, eslint-plugin-no-secrets 1, eslint-plugin-playwright 28, eslint-plugin-promise 2, eslint-plugin-qwik 10, eslint-plugin-react 29, eslint-plugin-react-dom 9, eslint-plugin-react-hooks 4, eslint-plugin-react-jsx 4, eslint-plugin-react-naming-convention 3, eslint-plugin-react-native 4, eslint-plugin-react-prefer-function-component 2, eslint-plugin-react-refresh 1, eslint-plugin-react-rsc 1, eslint-plugin-react-x 7, eslint-plugin-regexp 2, eslint-plugin-solid 4, eslint-plugin-sonarjs 4, eslint-plugin-svelte 16, eslint-plugin-tailwindcss 4, eslint-plugin-turbo 1, eslint-plugin-unicorn 111, eslint-plugin-unused-imports 2, eslint-plugin-vue 95, typescript-eslint 98。

### ESLint 対応

| Biome ルール | ESLint ルール |
|-------------|-------------|
| noDoubleEquals | eqeqeq |
| noDebugger | no-debugger |
| noConsole | no-console |
| noUnusedVariables | no-unused-vars |
| useConst | prefer-const |
| useTemplate | prefer-template |
| noVar | no-var |

### typescript-eslint 対応

| Biome ルール | typescript-eslint ルール |
|-------------|------------------------|
| useExplicitReturnType (inspired) | explicit-function-return-type |
| useExplicitType (inspired) | explicit-module-boundary-types |
| noExplicitAny | no-explicit-any |
| noFloatingPromises | no-floating-promises |
| noMisusedPromises | no-misused-promises |
| useNamingConvention (inspired) | naming-convention |

### eslint-plugin-react 対応

| Biome ルール | plugin-react ルール |
|-------------|-------------------|
| useButtonType | button-has-type |
| useJsxKeyInIterable | jsx-key |
| useFragmentSyntax | jsx-fragments |
| noRestrictedElements | forbid-elements |

### eslint-plugin-jsx-a11y 対応

| Biome ルール | jsx-a11y ルール |
|-------------|----------------|
| useAltText | alt-text |
| useValidAriaRole | aria-role |
| noAccessKey | no-access-key |

### eslint-plugin-unicorn 対応

| Biome ルール | unicorn ルール |
|-------------|---------------|
| useDateNow | prefer-date-now |
| useForOf | no-for-loop |
| useGlobalThis | prefer-global-this |

### その他のソース（代表）

| Biome ルール | ソース |
|-------------|-------|
| noRestrictedDependencies | @e18e/eslint-plugin `ban-dependencies` |
| noComponentHookFactories | @eslint-react `component-hook-factories` |
| useExpect | @vitest/eslint-plugin `expect-expect` / eslint-plugin-playwright `expect-expect` |
| noDrizzleDeleteWithoutWhere | eslint-plugin-drizzle `enforce-delete-with-where` |
| noPlaywrightWaitForTimeout | eslint-plugin-playwright `no-wait-for-timeout` |
| noReturnInFinally (inspired) | eslint-plugin-promise `no-return-in-finally` |
| noUselessRegexBackrefs | eslint-plugin-regexp `no-useless-backreference` |
| useWhile (inspired) | eslint-plugin-sonarjs `prefer-while` |
| noUndeclaredEnvVars | eslint-plugin-turbo `no-undeclared-env-vars` |
| noVueRefAsOperand | eslint-plugin-vue `no-ref-as-operand` |
| noNoninteractiveElementToInteractiveRole | eslint-plugin-jsx-a11y `no-noninteractive-element-to-interactive-role` |
| useMaxParams | Clippy `too_many_arguments` |
| noProcessGlobal | Deno Lint `no-process-global` |

### Deno Lint 対応

| Deno Lint ルール | Biome ルール |
|---|---|
| adjacent-overload-signatures | useAdjacentOverloadSignatures |
| eqeqeq | noDoubleEquals |
| jsx-button-has-type | useButtonType |
| no-console | noConsole |
| no-debugger | noDebugger |
| no-irregular-whitespace | noIrregularWhitespace |
| no-octal | noOctal |
| no-process-global | noProcessGlobal |
| no-sparse-arrays | noSparseArray |
| no-unused-vars | noUnusedVariables |
| no-var | noVar |
| prefer-const | useConst |

## Notes

- Source: https://biomejs.dev/linter/rules/#rule-sources (biomejs/website commit 7e55b3de, 取得 2026-12-10)。旧 URL（`/linter/javascript/sources/`）は新サイトで `/linter/rules/#javascript` 系にリダイレクトされる。2.6 の公式ページは全言語共通の 1 表（ソース別、Biome ルール側のリンクは `/linter/rules/<kebab>/<lang>/`）
- 一部の Biome ルールは元のルールと比べてオプションを持たない場合がある
- (inspired) 表記のルールは元ルールから着想を得たもので、挙動が完全一致しない
- 上の ESLint / typescript-eslint / eslint-plugin-react / eslint-plugin-jsx-a11y / eslint-plugin-unicorn の代表行と「その他のソース」表の行は、2.6.10 の Rule sources 表と照合済み（`(inspired)` の有無も一致）
- 訂正: 旧ページは `noDelete` と `useStrictMode` を Biome 独自ルールの例としていたが、2.6.10 の表では `noDelete` は ESLint `no-delete-var`、`useStrictMode` は ESLint `strict`（inspired）に対応する
- 2.6 で新しく表に現れたソース: `@convex-dev/eslint-plugin`（11）/ `@tanstack/eslint-plugin-query`（8）/ Oxlint（17）。Deno Lint は 1 件（`no-process-global`）から 12 件に増えた（`no-console` / `no-debugger` / `eqeqeq` など。上の「Deno Lint 対応」表）
- HTML / Vue / Svelte / Astro 向けのルールページにも同じソースが付くが、`(inspired)` の有無は言語ごとに異なる（例: jsx-a11y は JavaScript では同等、HTML では inspired）。言語別の対応は [html-sources.md](./html-sources.md) など

## Related

- [javascript-rules.md](./javascript-rules.md)
- [css-sources.md](./css-sources.md)
- [html-sources.md](./html-sources.md)
- [json-sources.md](./json-sources.md)
- [graphql-sources.md](./graphql-sources.md)
- [markdown-sources.md](./markdown-sources.md)
- [yaml-sources.md](./yaml-sources.md)
