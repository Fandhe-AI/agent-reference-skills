# CSR ランタイム移行ガイド

0.58.0 で旧 `Runtime` を削除し、feature `owned-dom` を廃止しました。CSR は `OwnedRuntime` だけで、互換の手段や opt-in の復帰手段はありません。

`fandhe-frontend-wasm-full` 0.58.0 で、旧 `Runtime` を削除しました。CSR のランタイムは所有権モデルの `OwnedRuntime`（`fandhe_frontend_wasm_full::owned_dom`）だけです。
`fandhe-frontend-wasm-client` 0.12.0 では、旧 keyed 照合の API（`apply_keyed_list` など）とモジュール（`keyed_dom`・`keyed_apply` など）を削除しました。
本ガイドは、旧 `Runtime` から新しいテンプレート記述（`template!` / `OwnedView`）へ書き換える手順と、削除された API の移し先をまとめます。
feature の一覧は [wasm-full feature 選択ガイド](./wasm-full-features.md) を、設計の根拠は [CSR の DOM 所有権モデル](https://github.com/Fandhe-AI/fandhe-frontend/blob/0f1c59706/docs/design/csr-dom-ownership-model.md) を参照してください。

## Signature / Usage

旧 `Runtime` の実装からは、次の順に書き換えます。

1. 状態型に `OwnedView` を実装し、`REGIONS` を宣言します。
2. SSR を `template!`・`HtmlWriter::template` へ移します（3.1）。
3. 自前の `#[wasm_bindgen]` 関数で `OwnedRuntime` を `thread_local!` に保持します（3.2）。
4. 手で書いていた配線の呼び出しを削除します。

### 3.1 SSR

行や領域の形を `template!` の定数で宣言し、`HtmlWriter::template` で値を埋めます。
値は `Binding::checked` が返す `BoundValue` だけで渡します。テキストと属性値はエスケープされ、URL 属性も再検査されます。
領域のコンテナの直下には空白を挟まず出力します（hydrate の契約）。

```rust
use fandhe_frontend_core::{template, HtmlWriter, Template};

const ROW: Template = template!("li" [ text ]);

fn render_list(titles: &[String]) -> Result<String, fandhe_frontend_core::TemplateValueError> {
    let mut w = HtmlWriter::new();
    let mut result = Ok(());
    w.element("ul", &[("id", "items")], |w| {
        for t in titles {
            let b = ROW.bindings();
            if let Err(e) = w.template(&ROW, &[b[0].checked(t)]) {
                result = Err(e);
                return;
            }
        }
    });
    result.map(|()| w.finish())
}
```

### 3.2 クライアント

状態型に `Component` と `OwnedView` を実装し、`OwnedRuntime::mount`（CSR）または `OwnedRuntime::hydrate`（SSR 出力の採用）を、自前の `#[wasm_bindgen]` 関数から呼びます。
`owned_dom` は wasm-bindgen のエクスポートを持ちません。
領域のコンテナはルート要素の内側（ルート自身を含む）になければ拒否されます。3.1 の出力は `id="app"` のルート要素で包んで配置するか、ルート id にコンテナ自身の id（`"items"`）を渡します。

```rust
use fandhe_frontend_core::{template, Node, Template};
use fandhe_frontend_interactive::Component;
use fandhe_frontend_wasm_full::owned_dom::{OwnedRuntime, OwnedView, Region};
use std::borrow::Cow;

const ROW: Template = template!("li" [ text ]);

struct Item {
    id: u64,
    title: String,
}

struct Items {
    rows: Vec<Item>,
}

impl Component for Items {
    type Action = ();
    fn update(&mut self, _action: ()) {}
    fn view(&self) -> Node {
        fandhe_frontend_core::text("")
    }
    fn decode_action(_name: &str, _payload: &str) -> Option<()> {
        None
    }
}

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

// mount / hydrate の戻り値（OwnedRuntime<Items>）は呼び出し側が保持する。
fn start(rows: Vec<Item>) -> Result<OwnedRuntime<Items>, wasm_bindgen::JsValue> {
    OwnedRuntime::hydrate("app", Items { rows })
}
```

- イベントは `events::wire_events` による `data-action` のルート委譲です。更新は `dispatch_action` で行います。
- 更新は依存追跡を持たず、毎回すべての束縛点を前回値と比べ、変わったものだけ書きます。

### 3.3 Cargo

`owned-dom` は存在しないので、`features` に書かないでください。
wasm-client の `wasm-bindgen-exports` と wasm-full の既定のエクスポートは同名のシンボルを持つため、両方を同じ wasm へ入れないでください。

## Options / Props

| 削除された API | 移し先 |
|---|---|
| `Runtime::mount`・`hydrate` | `OwnedRuntime::mount`・`hydrate`（状態型に `OwnedView` の実装が必要） |
| `Runtime::dispatch_action` | `OwnedRuntime::dispatch_action`（戻り値は `Result<DispatchOutcome, JsValue>`） |
| `Runtime::rerender` | 相当する API はありません。構造の変化は `Region::List` か領域の値で表します（設計は ADR-3 追補 #4421） |
| `Runtime::apply_with_view_transition*` | `OwnedRuntime`・`Refresher` の同名メソッド |
| `Runtime::wire_*`・手で呼ぶ `wire_headless_component` | `OwnedRuntime` の自動配線。手で呼ぶと二重配線になります |
| `BindingSource` による pin-input の読み戻し | `OwnedView::read_back` |
| `AppState` を `Runtime` で使う構成 | `owned_app_state` の `mount_app_state`・`hydrate_app_state`、または `entry` の `mount`・`hydrate` |
| `TemplateList::keys()` の `&[String]`（wasm-client 0.14.0） | 戻り値は `&KeyList`。添字は `get(i)`（`Option<&str>`）、走査は `iter()`（`&str` を返す）、所有する列は `to_vec()`。`keys() == slice` の比較はそのまま使えます |
| `default-features = false` の `features` に書いた `owned-dom` | 列挙から外します（存在しない feature です） |
| wasm-client の旧 keyed API（`apply_keyed_list` など） | `TemplateList`、または `OwnedRuntime` の `Region::List` |
| core の `keyed::{diff_keys, diff_keyed_items, KeyedOp}`・`keyed::template` | `TemplateList`、または `OwnedRuntime` の `Region::List` |
| wasm-full の `stagger_index::sync_stagger_index` | `sync_stagger_index_rows`（`OwnedRuntime` が自動で呼びます） |
| wasm-full の `list_presence::{capture_before, play_exit_after, strip_selector, STRIPPED_ATTRS}` | `OwnedRuntime` の一覧フックが自動で扱います。`PRESENCE_AUTO_ATTR` は残しています |
| wasm-full の `shared_layout::{capture_before, play_after, play_after_excluding}` | `OwnedRuntime` が自動で呼びます |
| wasm-full の `render_component_html`・`dispatch_and_render_headless` | `fandhe_frontend_core::render(&component.view())` と `fandhe_frontend_interactive::dispatch` を直接呼びます |
| frontend-animation の `presence::snapshot_rows` | `presence::snapshot_keyed_rows` |
| wasm-client の `BindingTable`・`BindingSource`・`BindingSpec` | `template!` の束縛点と `OwnedView::value`。読み戻しは `OwnedView::read_back`（値の型 `wasm_client::BoundValue` は残しています） |
| interactive の `DirtyTracked`・`AppState::dirty` | `Refresher::apply` が前回値との比較で書く箇所を決めます。dirty の申告は不要です |
| core の `bind_text`・`bind_attr`・`bind_class`・`data-bind-*` マーカー | `template!` の束縛点 |
| core の `keyed::{keyed_list, write_keyed_list, KeyedItem, BIND_LIST_ATTR, KEY_ATTR}` | `TemplateList`、または `OwnedRuntime` の `Region::List`（上限と `KeyedListError` は残しています） |
| headless-ui の `select::VALUE_TEXT_FIELD` | 配線が `value-text` パーツへ直接書きます |
| wasm-full の `wire_pin_input_component` | `OwnedRuntime` の自動配線（`wire_pin_input_events`） |
| pre-styled-ui の `toast_motion::stack_group_keyed` | `toast_motion::stack_group`（`Node` を返します） |
| wasm-full の `message_scroller` が見る `data-bind-list` | `message_scroller::LIST_ATTR`（`data-message-list`） |

`examples/interactive-view-transitions` は crates.io の wasm-full 0.40.4 に依存しており、旧 `Runtime` を使うコードが残っています。このサンプルを手本にしている場合も、自分のコードは本節の表と Signature / Usage の手順で `OwnedRuntime` へ移します。

## Notes

### 何が変わったか

- 0.50.0: `owned-dom` を `default` に加えました。
- 0.57.0: `entry` の `mount`・`hydrate` を `OwnedRuntime` で動かすようにしました。
- 0.58.0: 旧 `Runtime` と feature `owned-dom` を削除しました。`OwnedRuntime` は feature を持たず常に有効です。
- wasm-client 0.12.0: 旧 keyed 照合の公開 API とモジュールを削除しました。
- wasm-full 0.59.0 / core 0.8.0 / frontend-animation 0.19.0 / wasm-client 0.13.0 / interactive 0.4.0 / headless-ui 0.75.0 / pre-styled-ui 0.247.0: 旧経路の入力形式を前提にした公開 API（下表）を削除しました。削除量と残したものの理由は [旧経路の削除記録](https://github.com/Fandhe-AI/fandhe-frontend/blob/0f1c59706/docs/reports/legacy-path-removal-4517.md) にあります。
- wasm-client 0.14.0 / wasm-full 0.61.0: `TemplateList::keys()` の戻り値を `&[String]` から `&KeyList` へ変えました（キー列を 1 本のバッファで持つため）。移し先は Options / Props の表を参照してください。
- dist-server の最小構成（`WASM_DIST_FEATURES`）は変わりません。
- 残っているもの: wasm-client の `hydrate`・`mount_csr`（REQ-6 デモ、feature `wasm-bindgen-exports`）、`build_dom_node`、interactive の `AppState`（`OwnedView` 実装を持つ）は新ランタイムが使うため残しています（一覧は削除記録を参照）。

### 移行前に確認すること

詳細は [wasm-full feature 選択ガイド](./wasm-full-features.md) の「`OwnedRuntime`（常に有効）」を参照してください。

- 旧 `Runtime` にあった keyed 照合・自己修復・読み戻し・`MutationObserver` の監視は、`OwnedRuntime` にはありません。外部スクリプトや拡張機能による DOM 改変の検知を失います。
- `OwnedRuntime` は `events::wire_events`・readonly click guard・headless のクリックを常時、keynav・avatar・clipboard・timer・number-input・pin-input・command・signature-pad・questionnaire・message-scroller・data-table・angle-slider・splitter・carousel-motion・drag-gesture・action-keydown と、root だけで DOM を触る配線群（focus-visible・sidebar・chart・count-up・position など）を各 feature が有効なときに既定で配線します（一覧は [wasm-full feature 選択ガイド](./wasm-full-features.md) 15.3）。position の配線時と headless のクリック dispatch 後の再配置は、headless のクリック配線（`headless::wire_headless_component`）が担います。avatar・clipboard は dispatch 後に領域も反映します。drag-gesture の付け直しは List 領域だけが対象です。Single 領域の雛形が束縛を持つ場合、`style` の値が変わっても復元せず、`data-fandhe-drag-axis` の値が変わっても既存の要素の軸を更新せず、`data-fandhe-drag` を後から付けても `touch-action: none` を先に付けません（pointerdown のときに付けます）。`wire_headless_component` など同じ配線を自分で呼んでいたコードは削除してください（二重配線になります）。
- 領域の入れ子・コンテナ id の重複・ルート外のコンテナは拒否されます。
- hydrate は SSR 出力と状態が等価でなければ領域を作り直します（fail-closed）。
- 外部が付けた危険属性（`on*`・危険な URL・不正な `srcset`）の除去は、`OwnedRuntime` では行いません。代わりに CSP でインラインのイベントハンドラと `javascript:` URL の実行を禁じてください（`docs/policy/attribute-output-policy.md` §1）。
- 一覧の上限は 65,536 件です。旧 `Runtime` の 4,096 件を超えたときの全体の再描画（フォールバック）はなくなり、上限を超えると `Err` になります。

### 原文との食い違い

- 公式ガイドは `examples/interactive-view-transitions` が wasm-full 0.40.4 に依存し旧 `Runtime` を使うと書くが、git SHA `0f1c59706` の `wasm/Cargo.toml` は `fandhe-frontend-wasm-full` 0.62.0 を要求しており、古い記述。
- 公式ガイドは移し先を `OwnedView::values` と書くが、wasm-full 0.62.5 の `OwnedView` トレイトにあるのは `value` のため、表では `OwnedView::value` に直した。
- 本文の「dist-server の最小構成は変わりません」は、旧 `Runtime` を削除した 0.58.0 時点の話。その後、0.60.0 の `headless-wiring` 追加で `WASM_DIST_FEATURES` は 7 から 8 feature になった。
- 本文の「headless のクリックを常時」は公式ガイドの原文どおり。wasm-full 0.62.5 の `src/owned_dom.rs` では feature `headless-wiring`（既定 on）が有効なときだけ配線される。`default-features = false` で使う場合は明示して有効にする。

### 出典

- Source: https://fandhe-ai.github.io/fandhe-frontend/guides/csr-runtime-migration/ （原本は `docs/guides/csr-runtime-migration.md`、git SHA `0f1c59706`、取得 2026-12-22。見出し構成は本ページの体裁へ並べ替え）

## Related

- [OwnedRuntime API](../api/owned-runtime-api.md)
- [テンプレート API](../api/template-api.md)
- [wasm-full feature 選択ガイド](./wasm-full-features.md)
