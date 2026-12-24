# Sessions

セッションの一覧・検索・管理・エクスポート。

## 直近セッションの一覧

```bash
hermes sessions list
```

## 対話式セッションピッカー

```bash
hermes sessions browse
```

## セッションのエクスポート（JSONL）

```bash
hermes sessions export <output_file>
hermes sessions export <output_file> --session-id <id>
```

既定は JSONL。`--format jsonl|md|qmd|html|trace` で形式を選ぶ（Markdown / QMD はセッションごとに 1 ファイルをディレクトリへ書く）。`prune` と同じフィルターを使え、`--redact` は秘密情報を除去する。

## セッションの削除

```bash
hermes sessions delete <session-id>
```

> **警告**: 削除したセッションは復元できない。

## 古いセッションの一括削除

```bash
hermes sessions prune
hermes sessions prune --never-active --dry-run
```

引数なしの対象は、終了済みで 90 日間活動の無いセッション（フィルターを付けるとこの既定は外れる）。ピン留めとアーカイブ済みは除外され、含めるには `--include-pinned` / `--include-archived` を付ける。`--never-active` は別対象で、一度も使われなかった gateway のルーティング行のうち期限（`--older-than`、既定 30 日）を過ぎたものを選ぶ。

> **警告**: 対象となるセッションはすべて削除される。`--include-pinned` はピン留めしたセッションも削除する。先に `--dry-run` で確認する。

### セッションのピン留め

```bash
hermes sessions pin 20250305_091523_a1b2c3d4
hermes sessions unpin 20250305_091523_a1b2c3d4
hermes sessions pinned
```

ピン留めしたセッションは自動アーカイブと `prune` の対象外になる。

## セッション統計の表示

```bash
hermes sessions stats
```

## セッションへのタイトル付与

```bash
hermes sessions rename <session-id> <title>
```

## ゲートウェイクラッシュで失われたターンの破棄

```bash
hermes sessions discard 20250305_091523_a1b2c3d4 --yes
hermes sessions discard "debugging auth flow" --admission a9b59ad3ee914d75967def2a33435c88 --yes
```

gateway 停止で中断されたターンは結果不明（`unknown`）のまま再実行されず、確認するまでセッションを塞ぐ。`--yes` が無いと確認を求め、端末が無い場合は終了コード 2 で拒否される。失われた入力はトランスクリプトに残り、一部の操作が実行済みの場合があるため、再送する前に影響を確認する。

> **警告**: 破棄したターンは再実行されない。

## 終了済みセッションのアーカイブ

```bash
hermes sessions archive --title "Review Hermes" --include-open --yes
```

既定では終了済みセッションのみが対象。`--include-open` で Desktop などの gateway 管理セッションも含める（`prune` は開いたセッションを削除しない）。放置セッションの自動アーカイブは既定で無効。`sessions.auto_archive: true` で、`sessions.auto_archive_days`（既定 3）日間活動の無いセッションを一覧から隠す（削除はしない。ピン留めは対象外）。

## セッションのシステムプロンプトを更新

```bash
hermes sessions refresh-prompts
hermes sessions refresh-prompts --session SESSION_ID
```

継続中のセッションが次のターンで `SOUL.md`・スキル・コンテキストファイルから保存済みシステムプロンプトを再構築する（履歴とセッション ID は維持、gateway 稼働中でも可、再構築したセッションごとにプロンプトキャッシュを 1 回失う）。

## プロファイルの管理

```bash
hermes profile list
hermes profile use <name>
hermes profile create <name>
hermes profile show <name>
hermes profile rename <old> <new>
hermes profile delete <name>
hermes profile export <name>
hermes profile export <name> -o <file>
hermes profile import <archive>
```

> **警告**: `hermes profile delete <name>` はプロファイルのデータを削除する。`-y` フラグを付けると確認をスキップする。

## プロファイルのエイリアス（ラッパースクリプト）管理

```bash
hermes profile alias <name>
hermes profile alias <name> --remove
hermes profile alias <name> --name <alias-name>
```

## 注記

v1.0.8 の追加: `hermes sessions import [path] [--from claude|codex]` は Claude Code / Codex CLI のセッションを取り込む。`hermes sessions adopt` は gateway 移行前のチャットをこのエージェントの gateway 配下に移す（ホスト上で実行。`--dry-run` は件数のみ）。`hermes sessions recover --source <db> --output <new-db>` は壊れた `state.db` を別の新しいデータベースへ復旧し、使用中のデータベースは置き換えない（`--inspect-only` は読み取り可否の報告のみ。`--allow-partial` は壊れた範囲を飛ばして救出し、`--inspect-only` とは併用不可）。`hermes sessions set-journal-mode <wal|delete>` は全 Hermes プロセスの停止が必須。`hermes sessions clean-markers` は旧版が残した tool-call marker を恒久的に消去する（先に `state.db` をバックアップ。`--no-backup` で省略、`--dry-run` は対象行数のみ）。`delegate_task` の subagent run は既定で一覧に出ず、`sessions.show_subagents: true` で Desktop のサイドバーと dashboard に表示される。

- `--from` の値は、CLI リファレンスの表記（`claude-code`）ではなく、Sessions ガイドと v1.0.8 のソースが受け付ける `claude` / `codex` に従う。

v1.0.0 の変更: 引数なしの `hermes sessions` は端末では `browse` と同じピッカー（矢印キー + Enter で `hermes --resume <id>` 相当）を開き、端末以外では `list` を出力する。`hermes sessions list` は 1 スレッド 1 行（圧縮済みスレッドは生きている継続側の id）で、subagent の run は含まれず、cron / webhook / push / kanban / tool / one-shot の run と空のセッションは `--all` を付けたときだけ出る。チャット内の `/sessions` は `/resume`（`/resume [all] [full] [search <query>]`）に変わった。1 つのセッションをクラシック CLI・TUI・Desktop で同時に開ける（他の画面から送られた turn は `── continued on Desktop ──` の行の下に表示される）。

v0.23 の変更: `hermes sessions discard` / `archive` / `refresh-prompts` の追加。gateway 稼働中の `hermes sessions prune` は gateway に選択したセッションの削除を依頼する。`hermes sessions optimize`、および gateway 停止中の `prune` は、他の Hermes プロセス（Desktop・dashboard・cron）が `state.db` を保持している間は拒否される（停止するか `--force`）。

- Source: https://hermesagent.com/docs/user-guide/sessions (pinned to v1.0.3, retrieved 2026-12-13; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24)
- Source: https://hermesagent.com/docs/reference/cli-commands (pinned to v1.0.3, retrieved 2026-12-13; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24)
