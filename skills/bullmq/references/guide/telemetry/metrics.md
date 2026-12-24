# Metrics (Telemetry)

BullMQ は OpenTelemetry を通じたメトリクス収集もサポートしています。ジョブの完了/失敗カウントや処理時間などの定量データを収集し、オブザーバビリティバックエンドにエクスポートできます。

## メトリクスの有効化

```typescript
import { Queue } from 'bullmq';
import { BullMQOtel } from 'bullmq-otel';

const telemetry = new BullMQOtel({
  tracerName: 'my-app',
  meterName: 'my-app',
  version: '1.0.0',
  enableMetrics: true,
});

const queue = new Queue('myQueue', {
  connection: { host: '127.0.0.1', port: 6379 },
  telemetry,
});
```

```typescript
import { Worker } from 'bullmq';
import { BullMQOtel } from 'bullmq-otel';

const telemetry = new BullMQOtel({
  tracerName: 'my-app',
  meterName: 'my-app',
  version: '1.0.0',
  enableMetrics: true,
});

const worker = new Worker(
  'myQueue',
  async job => {
    return 'some value';
  },
  {
    connection: { host: '127.0.0.1', port: 6379 },
    telemetry,
  },
);
```

## カウンター

| Metric Name | Description |
|-------------|-------------|
| `bullmq.jobs.added` | `Queue.add` / `Queue.addBulk` / `FlowProducer` で追加されたジョブ数（6.9.0+） |
| `bullmq.jobs.completed` | 正常に完了したジョブ数 |
| `bullmq.jobs.failed` | 全リトライ後に失敗したジョブ数 |
| `bullmq.jobs.delayed` | delayed 状態に移行したジョブ数（リトライ遅延含む） |
| `bullmq.jobs.retried` | 即座にリトライされたジョブ数 |
| `bullmq.jobs.waiting` | waiting 状態に戻されたジョブ数 |
| `bullmq.jobs.waiting_children` | waiting-children 状態に移行したジョブ数 |

## ヒストグラム

| Metric Name | Description | Unit |
|-------------|-------------|------|
| `bullmq.job.duration` | ジョブの処理時間 | milliseconds |

## ゲージ

| Metric Name | Description | Unit |
|-------------|-------------|------|
| `bullmq.queue.jobs` | 状態別のキュー内ジョブ数 | `{jobs}` |

ゲージは `recordJobCountsMetric()` 呼び出し時に記録されます。`bullmq.queue.jobs.state` 属性で状態（waiting, active, completed, failed, delayed, prioritized, paused, waiting-children）を識別します。

## メトリクス属性

### 共通属性（全メトリクス）

| Attribute | Description |
|-----------|-------------|
| `bullmq.queue.name` | キュー名 |

### Job メトリクス属性（カウンター・ヒストグラム）

| Attribute | Description |
|-----------|-------------|
| `bullmq.job.name` | ジョブ名 |
| `bullmq.job.state` | ジョブの状態（completed, failed, delayed, retried, waiting, waiting-children）。`bullmq.jobs.added` には付かない |

`bullmq.jobs.added` の属性は `bullmq.queue.name`、`bullmq.job.name`、カスタム属性（Notes 参照）。

### ゲージ属性（`bullmq.queue.jobs` のみ）

| Attribute | Description |
|-----------|-------------|
| `bullmq.queue.jobs.state` | ジョブ状態（waiting, active, completed, failed 等） |

## BullMQOtel 設定オプション

```typescript
interface BullMQOtelOptions {
  tracerName?: string;    // トレーサー名（デフォルト: 'bullmq'）
  meterName?: string;     // メーター名（デフォルト: 'bullmq'）
  version?: string;       // バージョン文字列
  enableMetrics?: boolean; // メトリクス収集の有効化（デフォルト: false）
}
```

## カスタムメトリクスオプション

Worker や Queue に渡す前に、カスタムオプションでメトリクスを事前設定できます:

```typescript
import { BullMQOtel } from 'bullmq-otel';
import { Queue, Worker } from 'bullmq';

const telemetry = new BullMQOtel({
  tracerName: 'my-app',
  meterName: 'my-app',
  version: '1.0.0',
  enableMetrics: true,
});

// カスタムオプションでカウンターを事前設定
telemetry.meter.createCounter('bullmq.jobs.completed', {
  description: 'Custom description for completed jobs',
  unit: '1',
});

// カスタムオプションでヒストグラムを事前設定
telemetry.meter.createHistogram('bullmq.job.duration', {
  description: 'Custom job processing duration',
  unit: 's',
});

// カスタムオプションでゲージを事前設定
telemetry.meter.createGauge('bullmq.queue.jobs', {
  description: 'Current number of jobs in the queue by state',
  unit: '{jobs}',
});

const queue = new Queue('myQueue', {
  connection: { host: '127.0.0.1', port: 6379 },
  telemetry,
});

const worker = new Worker(
  'myQueue',
  async job => {
    return 'some value';
  },
  {
    connection: { host: '127.0.0.1', port: 6379 },
    telemetry,
  },
);

// ゲージメトリクスを記録
const jobCounts = await queue.recordJobCountsMetric();
```

