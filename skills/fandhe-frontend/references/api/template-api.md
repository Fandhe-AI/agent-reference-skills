# テンプレート API（`template!` / `HtmlWriter`）

`fandhe-frontend-core` が提供する、静的 HTML と束縛点をコンパイル時に確定する `template!` マクロと、SSR でそこへ値を書き込む API。`fandhe-frontend-wasm-full` の `OwnedRuntime` は同じテンプレートを CSR / hydration に使う。

## Signature / Usage

```rust
// fandhe-frontend-core（crate ルートから再エクスポート）
pub const MAX_DEPTH: usize = 16; // template モジュール

pub enum BindKind { Text, Attr(&'static str), UrlAttr(&'static str) }

pub struct Binding { /* private */ }
impl Binding {
    pub const fn kind(&self) -> BindKind
    pub fn path(&self) -> &[u16]
    pub fn checked<'b, 'v>(&'b self, value: &'v str) -> Option<BoundValue<'b, 'v>>
}

pub struct BoundValue<'b, 'v> { /* private */ }
// binding() -> &'b Binding, as_str() -> &'v str

pub struct Template { /* private */ }
// html() -> &'static str, bindings() -> &'static [Binding]
// rows_path() -> Option<&[u16]>, has_rows() -> bool
// nest_check(&self, child: &Template) -> Result<(), TemplateNestError>

pub enum TemplateValueError { CountMismatch { expected, got }, BindingMismatch { index } }

#[non_exhaustive]
pub enum TemplateNestError {
    NoRowsSlot,
    ChildHasRowsSlot,
    ChildNotAllowed,
    TooManyRows { count: usize },
    Parent(TemplateValueError),
    Row { row: usize, error: TemplateValueError },
}

pub fn render_template(t: &Template, values: &[Option<BoundValue<'_, '_>>]) -> Result<String, TemplateValueError>

impl HtmlWriter {
    pub fn new() -> Self
    pub fn with_capacity(capacity: usize) -> Self
    pub fn element(&mut self, tag: &'static str, attrs: &[(&'static str, &str)], children: impl FnOnce(&mut Self))
    pub fn reserve(&mut self, additional: usize)
    pub fn doctype(&mut self)
    pub fn text_display<D: fmt::Display>(&mut self, value: D)
    pub fn text_fmt(&mut self, args: fmt::Arguments<'_>)
    pub fn text(&mut self, s: &str)
    pub fn node(&mut self, node: &Node)
    pub fn template(&mut self, t: &Template, values: &[Option<BoundValue<'_, '_>>]) -> Result<(), TemplateValueError>
    pub fn template_nested<'b, 'v, R: AsRef<[Option<BoundValue<'b, 'v>>]>>(
        &mut self,
        t: &Template,
        values: &[Option<BoundValue<'_, '_>>],
        child: &Template,
        rows: &[R],
    ) -> Result<(), TemplateNestError>
    pub fn finish(self) -> String
}
```

```rust
use fandhe_frontend_core::{template, BindKind, Template};

const ROW: Template = template!(
    "tr" ("class" = bind) [
        ("td" [ text ])
        ("td" [ ("a" ("href" = bind, "title" = "x") [ text ]) ])
    ]
);
assert_eq!(
    ROW.html(),
    r#"<tr><td> </td><td><a title="x"> </a></td></tr>"#
);
let kinds: Vec<_> = ROW.bindings().iter().map(|b| (b.kind(), b.path().to_vec())).collect();
assert_eq!(kinds[0], (BindKind::Attr("class"), vec![]));
assert_eq!(kinds[1], (BindKind::Text, vec![0, 0]));
assert_eq!(kinds[2], (BindKind::UrlAttr("href"), vec![1, 0]));
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `template!(...)` | macro | `"tag" ( 属性 ) [ 子 ]` 形式。受けるのはリテラルとキーワード `text` / `bind` / `rows` だけで、変数・式はコンパイルエラー。子の要素は `( ... )` で括る。生成値は `Template` |
| `text` / `bind` / `rows` | keyword | テキスト束縛点 / 属性束縛点 / 子一覧の置き場（要素の子はこれだけ、雛形全体で 1 つ） |
| `Binding::checked(value)` | method | 束縛へ値を書く唯一の入口。検証を通らない値は `None` |
| `HtmlWriter::template` / `render_template` | fn | `values[i]` は `bindings()[i]` に対応。`None` の属性は出力せず `None` のテキストは空扱い。個数・束縛の不一致は何も書かず `Err` |
| `HtmlWriter::template_nested` | fn | `rows` の置き場を持つテンプレートを子の行と一緒に書く。子の行数は `MAX_KEYED_LIST_ITEMS`（[keyed 一覧の上限](./keyed-list-api.md)）以下 |
| `HtmlWriter::element` | fn | 不正なタグ名は要素ごと出力せず `children` も呼ばない。void 要素は開始タグのみ。属性は `Node::Element` と同じ検査（名前・`on*` 除外・URL / srcset） |

## Notes

- `on*` 属性・`script`・`style`・`base`・`meta`・`link` 等はコンパイル時に拒否する。URL 属性・`srcset` の静的な値は実行時の `is_safe_url` より厳しい検証を通し、束縛した URL 属性の種類は属性名から `BindKind::UrlAttr` になる
- `srcdoc` は束縛不可。`style` は束縛できるが値の検証は行わない
- パーサが再構成する入れ子（`table>tr`、`p>div`、入れ子の `a` / `button` / `form` など）はコンパイル時に拒否し、`select` の子は `option` / `optgroup`、`optgroup` の子は `option` に限る
- hydration 用の印は付けない。束縛点は `Binding::path`（ルート要素からの子インデックス列）で見つける。空のテキスト束縛は `<!---->` を書き（親が `textarea` / `title` のときは何も書かない）、`pre` / `textarea` / `listing` の先頭テキスト束縛が改行で始まる値には `\n` を 1 つ足す
- `HtmlWriter` は `fmt::Write` を実装しない（生の文字列を書く口が無い）
- Migration (v0.4 → v0.8): `fandhe-frontend-core::bind`（`bind_text` / `bind_attr_token(s)` / `bind_class_token(s)` / `BIND_TEXT_ATTR` / `BIND_ATTR_ATTR` / `BIND_CLASS_ATTR`）と `data-bind-*` マーカーは削除。`template!` の束縛点へ移す。wasm-client 側の `BindingSpec` / `BindingKind` / `BindingSource` / `collect_binding_specs` 等も 0.15.4 に存在しない（`BoundValue { Text(String), Flag(bool) }` は `OwnedView::read_back` 用に残存）。移し先の一覧は [CSR ランタイム移行ガイド](../guides/csr-runtime-migration.md)
- 型名 `BoundValue` は 2 つある。本ページの `fandhe_frontend_core::BoundValue<'b, 'v>`（テンプレートの検証済み値）と `fandhe_frontend_wasm_client::BoundValue`（read back の値）は別の型
- Source: https://docs.rs/fandhe-frontend-core/0.8.1/fandhe_frontend_core/template/index.html （crates.io 公開ソース `src/template.rs` / `src/writer.rs` / `src/lib.rs`、git SHA `0f1c59706`、取得 2026-12-22）

## Related

- [OwnedRuntime API](./owned-runtime-api.md)
- [コンポーネント記述 API](./component-api.md)
- [CSR ランタイム移行ガイド](../guides/csr-runtime-migration.md)
