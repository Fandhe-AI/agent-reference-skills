# kubb studio

プロジェクトを Kubb Studio（https://kubb.studio）に接続し、ペアリングと権限を管理し、CI ビルドを公開するコマンド。生成はローカルで実行され、進捗と生成ファイルのパスが Studio に送られる。`--allow-read` で生成ファイルの内容など、権限ごとにより多くを共有できる。

## Signature / Usage

```shell
kubb studio start    # in the background, like docker start
kubb studio run      # in this terminal, like docker run, for CI and containers
kubb studio stop
```

`start` はバックグラウンドで動き、`--attach`（`-a`）で端末に残せる。`run` は端末に残り、`--detach`（`-d`）でバックグラウンドへ送れる。アクション無しの `kubb studio` は `run`。ペアリングが無いプロジェクトでは `start` が先にペアリングする。`kubb studio pair` はその手順だけを行う。

ペアリングでは CLI がコードとページを表示し、承認後に Studio がトークンを返し、CLI が付与する権限を何もチェックされていないリストで尋ねる（回答はプロジェクトフォルダーごとに保存）。コードは `pbcopy` / `clip.exe` / `xclip` / `wl-copy` が使えればコピーされる。各実行は 1 行（時刻・コマンド・依頼者・結果）でログされ、ステップと diagnostics は Studio 側に残る。アタッチ中のセッションで `b` を押すとバックグラウンドワーカーへ移る。

## Actions

位置引数でアクションを選ぶ。アクション無しは `run`。

| Action | Description |
| --- | --- |
| `start` | 必要ならペアリングし、権限を解決してバックグラウンドで接続。`--attach` で端末に残す |
| `run` | `start` と同様だが端末に残る。`--detach` でバックグラウンド |
| `stop` | バックグラウンドワーカーを停止（ペアリングは保持） |
| `pair` | セッション無しでこのマシンを再ペアリング。保存済み権限はリセット |
| `unpair` | ワーカーを停止し、このプロジェクトのトークンを破棄 |
| `list` | このマシンで Studio にペアリング済みの全プロジェクトを runner・Studio URL・バックグラウンドワーカーと共に一覧 |
| `permissions` | ペアリングし直さずに保存済み権限を変更。対話ターミナルが必要 |
| `build` | 生成・パック・アップロードして終了。CI 連携（/docs/5.x/integrations/ci）参照 |
| `push` | 接続中の runner に OpenAPI spec を送り、保存して生成させる |

Studio 側からも runner を停止できる（runner ページ、`kubb_stop_runner` MCP ツール、`POST /api/runners/{id}/stop`）。runner は終了するがペアリングは残り、`start` で再接続できる。Kubb 5.34.0 以降が必要。

## Options / Props

`start` と `pair` は接続フラグと権限フラグを取る。`list` は取らず、`build` と `push` はそれぞれ独自のフラグを持つ。

### Connection

| Name | Default | Description |
| --- | --- | --- |
| `--attach`, `-a` | | `start` のみ。バックグラウンドワーカーではなくこの端末に残る |
| `--config <path>`, `-c` | | 設定ファイルのパス（例: `./kubb.staging.ts`） |
| `--url <url>` | ペアリング済みの Studio、無ければ `https://kubb.studio` | Studio の URL。平文 `http://` は `localhost` / `127.0.0.1` / `[::1]` のみ可 |
| `--no-open` | | 承認ページを開かない。ペアリングコード使用時は元々開かない |
| `--log-level <level>`, `-l` | `info` | `silent` / `info` / `verbose` |

### Permissions

`--allow-*` の各フラグは 1 つの権限を付与し、既定はオフ（公式の Permissions ページ `/docs/5.x/reference/permissions` が一覧）。5.40.0 の `packages/cli/src/commands/shared.ts` が定義するフラグは次のとおり。

| Name | Description |
| --- | --- |
| `--allow-read` | 生成ファイルのソースの読み取り |
| `--allow-read-input` | パース済み input spec（Kubb AST）の読み取り |
| `--allow-write` | 生成ファイルをディスクに書き込む |
| `--allow-config-edit` | Studio による `kubb.config.ts` のプラグインオプション変更 |
| `--allow-add` | Studio による `kubb add` での extension 追加（config も編集） |
| `--allow-update` | Studio による `kubb update` |
| `--allow-remove` | Studio による `kubb remove`（config 編集とアンインストール） |
| `--allow-input-edit` | Studio が送る spec（`kubb studio push` / Studio エディタ）を保存し、config の `input` をそれに向ける |
| `--allow-exec` | 生成後にフォーマッター・リンター・`output.postGenerate` を実行 |

フラグで渡されない権限は初回に尋ね、TTY が無い場合は尋ねないため必要なフラグを渡す。フラグは権限を足すだけで、オフにするには `kubb studio permissions` の後に該当 `--allow-*` 無しで再起動する。実行中の接続は再起動まで古い権限のまま。

