# overview（crate ルート）

`fandhe-backend-http`: fandhe-backend の最小 HTTP コア。sans-IO な HTTP/1.1 パーサー実装であり、workspace 依存グラフ（`server → routes → http`）の末端に位置する。必須の実行時依存は tokio（`io-util` のみ。`AsyncRead`/`AsyncReadExt`）と `memchr`（`default-features = false`、ヘッド終端・ヘッダ行区切りの `memmem` 探索用、推移的依存ゼロ、イシュー #586）の 2 件。feature `net` を有効化すると tokio `net` のみが追加され、`socket` モジュールが公開される。

## Usage

```rust
use fandhe_backend_http::request::parse_request_head;
```

## Options / Props

| モジュール | 責務 |
| --- | --- |
| `request` | sans-IO なリクエストヘッドパーサー |
| `body` | body フレーミング解釈（`Content-Length` / `Transfer-Encoding` の意味決定） |
| `connection` | keep-alive 判定・ソケット読み取りループ |
| `buffer` | 読み取りバッファの接続単位再利用 |
| `socket` | `TCP_NODELAY` 最適化（feature `net` 前提） |
| `response` | HTTP/1.1 レスポンス直列化 |
| `date` | `Date` ヘッダ値（IMF-fixdate）の整形（`HttpDate`、v0.7.0 で追加）。[`date`](./date.md) 参照 |
| `preflight` | CORS プリフライト判定（`is_preflight` / `CorsPreflight`、v0.7.0 で追加）。[`preflight`](./preflight.md) 参照 |
| `chunked` | chunked transfer-coding のデコード・エンコード |
| `query` | クエリ文字列 key-value パーサー |
| `cookie` | `Cookie` / `Set-Cookie` ヘッダの読み取り・構築時検証済み書き込み型 |
| `percent` | percent-decode ヘルパー（opt-in） |
| `form` | `application/x-www-form-urlencoded` ボディパーサー |
| `error` | エラーレスポンス共通化ヘルパー（`IntoResponse`） |
| `location` | 同一オリジンに限るリダイレクト先の検証済み型（`SameOriginLocation`、#828）。`Response::see_other` が受け取る |
| `extensions` | リクエスト単位の型付き拡張領域（`RequestExtensions`、#924、v0.6.0 で追加）。[`extensions`](./extensions.md) 参照 |

## Notes

- crate ルート doc は実行時依存を tokio `io-util` のみと書いているが、`Cargo.toml` は `memchr` も宣言しており、`Cargo.toml` の方を正とした
- `#![forbid(unsafe_code)]`。`Host` 値の検証モジュール `host` は非公開
- 全パーサー・エンコーダーは sans-IO（ソケット I/O を持たない純関数・状態機械）として実装される。入力不足は `Incomplete` を返し、呼び出し元が追い読みして再入力する契約
- エラー型に `thiserror` 等を使わず手実装している（依存最小化のため）
- 各モジュールの DoS 対策上限値は [`body`](./body.md)・[`chunked`](./chunked.md)・[`query`](./query.md)・[`form`](./form.md)・[`cookie`](./cookie.md)・[`request`](./request.md) の各ページを参照
- 出典: https://docs.rs/crate/fandhe-backend-http/0.8.1/source/src/lib.rs（2026-12-22、git 285983d2d）

## Related

- [request](./request.md)
- [body](./body.md)
- [connection](./connection.md)
- [response](./response.md)
