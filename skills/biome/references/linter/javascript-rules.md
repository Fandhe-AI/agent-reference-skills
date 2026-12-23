# JavaScript/TypeScript ルール

Biome provides 741 rules in 8 groups for JS/TS (as of Biome 2.6.12; counted from the rows in the JavaScript section of the official rule list).

## Signature / Usage

このページはルール一覧のため関数シグネチャは無い。ルールは `biome.json` の `linter.rules.<group>.<rule>` で有効化・設定する:

```json
{
  "linter": {
    "rules": {
      "suspicious": { "noConsole": "warn" },
      "nursery": { "noFloatingPromises": "error" }
    }
  }
}
```

## Options / Props

### Category overview

| カテゴリ | ルール数 | 説明 |
|---------|---------|------|
| a11y (accessibility) | 37 | アクセシビリティ問題を防止 |
| complexity | 55 | Detect and simplify complex code |
| correctness | 77 | Detect incorrect or useless code |
| nursery | 330 | Experimental rules under development |
| performance | 15 | Performance optimization |
| security | 7 | Detect security risks |
| style | 104 | Keep a consistent style |
| suspicious | 116 | Detect suspicious patterns |

### a11y (accessibility) - Representative rules

- `noAccessKey` - accesskey 属性を禁止
- `noAriaHiddenOnFocusable` - フォーカス可能要素への aria-hidden を禁止
- `noAutofocus` - autofocus 属性を禁止
- `useAltText` - img などに代替テキストを必須化
- `useAnchorContent` - アンカー要素に内容を必須化
- `useButtonType` - button に type 属性を必須化
- `useHtmlLang` - html 要素に lang 属性を必須化
- `useValidAriaRole` - 有効な ARIA ロールを強制

### complexity - Representative rules

- `noBannedTypes` - 禁止された型の使用を検出
- `noCommaOperator` - カンマ演算子を禁止
- `noExcessiveCognitiveComplexity` - 認知的複雑度を制限
- `noForEach` - forEach より for...of を推奨
- `noStaticOnlyClass` - static メンバーのみのクラスを検出
- `noUselessTypeConstraint` - 無用な型制約を検出
- `useFlatMap` - map + flat より flatMap を推奨
- `useSimplifiedLogicExpression` - 論理式を単純化

### correctness - Representative rules

- `noConstAssign` - const の再代入を禁止
- `noConstructorReturn` - コンストラクター内の return を禁止
- `noGlobalObjectCalls` - グローバルオブジェクトの呼び出しを禁止
- `noInvalidBuiltinInstantiation` - 組み込みの不正な new / 呼び出しを禁止
- `noUndeclaredVariables` - 未宣言変数の使用を検出
- `noUnusedImports` - 未使用のインポートを検出
- `noUnusedVariables` - 未使用の変数を検出
- `useExhaustiveDependencies` - useEffect 依存配列の網羅性
- `useIsNan` - NaN 比較に isNaN() を強制

### performance - Representative rules

- `noBarrelFile` - バレルファイルを禁止
- `noReExportAll` - `export * from` を禁止
- `noDelete` - delete 演算子を禁止
- `useTopLevelRegex` - 正規表現をトップレベルで定義することを推奨

### security - Representative rules

- `noBlankTarget` - rel なしの `target="_blank"` を検出
- `noDangerouslySetInnerHtml` - dangerouslySetInnerHTML を禁止
- `noGlobalEval` - eval() を禁止
- `noScriptUrl` - `javascript:` URL を禁止
- `noSecrets` - 秘密情報らしき文字列を検出

### style - Representative rules

- `noDefaultExport` - デフォルトエクスポートを禁止
- `noEnum` - enum を禁止
- `noNonNullAssertion` - non-null アサーション (!) を禁止
- `useConst` - 再代入されない変数に const を強制
- `useExportType` - 型のみのエクスポートに export type を強制
- `useImportType` - 型のみのインポートに import type を強制
- `useNamingConvention` - 命名規則を強制
- `useTemplate` - 文字列連結よりテンプレートリテラルを推奨

### suspicious - Representative rules

