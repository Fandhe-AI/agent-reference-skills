# Diagnostics

ビルド失敗時に Kubb が表示する診断メッセージの仕様（docs 5.x reference/diagnostics）。安定したコード、メッセージ、ドキュメント該当箇所、推奨される修正方法を含む。

## メッセージ形式

ターミナルではコードが右側に表示され、下にリンクが付く。プラグインが報告した問題はそのプラグイン名の下に並ぶ。

```text
  ✖ Could not find a definition for #/components/schemas/Owner.     KUBB_REF_NOT_FOUND
    at   petStore.yaml:336:17
    fix  Add the schema under `components.schemas`, or fix the `$ref`. Run `kubb validate` to check the spec.
    ↳ Learn more  kubb.dev/docs/5.x/reference/diagnostics#kubb-ref-not-found
```

対話端末ではこの Terminal 形式。CI・パイプ・AI コーディングエージェントが出力を読む場合は Plain 形式（`kubb generate` の plain output）になり、原因（`why:`）と修正（`fix:`）を含むラベル付きプレーン行が出力される。プラグイン由来の問題はコードの後ろの角括弧にプラグイン名が付く。クラッシュ時は `caused by:` と最初の `stack:` フレームが追加される。終了コードは 1（`--check` では 2）。`--reporter json` で機械可読出力。

```text
✗ kubb generate failed · 1 error · 202ms
output: ./src/gen

error KUBB_REF_NOT_FOUND: Could not find a definition for #/components/schemas/Owner.
  at: petStore.yaml:336:17 (#/components/schemas/Owner)
  why: A `$ref` could not be resolved in the source document.
  fix: Add the schema under `components.schemas`, or fix the `$ref`. Run `kubb validate` to check the spec.
  docs: https://kubb.dev/docs/5.x/reference/diagnostics#kubb-ref-not-found

next: fix the errors above, then run `kubb generate` again
```

## Severity（深刻度）

| Severity | 効果 |
|----------|------|
| error | 非ゼロ終了コードで実行を失敗させる |
| warning | 報告され、実行は継続する |
| info | 助言的。実行を失敗させない |

warning / info のコードは config の `diagnostics.ignore` に列挙すると非表示にできる（[configuration](./configuration.md)）。error は非表示にできない。

### Crashes

`KUBB_ADAPTER_FAILED` / `KUBB_PARSER_FAILED` / `KUBB_PLUGIN_FAILED` / `KUBB_INTERNAL_ERROR` / `KUBB_UNKNOWN` はクラッシュを示す。Plain 形式・`--verbose`・`--reporter json` が stack を表示する。stack と再現する spec の断片を添えて報告する。extension が `meta.issues` を設定していれば Kubb は `report:` リンクを表示する。

## 診断コード一覧

### Errors

