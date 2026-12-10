# Configuration

`biome.json` / `biome.jsonc` の全オプション（Biome 2.6.10 のスキーマに準拠）。

## Signature / Usage

```json
{
  "$schema": "https://biomejs.dev/schemas/2.6.10/schema.json",
  "files": { "includes": ["src/**"] },
  "formatter": { "enabled": true },
  "linter": { "enabled": true, "rules": { "preset": "recommended" } }
}
```

## トップレベルプロパティ

| プロパティ | 説明 |
|-----------|------|
| `$schema` | JSON スキーマのパス。ローカル: `./node_modules/@biomejs/biome/configuration_schema.json`（インストール済みバージョンと常に一致）。オンライン: `https://biomejs.dev/schemas/2.6.10/schema.json`（使用中のバージョンに合わせる。不一致の場合 Biome が警告する） |
| `extends` | 他の設定ファイルへのパスの配列。モノレポでは `"//"` がルート設定を指す |
| `root` | ルート設定かどうか（既定: true）。ネストした設定では false にする |
| `files` | 処理対象ファイルの範囲 |
| `vcs` | VCS 統合の設定 |
| `formatter` | フォーマッターの設定 |
| `linter` | リンターの設定 |
| `assist` | アシストの設定 |
| `javascript` | JavaScript/TypeScript の設定 |
| `css` | CSS の設定 |
| `json` | JSON の設定 |
| `graphql` | GraphQL の設定 |
| `html` | HTML の設定 |
| `overrides` | ファイルパターンごとの上書き |
| `grit` | GritQL（.grit）ファイルのフォーマッター / リンター / アシスト設定 |
| `plugins` | GritQL / JavaScript プラグインの配列。各要素は文字列パスまたは `{ "path": string, "includes"?: string[], "resolutionKind"?: "project" \| "config" }` |
| `markdown` | Markdown の設定（`parser` / `formatter` / `linter` / `analyzeEmbeds`） |
| `yaml` | YAML の設定（`formatter` / `linter`） |
| `tailwind` | Tailwind ルールがクラスを探す場所と CSS 設定ファイル（`attributes` / `mergeFunctions` / `variantFunctions` / `stylesheet`） |

### plugins の要素

| オプション | 説明 |
|-----------|------|
| `plugins.<ITEM>.path` | GritQL プラグイン（`.grit`）、JavaScript プラグイン（`.js` / `.ts`）、`biome-manifest.json(c)` を含むディレクトリ、またはインストール済みパッケージ名（`<PACKAGE_NAME>/<RULE_NAME>`、`<PACKAGE_NAME>/presets/<PRESET_NAME>`） |
| `plugins.<ITEM>.resolutionKind` | `"project"`（既定）: 相対 `path` を、設定ファイルのあるディレクトリ（共有設定では extends 元の設定のディレクトリ）から解決。`"config"`: プラグインを宣言した設定ファイルのディレクトリから解決。`includes` の解決は変わらない |
| `plugins.<ITEM>.includes` | プラグインを実行するファイルの glob（`!` で除外）。省略時はリント対象の全ファイル。`[]` はファイルなし |

## files セクション

| オプション | 説明 |
|-----------|------|
| `files.includes` | 処理対象ファイルの glob パターン。`!` で除外、`!!` で強制無視 |
| `files.ignoreUnknown` | 未知のファイルを無視する（既定: false） |
| `files.maxSize` | 最大ファイルサイズ（既定: 1048576 = 1 MiB） |
| `files.experimentalScannerIgnores` | 非推奨（2.3.0 以降）。スキャナーが無条件に無視するパス要素の配列。`files.includes` の強制無視（`!!`）を使うか、`biome migrate` で移行する |

## vcs セクション

| オプション | 既定値 | 説明 |
|-----------|-----------|------|
| `vcs.enabled` | false | VCS 統合を有効化 |
| `vcs.clientKind` | - | `"git"` を指定 |
| `vcs.useIgnoreFile` | false | .gitignore/.ignore を尊重 |
| `vcs.root` | - | VCS ファイルを探すフォルダー |
| `vcs.defaultBranch` | - | メインブランチ名 |

