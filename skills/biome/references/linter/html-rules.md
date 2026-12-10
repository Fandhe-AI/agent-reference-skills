# HTML ルール

## Signature / Usage

ルールは `biome.json` の `linter.rules.<group>.<rule>` で有効化する（Vue / Svelte / Astro のテンプレートも HTML 節）。以下は公式ルールページの "How to configure" から:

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

### カテゴリ別ルール数

| グループ | ルール数 |
|---------|---------|
| a11y | 37 |
| correctness | 17 |
| nursery | 77 |
| performance | 2 |
| security | 2 |
| style | 5 |
| suspicious | 1 |
| 合計 | 141 |

### a11y

| ルール | 推奨 | 説明 |
|-------|------|------|
| noAccessKey | ○ | accesskey 属性の使用禁止 |
| noAmbiguousAnchorText | ○ | 曖昧なアンカーテキストの禁止 |
| noAriaHiddenOnFocusable | ○ | フォーカス可能要素への aria-hidden="true" 禁止 |
| noAriaUnsupportedElements | ○ | ARIA 非対応要素への ARIA 属性禁止 |
| noAutofocus | ○ | autofocus 属性の使用禁止 |
| noDistractingElements | ○ | 気を散らす要素（marquee, blink）の使用禁止 |
| noHeaderScope | ○ | scope は `<th>` のみ |
| noInteractiveElementToNoninteractiveRole | ○ | インタラクティブ要素への非インタラクティブ role 禁止 |
| noLabelWithoutControl | ○ | label にテキストと関連 input を必須 |
| noNoninteractiveElementInteractions | — | 非インタラクティブ要素へのイベントハンドラ禁止（推奨外） |
| noNoninteractiveElementToInteractiveRole | ○ | 非インタラクティブ要素へのインタラクティブ role 禁止 |
| noNoninteractiveTabindex | ○ | 非インタラクティブ要素への tabindex 禁止 |
| noPositiveTabindex | ○ | 正の tabindex の使用禁止 |
| noRedundantAlt | ○ | alt に "image" / "picture" / "photo" を含めない |
| noRedundantRoles | ○ | 暗黙の role と同じ明示 role の禁止 |
| noStaticElementInteractions | ○ | クリックハンドラ付き静的要素に有効な role を必須 |
| noSvgWithoutTitle | ○ | svg に title 要素を必須 |
| useAltText | ○ | 代替テキストを必須 |
| useAnchorContent | ○ | アンカー要素にコンテンツを必須 |
| useAriaActivedescendantWithTabindex | ○ | aria-activedescendant を持つ要素に tabindex を必須 |
| useAriaPropsForRole | ○ | role に必要な ARIA 属性を必須 |
| useAriaPropsSupportedByRole | ○ | role が対応する ARIA プロパティのみ許可 |
| useButtonType | ○ | button に有効な type 属性必須 |
| useFocusableInteractive | ○ | インタラクティブ role の要素はフォーカス可能に |
| useHeadingContent | ○ | 見出し要素にコンテンツを必須 |
| useHtmlLang | ○ | html 要素に lang 属性必須 |
| useIframeTitle | ○ | iframe に title 必須 |
| useKeyWithClickEvents | ○ | click イベントにキーボードイベントを併設 |
| useKeyWithMouseEvents | ○ | onmouseover / onmouseout に onfocus / onblur を併設 |
| useMediaCaption | ○ | audio / video に字幕 track を必須 |
| useSemanticElements | ○ | ARIA role よりセマンティック要素を推奨 |
| useValidAnchor | ○ | 有効なアンカーを強制 |
| useValidAriaProps | ○ | 有効な ARIA プロパティを強制 |
| useValidAriaRole | ○ | 有効な ARIA ロールを強制 |
| useValidAriaValues | ○ | 有効な ARIA 値を強制 |
| useValidAutocomplete | ○ | input の autocomplete に有効な値を強制 |
| useValidLang | ○ | lang に有効な ISO 言語 / 国コードを強制 |

### correctness

