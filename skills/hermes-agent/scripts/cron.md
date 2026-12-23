# Cron

スケジュールジョブの作成・管理・実行。

## ジョブ一覧の表示

```bash
hermes cron list
```

## ジョブの作成

```bash
hermes cron create "every 6h" "Scan for news" --continuity
```

第 1 引数のスケジュールは必須。`hermes cron add` は `create` の別名。`--continuity` は前回の出力をプロンプトに含める。

## ジョブの編集

```bash
hermes cron edit <job_id_or_name> [...flags]
```

### 実行間で状態を保持する（notepad）

```bash
hermes cron notepad JOB_ID set cursor 42
hermes cron notepad JOB_ID get cursor
hermes cron notepad JOB_ID list
hermes cron notepad JOB_ID delete cursor
```

`JOB_ID` は `hermes cron list` のジョブ ID（表示名ではない）。空でないメモは以降のエージェント実行のプロンプトに入る。値は 1 件 16 KiB（UTF-8）、ジョブ全体でキー込み 64 KiB まで。カーソルは処理が成功した後にだけ進める。ジョブを削除するとメモも消える。

> **警告**: notepad に秘密情報を保存しない。

### 同時刻に始まるジョブをずらす（jitter）

```bash
hermes cron edit nightly-digest --jitter-seconds 300   # start somewhere in the first 5 minutes
hermes cron edit nightly-digest --jitter-seconds 0     # back to starting on time
```

`--jitter-seconds N`（0〜3600）は各予定実行をスロットの 0〜N 秒後に固定でずらす（早まることはなく、スケジュール自体は変わらない）。対象は cron 式のスケジュールのみで、one-shot・`every` 間隔・手動実行はずれない。

## ジョブの一時停止・再開

```bash
hermes cron pause <job_id_or_name>
hermes cron resume <job_id_or_name>
```

停止中に予定時刻が来た定期ジョブは、再開後の次の tick で 1 回だけ追いつき実行される（`cron.catch_up_missed: false` ならスキップを記録）。実行済みの one-shot を再設定するには、`hermes cron resume JOB_ID --at 2030-01-01T09:00:00Z`（希望する未来の時刻）か `hermes cron resume JOB_ID --run-now` のどちらか一方を使う。

## ジョブの即時実行

```bash
hermes cron run <job_id_or_name>
```

v1.0.8 ではその場で実行して結果（`Ran now: succeeded` / `failed`）を表示するため、メッセージ送信・スクリプト・配信などの副作用が直ちに起きる（dry run ではない）。バックグラウンドのワーカーに渡されたジョブは成否の代わりに `Running in background` と表示される。要求は転送・キュー投入・スキップされる場合もあるため、再試行の前に表示された結果を確認する。繰り返して安全なジョブかを確認してから使う。手動実行は追加の fire であり、予定された実行はそのまま残り、`repeat` 回数も消費されない（予定時刻を過ぎて実行待ちのときの手動実行は、その予定実行として扱われる）。

## 実行中のジョブの現在の run を停止

```bash
hermes cron cancel <job_id_or_name>
hermes cron cancel <job_id_or_name> --reason "wedged on the staging API"
```

スケジュールは変更されずジョブは有効のまま。スクリプトジョブはプロセスツリーが終了され、エージェントジョブは次のチェックポイントで中断される。`hermes cron remove` も実行中の run をキャンセルする。

## ジョブごとのタイムゾーンと取りこぼし設定

```bash
hermes cron create "0 9 * * 1-5" --timezone Asia/Hong_Kong "HK market open brief"
hermes cron edit market-open --grace-minutes 0
hermes cron edit market-open --grace-minutes 180
hermes cron create "0 7 * * 1-5" "Morning brief" --catch-up off
hermes cron edit <job> --catch-up on
```

`--timezone ""`（edit）でプロファイルのタイムゾーンを継承。`--grace-minutes` は 0〜1440 で、`0` は取りこぼしを実行しない、`""` で算出済みの窓に戻す。`--catch-up on|off` はジョブごとの取りこぼし実行の上書き。

## ジョブの削除

```bash
hermes cron remove <job_id_or_name>
```

> **警告**: 削除したジョブは復元できない。実行中の run があればキャンセルされる。

## スケジューラのステータス確認

```bash
hermes cron status
```

実行履歴は `hermes cron runs [job_id]`（`--limit N` は 1〜500）、失敗の記録は `hermes cron incidents [list|ack <id>]`（`--state` で絞り込み）、全体の読み取り専用の点検は `hermes cron doctor`（問題があれば 0 以外で終了）で確認する。

## 期限切れジョブを一度だけ実行

```bash
hermes cron tick
```

スケジューラを 1 パスだけ実行して終了する（システム crontab 等の外部スケジューラ向け）。gateway が稼働している必要がある（エージェントジョブは gateway 内で実行され、tick は起動しない）。gateway が無いとエージェントジョブはスキップされ、`hermes gateway start` 後の次の tick で実行される。`no_agent` のスクリプトジョブは tick 単独でも実行される。

## 注記

v1.0.0 の変更: ジョブのプロンプトに入る `[CURRENT RUN TIME: ...]` は固定した timezone で表記される。`hermes cron list` / `/cron list` は固定 timezone をスケジュールの隣に表示する。`hermes cron runs` は各 run の配信結果（`delivered` / `NOT delivered` / `unknown (may have arrived)`（送信途中で切れたもの。再送されない） / `delivery pending` / `not delivered: no target` / `nothing sent` / `notice withheld`。配信キューのファイルが読めないときの送信失敗は `failed or cut off (queue unreadable)`）を表示し、配信失敗は `delivery_failed` incident として `hermes cron incidents` に出る。配信先に `inbox`（Desktop / Web の Inbox）が追加された。セッションストアのロックで **ツール実行前に** 失敗した turn は 1 分後・5 分後に再実行される（ツール実行後の失敗、pre-run `script` 付きジョブ、monitor ジョブ、手動の run-now は再実行しない）。

v0.23 の変更: `hermes cron cancel`、`--timezone`、`--grace-minutes`、`--catch-up` の追加。ジョブの指定は ID の代わりに名前（大文字小文字を区別しない）も使える（曖昧な場合は候補 ID を示して拒否される）。`script` はコマンドラインではなくファイルで、`--script "echo hi"` は作成時に拒否される。

- Source: https://hermesagent.com/docs/user-guide/features/cron (pinned to v1.0.3, retrieved 2026-12-13; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24)
