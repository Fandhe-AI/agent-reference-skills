# kubb（CLI）

OpenAPI 仕様からコードを生成する Kubb の CLI ツール（Kubb 5.40.0 / docs 5.x reference/commands）。CLI のパッケージ名は `kubb`（v4 の `@kubb/cli` は不要）。`kubb` パッケージに CLI・コアランタイム・OpenAPI adapter・TypeScript/TSX/Markdown パーサーが同梱される。

## インストール

```bash
npm install --save-dev kubb
pnpm add -D kubb
bun add -d kubb
yarn add -D kubb
```

`npx kubb init` で直接ウィザードを起動することもできる。各コマンドの詳細は commands カテゴリ（[init](../commands/init.md) / [generate](../commands/generate.md) / [validate](../commands/validate.md) / [studio](../commands/studio.md) / [add](../commands/add.md) / [update](../commands/update.md) / [list](../commands/list.md) / [search](../commands/search.md) / [remove](../commands/remove.md) / [self-update](../commands/self-update.md)）を参照。

## コマンド一覧（v5）

```text
USAGE:
  kubb <command> [options]
```

引数なしの `kubb` は `kubb generate` を実行する。`kubb --help` が全コマンドと `generate` のオプションを表示する。

| コマンド | 説明 |
|---------|------|
| `kubb init` | 設定の作成・プラグインのインストール・最初の生成まで行う対話ウィザード。`--input` / `--output` / `--plugins` でプロンプトをスキップ |
| `kubb generate [input]`（または `kubb`） | `kubb.config.ts` に基づきコード生成パイプラインを実行。デフォルトコマンド |
| `kubb validate <input>` | 生成せず、設定済みアダプターで spec を検証 |
| `kubb add [ids...]` | Kubb レジストリから plugin / adapter / parser をレビュー済みバージョンでインストール。plugin / parser は `kubb.config.ts` に追加、adapter は追加すべきコードを表示 |
| `kubb update [ids...]` | インストール済み拡張をレジストリが pin するバージョンへ更新 |
| `kubb list` | インストール済み拡張と更新の有無を一覧 |
| `kubb search <query>` | plugin / adapter / parser をレジストリから単語で検索 |
| `kubb remove [ids...]` | plugin / parser を `kubb.config.ts` から削除し、そのパッケージをアンインストール |
| `kubb studio [action]` | プロジェクトを Kubb Studio に接続 |
| `kubb self-update` | Kubb CLI を最新版へ更新 |

各コマンドは `--help` で詳細を表示する（`kubb --help`、`kubb add --help` など）。

### 拡張コマンド（add / update / list / search / remove）の共通規則

- registry id は `<owner>/<slug>`（例: `acme/plugin-graphql`）。bare な `<slug>`（`plugin-zod`）は `kubb-labs/<slug>`。両部とも小文字と数字を単一ハイフンで連結し、他の形はエラー。未知の id では `add` / `remove` が `No extension named <id>` と近い id を最大 3 件表示する。
- バージョンは npm のバージョンなら `<package>@<version>`、GitHub release なら `github:<owner>/<repo>#<commit>` でインストールされる。`add` / `update` は、インストール済みの Kubb または Node.js に対応しない extension を拒否する。
- インストール済み extension は、カレントフォルダーの `package.json` の `dependencies` / `devDependencies` から探す。config は `--config`、無ければ探索規則（configuration の How Kubb loads a config）。複数 config エントリでは `add` / `remove` が最初のエントリを編集する。パッケージマネージャーは `package.json` の `packageManager`、次にロックファイル、無ければ `npm`（`npm` / `pnpm` / `yarn` / `bun`）。`add` / `init` / `update` は extension を dev dependency に、plugin のランタイムライブラリ（`runtimeDependencies`）を dependency にインストールする。

### `kubb init`

```bash
npx kubb init
```

