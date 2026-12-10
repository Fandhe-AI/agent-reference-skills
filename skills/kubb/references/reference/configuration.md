# Configuration (kubb.config.ts)

`kubb.config.ts` は Kubb の実行を制御する（読む spec・書き込み先・実行する plugin）。`defineConfig` の呼び出しを default export する。引数はオブジェクト、その Promise、配列、またはそれらのいずれかを返す関数。

## Signature / Usage

```typescript
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'

export default defineConfig({
  name: 'petStore',
  input: './petStore.yaml',
  output: { path: './src/gen' },
  plugins: [pluginTs()],
})
```

Kubb は `--config` のファイル、なければ作業フォルダーまたは親の最初の `kubb.config.ts` かその変種（`.kubbrc.ts` 等）を読み込む。詳細は下記 Config loading。

## Config formats

- 単一オブジェクト: 上記の形。`defineConfig` は config の Promise も受け付ける
- 関数: 実行方法（watch モード等）に依存する場合

```typescript
import { defineConfig } from 'kubb/config'

export default defineConfig(({ watch }) => ({
  input: './petStore.yaml',
  output: { path: './src/gen', clean: !watch },
}))
```

関数が受け取る CLI コンテキスト:

| Name | Type | Description |
|------|------|-------------|
| `input` | `string \| undefined` | `kubb generate <input>` の位置引数。指定時は `config.input` を上書き |
| `watch` | `boolean \| undefined` | watch モードで `true` |
| `logLevel` | `'silent' \| 'info' \| 'verbose' \| undefined` | 現在の `--log-level` |
| `reporters` | `Array<ReporterName> \| undefined` | `--reporter` の reporter 名（例 `['json']`）。フラグなしでは `undefined` |
| `config` | `string \| undefined` | `--config` フラグの値、または `undefined`（CLI が config ファイルを自動検出した場合） |

- 配列: 複数 spec を 1 コマンドで生成する。関数が配列を返してもよい。export（または関数の戻り値）が config オブジェクトでも非空配列でもなければ `KUBB_INVALID_CONFIG` で停止する。spec が同じスキーマを定義するときは `shared` を設定するとそれらを 1 回だけ生成する

```typescript
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'

export default defineConfig([
  { name: 'petStore', input: './petStore.yaml', output: { path: './src/gen/petStore' }, plugins: [pluginTs()] },
  { name: 'stripe', input: './stripe.yaml', output: { path: './src/gen/stripe' }, plugins: [pluginTs()] },
])
```

## Defaults

`kubb/config` の `defineConfig` と `kubb` の `createKubb` が省略時に補う値。素の `@kubb/core` エンジンが補うのは `root` / `storage` / `output.format` / `output.lint` / `output.defaultBanner` のみ。

| Field | Default |
|-------|---------|
| `input` | なし。adapter があれば必須 |
| `output.path` | なし。必須 |
| `output.clean` | `false` |
| `root` | config ファイルのフォルダー（`.config/` / `configs/` 内の config ならその 1 つ上）。`createKubb` を自前で呼ぶ場合は `process.cwd()` |
| `adapter` | `adapterOas()`（同梱 OpenAPI adapter） |
| `parsers` | `[parserTs(), parserTsx(), parserMd()]` |
| `reporters` | `[cli, json, file, html]` |
| `plugins` | 未指定時に `pluginBarrel()` を末尾に追加 |
| `storage` | `fsStorage()` |
| `output.barrel` | `false`（root の `index.ts` は書かれない。各 plugin は自身の既定 `output.barrel` で自前の barrel を書く） |
| `output.format` | `false` |
| `output.lint` | `false` |
| `output.defaultBanner` | `'simple'` |

bundler 連携は `defineConfig` と同じ既定を適用する。実行サマリーは出力するが `json` / `file` / `html` reporter は実行しない。

## Options / Props

### Top-level