### Build

`build` は `--config` / `--url` / `--log-level` と次のフラグを取り、`--allow-*` は取らない。`KUBB_TOKEN` の CI トークンでサインインし、トークンは Studio の **Settings › Integrations › CI** で作る。

| Name | Default | Description |
| --- | --- | --- |
| `--id <id>` | 検出 | CI runner の安定した ID。GitHub Actions / GitLab CI / Bitbucket Pipelines / CircleCI では自動検出 |
| `--base-id <id>` | 検出 | 比較対象の別 CI runner の `--id`（ベースブランチなど）。GitHub PR / GitLab MR で自動検出 |
| `--package-version <version>` | | 正確なバージョン。有効な semver・新規・直近リリースより上でなければならない |
| `--bump <part>` | | `patch` / `minor` / `major`。直近リリースを上げる |
| `--json` | `false` | 結果を 1 つの JSON オブジェクトで出力 |

バージョンは `--package-version`、`--bump`、config のあるフォルダー以上で最寄りの `package.json` の `version`（semver プロジェクトのみ）、直近リリースの patch bump（日付バージョンのプロジェクトでは次の日付バージョン）の順に決まる。PR のビルドは `1.0.29-pr.42.186` のようなプレリリースになる。`kubb generate` と同様に生成し、フォーマッター・リンター・`output.postGenerate` を実行する。50 MB を超える tarball は拒否する。CI ではブラウザーペアリングを拒否するため `build` を使う。`build` は `@kubb/build` を実行するため、プロジェクトに `npm i -D @kubb/build`（`kubb` と同じバージョン）が必要。

### Push

`push` は接続中の runner に新しい spec を送る（例: `main` へのマージ後のパイプライン）。runner が保存し、`kubb.config.ts` の `input` をそれに向けて生成する。

```shell
KUBB_TOKEN=<api-key> kubb studio push --runner <runner>
```

パス無しでは config の `input` のファイルを送る。別ファイルは `kubb studio push ./openapi.yaml --runner <runner>`。`KUBB_TOKEN` は `runner:push` を持つ組織の `api` キーが必要（CI キーは不可）。

| Name | Default | Description |
| --- | --- | --- |
| `--runner <runner>` | `KUBB_RUNNER_ID` | spec を受ける runner の ID または slug |
| `--entry <name>` | runner の最初 | 変更して実行する `defineConfig` のエントリ（名前または index） |
| `--json` | `false` | `id` / `status` / `queuePosition` / `runnerUrl` を 1 つの JSON で出力 |

push は spec ファイル（`openapi.yaml`、JSON なら `openapi.json`、名前付き・index 1 以上のエントリは `openapi-<entry>.yaml` / `.json`）と config の `input` 行を上書きする。CLI runner は `--allow-input-edit`、Docker runner は `KUBB_RUNNER_ALLOW_INPUT_EDIT=true` が必要（managed runner は既に許可）で、他は status 409 で失敗する。Studio が受けるのはファイルのみ（URL / git 不可）。run がキューされた時点で終了し、生成は待たない。オフラインの runner は status 503。

## Environment variables

| Name | Description |
| --- | --- |
| `KUBB_HOME` | 認証情報・ワーカー状態・ワーカーログのディレクトリ。既定 `~/.kubb` |
| `KUBB_TOKEN` | `studio build` の組織 CI API キー。`studio push` では `runner:push` を持つ組織の `api` キー |
| `KUBB_BUILD_PATH` | プロジェクトに `@kubb/build` が無いとき読み込む場所（`build` / `studio`） |
| `KUBB_STUDIO_PAIRING_CODE` | MCP ツール `kubb_pair_runner` が返す 1 回限りのコード。ブラウザー無しでペアリング（`start` / `pair`） |
| `KUBB_STUDIO_CONTROL_PORT` | `start` のバックグラウンドワーカーの loopback ポート（1024〜65535）。既定はプロジェクトフォルダーから導出 |
| `KUBB_RUNNER_MAX_GENERATIONS` | Studio 用に runner が保持する直近の生成数。既定 `8` |
| `KUBB_RUNNER_MAX_GENERATIONS_MB` | 保持する生成のサイズ上限（MB）。既定 `100` |

### Exit codes

| Code | When |
| --- | --- |
| `0` | アクション成功、または `b` でバックグラウンドワーカーへ移した |
| `1` | アクション失敗 |
| `2` | フラグ・環境変数の不足や不正（`studio build` の `KUBB_TOKEN` 未設定、未知のフラグなど） |
| `130` | Ctrl+C / `SIGINT` でターミナル接続を切断 |
| `143` | `SIGTERM` で切断 |

## Notes

