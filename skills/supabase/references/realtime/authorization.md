# Realtime 認可

Realtime の認可・RLS 連携の仕組み。

## 概要

Supabase Realtime は、既存の Row Level Security（RLS）とカスタム認可ポリシーを使用して、リアルタイムイベントへのアクセスを制御する。機能ごとに認可の仕組みが異なる。

### 機能別の認可方式

| 機能 | 認可方式 |
|------|----------|
| **Postgres Changes** | テーブルの RLS ポリシーに従う。SELECT 権限のある行の変更のみ配信される |
| **Broadcast** | `realtime.messages` テーブルの RLS ポリシーで制御する |
| **Presence** | `realtime.messages` テーブルの RLS ポリシーで制御する |

### Broadcast / Presence の認可

Broadcast と Presence の認可は `realtime.messages` テーブルに RLS ポリシーを設定することで実現する。このテーブルの `extension` カラム（`'broadcast'`・`'presence'`・`'persistence'`）と `topic` カラムでチャネルごとのアクセスを制御できる。

ポリシーの判定では `realtime.messages` へのクエリを実行し、その後ロールバックする。メッセージが保存されるのは、送信側が `persist` を指定してポリシーが許可した場合と、Database 経由の Broadcast の場合だけ。

### プライベートチャネルの設定

プライベートチャネルだけに限定するには以下の両方が必要（1 を行わないと、public チャネルには引き続き誰でも参加できる）:

1. ダッシュボードの Realtime 設定で「Allow public access」を無効化する
2. クライアントコードでチャネルを `private: true` で作成する

```typescript
const channel = supabase.channel('private-room', {
  config: { private: true },
})
```

アクセスキャッシュ: 認可ポリシーは接続時にキャッシュされ、再接続または新しい JWT 送信時のみ更新される。JWT の有効期限を短く保つことを推奨する。

### Postgres Changes の認可

Postgres Changes は対象テーブルの既存の RLS ポリシーを活用する。クライアントの JWT トークンに基づいて、SELECT 権限のある行の変更のみがそのクライアントに配信される。

## コード例

```typescript
import { createClient } from '@supabase/supabase-js'

const supabase = createClient(SUPABASE_URL, SUPABASE_ANON_KEY)

// --- 認証済みユーザーとして Realtime に接続 ---

// ログイン後、Supabase クライアントは自動的に JWT を Realtime 接続に使用する
const { data: { session } } = await supabase.auth.signInWithPassword({
  email: 'user@example.com',
  password: 'password',
})

// 認証済み状態で private チャネルに subscribe（private: true が無いと policy の対象外になる）
const channel = supabase
  .channel('private-room', { config: { private: true } })
  .on('broadcast', { event: 'message' }, (payload) => {
    console.log('Received:', payload)
  })
  .subscribe()

// --- トークンの更新 ---

// セッション更新時に Realtime のトークンも自動で更新される
// supabase.auth.onAuthStateChange で自動処理される

// 手動でトークンを更新する場合
supabase.realtime.setAuth('new-jwt-token')
```

次の 3 つは別々の方針の例で、必要なものだけを使う。permissive policy は OR で合成されるため、トピックを問わず許可する policy を一緒に作ると、トピックを絞る policy が効かなくなる。

```sql
-- === Broadcast / Presence の認可ポリシー ===

-- 例 1: トピックを問わず、認証済みユーザーのみ Broadcast を使用可能にする
CREATE POLICY "Authenticated users can use broadcast"
ON realtime.messages
FOR ALL
TO authenticated
USING (
  extension = 'broadcast'
)
WITH CHECK (
  extension = 'broadcast'
);

-- 例 2: 特定のトピック（チャネル）に対するアクセス制御
CREATE POLICY "Users can only access their own channels"
ON realtime.messages
FOR ALL
TO authenticated
USING (
  (
    extension IN ('broadcast', 'presence')
    AND topic = 'user:' || auth.uid()::text
  )
)
WITH CHECK (
  (
    extension IN ('broadcast', 'presence')
    AND topic = 'user:' || auth.uid()::text
  )
);

-- 例 3: app_metadata に保存したロールに基づくアクセス制御
-- （JWT の最上位の role claim は Postgres のロールで、通常は authenticated）
CREATE POLICY "Admins can access all channels"
ON realtime.messages
FOR ALL
TO authenticated
USING (
  auth.jwt() -> 'app_metadata' ->> 'role' = 'admin'
)
WITH CHECK (
  auth.jwt() -> 'app_metadata' ->> 'role' = 'admin'
);

-- === Broadcast の保存（Replay）の認可 ===
create policy "authenticated can send and store broadcast on topic"
on "realtime"."messages"
for insert
to authenticated
with check (
  (select realtime.topic()) = 'room:1'
  and realtime.messages.extension in ('broadcast', 'persistence')
);

-- === Postgres Changes の認可 ===
-- 既存の RLS ポリシーがそのまま適用される

-- 例: ユーザーは自分のメッセージのみ閲覧可能
CREATE POLICY "Users can view own messages"
ON public.messages
FOR SELECT
TO authenticated
USING (user_id = auth.uid());

-- この RLS ポリシーにより、Postgres Changes でも
-- user_id が自分の行の変更のみ配信される
```

## 注意点

- `realtime.messages` の RLS は有効化済み。migration に `ALTER TABLE realtime.messages ENABLE ROW LEVEL SECURITY` を書くと `42501 must be owner of table messages` で失敗し、後続の `create policy` も実行されない
- private チャネルは、`realtime.messages` に policy が無ければ参加も送信もできない（参加には `select` policy が要る）。public チャネルは policy の対象外で誰でも参加できる
- Source: https://supabase.com/docs/guides/realtime/authorization.md 、 https://supabase.com/docs/guides/realtime/broadcast.md （取得日 2026-12-24）
- `realtime.messages` はアクセス検証に使うほか、Database 経由の Broadcast と `persist` を指定した送信を保存する。保存には `persistence` extension を許可する policy が要り、`broadcast` だけを許可した場合は配信のみで保存されない。匿名サインインのユーザーも `authenticated` ロールを持つ
- Postgres Changes の認可は対象テーブルの RLS ポリシーに完全に依存する。RLS が無効なテーブルは全変更が全クライアントに配信される
- `setAuth()` は JWT トークンの更新に使用する。Supabase Auth を使用している場合、トークンの更新は `onAuthStateChange` で自動的に処理される
- 認可ポリシーのキャッシュは接続時に作成され、再接続または新しい JWT 送信時のみ更新される
- `realtime.messages` テーブルへの RLS ポリシー設定は Supabase Dashboard の SQL Editor か Migration で行う
- Postgres Changes でフィルタ（`filter` オプション）を使用しても、RLS ポリシーが最終的なアクセス制御を行う。フィルタはパフォーマンス最適化のための手段であり、セキュリティの代替にはならない

## 関連

- [Realtime 概要](./overview.md)
- [Postgres Changes](./postgres-changes.md)
- [Broadcast](./broadcast.md)
- [Presence](./presence.md)
