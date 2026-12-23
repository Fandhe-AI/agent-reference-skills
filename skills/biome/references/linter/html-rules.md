# HTML ルール

## Signature / Usage

Enable rules via `linter.rules.<group>.<rule>` in `biome.json` (Vue / Svelte / Astro templates are also covered in the HTML section). The following is from "How to configure" on the official rule page:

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

### Rule counts by category

| Group | Rules |
|---------|---------|
| a11y | 37 |
| correctness | 17 |
| nursery | 79 |
| performance | 2 |
| security | 2 |
| style | 5 |
| suspicious | 1 |
| Total | 143 |

### a11y

| Rule | Recommended | Description |
|-------|------|------|
| noAccessKey | ○ | Disallow the accesskey attribute |
| noAmbiguousAnchorText | ○ | Disallow ambiguous anchor text |
| noAriaHiddenOnFocusable | ○ | Disallow aria-hidden="true" on focusable elements |
| noAriaUnsupportedElements | ○ | Disallow ARIA attributes on elements that do not support ARIA |
| noAutofocus | ○ | Disallow the autofocus attribute |
| noDistractingElements | ○ | Disallow distracting elements (marquee, blink) |
| noHeaderScope | ○ | scope is allowed only on `<th>` |
| noInteractiveElementToNoninteractiveRole | ○ | Disallow non-interactive roles on interactive elements |
| noLabelWithoutControl | ○ | Require label to have text and an associated input |
| noNoninteractiveElementInteractions | — | Disallow event handlers on non-interactive elements (not recommended) |
| noNoninteractiveElementToInteractiveRole | ○ | Disallow interactive roles on non-interactive elements |
| noNoninteractiveTabindex | ○ | Disallow tabindex on non-interactive elements |
| noPositiveTabindex | ○ | Disallow positive tabindex values |
| noRedundantAlt | ○ | Disallow "image" / "picture" / "photo" in alt |
| noRedundantRoles | ○ | Disallow explicit roles identical to the implicit role |
| noStaticElementInteractions | ○ | Require a valid role on static elements with click handlers |
| noSvgWithoutTitle | ○ | Require a title element in svg |
| useAltText | ○ | Require alternative text |
| useAnchorContent | ○ | Require content in anchor elements |
| useAriaActivedescendantWithTabindex | ○ | Require tabindex on elements with aria-activedescendant |
| useAriaPropsForRole | ○ | Require the ARIA attributes a role needs |
| useAriaPropsSupportedByRole | ○ | Allow only ARIA properties supported by the role |
| useButtonType | ○ | Require a valid type attribute on button |
| useFocusableInteractive | ○ | Make elements with interactive roles focusable |
| useHeadingContent | ○ | Require content in heading elements |
| useHtmlLang | ○ | Require the lang attribute on the html element |
| useIframeTitle | ○ | Require title on iframe |
| useKeyWithClickEvents | ○ | Require keyboard events alongside click events |
| useKeyWithMouseEvents | ○ | Require onfocus / onblur alongside onmouseover / onmouseout |
| useMediaCaption | ○ | Require a captions track on audio / video |
| useSemanticElements | ○ | Prefer semantic elements over ARIA roles |
| useValidAnchor | ○ | Enforce valid anchors |
| useValidAriaProps | ○ | Enforce valid ARIA properties |
| useValidAriaRole | ○ | Enforce valid ARIA roles |
| useValidAriaValues | ○ | Enforce valid ARIA values |
| useValidAutocomplete | ○ | Enforce valid values for input autocomplete |
| useValidLang | ○ | Enforce valid ISO language / country codes in lang |

### correctness

