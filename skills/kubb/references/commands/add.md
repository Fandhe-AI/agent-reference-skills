# kubb add

Kubb registry が pin したバージョンで extension（plugin / adapter / parser）をインストールするコマンド。id 省略時は registry を検索して選ぶ。Kubb と Node.js のバージョン対応を確認し、インストールするパッケージと config に追加する行を表示して、確認後に devDependency としてインストールする。plugin と parser は `kubb.config.ts` に書き込み、adapter は追加すべきコードを表示する。config に `parsers` が無い状態で parser を追加すると、デフォルトの `parserTs()` / `parserTsx()` / `parserMd()` も書き込む。

## Signature / Usage

```shell
# registry を検索して選択
kubb add

# 公式プラグインを slug で追加
kubb add plugin-zod

# コミュニティプラグインを完全な id で、確認無しで追加
kubb add acme/plugin-graphql --yes

# パッケージはインストールせず config のみ編集
kubb add plugin-zod --no-install

# 追加されるパッケージと config 行を表示するだけ（インストール・書き込みなし）
kubb add plugin-zod --dry-run
```

パッケージマネージャー（`npm` / `pnpm` / `yarn` / `bun`）はプロジェクトから自動検出する。npm 上の extension は `<package>@<version>`、GitHub release に pin された extension は `github:<owner>/<repo>#<commit>` としてインストールされる。

```shell
npx kubb add plugin-zod                 # @kubb/plugin-zod@<version>
npx kubb add acme/kubb-plugin-example   # github:acme/kubb-plugin-example#<commit>
```

```shell
kubb add plugin-zod plugin-faker     # two plugins, one after the other
```

複数 id を渡すと、各 id が必要とする plugin を先にして順に追加する。それぞれ独自のプレビュー・質問・インストール・サマリーを持つ。No と答えるとその id をスキップし、後続の id が必要としても再質問しない。Ctrl+C / Esc で全体を止める。

## Arguments

| Name | Required | Description |
| --- | --- | --- |
| `[ids...]` | `false` | registry id（`<owner>/<slug>`、例: `kubb-labs/plugin-react-query`）。bare な `<slug>` は `kubb-labs/<slug>` の意味。両部とも小文字と数字を単一ハイフンで連結。省略時は CLI が検索可能な一覧から複数選択を尋ねる |

### Pick extensions

id 無しではプロジェクトに未インストールの registry extension を一覧する（公式が先、次にコミュニティ、各 id 順）。各行に id・コミュニティ extension の `(community)`・description の最初の文を表示し、インストール済みと `kubb` 同梱のものは除く。全てインストール済みなら `No extensions to add` で何も尋ねない。入力で id・表示名・description を絞り込み、Tab で選択、Enter で選んだものを順に追加する。何も選ばなければ `Add canceled` で何も変更しない。一覧は端末が必要で、id 無しの `--yes` や端末外（CI など）の実行は終了コード 2。

## Options / Props

| Name | Default | Description |
| --- | --- | --- |
| `--config <path>`, `-c` | | 編集する Kubb config のパス。plugin と parser が対象。省略時は `kubb generate` と同じ config ファイルをカレントディレクトリ、次に各親ディレクトリで探す。config が複数エントリなら最初のものを編集 |
| `--yes`, `-y` | `false` | 確認をスキップし、必要な plugin も追加。id が必要 |
| `--no-install` | | パッケージをインストールしない。plugin / parser は config に追加される |
| `--dry-run` | `false` | 追加されるパッケージと config 行を表示して終了。インストールも書き込みも行わない |

## Config changes

plugin の場合、import と `plugins` 配列末尾への呼び出しを追加する。parser は `parsers` 配列に同様に追加する。既に配列にある extension は変更しない。config を編集できない場合（`plugins` が配列リテラルでない、export 名が別モジュールから import 済み等）は `Could not edit <file>: <reason>` と手動追加用スニペットを表示し、終了コード 1 で終わる。

### Required plugins

manifest の `dependencies` が `kubb.config.ts` に無い場合、CLI は一緒に追加するか尋ねる。`Yes, add both` は extension と並べてインストール・追加し、`Only <id>` は extension のみ追加する（残りを足すまで `kubb generate` は失敗する）。`--yes` では依存も追加する。

### Runtime libraries

plugin の中には、生成コードが import するライブラリ（`@kubb/plugin-zod` なら `zod`）を manifest の `runtimeDependencies` に宣言するものがある。`kubb add` は plugin のインストール後、プロジェクトの `dependencies` / `devDependencies` に無い宣言済みライブラリを、アプリに同梱される依存として通常の dependency でインストールする（`--no-install` では除外）。プロジェクトが既に載せているライブラリはそのバージョンのままで、plugin の範囲外なら警告する。2 つの plugin が同じライブラリを宣言した場合は狭い範囲が採用され、部分的に重なるなら両方が許すバージョン、重ならなければ指定した plugin の範囲を採用して警告する。インストールに失敗しても plugin は config に設定され、警告して終了コード 1 で終わる。`runtimeDependencies` が無い plugin ではこの手順を飛ばす。

### Unknown ids

registry に無い id は `No extension named <id>`、近い id（最大 3 件）の `kubb add <id>` コマンド、https://kubb.dev/extensions へのリンクを表示する。

## Environment variables

| Name | Default | Description |
| --- | --- | --- |
| `KUBB_REGISTRY` | `https://kubb.dev/registry` | 読み込む registry のベース URL。`http://` または `https://` で始まる必要がある。末尾スラッシュは除去される |

## Notes

- スクリプトや CI では `--yes` を付ける（プロンプトに答えられないため）。
- 終了コード 1: id が未登録、registry が読めない、extension が実行中の Kubb / Node.js に非対応、plugin / parser の config が見つからない、インストール失敗、config 編集失敗（ランタイムライブラリのインストール失敗でも config は編集される）。終了コード 2: id が `owner/slug` / `slug` の形でない（何も追加されない）、id 無しの `--yes` または端末外、未知のフラグ。終了コード 0: 追加成功、プロンプトのキャンセル、config に書き込まれない adapter。複数 id では失敗した id が終了コードを決め、後続の id も実行される。
- 完了サマリーのタイトルは `Plugin ready` / `Plugin configured`（`--no-install`）/ `Plugin already configured` / `Plugin needs configuration`（config を手動変更する必要あり）/ `Plugin configured; dependencies missing`（必要 plugin を断った）/ `Plugin configured; runtime libraries missing`（ランタイムライブラリのインストール失敗）/ `Adapter needs configuration; runtime libraries missing` で、adapter・parser では `Adapter` / `Parser` になる（`dependencies missing` は全 kind 共通）。
- Migration (5.20 → 5.40): 複数 id と、id 無しでの検索可能な複数選択一覧（5.33.1, #4909）。`runtimeDependencies` のインストール（5.33.0, #4902）。camelCase フラグは 5.34.0 で削除（#4921）。
- Migration (5.11 → 5.20): `kubb add` writes parsers into `kubb.config.ts` (5.13.1 changelog, @kubb/cli, #4431) and gains `--dry-run`; since 5.13.1 it stops before installing a parser when there is no config (#4435). The registry-search prompt now shows the id and filters on id, display name and description.
- Source: https://kubb.dev/docs/5.x/reference/commands/add （kubb@5.40.0 の docs/5.x/reference/commands/add.md、取得日 2026-12-10）

## Related

- [update](./update.md)
- [list](./list.md)
- [init](./init.md)