| Name | Type | Description |
|------|------|-------------|
| `name` | `string` | この config の名前。CLI が実行の見出しとして入力とともに表示（例 `petStore ./petStore.yaml`）。未指定は `kubb` と表示 |
| `input` | `string \| Record<string, unknown>` | spec の場所: ローカルパス / URL / git リポジトリ内のファイル / インライン OpenAPI（JSON・YAML 文字列）/ パース済みオブジェクト。adapter 設定時は必須。`defineConfig` は常に adapter を設定するため `input` なしは `KUBB_INPUT_REQUIRED` で停止。`adapter` なしの plugin-only モードは `@kubb/core` の `createKubb` のみ |
| `output` | `object` | 出力先と書き込み方法（下表） |
| `plugins` | `Array<Plugin>` | プラグイン配列。依存先が先に実行される。必須の依存が欠けると `KUBB_MISSING_DEPENDENCY` で失敗 |
| `shared` | `{ path: string }` | `defineConfig([...])` の複数 config が同一に定義するスキーマの出力先ディレクトリ。各スキーマを `path`（`root` 基準）の下に 1 回だけ書き、他の生成ファイルはそこから import する。共有する全 config に同じ値を渡す（下記 shared） |
| `adapter` | `Adapter` | 入力を universal AST に変換する（例 `adapterOas()`）。`defineConfig` の既定は `kubb` 同梱の `adapterOas()`。`adapterOas({ validate: true })` のようにオプションを渡すには、`kubb` が re-export しない `@kubb/adapter-oas` をインストールして import する |
| `parsers` | `Array<Parser>` | ファイルノードをソーステキストに変換する。各 parser は `extNames` で担当拡張子を宣言。渡したリストは既定を置換する |
| `storage` | `Storage` | 生成ファイルの永続化先。既定 `fsStorage()`（ディスク）。`kubb/kit` の `memoryStorage()` はメモリに保持する |
| `root` | `string` | プロジェクトルート（絶対、または config ファイル基準の相対）。`input` と `output.path` はこれを基準に解決。既定は config ファイルのフォルダー（`.config/` や `configs/` 内の config ならその 1 つ上） |
| `reporters` | `Array<Reporter>` | 利用可能な reporter。既定 `[cli, json, file, html]`。`--reporter` が実行するものを選び既定は `cli`（対話端末の外、CI や AI エージェントが実行する場合はプレーンテキストを出力）。HTML は `--reporter html` で選択したときのみ実行 |
| `diagnostics` | `{ ignore?: Array<string> }` | 非表示にする診断コード。`ignore` に列挙した code の warning / info を、端末・レポート・`safeBuild().diagnostics` から落とす。error は表示され実行も失敗させる |
| `security` | `{ read?: boolean \| { allow?: string[]; deny?: string[] }; net?: boolean \| { allow?: string[]; deny?: string[] } }` | `$ref` が読めるローカルファイル（`read`）とホスト（`net`）を制限する。未設定なら `kubb generate` は全ファイル・全ホストを読む。設定すると組み込みルール（`root` 内のファイル・public ホストのみ・`.env` などの secret は常に拒否）から始める。拒否は `KUBB_ACCESS_REFUSED` で失敗（[security](./security.md)） |

入力文字列が `{` / `[` で始まる、複数行、または YAML の `openapi:` / `swagger:` で始まる場合はインライン内容として扱う。`git+` で始まる文字列は git 入力。それ以外はファイルパスまたは URL（相対パスは `root` 基準で、インライン内容・パース済みオブジェクト内の相対 `$ref` ファイルも `root` 基準。URL 入力の `$ref` はローカルファイルを読まない）。

git 入力は `git+<repo>#<ref>:<path>` 形式。`<ref>` はブランチ・タグ、またはホストが SHA 指定 fetch を許す場合は完全なコミット SHA（GitHub / GitLab は可）。`<ref>:` を省略すると既定ブランチ。Kubb は一時フォルダーへ shallow `git fetch` するため `PATH` 上の `git` が必要で、private リポジトリは自身の git 認証情報を使う。

```typescript
import { defineConfig } from 'kubb/config'

export default defineConfig({
  input: 'git+https://github.com/org/api.git#v2:specs/openapi.yaml',
  output: { path: './src/gen' },
})
```