- Source: https://kubb.dev/docs/5.x/reference/commands/studio （kubb@5.40.0 の docs/5.x/reference/commands/studio.md、取得日 2026-12-10）
- Migration (5.20 → 5.40): `login` / `logout` は `pair` / `unpair` に（5.34.0, #4912）。`connect` は `run`（端末）と `start`（バックグラウンド、runner ID を出力）に置換された（#4912）。`snapshot` は `--token` を取らず `KUBB_TOKEN` を使う（5.34.0, #4921）。5.40.0 の docs とソース（`packages/cli/src/commands/studio/`）には `build` / `push` / `list` があり `snapshot` / `status` は無いが、`snapshot` → `build` の改称と `status` の削除は changelog（5.34.0 まで）に記録が無い（公式未確認）。`--allow-file-refs` は削除され config の `security: { read: { allow: ['../shared-schemas'] } }` に（5.29.0, #4842）。`KUBB_AGENT_MAX_GENERATIONS` は `KUBB_RUNNER_MAX_GENERATIONS` に（5.34.0, #4918）。`kubb studio` は config フォルダーでプロジェクトを覚え、サブフォルダーから実行しても同じペアリングを使う（5.29.0, #4834）。`KUBB_STUDIO_PAIRING_CODE` はコードで MCP クライアントが承認無しにペアリングする（5.28.2, #4815）。`kubb studio snapshot` は GitHub Actions のリポジトリと PR を送りスナップショット保存まで待つ（5.30.0, #4873）。
- Source inconsistency: 公式 docs は `kubb studio list` の説明で「Kubb 5.35.0 より前にペアリングしたプロジェクト」に触れるが、docs 5.x の changelog の最新は 5.34.0 で 5.35.0 以降の項目は無い。`packages/cli/src/commands/shared.ts`（5.40.0）では `--allow-install` / `--allow-save-input` / `--allow-read-ast` が `--allow-add` / `--allow-input-edit` / `--allow-read-input` に改名され、旧フラグは help に出ない非推奨フラグとして動作し、警告が出る。この改名の changelog 項目は確認できなかった。
- `kubb_pair_runner` / `kubb_stop_runner` は Kubb Studio の MCP コネクタ（docs 5.x の ai/studio）のツールで、削除された `kubb mcp` コマンドとは別（`kubb mcp` は 5.32.0 で削除、[mcp](./mcp.md) 参照）。
- Studio のプラグイン一覧とオプションフォームは extension manifest（`kubb-extension.json`）から構築される。runner が接続時に報告するのは `package.json` の `dependencies` / `devDependencies`、`kubb.config.ts` が import するパッケージ、`kubb` 同梱の `@kubb/adapter-oas` / `@kubb/parser-ts` / `@kubb/parser-md` / `@kubb/plugin-barrel` のうち有効な manifest を持つもの。runner が import するのは `@kubb/plugin-*` か、manifest が `kind: "plugin"` のインストール済みパッケージのみ。Docker runner とブラウザーサンドボックスはイメージ内のパッケージのみ。実行できない plugin は `kubb add <id>` のヒント付きで未インストール表示。
- バックグラウンド接続: `start` / `stop` はプロジェクトフォルダーかその配下から実行する。1 プロジェクトにワーカーは 1 つで、`run` の前に停止する。トークンが拒否されたら `kubb studio pair` の後 `kubb studio start`。URL や config を変えるには停止して新しいフラグで開始する。ワーカーのログが 1 MiB に達すると `worker.log.1` に移る。
- 接続中の CLI はトークンを毎日更新する。ペアリングはマシンから出ない鍵も作り、システムのキーチェーン（macOS Keychain / Windows Credential Manager / Linux の Secret Service）、無ければトークンの隣に保存する。以前のリリースでペアリングしたプロジェクトには鍵が無いが動作し、`kubb studio pair` で追加される。ペアリングコードのトークンは 1 時間有効で期限前に更新される。コードは 1 回限り・5 分で、Studio が拒否すると `KUBB_STUDIO_REFUSED`（`invalid_grant` / `expired_token` / `access_denied`）で終了コード 1。
- `build --json` は `id` / `name` / `version` / `integrity` / `url` / `buildIdUrl` / `expiresAt` / `runnerUrl` を持ち、比較が可能なら `changes`（同一 PR / ブランチの直前ビルド）と `branchChanges`（`--base-id` の runner、または GitHub PR / GitLab MR のベースブランチの最新ビルド。`branch` と `baseFound` を持つ）も含む。ビルドのインストールには別の `registry` API キーが必要。`--id` を渡すとベース検出が無効になるため `--base-id` も渡す。GitLab CI の MR パイプラインは MR ごとに 1 runner、ブランチは各ブランチ 1 runner。

## Related

- [generate](./generate.md)
- [add](./add.md)
