# Broadcast

低遅延のクライアント間メッセージングを実現する Realtime 機能。

## 概要

Broadcast は、同じチャネルに参加しているクライアント間で低遅延のメッセージを送受信する仕組みである。メッセージは Realtime サーバーを経由して配信される。データベースを介さないため高速であり、チャットメッセージ、カーソル位置の共有、ゲームの状態同期などに適している。

### 主要な概念

- **channel.send()**: チャネルにメッセージを送信する
- **channel.on('broadcast', ...)**: チャネルからメッセージを受信するリスナーを登録する
- **self オプション**: `true` にすると、送信者自身にもメッセージが配信される（デフォルト: `false`）
- **ack オプション**: `true` にすると、サーバーがメッセージ受信を確認応答する（デフォルト: `false`）
- **persist**: `send()` / `httpSend()` で `realtime.messages` に保存し、後から参加するクライアントが replay できるようにする（プライベートチャネルのみ）
- **replay オプション**: プライベートチャネルで保存済みの過去メッセージを取得する（Database 経由の Broadcast と `persist` 付きの送信）

### 配信フロー

1. クライアント A が `channel.send()` でメッセージを送信
2. Realtime サーバーがメッセージを受信
3. 同じチャネルに参加している全クライアント（B, C, ...）にメッセージを配信
4. `self: true` の場合、クライアント A にも配信される

### 送信方法の比較

| 方法 | 説明 |
|------|------|
| クライアントライブラリ | WebSocket でクライアント→サーバー→ブロードキャスト |
| REST API | HTTP リクエスト → WebSocket でクライアントへ配信 |
| データベース（`realtime.send()`） | `realtime.messages` に挿入 → 論理レプリケーション経由で配信 |
| データベース（`realtime.broadcast_changes()`） | DB 変更イベントをトリガー経由で構造化して配信 |

### パブリック / プライベートチャネル

- **パブリック（`private: false`）**: 認証なしで subscribe 可能
- **プライベート（`private: true`）**: RLS ポリシーが許可したクライアントのみ subscribe 可能（ログインの有無ではなくポリシーで決まる）

## コード例

```typescript
import { createClient } from '@supabase/supabase-js'

const supabase = createClient(SUPABASE_URL, SUPABASE_ANON_KEY)

// --- 基本的な Broadcast の送受信 ---

const channel = supabase.channel('room-1', {
  config: {
    broadcast: {
      self: true, // 自分にも配信する
      ack: true,  // サーバーからの確認応答を待つ
    },
  },
})

// 受信リスナーの登録
channel.on('broadcast', { event: 'chat-message' }, (payload) => {
  console.log('Received:', payload.payload)
  // payload.payload にユーザーが送信したデータが入る
})

channel.subscribe(async (status) => {
  if (status === 'SUBSCRIBED') {
    // メッセージの送信
    const result = await channel.send({
      type: 'broadcast',
      event: 'chat-message',
      payload: {
        user: 'alice',
        message: 'Hello, world!',
        timestamp: new Date().toISOString(),
      },
    })
    console.log('Send result:', result) // ack: true の場合 'ok' が返る
  }
})

// --- 複数イベントの使い分け ---

const gameChannel = supabase.channel('game-room')

gameChannel
  .on('broadcast', { event: 'player-move' }, (payload) => {
    console.log('Player moved:', payload.payload)
  })
  .on('broadcast', { event: 'player-chat' }, (payload) => {
    console.log('Chat:', payload.payload)
  })
  .subscribe()

// --- REST API での Broadcast 送信（サーバーサイド） ---
// WebSocket 接続なしでサーバーから Broadcast を送信できる

const response = await fetch(
  `${SUPABASE_URL}/realtime/v1/api/broadcast`,
  {
    method: 'POST',
    headers: {
      apikey: SUPABASE_ANON_KEY,
      'Content-Type': 'application/json',
      Authorization: `Bearer ${SUPABASE_ANON_KEY}`,
    },
    body: JSON.stringify({
      messages: [
        {
          topic: 'room-1',
          event: 'chat-message',
          payload: { user: 'server', message: 'Server notification' },
        },
      ],
    }),
  }
)

// --- データベースからの Broadcast ---

// 1. realtime.send() — 任意のメッセージを realtime.messages に挿入して配信
// 第4引数: false = パブリック, true = プライベート（認証必須）

// 2. realtime.broadcast_changes() — DB 変更イベントをトリガー経由で配信
```