| ルール | 推奨 | 説明 |
|-------|------|------|
| noDuplicateAttributes | ○ | 重複属性禁止 |
| noRestrictedElements | — | 設定した要素の使用を禁止 |
| noVueVIfWithVFor | ○ | 同一要素での v-if と v-for 併用禁止 |
| noVueVOnNumberValues | ○ | v-on の非推奨 number modifier 禁止 |
| useVueVForKey | ○ | v-for に一意の key を必須 |
| useVueValidTemplateRoot | ○ | `<template>` ルートの正しい使用 |
| useVueValidVBind | ○ | 値の欠落・不正な modifier のある v-bind を禁止 |
| useVueValidVCloak | ○ | 有効な v-cloak |
| useVueValidVElse | ○ | 有効な v-else |
| useVueValidVElseIf | ○ | 有効な v-else-if |
| useVueValidVFor | ○ | 有効な v-for |
| useVueValidVHtml | ○ | 有効な v-html |
| useVueValidVIf | ○ | 有効な v-if |
| useVueValidVOn | ○ | 有効な v-on（引数・modifier・ハンドラ） |
| useVueValidVOnce | ○ | 有効な v-once |
| useVueValidVPre | ○ | 有効な v-pre |
| useVueValidVText | ○ | 有効な v-text |

### nursery

