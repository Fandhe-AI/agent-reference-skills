# コンポーネント記述 API

`fandhe-frontend-core` が提供する、マクロ DSL に依存しないプレーン Rust コンポーネント記述の公開 API（凍結）。REQ-5 の受け入れ基準に対応する。

## Signature / Usage

```rust
enum Node { Element { tag: &'static str, attrs: Vec<(String, String)>, children: Vec<Node> }, Text(String), RawHtml(String) }
fn el(tag: &'static str, attrs: Vec<(&str, &str)>, children: Vec<Node>) -> Node
fn text(s: impl Into<String>) -> Node
fn raw_html(s: impl Into<String>) -> Node
fn render(node: &Node) -> String
// escape モジュール re-export
pub fn escape_html(input: &str) -> Cow<'_, str>
pub fn escape_html_into(input: &str, out: &mut String)

// 出力プロファイルと見積もり（core 0.8 系で公開）
pub enum EscapeProfile { #[default] Strict, Minimal }
pub fn render_with(node: &Node, profile: EscapeProfile) -> String
pub fn estimated_html_len(node: &Node) -> usize

// 拡張 API（イシュー #1117, #1121 追記。既存 API を置き換えるものではなく追加のみ）
fn el_owned(tag: &'static str, attrs: Vec<(String, String)>, children: Vec<Node>) -> Node
fn json_ld(json: impl Into<String>) -> Node
fn attr_if(cond: bool, name: &str) -> Option<(String, String)>
fn attr_if_value(cond: bool, name: &str, value: impl Into<String>) -> Option<(String, String)>

// URL / イベントハンドラ属性の検証（イシュー #373。fandhe-frontend-core 0.4.3 以降で crate ルートから公開）
const URL_ATTRS: &[&str]
fn is_url_attr(name: &str) -> bool
fn is_event_handler_attr(name: &str) -> bool
fn is_safe_url(value: &str) -> bool
fn is_safe_srcset(value: &str) -> bool

// SEO 用 head ノード部品（fandhe-frontend-core 0.4.4 で追加、twitter_site / image_alt は 0.4.5、image_size は 0.4.6。イシュー #3902。既存 API は変更せず追加のみ）
struct SeoHead
impl SeoHead {
    fn new(title: impl Into<String>, description: impl Into<String>, canonical: impl Into<String>) -> Result<Self, SeoError>
    fn site_name(self, site_name: impl Into<String>) -> Self
    fn locale(self, locale: impl Into<String>) -> Self
    fn og_type(self, og_type: impl Into<String>) -> Self
    fn image(self, image: impl Into<String>) -> Result<Self, SeoError>
    fn image_alt(self, alt: impl Into<String>) -> Self
    fn image_size(self, width: u32, height: u32) -> Self
    fn twitter_card(self, card: TwitterCard) -> Self
    fn twitter_site(self, site: impl Into<String>) -> Self
    fn twitter_site_id(self, site_id: impl Into<String>) -> Self
    fn noindex(self, noindex: bool) -> Self
    fn nodes(&self) -> Vec<Node>
}
#[non_exhaustive] enum SeoError { InvalidUrl { field: &'static str, reason: &'static str } }
#[non_exhaustive] enum TwitterCard { Auto /* 既定 */, Summary, SummaryLargeImage, Off }
```

```rust
use fandhe_frontend_core::{render, SeoHead};
let seo = SeoHead::new("Title", "Desc", "https://example.com/a").unwrap();
let html: String = seo.nodes().iter().map(render).collect();
assert!(html.contains(r#"<link rel="canonical" href="https://example.com/a">"#));
```

