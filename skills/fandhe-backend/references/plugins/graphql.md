# graphql

GraphQL プラグイン実装（TASK-5.1）。パスインターセプト型のプラグイン境界パターンを維持したまま、`async-graphql` による実クエリ実行を提供する。

- feature 名: `graphql`
- crate 名: `fandhe-backend-plugin-graphql`（crates/plugin-graphql）
- 配線パターン: パスインターセプト型（`try_intercept`）。設定登録型（`GraphQlConfig` 未登録時はフォールスルー）

## Signature / Usage

`fandhe_backend_core::Server::graphql` へ `GraphQlConfig` を登録する。未登録の場合 `graphql` feature が有効でも `POST /graphql` はフォールスルー（404）する。

```rust,ignore
let config = GraphQlConfig::new(schema); // schema: async_graphql::Executor 実装
```

```rust,ignore
pub const GRAPHQL_PATH: &str = "/graphql";

pub async fn try_handle_graphql(
    head: &RequestHead,
    body: &[u8],
    config: &GraphQlConfig,
) -> Option<self::Response>;

impl GraphQlConfig {
    pub fn new<E>(executor: E) -> Self
    where
        E: Executor + Clone + Send + Sync + 'static;

    // v0.7.0 で追加
    pub fn with_request_data<E, F>(executor: E, attach: F) -> Self
    where
        E: Executor + Clone + Send + Sync + 'static,
        F: Fn(&RequestExtensions, async_graphql::Request) -> async_graphql::Request
            + Send
            + Sync
            + 'static;
}
```

ゲート（`JwtGate` / `TenantGate` 等）が `RequestExtensions` に入れた検証結果を resolver へ渡す（`src/lib.rs` の doc test より）。resolver では `ctx.data_opt::<Arc<Principal>>()` で読む。

```rust,ignore
let config = GraphQlConfig::with_request_data(schema, |extensions, request| {
    match extensions.get_shared::<Principal>() {
        Some(principal) => request.data(principal),
        None => request,
    }
});
```

## Options / Props

`GraphQlConfig`（`GraphQlConfig::new(executor)` または `with_request_data(executor, attach)` で構築、既定値なし）。

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `executor`（コンストラクタ引数） | `impl Executor + Clone + Send + Sync + 'static` | —（必須） | 実行対象のスキーマ（`async_graphql::Schema<Q, M, S>` 等） |

クエリ深さ・複雑度制限（`Schema::limit_depth` / `Schema::limit_complexity`）・introspection 無効化（`Schema::disable_introspection`）はスキーマ登録者（呼び出し元）の責務。本クレートは既定値を提供しない。

## Notes

- これは Rust 製 fandhe-backend の API であり、JS/TS の `hono` や Go の `go-echo` の同名機能（GraphQL ハンドラ）とは別物
- `POST /graphql` のみ対象（`GET /graphql` の GraphQL over HTTP GET クエリ形式はスコープ外）
- body は `{"query": String, "variables"?: Value, "operationName"?: String}` としてパースする。JSON 不正・`query` 欠落・`variables` がオブジェクトでも `null` でもない（v0.8.0）は `400` + 固定 body（リクエスト由来の値を一切エコーしない）
- 実行時エラー（バリデーション・resolver エラー）は GraphQL over HTTP の慣行どおり `200` + 応答 body の `"errors"` フィールドで表現する
- `async-graphql` の推移的依存は大きく、`graphql` feature 経由でのみ依存グラフへ載る
- `executor` は `GraphQlConfig::new` の必須引数であり既定値を持たない（`GraphQlConfig` は空の状態を構築できない設計）
- `Content-Type` が `application/json`（`; charset=...` 等のパラメータ可・大文字小文字不問）のちょうど 1 件でない要求は `415` + 固定 body（欠落・重複を含む。v0.8.0）
- プラグインが返す応答の `Content-Type` は常に `application/json`。resolver が `Context::insert_http_header` / `append_http_header` で付けたヘッダは応答に反映されない
- フックに渡るのは `RequestExtensions` だけで、`Authorization` などのヘッダは渡らない
- CORS のプリフライトには `Router` への `POST /graphql` の登録が要る。Cookie で認証する構成では `CsrfGate`（[csrf](./csrf.md)）を登録する
- Migration (v0.7 → v0.8): BREAKING。クライアントに `Content-Type: application/json` を付け（curl は `-H 'Content-Type: application/json'`）、`variables` はオブジェクトで送る。別オリジンのブラウザから呼ぶ場合は CORS のプリフライトの配線が要る
- 出典: https://docs.rs/crate/fandhe-backend-plugin-graphql/0.8.1/source/src/lib.rs（0.8.1、git 285983d2d、取得 2026-12-22）

## Related

- [openapi](./openapi.md)
- [webrtc](./webrtc.md)
- [webrtc-proxy](./webrtc-proxy.md)