### output

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `output.path` | `string` | — (required) | 生成ファイルのディレクトリ。絶対または `root` 基準 |
| `output.mode` | `'file' \| 'directory'` | `output.path` の形に従う | plugin の `output` に設定する（root の `output` ではない）。`'file'` は単一ファイル（`output.path` に拡張子が必要）、`'directory'` は operation / schema ごとに 1 ファイル |
| `output.clean` | `boolean` | `false` | 再生成前に `output.path`（`shared` 設定時はその共有ディレクトリも）を空にする。`output.path` がプロジェクトルートまたはその親なら `KUBB_CLEAN_ROOT` で停止する |
| `output.format` | `'auto' \| 'prettier' \| 'biome' \| 'oxfmt' \| false` | `false` | 各生成ファイルに適用する formatter。`'auto'` は oxfmt → Biome → Prettier の順に検出 |
| `output.lint` | `'auto' \| 'eslint' \| 'biome' \| 'oxlint' \| false` | `false` | 生成後の linter。`'auto'` は oxlint → Biome → ESLint の順に検出 |
| `output.postGenerate` | `Array<string \| { name?: string; command: string }>` | — | format / lint 後に `root` から順に実行するコマンド（型チェック等）。`{ name, command }` は CLI 出力でステップにラベルを付ける。シェルを使わず実行し、`--config="my config.json"` のように引用符は 1 引数にまとめるが、`&&`・パイプ・`VAR=1 cmd`・glob は通常のテキスト扱い。ステップをつなぐには `npm run <script>` を使う。format・lint・`postGenerate` はエラーのないビルドの後にのみ実行され、失敗は `KUBB_FORMAT_FAILED` / `KUBB_LINT_FAILED` / `KUBB_POST_GENERATE_FAILED` |
| `output.barrel` | `{ type: 'all' \| 'named' } \| false` | `false` | `output.path` の root `index.ts`。plugin は自身の `output` に `barrel` が無いときのみこの値を継承 |
| `output.defaultBanner` | `'simple' \| 'full' \| false` | `'simple'` | 各ファイル先頭の自動生成バナー。`'full'` は `Source` / `Title` / `OpenAPI spec version` を追加 |
| `output.banner` | `string \| ((meta: BannerMeta) => string)` | — | 個別 plugin に設定。root の `output` は `defaultBanner` のみ |
| `output.footer` | `string \| ((meta: BannerMeta) => string)` | — | `banner` と同型で末尾に追加 |

`BannerMeta` は document の `InputMeta`（`title` / `description` / `version` 等）を拡張し、次を持つ:

| Name | Type | Description |
|------|------|-------------|
| `filePath` | `string` | 生成中ファイルの完全な出力パス |
| `baseName` | `string` | ファイル名のみ（例 `stocks.ts`） |
| `isBarrel` | `boolean` | `index.ts` barrel なら `true` |
| `isAggregation` | `boolean` | group の `[dir]/[dir].ts` 集約ファイルなら `true` |

```typescript
pluginTs({ output: { path: 'types.ts' } }),
pluginAxios({ output: { path: 'clients', mode: 'directory' }, group: { type: 'tag' } }),
```

```typescript
output: {
  path: './src/gen',
  postGenerate: [{ name: 'types', command: 'npm run typecheck' }, 'biome check --write ./src/gen'],
},
```

## Notes