| オプション | デフォルト | 説明 |
|-----------|----------|------|
| `-y, --yes` | `false` | 全プロンプトと確認表示をスキップしデフォルト値を使用。既存の `kubb.config.ts` を上書き |
| `-i, --input <path>` | `./openapi.yaml`（最初に見つかった spec） | OpenAPI 仕様のパス |
| `-o, --output <path>` | `./src/gen` | 生成先ディレクトリ |
| `--plugins <ids>` | `plugin-ts` | インストールするプラグインの registry id またはショートネーム（`ts,zod` など）のカンマ区切り。registry に無い id は `kubb init` を停止させる |
| `--dry-run` | `false` | パッケージのインストール・ファイル書き込み・生成を行わずウィザードをプレビュー |

### `kubb generate`

```bash
kubb generate [OPTIONS] [input]
npx kubb generate ./openapi.yaml
```

| オプション | デフォルト | 説明 |
|-----------|----------|------|
| `[input]` | — | OpenAPI ファイルパス・URL・git 入力（`git+<repo>#<ref>:<path>`）。config の `input` を上書き |
| `-c, --config <path>` | — | 設定ファイルのパス |
| `-l, --log-level <level>` | `info` | `silent` / `info` / `verbose` |
| `-w, --watch` | `false` | ローカルの入力ファイル変更時に再生成（URL / git 入力は 1 回のみ） |
| `--verbose` | `false` | ログレベルを `verbose` に上書き |
| `-s, --silent` | `false` | ログレベルを `silent` に上書き |
| `--reporter <names>` | `cli` | レポーターをカンマ区切りで指定（`cli` / `json` / `file` / `html`）。`config.reporters` を上書き |
| `--dry-run` | `false` | ファイルを書かずにプレビュー |
| `--check` | `false` | 何も書かず、ディスク上の生成ファイルが古ければ終了コード 1 |
| `--force` | `false` | up to date でも生成・フォーマット・lint を行う |
| `--no-lockfile` | `false` | `kubb-lock.json` を読み書きしない |

詳細は [generate](../commands/generate.md)。

### `kubb validate`

```bash
kubb validate <input>
```

`<input>`（必須）は検証対象 spec のパス・URL・git 入力。config のアダプターで検証し（config が無ければ `@kubb/adapter-oas`）、`--config` / `-c` で config を、`--reporter cli|json` でレポートを指定できる。spec が無効なら終了コード 1。

### `kubb studio`

プロジェクトを Kubb Studio に接続してブラウザーから生成する。`[action]` は `start`（バックグラウンド）/ `run`（端末、アクション無しの既定）/ `stop` / `pair` / `unpair` / `list` / `permissions` / `build` / `push`。権限は `--allow-*` フラグ（`--allow-read` / `--allow-read-input` / `--allow-write` / `--allow-config-edit` / `--allow-add` / `--allow-update` / `--allow-remove` / `--allow-input-edit` / `--allow-exec`）で省略でき、`--url` で Studio の URL、`--no-open` で承認ページを開かない。詳細は [studio](../commands/studio.md)。

## グローバルフラグ

| フラグ | エイリアス | デフォルト | 説明 |
|--------|-----------|-----------|------|
| `--help` | `-h` | `false` | コマンドのヘルプ（`kubb add --help` など） |
| `--version` | `-v` | `false` | CLI のバージョン |

## 環境変数

