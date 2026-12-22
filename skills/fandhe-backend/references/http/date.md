# date

`Date` ヘッダ値（IMF-fixdate、RFC 9110 5.6.7）を整形する sans-IO の純関数モジュール（v0.7.0 で追加）。時計には触れない。現在時刻の取得とキャッシュは呼び出し側（`crates/core`）の責務。

## Signature / Usage

```rust
#[derive(Clone, Copy, PartialEq, Eq, Hash)]
pub struct HttpDate(/* [u8; 29]（非公開） */);

impl HttpDate {
    pub fn from_unix_secs(secs: u64) -> Self;
    pub fn as_bytes(&self) -> &[u8; 29];
    pub fn as_str(&self) -> &str;
}
// Debug / Display
```

```rust
use fandhe_backend_http::date::HttpDate;

let date = HttpDate::from_unix_secs(784_111_777);
assert_eq!(date.as_str(), "Sun, 06 Nov 1994 08:49:37 GMT");
assert_eq!(date.as_bytes().len(), 29);
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `HttpDate::from_unix_secs` | `u64` → `HttpDate` | UNIX 秒（UTC）から作る。9999-12-31T23:59:59Z を超える値は同時刻に丸める |
| `HttpDate::as_bytes` / `as_str` | `&[u8; 29]` / `&str` | 整形済みの 29 バイトの ASCII |

## Notes

- 固定長のスタック値でヒープ確保は発生しない
- 値は整形関数からのみ作られるため、CR / LF などの任意文字列が入る経路はない
- 直列化には [`Response::serialize_into_with_date`](./response.md) などの `*_with_date` 版へ渡す
- 出典: https://docs.rs/crate/fandhe-backend-http/0.8.1/source/src/date.rs（2026-12-22、git 285983d2d）

## Related

- [response](./response.md)
