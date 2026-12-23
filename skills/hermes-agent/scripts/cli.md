# CLI

hermes コマンドの起動・セッション管理・基本操作。

## インタラクティブセッションの起動

```bash
hermes
```

## 非インタラクティブな単一クエリ実行

```bash
hermes chat -q "Hello"
hermes chat --oneshot -q "Summarize the latest PRs"
```

`-q` のみだと対話セッションが開始され、`--oneshot` は回答して終了する。

## スクリプト向けワンショット実行

```bash
hermes -z "What's the capital of France?"
hermes -z "summarize this repo" --usage-file ~/.hermes/cache/scratch/usage.json
```

親スクリプトから応答を取得しやすい形式。`--usage-file` は使用量を JSON で書き出す。

```bash
hermes chat -q "Summarize this repository" --format stream-json
```

`--format stream-json` は stdout の 1 行ごとに JSON オブジェクトを 1 つ出力する（`-q` / `--query` か `--query-file` が必須で、`--tui` の明示指定は拒否）。`tool_use` / `tool_result` には runtime が付与した場合のみ `tool_call_id` が入る。同じツールの並列呼び出しは完了順が不定なので、この id で対応付ける。

v1.0.3 の変更: gateway を自分で起動する必要があるワンショット実行（端末なしの `hermes chat -q`、`-Q`、`hermes -z`）は、dashboard と同様に sessions-only の gateway を起動する。クエリは実行するが、エージェントのメッセージングプラットフォームには接続せず、スケジュールジョブも動かさず、アイドルになると自動で終了する。すでに稼働中の gateway はそのまま使い、インストール済みの gateway サービスは完全な gateway として起動する。後から完全な gateway（サービス、`hermes gateway run`、Hermes Desktop、`hermes webapp`）を起動すると sessions-only のものは置き換えられる。

## モデルを指定して起動

```bash
hermes chat --model "anthropic/claude-sonnet-4.6"
```

## プロバイダーを指定して起動

```bash
hermes chat --provider nous
hermes chat --provider openrouter --model anthropic/claude-sonnet-4.6
```

## ツールセットを有効化して起動

```bash
hermes chat --toolsets "web,terminal,skills"
```

## スキルをプリロードして起動

```bash
hermes chat -s codebase-inspection,github
```

## 直前のセッションを再開

```bash
hermes --continue
hermes -c
```

## セッション ID またはタイトルで再開

```bash
hermes --resume <session_id>
hermes --resume "refactoring auth"
hermes --resume latest
hermes -c "my thread" --create-if-missing
```

`-c <title> --create-if-missing` はタイトル付きセッションが無ければ作成し、あれば再開する。

## 隔離された git worktree で起動

```bash
hermes --tui -w
```

v0.23 のクラシック CLI は `-w` / `--verbose` を拒否する（gateway クライアント化）。worktree は TUI 側で使う。

## worktree の一覧・整理・復元

```bash
hermes worktree list
hermes worktree list --json
hermes worktree prune --dry-run
hermes worktree prune
hermes worktree restore <name>
```

> **警告**: `hermes worktree prune` は安全なものを削除する（未コミット変更・未 push コミットを持つ idle な worktree は復元可能なアーカイブ化の後に削除される）。マージ済みのローカルブランチも削除する（`--trees-only` でブランチを残す）。git が無視するファイル（`.env` の写し等）はアーカイブされず、worktree と一緒に失われる。先に `--dry-run` で確認する。

## 切り分け用のセーフモードで起動

```bash
hermes chat --safe-mode --model gpt-4.1 -q "Is this bug mine or Hermes'?"
hermes chat --safe-mode --provider custom --base-url http://127.0.0.1:8000/v1 --model local -q "Isolate against a local server"
```

`--safe-mode` はユーザー設定・プラグイン・MCP・shell hook を無効化し、`--model` の明示が必須。

## TUI / クラシック CLI の切り替え

```bash
hermes --tui
hermes --cli
```

`hermes --tui --native`（別名 `--tui-native`。`display.tui_native: true` で既定化）は代替画面を使わず、会話を端末自身のスクロールバックに残す。このモードではマウストラッキングが無効になる。

