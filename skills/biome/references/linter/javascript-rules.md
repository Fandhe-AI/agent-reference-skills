# JavaScript/TypeScript ルール

Biome は JS/TS 向けに 8 グループ・723 ルールを提供する（Biome 2.6.10 時点。公式ルール一覧の JavaScript 節の行数）。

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

### カテゴリ概要

| カテゴリ | ルール数 | 説明 |
|---------|---------|------|
| a11y (accessibility) | 37 | アクセシビリティ問題を防止 |
| complexity | 55 | 複雑なコードを検出・単純化 |
| correctness | 77 | 不正確または無用なコードを検出 |
| nursery | 312 | 開発中の実験的ルール |
| performance | 15 | パフォーマンス最適化 |
| security | 7 | セキュリティリスクを検出 |
| style | 104 | 一貫したスタイルを維持 |
| suspicious | 116 | 疑わしいパターンを検出 |

### a11y (accessibility) - 代表的なルール

- `noAccessKey` - accesskey 属性を禁止
- `noAriaHiddenOnFocusable` - フォーカス可能要素への aria-hidden を禁止
- `noAutofocus` - autofocus 属性を禁止
- `useAltText` - img などに代替テキストを必須化
- `useAnchorContent` - アンカー要素に内容を必須化
- `useButtonType` - button に type 属性を必須化
- `useHtmlLang` - html 要素に lang 属性を必須化
- `useValidAriaRole` - 有効な ARIA ロールを強制

### complexity - 代表的なルール

- `noBannedTypes` - 禁止された型の使用を検出
- `noCommaOperator` - カンマ演算子を禁止
- `noExcessiveCognitiveComplexity` - 認知的複雑度を制限
- `noForEach` - forEach より for...of を推奨
- `noStaticOnlyClass` - static メンバーのみのクラスを検出
- `noUselessTypeConstraint` - 無用な型制約を検出
- `useFlatMap` - map + flat より flatMap を推奨
- `useSimplifiedLogicExpression` - 論理式を単純化

### correctness - 代表的なルール

- `noConstAssign` - const の再代入を禁止
- `noConstructorReturn` - コンストラクター内の return を禁止
- `noGlobalObjectCalls` - グローバルオブジェクトの呼び出しを禁止
- `noInvalidBuiltinInstantiation` - 組み込みの不正な new / 呼び出しを禁止
- `noUndeclaredVariables` - 未宣言変数の使用を検出
- `noUnusedImports` - 未使用のインポートを検出
- `noUnusedVariables` - 未使用の変数を検出
- `useExhaustiveDependencies` - useEffect 依存配列の網羅性
- `useIsNan` - NaN 比較に isNaN() を強制

### performance - 代表的なルール

- `noBarrelFile` - バレルファイルを禁止
- `noReExportAll` - `export * from` を禁止
- `noDelete` - delete 演算子を禁止
- `useTopLevelRegex` - 正規表現をトップレベルで定義することを推奨

### security - 代表的なルール

- `noBlankTarget` - rel なしの `target="_blank"` を検出
- `noDangerouslySetInnerHtml` - dangerouslySetInnerHTML を禁止
- `noGlobalEval` - eval() を禁止
- `noScriptUrl` - `javascript:` URL を禁止
- `noSecrets` - 秘密情報らしき文字列を検出

### style - 代表的なルール

- `noDefaultExport` - デフォルトエクスポートを禁止
- `noEnum` - enum を禁止
- `noNonNullAssertion` - non-null アサーション (!) を禁止
- `useConst` - 再代入されない変数に const を強制
- `useExportType` - 型のみのエクスポートに export type を強制
- `useImportType` - 型のみのインポートに import type を強制
- `useNamingConvention` - 命名規則を強制
- `useTemplate` - 文字列連結よりテンプレートリテラルを推奨

### suspicious - 代表的なルール

- `noArrayIndexKey` - 配列インデックスを key に使うことを禁止
- `noConsole` - console を禁止
- `noDebugger` - debugger を禁止
- `noDoubleEquals` - == より === を強制
- `noExplicitAny` - any 型を禁止
- `noMisleadingInstantiator` - 紛らわしいコンストラクターを検出
- `noShadowRestrictedNames` - 組み込み名のシャドーイングを禁止
- `useAwait` - async 関数内の await を必須化

### nursery - 代表的なルール

