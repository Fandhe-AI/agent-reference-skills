# CSS ルールのソース

## Signature / Usage

Mapping between Biome rules and rules of other tools. Rules are enabled in `linter.rules` of `biome.json`. The following is from "How to configure" on the official rule pages:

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

### Biome-exclusive rules

- noExcessiveLinesPerFile
- noInvalidPropertyInitValue
- noPseudoElementInFunctionalPseudoClass
- noSelfNestedLayer
- noUndeclaredCustomProperties
- noUnusedClasses
- noUselessEscapeInString
- noValueAtRule

### @eslint/css equivalents

| @eslint/css rule | Biome rule |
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
| use-layers | useNamedLayer (inspired) |

### @html-eslint/eslint-plugin equivalents

| @html-eslint/eslint-plugin rule | Biome rule |
|---|---|
| use-baseline | useBaseline (inspired) |

### ESLint equivalents

| ESLint rule | Biome rule |
|---|---|
| unicode-bom | useConsistentUnicodeBom |

### Stylelint equivalents

| Stylelint ルール | Biome ルール |
|---|---|
| at-rule-descriptor-no-unknown | noUnknownAtRuleDescriptor (inspired) |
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

### stylelint-scss equivalents

| stylelint-scss rule | Biome rule |
|---|---|
| at-if-no-null | noScssNullComparison (inspired) |
| dollar-variable-no-missing-interpolation | noMissingScssInterpolation (inspired) |
| function-color-channel | noScssDeprecatedColorFunctions |

## Notes

- Source: https://biomejs.dev/linter/rules/#rule-sources (biomejs/website commit b83164e00b, retrieved 2026-12-23). The old URL (`/linter/css/sources/`) redirects to `/linter/rules/#css`-style URLs on the new site. The 2.6 official page is a single table shared by all languages; this page extracts only the CSS-related entries from the "Sources" lines of each rule page (`rules/<kebab>/css.mdx`)
- Targets Biome 2.6.12. 57 mapping rows (@eslint/css 14, @html-eslint/eslint-plugin 1, ESLint 1, Stylelint 38, stylelint-scss 3) and 8 exclusive rules
- Some Biome rules have fewer options than the original rules. `(inspired)` means the rule is inspired by the original and the behavior does not match exactly ("Inspired from" on the rule page). Entries without a mark are "Same as"
- Differences (additions) from the old page at 2.5.15: @eslint/css `selector-complexity` → `noExcessiveSelectorComplexity`; ESLint `unicode-bom` → `useConsistentUnicodeBom`; Stylelint `csstools/use-logical` → `useLogicalProperties`; Stylelint `font-weight-notation` → `useConsistentFontWeightNotation`; Stylelint `length-zero-no-unit` → `noZeroLengthUnit`; Stylelint `liberty/use-logical-spec` → `useLogicalProperties`; Stylelint `lightness-notation` → `useConsistentLightnessNotation`; Stylelint `max-nesting-depth` → `noExcessiveNestedBlocks`; Stylelint `time-min-milliseconds` → `noShortTimeValues`; stylelint-scss `at-if-no-null` → `noScssNullComparison`; stylelint-scss `dollar-variable-no-missing-interpolation` → `noMissingScssInterpolation`; stylelint-scss `function-color-channel` → `noScssDeprecatedColorFunctions`
- Since 2.6.10: Stylelint `at-rule-descriptor-no-unknown` to `noUnknownAtRuleDescriptor` was added. The @eslint/css `use-layers` to `useNamedLayer` row was missing from this page and was added from the "Sources" line of the rule page

## Related

- [css-rules.md](./css-rules.md)
- [html-sources.md](./html-sources.md)
- [javascript-sources.md](./javascript-sources.md)
