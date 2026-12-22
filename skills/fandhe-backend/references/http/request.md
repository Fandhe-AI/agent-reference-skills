# request

HTTP/1.1 リクエストライン・ヘッダの sans-IO パーサー。`parse_request_head` はソケット I/O を一切持たない純関数（`&[u8]` → 構造体）。body の読み取り・keep-alive 判定・`Content-Length` / `Transfer-Encoding` の意味解釈は責務外（[`body`](./body.md) が担う）。

> v0.4.0 BREAKING: `RequestHead` の `method` / `target` フィールドが非公開化され、`method()` / `target()` アクセサ（いずれも `&str` 返却）経由でのみ取得する契約になった（issue #591）。`version` フィールドは引き続き `pub`。値の意味・検証内容に変更はない。`String` が必要な場合は `head.method().to_owned()` のように呼び出し側で変換する。

## Signature / Usage

```rust
pub const MAX_HEADER_BYTES: usize = 16 * 1024;
pub const MAX_HEADER_COUNT: usize = 100;

pub enum HttpVersion {
    Http10,
    Http11,
}

pub struct RequestHead {
    pub version: HttpVersion,
    // method / target / headers（非公開）
}

impl RequestHead {
    pub fn method(&self) -> &str;
    pub fn target(&self) -> &str;
    pub fn header(&self, name: &str) -> Option<&str>;
    pub fn headers(&self) -> impl Iterator<Item = (&str, &str)>;
    pub fn path(&self) -> &str;
    pub fn query(&self) -> Option<&str>;
    pub fn cookies(&self) -> Result<Vec<(&str, &str)>, crate::cookie::CookieError>;
    pub fn extensions(&self) -> &RequestExtensions;
    pub fn extensions_mut(&mut self) -> &mut RequestExtensions;
}

pub enum ParseOutcome {
    Complete { head: RequestHead, consumed: usize },
    Incomplete,
}

pub enum ParseError {
    HeaderSectionTooLarge,
    TooManyHeaders,
    InvalidRequestLine,
    UnsupportedVersion,
    InvalidHeader,
}

pub fn parse_request_head(buf: &[u8]) -> Result<ParseOutcome, ParseError>;
```

```rust
use fandhe_backend_http::request::parse_request_head;

let buf = b"GET / HTTP/1.1\r\nHost: example.com\r\n\r\n";
let outcome = parse_request_head(buf).unwrap();
```

HTTP/1.1 で `Host` がない要求は拒否し、HTTP/1.0 は受理する（rustdoc の例）。

```rust
use fandhe_backend_http::request::{parse_request_head, ParseError, ParseOutcome};

assert!(matches!(
    parse_request_head(b"GET / HTTP/1.1\r\n\r\n"),
    Err(ParseError::InvalidHeader)
));
assert!(matches!(
    parse_request_head(b"GET / HTTP/1.0\r\n\r\n"),
    Ok(ParseOutcome::Complete { .. })
));
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `MAX_HEADER_BYTES` | `usize` (16 KiB) | リクエストヘッド（リクエストライン + ヘッダ + 空行）の許容バイト数上限。超過は `ParseError::HeaderSectionTooLarge` |
| `MAX_HEADER_COUNT` | `usize` (100) | 1 リクエストで許容するヘッダ本数上限。超過は `ParseError::TooManyHeaders` |
| `RequestHead::method()` | `-> &str` | RFC 9110 tchar のみで構成される token として検証済み（v0.4.0 でフィールドからアクセサに変更、issue #591） |
| `RequestHead::target()` | `-> &str` | SP・制御文字・`#` を含まないことを検証済み（無正規化・非デコード、v0.4.0 でフィールドからアクセサに変更、issue #591） |
| `RequestHead::version` | `HttpVersion` | `Http10` / `Http11` のみ受理 |

## Notes

- `HttpVersion::Http10` / `Http11` 以外（HTTP/0.9・HTTP/2 等）は `ParseError::UnsupportedVersion` として拒否する
- 行終端は `\r\n` のみ受理（bare LF・bare CR は拒否）。継続行（obs-fold）も拒否する
- `RequestHead::header` は同名ヘッダが複数存在する場合は最初の 1 件のみ返す。全件走査は `headers()` を使う
- `path()` / `query()` は `?` の 1 点のみで分離し、% デコード・末尾スラッシュ正規化等は一切行わない（ルート照合とのデコード差異による正規化バイパスを防ぐ契約）
- `cookies()` は複数 `Cookie` ヘッダを `"; "` 結合と等価に扱い、[`cookie::MAX_COOKIE_COUNT`](./cookie.md) / [`cookie::MAX_COOKIE_STRING_BYTES`](./cookie.md) の累積上限を適用する（ヘッダ分割による迂回防止）
- v0.6.0 で `extensions()` / `extensions_mut()` を追加（issue #924）。`RequestGate` が得た検証結果（例: 検証済み JWT の Claims）を同じリクエストのハンドラへ渡すリクエスト単位の型付き領域 `RequestExtensions` を返す。型の詳細は [`extensions`](./extensions.md) を参照
- `extensions()` はパーサー構築直後は常に空（クライアント入力から値が入る経路はない）。本番経路で書き込むのはコアのみ（全ゲート通過後に器を移す）で、`&RequestHead` しか持たない後段は読み取り専用。`extensions_mut()` はハンドラの単体テストで値を仕込む用途にも使える
- `RequestHead` の `PartialEq` は `extensions` を比較対象に含めない（ワイヤ上の値ではないため）
- `is_tchar` は `response::AllowedMethods` と判定基準を共有する（`pub(crate)`）
- `Host` の検査（RFC 9112 3.2）: 2 つ以上の `Host`、`uri-host [":" port]` の形でない値（HTTP/1.0 でも同じ、v0.7.3 で追加）、HTTP/1.1 での欠落（v0.8.0 で追加）は `ParseError::InvalidHeader`（400）。空の値・空のポート・IPv6 リテラル・アンダースコアを含む名前は受理し、非 ASCII の名前と IPv6 のゾーン ID は受理しない
- request-target の `#` は `InvalidRequestLine`（400、v0.7.0 で追加）。`%23` は対象外
- Migration (v0.6 → v0.7): BREAKING。`#` を含む target を送るクライアントは `%23` に変える。v0.7.3 で `Host` の重複・不正な値も 400 になった
- Migration (v0.7 → v0.8): BREAKING。HTTP/1.1 の要求には `Host` が必須（生ソケットのクライアント・ヘルスチェック・`parse_request_head` を直接呼ぶテスト入力を含む。コンパイルは通る）。エラー型に新しい variant はない
- 出典: https://docs.rs/crate/fandhe-backend-http/0.8.1/source/src/request.rs（2026-12-22、git 285983d2d）

## Related

- [body](./body.md)
- [cookie](./cookie.md)
- [query](./query.md)
- [connection](./connection.md)
- [extensions](./extensions.md)