| コード | 説明と修正 |
|--------|-----------|
| `KUBB_ADAPTER_FAILED` | adapter が入力のパース中に予期しないエラーを throw。意図して報告されるエラー（`KUBB_REF_NOT_FOUND` など）は固有コードを持つ。入力と adapter オプションを確認。バグなら stack を添えて報告（`--reporter json` の `stack`、adapter が `meta.issues` を設定していれば `report:` リンク） |
| `KUBB_ADAPTER_REQUIRED` | `@kubb/plugin-redoc` が OpenAPI adapter なしで実行された、または `kubb validate` が adapter を持たない config エントリを読み込んだ。`kubb.config.ts` に `adapter: adapterOas()` を設定。`defineConfig` は `adapter` 省略時に OpenAPI adapter を供給するため、このコードはカスタム adapter・`defineConfig` を使わない config・`@kubb/core` の `createKubb` 利用時のみ出る |
| `KUBB_BARREL_DUPLICATE_EXPORT` | 同じ barrel ディレクトリの 2 ファイルが同名を export。barrel は最初の export を残し他を落とす（生成コードはパース可能だが実行は失敗扱い）。宣言名・resolver・出力ディレクトリを変更。型と値は同名可 |
| `KUBB_CLEAN_ROOT` | `output.path` または `shared.path` がプロジェクトルートまたはその親に解決され、`output.clean` が `kubb.config` とソースを削除してしまう。`./src/gen` のような生成専用サブディレクトリを使う。手書きファイルがあるなら `output.clean` を無効化 |
| `KUBB_CONFIG_EDIT_FAILED` | Kubb が config ファイルを安全に編集できない（plugin の追加・削除・無効化など）。メッセージが編集内容と拒否理由を示すので手動で編集する |
| `KUBB_CONFIG_FAILED` | config ファイルが読み込み中に throw した、または設定を export していない。`caused by:` のエラーを直し、config か config のリストを export する |
| `KUBB_CONFIG_NOT_FOUND` | `--config` がなく、フォルダー・その `.config/` / `configs/` サブフォルダー・親フォルダーのいずれにも `kubb.config.*` / `.kubbrc.*` が無い。`kubb init` を実行するか `--config` でパスを渡す |
| `KUBB_FORMAT_FAILED` | 生成ファイルへのフォーマッター処理が失敗（ファイルは書かれるが実行は失敗扱い）。フォーマッターのインストールと設定を確認、または `output.format` を変更 |
| `KUBB_GIT_INPUT_FAILED` | git `input`（`git+<repo>#<ref>:<path>`）の形式が不正、または `git` が fetch できない（git 未インストール・リポジトリや ref が無い・認証拒否）。`git+<repo>#<ref>:<path>` 形式で書き、`git fetch --depth 1 <repo> <ref>` を自分で実行して git のエラーを確認し、private リポジトリは credential helper か SSH key を設定 |
| `KUBB_INCOMPATIBLE_DEPENDENCY` | プラグインの `dependencies` の `version` 範囲に対し、設定済みプラグインの `meta.version` が範囲外（`meta.version` が無ければチェックしない）。範囲内の依存を入れるか、インストール済み依存に対応するプラグイン版を入れる |
| `KUBB_INCOMPATIBLE_EXTENSION` | プラグインの `meta.compatibility.kubb` / `meta.compatibility.node` が実行中の Kubb / Node.js を満たさない（プラグイン実行前に検査）。Kubb / Node.js を範囲内へ更新、または対応するプラグイン版を入れる |
| `KUBB_INLINE_FAILED` | inline ソースのみのファイルから import した名前を Kubb が置換できない（inline 定義が無い・自己参照・拡張子の parser が inline 非対応）。1 件の診断が全問題を列挙。その inline ファイルは書かれず実行は失敗扱い。import する全名に inline 定義を与える、inline 対応 parser を登録する、またはソースの inline 指定をやめる |
| `KUBB_INPUT_NOT_FOUND` | `input`（または `kubb generate PATH`）のファイルが読み込めない。ファイルの存在と可読性を確認。`kubb.config.ts` からの相対パス・絶対パス・リモート仕様の完全な URL を使う |
| `KUBB_INPUT_REQUEST_FAILED` | `input` の URL または `$ref` が 4xx / 5xx を返した（サーバーには到達）。URL を開いて応答を確認する。Kubb は資格情報を送らないので、401 / 403 ではローカルコピーを使う。404 はパス違い、5xx はサーバー側の失敗。extension コマンドは registry index が不正な場合にも報告する |
| `KUBB_INPUT_REQUIRED` | adapter があるが `input` が無い。`input` にファイルパス・URL・インライン JSON/YAML 仕様・パース済みドキュメントを設定。ドキュメントをマージする場合は少なくとも 1 つの input を渡す |
| `KUBB_INPUT_UNREACHABLE` | `input` の URL・`$ref` の URL・registry が応答しない（ステータス取得前に失敗）。ホストが起動していて、VPN / プロキシ経由でも本マシンから到達できるか確認する。メッセージが原因（接続拒否・不明なホスト・期限切れ証明書・タイムアウト）を示す。ローカルサーバーならポートを確認 |
| `KUBB_INSECURE_URL` | 資格情報を送る、またはパッケージをインストールする URL が、別マシン上の平文 `http://`、またはホスト名が必要な場所で IP アドレスになっている。`https://` を使う。平文 `http://` は `localhost` / `127.0.0.1` / `[::1]` のみ |
| `KUBB_INTERNAL_ERROR` | Kubb が想定しない状態に到達（設定や仕様ではなく Kubb のバグ）。`--reporter json` か `--verbose` で stack を取得し、再現する仕様と設定で issue を作成 |
| `KUBB_INVALID_ARGUMENT` | コマンドのフラグ・引数・環境変数が欠落、またはコマンドが使えない値。コマンドは終了コード 2 で終了する。メッセージが求める値を渡す。`--help` でフラグ一覧 |
| `KUBB_INVALID_DOCUMENT` | `input` から解決したドキュメントを OpenAPI / Swagger として読めない（JSON / YAML 構文エラー、`openapi` も `swagger` も無い、OpenAPI 3.1 へアップグレード不可）。メッセージの行の構文を直し、`input` が HTML ページでなく仕様を指しているか確認。Swagger 2.0 / OpenAPI 3.0 / 3.1 / 3.2 のドキュメントを使い、ラッパーでなくドキュメント自体を渡す。バージョン欠落は validation 無効でも失敗する |
| `KUBB_INVALID_CONFIG` | Kubb は生成前に停止する: config が config オブジェクトまたは非空配列を export しない（config 関数が `null` を返す等。メッセージにファイル名）、`output.path` が無い、`output.format` / `output.lint` が `'prettierr'` のような未知のツール名。`defineConfig({ ... })`（またはそれを返す関数）を export し、`output.path` を設定し、`output.format` / `output.lint` は `'auto'` / `false` / メッセージが挙げるツールにする |
| `KUBB_INVALID_PLUGIN_OPTIONS` | 同時に成立しないプラグインオプション。ファイル出力（`output.mode: 'file'`、または拡張子付き `output.path`）での `group`、`@kubb/plugin-fetch` / `@kubb/plugin-axios` / `@kubb/plugin-client` で `sdk.mode: 'tag'`、プラグインが受け付けない値、`pluginTs` のように呼び出さずに渡した `plugins` エントリ、同じプラグインの重複またはプラグイン `dependencies` の循環、`meta.name` / `name` が無い extension、adapter の `dateType: 'date'` を整形できない `@kubb/plugin-faker` の `dateParser`、`include` / `exclude` / `override` の不正な正規表現（`'('` 等）。メッセージが挙げる箇所を直す。単一ファイルにはグループ化も分割もないので、`group` を外す、`sdk.mode: 'flat'` を使う、ディレクトリへ書く |
| `KUBB_INVALID_SERVER_VARIABLE` | server variable の値が `enum` で許可されない。enum が許す値を選ぶ、default を直す、enum をサーバーに合わせる |
| `KUBB_LEGACY_INPUT` | `input` が `{ path }` / `{ data }` ラッパー（v4 の形式）。`input: { path: './spec.yaml' }` を `input: './spec.yaml'`、`input: { data: spec }` を `input: spec` に置換 |
| `KUBB_LINT_FAILED` | 生成ファイルへのリンター処理が失敗（ファイルは書かれるが実行は失敗扱い）。リンターのインストールと設定を確認、生成ファイル向けにルールを調整、または `output.lint` を変更 |
| `KUBB_MISSING_DEPENDENCY` | プラグインが `dependencies` レコードで `optional: true` なしに別プラグインを挙げ、config に無い（`dependencies` 配列は順序付けのみでこのコードを出さない）。不足プラグインをインストールし `kubb.config.ts` の `plugins` に追加 |
| `KUBB_MODULE_NOT_FOUND` | Kubb または extension が実行時に読み込むパッケージが無い、またはインストール済みの版が動かない。メッセージが挙げるパッケージをインストールする。`caused by:` が読み込みエラーを示す |
| `KUBB_MOVED_TO_KIT` | `@kubb/core` から `defineResolver` / `addGenerator` などの resolver・generator・macro helper を呼んだ。これらは `@kubb/kit` へ移動済み（deprecations 参照）。`@kubb/kit` 5.23.1 はまだ core から import するため、新しい `@kubb/core` と並ぶとこのエラーになる。非推奨の `ctx.driver.getResolver(name)` も、`setResolver` の resolver を持たない plugin で報告する。helper は `kubb/kit` から import し、`ctx.driver.getResolver(name)` はテンプレートでは `ctx.getResolver(name)`、他のフックでは `kubb/kit` の `getResolver(name)` に置き換える。plugin が原因なら `pnpm update "@kubb/*"` で全 @kubb パッケージを同じ版にそろえる |
| `KUBB_NO_CONTEXT` | `useKubb()` などの `kubb/kit` composable が plugin フック（`setup`・`kubb:plugin:setup`・plugin の `hooks` マップのフック・visit フック）の外で実行された。`@kubb/core` の `defineExtension` で定義した plugin では `addTemplate()` / `setResolver()` / `addMacro()` / `setMacros()` も報告する。`setOptions()` / `useOptions()` / `injectFile()` は `setup` と `kubb:plugin:setup` 以外のフックで報告する。フック内（またはフックが await するコード内）で呼び、plugin は `kubb/kit` の `defineExtension` で定義する |
| `KUBB_PARSER_FAILED` | パーサーが生成ファイルの出力中に予期しないエラーを throw。パーサーオプションを確認。バグなら stack を添えて報告（`meta.issues` があれば `report:` リンク） |
| `KUBB_PATH_TRAVERSAL` | 解決した出力パスが出力ディレクトリの外に出る。生成パスを `output.path` 内、resolver の `file.path` を出力ディレクトリ内に保つ。仕様や `group.name` 由来の名前の `..` とパス区切りを拒否 |
| `KUBB_PLUGIN_FAILED` | プラグインが生成中に throw、または `ctx.error` で error を報告。プラグインオプションと `at:` ポインタのノードを確認。バグなら stack と再現する仕様断片を添えて報告。構造化エラーは `Diagnostics.Error` / `Diagnostics.report` |
| `KUBB_PLUGIN_NOT_FOUND` | 必須プラグインが config に無い、または `getResolver` に、設定済みプラグインでも提供済みでもない名前を渡した。必要なプラグインを `plugins` に追加（順序は不問）、または依存元プラグインを外す。`getResolver` は名前を直す。v5 では adapter が OpenAPI を読むため `@kubb/plugin-oas` は追加しない。`kubb init --plugins` は registry に無い id でも報告する |
| `KUBB_POST_GENERATE_FAILED` | `output.postGenerate` のコマンドが非ゼロ終了（フォーマット・lint の後に実行。ファイルは書かれるが実行は失敗扱い）。プロジェクトルートから手動実行し、バイナリ・綴り・設定を確認 |
| `KUBB_REF_NOT_FOUND` | `$ref` が存在しない定義、または Kubb が読めないファイル / URL を指す。定義またはファイルを追加するか `$ref` を修正し、[`kubb validate`](../commands/validate.md) を実行。URL 入力からローカルファイルへの `$ref` など、一部のローカル `$ref` ファイルは Kubb が拒否する（Studio runner のルールは configuration の「External `$ref` files」）。`x-` vendor extension 内の読めない `$ref` は Kubb が extension を読まず出力が変わらないため warning |
| `KUBB_ACCESS_REFUSED` | 実行の `security` ルールがローカルファイルまたはホストを拒否した。多くは `$ref` が指すものだが、URL / git の `input` や CLI 自身のリクエストでも報告される。`.env` や鍵などの secret ファイルは常に拒否。プロジェクト外のファイルや public でないホストは `security` が許可しない限り拒否される。ファイルをプロジェクト内に移す、スキーマをインライン化する、public URL で配信する。メッセージがホストを挙げる場合は [security](./security.md) の `net.allow` に追加する |
| `KUBB_REGISTRY_FAILED` | extension registry が使える extension リストを返さなかった。`KUBB_REGISTRY` を Kubb registry に向ける、または unset する |
| `KUBB_RENDER_FAILED` | JSX テンプレートが renderer の扱えないものを返した: `<Code>` / `<Raw>` の外のテキスト、`async` コンポーネントの Promise、React element。コンポーネントを同期に保ち、`jsxImportSource` を `@kubb/renderer-jsx` にし、テキストを `<Code>` / `<Raw>` で包む |
| `KUBB_STUDIO_BUILD_FAILED` | `kubb studio build` が出力をパッケージ化できない: サイズ上限超過・2 ファイルが同じパス・パスが長すぎる・`dist` ビルド失敗。メッセージの fix に従う（`include` / `exclude` で生成ファイルを減らす等） |
| `KUBB_STUDIO_COMMAND_REFUSED` | runner が Kubb Studio のコマンドを拒否した: permission が無い・別のコマンドが実行中・リクエストが不正。`kubb studio permissions` で permission を付与するか、実行中のコマンドを待つ |
| `KUBB_STUDIO_INCOMPATIBLE` | Kubb Studio が本 Kubb 版より新しい runner を必要とする。プロジェクトの `kubb` を更新する、または最新の `kubblabs/kubb-runner` image を pull する |
| `KUBB_STUDIO_NOT_PAIRED` | 本マシンが Studio URL 用の runner token を持たず、CI など、ここではペアリングできない。ブラウザーのあるマシンで `kubb studio pair` を実行。CI では `kubb studio build` または `KUBB_STUDIO_PAIRING_CODE` を使う |
| `KUBB_STUDIO_PROTOCOL` | Kubb Studio がペアリングまたは token リクエストに、runner が必要とするフィールドなしで答えた。後で再試行し、続くなら `@kubb/cli` を更新する |
| `KUBB_STUDIO_REFUSED` | Kubb Studio がペアリングコードまたは runner token を拒否した。コードは 1 回・5 分有効、token は期限切れまたは失効で使えなくなる。MCP クライアントがペアリングした runner は `kubb_pair_runner` ツールで新しいコードを取得し、それ以外は [`kubb studio pair`](../commands/studio.md) でペアリングし直す |
| `KUBB_STUDIO_WORKER_FAILED` | `kubb studio start` のワーカーが開始・停止・検証できない、または本プロジェクトで既に動いている。`kubb studio start` が表示する `worker.log` を読む。`kubb studio run` の前に `kubb studio stop` を実行。別プログラムがポートを使っているなら `KUBB_STUDIO_CONTROL_PORT` を設定 |
| `KUBB_UNKNOWN` | 固有コードを持たない未分類エラーのフォールバック。`kubb generate --reporter file` で `.kubb/` 配下のログを取得、または `--verbose`。メッセージと stack を確認し、不明なものは `Environment:` ブロックと共に報告（CLI 出力では未分類エラーに汎用の fix が出て docs URL は無い） |