- `noArrayIndexKey` - 配列インデックスを key に使うことを禁止
- `noConsole` - console を禁止
- `noDebugger` - debugger を禁止
- `noDoubleEquals` - == より === を強制
- `noExplicitAny` - any 型を禁止
- `noMisleadingInstantiator` - 紛らわしいコンストラクターを検出
- `noShadowRestrictedNames` - 組み込み名のシャドーイングを禁止
- `useAwait` - async 関数内の await を必須化

### nursery - Representative rules

- 開発中のルール。stable リリースでは明示的な opt-in が必要（`recommended` に含まれない）
- 330 rules in the 2.6.12 list. Representative examples (not exhaustive; for the full list see the `nursery` table in the official rule list):
  - 型認識: `noFloatingPromises` / `noMisusedPromises` / `useExhaustiveSwitchCases` / `useStrictBooleanExpressions` / `useAwaitThenable` / `useNullishCoalescing` / `noUnsafeTypeAssertion`
  - 汎用: `noReturnInFinally` / `noXorAsExponentiation` / `noImpliedEval` / `useExplicitReturnType`
  - React: `useReactCompiler` / `useReactFunctionComponentDefinition` / `noReactDirectStateMutation`
  - Tailwind: `noTailwindArbitraryValue` / `noTailwindRawColors` / `useTailwindSortedClasses` / `useTailwindShorthandClasses`
  - Svelte / Astro: `noSvelteExportLet` / `noAstroSetHtmlDirective`
  - Vue (greatly increased in 2.6): `noVueMixin` / `useVueDefineOptions` / `useVueTypedProps`, etc. (many `noVue*` / `useVue*` rules)
  - Convex: `noConvexCollectInQuery` / `useConvexArgsValidator`, etc.
  - TanStack Query: `useTanstackQueryExhaustiveDependencies` / `noTanstackQueryVoidQueryFn`, etc.
  - Testing (Jest / Vitest family): `useExpectToHaveLength` / `useSpyOn` / `noTestGlobals`, etc.
  - General-purpose examples added in 2.6.x: `noSyncMethods` / `useObjectFromEntries` / `useWhileLoopCondition` / `useCatchErrorName` / `noUselessAwait` / `noConstantComparisons` / `noErasingOperation`
  - Added in 2.6.11: `noUnsafeMemberAccess` / `useAwaitInsteadOfThen` / `useConsistentGenericConstructors` / `usePromiseParamNames` / `useRegexIgnoreCase` / `useSetHas`
  - Added in 2.6.12: `noArrayReverse` / `noDeclarationsBeforeEarlyExit` / `noDuplicateLogicalOperands` / `noExcessiveNestedCalls` / `noMisleadingLineBreaks` / `noMismatchedAccessorTypes` / `noMismatchedArraySpreadFallback` / `noSolidEarlyReturn` / `useAsyncPromiseFunction` / `useFormMethod` / `usePlaywrightWebFirstAssertions` / `useSvgViewBox` / `useVueExpose`

## Notes