| ルール | 推奨 | 説明 |
|-------|------|------|
| noAstroConflictingSetDirectives | — | Astro 要素の競合するコンテンツ源を禁止 |
| noAstroSetHtmlDirective | — | Astro の `set:html` 禁止 |
| noDisabledAttribute | — | フォーム部品・ボタンとして振る舞う要素への `disabled` 属性を非推奨とする |
| noInvalidFileInputAccept | — | file input の不正な accept 値を禁止 |
| noMisplacedListElements | — | `<li>` は ul / ol / menu の子に |
| noNonScalableViewport | — | `user-scalable=no` によるズーム無効化禁止 |
| noObsoleteAttributes | — | HTML 要素の廃止された属性を禁止 |
| noObsoleteTags | — | 廃止された HTML 要素の禁止 |
| noSvelteAtDebugTags | — | Svelte の `{@debug}` 禁止 |
| noSvelteAtHtmlTags | — | Svelte の `{@html}` 禁止 |
| noSvelteBindValueOnCheckableInputs | — | checkbox / radio への `bind:value` を禁止 |
| noSvelteClassDirective | — | Svelte の `class:` ディレクティブを禁止 |
| noSvelteLegacyConst | — | レガシー Svelte `{@const}` 禁止 |
| noTailwindArbitraryValue | — | Tailwind ユーティリティの任意値禁止 |
| noTailwindConflictingClasses | — | 同じ CSS プロパティを設定する Tailwind クラスの併用を禁止 |
| noTailwindLegacyImportant | — | Tailwind クラスの先頭 `!` important 修飾子を禁止 |
| noTailwindLegacyUtilities | — | 後方互換のためだけに残された Tailwind ユーティリティを禁止 |
| noTailwindRawColors | — | Tailwind の raw パレット色禁止 |
| noTailwindRestrictedClasses | — | プロジェクトで許可しない Tailwind クラス・variant を禁止 |
| noTailwindRestyledComponents | — | コンポーネントの見た目を上書きする Tailwind ユーティリティを禁止 |
| noUndeclaredClasses | — | class 属性の未定義 CSS クラスを検出 |
| noUndeclaredCustomProperties | — | 宣言のない var() カスタムプロパティを検出 |
| noUnsafeIframeSandbox | — | sandbox 属性の危険な組み合わせ禁止 |
| noVueChildContent | — | `v-html` / `v-text` で内容が置き換わる要素内のコンテンツを禁止 |
| noVueContentOutsideBlock | — | Vue コンポーネントのトップレベルブロック外のコンテンツを禁止 |
| noVueDeprecatedFunctionalTemplate | — | `<template>` の非推奨 `functional` 属性を禁止 |
| noVueDeprecatedHtmlElementIs | — | Vue テンプレートの HTML 要素への `is` 属性を禁止 |
| noVueDeprecatedInlineTemplate | — | Vue コンポーネントの `inline-template` 属性を禁止 |
| noVueDeprecatedRouterLinkTagProp | — | `RouterLink` の `tag` prop を禁止 |
| noVueDeprecatedScopeAttribute | — | `<template>` の `scope` 属性を禁止 |
| noVueDeprecatedSlotAttribute | — | 非推奨の `slot` 属性を禁止 |
| noVueDeprecatedSlotScope | — | 非推奨の `slot-scope` 属性を禁止 |
| noVueDeprecatedVBindSync | — | `v-bind` の `.sync` modifier を禁止 |
| noVueDeprecatedVIs | — | 非推奨の `v-is` ディレクティブを禁止 |
| noVueDeprecatedVOnNativeModifier | — | `v-on` の `.native` modifier を禁止 |
| noVueLoneTemplate | — | `v-if` / `v-else-if` / `v-else` / `v-for` / `v-slot` を使わない `<template>` を禁止 |
| noVueNegationElse | — | `v-else` が続く `v-if` / `v-else-if` での否定条件を禁止 |
| noVueRestrictedVOn | — | 設定したイベントリスナーの `v-on` を禁止 |
| noVueRootVIf | — | コンポーネントテンプレートのルート要素への `v-if` を禁止 |
| noVueTemplateKey | — | `<template>` への `key` 属性を禁止 |
| noVueTemplateShadow | — | 外側スコープの変数名を再利用するテンプレート変数を禁止 |
| noVueTextareaMustache | — | `<textarea>` 内の `{{ }}` 補間を禁止 |
| noVueUndeclaredDirectives | — | 未宣言のカスタム Vue ディレクティブ禁止 |
| noVueUndeclaredSlots | — | コンポーネントの型で宣言されていない slot の `<slot>` を禁止 |
| noVueUnusedRefs | — | 使われないテンプレート ref を禁止 |
| noVueUselessTemplateAttributes | — | `<template>` 上で効果のない属性・ディレクティブを禁止 |
| noVueUselessVBind | — | 値が固定文字列の `v-bind` を禁止 |
| noVueVForTemplateKeyOnChild | — | `<template v-for>` の `key` を子要素へ置くことを禁止 |
| noVueVHtml | — | Vue の `v-html` ディレクティブを禁止 |
| noVueVText | — | Vue の `v-text` ディレクティブを禁止 |
| noVueVTextVHtmlOnComponent | — | コンポーネントへの `v-text` / `v-html` を禁止 |
| useAstroClientOnlyDirectiveValue | — | Astro `client:only` に値を必須 |
| useConsistentBlockLang | — | Vue / Svelte コンポーネントのトップレベルブロックで使う言語を統一 |
| useConsistentUnicodeBom | — | ファイル先頭の Unicode BOM を要求または禁止 |
| useControlLabel | — | インタラクティブ要素にアクセシブルな label を必須 |
| useSvelteKitResolve | — | SvelteKit の内部ナビゲーションに `resolve()` で作ったパスを必須化 |
| useSvelteShorthandDirective | — | Svelte の `bind:` / `class:` / `style:` の省略記法を強制 |
| useTailwindShorthandClasses | — | 同等の複数 Tailwind ユーティリティを短縮 |
| useTailwindSortedClasses | — | Tailwind クラスの並び順を強制 |
| useTailwindStaticClassStrings | — | 完全な静的文字列のクラス名を必須化 |
| useTailwindVariablesShorthand | — | Tailwind クラス内の CSS 変数の省略記法を強制 |
| useVueBlockOrder | — | Vue コンポーネントのトップレベルブロックの順序を強制 |
| useVueComponentIs | — | `<component>` に `is` 属性のバインドを必須化 |
| useVueConsistentBooleanPropStyle | — | `true` を渡すコンポーネント prop の書き方を統一 |
| useVueConsistentEventHyphenation | — | カスタムコンポーネントの `v-on` イベント名のハイフン表記を統一 |
| useVueConsistentVForDelimiter | — | `v-for` の要素とリストの区切り（`in` / `of`）を統一 |
| useVueConsistentVSlotStyle | — | `v-slot` の記法を統一 |
| useVueSlotNameCasing | — | slot 名のケースを統一 |
| useVueToggleInsideTransition | — | `<Transition>` 内の要素を `v-if` / `v-show` で切り替えることを必須化 |
| useVueVModel | — | 値を書き戻す `update:` リスナー付き prop バインドの代わりに `v-model` を強制 |
| useVueVOnExact | — | 同じイベントの別リスナーがより多くの修飾キーを要する場合に `.exact` を強制 |
| useVueValidAttributeName | — | Vue テンプレートで有効な属性名を必須化 |
| useVueValidVIs | — | 有効な `v-is` を強制 |
| useVueValidVMemo | — | 有効な `v-memo` を強制 |
| useVueValidVModel | — | 有効な `v-model` を強制 |
| useVueValidVShow | — | 有効な `v-show` を強制 |
| useVueValidVSlot | — | 有効な `v-slot` を強制 |