### Warnings

| コード | 説明と修正 |
|--------|-----------|
| `KUBB_INVALID_SPEC` | ドキュメントが OpenAPI スキーマ検証に通らない。出力が不完全・不正になりうる。`kubb generate` が報告するのは adapter に `validate: true` があるときのみ（`@kubb/adapter-oas` の `validate` の既定は `false`）。`kubb validate` で全問題を列挙する、または adapter の `validate: false` で検査をスキップ。`kubb validate` は全問題を error として報告し終了コード 1 で終了する。`kubb validate` は問題の行・列も出力する（例 `at: openapi.yaml:8:9`） |
| `KUBB_DUPLICATE_OPERATION_ID` | 2 つの operation が `operationId` を共有しているため、後続のものに `_2` / `_3` … の接尾辞を付ける。生成された id も衝突する（`/a-b` と `/a/b` はどちらも `get_a-b`）。`get-pets` と `getPets` のように同じ生成名になる id も同一扱い。接尾辞は他の operation が宣言する id を取らない。各 operation に固有の `operationId` を与える |
| `KUBB_OUTPUT_PASSES_SKIPPED` | `output.format` / `output.lint` / `output.postGenerate` が設定されているが `storage` の名前が `fs` ではなく、ファイルがディスク上にあると判断できないため、それらのパスと output manifest をスキップする。ビルド後に自分でツールを実行するか、オプションを外す。`output.path` をディスクへ書くカスタム storage は名前 `fs` を使える |
| `KUBB_OUTSIDE_OUTPUT` | plugin が `output.path` と `shared.path` の外にファイルを書いた。Kubb は書くが `output.clean` は削除しない。plugin の `output.path` と `group.name` が作るパスをすべて `output.path` 内に保つ |
| `KUBB_SHARED_FILE_MISMATCH` | 同じ `shared.path` を使う config が 1 つの共有ファイルに異なる内容を生成し、最後に書いた config が勝つ。それらの config に同じ plugin オプションと banner を与える |
| `KUBB_ALIAS_CYCLE` | 互いを `$ref` するだけのスキーマがループを作り、生成する形が無い。Kubb は `unknown` に解決する。いずれかのスキーマに実際の定義を与えるか、ループを閉じる `$ref` を外す |
| `KUBB_DUPLICATE_DISCRIMINATOR` | 複数の `oneOf` / `anyOf` メンバーが `discriminator` プロパティを同じ値に固定し、値で分岐を選べない。Zod の `z.discriminatedUnion` は最初の parse で throw する。各メンバーに固有の値を与えるか、`discriminator` を外して形で照合する |
| `KUBB_PLUGIN_WARNING` | プラグインが `ctx.warn` で致命的でない警告を報告。メッセージを読み入力かプラグインオプションを調整。プラグイン作者は `Diagnostics.report` で安定コードと位置を付けられる |
| `KUBB_UNSUPPORTED_FORMAT` | 型マッピングを持たないスキーマ `format`（基底型にフォールバック）。対応フォーマットを使う、基底型で足りれば省略、カスタムパーサー / プラグインでマップ。plugin が既にその format を処理している場合は `diagnostics.ignore` にコードを追加する。各 format は件数付きで最初に使うスキーマで 1 回だけ報告される |