| Rule | Recommended | Description |
|-------|------|------|
| noDuplicateAttributes | ○ | Disallow duplicate attributes |
| noRestrictedElements | — | Disallow the configured elements |
| noVueVIfWithVFor | ○ | Disallow v-if and v-for on the same element |
| noVueVOnNumberValues | ○ | Disallow the deprecated number modifier on v-on |
| useVueVForKey | ○ | Require a unique key on v-for |
| useVueValidTemplateRoot | ○ | Enforce correct use of the `<template>` root |
| useVueValidVBind | ○ | Disallow v-bind with a missing value or an invalid modifier |
| useVueValidVCloak | ○ | Enforce valid v-cloak |
| useVueValidVElse | ○ | Enforce valid v-else |
| useVueValidVElseIf | ○ | Enforce valid v-else-if |
| useVueValidVFor | ○ | Enforce valid v-for |
| useVueValidVHtml | ○ | Enforce valid v-html |
| useVueValidVIf | ○ | Enforce valid v-if |
| useVueValidVOn | ○ | Enforce valid v-on (argument, modifiers, handler) |
| useVueValidVOnce | ○ | Enforce valid v-once |
| useVueValidVPre | ○ | Enforce valid v-pre |
| useVueValidVText | ○ | Enforce valid v-text |

### nursery