- `clean: true` は出力ディレクトリ全体を削除する。専用の出力フォルダでのみ使うこと
- `mode` は通常指定不要（拡張子ありのパス = 単一ファイル、なし = ディレクトリ）。generator plugin の既定は拡張子なし（例 `'types'`）だが `@kubb/plugin-redoc` のみ単一ファイル `'docs.html'`。`group` は推論されたディレクトリモードで動く。ファイルモード（明示・拡張子からの推論とも）と `group` の併用は `KUBB_INVALID_PLUGIN_OPTIONS` でビルド停止
- barrel の `index.ts` はデフォルトでは banner なし。plugin が `output.banner` を設定すると `isBarrel: true` で関数が実行される
- adapter / parser / storage をカスタムする例: `adapterOas({ validate: true })`、`parsers: [parserTs(), parserTsx()]`、`storage: memoryStorage()`（`kubb/kit` から import）
- Source: https://kubb.dev/docs/5.x/reference/configuration （kubb@5.40.0 の docs/5.x/reference/configuration.md、取得日 2026-12-10）
- Migration (5.20 → 5.40): `shared: { path }` は 5.22.0 で追加（#4352）。`diagnostics: { ignore }` は 5.25.0（#4759）。`security` は 5.29.0（#4842、`kubb studio --allow-file-refs` は同時に削除）。config が無い・`output.path` が無い・未知の `output.format` / `output.lint` は `KUBB_INVALID_CONFIG`、不正な `include` / `exclude` / `override` は `KUBB_INVALID_PLUGIN_OPTIONS` で失敗（5.29.0, #4832）。`output.postGenerate` は引用符付き引数を 1 引数に保つ（5.29.0, #4834）。`adapterOas` は `validate: true` のときだけ spec を検査する（5.29.3, #4856）。`--reporter json` の `versions` / `files`（5.32.0, #4895）。`reporters` の CI / AI エージェント向けプレーン出力（5.32.0 / 5.33.0, #4895, #4904）。Config loading・`kubb validate` の adapter 選択・External `$ref` files・Defaults の `input` / `output.path` / `output.clean` 行は docs diff 5.20 → 5.40 による（changelog に個別記録なし）
- Source inconsistency: 公式の `security` の型は `read` / `net` を `{ allow?, deny? }` のみとして示すが、[security](./security.md) ページと `@kubb/core` 5.40.0 の型定義（`dist/index.d.ts` の `SecurityRead` / `SecurityNet`）は `read.extensions`、`net.public`、`net.proxy`、`net.transport` も持つ。上表の型は公式ページの記載のまま
- Source inconsistency: 公式ページは `root` の既定を config ファイルのフォルダーとするが、`@kubb/core` 5.40.0 の型定義の `UserConfig.root` の doc コメントは `@default process.cwd()` のまま。公式ページは config ファイルなしの `createKubb` が `process.cwd()` を使うと述べる。上の Defaults 表は公式ページに従う
- Migration (5.11 → 5.20): the default `root` changed from `process.cwd()` to the folder of the config file; `input` accepts git inputs (`git+<repo>#<ref>:<path>`); the bare `@kubb/core` engine now applies `root`, `storage`, `output.format`, `output.lint`, and `output.defaultBanner`; bundler integrations apply the same defaults as `defineConfig` (docs diff 5.11 → 5.20, see also the Kubb changelog)
- The `input` requirement above is stated for `kubb generate` / `createKubb`. The import integrations say a config without `input` only serves `*.openapi.yaml` imports (integrations/overview "Import a spec", openapi-import: "Leave `input` out to import specs only"). Both statements are kept as published; omit `input` only for import-only configs and keep it for `kubb generate` (Source: https://kubb.dev/docs/5.x/integrations/openapi-import, kubb@5.40.0, retrieved 2026-12-10)

### shared

`shared` は配列 config の複数エントリが同じスキーマを定義するときの出力先。各 config に同じ値を渡す:

```ts
import { defineConfig } from 'kubb/config'
import { pluginTs } from '@kubb/plugin-ts'
import { pluginZod } from '@kubb/plugin-zod'

const shared = { path: './src/gen/common' }

export default defineConfig([
  {
    input: './animals.json',
    output: { path: './src/gen/animals' },
    shared,
    plugins: [pluginTs(), pluginZod()],
  },
  {
    input: './fruits.json',
    output: { path: './src/gen/fruits' },
    shared,
    plugins: [pluginTs(), pluginZod()],
  },
])
```

`animals.json` と `fruits.json` がどちらも `Name` を定義する場合、Kubb は `src/gen/common/types/Name.ts` を 1 回だけ書き、`src/gen/animals/types/Animal.ts` がそれを import する。

- config 間で定義が異なるスキーマは、最大の一致グループが共有し、他は自前のコピーを保ち、Kubb が名前付きで警告する
- `output.mode: 'file'` または独自の `file.path` の plugin は何も共有しない。管理された Studio runner も同様
- barrel は config が定義する共有スキーマを re-export する。共有ディレクトリには barrel が付かない
- `output.format` / `output.lint` / `output.clean` は共有ディレクトリにも適用される
- `path` はどの `output.path` の外に置き、config 間で plugin オプションをそろえる。2 つの config が共有ファイルを異なる内容で書くと Kubb が警告し（`KUBB_SHARED_FILE_MISMATCH`）、最後の config が勝つ

### Config loading

`--config` なしの `kubb generate` は config ファイルを探し、その default export を entry ごとの config にする。

- 各フォルダーで `.kubbrc.*` が `kubb.config.*` より先、フォルダー自身がその `.config/` と `configs/` サブフォルダーより先
- 拡張子は `.ts`, `.mts`, `.cts`, `.js`, `.mjs`, `.cjs` の順に試す
- 何も一致しなければ CLI は停止して `kubb init` を勧める（`KUBB_CONFIG_NOT_FOUND`）
- `root` なしのとき root は config ファイルのフォルダー（`.config/` / `configs/` 内ならその親）。相対 `root` はそのフォルダーから解決。config ファイルなしの `createKubb` は `process.cwd()`
- `kubb generate` なしでは Defaults の一部のみ適用: `@kubb/core` の `createKubb` は `root` / `storage` / `output.format` / `output.lint` / `output.defaultBanner` の既定のみ。ビルドツール連携は `defineConfig` の既定を適用するが、summary reporter のみ実行する
- `kubb add` / `kubb update` / `kubb list` / `kubb remove` は `kubb generate` と同じ方法で config を探す

`kubb validate` は見つけた config から adapter を選ぶ:

| Situation | Adapter |
|-----------|---------|
| config を見つけた、または渡した | 各エントリの adapter。ローカルパスはエントリの `root`、なければ現在のフォルダーから解決 |
| config エントリに adapter が無い | なし。コマンドは失敗する |
| config が無い、または見つけた config が読み込めない | `@kubb/adapter-oas`。`--config` のファイルが読み込めなければコマンドは失敗する |

同じ adapter と input を繰り返す配列 config は、その組を 1 回だけ検査する。URL・git input はそのまま渡す（git input は一時フォルダーへ fetch・検査・削除）。

### External `$ref` files

- 相対 `$ref` は input ファイルのフォルダーから解決する
- object / インライン input にはファイルが無いため、`root` から解決する
- OpenAPI 3.2 の `$self` は基準を変える
- URL input と `$ref` の URL への各リクエストは 30 秒で停止する

`$ref` が読めるものは Kubb の実行場所で決まる:

| Run | Local `$ref` files | `$ref` URLs |
|-----|--------------------|-------------|
| `kubb generate`（`security` なし） | 任意のファイル | 任意のホスト |
| `kubb generate`（`security` あり） | ルールが許すもの | ルールが許すもの |
| URL input | なし（取得した spec はローカルファイルを読めない） | 上記と同じ |
| `security` なしの self-hosted Kubb Studio runner | プロジェクトまたは input のフォルダー内のファイル | public ホストのみ |
| hosted（managed）Kubb Studio runner | git input のリポジトリ内のファイル | public ホストのみ |

public ホストの定義は [security](./security.md)。Kubb はリダイレクトも同じルールで検査する。拒否された `$ref` は、ファイルをプロジェクト内へ移す、スキーマをインライン化する、または（hosted runner を除き）`security` の `read` でフォルダーを、`net.allow` でホストを許可して直す。

## Related

- [plugin-options](./plugin-options.md)
- [diagnostics](./diagnostics.md)
- [kit-api](./kit-api.md)
- [security](./security.md)
- [permissions](./permissions.md)
