# CSS ルール

## Signature / Usage

ルールは `biome.json` の `linter.rules.<group>.<rule>` で有効化する。以下は公式ルールページの "How to configure" から（`useBaseline` は suspicious グループ）:

```json title="biome.json"
{
	"linter": {
		"rules": {
			"suspicious": {
				"useBaseline": "error"
			}
		}
	}
}
```

## Options / Props

### カテゴリ別ルール数

| グループ | ルール数 |
|---------|---------|
| a11y | 1 |
| complexity | 2 |
| correctness | 12 |
| nursery | 18 |
| style | 4 |
| suspicious | 15 |
| 合計 | 52 |

### a11y（アクセシビリティ）

| ルール | 推奨 | 説明 |
|-------|------|------|
| useGenericFontNames | ○ | font-family にジェネリックファミリーキーワードを必須 |

### complexity

| ルール | 推奨 | 説明 |
|-------|------|------|
| noExcessiveSelectorClasses | — | セレクタ内のクラス数を制限 |
| noImportantStyles | ○ | `!important` の使用禁止 |

### correctness

| ルール | 推奨 | 説明 |
|-------|------|------|
| noInvalidDirectionInLinearGradient | ○ | linear-gradient の無効な方向を検出 |
| noInvalidGridAreas | ○ | 無効な grid-template-areas を検出 |
| noInvalidPositionAtImportRule | ○ | @import の無効な位置を検出 |
| noMissingVarFunction | ○ | CSS カスタムプロパティに var() 関数の欠落を検出 |
| noUnknownFunction | ○ | 不明な CSS 関数を検出 |
| noUnknownMediaFeatureName | ○ | 不明なメディア機能名を検出 |
| noUnknownProperty | ○ | 不明な CSS プロパティを検出 |
| noUnknownPseudoClass | ○ | 不明な擬似クラスを検出 |
| noUnknownPseudoElement | ○ | 不明な擬似要素を検出 |
| noUnknownTypeSelector | ○ | 不明な型セレクタを検出 |
| noUnknownUnit | ○ | 不明な CSS 単位を検出 |
| noUnmatchableAnbSelector | ○ | マッチ不能な An+B セレクタを検出 |

### nursery

| ルール | 推奨 | 説明 |
|-------|------|------|
| noExcessiveNestedBlocks | — | ブロックのネスト深さに上限を設ける |
| noExcessiveSelectorComplexity | — | セレクタの複雑度を制限し、指定した部分を禁止 |
| noInvalidPropertyInitValue | — | `@property` の `initial-value` が `syntax` に合致するか検査 |
| noMissingScssInterpolation | — | カスタムプロパティ値で Sass 変数・関数呼び出しを `#{}` 補間なしに使うことを禁止 |
| noPseudoElementInFunctionalPseudoClass | — | `:is()` / `:where()` / `:not()` / `:has()` 内の擬似要素を禁止 |
| noScssDeprecatedColorFunctions | — | 色の 1 チャンネルを読む非推奨 Sass 関数を禁止 |
| noScssNullComparison | — | Sass `@if` 条件での `null` との比較を禁止 |
| noSelfNestedLayer | — | 同名の cascade layer 内への同名 layer のネストを禁止 |
| noShortTimeValues | — | 設定した最小値より短い animation / transition 時間を禁止 |
| noUndeclaredCustomProperties | — | 宣言のない `var()` カスタムプロパティを検出 |
| noUnusedClasses | — | JSX / HTML から参照されない CSS クラスセレクタを検出 |
| noZeroLengthUnit | — | ゼロ長さへの単位付与を禁止 |
| useConsistentFontWeightNotation | — | font-weight の表記を統一 |
| useConsistentLightnessNotation | — | 色の lightness の表記を統一 |
| useConsistentUnicodeBom | — | ファイル先頭の Unicode BOM を要求または禁止 |
| useLayeredStyles | — | スタイルルールを cascade layer 内に定義 |
| useLogicalProperties | — | 物理プロパティより logical properties を推奨 |
| useNamedLayer | — | 匿名 cascade layer を禁止 |

### style

| ルール | 推奨 | 説明 |
|-------|------|------|
| noDescendingSpecificity | ○ | 詳細度の降順を禁止 |
| noExcessiveLinesPerFile | — | ファイルの行数上限 |
| noHexColors | — | 16進数カラーの使用禁止 |
| noValueAtRule | — | @value ルールの使用禁止 |

### suspicious

| ルール | 推奨 | 説明 |
|-------|------|------|
| noDeprecatedMediaType | ○ | 非推奨メディアタイプを検出 |
| noDuplicateAtImportRules | ○ | 重複 @import を禁止 |
| noDuplicateCustomProperties | ○ | 重複カスタムプロパティを禁止 |
| noDuplicateFontNames | ○ | 重複フォント名を禁止 |
| noDuplicateProperties | ○ | 重複プロパティを禁止 |
| noDuplicateSelectors | — | 重複セレクタを禁止 |
| noDuplicateSelectorsKeyframeBlock | ○ | keyframe ブロックの重複セレクタを禁止 |
| noEmptyBlock | ○ | 空ブロックを禁止 |
| noEmptySource | — | 空ソースを禁止 |
| noImportantInKeyframe | ○ | keyframe 内の !important を禁止 |
| noIrregularWhitespace | ○ | 不規則な空白文字を検出 |
| noShorthandPropertyOverrides | ○ | ショートハンドプロパティの上書きを検出 |
| noUnknownAtRules | ○ | 不明な @ ルールを検出 |
| noUselessEscapeInString | ○ | 無用なエスケープを検出 |
| useBaseline | — | 設定した Baseline に含まれない CSS 機能を禁止 |

## Notes

- Source: https://biomejs.dev/linter/rules/ (biomejs/website commit 7e55b3de, 取得 2026-12-10)。旧 URL（`/linter/css/rules/`）は新サイトで `/linter/rules/#css` にリダイレクトされる
- 対象 Biome 2.6.10。CSS 節の行数をグループ別に数えた: a11y 1 / complexity 2 / correctness 12 / nursery 18 / style 4 / suspicious 15、合計 52（個別ページ `rules/*/css.mdx` も 52 件）。performance / security グループの CSS ルールは無い
- 推奨フラグは公式ルール一覧に従う（`noImportantStyles` と `noUselessEscapeInString` は推奨）。nursery の 18 ルールは推奨に含まれない
- 2.5.15 時点の一覧との差分: `noExcessiveSelectorClasses` は nursery から complexity へ、`noDuplicateSelectors` と `useBaseline` は nursery から suspicious へ移った。nursery には 12 ルールが追加された（`noExcessiveNestedBlocks` / `noExcessiveSelectorComplexity` / `noMissingScssInterpolation` / `noPseudoElementInFunctionalPseudoClass` / `noScssDeprecatedColorFunctions` / `noScssNullComparison` / `noSelfNestedLayer` / `noShortTimeValues` / `noZeroLengthUnit` / `useConsistentFontWeightNotation` / `useConsistentLightnessNotation` / `useConsistentUnicodeBom`）。`noExcessiveLinesPerFile` は style のまま、`noImportantStyles` は complexity のまま
- `noDeprecatedMediaType` は旧ページに「nursery から昇格」と記載があった（昇格時期は公式未確認）

## Related

- [css-sources.md](./css-sources.md)
- [javascript-rules.md](./javascript-rules.md)