### Info

| コード | 説明と修正 |
|--------|-----------|
| `KUBB_DEPRECATED` | 参照先のスキーマ・operation が `deprecated`。可能なら移行。生成は変わらず、通知は毎回出うる |
| `KUBB_PERFORMANCE` | プラグインの経過時間（ビルド中にプラグインごとに 1 つ）。ターミナル診断としては表示されない。`kubb generate --verbose` でタイミングを確認。合計は生成時間で、config 読み込み・format・lint・post-generate は含まない |
| `KUBB_PLUGIN_INFO` | プラグインが `ctx.info` で情報メッセージを報告。対応不要。サマリーと JSON レポートに現れる |
| `KUBB_UPDATE_AVAILABLE` | 実行中より新しい Kubb が npm に公開されている。[`kubb self-update`](../commands/self-update.md) を実行し、続けて extension に [`kubb update`](../commands/update.md) を実行する。npm への問い合わせは 24 時間に最大 1 回で、結果を `KUBB_HOME`（既定 `~/.kubb`）に保存するため、通知は問い合わせしない実行でも出る。`kubb generate` はこのコードを報告する。`generate` と `self-update` 以外の全コマンドと `kubb --version` / `kubb --help` は `Update available: v5.14.2 → v5.34.0. Run kubb self-update to update.` を stderr に出す（stderr が端末でない場合・AI コーディングエージェントが実行している場合・`--json` / `--reporter json` では出さない）。CI（`CI` / `GITHUB_ACTIONS` 等の変数で検出）ではチェックしない。npm が応答しなければ次の間隔まで再問い合わせしない |

