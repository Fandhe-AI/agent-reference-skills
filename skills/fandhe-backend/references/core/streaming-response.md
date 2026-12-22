# StreamingResponse / BodyWriter

レスポンス側 chunked ストリーミング送信の opt-in API。`Handler::handle_streaming` が返す `StreamingResponse` と、その producer 側ハンドル `BodyWriter` のペア。

## Signature / Usage

```rust
use fandhe_backend_core::streaming::StreamingResponse;

let (response, writer) = StreamingResponse::channel(200, Some("text/plain"), 4);

tokio::spawn(async move {
    writer.send(b"hello ".to_vec()).await.ok();
    writer.send(b"world".to_vec()).await.ok();
    writer.finish().await.ok();
});
```

`StreamingResponse::new(status)` は `Content-Type` なし・既定容量（8）版の薄いラッパー。

## Options / Props

`StreamingResponse`:

| Name | Type | Description |
|------|------|-------------|
| `status` | `u16`（public field） | 応答ステータスコード。200〜999 以外は空の 500 に変える。205 は本文なし（`Content-Length: 0`） |
| `new(status)` | `-> (Self, BodyWriter)` | `Content-Type` なし・既定容量で組み立て |
| `channel(status, content_type, capacity)` | `-> (Self, BodyWriter)` | `Content-Type` と明示的な bounded mpsc 容量を指定して組み立て。`capacity` が `0` の場合は `1` に切り上げ |
| `with_header(name, value)` | `-> Result<Self, HeaderError>`（v0.8.0 で追加） | chunked ヘッドへ任意ヘッダを追加。検査は `Response::with_header` と同じ。`Transfer-Encoding` / `Content-Length` / `Connection` は拒否 |

`BodyWriter`（`Clone` 可、複数タスクから送信可能）:

| Name | Type | Description |
|------|------|-------------|
| `send(data)` | `async fn(&self, Vec<u8>) -> Result<(), StreamClosed>` | 1 チャンク分のデータを送る。チャネル満杯時は空きができるまで待機（バックプレッシャ） |
| `finish(self)` | `async fn(self) -> Result<(), StreamClosed>` | ストリームを正常終端する。`self` を消費し `finish` 後の `send` を型レベルで防ぐ |

## Notes

- `send` の bounded mpsc チャネルにより、受信側（コアの書き出しループ）がソケットへ実際に書けた分だけ取り出すため、producer がメモリを無制限に積み上げることはない
- `finish` を呼ばずに `BodyWriter`（全クローン）を drop した場合は打ち切り扱いとなり、受信側は終端チャンクを送らず接続をクローズする（応答完全性、RFC 9112 の length 整合性維持）
- `data` が空の呼び出しは成功するがワイヤへ何も出さない。接続の維持にも相手の切断の検知にも使えない
- `with_header` は producer を `tokio::spawn` する前に呼ぶ。`Err` のときは `self` ごと drop され、`send` は `StreamClosed`
- 応答全体の期限は開始時に 1 つ決まり、接続の残り生存期間（`max_connection_lifetime`）で、チャンクを送っても延びない。期限を過ぎた後のチャンクと `finish` は送らず接続を閉じ、`on_response` は呼ばない
- 1 回の待ちの上限は「30 秒と期限までの残りの短い方」。書き込み 1 回・flush は開始から 30 秒（`streaming_write_resets_on_progress(true)` では 30 秒間 1 バイトも書けないとき）、次のチャンクの待ちは 30 秒。まばらな producer は 30 秒未満の間隔で実データを送る（SSE なら `: ping\n\n`）
- 次のチャンクを待つ間も相手の切断を見る（v0.8.0）。読み取りエラーはすぐ、EOF は 1 秒チャンクが来なければ打ち切り、次の `send` / `finish` が `StreamClosed`
- `HEAD` はヘッダだけを送って完了し、以後の `send` / `finish` は `StreamClosed`
- Migration (v0.6 → v0.7): 期限が接続の残り生存期間 1 本になった（v0.7.3）。`HEAD` にはチャンクを送らない（v0.7.0）
- Migration (v0.7 → v0.8): 空チャンクをハートビートに使う方式は使えない（v0.7.3 の案内は撤回された）。送信側だけを閉じる相手には、1 秒以上止まる応答が打ち切られる
- Source: https://docs.rs/crate/fandhe-backend-core/0.8.1/source/src/streaming.rs （0.8.1 / git `285983d2d`、2026-12-22 取得）

## Related

- [Handler](./handler.md)
- [RouterStreamingExt](./router-streaming.md)