`BullMQOTelMeter` は名前でメトリクスをキャッシュし、BullMQ が同名で内部的に作成する場合はキャッシュ済みインスタンスが返されます。

## 後方互換性

```typescript
// 旧スタイル（トレースのみ）
const telemetry = new BullMQOtel('my-app', '1.0.0');

// 新スタイル（トレース + メトリクス）
const telemetry = new BullMQOtel({
  tracerName: 'my-app',
  version: '1.0.0',
  enableMetrics: true,
});
```

## メトリクスのエクスポート

```typescript
import {
  MeterProvider,
  PeriodicExportingMetricReader,
} from '@opentelemetry/sdk-metrics';
import { OTLPMetricExporter } from '@opentelemetry/exporter-metrics-otlp-http';
import { metrics } from '@opentelemetry/api';

const metricExporter = new OTLPMetricExporter({
  url: 'http://localhost:4318/v1/metrics',
});

const meterProvider = new MeterProvider({
  readers: [
    new PeriodicExportingMetricReader({
      exporter: metricExporter,
      exportIntervalMillis: 10000,
    }),
  ],
});

metrics.setGlobalMeterProvider(meterProvider);

const telemetry = new BullMQOtel({
  tracerName: 'my-app',
  enableMetrics: true,
});
```

## Notes

- メトリクス収集は `enableMetrics: true` で明示的に有効にする必要があります（デフォルト: false）
- MeterProvider は BullMQ インスタンス作成前にセットアップしてください
- カスタムメトリクスオプションを使用すると、BullMQ のデフォルトオプションは無視されます
- Source: https://github.com/taskforcesh/bullmq/blob/v6.9.1/docs/gitbook/guide/telemetry/metrics.md (tag v6.9.1, fetched 2026-12-23).

### Measuring the job addition rate (6.9.0+)

`bullmq.jobs.added` is incremented every time a job is stored through `Queue.add` or `Queue.addBulk`. In `addBulk` every stored job is counted individually, so if only part of a bulk is stored, only those jobs are counted. Jobs that fail validation or fail to be stored are not counted. Jobs created through `FlowProducer.add` and `FlowProducer.addBulk` are counted as well, using the name of the queue each job was added to as `bullmq.queue.name`.

PromQL example:

```text
sum by (bullmq_job_name) (rate(bullmq_jobs_added_total[5m]))
```

You can add more dimensions with the `jobsAddedMetricAttributes` option of `Queue` and `FlowProducer`, either as a static object or as a function evaluated for each added job. The function receives the job `name`, its `data` and its `opts`:

```typescript
// Static attributes
const queue = new Queue('myQueue', {
  connection,
  telemetry,
  jobsAddedMetricAttributes: { 'app.tenant': 'acme' },
});

// Attributes computed per job
const tenantQueue = new Queue('myQueue', {
  connection,
  telemetry,
  jobsAddedMetricAttributes: ({ name, data, opts }) => ({
    'app.tenant': data.tenant,
    'app.priority': opts?.priority ?? 0,
  }),
});
```

The same option is available on `FlowProducer`. It applies to every job of the flow (parents and children, whatever their queue):

```typescript
import { FlowProducer } from 'bullmq';

// Static attributes
const flowProducer = new FlowProducer({
  connection,
  telemetry,
  jobsAddedMetricAttributes: { 'app.tenant': 'acme' },
});

// Attributes computed per job of the flow
const flowProducerWithFn = new FlowProducer({
  connection,
  telemetry,
  jobsAddedMetricAttributes: ({ name, data, opts }) => ({
    'app.tenant': data.tenant,
    'app.priority': opts?.priority ?? 0,
  }),
});

await flowProducer.add({
  name: 'parentJob',
  queueName: 'parentQueue',
  data: { tenant: 'acme' },
  children: [
    { name: 'childJob', queueName: 'childQueue', data: { tenant: 'acme' } },
  ],
});
```

`bullmq.queue.name` and `bullmq.job.name` cannot be overridden. If the function throws, the job is still added and the error is emitted as an `error` event on the `Queue` or `FlowProducer`. Every distinct combination of attribute values creates a new time series: avoid high-cardinality values such as job ids or user ids, and be careful with values taken from `data`.

## Related

- [./telemetry.md](./telemetry.md) — テレメトリの概要
- [./traces.md](./traces.md) — 分散トレースの実装
- [./getting-started.md](./getting-started.md) — セットアップ手順
- [../metrics/metrics.md](../metrics/metrics.md) — BullMQ 組み込みメトリクス
