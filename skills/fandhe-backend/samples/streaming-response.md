# streaming response

`Handler::handle_streaming` + `StreamingResponse` / `BodyWriter` で chunked ストリーミング応答を返す最小例。

```toml
[dependencies]
fandhe-backend-core = "0.8.1"
fandhe-backend-http = "0.8.1"
fandhe-backend-routes = "0.8.1"
tokio = { version = "1", features = ["rt-multi-thread", "macros"] }
```

```rust
use fandhe_backend_core::server::Handler;
use fandhe_backend_core::streaming::StreamingResponse;
use fandhe_backend_http::request::RequestHead;
use fandhe_backend_http::response::Response;

struct StreamingHandler;

impl Handler for StreamingHandler {
    fn handle(&self, _head: &RequestHead, _body: &[u8]) -> fandhe_backend_routes::HandlerFuture {
        Box::pin(async { Response::empty(404) })
    }

    fn handle_streaming(&self, _head: &RequestHead, _body: &[u8]) -> Option<StreamingResponse> {
        // status / Content-Type / チャネル容量（bounded mpsc）を指定して構築する
        let (response, writer) = StreamingResponse::channel(200, Some("text/plain"), 4);
        tokio::spawn(async move {
            writer.send(b"hello ".to_vec()).await.ok();
            writer.send(b"world".to_vec()).await.ok();
            writer.finish().await.ok();
        });
        Some(response)
    }
}
```

## Notes

- `handle_streaming` が `Some(StreamingResponse)` を返すとコアは chunked framing で逐次送信する。既存の `handle` のみ実装した型は本機能を意識せず従来どおり `Content-Length` 一括応答になる（後方互換）
- `send` は 1 チャンク分を送る。`finish()` は正常終端（`self` を消費するため「`finish` 後の `send`」は型レベルで書けない）。`finish` を呼ばずに drop すると打ち切りとなり終端チャンクを送らない（fail-closed）
- `StreamingResponse::channel` の `capacity` は bounded mpsc の容量。満杯時は `send` がバックプレッシャで待機し、サーバ側バッファは「`capacity` × 1 チャンク分」に有界（DoS 対策）
- ヘッドの送信・次チャンクの待ち・各チャンクの送信・終端は、接続の残り生存期間を長さとする 1 つの期限を共有する（v0.7.3）。加えて 1 回の待ちは「30 秒と期限までの残りの短い方」で打ち切る。SSE などでイベントがまばらな場合は 30 秒未満の間隔で実データ（SSE ならコメント行 `: ping\n\n`）を送る。空のチャンク（`send(Vec::new())`）はワイヤへ何も出ないため、接続の維持にも切断の検知にも使えない（v0.8.0 で案内を訂正）
- CORS はストリーミング応答のヘッドにも付き、gzip 圧縮は HTTP/1.1 かつ `CompressionConfig` の `compress_streaming`（既定無効）を有効にした場合だけチャンク単位で行う
- Migration (v0.7 → v0.8): 次チャンク待ちの間も相手の切断を監視する。EOF の後 1 秒チャンクが来なければ応答を打ち切り、次の `send` / `finish` は `StreamClosed` になる。`Router` でストリーミングを返すには `RouterStreamingExt::route_streaming` も使える。`Router` を包む自作 `Handler` は `handle_streaming` も内側へ委譲する
