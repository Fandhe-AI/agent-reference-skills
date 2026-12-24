# Realtime プロトコル

Supabase Realtime の WebSocket プロトコル仕様。

## 概要

Supabase Realtime は Phoenix Channel プロトコルをベースとした WebSocket 通信を使用する。クライアントとサーバー間で JSON フォーマットのメッセージをやり取りし、チャネルの参加・離脱・イベント送受信を行う。

### WebSocket 接続 URL

```
wss://<project-ref>.supabase.co/realtime/v1/websocket?apikey=<anon-key>&vsn=2.0.0
```

`vsn` は `1.0.0`（既定）か `2.0.0`。`2.0.0` は text と binary の WebSocket フレームを使い、supabase-js は WebSocket で既定にしている（`persist` に必要）。

### メッセージフォーマット

メッセージの形式は `vsn` で異なる。どちらも以下の5つのフィールドを持つ。

`1.0.0`（既定）はすべて text フレームで、JSON オブジェクト形式。

```json
{
  "topic": "realtime:presence-room",
  "event": "phx_join",
  "payload": {
    "config": {
      "broadcast": {
        "ack": false,
        "self": false
      },
      "presence": {
        "enabled": false
      },
      "private": false
    }
  },
  "ref": "1",
  "join_ref": "1"
}
```

`2.0.0` の text フレームは JSON 配列で、要素の順序は固定。

```
[join_ref, ref, topic, event, payload]
```

| フィールド | 説明 |
|-----------|------|
| `join_ref` | チャネル参加時の参照 ID。同じチャネルの全メッセージで共有される。サーバーからのメッセージでは `null` の場合もある |
| `ref` | メッセージの一意な参照 ID。リクエスト/レスポンスの対応付けに使用される |
| `topic` | チャネルのトピック名。`realtime:<channel-name>` 形式 |
| `event` | イベント名。システムイベントまたはユーザー定義イベント |
| `payload` | メッセージのペイロード（任意の JSON オブジェクト） |

### システムイベント

| イベント | 方向 | 説明 |
|---------|------|------|
| `phx_join` | Client -> Server | チャネルへの参加リクエスト |
| `phx_leave` | Client -> Server | チャネルからの離脱リクエスト |
| `phx_reply` | Server -> Client | リクエストへの応答（JOIN の成功/失敗など） |
| `phx_error` | Server -> Client | チャネルエラー |
| `phx_close` | Server -> Client | チャネルのクローズ |
| `heartbeat` | Client -> Server | 接続維持のためのハートビート |

### Heartbeat

接続を維持するため、クライアントは定期的に heartbeat メッセージを送信する必要がある。少なくとも 25 秒ごとに、topic `phoenix`・空の payload で送る。heartbeat が一定時間送信されないと、サーバーは接続を切断する。

### Broadcast の `persist` とエラーコード

protocol `2.0.0` の Broadcast は metadata に `persist`（`true` は 72 時間、`{"ttl": <seconds>}` は 1〜259200）を指定できる。`persist` が有効なのは private チャネルの binary フレームだけで、それ以外では保存せずに配信し、エラーも返さない（下のコード例の text フレームに足しても保存されない）。`ack` を有効にした送信が失敗すると、応答にエラーコードが返る。

| コード | 意味 |
|--------|------|
| `unauthorized` | `realtime.messages` の write policy が拒否 |
| `payload_size_exceeded` | payload が上限超過（public チャネルで起きる唯一のエラー） |
| `persistence_unauthorized` | 配信されたが保存されない（RLS が保存を許可していない） |
| `persistence_rate_limit` | 配信されたが保存されない（接続の保存数上限超過） |
| `persistence_buffer_full` / `persistence_failed` | 配信されたが保存されない |
| `persistence_unavailable` / `persistence_timeout` | 配信済みで、保存されたかは不定 |
| `persistence_invalid_ttl` | 配信も保存もされない（`persist` / `ttl` が不正） |

全コードは公式の protocol ガイドを参照。

## コード例

下の低レベルメッセージ例は `2.0.0` の text フレーム（配列形式）。`vsn=1.0.0` では使えない。