### performance

| ルール | 推奨 | 説明 |
|-------|------|------|
| noSyncScripts | — | 同期スクリプトの使用禁止 |
| useVueVapor | — | `<script setup>` で Vue Vapor モードを opt-in |

### security

| ルール | 推奨 | 説明 |
|-------|------|------|
| noScriptUrl | ○ | `javascript:` URL 禁止（推奨） |
| useIframeSandbox | — | iframe に sandbox 属性を必須 |

### style

| ルール | 推奨 | 説明 |
|-------|------|------|
| noExcessiveLinesPerFile | — | ファイルの行数上限 |
| noInlineStyles | — | インラインスタイル禁止 |
| useVueConsistentVBindStyle | ○ (info) | v-bind の記法を統一 |
| useVueConsistentVOnStyle | ○ (info) | v-on の記法を統一 |
| useVueHyphenatedAttributes | ○ (info) | テンプレート属性名の大文字を禁止 |

### suspicious

| ルール | 推奨 | 説明 |
|-------|------|------|
| useScopedStyles | ○ (warn) | Vue SFC の `<style>` に scoped、Astro で `is:global` 禁止 |

## Notes

- Source: https://biomejs.dev/linter/rules/ (biomejs/website commit 7e55b3de, 取得 2026-12-10)。旧 URL（`/linter/html/rules/`）は新サイトで `/linter/rules/#html` にリダイレクトされる
- 対象 Biome 2.6.10。HTML 節の行数をグループ別に数えた（a11y 37 / correctness 17 / nursery 77 / performance 2 / security 2 / style 5 / suspicious 1、合計 141。個別ページ `rules/*/html.mdx` も 141 件）。Vue / Svelte / Astro のテンプレート向けルールもこの節に含まれる
- a11y は `noNoninteractiveElementInteractions` 以外が推奨。2.5.0 で JSX の a11y ルールの多くが HTML へ移植された。correctness は `noRestrictedElements` 以外が推奨。推奨フラグは公式ルール一覧に従う。`(info)` / `(warn)` は推奨ルールの default severity が information / warning のもの（無印は error）
- 2.5.15 時点の一覧との差分: `noVueVOnNumberValues` と `useVueValidVFor` は nursery から correctness へ、`useIframeSandbox` は nursery から security へ、`noInlineStyles` は nursery から style へ、`useScopedStyles` は nursery から suspicious へ移った。`noRestrictedElements`（correctness）と nursery に 59 ルール（Vue / Tailwind / Svelte 系ほか）が追加された。`useSvelteRequireEachKey` は HTML 節の一覧から外れた（JavaScript 節の nursery に残る）
- `noTailwindArbitraryValue` / `noTailwindRawColors` / `useTailwindShorthandClasses` / `noUndeclaredClasses` なども HTML 節に残る（nursery）。旧ページにあった `useSortedClasses` に相当するものは `useTailwindSortedClasses`（公式の改名経緯は未確認）

## Related

- [html-sources.md](./html-sources.md)
- [javascript-rules.md](./javascript-rules.md)