| Rule | Recommended | Description |
|-------|------|------|
| noAstroConflictingSetDirectives | — | Disallow conflicting content sources on Astro elements |
| noAstroSetHtmlDirective | — | Disallow Astro `set:html` |
| noDisabledAttribute | — | Deprecate the `disabled` attribute on form controls and elements that behave as buttons |
| noInvalidFileInputAccept | — | Disallow invalid accept values on file inputs |
| noMisplacedListElements | — | `<li>` must be a child of ul / ol / menu |
| noNonScalableViewport | — | Disallow disabling zoom with `user-scalable=no` |
| noObsoleteAttributes | — | Disallow obsolete attributes on HTML elements |
| noObsoleteTags | — | Disallow obsolete HTML elements |
| noSvelteAtDebugTags | — | Disallow Svelte `{@debug}` |
| noSvelteAtHtmlTags | — | Disallow Svelte `{@html}` |
| noSvelteBindValueOnCheckableInputs | — | Disallow `bind:value` on checkbox / radio |
| noSvelteClassDirective | — | Disallow the Svelte `class:` directive |
| noSvelteLegacyConst | — | Disallow legacy Svelte `{@const}` |
| noTailwindArbitraryValue | — | Disallow arbitrary values in Tailwind utilities |
| noTailwindConflictingClasses | — | Disallow combining Tailwind classes that set the same CSS property |
| noTailwindLegacyImportant | — | Disallow the leading `!` important modifier on Tailwind classes |
| noTailwindLegacyUtilities | — | Disallow Tailwind utilities kept only for backward compatibility |
| noTailwindRawColors | — | Disallow raw palette colors in Tailwind |
| noTailwindRestrictedClasses | — | Disallow Tailwind classes and variants the project does not allow |
| noTailwindRestyledComponents | — | Disallow Tailwind utilities that override a component's appearance |
| noUndeclaredClasses | — | Detect undefined CSS classes in the class attribute |
| noUndeclaredCustomProperties | — | Detect var() custom properties that are not declared |
| noUnsafeIframeSandbox | — | Disallow unsafe combinations in the sandbox attribute |
| noVueChildContent | — | Disallow content inside elements whose content is replaced by `v-html` / `v-text` |
| noVueContentOutsideBlock | — | Disallow content outside the top-level blocks of a Vue component |
| noVueDeprecatedFunctionalTemplate | — | Disallow the deprecated `functional` attribute on `<template>` |
| noVueDeprecatedHtmlElementIs | — | Disallow the `is` attribute on HTML elements in Vue templates |
| noVueDeprecatedInlineTemplate | — | Disallow the `inline-template` attribute on Vue components |
| noVueDeprecatedRouterLinkTagProp | — | Disallow the `tag` prop on `RouterLink` |
| noVueDeprecatedScopeAttribute | — | Disallow the `scope` attribute on `<template>` |
| noVueDeprecatedSlotAttribute | — | Disallow the deprecated `slot` attribute |
| noVueDeprecatedSlotScope | — | Disallow the deprecated `slot-scope` attribute |
| noVueDeprecatedVBindSync | — | Disallow the `.sync` modifier on `v-bind` |
| noVueDeprecatedVIs | — | Disallow the deprecated `v-is` directive |
| noVueDeprecatedVOnNativeModifier | — | Disallow the `.native` modifier on `v-on` |
| noVueLoneTemplate | — | Disallow a `<template>` that uses none of `v-if` / `v-else-if` / `v-else` / `v-for` / `v-slot` |
| noVueNegationElse | — | Disallow negated conditions in a `v-if` / `v-else-if` followed by `v-else` |
| noVueRestrictedVOn | — | Disallow `v-on` for the configured event listeners |
| noVueRootVIf | — | Disallow `v-if` on the root element of a component template |
| noVueTemplateKey | — | Disallow the `key` attribute on `<template>` |
| noVueTemplateShadow | — | Disallow template variables that reuse a name from an outer scope |
| noVueTextareaMustache | — | Disallow `{{ }}` interpolation inside `<textarea>` |
| noVueUndeclaredDirectives | — | Disallow undeclared custom Vue directives |
| noVueUndeclaredSlots | — | Disallow `<slot>` for slots not declared in the component type |
| noVueUnusedRefs | — | Disallow unused template refs |
| noVueUselessTemplateAttributes | — | Disallow attributes and directives with no effect on `<template>` |
| noVueUselessVBind | — | Disallow `v-bind` with a fixed string value |
| noVueVForTemplateKeyOnChild | — | Disallow placing the `key` of `<template v-for>` on a child element |
| noVueVHtml | — | Disallow the Vue `v-html` directive |
| noVueVText | — | Disallow the Vue `v-text` directive |
| noVueVTextVHtmlOnComponent | — | Disallow `v-text` / `v-html` on components |
| useAstroClientOnlyDirectiveValue | — | Require a value for Astro `client:only` |
| useConsistentBlockLang | — | Use one language across the top-level blocks of Vue / Svelte components |
| useConsistentUnicodeBom | — | Require or disallow a Unicode BOM at the start of the file |
| useControlLabel | — | Require an accessible label on interactive elements |
| useFormMethod | — | Require an explicit, valid `method` attribute on every `<form>` element. |
| useSvelteKitResolve | — | Require paths built with `resolve()` for SvelteKit internal navigation |
| useSvelteShorthandDirective | — | Enforce the shorthand for Svelte `bind:` / `class:` / `style:` |
| useSvgViewBox | — | Require a non-empty `viewBox` attribute on `<svg>` elements. |
| useTailwindShorthandClasses | — | Shorten multiple equivalent Tailwind utilities |
| useTailwindSortedClasses | — | Enforce the order of Tailwind classes |
| useTailwindStaticClassStrings | — | Require fully static class name strings |
| useTailwindVariablesShorthand | — | Enforce the shorthand for CSS variables in Tailwind classes |
| useVueBlockOrder | — | Enforce the order of top-level blocks in Vue components |
| useVueComponentIs | — | Require a bound `is` attribute on `<component>` |
| useVueConsistentBooleanPropStyle | — | Unify how component props are written when passing `true` |
| useVueConsistentEventHyphenation | — | Unify hyphenation of `v-on` event names on custom components |
| useVueConsistentVForDelimiter | — | Unify the delimiter (`in` / `of`) between element and list in `v-for` |
| useVueConsistentVSlotStyle | — | Unify the `v-slot` syntax |
| useVueSlotNameCasing | — | Unify the casing of slot names |
| useVueToggleInsideTransition | — | Require toggling elements inside `<Transition>` with `v-if` / `v-show` |
| useVueVModel | — | Enforce `v-model` instead of a prop binding with an `update:` listener that writes the value back |
| useVueVOnExact | — | Enforce `.exact` when another listener for the same event requires more modifier keys |
| useVueValidAttributeName | — | Require valid attribute names in Vue templates |
| useVueValidVIs | — | Enforce valid `v-is` |
| useVueValidVMemo | — | Enforce valid `v-memo` |
| useVueValidVModel | — | Enforce valid `v-model` |
| useVueValidVShow | — | Enforce valid `v-show` |
| useVueValidVSlot | — | Enforce valid `v-slot` |