## マシン可読出力

```bash
kubb generate --reporter json
```

安定したレポートを stdout に JSON 配列で出力する（config ごとに 1 レポート。単一 config でも `[ ... ]`）。CI がターミナル出力のスクレイピングなしで診断を読める。

| フィールド | 内容 |
|-----------|------|
| `name` | config 名（無名なら空） |
| `status` | 実行結果（例: `"failed"`） |
| `plugins` | `{ passed, failed: [...], total }` |
| `counts` | `problem` 診断の severity 別合計 `{ errors, warnings, infos }` |
| `filesCreated` / `filesUnchanged` / `filesFromLockfile` / `dryRun` / `durationMs` / `output` | 生成ファイル数・変更なしファイル数・lockfile から取ったファイル数・dry run か・所要時間・出力先 |
| `versions` | Kubb の版と、`kubb-extension.json` を同梱する各パッケージのインストール済み版（Kubb Studio も run に同じ一覧を返す） |
| `timings` | プラグイン別所要時間（遅い順） |
| `fileChanges` | 収集された場合のファイル・行の変更 |
| `files` | 収集された場合、追加・変更・削除された各ファイルを `{ path, status, additions, deletions }`（パス順、`path` は `root` 相対）で。`--check` では `check.files` を参照 |
| `check.changed` | `--check` 時: ディスク上の出力が古ければ `true` |
| `check.files` | `--check` 時: 古い各ファイルを `files` と同じ形で。`status` は `added` / `modified` / `deleted` |
| `check.lockfile` | `--check` 時: フォーマット済みファイルを比較できない理由。`missing`、または `--no-lockfile` による `disabled` |
| `diagnostics` | `code` / `severity` / `message` / `title` / `cause` / `location` / `help`（診断自身の fix、なければカタログの fix）/ `docsUrl`。加えて `position`（ローカル spec ファイル上の `{ file, line, column }`、adapter が位置を特定できる場合）、`plugin`（報告した plugin）、`issues`（クラッシュした extension の issue tracker）、`causes`（ラップされたエラーのメッセージ）、`stack`（クラッシュの stack）。`docsUrl` は本ページの項目を指し、`KUBB_UNKNOWN` には無い |