```sql
-- realtime.send() によるデータベース Broadcast
select realtime.send(
  jsonb_build_object('hello', 'world'),  -- payload
  'event',                               -- event 名
  'topic',                               -- チャネルトピック
  false                                  -- プライベートかどうか
);

-- realtime.broadcast_changes() によるトリガー Broadcast
-- テーブルの INSERT/UPDATE/DELETE を自動的に Broadcast する
create or replace function broadcast_changes()
returns trigger
language plpgsql
as $$
begin
  perform realtime.broadcast_changes(
    'table-changes',         -- topic
    tg_op,                   -- INSERT | UPDATE | DELETE
    tg_op,                   -- event 名
    tg_table_schema,
    tg_table_name,
    new,
    old
  );
  return null;
end;
$$;

-- トリガーに設定
create trigger broadcast_changes
after insert or update or delete on public.messages
for each row execute function broadcast_changes();
```

### メッセージの保存と replay

`persist: true` は最大の 72 時間、`persist: { ttl }` は秒指定（1〜259200）の間 replay の対象にする。

```js
const channel = supabase.channel('room:1', {
  config: {
    private: true,
    broadcast: { ack: true },
  },
})

channel.subscribe(async (status) => {
  if (status !== 'SUBSCRIBED') return

  // Store for the maximum retention
  const result = await channel.send({
    type: 'broadcast',
    event: 'message',
    payload: { text: 'Hello' },
    persist: true,
  })
  console.log(result) // 'ok', or an error code

  // Keep available for replay for one hour
  await channel.send({
    type: 'broadcast',
    event: 'message',
    payload: { text: 'Hello again' },
    persist: { ttl: 3600 },
  })
})
```

サーバーからは subscribe せずに `httpSend()` を使える。

```js
const channel = supabase.channel('room:1', { config: { private: true } })

const result = await channel.httpSend(
  'message',
  { text: 'Hello' },
  { persist: { ttl: 3600 } }
)
console.log(result) // { success: true } when Realtime accepts it
```

保存には `broadcast` に加えて `persistence` extension の `insert` policy が要る。WebSocket での送信と replay の受信では private チャネルに参加するため、`select` policy も要る。REST（`httpSend`）の送信は参加しないため `insert` policy だけでよい。匿名サインインのユーザーも `authenticated` ロールを持つため、除外するときは `is_anonymous` claim を確認する。

```sql
create policy "authenticated can send and store broadcast on topic"
on "realtime"."messages"
for insert
to authenticated
with check (
  (select realtime.topic()) = 'room:1'
  and realtime.messages.extension in ('broadcast', 'persistence')
);
```

参加側は `replay` を指定する。

```typescript
const channel = supabase.channel('room:1', {
  config: {
    private: true,  // プライベートチャネル
    broadcast: {
      replay: {
        since: Date.now() - 60 * 60 * 1000, // 1時間前から（ミリ秒）
        limit: 25,                           // 1〜100 件（省略時 25）
      },
    },
  },
})

channel.subscribe()
```

## 注意点

- `send()` は subscribe 完了後（`SUBSCRIBED` ステータス確認後）に呼ぶこと
- `ack: false`（デフォルト）の場合、`send()` は即座に `'ok'` を返すがサーバー到達は保証されない
- `ack: true` の場合、`send()` は Promise を返しサーバーからの確認を待つ。タイムアウト時は `'timed out'` が返る
- `self: false`（デフォルト）の場合、送信者自身には配信されない。ローカル状態の更新は別途行う必要がある
- クライアントや REST から送る Broadcast は `persist` を指定しない限り保存されない。`persist` は supabase-js 2.119.0 以降（protocol 2.0.0）
- `realtime.messages` の行は 72 時間保持（日次パーティション単位で削除するため少し長く残ることがある）。`ttl` は replay が返す期間で、行の削除時期ではない
- Database 経由の Broadcast には `ttl`・`ack`・`persistence` policy の確認が無い。batch の REST エンドポイントは `persist` を無視する
- Realtime は配信後に保存する。`persistence_invalid_ttl` 以外のエラー後に再送すると購読者は二重に受け取る
- REST API での Broadcast はサーバーサイドからの通知やバッチ送信に適している
- payload サイズの上限はプラン別（Free 256 KB、Pro / Team 3,000 KB）。[制限](./limits.md) を参照
- public チャネルへの参加を禁じて private チャネルだけに限定する場合は、ダッシュボードの Realtime 設定で「Allow public access」を無効化する（private チャネルの利用自体には、RLS policy と `private: true` があればよい）
- Source: https://supabase.com/docs/guides/realtime/broadcast.md 、 https://supabase.com/changelog/realtime-replay-ga.md （2026-12-11 GA、取得日 2026-12-24）。self-hosted は Realtime v2.180.0 以降

## 関連

- [Realtime 概要](./overview.md)
- [Presence](./presence.md)
- [認可](./authorization.md)
- [制限](./limits.md)