```rust
use fandhe_frontend_core::{el, text, render};
let node = el("p", vec![("class", "greeting")], vec![text("hello")]);
assert_eq!(render(&node), r#"<p class="greeting">hello</p>"#);
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `Node` | enum | HTML ノード木の値表現（`Element` / `Text` / `RawHtml`） |
| `el` | fn | 要素ノードを組み立てる（`attrs` は借用 `&str` ペア） |
| `el_owned` | fn | `el` の所有値版。`attrs` が `String` ペアで、動的な値・条件付き属性を組み立てる場合に使う（イシュー #1121） |
| `text` | fn | テキストノード（既定でエスケープ対象） |
| `raw_html` | fn | 生 HTML ノード（エスケープを迂回する唯一の明示的オプトイン） |
| `render` | fn | ノード木を HTML 文字列へ変換 |
| `escape_html` | fn | 対象文字が無ければ `Cow::Borrowed` を返す |
| `EscapeProfile` / `render_with` | enum / fn | `Strict`（既定、`render` と同じ）か `Minimal`（本文は `&` `<` `>`、二重引用符の属性値は `&` `"` `<` `>` のみ）。URL / `on*` / 名前の検査は共通 |
| `estimated_html_len` | fn | 出力バイト数の近似見積もり（事前確保用） |
| `json_ld` | fn | JSON-LD を `<script type="application/ld+json">` へ安全に埋め込む。`<`/`>`/`&`/U+2028/U+2029 を `\uXXXX` エスケープした上で内部的に `raw_html` を使う（イシュー #1117） |
| `attr_if` | fn | `cond` が真の場合のみ真偽値属性（値なし属性）を返す。偽の場合 `None`（属性ごと省略） |
| `attr_if_value` | fn | `cond` が真の場合のみ任意値の属性を返す。偽の場合 `None` |
| `URL_ATTRS` / `is_url_attr` | const / fn | URL を値に取る属性（`href` / `src` 等）の判定。該当属性の値は `is_safe_url` を通過したものだけが出力される |
| `is_safe_url` / `is_safe_srcset` | fn | URL・`srcset` 値の許可スキーム検証。`javascript:` 等の危険スキームは不合格（属性ごと出力から省略） |
| `is_event_handler_attr` | fn | `on` で始まるイベントハンドラ属性の判定。該当する場合は値によらず出力しない |
| `SeoHead` | struct | description・canonical・Open Graph・Twitter カードの `<head>` 内ノード列を `nodes()` で 1 回で組むビルダー。`<title>` は出さず（title は `og:title` / `twitter:title` のみ）、出力は `el` だけで `raw_html` を使わない。`og:url` は canonical と同値。canonical・画像 URL は構築時に絶対 http/https URL として検査する（canonical はフラグメント不可、画像は可）。`image_alt` は画像があるときだけ `og:image:alt`（Twitter カード有効なら `twitter:image:alt` も）を出す。`image_size` は画像があるときだけ `og:image:width` / `og:image:height` を出し、Twitter カードの設定に関係なく `twitter:*` は出さない（値は検査しない）。`twitter_site`（`@username`）と `twitter_site_id`（数値 ID）は排他で後の呼び出しが前を上書きし、Twitter カードが有効なときだけ出す。値の構文は検証せず属性値として既定エスケープされる |
| `SeoError` | enum | `#[non_exhaustive]`、`InvalidUrl { field, reason }`。`SeoHead::new` / `SeoHead::image` の URL 検証エラー。`field` は `"canonical"` / `"image"`、`reason` は入力値を含まない固定文言 |
| `TwitterCard` | enum | `#[non_exhaustive]`、`Auto`（既定。画像があれば `summary_large_image`、なければ `summary`）/ `Summary` / `SummaryLargeImage`（画像未設定なら `summary` へフォールバック）/ `Off`（`twitter:*` を出さない） |

## タグショートカット

最小セット `div, p, ul, li, a, h1, main_tag`（TASK-5.1b）に加え、イシュー #164 で `span, h2〜h6, ol, strong, em, small, blockquote, pre, code, form, label, input, button, textarea, table, thead, tbody, tr, th, td, caption, img, br, hr, section, header, footer, nav, article, aside` が追加され、`core::tags` モジュールは計 41 関数を提供する。シグネチャは共通 `fn <name>(attrs: Vec<(&str, &str)>, children: Vec<Node>) -> Node` で、本体は `el("<tag>", attrs, children)` への薄い委譲のみ。独自のエスケープ経路・raw 出力は持たない。