## linter / assist セクション（プリセット）

| オプション | 説明 |
|-----------|------|
| `linter.enabled` / `linter.includes` | リンターの有効化 / 対象ファイル（`files.includes` を絞り込むのみ） |
| `linter.domains` | `Record<ドメイン名, "recommended" \| "all" \| "none">`。15 ドメイン: astro / drizzle / next / playwright / project / qwik / react / reactNative / solid / svelte / tailwind / test / turborepo / types / vue（`domains.md` 参照） |
| `linter.rules.recommended` | 非推奨。次期メジャーで削除予定。`linter.rules.preset` または `biome migrate` を使う |
| `linter.rules.preset` | `"recommended"`（既定）\| `"all"`（nursery 以外の全ルール）\| `"none"` |
| `linter.rules.[group]` | `"off" \| "on" \| "info" \| "warn" \| "error" \| { preset?, recommended?, [rule]? }` |
| `linter.rules.[group].preset` | グループ単位のプリセット（`linter.rules.preset` を上書き。個別ルールの設定が最優先） |
| `linter.rules.[group].[rule]` | `"off" \| "on" \| "info" \| "warn" \| "error"` またはオブジェクト `{ level, options?, fix? }` |
| `assist.enabled` / `assist.includes` | アシストの有効化 / 対象ファイル |
| `assist.actions.preset` | `"recommended"`（既定）\| `"all"` \| `"none"` |
| `assist.actions.[group].preset` | グループ単位のプリセット。`preset` は `assist.actions.[group].recommended` より優先される |
| `assist.actions.[group].[action]` | `"on" \| "off"` またはオブジェクト `{ level, options }` |

## formatter セクション

| オプション | 既定値 | 説明 |
|-----------|-----------|------|
| `enabled` | true | フォーマッターを有効化 |
| `includes` | - | 対象ファイル（glob） |
| `indentStyle` | tab | インデントスタイル |
| `indentWidth` | 2 | インデント幅 |
| `lineEnding` | lf | 改行コード |
| `lineWidth` | 80 | 最大行幅 |
| `formatWithErrors` | false | 構文エラーがあってもフォーマットする |
| `attributePosition` | auto | HTML 属性の位置 |
| `bracketSameLine` | false | 複数行の HTML / JSX 開始タグの閉じ括弧を最後の属性行の末尾に置く |
| `bracketSpacing` | true | 括弧内のスペース |
| `delimiterSpacing` | false | 1 行に収まる対応する区切り文字の内側のスペース（2.5.0。対象の区切り文字は言語による。言語別のキーもある） |
| `expand` | auto | 配列 / オブジェクトの展開 |
| `trailingNewline` | true | ファイル末尾の改行 |
| `useEditorconfig` | false | .editorconfig を読み込む |

## javascript セクション

### パーサー
| オプション | 既定値 | 説明 |
|-----------|-----------|------|
| `unsafeParameterDecoratorsEnabled` | false | パラメータデコレーター |
| `jsxEverywhere` | true | .js ファイルでの JSX を許可 |

### フォーマッター
| オプション | 既定値 |
|-----------|-----------|
| `quoteStyle` | double |
| `jsxQuoteStyle` | double |
| `quoteProperties` | asNeeded |
| `trailingCommas` | all |
| `semicolons` | always |
| `arrowParentheses` | always |
| `bracketSameLine` | false |
| `delimiterSpacing` | false |
| `operatorLinebreak` | after |

### その他
- `linter.enabled` / `assist.enabled`
- `globals`: グローバル変数の配列
- `jsxRuntime`: `"transparent"`（既定）/ `"reactClassic"`
- `resolver.experimentalPnpmCatalogs`（既定 false。2.5.0 で opt-in として追加）: `pnpm-workspace.yaml` の `catalog` / `catalogs` を使って `catalog:` バージョンを解決する
- `experimentalEmbeddedSnippetsEnabled`（既定 false）: JS/TS のテンプレートリテラルに埋め込まれた CSS（`css` / `styled`）と GraphQL（`gql` / `graphql`）をパース・フォーマット・リントする（補間を含むテンプレートは非対応）