config が読み込めない場合、配列は `name` / `status: "failed"` / `counts` / `diagnostics` を持つ 1 エントリになる。クラッシュのコードは `KUBB_UNKNOWN` / `KUBB_INTERNAL_ERROR` / `KUBB_PLUGIN_FAILED` / `KUBB_ADAPTER_FAILED` / `KUBB_PARSER_FAILED`。エラーがあれば終了コードは 1（`--check` では 2）。他の reporter は `kubb generate --reporter` を参照。

## Notes

- Source: https://kubb.dev/docs/5.x/reference/diagnostics （kubb@5.40.0 の docs/5.x/reference/diagnostics.md、取得日 2026-12-10）
- Migration (5.20 → 5.40): 新規コード `KUBB_ACCESS_REFUSED`（`security` オプション, 5.29.0, #4842）、`KUBB_INVALID_CONFIG`（5.29.0, #4832）、`KUBB_DUPLICATE_OPERATION_ID`（5.25.1, #4771）、`KUBB_SHARED_FILE_MISMATCH` / `KUBB_OUTPUT_PASSES_SKIPPED` / `KUBB_OUTSIDE_OUTPUT`（5.25.1, #4774, #4778）、`KUBB_MOVED_TO_KIT`（5.23.2, #4698）、`KUBB_RENDER_FAILED`（5.29.0, #4834）。`KUBB_CONFIG_*` / `KUBB_INSECURE_URL` / `KUBB_INVALID_ARGUMENT`（終了コード 2, 5.33.0, #4905）/ `KUBB_MODULE_NOT_FOUND` / `KUBB_REGISTRY_FAILED` / `KUBB_STUDIO_*`（`KUBB_STUDIO_REFUSED` は 5.28.5, #4824）は docs diff 5.20 → 5.40 と `@kubb/core` 5.40.0 の `diagnosticCatalog` による（changelog に個別の導入記録が無いものを含む）
- Migration (5.20 → 5.40): `@kubb/adapter-oas` の `validate` の既定が `false` になった（5.29.3, #4856）。`KUBB_INVALID_SPEC` は `validate: true` でのみ報告され、`kubb validate` は 3.2 ドキュメントも検査する（5.29.0, #4833）。`kubb studio --allow-file-refs` は削除され `security` に置き換わった（5.29.0, #4842）。sandbox / global の agent 種別は削除済み（5.29.4, #4862）。Studio の agent は runner に改名された（5.34.0, #4918）
- Source inconsistency: 公式ページは `KUBB_INVALID_SPEC` を `validate: true` のときのみ報告されると述べ、`@kubb/core` 5.40.0 の `diagnosticCatalog.invalidSpec.fix` は `set validate: false on the adapter to skip the check` と書く（既定が `true` のように読める）。本ページは公式ページと changelog（#4856）に従う
- Added since 5.11: `KUBB_GIT_INPUT_FAILED`, `KUBB_INLINE_FAILED`, `KUBB_ALIAS_CYCLE`, `KUBB_DUPLICATE_DISCRIMINATOR`（docs diff 5.11 → 5.20）
- v5 の移行で変わったコード: `KUBB_HOOK_FAILED` は `KUBB_POST_GENERATE_FAILED` に、`input: { path }` は `KUBB_LEGACY_INPUT`
- プラグイン開発者が独自の診断エラーを構築するための `Diagnostics` 名前空間（`Diagnostics.Error`、`Diagnostics.hasError` 等）は Kit API 側のトピック（[kit-api.md](./kit-api.md)）で扱う。本ページはビルド時に発生しうる診断コードの一覧

## Related

- [kit-api](./kit-api.md)
- [security](./security.md)
- [deprecations](./deprecations.md)