```rust
use fandhe_frontend_core::{div, p, text, render};
let node = div(vec![("class", "card")], vec![p(vec![], vec![text("hello")])]);
assert_eq!(render(&node), r#"<div class="card"><p>hello</p></div>"#);
```

## Notes

- テキスト・属性値は `render()` 内で必ず `escape_html` 経由で出力される。エスケープ迂回は `raw_html` のみ（`json_ld` は内部で `raw_html` を使うが、埋め込み前に自前でエスケープ済み）
- タグ名は `&'static str` 固定＋ホワイトリスト検証、属性名検証でスキップ（panic 回避・注入防止）による多層防御を行う
- **void 要素（イシュー #1139 で挙動が反転）**: HTML Standard 13.1.2 の 13 void 要素（`area`/`base`/`br`/`col`/`embed`/`hr`/`img`/`input`/`link`/`meta`/`source`/`track`/`wbr`）は終了タグを持たず、開始タグのみで自己終端する（`<input ...>` であって `<input ...></input>` ではない）。子ノードは無視される。以前は常に終了タグを出力していたが、SSR/hydration の DOM 不一致バグ対応のため反転した
- 大文字タグ名はそのまま出力する（小文字化はフレームワーク責務外）
- `#![forbid(unsafe_code)]` により `unsafe` を機械的に禁止し、外部依存はゼロ（proc-macro を除く）
- URL 属性値は `is_safe_url` 検証パスを経由し、`on*` イベントハンドラは一律出力しない
- ハイドレーション支援 API（`find_attr_values`/`find_nav_targets`、[ハイドレーション API](./hydration-api.md)）・状態管理（`fandhe-frontend-interactive`）・イベントハンドラ API は本設計のスコープ外
- 本ページが記す API は「凍結」表記だが、これは初期リリース時点の API 表面の安定性を指す。`el_owned`/`json_ld`/`attr_if`/`attr_if_value` はその後の追加であり、既存シグネチャの変更は伴わない
- 静的 HTML と束縛点をコンパイル時に確定する `template!` と `HtmlWriter` は [テンプレート API](./template-api.md)、keyed 一覧の上限と `KeyedListError` は [keyed 一覧の上限とエラー](./keyed-list-api.md) を参照
- Migration (v0.4 → v0.8): `bind` モジュール・`fx_hash`・`keyed::keyed_list` 系は削除。`escape_html` の戻り値は `String` から `Cow<'_, str>` へ変更（`String` を要求する箇所は `.into_owned()`）

- `SeoHead` の URL 検証は外部依存なしの自前検査。スキームは `http` / `https`、ASCII の可視文字のみ、userinfo・IPv6 リテラル・`xn--` の国際化ドメイン・先頭ゼロ付きポートは不可（受理条件の全文は `SeoHead` の rustdoc）。`image()` は http も受理するが、X Developer Policy はカードのアセットに HTTPS を求めるため、Twitter カードでは https の画像 URL を渡す。`nodes()` の出力順は description・robots・canonical・og:*・twitter:* で決定的。`nodes()` は `<head>` の子ノード列で、`<head>` に差し込んで `html` ノードを組み `(path, Node)` として `generate_pages`（`fandhe-frontend-server`）へ渡す。`fandhe-frontend-app` の `Document::head_node` / `Document::to_node` でもよい（[app API](./app-api.md)）
- Source: https://crates.io/crates/fandhe-frontend-core/0.8.1 の `src/lib.rs` / `src/escape.rs` / `src/seo.rs`（git SHA `0f1c59706`、取得 2026-12-22）。公式設計書 https://github.com/Fandhe-AI/fandhe-frontend/blob/0f1c59706/docs/api/component-api.md

## Related

- [fandhe-frontend-app API](./app-api.md)
- [状態管理 API](./interactive-api.md)
- [テンプレート API](./template-api.md)
- [keyed 一覧の上限とエラー](./keyed-list-api.md)