```typescript
// --- 低レベルのプロトコルメッセージ例（参考用） ---
// 通常は supabase-js が自動的に処理するため、直接操作する必要はない

// Heartbeat メッセージ
// Client -> Server
[null, "1", "phoenix", "heartbeat", {}]
// Server -> Client (reply)
[null, "1", "phoenix", "phx_reply", { "status": "ok", "response": {} }]

// チャネル JOIN
// Client -> Server
["1", "1", "realtime:room-1", "phx_join", {
  "config": {
    "broadcast": { "self": false, "ack": false },
    "presence": { "key": "" },
    "postgres_changes": [
      {
        "event": "*",
        "schema": "public",
        "table": "messages",
        "filter": ""
      }
    ]
  },
  "access_token": "<jwt-token>"
}]
// Server -> Client (reply)
["1", "1", "realtime:room-1", "phx_reply", {
  "status": "ok",
  "response": {
    "postgres_changes": [
      { "id": 12345, "event": "*", "schema": "public", "table": "messages", "filter": "" }
    ]
  }
}]

// Broadcast メッセージの送信
// Client -> Server
["1", "2", "realtime:room-1", "broadcast", {
  "type": "broadcast",
  "event": "chat-message",
  "payload": { "user": "alice", "message": "Hello!" }
}]

// Broadcast メッセージの受信
// Server -> Client
[null, null, "realtime:room-1", "broadcast", {
  "type": "broadcast",
  "event": "chat-message",
  "payload": { "user": "alice", "message": "Hello!" }
}]

// Postgres Changes イベントの受信
// Server -> Client
[null, null, "realtime:room-1", "postgres_changes", {
  "data": {
    "columns": [
      { "name": "id", "type": "int8" },
      { "name": "content", "type": "text" }
    ],
    "commit_timestamp": "2024-01-01T00:00:00.000Z",
    "errors": null,
    "old_record": {},
    "record": { "id": 1, "content": "Hello" },
    "schema": "public",
    "table": "messages",
    "type": "INSERT"
  },
  "ids": [12345]
}]

// Presence の状態追跡
// Client -> Server
["1", "3", "realtime:room-1", "presence", {
  "type": "presence",
  "event": "track",
  "payload": {
    "user_id": "user-123",
    "username": "alice"
  }
}]

// チャネル LEAVE
// Client -> Server
["1", "4", "realtime:room-1", "phx_leave", {}]
```

```typescript
// --- supabase-js での Realtime 設定オプション ---

import { createClient } from '@supabase/supabase-js'

const supabase = createClient(SUPABASE_URL, SUPABASE_ANON_KEY, {
  realtime: {
    params: {
      eventsPerSecond: 10, // 1秒あたりの最大イベント数
    },
    heartbeatIntervalMs: 25000, // heartbeat 間隔（ミリ秒）
    timeout: 10000,             // タイムアウト（ミリ秒）
  },
})
```

## 注意点

- 通常のアプリケーション開発では、supabase-js がプロトコルの詳細を抽象化するため、低レベルのプロトコルを直接操作する必要はない
- heartbeat が途絶えるとサーバーが接続を切断する。supabase-js はハートビートを自動送信する
- `join_ref` はチャネル参加ごとに一意で、再接続時にサーバーが以前のセッションと区別するために使用される
- `ref` は各メッセージに一意で、`phx_reply` の `ref` と照合してリクエスト/レスポンスを対応付ける
- トピック名は内部的に `realtime:` プレフィックスが付与される
- WebSocket 接続の URL には `apikey` クエリパラメータが必要。`vsn`（バージョン）は省略でき、既定は `1.0.0`
- 接続が切断された場合、supabase-js は自動的に再接続を試みる（指数バックオフ）
- Source: https://supabase.com/docs/guides/realtime/protocol.md （取得日 2026-12-24）

## 関連

- [Realtime 概要](./overview.md)
- [Broadcast](./broadcast.md)
- [Presence](./presence.md)
- [Postgres Changes](./postgres-changes.md)
- [制限](./limits.md)
