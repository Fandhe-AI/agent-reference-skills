# preflight

CORS プリフライトの判定（Fetch 仕様）の単一の定義（v0.7.0 で追加）。CORS 側と認証側の双方が依存できる末端として `fandhe-backend-http` に置かれる。

## Signature / Usage

```rust
pub fn is_preflight(head: &RequestHead) -> bool;

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct CorsPreflight(/* 非公開 */);

impl CorsPreflight {
    pub fn detect(head: &RequestHead) -> Option<Self>;
}
```

```rust
use fandhe_backend_http::preflight::CorsPreflight;
use fandhe_backend_http::request::{ParseOutcome, parse_request_head};

let raw = b"OPTIONS /todos HTTP/1.1\r\nHost: h\r\nOrigin: https://app.example.com\r\nAccess-Control-Request-Method: POST\r\n\r\n";
let ParseOutcome::Complete { head, .. } = parse_request_head(raw).unwrap() else { unreachable!() };
assert!(CorsPreflight::detect(&head).is_some());

// 資格情報を伴う要求はプリフライトではない（ブラウザは付けない）。
let raw = b"OPTIONS /todos HTTP/1.1\r\nHost: h\r\nOrigin: https://app.example.com\r\nAccess-Control-Request-Method: POST\r\nAuthorization: Bearer x\r\n\r\n";
let ParseOutcome::Complete { head, .. } = parse_request_head(raw).unwrap() else { unreachable!() };
assert!(CorsPreflight::detect(&head).is_none());
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `is_preflight` | `fn(&RequestHead) -> bool` | `OPTIONS`（大文字小文字を区別）・`Origin`・`Access-Control-Request-Method` が揃えば `true`。応答側（CORS ヘッダ付与）用 |
| `CorsPreflight::detect` | `fn(&RequestHead) -> Option<CorsPreflight>` | 認証を免除してよい厳密なプリフライトだけ `Some`。判断できないものは `None` |

`detect` が `Some` を返す条件（すべて満たすもの）:

| 条件 | 内容 |
| --- | --- |
| 基本 | `is_preflight` が真で、対象が `/` で始まる（`OPTIONS *` は除く） |
| `Origin` | ちょうど 1 つ、非空、空白と `,` を含まない（`null` は可） |
| `Access-Control-Request-Method` | ちょうど 1 つで RFC 9110 の token |
| 資格情報・本文 | `Upgrade`・`Authorization`・`DPoP`・`Cookie`・`Transfer-Encoding` がなく、`Content-Length` はないか `0` |

## Notes

- `is_preflight` はヘッダの重複や空値を見ないため、認証の免除には使わず `CorsPreflight::detect` を使う
- `CorsPreflight` は `detect` でしか作れない。認証ゲートがこれを `RequestExtensions` に入れた要求は**認証されていない**。`Router` は `options_fallback` へだけ渡す。印のある要求にプリフライト応答以外の処理をしない
- 認証ゲート側の有効化は `JwtGate::exempt_cors_preflight` / `TenantGate::exempt_cors_preflight`（[jwt](../plugins/jwt.md) / [hub-wiring](../plugins/hub-wiring.md)）。既定は無効
- 出典: https://docs.rs/crate/fandhe-backend-http/0.8.1/source/src/preflight.rs（2026-12-22、git 285983d2d）

## Related

- [extensions](./extensions.md)
- [request](./request.md)
- [cors](../plugins/cors.md)
