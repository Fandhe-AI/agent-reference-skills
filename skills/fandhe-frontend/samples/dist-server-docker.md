# Single-binary distribution server with route_request

`fandhe-frontend-dist-server` を通常の外部依存として使い、`route_request` を薄い hyper トランスポート層でラップして単一バイナリ配布する。

```rust
use fandhe_frontend_dist_server::assets::{active_mode, AssetMode};
use fandhe_frontend_dist_server::encoding::AcceptEncoding;
use fandhe_frontend_dist_server::routes::route_request;
use fandhe_frontend_dist_server::speculation::SpeculationMode;
use http_body_util::Full;
use hyper::body::Bytes;
use hyper::{Method, Response};

const DEFAULT_BIND_ADDR: &str = "127.0.0.1:3100";

fn response_for(method: &Method, path: &str) -> Response<Full<Bytes>> {
    if method != Method::GET && method != Method::HEAD {
        return Response::builder()
            .status(405)
            .header(hyper::header::ALLOW, "GET, HEAD")
            .body(Full::new(Bytes::from_static(b"405 Method Not Allowed")))
            .unwrap();
    }

    let route_response = route_request(path, AcceptEncoding::IDENTITY, SpeculationMode::Off);
    let mut builder = Response::builder().status(route_response.status);
    if let Some(headers) = builder.headers_mut() {
        headers.insert(
            hyper::header::CONTENT_TYPE,
            hyper::header::HeaderValue::from_static(route_response.content_type),
        );
    }
    builder.body(Full::new(Bytes::from(route_response.body))).unwrap()
}

fn bind_addr() -> String {
    std::env::var("FANDHE_FRONTEND_BIND_ADDR").unwrap_or_else(|_| DEFAULT_BIND_ADDR.to_string())
}

fn log_asset_mode() {
    eprintln!(
        "assets={}",
        match active_mode() {
            AssetMode::Embedded => "embedded",
            AssetMode::DevFilesystem => "dev-filesystem",
        }
    );
}
```

## Notes

- `route_request(path, accept, speculation)` は HTTP に依存しない純粋関数（`fandhe-frontend-dist-server::routes`）。`AcceptEncoding::IDENTITY` は常に無圧縮、`SpeculationMode::Off` は Speculation Rules なし。
- 圧縮表現・ETag・`Link` を配信するには `RouteResponse` の `content_encoding` / `vary` / `etag` / `link` / `speculation_rules` もヘッダへ写す（本サンプルは省略。方針は `references/guides/dist-server-asset-caching.md`）。
- Migration (dist-server v0.3 → v0.10): `route_request(path)` は 3 引数へ変更。出典の公式 example（依存版 `0.10.11`）に合わせ、`0.10.12` で `cargo check` 済み（取得 2026-12-22）。
- トランスポート層（hyper 等）はこの関数の戻り値（`status` / `content_type` / `body` / `cache_control`）から `Response` を組み立てる。
- crates.io からの外部依存として利用する場合、`assets::lookup`（開発モード）・`assets::embedded_lookup`（本番モード）は自プロジェクト直下の `static/` を解決しない（debug/release 両方で実測確認済み）。プロジェクト固有の静的アセットは `include_bytes!` で自前配信する必要がある。
- 既定 bind アドレスはループバック（`127.0.0.1`）。外部公開するには `FANDHE_FRONTEND_BIND_ADDR` 環境変数の明示的なオプトインが必要。