- Source: https://biomejs.dev/linter/rules/ (biomejs/website commit b83164e00b, retrieved 2026-12-23)
- The old URL (`/linter/javascript/rules/`) redirects to `/linter/rules/#javascript` on the new site. The site was reorganized in 2.6: all rules are on a single page `/linter/rules/` (language > group tables), and individual rules are at `/linter/rules/<kebab>/javascript/`
- Basis for the rule counts: counted the rows of the JavaScript section of the list by group (a11y 37 / complexity 55 / correctness 77 / nursery 330 / performance 15 / security 7 / style 104 / suspicious 116, total 741). The individual pages `rules/*/javascript.mdx` also number 741. The 2.6.12 `configuration_schema.json` holds rule names per group as a union across all languages (excluding `preset`), so it does not match the JS-only counts, but it does match the all-language union in the list (a11y 38 / complexity 57 / correctness 112 / nursery 417 / performance 16 / security 7 / style 117 / suspicious 139)
- In 2.5.0, 73 nursery rules were promoted to stable groups (correctness / suspicious / style / complexity / performance / security / a11y)
- 配置の訂正: `useAnchorContent` は a11y、`noCommaOperator` は complexity に属する（security / style ではない）
- `noInvalidNewBuiltin` は 2.0.0 で削除された（非推奨ルールの一括削除）。`noInvalidBuiltinInstantiation` は correctness に属する
- Update to 2.6.12 (changes since 2.6.10; rule list diff and [`@biomejs/biome` CHANGELOG](https://github.com/biomejs/biome/blob/%40biomejs/biome%402.6.12/packages/%40biomejs/biome/CHANGELOG.md), tag 2.6.12):
  - 19 rules were added to nursery (6 in 2.6.11, 13 in 2.6.12) and 1 was removed (330 = 312 + 19 - 1). No rule was promoted to a stable group
  - `noArrayForEach` was removed in favor of `noForEach` (complexity). Run `biome migrate --write` to replace it in the configuration (2.6.12, [#13766](https://github.com/biomejs/biome/pull/13766))
  - The fix of `useShorthandFunctionType` changed from safe to unsafe, because converting an interface with a call signature into a `type` alias breaks declaration merging and module/global augmentations (2.6.12, [#13724](https://github.com/biomejs/biome/pull/13724))
  - `noAutofocus` now allows `autofocus` on `<dialog>` elements and elements with a `popover` attribute (2.6.12, [#13805](https://github.com/biomejs/biome/pull/13805)). The JavaScript rule page does not list this exception in its description
  - With Full Support enabled, `useConst` in Svelte components reports `let` declarations that neither the script nor the template reassigns; it ignores declarations initialized with `$props()`, `$derived()` or `$derived.by()` in `.svelte.js` / `.svelte.ts` files (2.6.12, [#13637](https://github.com/biomejs/biome/pull/13637))
  - `noUndeclaredVariables` now reports a `$store` reference in `<script module>` and in `.svelte.js` / `.svelte.ts` files (2.6.12, [#13637](https://github.com/biomejs/biome/pull/13637))
  - `useRegexIgnoreCase`: the CHANGELOG (2.6.11, [#13606](https://github.com/biomejs/biome/pull/13606)) says "The rule is recommended", but the official rule list and rule page do not mark it as recommended
- Update to 2.6.10 (differences from the old page = the official list as of 2.5.15; confirmed from the official page diff):
  - Group moves: 49 rules moved from nursery to stable groups (complexity 6 / correctness 10 / performance 1 / security 1 / style 17 / suspicious 14). Examples: `useRegexpTest` / `useArraySome` (complexity); `noVueRefAsOperand` / `noPlaywrightMissingAwait` / `useReactAsyncServerFunction` (correctness); `noPlaywrightWaitForTimeout` / `noDrizzleDeleteWithoutWhere` / `noDrizzleUpdateWithoutWhere` (suspicious); `useDomNodeTextContent` (performance); `useIframeSandbox` (security); `useUnicodeRegex` / `useImportsFirst` (style)
  - 255 rules were added to nursery (312 = 107 - 49 - 1 + 255), and no new rules were added to the stable groups
  - `useSortedClasses`, which was in the old list, is not in the 2.6.10 list. Tailwind class sorting is `useTailwindSortedClasses` (nursery; the rule page's "available since" is `v1.6.0`). The history of the rename itself is not confirmed by the official docs
  - `useWhile` now also reports `for (;;)` loops and fixes them to `while (true)` (2.6.7 Patch Changes, [#12788](https://github.com/biomejs/biome/pull/12788). Source: [`@biomejs/biome` CHANGELOG (tag 2.6.7 pinned)](https://github.com/biomejs/biome/blob/%40biomejs/biome%402.6.7/packages/%40biomejs/biome/CHANGELOG.md))
  - nursery's `useWhileLoopCondition` reports `while (true)` / `for (;;)` loops whose body starts with an `if` containing only a bare `break`, and moves its condition into the `while` statement (2.6.4, [#12472](https://github.com/biomejs/biome/pull/12472))

## Related

- [introduction.md](./introduction.md)
- [domains.md](./domains.md)
- [javascript-sources.md](./javascript-sources.md)