| 変数 | 使用コマンド | 説明 |
|------|-------------|------|
| `KUBB_DISABLE_TELEMETRY` | 全コマンド | 匿名使用テレメトリと通知を無効化（`1` または `true`） |
| `DO_NOT_TRACK` | 全コマンド | `KUBB_DISABLE_TELEMETRY` と同じ |
| `KUBB_DEBUG` | 全コマンド | ソースマップを有効にしスタックトレースを元のソースに対応させる（`1` または `true`）。起動が遅くなる |
| `CI` | 全コマンド | `false` / `0` 以外の値で CI 実行とみなす: プレーン出力・更新チェック無し・Studio のブラウザーペアリング無し（`KUBB_STUDIO_PAIRING_CODE` は有効）。`GITHUB_ACTIONS` / `GITLAB_CI` など各プロバイダーの変数も該当 |
| `KUBB_HOME` | 全コマンド | 更新チェックと Studio の認証情報・ワーカー状態・ログのフォルダー。既定 `~/.kubb` |
| `KUBB_REGISTRY` | `init` / `add` / `update` / `list` / `search` / `remove` | レジストリのベース URL。`https://`、または `localhost` / `127.0.0.1` / `[::1]` の `http://`。既定 `https://kubb.dev/registry` |
| `KUBB_TOKEN` | `studio build` | 組織の CI API キー |
| `KUBB_BUILD_PATH` | `studio build` / `studio` | プロジェクトに `@kubb/build` が無いとき読み込むフォルダー |
| `KUBB_STUDIO_PAIRING_CODE` | `studio start` / `studio pair` | 1 回限りのペアリングコード。ブラウザー無しでペアリング |
| `KUBB_STUDIO_CONTROL_PORT` | `studio start` | バックグラウンドワーカーの loopback ポート（1024〜65535） |
| `KUBB_RUNNER_MAX_GENERATIONS` | `studio` | Studio 用に runner が保持する直近の生成数。既定 `8` |
| `KUBB_RUNNER_MAX_GENERATIONS_MB` | `studio` | 保持する生成のサイズ上限（MB）。既定 `100` |

## 終了コード

| コード | 条件 |
|-------|------|
| `0` | コマンドが成功 |
| `1` | コマンドが失敗 |
| `2` | フラグ・引数・環境変数が不足または不正（未知のフラグなど）。`kubb generate --check` が `1` を「古い」に使えるよう分けている |
| `130` | Ctrl+C または `SIGINT` |
| `143` | `SIGTERM` |

## Notes

- v5 でコマンドは 10 個（init / generate / validate / studio / add / update / list / search / remove / self-update）。旧 `kubb start`（SSE ストリーミングサーバー）と `kubb agent` は現行のコマンド一覧に無い。`kubb mcp` は 5.32.0 で削除された（[mcp.md](./mcp.md)）
- `kubb generate --debug` は v5 で削除され `--reporter file` に置き換わった（migration-guide.md）
- テレメトリは各コマンド実行後に送信される。AI コーディングエージェントが実行したときは通知を出さない（5.32.0, #4896）。`KUBB_DISABLE_TELEMETRY=1` で無効化（詳細は [telemetry.md](../getting-started/telemetry.md)）
- Migration (5.20 → 5.40): `kubb studio login` / `logout` は `pair` / `unpair`、`connect` は `run` / `start` に（5.34.0, #4912）。camelCase フラグは削除され kebab-case のみ（`--log-level`、`kubb update --dry-run`）、`kubb studio snapshot` の `--token` も削除され `KUBB_TOKEN` を使う（5.34.0, #4921）。`kubb search` を追加（5.34.0, #4912）。`kubb add` / `kubb remove` が複数 id と検索可能な選択一覧に対応（5.33.1, #4909）。`kubb add` / `init` / `update` が `runtimeDependencies` をインストール（5.33.0, #4902）。不正な引数は終了コード 2、`kubb studio` は Ctrl+C で 130 / `SIGTERM` で 143（5.33.0, #4905）。`kubb generate` が `kubb-lock.json`・`--check` / `--force` / `--no-lockfile` を追加（5.26.0〜5.27.0, #4787 / #4791 / #4802）。`kubb mcp` / `@kubb/mcp` / Claude Code プラグインの削除（5.32.0, #4895）。
- Source: https://kubb.dev/docs/5.x/reference/commands/ （kubb@5.40.0 の docs/5.x/reference/commands/index.md、取得日 2026-12-10）
- `packages/cli/README.md` のパッケージ見出しは `@kubb/cli` だが、docs 5.x のインストール手順は `kubb` を使う（`packages/cli/package.json` は 5.40.0、`kubb` パッケージの `bin` は `kubb: bin/kubb.js`）

## Related

- [mcp.md](./mcp.md)
- [telemetry.md](../getting-started/telemetry.md)
- [installation.md](../getting-started/installation.md)
