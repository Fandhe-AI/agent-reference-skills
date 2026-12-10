# CSS ルールのソース

## Signature / Usage

Biome ルールと他ツールのルールの対応表。ルールは `biome.json` の `linter.rules` で有効化する。以下は公式ルールページの "How to configure" から:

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

### Biome 独自ルール

- noExcessiveLinesPerFile
- noInvalidPropertyInitValue
- noPseudoElementInFunctionalPseudoClass
- noSelfNestedLayer
- noUndeclaredCustomProperties
- noUnusedClasses
- noUselessEscapeInString
- noValueAtRule

### @eslint/css 対応

| @eslint/css ルール | Biome ルール |
|---|---|
| font-family-fallbacks | useGenericFontNames (inspired) |
| no-duplicate-imports | noDuplicateAtImportRules (inspired) |
| no-duplicate-keyframe-selectors | noDuplicateSelectorsKeyframeBlock |
| no-empty-blocks | noEmptyBlock |
| no-important | noImportantStyles |
| no-invalid-at-rule-placement | noInvalidPositionAtImportRule (inspired) |
| no-invalid-at-rules | noUnknownAtRules (inspired) |
| no-invalid-named-grid-areas | noInvalidGridAreas |
| no-invalid-properties | noUnknownProperty (inspired) |
| no-unmatchable-selectors | noUnmatchableAnbSelector (inspired) |
| selector-complexity | noExcessiveSelectorComplexity |
| use-baseline | useBaseline (inspired) |
| use-layers | useLayeredStyles (inspired) |

### @html-eslint/eslint-plugin 対応

| @html-eslint/eslint-plugin ルール | Biome ルール |
|---|---|
| use-baseline | useBaseline (inspired) |

### ESLint 対応

| ESLint ルール | Biome ルール |
|---|---|
| unicode-bom | useConsistentUnicodeBom |

### Stylelint 対応

| Stylelint ルール | Biome ルール |
|---|---|
| at-rule-no-unknown | noUnknownAtRules |
| block-no-empty | noEmptyBlock |
| color-no-hex | noHexColors |
| csstools/use-logical | useLogicalProperties |
| custom-property-no-missing-var-function | noMissingVarFunction |
| declaration-block-no-duplicate-custom-properties | noDuplicateCustomProperties |
| declaration-block-no-duplicate-properties | noDuplicateProperties |
| declaration-block-no-shorthand-property-overrides | noShorthandPropertyOverrides |
| declaration-no-important | noImportantStyles |
| font-family-no-duplicate-names | noDuplicateFontNames |
| font-family-no-missing-generic-family-keyword | useGenericFontNames |
| font-weight-notation | useConsistentFontWeightNotation |
| function-linear-gradient-no-nonstandard-direction | noInvalidDirectionInLinearGradient |
| function-no-unknown | noUnknownFunction |
| keyframe-block-no-duplicate-selectors | noDuplicateSelectorsKeyframeBlock |
| keyframe-declaration-no-important | noImportantInKeyframe |
| length-zero-no-unit | noZeroLengthUnit |
| liberty/use-logical-spec | useLogicalProperties |
| lightness-notation | useConsistentLightnessNotation |
| max-nesting-depth | noExcessiveNestedBlocks |
| media-feature-name-no-unknown | noUnknownMediaFeatureName |
| media-type-no-deprecated | noDeprecatedMediaType |
| named-grid-areas-no-invalid | noInvalidGridAreas |
| no-descending-specificity | noDescendingSpecificity |
| no-duplicate-at-import-rules | noDuplicateAtImportRules |
| no-duplicate-selectors | noDuplicateSelectors |
| no-empty-source | noEmptySource |
| no-invalid-position-at-import-rule | noInvalidPositionAtImportRule |
| no-irregular-whitespace | noIrregularWhitespace |
| property-no-unknown | noUnknownProperty |
| selector-anb-no-unmatchable | noUnmatchableAnbSelector |
| selector-max-class | noExcessiveSelectorClasses |
| selector-pseudo-class-no-unknown | noUnknownPseudoClass |
| selector-pseudo-element-no-unknown | noUnknownPseudoElement |
| selector-type-no-unknown | noUnknownTypeSelector |
| time-min-milliseconds | noShortTimeValues |
| unit-no-unknown | noUnknownUnit |

### stylelint-scss 対応

| stylelint-scss ルール | Biome ルール |
|---|---|
| at-if-no-null | noScssNullComparison (inspired) |
| dollar-variable-no-missing-interpolation | noMissingScssInterpolation (inspired) |
| function-color-channel | noScssDeprecatedColorFunctions |

## Notes

- Source: https://biomejs.dev/linter/rules/#rule-sources (biomejs/website commit 7e55b3de, 取得 2026-12-10)。旧 URL（`/linter/css/sources/`）は新サイトで `/linter/rules/#css` 系にリダイレクトされる。2.6 の公式ページは全言語共通の 1 表で、本ページは各ルールページ（`rules/<kebab>/css.mdx`）の "Sources" 行から CSS 向けのものだけを抜き出した
- 対象 Biome 2.6.10。対応行 55 件（@eslint/css 13, @html-eslint/eslint-plugin 1, ESLint 1, Stylelint 37, stylelint-scss 3）、独自ルール 8 件
- 一部の Biome ルールは元のルールと比べてオプションが少ない。`(inspired)` は元ルールから着想を得たもので挙動が完全一致しない（ルールページの "Inspired from"）。無印は "Same as"
- 2.5.15 時点の旧ページとの差分（追加）: @eslint/css `selector-complexity` → `noExcessiveSelectorComplexity`; ESLint `unicode-bom` → `useConsistentUnicodeBom`; Stylelint `csstools/use-logical` → `useLogicalProperties`; Stylelint `font-weight-notation` → `useConsistentFontWeightNotation`; Stylelint `length-zero-no-unit` → `noZeroLengthUnit`; Stylelint `liberty/use-logical-spec` → `useLogicalProperties`; Stylelint `lightness-notation` → `useConsistentLightnessNotation`; Stylelint `max-nesting-depth` → `noExcessiveNestedBlocks`; Stylelint `time-min-milliseconds` → `noShortTimeValues`; stylelint-scss `at-if-no-null` → `noScssNullComparison`; stylelint-scss `dollar-variable-no-missing-interpolation` → `noMissingScssInterpolation`; stylelint-scss `function-color-channel` → `noScssDeprecatedColorFunctions`

## Related

- [css-rules.md](./css-rules.md)
- [html-sources.md](./html-sources.md)
- [javascript-sources.md](./javascript-sources.md)
