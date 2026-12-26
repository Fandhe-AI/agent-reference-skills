---
name: bullmq
description: >
  BullMQ (Node.js ジョブキュー v6.9、Redis / PostgreSQL バックエンド対応、Python / Elixir / .NET / PHP / Rust / Go 対応) リファレンス。
  Queue, Worker, Job, FlowProducer, QueueEvents, Relay (プロセス間リアルタイムメッセージング),
  PostgreSQL backend, createPostgresBackend, withBackend、レート制限、cron、delayed / repeatable / priority ジョブ、
  再試行、デッドレター、フロー、バッチ処理、メトリクス。
user-invocable: false
---

# BullMQ リファレンス

BullMQ (Node.js ジョブキューライブラリ、Redis / PostgreSQL バックエンド対応) の全ドキュメントを網羅したスキル。
ユーザーのタスクに応じて適切な README.md を読み、そこから個別ファイルへ辿ること。

対象: BullMQ v6.9.1（docs/gitbook @ tag v6.9.1、commit `b61829c7`、取得日 2026-12-23。npm `bullmq` latest 6.9.2、2026-12-26 確認）

追従メモ: 6.9.2（2026-12-25）の修正は 1 件で、Redis バックエンドが `BZPOPMIN` に渡す最小 block timeout を接続の能力にかかわらず常に 0.002 秒にする（AWS ElastiCache などは 0.001 秒を無期限ブロックとして扱うことがある。[#3516](https://github.com/taskforcesh/bullmq/issues/3516)）。v6.9.1 → v6.9.2 の `docs/gitbook` の差分は changelog だけのため、references は v6.9.1 のまま。

追従メモ: v6.7.6 → v6.9.1 の差分（ジョブ追加レートのメトリクス `bullmq.jobs.added`（6.9.0）、`createRedisBackendFactory`（6.8.0）、グローバルレート制限の duration 優先（6.7.15）、flows / job schedulers / telemetry span 名の記述訂正、Pro の `ConcurrencyPool` とグループ単位の `minSize` / `timeout` 等）を references に反映済み。以前の追従分は v6.3.15 → v6.7.6（Relay 新設、.NET SDK 等）。共有ガイドの各言語タブは収録せず TypeScript 中心の要約のままで、他言語の API は `references/languages/` と公式ページを参照。公式の Go SDK（`github.com/taskforcesh/bullmq-go` v0.2.0、v6.7.6 以降に新設）の 7 ページは `references/languages/go/` に収録し、changelog は `introduction.md` の Notes に要約した。

照合範囲: samples / scripts の v6.9.1 への更新は `samples/bulk-add.md`（内容の訂正を含む）と `scripts/install.md`（版表記）に限る。他の samples は今回の変更点に関する語の検索による確認のみで、全文の照合はしていない。`references/guide/relay/` の `example-*.md` 6 件は版表記を v6.7.6 のまま残す（対応する公式ページが v6.9.1 と同一であることを diff で確認済み）。

## ディレクトリ構成

```text
skills/bullmq/
  SKILL.md
  references/
    guide/
      README.md
      architecture.md
      connections.md
      going-to-production.md
      introduction.md
      migrations.md
      parallelism-and-concurrency.md
      queuescheduler.md
      rate-limiting.md
      retrying-failing-jobs.md
      returning-job-data.md
      troubleshooting.md
      events/
        README.md
        create-custom-events.md
        events.md
      flows/
        README.md
        adding-bulks.md
        continue-parent.md
        fail-parent.md
        flows.md
        get-flow-tree.md
        ignore-dependency.md
        remove-child-dependency.md
        remove-dependency.md
      job-schedulers/
        README.md
        job-schedulers.md
        manage-job-schedulers.md
        repeat-options.md
        repeat-strategies.md
      jobs/
        README.md
        deduplication.md
        delayed.md
        fifo.md
        getters.md
        job-data.md
        job-ids.md
        jobs.md
        lifo.md
        prioritized.md
        removing-jobs.md
        repeatable.md
        retrying-jobs.md
        stalled.md
      metrics/
        README.md
        metrics.md
        prometheus.md
      migrations/
        README.md
        bull-to-bullmq.md
        migrate-from-v5-to-v6.md
        migration-to-newer-versions.md
      nestjs/
        README.md
        producers.md
        queue-events-listeners.md
      postgresql-backend/
        README.md
        postgresql-backend.md
      queues/
        README.md
        adding-bulks.md
        auto-removal-of-jobs.md
        batches.md
        global-concurrency.md
        global-rate-limit.md
        meta.md
        queues.md
        removing-jobs.md
      redis-compatibility/
        README.md
        dragonfly.md
        redis-compatibility.md
      redis-hosting/
        README.md
        aws-elasticache.md
        aws-memorydb.md
      relay/
        README.md
        overview.md
        getting-started.md
        topics-and-patterns.md
        messages.md
        retained-messages.md
        nodes-and-failures.md
        backends.md
        reference.md
        relay-vs-kafka.md
        example-live-job-progress.md
        example-realtime-notifications.md
        example-cache-invalidation.md
        example-live-configuration.md
        example-controlling-workers.md
        example-cancelling-jobs-on-other-workers.md
      telemetry/
        README.md
        getting-started.md
        metrics.md
        running-a-simple-example.md
        running-jaeger.md
        telemetry.md
        traces.md
      workers/
        README.md
        auto-removal-of-jobs.md
        cancelling-jobs.md
        concurrency.md
        graceful-shutdown.md
        pausing-queues.md
        sandboxed-processors.md
        stalled-jobs.md
        workers.md
    patterns/
      README.md
      adding-bulks.md
      deduplication.md
      failing-fast-when-redis-is-down.md
      flows.md
      idempotent-jobs.md
      manual-retrying.md
      manually-fetching-jobs.md
      named-processor.md
      process-step-jobs.md
      redis-cluster.md
      stop-retrying-jobs.md
      throttle-jobs.md
      timeout-for-sandboxed-processors.md
      timeout-jobs.md
    bullmq-pro/
      README.md
      batches.md
      concurrency-pool.md
      install.md
      introduction.md
      new-releases.md
      support.md
      telemetry.md
      groups/
        README.md
        concurrency.md
        getters.md
        groups.md
        local-group-concurrency.md
        local-group-rate-limit.md
        max-group-size.md
        pausing-groups.md
        prioritized.md
        rate-limiting.md
        sandboxes-for-groups.md
      nestjs/
        README.md
        changelog.md
        producers.md
        queue-events-listeners.md
      observables/
        README.md
        cancelation.md
        observables.md
    languages/
      README.md
      dotnet.md
      elixir.md
      php.md
      python.md
      rust.md
      go/
        README.md
        introduction.md
        queues-and-jobs.md
        workers.md
        queue-events.md
        flows.md
        job-schedulers.md
        postgresql.md
  samples/
    README.md
    basic-queue-and-worker.md
    bulk-add.md
    concurrency.md
    delayed-jobs.md
    flow-producer.md
    graceful-shutdown.md
    job-scheduler-cron.md
    priority-jobs.md
    queue-events.md
    rate-limiting.md
    retry-with-backoff.md
    step-jobs.md
  scripts/
    README.md
    install.md
    telemetry.md
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する:

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの `references/{category}/README.md` を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| アーキテクチャ、Redis 接続設定、本番運用、並列性/並行性、QueueScheduler 廃止、トラブルシューティング | guide | [references/guide/README.md](references/guide/README.md) |
| キューの設定、バルク追加、バッチ処理の使い分け（addBulk / FlowProducer.addBulk / Pro batches）、グローバル並行数、ジョブ自動削除 | guide/queues | [references/guide/queues/README.md](references/guide/queues/README.md) |
| ワーカーの並行処理、グレースフルシャットダウン、サンドボックス | guide/workers | [references/guide/workers/README.md](references/guide/workers/README.md) |
| ジョブの種類（遅延・繰り返し・優先度・FIFO/LIFO）、リトライ、重複排除 | guide/jobs | [references/guide/jobs/README.md](references/guide/jobs/README.md) |
| ジョブスケジューラ、cron、繰り返し戦略 | guide/job-schedulers | [references/guide/job-schedulers/README.md](references/guide/job-schedulers/README.md) |
| 親子ジョブ、FlowProducer、依存関係管理 | guide/flows | [references/guide/flows/README.md](references/guide/flows/README.md) |
| イベントリスニング、QueueEvents、カスタムイベント、リアルタイム更新（ダッシュボード / SSE） | guide/events | [references/guide/events/README.md](references/guide/events/README.md) |
| PostgreSQL バックエンド（createPostgresBackend、withBackend、runMigrations によるスキーマ移行、Redis なし運用） | guide/postgresql-backend | [references/guide/postgresql-backend/README.md](references/guide/postgresql-backend/README.md) |
| メトリクス収集、Prometheus 連携（OpenTelemetry のジョブ追加レートは guide/telemetry） | guide/metrics | [references/guide/metrics/README.md](references/guide/metrics/README.md) |
| OpenTelemetry、トレース、Jaeger 連携 | guide/telemetry | [references/guide/telemetry/README.md](references/guide/telemetry/README.md) |
| Relay（プロセス間リアルタイムメッセージング、topic / pattern、retained message、lease / recovery、Redis・PostgreSQL バックエンド、`Relay` API、ライブ進捗・通知・キャッシュ無効化・設定配信・ワーカー制御・他ワーカーのジョブキャンセル例。experimental、v6.4.0+） | guide/relay | [references/guide/relay/README.md](references/guide/relay/README.md) |
| Redis 互換性、Dragonfly 対応 | guide/redis-compatibility | [references/guide/redis-compatibility/README.md](references/guide/redis-compatibility/README.md) |
| AWS MemoryDB / ElastiCache でのホスティング | guide/redis-hosting | [references/guide/redis-hosting/README.md](references/guide/redis-hosting/README.md) |
| NestJS との統合、Queue インジェクション | guide/nestjs | [references/guide/nestjs/README.md](references/guide/nestjs/README.md) |
| BullMQ / Bull からの移行、バージョンアップ、v5 → v6 移行 | guide/migrations | [references/guide/migrations/README.md](references/guide/migrations/README.md) |
| 冪等性、スロットル、ステップ処理等の実装パターン | patterns | [references/patterns/README.md](references/patterns/README.md) |
| BullMQ Pro（グループ、Observable、バッチ、ConcurrencyPool） | bullmq-pro | [references/bullmq-pro/README.md](references/bullmq-pro/README.md) |
| BullMQ Pro グループ（並行数・レート制限・優先度） | bullmq-pro/groups | [references/bullmq-pro/groups/README.md](references/bullmq-pro/groups/README.md) |
| BullMQ Pro Observable（キャンセル） | bullmq-pro/observables | [references/bullmq-pro/observables/README.md](references/bullmq-pro/observables/README.md) |
| BullMQ Pro NestJS 統合 | bullmq-pro/nestjs | [references/bullmq-pro/nestjs/README.md](references/bullmq-pro/nestjs/README.md) |
| Python / Elixir / .NET / PHP / Rust での利用 | languages | [references/languages/README.md](references/languages/README.md) |
| Go での利用（`bullmq-go`、`redisbackend` / `postgresbackend`、Queue / Worker / QueueEvents / FlowProducer / job schedulers、graceful shutdown、キャンセル） | languages/go | [references/languages/go/README.md](references/languages/go/README.md) |
| 典型的な使い方を知りたい（最小構成・フロー・スケジューラ等） | samples | [samples/README.md](samples/README.md) |
| インストール・CLI コマンド、テレメトリセットアップ | scripts | [scripts/README.md](scripts/README.md) |
