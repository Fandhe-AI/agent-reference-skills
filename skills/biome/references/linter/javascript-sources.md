# JavaScript/TypeScript ルールのソース

## Signature / Usage

Mapping between Biome rules and external rules (official Rule sources for Biome 2.6.12). The tables below list representative mappings only; for the full list see the source tables on the official page. Rules are enabled in `linter.rules` of `biome.json`. The following is from "How to configure" on the official rule page:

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

### Biome exclusive rules

43 exclusive rules (those among the official Biome exclusive rules that have a JavaScript link). Examples: `noAccumulatingSpread`, `noEnum`, `noConstEnum`, `noBunModules`, `useReactCompiler`, `useTopLevelRegex`

### Rules from other sources

960 mappings with a JavaScript link, from 49 sources (counts): @convex-dev/eslint-plugin 11, @e18e/eslint-plugin 7, @eslint-react/eslint-plugin 24, @html-eslint/eslint-plugin 17, @mysticatea/eslint-plugin 2, @next/eslint-plugin-next 12, @react-native/eslint-plugin 2, @shadcn/lint 5, @stylistic/eslint-plugin 2, @tanstack/eslint-plugin-query 8, @vitest/eslint-plugin 27, Clippy 18, Deno Lint 12, ESLint 189, Oxlint 17, eslint-plugin-astro 39, eslint-plugin-barrel-files 3, eslint-plugin-better-tailwindcss 8, eslint-plugin-drizzle 2, eslint-plugin-import 19, eslint-plugin-import-access 1, eslint-plugin-jest 28, eslint-plugin-jsdoc 1, eslint-plugin-jsx-a11y 37, eslint-plugin-n 8, eslint-plugin-no-secrets 1, eslint-plugin-playwright 29, eslint-plugin-promise 4, eslint-plugin-qwik 10, eslint-plugin-react 29, eslint-plugin-react-dom 9, eslint-plugin-react-hooks 4, eslint-plugin-react-jsx 4, eslint-plugin-react-naming-convention 3, eslint-plugin-react-native 4, eslint-plugin-react-prefer-function-component 2, eslint-plugin-react-refresh 1, eslint-plugin-react-rsc 1, eslint-plugin-react-x 7, eslint-plugin-regexp 3, eslint-plugin-solid 5, eslint-plugin-sonarjs 4, eslint-plugin-svelte 16, eslint-plugin-tailwindcss 4, eslint-plugin-turbo 1, eslint-plugin-unicorn 119, eslint-plugin-unused-imports 2, eslint-plugin-vue 96, typescript-eslint 103.

### ESLint mapping

| Biome ルール | ESLint ルール |
|-------------|-------------|
| noDoubleEquals | eqeqeq |
| noDebugger | no-debugger |
| noConsole | no-console |
| noUnusedVariables | no-unused-vars |
| useConst | prefer-const |
| useTemplate | prefer-template |
| noVar | no-var |

### typescript-eslint mapping

| Biome ルール | typescript-eslint ルール |
|-------------|------------------------|
| useExplicitReturnType (inspired) | explicit-function-return-type |
| useExplicitType (inspired) | explicit-module-boundary-types |
| noExplicitAny | no-explicit-any |
| noFloatingPromises | no-floating-promises |
| noMisusedPromises | no-misused-promises |
| useNamingConvention (inspired) | naming-convention |

### eslint-plugin-react mapping

| Biome ルール | plugin-react ルール |
|-------------|-------------------|
| useButtonType | button-has-type |
| useJsxKeyInIterable | jsx-key |
| useFragmentSyntax | jsx-fragments |
| noRestrictedElements | forbid-elements |

### eslint-plugin-jsx-a11y mapping

| Biome ルール | jsx-a11y ルール |
|-------------|----------------|
| useAltText | alt-text |
| useValidAriaRole | aria-role |
| noAccessKey | no-access-key |

### eslint-plugin-unicorn mapping

| Biome ルール | unicorn ルール |
|-------------|---------------|
| useDateNow | prefer-date-now |
| useForOf | no-for-loop |
| useGlobalThis | prefer-global-this |

### Other sources (representative)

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

### Deno Lint mapping

| Deno Lint rule | Biome rule |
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

- Source: https://biomejs.dev/linter/rules/#rule-sources (biomejs/website commit b83164e00b, retrieved 2026-12-23). The old URL (`/linter/javascript/sources/`) redirects to `/linter/rules/#javascript` on the new site. The 2.6 official page is a single table shared by all languages (by source; links on the Biome rule side are `/linter/rules/<kebab>/<lang>/`)
- 一部の Biome ルールは元のルールと比べてオプションを持たない場合がある
- (inspired) 表記のルールは元ルールから着想を得たもので、挙動が完全一致しない
- The representative rows for ESLint / typescript-eslint / eslint-plugin-react / eslint-plugin-jsx-a11y / eslint-plugin-unicorn above and the rows of the "Other sources" table were checked against the 2.6.12 Rule sources table (the presence of `(inspired)` also matches)
- Correction: the old page listed `noDelete` and `useStrictMode` as examples of Biome exclusive rules, but in the 2.6.12 table `noDelete` maps to ESLint `no-delete-var` and `useStrictMode` maps to ESLint `strict` (inspired)
- Sources newly appearing in the table in 2.6: `@convex-dev/eslint-plugin` (11) / `@tanstack/eslint-plugin-query` (8) / Oxlint (17). Deno Lint grew from 1 entry (`no-process-global`) to 12 (`no-console` / `no-debugger` / `eqeqeq`, etc.; see the "Deno Lint mapping" table above)
- The same sources are attached to rule pages for HTML / Vue / Svelte / Astro, but the presence of `(inspired)` differs by language (e.g. jsx-a11y is equivalent in JavaScript and inspired in HTML). For per-language mappings see [html-sources.md](./html-sources.md) and others
- Changes in 2.6.11 / 2.6.12: 22 more mappings in total (938 to 960). `unicorn/no-for-each` and `unicorn/no-array-for-each` both map to `noForEach` (inspired), following the removal of `noArrayForEach`. `noUselessContinue` now has a source (`unicorn/no-useless-continue`), so it left the exclusive list (44 to 43)

## Related

- [javascript-rules.md](./javascript-rules.md)
- [css-sources.md](./css-sources.md)
- [html-sources.md](./html-sources.md)
- [json-sources.md](./json-sources.md)
- [graphql-sources.md](./graphql-sources.md)
- [markdown-sources.md](./markdown-sources.md)
- [yaml-sources.md](./yaml-sources.md)