## json セクション

- `json.parser.allowComments` / `json.parser.allowTrailingCommas`: `.json` でコメント / 末尾カンマを許可（未設定時はファイル種別の既定に従う。`biome.jsonc` は常にコメントを許可）
- `json.formatter.*`（`delimiterSpacing` を含む）/ `json.linter.enabled` / `json.assist.enabled`

## css セクション

- `css.parser.cssModules`: CSS Modules のサポート（未設定時は `.module.css` で自動的に有効）
- `css.parser.tailwindDirectives`: Tailwind CSS 構文
- `css.parser.allowWrongLineComments`（既定 false）: 通常の CSS で `//` 行コメントを許可
- `css.formatter.*`（`delimiterSpacing` を含む）: CSS 固有のフォーマッター設定
- `css.globals`: 将来の CSS アナライザー用に予約。現時点では効果なし

## html セクション

- `html.experimentalFullSupportEnabled`: Vue/Svelte/Astro のサポート（フォーマッターは `html.formatter.enabled` で別途有効化が必要）
- `html.parser.interpolation`: `{{ }}` 式のサポート
- `html.parser.vue`（既定 false、2.5.0）: `.html` で Vue 構文（`v-if` / `v-bind` など）を有効化。`html.parser.interpolation` も有効になる
- `html.formatter.whitespaceSensitivity`: 空白の扱いモード
- `html.formatter.indentScriptAndStyle`（既定 false）: `<script>` / `<style>` の内容を 1 段インデントする
- `html.formatter.selfCloseVoidElements`（`"never"`（既定）/ `"always"`）: void 要素に `/` を付けるか

## markdown セクション

| オプション | 既定値 | 説明 |
|-----------|-----------|------|
| `markdown.parser.frontmatter` | false | 先頭 `---` の frontmatter をパース（YAML としてフォーマット / リント） |
| `markdown.parser.gfm` | true | GitHub Flavored Markdown（タスクリスト・取り消し線・表） |
| `markdown.parser.cjkFriendlyEmphasis` | false | CJK 文字に隣接する強調記号を CommonMark CJK-friendly 修正に従って認識。レンダラーが非対応なら有効にしない |
| `markdown.formatter.enabled` | true | フォーマッターの有効化 |
| `markdown.formatter.formatEmbeds` | true | フェンスコード・frontmatter・HTML ブロックを各言語のフォーマッターで整形 |
| `markdown.formatter.indentStyle` / `indentWidth` / `lineEnding` / `lineWidth` | tab / 2 / lf / 80 | 共通フォーマッター設定（indentWidth は 0〜24、lineWidth は 1〜320） |
| `markdown.formatter.proseWrap` | preserve | `"preserve"` / `"always"` / `"never"`（段落の折り返し） |
| `markdown.formatter.trailingNewline` | true | ファイル末尾の改行 |
| `markdown.linter.enabled` | true | リンターの有効化 |
| `markdown.analyzeEmbeds` | false | フェンスコード等の中身にその言語のリンター・アシストを実行 |

## yaml セクション

| オプション | 既定値 | 説明 |
|-----------|-----------|------|
| `yaml.formatter.enabled` | true | フォーマッターの有効化 |
| `yaml.formatter.indentWidth` / `lineEnding` / `lineWidth` | 2 / lf / 80 | 共通フォーマッター設定 |
| `yaml.formatter.quoteStyle` | double | `"single"` / `"double"`（エスケープを減らせる場合は逆の引用符も使う） |
| `yaml.formatter.bracketSpacing` | true | 単一行構造の波括弧内スペース |
| `yaml.formatter.trailingNewline` | true | ファイル末尾の改行 |
| `yaml.linter.enabled` | true | リンターの有効化 |

## tailwind セクション

