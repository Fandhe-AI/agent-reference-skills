# CSS ルール

## Signature / Usage

Enable rules via `linter.rules.<group>.<rule>` in `biome.json`. The following is from "How to configure" on the official rules page (`useBaseline` is in the suspicious group):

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

### Rule count by category

| Group | Rules |
|---------|---------|
| a11y | 1 |
| complexity | 2 |
| correctness | 12 |
| nursery | 19 |
| style | 4 |
| suspicious | 15 |
| Total | 53 |

### a11y（アクセシビリティ）

| ルール | 推奨 | 説明 |
|-------|------|------|
| useGenericFontNames | ○ | font-family にジェネリックファミリーキーワードを必須 |

### complexity

| ルール | 推奨 | 説明 |
|-------|------|------|
| noExcessiveSelectorClasses | — | Limit the number of classes in a selector |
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
| noExcessiveNestedBlocks | — | Set an upper limit on block nesting depth |
| noExcessiveSelectorComplexity | — | Limit selector complexity and disallow specified parts |
| noInvalidPropertyInitValue | — | `@property` の `initial-value` が `syntax` に合致するか検査 |
| noMissingScssInterpolation | — | Disallow using Sass variables and function calls in custom property values without `#{}` interpolation |
| noPseudoElementInFunctionalPseudoClass | — | Disallow pseudo-elements inside `:is()` / `:where()` / `:not()` / `:has()` |
| noScssDeprecatedColorFunctions | — | Disallow deprecated Sass functions that read a single color channel |
| noScssNullComparison | — | Disallow comparing values to `null` in Sass `@if` conditions |
| noSelfNestedLayer | — | Disallow nesting a layer inside a cascade layer of the same name |
| noShortTimeValues | — | Disallow animation / transition durations shorter than the configured minimum |
| noUndeclaredCustomProperties | — | 宣言のない `var()` カスタムプロパティを検出 |
| noUnknownAtRuleDescriptor | — | Disallow unknown descriptors in at-rules. |
| noUnusedClasses | — | JSX / HTML から参照されない CSS クラスセレクタを検出 |
| noZeroLengthUnit | — | Disallow units on zero lengths |
| useConsistentFontWeightNotation | — | Enforce a consistent font-weight notation |
| useConsistentLightnessNotation | — | Enforce a consistent color lightness notation |
| useConsistentUnicodeBom | — | Require or disallow a Unicode BOM at the start of the file |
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
| noDeprecatedMediaType | ○ | Detect deprecated media types |
| noDuplicateAtImportRules | ○ | 重複 @import を禁止 |
| noDuplicateCustomProperties | ○ | 重複カスタムプロパティを禁止 |
| noDuplicateFontNames | ○ | 重複フォント名を禁止 |
| noDuplicateProperties | ○ | 重複プロパティを禁止 |
| noDuplicateSelectors | — | Disallow duplicate selectors |
| noDuplicateSelectorsKeyframeBlock | ○ | keyframe ブロックの重複セレクタを禁止 |
| noEmptyBlock | ○ | 空ブロックを禁止 |
| noEmptySource | — | 空ソースを禁止 |
| noImportantInKeyframe | ○ | keyframe 内の !important を禁止 |
| noIrregularWhitespace | ○ | 不規則な空白文字を検出 |
| noShorthandPropertyOverrides | ○ | ショートハンドプロパティの上書きを検出 |
| noUnknownAtRules | ○ | 不明な @ ルールを検出 |
| noUselessEscapeInString | ○ | 無用なエスケープを検出 |
| useBaseline | — | Disallow CSS features not included in the configured Baseline |

## Notes

- Source: https://biomejs.dev/linter/rules/ (biomejs/website commit b83164e00b, retrieved 2026-12-23). The old URL (`/linter/css/rules/`) redirects to `/linter/rules/#css` on the new site
- Targets Biome 2.6.12. Rows in the CSS section counted by group: a11y 1 / complexity 2 / correctness 12 / nursery 19 / style 4 / suspicious 15, total 53 (the individual `rules/*/css.mdx` pages also number 53). There are no CSS rules in the performance / security groups
- Recommended flags follow the official rules list (`noImportantStyles` and `noUselessEscapeInString` are recommended). The 19 nursery rules are not included in recommended
- Differences from the 2.5.15 list: `noExcessiveSelectorClasses` moved from nursery to complexity, and `noDuplicateSelectors` and `useBaseline` moved from nursery to suspicious. 12 rules were added to nursery (`noExcessiveNestedBlocks` / `noExcessiveSelectorComplexity` / `noMissingScssInterpolation` / `noPseudoElementInFunctionalPseudoClass` / `noScssDeprecatedColorFunctions` / `noScssNullComparison` / `noSelfNestedLayer` / `noShortTimeValues` / `noZeroLengthUnit` / `useConsistentFontWeightNotation` / `useConsistentLightnessNotation` / `useConsistentUnicodeBom`). `noExcessiveLinesPerFile` remains in style, and `noImportantStyles` remains in complexity
- `noDeprecatedMediaType` was described on the old page as "promoted from nursery" (the promotion timing is not confirmed in the official docs)
- `noUnknownAtRuleDescriptor` (nursery, default severity error) was added in 2.6.11 ([#13068](https://github.com/biomejs/biome/pull/13068))
- Behavior changes in 2.6.12: `noInvalidDirectionInLinearGradient` no longer checks a direction that contains a function call, a Sass variable or interpolation ([#12944](https://github.com/biomejs/biome/pull/12944)); `noUselessEscapeInString` no longer reports `\#{` in SCSS strings ([#12943](https://github.com/biomejs/biome/pull/12943)); `noUnusedClasses` now checks classes built from an SCSS parent selector suffix such as `&__element` ([#12972](https://github.com/biomejs/biome/pull/12972))
- Behavior changes in 2.6.12 (duplicates): `noDuplicateProperties` joins SCSS nested property names the way Sass does ([#12971](https://github.com/biomejs/biome/pull/12971)); `noDuplicateProperties` / `noDuplicateCustomProperties` now check SCSS `@mixin` bodies and top-level `@include` content blocks, and `noDuplicateProperties` no longer reports repeated CSS Modules `composes` declarations ([#12970](https://github.com/biomejs/biome/pull/12970))

## Related

- [css-sources.md](./css-sources.md)
- [javascript-rules.md](./javascript-rules.md)
