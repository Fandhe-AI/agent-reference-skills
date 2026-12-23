# リードレプリカ

## 概要

リードレプリカは読み取り専用のデータベースコピーで、読み取りワークロードをプライマリデータベースから分散できる。Pro プラン以上で利用可能。

## 設定方法

### ダッシュボードから

1. **Project Settings → Infrastructure → Read Replicas** に移動
2. **Add Replica** をクリック
3. リージョンを選択
4. コンピュートサイズを選択
5. **Create Replica** をクリック

## リージョン選択

リードレプリカはプライマリとは異なるリージョンに配置可能。ユーザーに近いリージョンに配置することでレイテンシを削減できる。

利用可能なリージョン:
- us-east-1, us-west-1, us-west-2
- eu-west-1, eu-west-2, eu-central-1
- ap-southeast-1, ap-southeast-2, ap-northeast-1
- sa-east-1
- その他（リージョン一覧を参照）

## API からの利用

リードレプリカへの振り分けは接続先のエンドポイントで決まる。

- API load balancer: Primary と Read Replica へリクエストを分散する。エンドポイントはダッシュボードの API Settings で確認する
- Data API の `GET` は利用者に最も近いデータベースへ geo-routing される。`GET` 以外は Primary へ送られる。Auth のリクエストは常に Primary が処理する
- 読み取り専用の Postgres 関数を REST API からレプリカで呼ぶには `rpc` の `get: true` を使う
- custom domain を使うとリクエストは load balancer を通らない。ダッシュボードの専用エンドポイントを使う
- すべてのレプリカを削除すると load balancer のエンドポイントも削除されるため、削除前にリクエスト先を Primary に戻す

```typescript
import { createClient } from '@supabase/supabase-js'

// SUPABASE_URL に load balancer またはレプリカ専用の API エンドポイントを指定する
const supabase = createClient(SUPABASE_URL, SUPABASE_PUBLISHABLE_KEY)
```

## ストリーミングレプリケーション

- PostgreSQL のネイティブなストリーミングレプリケーションを使用
- 非同期レプリケーション（通常数ミリ秒の遅延）
- レプリケーションラグはダッシュボードで確認可能

### レプリケーションラグの確認

```sql
-- プライマリで実行
SELECT
  client_addr,
  state,
  sent_lsn,
  write_lsn,
  flush_lsn,
  replay_lsn,
  pg_wal_lsn_diff(sent_lsn, replay_lsn) AS replication_lag_bytes
FROM pg_stat_replication;
```

## 注意事項

- リードレプリカは読み取り専用（書き込み不可）
- レプリケーション遅延があるため、強い整合性が必要な読み取りはプライマリを使用する
- 各レプリカに独立したコンピュートサイズを設定可能
- リードレプリカには独自の接続プーラーが割り当てられる
- リードレプリカの追加・削除はダウンタイムなしで可能

## 注意点（出典）

- Source: https://supabase.com/docs/guides/database/replication/read-replicas.md （取得日 2026-12-24。旧 URL `guides/platform/read-replicas` から移転）

## 関連

- [コンピュートとディスク](./compute-and-disk.md) — コンピュートサイズ
- [接続管理](../database/connections.md) — 接続方式
- [リージョン](./regions.md) — リージョン選択
