# Realtime 制限・ベンチマーク・エラーコード

Realtime の同時接続数、メッセージサイズ、レート制限、料金、エラーコード。

## 概要

Supabase Realtime にはプランごとに異なる制限が設けられている。同時接続数、メッセージサイズ、メッセージレート、チャネル数などに上限があり、プロダクション環境ではこれらの制限を理解した上で設計する必要がある。

### プラン別の制限

| 項目 | Free | Pro | Team | Enterprise |
|------|------|-----|------|------------|
| 同時接続数 | 200 | 10,000 | 10,000 | 10,000+ |
| 1 秒あたりのメッセージ数 | 100 | 2,500 | 2,500 | 2,500+ |
| 1 秒あたりのチャネル参加数 | 100 | 2,500 | 2,500 | 2,500+ |
| 接続あたりのチャネル数 | 100 | 100 | 100 | 100+ |
| オブジェクトあたりの Presence キー | 10 | 10 | 10 | 10+ |
| 1 秒あたりの Presence メッセージ | 20 | 1,000 | 1,000 | 1,000+ |
| クライアントあたり 30 秒間の Presence 呼び出し | 5 | 5 | 5 | 5 |
| Broadcast payload | 256 KB | 3,000 KB | 3,000 KB | 3,000+ KB |
| Postgres Changes payload | 1,024 KB | 1,024 KB | 1,024 KB | 1,024+ KB |
| Replay の保持期間 | 72 時間 | 72 時間 | 72 時間 | 72 時間 |
| 1 回の replay で返すメッセージ | 100 | 100 | 100 | 100 |

- 制限はプロジェクト単位で設定でき、有料プランはサポートへの依頼で引き上げられる
- Postgres Changes の payload が上限に達すると、`new` / `old` には値が 64 バイト以下のフィールドだけが含まれる
- Presence キーは全プランで 1,024 バイトまで。超えると join が `PresenceKeyTooLarge` で始まる `reason` で拒否される

### 料金

| 項目 | Free | Pro | Team |
|------|------|-----|------|
| Peak Connections | 200 まで無料 | 500 まで含む | 500 まで含む |
| Messages | 200万/月まで無料 | 500万/月まで含む | 500万/月まで含む |
| 追加 Peak Connections | 不可 | $10 / 1,000 接続 | $10 / 1,000 接続 |
| 追加 Messages | 不可 | $2.50 / 100万メッセージ | $2.50 / 100万メッセージ |

料金表の接続数は料金に含まれる枠で、上の「プラン別の制限」の同時接続数（技術的な上限）とは別。課金されるのは枠を超えた分だけ。Source: https://supabase.com/docs/guides/realtime/pricing.md （取得日 2026-12-24）

### 制限超過時のエラー

| メッセージ | 説明 |
|-----------|------|
| `too_many_channels` | 1 接続で参加しているチャネルが多すぎる |
| `too_many_connections` | プロジェクトの同時接続数が多すぎる |
| `too_many_joins` | 1 秒あたりのチャネル参加が多すぎる |
| `tenant_events` | メッセージが多すぎるため切断される（`supabase-js` は流量が下がると自動で再接続） |

join エラーの `reason` は `ChannelRateLimitReached` / `ConnectionRateLimitReached` / `ClientJoinRateLimitReached` / `PresenceKeyTooLarge` で始まることもある。`subscribe()` のコールバックの status（`CHANNEL_ERROR` / `TIMED_OUT` / `CLOSED`）はクライアント側の状態。

## コード例

```typescript
import { createClient } from '@supabase/supabase-js'

const supabase = createClient(SUPABASE_URL, SUPABASE_ANON_KEY, {
  realtime: {
    params: {
      eventsPerSecond: 10, // クライアントの送信レート制限
    },
  },
})

// --- エラーハンドリング ---

const channel = supabase.channel('room-1')

channel
  .on('broadcast', { event: 'message' }, (payload) => {
    console.log('Received:', payload)
  })
  .subscribe((status, err) => {
    if (status === 'SUBSCRIBED') {
      console.log('Connected successfully')
    }
    if (status === 'CHANNEL_ERROR') {
      console.error('Channel error:', err?.message)
      // RLS ポリシー違反や認可エラーの可能性
    }
    if (status === 'TIMED_OUT') {
      console.error('Connection timed out')
      // ネットワーク問題やサーバー過負荷の可能性
    }
    if (status === 'CLOSED') {
      console.log('Channel closed')
    }
  })

// --- 接続状態の監視 ---

supabase.realtime.onOpen(() => {
  console.log('WebSocket connected')
})

supabase.realtime.onClose(() => {
  console.log('WebSocket disconnected')
})

supabase.realtime.onError((error) => {
  console.error('WebSocket error:', error)
})

// --- レート制限を考慮した送信 ---

// eventsPerSecond を超えないように送信を制御する
// supabase-js は内部的にキューイングを行うが、超過時は警告が出る
async function sendWithRateLimit(channel: any, event: string, payload: any) {
  try {
    const result = await channel.send({
      type: 'broadcast',
      event,
      payload,
    })
    if (result === 'ok') {
      console.log('Message sent successfully')
    } else if (result === 'timed out') {
      console.warn('Message send timed out')
    } else {
      console.error('Message send failed:', result)
    }
  } catch (error) {
    console.error('Send error:', error)
  }
}
```

## 注意点

- Peak Connections は同時接続数の最大値で計測される。請求期間中の最大ピーク値が課金対象
- Messages は送受信の合計でカウントされる。1つの Broadcast メッセージが10クライアントに配信される場合、11メッセージ（1送信 + 10受信）としてカウントされる
- payload サイズの制限は payload 全体に対する制限。Base64 エンコードされたデータなどは実データよりサイズが大きくなるため注意
- Free プランでは制限を超えた場合、新規接続が拒否される。既存接続は維持される
- `eventsPerSecond` のデフォルト値は 10。高頻度の送信が必要な場合は値を増やすことができるが、サーバー側のレート制限も考慮すること
- Postgres Changes は論理レプリケーションのスロットを消費するため、過度に多くのリスナーを設定するとデータベースのパフォーマンスに影響する
- 大規模なアプリケーションでは、チャネル設計（粒度）を適切に行い、不要なメッセージの配信を最小限に抑えることが重要
- Source: https://supabase.com/docs/guides/realtime/limits.md （取得日 2026-12-24）
- Source: https://supabase.com/docs/guides/realtime/pricing.md （料金表の Peak Connections と Messages、取得日 2026-12-24）

## 関連

- [Realtime 概要](./overview.md)
- [Broadcast](./broadcast.md)
- [Presence](./presence.md)
- [Postgres Changes](./postgres-changes.md)
- [認可](./authorization.md)
- [プロトコル](./protocol.md)