| オプション | 既定値 | 説明 |
|-----------|-----------|------|
| `tailwind.attributes` | `["class", "className"]` | Tailwind クラスを含む属性名（HTML では大文字小文字を区別しない） |
| `tailwind.mergeFunctions` | `["clsx", "tw", "twMerge", "twJoin", "cn", "cc", "cnb", "ctl"]` | クラスを結合する関数名（プロパティ・タグ付きテンプレートも対象: `` tw.div`...` ``） |
| `tailwind.variantFunctions` | `["cva", "tv"]` | オブジェクトでスタイルを記述する関数名（`base` / `class` / `className` / `variants` / `slots` / `compoundVariants` / `compoundSlots` を検査） |
| `tailwind.stylesheet` | — | Tailwind 設定を定義する CSS ファイル。`@theme` / `@utility` / `@custom-variant` を `@import` 先のローカルファイルも含め読む。設定すると `css.parser.tailwindDirectives` が（明示指定が無ければ）有効になる |

3 つのリスト型オプションは既定値を置き換える（既定の名前を残すなら併記する）。

## grit セクション

GritQL（.grit）ファイルの設定:

| オプション | 既定値 | 説明 |
|-----------|-----------|------|
| `grit.formatter.enabled` | false | GritQL ファイルのフォーマットを有効化 |
| `grit.formatter.indentStyle` | tab | インデントスタイル |
| `grit.formatter.indentWidth` | 2 | インデント幅 |
| `grit.formatter.lineWidth` | 80 | 最大行幅 |
| `grit.formatter.trailingNewline` | true | ファイル末尾の改行 |
| `grit.linter.enabled` | true | GritQL ファイルのリントを有効化 |
| `grit.assist.enabled` | true | GritQL ファイルのアシストを有効化 |

## overrides セクション

特定のファイルに対して設定を上書きする:

```json
{
  "overrides": [
    {
      "includes": ["generated/**"],
      "formatter": { "lineWidth": 160 }
    },
    {
      "includes": ["**/*.config.js"],
      "javascript": { "formatter": { "quoteStyle": "double" } }
    }
  ]
}
```

パターンの順序が重要。複数の override が同じ単一値の設定を指す場合は、最後に一致した override が優先される（2.6.10 時点の公式ページ。旧記述の「最初にマッチ」は誤り）。

## glob パターン

| パターン | 説明 |
|---------|------|
| `*` | 1 つのフォルダー内の全ファイル |
| `**` | 再帰的に全ファイル |
| `!pattern` | 除外 |
| `!!pattern` | 強制無視（スキャナーにも無視される。`files.includes` のみ。他の `includes` では通常の `!` 扱い） |
| `{a,b}` | いずれかに一致 |

文字クラス `[abc]` / `[0-9]`、`?` ワイルドカード、入れ子の `{{a,b},c}`、連続する `**/**` は非対応（`**` はパスセグメント全体を占める）。パターンは順に評価され、最後に一致したものが勝つ。CLI 引数は Biome がグロブとして解釈せず、シェル展開に依存する。

## Notes

- 公式ページは 2026-10 に手書きのリファレンスへ再構成された（website #4508）。`<ITEM>` は配列の要素、`[group]` / `[rule]` / `[action]` は名前のプレースホルダー
- `grit.formatter.quoteStyle` は `@biomejs/biome@2.6.10` のスキーマに存在しない
- 2.6.10 のスキーマ（`configuration_schema.json`）と照合済み: トップレベルに `markdown` / `yaml` / `tailwind`、`plugins[].resolutionKind`、`overrides[]` に `markdown` / `yaml` がある
- `javascript.parser.gritMetavariables`: 旧版の本ページにあったが、2.6.10 のスキーマの `javascript.parser` は `jsxEverywhere` / `unsafeParameterDecoratorsEnabled` のみで、公式ページからも削除された
- 公式ページの `### formatter.bracketSpacing` 見出しが YAML 節（`yaml.formatter.quoteStyle` と `trailingNewline` の間）に混入している。スキーマの `yaml.formatter.bracketSpacing` を指すものとして扱った
- Source: https://biomejs.dev/reference/configuration/ (biomejs/website commit `7e55b3de`, 取得 2026-12-10)

## Related

- [cli.md](./cli.md)
- [../linter/domains.md](../linter/domains.md)
- [../guides/configure-biome.md](../guides/configure-biome.md)