ターン終了後の空のプロンプトには次の発言の候補が薄く表示されることがあり、`Tab` / `→` で編集可能な下書きになる（自動送信はされない）。無効化は `hermes config set display.prompt_suggestions false`。

## バージョン表示

```bash
hermes --version
```

## シェル補完スクリプトの生成

```bash
hermes completion bash
hermes completion zsh
hermes completion fish
```

## トークン・コスト分析の表示

```bash
hermes insights
hermes insights --days 7
hermes insights --source telegram
```

## アカウントのレート制限ウィンドウの表示

```bash
hermes usage
hermes usage --provider openai-codex
hermes usage --json
```

## OpenClaw / Claude Code / Codex CLI / Cursor の設定インポート

```bash
hermes plugins install agent-importers
hermes import-agent [openclaw|claude-code|codex|cursor] --dry-run
hermes import-agent [openclaw|claude-code|codex|cursor]
hermes import-agent --sync
hermes migrate
hermes migrate <agent>
```

`~/.openclaw` / `~/.claude` / `~/.codex` / `~/.cursor` を取り込む。コマンドは公式 `agent-importers` プラグイン由来（未導入だと `hermes import-agent` / `hermes claw` はインストール手順を表示する）。常にプレビューしてから適用され、API キーや認証情報はインポートされない（OpenClaw の許可リスト済みキーのみ `--migrate-secrets` 指定時に取り込まれる）。`--sync` は Claude Code / Codex / Cursor で過去にインポートしたソースのうち変更があったものだけを再インポートする。`hermes migrate` は他エージェントの設定を検出してインポートを提案し、`hermes migrate <agent>`（`openclaw` / `claude-code` / `codex` / `cursor` / `grok-bot` / `openbot`）はプラグインが無ければ導入してから実行する。

> **警告**: `--overwrite` は競合する MCP サーバー・スキルを置き換える（既定はスキップ。`openclaw` は競合があると適用を拒否する）。先に `--dry-run` で確認する。

## ホスト型コネクターアカウントの管理

```bash
hermes connectors list
hermes connectors accounts [app] [--all]
hermes connectors connect <app> [--alias NAME]
hermes connectors rename <app> <name-or-label> --to <new>
hermes connectors disconnect <app> [--alias NAME]
```

上のコマンドには Nous Portal へのサインインが必要。

`hermes connectors enable <app>` / `hermes connectors disable <app>` は、このエージェント（profile）に限ってアプリを有効・無効にする（他のエージェントには影響しないローカル設定で、サインイン不要）。別のエージェントには `hermes -p <agent> connectors disable gmail` のように指定する。

> **警告**: `disconnect` はアカウントを削除する。`--yes` を付けると確認なしで実行される。

## デスクトップアプリの起動

```bash
hermes desktop
```

ネイティブ Electron アプリをビルドして起動する（エイリアス: `hermes gui`）。

## クリップボード画像をファイルへ書き出し

```bash
hermes clipboard image --out PATH [--json]
```

このマシンのクリップボードのみを読む。gateway もセッションも不要。終了コード: `0` 成功、`1` 画像なし、`3` クリップボードツール未導入、`4` 書き込み失敗、`2` 引数エラー。

## ブラウザで Desktop ワークスペースを開く

```bash
hermes config set webapp.enabled true
hermes gateway restart
hermes webapp
```

v1.0.0 では `hermes webapp` 自体が `webapp.enabled` を `true` にし（無効のとき）、Webapp のバンドルを必要ならビルドし、gateway が停止していれば起動して 60 秒・1 回限りのサインインリンクを開く。リモートのサインインは次のコマンドで設定する。

```bash
hermes webapp register --lan
hermes webapp register --public-url https://hermes.example.com
hermes webapp password --username admin
```

## Hermes Cloud エージェントへの移行

```bash
hermes cloud list
hermes cloud transfer --agent my-cloud --only default=laptop --only work --yes
hermes cloud undo --agent my-cloud --transfer <the id the transfer printed>
hermes cloud transfer --replace --new my-agent --yes
```

