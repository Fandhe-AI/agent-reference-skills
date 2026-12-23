# HTML Rule Sources

## Signature / Usage

Biome rules for HTML (including Vue / Svelte / Astro templates) mapped to the rules of other tools. Enable a rule under `linter.rules` in `biome.json`:

```json title="biome.json"
{
	"linter": {
		"rules": {
			"nursery": {
				"useVueVModel": "error"
			}
		}
	}
}
```

## Options / Props

### Biome exclusive rules

- noDisabledAttribute
- noExcessiveLinesPerFile
- noSvelteClassDirective
- noSvgWithoutTitle
- noUndeclaredClasses
- noUndeclaredCustomProperties
- useIframeSandbox
- useTailwindSortedClasses
- useVueVapor

### Rules from @eslint-react/eslint-plugin

| @eslint-react/eslint-plugin rule | Biome rule |
|---|---|
| dom-no-missing-button-type | useButtonType (inspired) |
| dom-no-script-url | noScriptUrl |
| dom-no-unsafe-iframe-sandbox | noUnsafeIframeSandbox (inspired) |

### Rules from @html-eslint/eslint-plugin

| @html-eslint/eslint-plugin rule | Biome rule |
|---|---|
| no-accesskey-attrs | noAccessKey |
| no-aria-hidden-on-focusable | noAriaHiddenOnFocusable |
| no-duplicate-attrs | noDuplicateAttributes |
| no-empty-headings | useHeadingContent |
| no-inline-styles | noInlineStyles |
| no-invalid-role | useValidAriaRole |
| no-non-scalable-viewport | noNonScalableViewport |
| no-obsolete-attrs | noObsoleteAttributes |
| no-obsolete-tags | noObsoleteTags |
| no-positive-tabindex | noPositiveTabindex |
| no-redundant-role | noRedundantRoles |
| require-button-type | useButtonType |
| require-form-method | useFormMethod |
| require-frame-title | useIframeTitle |
| require-img-alt | useAltText |
| require-lang | useHtmlLang |
| require-li-container | noMisplacedListElements (inspired) |
| svg-require-viewbox | useSvgViewBox |

### Rules from @next/eslint-plugin-next

| @next/eslint-plugin-next rule | Biome rule |
|---|---|
| no-sync-scripts | noSyncScripts |

### Rules from @shadcn/lint

| @shadcn/lint rule | Biome rule |
|---|---|
| no-arbitrary-values | noTailwindArbitraryValue (inspired) |
| no-raw-colors | noTailwindRawColors (inspired) |
| no-restyle | noTailwindRestyledComponents (inspired) |
| require-static-classes | useTailwindStaticClassStrings (inspired) |

### Rules from ESLint

| ESLint rule | Biome rule |
|---|---|
| no-script-url | noScriptUrl |
| unicode-bom | useConsistentUnicodeBom |

### Rules from eslint-plugin-astro

| eslint-plugin-astro rule | Biome rule |
|---|---|
| missing-client-only-directive-value | useAstroClientOnlyDirectiveValue (inspired) |
| no-conflict-set-directives | noAstroConflictingSetDirectives |
| no-set-html-directive | noAstroSetHtmlDirective |

### Rules from eslint-plugin-better-tailwindcss

| eslint-plugin-better-tailwindcss rule | Biome rule |
|---|---|
| enforce-consistent-important-position | noTailwindLegacyImportant |
| enforce-consistent-variable-syntax | useTailwindVariablesShorthand |
| enforce-shorthand-classes | useTailwindShorthandClasses (inspired) |
| no-concatenated-classes | useTailwindStaticClassStrings |
| no-conflicting-classes | noTailwindConflictingClasses |
| no-deprecated-classes | noTailwindLegacyUtilities (inspired) |
| no-restricted-classes | noTailwindRestrictedClasses (inspired) |

### Rules from eslint-plugin-jsx-a11y