### performance

| Rule | Recommended | Description |
|-------|------|------|
| noSyncScripts | — | Disallow synchronous scripts |
| useVueVapor | — | Opt in to Vue Vapor mode in `<script setup>` |

### security

| Rule | Recommended | Description |
|-------|------|------|
| noScriptUrl | ○ | Disallow `javascript:` URLs (recommended) |
| useIframeSandbox | — | Require the sandbox attribute on iframe |

### style

| ルール | 推奨 | 説明 |
|-------|------|------|
| noExcessiveLinesPerFile | — | ファイルの行数上限 |
| noInlineStyles | — | Disallow inline styles |
| useVueConsistentVBindStyle | ○ (info) | Unify the `v-bind` syntax |
| useVueConsistentVOnStyle | ○ (info) | Unify the `v-on` syntax |
| useVueHyphenatedAttributes | ○ (info) | Disallow uppercase in template attribute names |

### suspicious

| Rule | Recommended | Description |
|-------|------|------|
| useScopedStyles | ○ (warn) | Require `scoped` on `<style>` in Vue SFCs; disallow `is:global` in Astro |

## Notes

- Source: https://biomejs.dev/linter/rules/ (biomejs/website commit b83164e00b, retrieved 2026-12-23). The old URL (`/linter/html/rules/`) redirects to `/linter/rules/#html` on the new site.
- Targets Biome 2.6.12. Rows in the HTML section were counted per group (a11y 37 / correctness 17 / nursery 79 / performance 2 / security 2 / style 5 / suspicious 1, total 143; the individual pages `rules/*/html.mdx` also number 143). Rules for Vue / Svelte / Astro templates are included in this section.
- In a11y, all rules except `noNoninteractiveElementInteractions` are recommended. In 2.5.0, many of the JSX a11y rules were ported to HTML. In correctness, all rules except `noRestrictedElements` are recommended. The recommended flags follow the official rule list. `(info)` / `(warn)` mark recommended rules whose default severity is information / warning (unmarked means error).
- Differences from the 2.5.15 list: `noVueVOnNumberValues` and `useVueValidVFor` moved from nursery to correctness, `useIframeSandbox` from nursery to security, `noInlineStyles` from nursery to style, and `useScopedStyles` from nursery to suspicious. `noRestrictedElements` (correctness) and 59 rules in nursery (Vue / Tailwind / Svelte and others) were added. `useSvelteRequireEachKey` dropped out of the HTML section list (it remains in nursery in the JavaScript section).
- `noTailwindArbitraryValue` / `noTailwindRawColors` / `useTailwindShorthandClasses` / `noUndeclaredClasses` and others also remain in the HTML section (nursery). The counterpart of `useSortedClasses` on the old page is `useTailwindSortedClasses` (the official rename history is unconfirmed).
- `useFormMethod` and `useSvgViewBox` (nursery, HTML and JSX) were added in 2.6.12 ([#13732](https://github.com/biomejs/biome/pull/13732), [#13731](https://github.com/biomejs/biome/pull/13731))
- `noAutofocus` allows `autofocus` on `dialog` elements, elements with a `popover` attribute, and their descendants (rule page; 2.6.12, [#13805](https://github.com/biomejs/biome/pull/13805))
- Behavior changes in 2.6.12 for Vue / Svelte / Astro files with Full Support enabled: `useButtonType` / `useIframeTitle` / `useValidAnchor` / `useMediaCaption` / `useIframeSandbox` ignore elements whose spread attribute can provide the missing attribute (`useMediaCaption` still reports an `audio`), and `useHeadingContent` / `useAnchorContent` / `useControlLabel` accept `<slot>` as content ([#13640](https://github.com/biomejs/biome/pull/13640)); `noDuplicateAttributes` allows several Svelte `on:` directives for the same event ([#13640](https://github.com/biomejs/biome/pull/13640))

## Related

- [html-sources.md](./html-sources.md)
- [javascript-rules.md](./javascript-rules.md)
