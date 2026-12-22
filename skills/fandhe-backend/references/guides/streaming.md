# レスポンスストリーミング

fandhe-backend は、レスポンス body を一括ではなく逐次送信する chunked ストリーミング送信を opt-in で提供する。SSE（`text/event-stream`）・大きなファイルの逐次生成・進捗つき長時間処理の応答などに使う。

## Signature / Usage

`Router` には自作の `Handler` で包まずにストリーミングのルートを登録できる（v0.8.0、[RouterStreamingExt](../core/router-streaming.md)）:

```rust
use fandhe_backend_core::{RouterStreamingExt, StreamingResponse};
use fandhe_backend_routes::Router;

let router = Router::new().route_streaming("GET", "/events", |_head, _body| {
    let (response, writer) = StreamingResponse::channel(200, Some("text/event-stream"), 4);
    tokio::spawn(async move {
        writer.send(b"data: hello\n\n".to_vec()).await.ok();
        writer.finish().await.ok();
    });
    response
});
```

独自の `Handler` で `handle_streaming` を実装してもよい:

```rust,ignore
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

`Content-Type` が不要なら既定容量（8）の `StreamingResponse::new(status)` も使える。

## Options / Props

| API / 操作 | 説明 |
|------|-------------|
| `Handler::handle_streaming` | opt-in 既定メソッド。`Some(StreamingResponse)` を返すとコアの書き出しループが chunked framing で逐次送信する。既定実装は常に `None`（従来どおり一括応答、後方互換） |
| `StreamingResponse::channel(status, content_type, capacity)` | bounded mpsc チャネル容量 `capacity` を指定して構築する。満杯時の `send` は受信側が書き出して空きができるまで `.await` で待機（バックプレッシャ）。`capacity = 0` は `1` に切り上げ |
| `StreamingResponse::new(status)` | 既定容量（8）で構築する |
| `StreamingResponse::with_header(name, value)` | 任意ヘッダを付ける（v0.8.0）。`Transfer-Encoding` / `Content-Length` / `Connection` は不可。producer の `spawn` 前に呼ぶ。`Content-Encoding` を付けるとストリーミング圧縮は自動で止まる |
| `BodyWriter::send(data)` | 1 チャンク分を送る。空 `Vec` も成功するがワイヤへは無出力で、接続の維持にも切断の検知にも使えない |
| `BodyWriter::finish()` | 正常終端。終端チャンク（`0\r\n\r\n`）を送出し `self` を消費する（「`finish` 後の `send`」は型レベルで書けない） |

## Notes

- サーバ側バッファ上限は高々「`capacity` × 1 チャンク分」に有界。producer がソケットの処理速度を追い越して無制限にメモリを積み上げることはない（DoS 対策）
- `finish` を呼ばずに drop すると打ち切りとなり、受信側は終端チャンクを送出せず接続をクローズする（fail-closed の応答完全性維持。RFC 9112 の length 整合性）
- 戻り値 `Err(StreamClosed)` は受信側が既に終了（クライアント切断等）した後の送信を示し、producer は以降の送信を止めてタスクを終了してよい
- 期限は応答の開始時に 1 つ決まり、接続の残り生存期間（`max_connection_lifetime`、既定 300 秒）そのもので、チャンクを送っても延びない。過ぎてから始まった応答はヘッドも送らず閉じ、期限後のチャンク・`finish` は送らない
- 1 回の待ちの上限は「30 秒と期限までの残りの短い方」。書き込み 1 回・flush は開始から 30 秒（`Server::streaming_write_resets_on_progress(true)` では 30 秒間 1 バイトも書けないとき）、次のチャンクは 30 秒 `send` / `finish` が無いとき
- まばらな producer（SSE・long-poll）は 30 秒未満の間隔で実データを送る。SSE はコメント行 `: ping\n\n`。空チャンクは使えない
- 次のチャンクを待つ間も相手の切断を見る。読み取りエラーはすぐ、EOF は 1 秒チャンクが来なければ打ち切り、次の `send` が `StreamClosed`。次の要求のバイトが先に届いた後（パイプライン）はその応答の間は見ない
- `HEAD` は `GET` と同じヘッダだけを送って完了し、`send` / `finish` は `StreamClosed`。200〜999 以外のステータスは空の 500、205 は `Content-Length: 0`
- HTTP/1.1 は `Transfer-Encoding: chunked` framing、HTTP/1.0 はふだん framing なしの生データを EOF（接続クローズ）で終端し `Connection: close`（205 と置き換えた 500 は `Content-Length: 0` で接続を保てる）（コアが自動フォールバック、ハンドラ側の実装分けは不要）
- RFC 9112 §6.3 に従い、204・304 を `handle_streaming` から返した場合は body 送出ループへ入らずヘッド送出のみで完了する
- パスインターセプト型プラグイン（graphql / openapi / static 等）が処理を完結させなかった場合にのみ `handle_streaming` が確認され、コアは `Handler::respond` 経由で応答を決め、ストリーミングならそのリクエストに対して `handle` は呼ばれない
- CORS はストリーミング応答のヘッドにも付く。gzip 圧縮は HTTP/1.1 かつ `compress_streaming`（既定無効）を有効にした場合だけチャンク単位で行う
- `Interceptor::map_response`（v0.2.0 で追加）はストリーミング応答にも適用されるが、status / ヘッダの変更のみが反映され、body（chunk 列）は書き換え対象外
- タイムアウト・書き込みエラー・producer 打ち切りの場合、`Middleware::on_response` は呼ばれない（「完走した応答のみ観測する」契約）
- ヘッドと各チャンクは書いた直後に flush する（v0.7.3）
- Migration (v0.6 → v0.7): 期限は応答全体で 1 つになった。`HEAD` にはチャンクを送らない
- Migration (v0.7 → v0.8): 空チャンクのハートビートは使えない。`Router` を包むハンドラは `handle_streaming` も委譲する。送信側だけを閉じる相手には、1 秒以上止まる応答が打ち切られる
- Source: https://github.com/Fandhe-AI/fandhe-backend/blob/285983d2d/docs/guide/streaming.md （v0.8.1、2026-12-22 取得）

## Related

- [RouterStreamingExt](../core/router-streaming.md)
- [extension-points](./extension-points.md)
- [graceful-shutdown](./graceful-shutdown.md)