このインストールの Nous Portal サインイン（Cloud 権限が必要: `hermes auth add nous`）で、このマシンのエージェント（profile）を Hermes Cloud マシンへ既存のエージェントと並べてコピーする（v1.0.8、取得 2026-12-23）。メッセージング bot は off、スケジュールジョブは pause の状態で届く。サインイン情報はコピーされず、クラウド側でやり直す。クラウド側に同名のエージェントがある場合（`default` は必ず衝突する）は端末で別名を尋ねられ、`--yes` 指定時や端末が無い場合は `--only NAME=NEWNAME` で全て指定するまで拒否される。`undo --transfer` はその transfer が追加したエージェントだけを削除し、`--replace` の取り消しは `hermes cloud undo --agent <name or id> --archive <path>` を使う。

> **警告**: `--replace` はクラウドエージェント全体をこの Hermes で置き換える（事前にクラウド側がバックアップし、undo point を表示）。`--yes` を付けると確認なしで実行される。

## 注記

v1.0.0 の変更: `--max-turns` の既定は無制限（v0.23.1 の表は 500、`agent.max_turns` で変更）。`--safe-mode` はユーザー設定・ルール / メモリ注入・ユーザーおよびサードパーティのプラグイン・シェルフック・MCP サーバーを無効にするが、同梱のプロバイダープロファイルは動き続ける。`--ignore-user-config` は設定を変えないコマンドだけを実行する。`hermes dashboard` と `hermes serve`（チャットのホスト用途）は非推奨で、gateway の Webapp と Hermes Desktop が後継。`hermes import` は `--keep-host`（ホストの Nous サインインとプラットフォーム設定を保ったまま置き換え。事前に undo point を `backups/pre-transfer-<time>.zip` へ作成）を受け付け、`--messaging-off`（bot を off で復元）と `--routines-paused`（スケジュールジョブを停止状態で復元）は `--keep-host` と併用する。`hermes debug share` の既定はログ本文を含まない許可リスト済みのサマリーを公開ペーストへ送る（`--nous` で全ログを非公開ストレージへ、`--yes` で確認を省略）。

v1.0.2 の変更: `hermes import` でバックアップを復元するとき、メモリプロバイダーが Hermes ホーム外に持つファイル（`backup_paths()` が示すパス。例 `~/.honcho`）は、このマシンに導入済みのメモリプロバイダーが宣言したパスにだけ復元される。それ以外は復元されず警告に列挙され、インポートは不完全（終了コード 1）で終わる。新しいマシンでは最初のインポートがバックアップ内のプロバイダープラグインを実行せずに導入し、gateway は停止したままになる。同じインポートをもう一度実行すると復元と gateway の起動が行われる（`hermes -p <profile> import --force -- <zipfile>`）。2 回目もアーカイブ全体を上書きするため、初回に `--keep-host`・`--messaging-off`・`--routines-paused` を付けた場合は同じオプションを付け直す（公式ページが示す表示上のコマンドにはこれらが無い）。CLI の回答は語の途中で切れないよう窓幅で折り返される（`display.answer_wrap: terminal` で端末の折り返しに任せる）。

v1.0.8 の追加: `hermes verify [path]` はプロジェクトのビルド・テスト・起動手順を検出し（保存済みなら `.hermes/environment.json` を読み）、bootstrap・build・test・起動確認までを実行する。プロジェクト自身のコマンドが動くため、先に `hermes verify --detect-only --json`（検出結果の表示のみ）で確認する。`--cpu-profile <path>` はそのプロセスを cProfile で計測し、終了時に `<path>`（pstats）と `<path>.txt` を書き出す（相対パスはエージェントの `logs/profiles/` 配下。`--tui` 併用時の対象は launcher で、エージェントの backend ではない）。

`hermes sync` は v0.22.2 の `reference/cli-commands.md` で確認できなかったため収録していない（v0.23.1 の同ページ差分にも現れない）。

v0.22 -> v0.23 の変更: `hermes import-agent` / `hermes claw` はコアからプラグインへ移動、`hermes -s ...` の例は公式の `hermes chat -s ...` に合わせた、`hermes -w` / `hermes chat --verbose` はクラシック CLI が拒否するため前者を `hermes --tui -w` に置き換え後者を削除した（worktree の `hermes --tui -w` 形式は v0.23.1 の CLI ガイドの記述に基づく）。

- Source: https://hermesagent.com/docs/reference/cli-commands (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24)
- Source: https://hermesagent.com/docs/user-guide/cli (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24)
