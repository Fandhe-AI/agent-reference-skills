# OwnedRuntime API（CSR ランタイム）

`fandhe-frontend-wasm-full::owned_dom` が提供する、状態が DOM を所有する CSR / hydration ランタイム。`template!` のテンプレートを領域（`Region`）に割り当て、値の変化した束縛点だけを書く。

## Signature / Usage

```rust
// fandhe_frontend_wasm_full::owned_dom
pub enum Region {
    Single { container: &'static str, template: Template },
    List { container: &'static str, row: Template },
    NestedList { container: &'static str, row: Template, child: Template },
}

pub trait OwnedView: fandhe_frontend_interactive::Component + 'static {
    const REGIONS: &'static [Region];
    fn value(&self, region: usize, binding: usize) -> Option<Cow<'_, str>>;
    fn row_count(&self, _region: usize) -> usize { 0 }
    fn row_key(&self, _region: usize, _row: usize) -> Cow<'_, str> { .. }
    fn row_value(&self, _region: usize, _row: usize, _binding: usize) -> Option<Cow<'_, str>> { None }
    fn child_row_count(&self, _region: usize, _row: usize) -> usize { 0 }
    fn child_row_key(&self, _region: usize, _row: usize, _child: usize) -> Cow<'_, str> { .. }
    fn child_row_value(&self, _region: usize, _row: usize, _child: usize, _binding: usize) -> Option<Cow<'_, str>> { None }
    fn read_back(&self, _field: &str) -> Option<fandhe_frontend_wasm_client::BoundValue> { None }
}

pub enum WriteOp<'a> { Set(&'a str), Clear }
pub fn write_op<'a>(kind: BindKind, value: Option<&'a str>) -> WriteOp<'a>
pub fn is_dangerous_attr(name: &str, value: &str) -> bool

// wasm32 のみ
pub struct OwnedRuntime<C: OwnedView> { /* private */ }
// mount(root_id: &str, component: C) -> Result<Self, JsValue>
// hydrate(root_id: &str, component: C) -> Result<Self, JsValue>
// dispatch_action(&self, name: &str, payload: &str) -> Result<DispatchOutcome, JsValue>
// shared_component(&self) -> Rc<RefCell<C>> / refresher(&self) -> Refresher<C>
// retain<T: 'static>(&mut self, value: T) / component(&self) -> Ref<'_, C> / root(&self) -> &Element
// apply_with_view_transition() / apply_with_view_transition_named(preset)（View Transitions の feature 有効時）

pub struct Refresher<C: OwnedView> { /* private、Clone */ }
// apply(&self, comp: &C) -> Result<bool, JsValue> / refresh(&self) -> Result<bool, JsValue>
// dispatch(&self, name: &str, payload: &str) -> Result<DispatchOutcome, JsValue>
// on_update(&self) -> impl FnMut(&C, &Element) + 'static
```

```rust
impl OwnedView for Items {
    const REGIONS: &'static [Region] = &[Region::List { container: "items", row: ROW }];

    fn value(&self, _region: usize, _binding: usize) -> Option<Cow<'_, str>> {
        None
    }
    fn row_count(&self, _region: usize) -> usize {
        self.rows.len()
    }
    // キーは行を一意に識別する安定値にする（行番号は並べ替え・途中削除で全行の書き換えになる）。
    fn row_key(&self, _region: usize, row: usize) -> Cow<'_, str> {
        Cow::Owned(self.rows.get(row).map_or_else(String::new, |r| r.id.to_string()))
    }
    fn row_value(&self, _region: usize, row: usize, _binding: usize) -> Option<Cow<'_, str>> {
        self.rows.get(row).map(|r| Cow::Borrowed(r.title.as_str()))
    }
}
```

`Items` / `ROW` の定義を含む全文は [CSR ランタイム移行ガイド](../guides/csr-runtime-migration.md) の 3.2。

### 組み込みの状態型（`owned_app_state`）

```rust
// fandhe_frontend_wasm_full::owned_app_state（AppState は OwnedView を実装済み。以下は wasm32 のみ）
// ensure_app_state_skeleton(document: &Document, root: &Element) -> Result<(), JsValue>
// mount_app_state(root_id: &str, state: AppState) -> Result<OwnedRuntime<AppState>, JsValue>
// hydrate_app_state(root_id: &str, fallback: AppState) -> Result<OwnedRuntime<AppState>, JsValue>
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `Region::Single` | variant | `container`（要素 id）の直下に `template` の実体を 1 つ置く |
| `Region::List` | variant | `container` の子を `row` の keyed 一覧として持つ |
| `Region::NestedList` | variant | 各行が子の keyed 一覧を 1 段持つ。`row` は `rows` を 1 つ持ち、`child` は持たない（0.55.0 で追加） |
| `OwnedView::value` / `row_value` / `child_row_value` | method | 添字は `REGIONS` と `Template::bindings()` の添字。`None` は属性なし・テキスト空 |
| `OwnedView::read_back` | method | 配線が dispatch 後の状態を読む予約 field（現状は pin-input）。値は OTP を含むため表示用束縛には使わない |

## Notes

- `OwnedRuntime` は feature を持たず常に有効
- 旧 `Runtime` の keyed 照合・自己修復・`MutationObserver` 監視は無い。外部が付けた危険属性も除去しないため、CSP でインラインのイベントハンドラと `javascript:` URL を禁じる
- 一覧の上限は 65,536 件で、超過は `Err`
- `events::wire_events` と readonly click guard は feature に関係なく常に自動配線される。headless のクリックは `headless-wiring`（既定 on）、その他の部品は各 feature が有効なときだけ配線される。`wire_headless_component` を自分でも呼ぶと二重配線
- 領域の入れ子・コンテナ id の重複・ルート外のコンテナは拒否。hydrate は SSR 出力と状態が等価でなければ領域を作り直す
- Migration (v0.48 → v0.62): 旧 `Runtime` を削除（0.58.0）。`Runtime::dispatch_action` の戻り値 `DispatchOutcome` は `Result<DispatchOutcome, JsValue>` へ。対応表は [CSR ランタイム移行ガイド](../guides/csr-runtime-migration.md)
- Source: https://docs.rs/fandhe-frontend-wasm-full/0.62.5/fandhe_frontend_wasm_full/owned_dom/index.html （crates.io 公開ソース `src/owned_dom.rs` / `src/owned_app_state.rs`、git SHA `0f24e2454`、取得 2026-12-22）

## Related

- [テンプレート API](./template-api.md)
- [wasm-full feature 選択ガイド](../guides/wasm-full-features.md)
- [状態管理 API](./interactive-api.md)
