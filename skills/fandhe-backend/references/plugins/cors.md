# cors

CORS（Cross-Origin Resource Sharing）プラグイン。プリフライト応答の組み立てと実リクエストへのヘッダ付与を提供する（イシュー #305）。

- feature 名: `cors`
- crate 名: `fandhe-backend-plugin-cors`（crates/plugin-cors）
- 配線パターン: レスポンス後処理型（`crate::plugin::finalize_response`、`docs/design/plugin-boundary.md` 5.9 節）。3 拡張点 trait（Middleware/UpgradeHandler/RequestGate）には非該当

## Signature / Usage

プリフライトと実リクエストへのヘッダ付与を 2 層に分けて配線する。

- プリフライト（`OPTIONS` + `Origin` + `Access-Control-Request-Method`）: `fandhe_backend_routes::Router::options_fallback` へ利用者が `fandhe_backend_plugin_cors::preflight_response` を直接配線する
- 実リクエスト: コア側が `cors` feature 有効時のみ `apply_cors_headers` を適用する。一括で送る応答は `finalize_response`、ストリーミング応答のヘッドは `finalize_streaming_head` を通る。`RequestGate` の拒否応答・パースエラーの応答・Upgrade の 501 / 503 には適用しない（`Server` への `CorsConfig` の登録方法はコア側 API を参照）

```rust,ignore
router.options_fallback(|head, allow, _body| {
    fandhe_backend_plugin_cors::preflight_response(head, allow, &config)
});
```

```rust,ignore
// v0.7.0 から fandhe_backend_http::preflight::is_preflight の再公開
pub use fandhe_backend_http::preflight::is_preflight; // fn(head: &RequestHead) -> bool

pub fn preflight_response(
    head: &RequestHead,
    allow: &AllowedMethods,
    config: &CorsConfig,
) -> Response;

pub fn apply_cors_headers(head: &RequestHead, config: &CorsConfig, response: Response) -> Response;
```

## Options / Props

`CorsConfig`（`CorsConfig::builder()` 経由でのみ構築、`CorsConfigBuilder` のフィールド型に対応）。

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `allow_origin(origin)` | `Vec<String>` | 空（未登録、何も許可しない） | 許可オリジンを 1 件追加（完全一致・バイト一致、複数回呼び出し可） |
| `allow_any_origin()` | `bool` | `false` | `Access-Control-Allow-Origin: *` を有効化する明示 opt-in |
| `allow_methods(methods)` | `Option<Vec<String>>` | `None` | `Access-Control-Allow-Methods` を明示指定（未指定時は呼び出し元の `AllowedMethods` を反映） |
| `allow_headers(headers)` | `Vec<String>` | 空（出力しない） | `Access-Control-Allow-Headers` に列挙するヘッダ名 |
| `allow_credentials(bool)` | `bool` | `false` | `Access-Control-Allow-Credentials: true` を付与するか |
| `max_age(secs)` | `Option<u64>` | `None`（出力しない） | `Access-Control-Max-Age`（秒） |
| `expose_headers(headers)` | `Vec<String>` | 空（出力しない） | `Access-Control-Expose-Headers` に列挙するヘッダ名 |

`build()` は `allow_any_origin()` と `allow_credentials(true)` の併用のみを構築時に拒否する（`CorsConfigError::AnyOriginWithCredentials`）。

## Notes

- これは Rust 製 fandhe-backend の API であり、JS/TS の `hono` や Go の `go-echo` の同名機能（CORS ミドルウェア）とは別物
- フェイルクローズ設計: 許可オリジンは完全一致のみ、不許可 Origin には `Access-Control-*` ヘッダを付与しない（実リクエスト）か `Access-Control-*` なしの `403`（プリフライト）で拒否理由を返さない
- v0.5.0（#830）: `Vary: Origin` は `fandhe-backend-http` の `Response::with_vary` 経由で付く。重複せず、`Vary: *` の応答には足さない。公開 API は変わらず、破壊的変更ではない
- `crates/plugin-cors` 自体は `fandhe-backend-core` に依存しない非循環パターン。コア側が `optional = true` + `dep:` 構文で依存する
- v0.7.3: 許可リスト方式（`allow_origin`）では、`Origin` の有無や可否によらず応答に `Vary: Origin` を付ける（`preflight_response` の `403` / `405` を含む。既存の `Vary` とは重複しない）。`allow_any_origin` では付けない。ゲートの拒否応答と、`options_fallback` を配線していないときのプリフライトの `405` には付かない
- v0.7.3: ハンドラや `Interceptor` が `Access-Control-Allow-Origin` を付けていれば、同じヘッダの行を足さない。許可リスト方式でリストにあるオリジンへの応答は、既存の値が `*` かそのオリジンならそのオリジンの 1 行にまとめ、ほかの値ならこのヘッダを出さない。`Origin` なし・リスト外のオリジン・`allow_any_origin` では既存の値を残す。設定が許可したオリジンへの応答で既存の値を使うとき、`Access-Control-Allow-Credentials` は `allow_credentials` の設定に従う
- `is_preflight` は `OPTIONS` + `Origin` + `Access-Control-Request-Method` の判定。認証ゲート（`JwtGate` / `TenantGate`）はプリフライトも既定で `401` にするため、併用時は [jwt](./jwt.md) / [hub-wiring](./hub-wiring.md) の `exempt_cors_preflight`（v0.7.0 で追加）を参照
- Migration (v0.6 → v0.7): `is_preflight` はメソッドの大文字小文字を区別する（`options` / `Options` はプリフライトと判定しない）。`GET` のあるパスの `Allow`（`allow_methods` 未指定時の `Access-Control-Allow-Methods` を含む）に `HEAD` が加わる。`Vary: Origin` の付与範囲と `Access-Control-Allow-Origin` の重複排除（0.7.3）で、応答ヘッダを完全一致で比べる試験は期待値の更新が必要
- 出典: https://docs.rs/crate/fandhe-backend-plugin-cors/0.8.1/source/src/lib.rs（0.8.1、git 285983d2d、取得 2026-12-22）
- 出典: https://docs.rs/crate/fandhe-backend-http/0.8.1/source/src/preflight.rs（0.8.1、git 285983d2d、取得 2026-12-22）

## Related

- [compression](./compression.md)
- [static](./static.md)
