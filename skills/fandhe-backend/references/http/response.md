# response

HTTP/1.1 レスポンス直列化。コアの接続ループ（`crates/core/src/server.rs`）が `RequestGate::Reject`・ハンドラ結果・エラー応答を HTTP/1.1 ワイヤフォーマットへ直列化する際に使う唯一の経路。`Response` は任意のヘッダ名・値を外部から受け取る API を意図的に持たず、CRLF を含む文字列がヘッダとして書き出される経路を型レベルで排除する（レスポンス分割対策）。

## Signature / Usage

```rust
pub struct Response {
    pub status: u16,
    pub body: Vec<u8>,
    // content_type, allow, extra_headers（非公開）
}

impl Response {
    pub fn new(status: u16, body: Vec<u8>) -> Self;
    pub fn empty(status: u16) -> Self;
    pub fn with_content_type(self, content_type: &'static str) -> Self;
    pub fn with_allow(self, allow: AllowedMethods) -> Self;
    pub fn with_header(self, name: impl Into<String>, value: impl Into<String>) -> Result<Self, HeaderError>;
    pub fn with_vary(self, field_name: &str) -> Result<Self, HeaderError>;
    pub fn with_no_store(self) -> Self;
    pub fn header(&self, name: &str) -> Option<&str>;
    pub fn take_headers(&mut self, name: &str) -> Vec<String>;
    pub fn with_set_cookie(self, cookie: crate::cookie::SetCookie) -> Self;
    pub fn see_other(location: crate::location::SameOriginLocation) -> Self;
    pub fn redirect(status: u16, location: impl Into<String>) -> Result<Self, RedirectError>;
    pub fn serialize(&self, keep_alive: bool) -> Vec<u8>;
    pub fn serialize_into(&self, keep_alive: bool, out: &mut Vec<u8>);
    pub fn serialize_into_with_date(&self, keep_alive: bool, date: Option<&HttpDate>, out: &mut Vec<u8>);
    pub fn serialize_into_for_version(&self, version: HttpVersion, keep_alive: bool, date: Option<&HttpDate>, out: &mut Vec<u8>);
    pub fn is_bodyless_status(status: u16) -> bool;
    pub fn omits_content(status: u16) -> bool;
    pub fn replace_non_final(&mut self) -> Option<u16>;
    pub fn serialize_chunked_head(&self, keep_alive: bool) -> Vec<u8>;
    pub fn serialize_chunked_head_with_date(&self, keep_alive: bool, date: Option<&HttpDate>) -> Vec<u8>;
    pub fn serialize_streaming_head_http10(&self) -> Vec<u8>;
    pub fn serialize_streaming_head_http10_with_date(&self, date: Option<&HttpDate>) -> Vec<u8>;
}

pub struct AllowedMethods { /* 非公開 */ }
impl AllowedMethods {
    pub fn from_methods(methods: impl IntoIterator<Item = String>) -> Option<Self>;
    pub fn to_header_value(&self) -> String;
}

pub enum HeaderError { InvalidName, InvalidValue, ReservedName }
pub enum RedirectError { UnsupportedStatus, EmptyLocation, InvalidLocation(HeaderError) }
```

```rust
use fandhe_backend_http::response::Response;

let res = Response::new(200, b"hi".to_vec());
let bytes = res.serialize(true);
```

```rust
use fandhe_backend_http::location::SameOriginLocation;
use fandhe_backend_http::response::Response;

let res = Response::see_other(SameOriginLocation::new("/todos").unwrap());
let text = String::from_utf8(res.serialize(true)).unwrap();
assert!(text.starts_with("HTTP/1.1 303 See Other\r\n"));
assert!(text.contains("Location: /todos\r\n"));
assert!(text.contains("Content-Length: 0\r\n"));
assert!(SameOriginLocation::new("//evil.com").is_err());
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `Response::status` | `u16` | HTTP ステータスコード |
| `Response::body` | `Vec<u8>` | レスポンスボディの生バイト列 |
| `with_content_type` 引数 | `&'static str` | 呼び出し元がソースコード上に静的に書いた文字列のみ渡せる（型レベル制約） |
| `with_allow` 引数 | `AllowedMethods` | 構築時検証済み専用型のみ受理 |
| `with_header` 引数 | `impl Into<String>` × 2 | 検証付き（tchar 名前・CR/LF/NUL 拒否値）。`Content-Length` / `Connection` / `Transfer-Encoding` は上書き不可（`ReservedName`） |
| `with_set_cookie` 引数 | `crate::cookie::SetCookie` | 構築時検証済みのため infallible |
| `with_vary` 引数 | `&str` | `*` 単体、または非空で tchar のみ。カンマ・空白・制御文字は `HeaderError::InvalidValue` |
| `see_other` 引数 | `SameOriginLocation` | 構築時検証済みのため infallible。303・body なしで `Location` を設定 |
| `redirect` の `status` | `u16` | 301 / 302 / 303 / 307 / 308 のみ許容 |
| `serialize*_with_date` の `date` | `Option<&HttpDate>` | `Some` なら `Date` を 1 つ出力。`with_header` で `Date` を設定済みならその値を優先。`None` は `Date` なし（[`date`](./date.md)） |
| `serialize_into_for_version` の `version` | `HttpVersion` | 要求の版。HTTP/1.0 で接続を維持するときは `Connection: keep-alive` を付ける。ステータス行は常に `HTTP/1.1` |
| `take_headers` の `name` | `&str` | `with_header` で追加した同名ヘッダ（大小無視）をすべて取り除き、値を追加順に返す。`with_content_type` / `with_allow` の値は対象外 |
| `omits_content` | `fn(u16) -> bool` | 本文を送らない応答（1xx・204・205・304） |
| `replace_non_final` | `-> Option<u16>` | ステータスが 200〜999 の外なら空の 500 に置き換え、元の値を返す |