- 開発中のルール。stable リリースでは明示的な opt-in が必要（`recommended` に含まれない）
- 2.6.10 の一覧で 312 ルール。代表例（全件列挙ではない。全件は公式ルール一覧の `nursery` 表）:
  - 型認識: `noFloatingPromises` / `noMisusedPromises` / `useExhaustiveSwitchCases` / `useStrictBooleanExpressions` / `useAwaitThenable` / `useNullishCoalescing` / `noUnsafeTypeAssertion`
  - 汎用: `noReturnInFinally` / `noXorAsExponentiation` / `noImpliedEval` / `useExplicitReturnType`
  - React: `useReactCompiler` / `useReactFunctionComponentDefinition` / `noReactDirectStateMutation`
  - Tailwind: `noTailwindArbitraryValue` / `noTailwindRawColors` / `useTailwindSortedClasses` / `useTailwindShorthandClasses`
  - Svelte / Astro: `noSvelteExportLet` / `noAstroSetHtmlDirective`
  - Vue（2.6 で大幅に増加）: `noVueMixin` / `useVueDefineOptions` / `useVueTypedProps` など（`noVue*` / `useVue*` が多数）
  - Convex: `noConvexCollectInQuery` / `useConvexArgsValidator` など
  - TanStack Query: `useTanstackQueryExhaustiveDependencies` / `noTanstackQueryVoidQueryFn` など
  - テスト（Jest / Vitest 系）: `useExpectToHaveLength` / `useSpyOn` / `noTestGlobals` など
  - 2.6.x で追加された汎用の例: `noArrayForEach` / `noSyncMethods` / `useObjectFromEntries` / `useWhileLoopCondition` / `useCatchErrorName` / `noUselessAwait` / `noConstantComparisons` / `noErasingOperation`

## Notes

- Source: https://biomejs.dev/linter/rules/ (biomejs/website commit 7e55b3de, 取得 2026-12-10)
- 旧 URL（`/linter/javascript/rules/`）は新サイトで `/linter/rules/#javascript` にリダイレクトされる。2.6 でサイトが再編され、全ルールは単一ページ `/linter/rules/`（言語 > グループ表）、個別ルールは `/linter/rules/<kebab>/javascript/` になった
- ルール数の根拠: 一覧の JavaScript 節の行数をグループ別に数えた（a11y 37 / complexity 55 / correctness 77 / nursery 312 / performance 15 / security 7 / style 104 / suspicious 116、合計 723）。個別ページ `rules/*/javascript.mdx` も 723 件。2.6.10 の `configuration_schema.json` はグループ別にルール名の和集合（全言語共通、`preset` を除く）で持つため JS 単独の数とは一致しないが、一覧の全言語の和集合（a11y 38 / complexity 57 / correctness 112 / nursery 394 / performance 16 / security 7 / style 117 / suspicious 139）とは一致した
- 2.5.0 で nursery の 73 ルールが stable グループ（correctness / suspicious / style / complexity / performance / security / a11y）へ昇格した
- 配置の訂正: `useAnchorContent` は a11y、`noCommaOperator` は complexity に属する（security / style ではない）
- `noInvalidNewBuiltin` は 2.0.0 で削除された（非推奨ルールの一括削除）。`noInvalidBuiltinInstantiation` は correctness に属する
- 2.6.10 追従（旧ページ = 2.5.15 時点の公式一覧との差分。公式ページの diff で確認）:
  - グループ移動: 49 ルールが nursery から stable グループへ移った（complexity 6 / correctness 10 / performance 1 / security 1 / style 17 / suspicious 14）。例: `useRegexpTest` / `useArraySome`（complexity）、`noVueRefAsOperand` / `noPlaywrightMissingAwait` / `useReactAsyncServerFunction`（correctness）、`noPlaywrightWaitForTimeout` / `noDrizzleDeleteWithoutWhere` / `noDrizzleUpdateWithoutWhere`（suspicious）、`useDomNodeTextContent`（performance）、`useIframeSandbox`（security）、`useUnicodeRegex` / `useImportsFirst`（style）
  - nursery に 255 ルールが追加され（312 = 107 - 49 - 1 + 255）、stable グループへの新規追加は無い
  - 旧一覧にあった `useSortedClasses` は 2.6.10 の一覧に無い。Tailwind のクラス並び替えは `useTailwindSortedClasses`（nursery。ルールページの "available since" は `v1.6.0`）。改名の経緯そのものは公式未確認
  - `useWhile` は `for (;;)` ループも報告し `while (true)` へ修正するようになった（2.6.7 Patch Changes, [#12788](https://github.com/biomejs/biome/pull/12788)。出典: [`@biomejs/biome` CHANGELOG（タグ 2.6.7 pin）](https://github.com/biomejs/biome/blob/%40biomejs/biome%402.6.7/packages/%40biomejs/biome/CHANGELOG.md))
  - nursery の `useWhileLoopCondition` は、`while (true)` / `for (;;)` のうち先頭が単独 `break` のみの `if` で始まるループを報告し、その条件を `while` 文へ移す（2.6.4, [#12472](https://github.com/biomejs/biome/pull/12472)）

## Related

- [introduction.md](./introduction.md)
- [domains.md](./domains.md)
- [javascript-sources.md](./javascript-sources.md)