| eslint-plugin-jsx-a11y rule | Biome rule |
|---|---|
| alt-text | useAltText (inspired) |
| anchor-ambiguous-text | noAmbiguousAnchorText |
| anchor-has-content | useAnchorContent (inspired) |
| anchor-is-valid | useValidAnchor (inspired) |
| aria-activedescendant-has-tabindex | useAriaActivedescendantWithTabindex (inspired) |
| aria-props | useValidAriaProps (inspired) |
| aria-proptypes | useValidAriaValues (inspired) |
| aria-role | useValidAriaRole (inspired) |
| aria-unsupported-elements | noAriaUnsupportedElements (inspired) |
| autocomplete-valid | useValidAutocomplete (inspired) |
| click-events-have-key-events | useKeyWithClickEvents (inspired) |
| control-has-associated-label | useControlLabel (inspired) |
| heading-has-content | useHeadingContent (inspired) |
| html-has-lang | useHtmlLang (inspired) |
| iframe-has-title | useIframeTitle (inspired) |
| img-redundant-alt | noRedundantAlt (inspired) |
| interactive-supports-focus | useFocusableInteractive (inspired) |
| label-has-associated-control | noLabelWithoutControl (inspired) |
| lang | useValidLang (inspired) |
| media-has-caption | useMediaCaption (inspired) |
| mouse-events-have-key-events | useKeyWithMouseEvents (inspired) |
| no-access-key | noAccessKey (inspired) |
| no-aria-hidden-on-focusable | noAriaHiddenOnFocusable (inspired) |
| no-autofocus | noAutofocus (inspired) |
| no-distracting-elements | noDistractingElements (inspired) |
| no-interactive-element-to-noninteractive-role | noInteractiveElementToNoninteractiveRole (inspired) |
| no-noninteractive-element-interactions | noNoninteractiveElementInteractions (inspired) |
| no-noninteractive-element-to-interactive-role | noNoninteractiveElementToInteractiveRole (inspired) |
| no-noninteractive-tabindex | noNoninteractiveTabindex (inspired) |
| no-redundant-roles | noRedundantRoles (inspired) |
| no-static-element-interactions | noStaticElementInteractions (inspired) |
| prefer-tag-over-role | useSemanticElements (inspired) |
| role-has-required-aria-props | useAriaPropsForRole (inspired) |
| role-supports-aria-props | useAriaPropsSupportedByRole (inspired) |
| scope | noHeaderScope (inspired) |
| tabindex-no-positive | noPositiveTabindex (inspired) |

### Rules from eslint-plugin-qwik

| eslint-plugin-qwik rule | Biome rule |
|---|---|
| jsx-a | useValidAnchor (inspired) |
| jsx-no-script-url | noScriptUrl |

### Rules from eslint-plugin-react

| eslint-plugin-react rule | Biome rule |
|---|---|
| button-has-type | useButtonType (inspired) |
| jsx-no-script-url | noScriptUrl |

### Rules from eslint-plugin-react-dom

| eslint-plugin-react-dom rule | Biome rule |
|---|---|
| no-missing-button-type | useButtonType (inspired) |
| no-script-url | noScriptUrl |
| no-unsafe-iframe-sandbox | noUnsafeIframeSandbox (inspired) |

### Rules from eslint-plugin-solid

| eslint-plugin-solid rule | Biome rule |
|---|---|
| jsx-no-script-url | noScriptUrl |

### Rules from eslint-plugin-svelte

| eslint-plugin-svelte rule | Biome rule |
|---|---|
| block-lang | useConsistentBlockLang (inspired) |
| button-has-type | useButtonType |
| no-at-const-tags | noSvelteLegacyConst |
| no-at-debug-tags | noSvelteAtDebugTags |
| no-at-html-tags | noSvelteAtHtmlTags |
| no-bind-value-on-checkable-inputs | noSvelteBindValueOnCheckableInputs |
| no-inline-styles | noInlineStyles |
| no-navigation-without-resolve | useSvelteKitResolve |
| no-restricted-html-elements | noRestrictedElements (inspired) |
| shorthand-directive | useSvelteShorthandDirective |

### Rules from eslint-plugin-tailwindcss

| eslint-plugin-tailwindcss rule | Biome rule |
|---|---|
| enforces-shorthand | useTailwindShorthandClasses |
| important-modifier-suffix | noTailwindLegacyImportant |
| no-arbitrary-value | noTailwindArbitraryValue |

### Rules from eslint-plugin-unicorn

| eslint-plugin-unicorn rule | Biome rule |
|---|---|
| no-invalid-file-input-accept | noInvalidFileInputAccept |

### Rules from eslint-plugin-vue