## Notes

- ヘッダ送出経路は 4 つのみ: `with_content_type`（`&'static str` 限定）・`with_allow` / `with_set_cookie`（構築時検証済み専用型）・`with_header`（構築時検証 + `Result`）。`see_other`（v0.5.0、#828）も `with_set_cookie` と同分類で、構築時検証済みの `SameOriginLocation` のみを受け取り、検証なしの動的値を送出する経路は増やさない。`with_vary`（v0.5.0）は tchar 検証のあと `with_header` を呼ぶラッパー、`with_no_store`（v0.5.0）は固定リテラルを積むだけ（`with_set_cookie` と同じ根拠）で、いずれも新しい送出経路ではない
- `with_vary`（v0.5.0、#829）は同名のすべての `Vary` 行を走査し、`*` がある、または `field_name` が（大文字小文字を区別せず）既にあれば何もしない。それ以外は既存行へマージせず新しい `Vary` 行を足す。`header` は先頭の 1 行しか返さないため、自前判定では 2 行目以降や `Vary: *` を見落とす
- `with_no_store`（v0.5.0、#829）は `Cache-Control: no-store` を何度呼んでも 1 つだけ付ける。既存の `max-age` 等は消さない。フレームワークは自動では付けないため、`Set-Cookie` を含む応答には呼び出しを推奨する
- `with_header` は同名ヘッダを上書きせず追記する（`Set-Cookie` のような複数値ヘッダに対応）
- 専用フィールド（`Content-Type` / `Allow`）が設定済みの場合、同名の `with_header` 呼び出しは直列化時にスキップされ専用フィールドが優先される
- ヘッダ出力順: status line → `Content-Type` → `Allow` → `with_header` 追加ヘッダ（挿入順）→ `Date`（`*_with_date` に `Some` を渡したとき）→ `Content-Length` → `Connection`（必要時）→ 空行 → body
- `serialize` と `serialize_chunked_head` は経路が完全分離しており、`Content-Length` と `Transfer-Encoding: chunked` が同一応答に共存することは構造的に存在しない
- `serialize_into`（v0.4.0 追加、issue #584）は `serialize` と同じ直列化結果を呼び出し元が渡した `out: &mut Vec<u8>` の末尾に追記する。中間 `Vec<u8>` の確保・返却を避け、呼び出し元が保持するバッファへ直接書き込みたい場合に使う
- `omits_content`（1xx・204・205・304）に該当する場合、`serialize_chunked_head` は `Transfer-Encoding` を出力しない（RFC 9112 §6.3、レスポンス分割防止）。205 は代わりに `Content-Length: 0` を出す
- `redirect` はワイヤフォーマット上の妥当性のみ検証し、オープンリダイレクト対策（許可リスト検証等）は呼び出し元の責務。相対パスに限定する場合は `SameOriginLocation` と `see_other`（v0.5.0 追加）を使う。`redirect` の挙動は v0.5.0 でも変わらない
- reason phrase は固定テーブルから引く。未知のコードは空文字列（reason phrase 省略）
- `serialize` / `serialize_into` の本文と長さ（v0.7.0 で修正、205 は v0.7.3）: `omits_content` が真なら `body` を書かない。1xx・204 は `Content-Length` も書かない。304 は `body` が空でないときだけその長さの `Content-Length` を書く。205 は `Content-Length: 0`
- 要求のメソッドは受け取らないため、`HEAD` への応答でも `body` を書く。コアの接続ループは送信時に本文を落とすが、直接使う場合は呼び出し元がヘッダ部だけを送る
- reason phrase は v0.7.0 で RFC 9110 と IANA 登録の 2xx〜5xx を収載（201 は `Created` 等。413 は `Payload Too Large` のまま）。表に無いコードは空
- `serialize*`（`_with_date` でないもの）は `Date` を付けない（sans-IO）。コアの接続ループが付ける
- Migration (v0.6 → v0.7): コア経由の応答に `Date` が付き、理由句・204/1xx/304 の `Content-Length`・205 の本文が変わった。応答のバイト列を完全一致で比べるテストは期待値を直す
- 出典: https://docs.rs/crate/fandhe-backend-http/0.8.1/source/src/response.rs（2026-12-22、git 285983d2d）

## Related

- [request](./request.md)
- [cookie](./cookie.md)
- [location](./location.md)
- [chunked](./chunked.md)
- [error](./error.md)