| eslint-plugin-vue rule | Biome rule |
|---|---|
| attribute-hyphenation | useVueHyphenatedAttributes |
| block-lang | useConsistentBlockLang (inspired) |
| block-order | useVueBlockOrder (inspired) |
| enforce-style-attribute | useScopedStyles (inspired) |
| html-button-has-type | useButtonType |
| no-child-content | noVueChildContent |
| no-content-outside-block | noVueContentOutsideBlock |
| no-deprecated-functional-template | noVueDeprecatedFunctionalTemplate |
| no-deprecated-html-element-is | noVueDeprecatedHtmlElementIs |
| no-deprecated-inline-template | noVueDeprecatedInlineTemplate |
| no-deprecated-router-link-tag-prop | noVueDeprecatedRouterLinkTagProp |
| no-deprecated-scope-attribute | noVueDeprecatedScopeAttribute |
| no-deprecated-slot-attribute | noVueDeprecatedSlotAttribute (inspired) |
| no-deprecated-slot-scope-attribute | noVueDeprecatedSlotScope |
| no-deprecated-v-bind-sync | noVueDeprecatedVBindSync |
| no-deprecated-v-is | noVueDeprecatedVIs |
| no-deprecated-v-on-native-modifier | noVueDeprecatedVOnNativeModifier |
| no-deprecated-v-on-number-modifiers | noVueVOnNumberValues |
| no-duplicate-attributes | noDuplicateAttributes |
| no-lone-template | noVueLoneTemplate |
| no-negated-v-if-condition | noVueNegationElse (inspired) |
| no-restricted-html-elements | noRestrictedElements (inspired) |
| no-restricted-v-on | noVueRestrictedVOn |
| no-root-v-if | noVueRootVIf |
| no-template-key | noVueTemplateKey |
| no-template-shadow | noVueTemplateShadow |
| no-textarea-mustache | noVueTextareaMustache |
| no-undef-directives | noVueUndeclaredDirectives |
| no-unused-refs | noVueUnusedRefs |
| no-use-v-else-with-v-for | noVueVIfWithVFor |
| no-use-v-if-with-v-for | noVueVIfWithVFor |
| no-useless-template-attributes | noVueUselessTemplateAttributes |
| no-useless-v-bind | noVueUselessVBind (inspired) |
| no-v-for-template-key-on-child | noVueVForTemplateKeyOnChild |
| no-v-html | noVueVHtml |
| no-v-text | noVueVText |
| no-v-text-v-html-on-component | noVueVTextVHtmlOnComponent |
| prefer-true-attribute-shorthand | useVueConsistentBooleanPropStyle |
| prefer-v-model | useVueVModel |
| require-component-is | useVueComponentIs |
| require-explicit-slots | noVueUndeclaredSlots (inspired) |
| require-toggle-inside-transition | useVueToggleInsideTransition |
| require-v-for-key | useVueVForKey |
| slot-name-casing | useVueSlotNameCasing |
| use-v-on-exact | useVueVOnExact |
| v-bind-style | useVueConsistentVBindStyle |
| v-for-delimiter-style | useVueConsistentVForDelimiter |
| v-on-event-hyphenation | useVueConsistentEventHyphenation |
| v-on-style | useVueConsistentVOnStyle |
| v-slot-style | useVueConsistentVSlotStyle |
| valid-attribute-name | useVueValidAttributeName |
| valid-template-root | useVueValidTemplateRoot |
| valid-v-bind | useVueValidVBind |
| valid-v-cloak | useVueValidVCloak |
| valid-v-else | useVueValidVElse |
| valid-v-else-if | useVueValidVElseIf |
| valid-v-for | useVueValidVFor |
| valid-v-html | useVueValidVHtml |
| valid-v-if | useVueValidVIf |
| valid-v-is | useVueValidVIs |
| valid-v-memo | useVueValidVMemo |
| valid-v-model | useVueValidVModel |
| valid-v-on | useVueValidVOn |
| valid-v-once | useVueValidVOnce |
| valid-v-pre | useVueValidVPre |
| valid-v-show | useVueValidVShow |
| valid-v-slot | useVueValidVSlot |
| valid-v-text | useVueValidVText |

## Notes

- Source: https://biomejs.dev/linter/rules/#rule-sources (biomejs/website commit b83164e00b, retrieved 2026-12-23). The old URL (`/linter/html/sources/`) redirects to `/linter/rules/#html`-style anchors on the new site. The 2.6 page is a single all-language table; this page keeps only the HTML mappings, taken from the "Sources" lines of each rule page (`rules/<kebab>/html.mdx`).
- Biome 2.6.12. 164 mappings (@eslint-react/eslint-plugin 3, @html-eslint/eslint-plugin 18, @next/eslint-plugin-next 1, @shadcn/lint 4, ESLint 2, eslint-plugin-astro 3, eslint-plugin-better-tailwindcss 7, eslint-plugin-jsx-a11y 36, eslint-plugin-qwik 2, eslint-plugin-react 2, eslint-plugin-react-dom 3, eslint-plugin-solid 1, eslint-plugin-svelte 10, eslint-plugin-tailwindcss 3, eslint-plugin-unicorn 1, eslint-plugin-vue 68); 9 Biome exclusive rules.
- Some Biome rules might not have options, compared to the original rule.
- "(inspired)" marks rules inspired by, not a direct port of, the source rule ("Inspired from" on the rule page); no mark means "Same as".
- Compared with the 2.5.15 page: 69 mappings added, 1 removed, 0 changed in the "(inspired)" mark. Added by source: eslint-plugin-vue 48, eslint-plugin-svelte 8, eslint-plugin-better-tailwindcss 6, @shadcn/lint 3, eslint-plugin-tailwindcss 2, @html-eslint/eslint-plugin 1, ESLint 1.
- Removed: eslint-plugin-svelte `require-each-key` → `useSvelteRequireEachKey`

## Related

- [html-rules.md](./html-rules.md)
- [css-sources.md](./css-sources.md)
- [javascript-sources.md](./javascript-sources.md)
