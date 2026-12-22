# wasm-full feature 選択ガイド

`fandhe-frontend-wasm-full` の 2 軸 Cargo feature（配線群別・scope 別、いずれも既定 on）と、`fandhe-frontend-dist-server` が配布する最小構成 8 feature を利用者向けに集約したガイド。`default-features = false` で必要な feature だけを選ぶ際の一次参照。

## Signature / Usage

```toml
[dependencies.fandhe-frontend-wasm-full]
version = "0.62.5"
default-features = false
features = [
  "wasm-bindgen-exports",
  "headless-wiring",
  "collapsible",
  "dialog",
  "popover",
  "tooltip",
  "position",
  "action-keydown",
]
```

外部からの action 起動（`OwnedRuntime::dispatch_action`、wasm32 専用）:

```rust
pub fn dispatch_action(&self, name: &str, payload: &str) -> Result<DispatchOutcome, JsValue>
```

`OwnedRuntime` を保持する `thread_local!` から、タイマーのコールバックで呼ぶ原文の例:

```rust
let tick = Closure::<dyn FnMut()>::new(|| {
    RUNTIME.with(|r| {
        if let Some(rt) = r.borrow().as_ref() {
            // Reentrant なら何もしない。必要なら次のタイマーで再試行する。
            let _ = rt.dispatch_action("tick", "");
        }
    });
});
```

縮小構成の検証（`-p` 単体指定が必須。`--workspace` 併用は解決対象が広がり検証にならない）:

```bash
cargo check -p fandhe-frontend-wasm-full \
  --no-default-features \
  --features wasm-bindgen-exports,headless-wiring,collapsible,dialog,popover,tooltip,position,action-keydown \
  --target wasm32-unknown-unknown --locked
```

## Options / Props

配線群別 feature（`OwnedRuntime::mount` / `hydrate` が有効な feature の配線を 1 回ずつ入れる。配線 1 件 = feature 1 件）:

| 配線 | feature |
|---|---|
| `events::wire_events` | ゲートしない（`data-action` 委譲、全構成必須） |
| `keynav::wire_readonly_click_guard` | ゲートしない（readonly RadioGroup の click capture 保護） |
| `headless::wire_headless_component` | `headless-wiring`（`headless::MAPPING_TABLE` 全行のクリック dispatch、content_height・tabs_indicator の同期） |
| `keynav::wire_keynav` | `keynav` |
| `focus_visible::wire_focus_visible` | `focus-visible` |
| `OwnedRuntime` の `wire_avatar` | `avatar` |
| `OwnedRuntime` の `wire_clipboard` | `clipboard` |
| `OwnedRuntime` の `wire_timer` | `timer` |
| `OwnedRuntime` の `wire_angle_slider` | `angle-slider` |
| `OwnedRuntime` の `wire_splitter` | `splitter` |
| `OwnedRuntime` の `wire_signature_pad` | `signature-pad` |
| `OwnedRuntime` の `wire_number_input` | `number-input` |
| `OwnedRuntime` の `wire_pin_input` | `pin-input` |
| `OwnedRuntime` の `wire_command` | `command` |
| `sidebar::wire_sidebar_events` | `sidebar` |
| `chart::wire_chart_events` | `chart` |
| `chart_range::wire_chart_range_events` | `chart-range` |
| `OwnedRuntime` の `wire_questionnaire` | `questionnaire` |
| `OwnedRuntime` の `wire_message_scroller` | `message-scroller` |
| `OwnedRuntime` の `wire_data_table` | `data-table` |
| `in_view::wire_in_view` | `in-view` |
| `gesture::wire_gesture` | `gesture` |
| `scroll_driver::wire_scroll_driver` | `scroll-driver` |
| `drag_gesture::wire_drag_gesture` | `drag-gesture` |
| `confetti::wire_confetti` | `confetti` |
| `svg_path::wire_svg_path` | `svg-path` |
| `hold_to_confirm::wire_hold_to_confirm` | `hold-to-confirm` |
| `add_to_basket::wire_add_to_basket` | `add-to-basket` |
| `magnetic::wire_magnetic` | `magnetic` |
| `OwnedRuntime` の `wire_carousel_motion` | `carousel-motion` |
| `count_up::wire_count_up` | `count-up` |
| `OwnedRuntime` の `wire_keydown` | `action-keydown` |
| `OwnedRuntime` の `wire_text_animation` | `text-animation` |
| `ticker::wire_ticker` | `ticker` |
| `cursor::wire_cursor` | `cursor` |

`action-keydown`（汎用 keydown action 配線）: `data-action-keydown`（action 名）と `data-keys`（対象キー）を持つ要素（フォーカス要素自身またはその祖先）のキー押下を `Component` の action として dispatch する。`OwnedRuntime::mount` / `hydrate` で最後に登録される配線で、部品固有の keydown ハンドラが `preventDefault` したキーはそちらが優先される。`preventDefault` は opt-in の `data-keydown-prevent-default` がある場合のみ。IME 変換中のキーは action にならない。
- `data-keydown-ignore-repeat`（0.44.0、値は空文字または `true`）: 自動リピート（`KeyboardEvent.repeat`）の keydown を dispatch しない。最初の keydown は通る。`data-keydown-prevent-default` 併用時、リピート中も `preventDefault()` は適用される。属性なしの挙動は従来どおり
- payload（0.45.0）: 要素に `data-payload` があればクリック時と同じ値が payload になり、キー情報は含まれない。なければ正規化キートークン（例: `Control+Enter`）が payload になる
- 部品配線との排他（0.46.0）: document / window に登録される部品の keydown とは排他で、部品がそのキーを消費する場合は汎用 action を `preventDefault` も含めて見送り、部品側のみが動作する。対象は overlay（`OverlayCloseController`、最上位 overlay が `close_on_escape` のときの Escape）、sidebar（トリガー / レール有効時の Cmd/Ctrl+B、モバイルドロワーまたは開いたメニューボタン tooltip がある場合の Escape）、command（アクティブな dialog があるときの Ctrl/Cmd+K、Shift / Alt なし）。部品が消費しない場合（overlay が閉じている・最上位が opt-out・トリガー無効・dialog なし・`OverlayCloseController` 未使用）は汎用 action が動く。0.46.0 より前は両方が発火していた

配線群別・別枠 feature のうち `fandhe-frontend-animation` を optional 依存として有効化するもの（Cargo.toml の `dep:fandhe-frontend-animation`）: `scroll-driver` / `drag-gesture` / `confetti` / `svg-path` / `hold-to-confirm` / `magnetic` / `ticker` / `carousel-motion` / `text-animation` / `cursor` / `count-up` / `animation-driver` / `animate` / `layout-animation` / `presence`。`add-to-basket` は `data-state` 状態機械 + タイマーのみで animation 依存なし。

配線表に載らない別枠 feature:

| feature | ゲート対象 |
|---------|-----------|
| `position` | `headless::wire_headless_component` 内の自動 positioning 呼び出しのみ（`position` モジュール・`PositionController` 等はゲート対象外） |
| `headless-wiring` | `headless::wire_headless_component`（`MAPPING_TABLE` 全行のクリック dispatch、content_height・tabs_indicator の同期、`position` の自動再配置）。0.60.0 で追加、既定 on |
| `stagger` | 一覧の行の削除・移動後の `stagger_index::sync_stagger_index_rows`（`OwnedRuntime` が自動で呼ぶ） |
| `animation-driver` | `animation_driver` モジュール（`fandhe-frontend-animation` の型の薄い再公開）。`mount` / `hydrate` からの新規呼び出しなし |
| `animate` | `pub use fandhe_frontend_animation;` の再エクスポート（`animate::{animate, AnimateOptions, WaapiKeyframe}` に到達可能にする） |
| `view-transitions` | `OwnedRuntime` / `Refresher` の `apply_with_view_transition`（`view_transition::with_view_transition` と `nav.rs` の router 経由 VT はゲート対象外） |
| `view-transition-name` | `view_transition_name::set_view_transition_name` 公開関数そのもの |
| `view-transition-preset` | `OwnedRuntime` / `Refresher` の `apply_with_view_transition_named`（`ViewTransitionPreset`） |
| `layout-animation` | 一覧の構造変化前後の layout FLIP（`OwnedRuntime` が自動で呼ぶ。`data-fandhe-flip-auto` で opt-in）と共有レイアウト遷移（`shared_layout`、`data-fandhe-layout-id`）の両方 |
| `presence` | 一覧の削除行の退場ゴースト配線（`OwnedRuntime` の一覧フック。`data-fandhe-presence-auto` で opt-in） |

scope feature（`headless::MAPPING_TABLE` の該当行と `keynav::wire_keynav` の `match scope` arm をゲート。0.20.0 で追加。feature 名は `scope` 文字列と一致）:

| feature | MAPPING_TABLE 行数 | keynav の match arm |
|---------|-------------------|---------------------|
| `accordion` | 1 | `"accordion"` |
| `calendar` | 3 | `"calendar"` |
| `collapsible` | 1 | なし |
| `combobox` | 3 | `"combobox"` |
| `dialog` | 2 | なし |
| `listbox` | 0（keynav 専用） | `"listbox"` |
| `menu` | 4 | `"menu"` |
| `menubar` | 3 | `"menubar"` |
| `navigation-menu` | 1 | `"navigation-menu-trigger"`・`"navigation-menu-link"` |
| `popover` | 2 | なし |
| `radio-group` | 1 | `"radio"`・`change` リスナー |
| `select` | 3 | `"select"` |
| `tabs` | 1 | `"tabs"`・bubble click |
| `toggle-group` | 1 | `"toggle-group"` |
| `tooltip` | 1 | なし |
| `tree-view` | 2 | `"tree-view"`・tree 復元 |

dist-server 最小構成（`WASM_DIST_FEATURES`、8 feature）: `wasm-bindgen-exports, headless-wiring, collapsible, dialog, popover, tooltip, position, action-keydown`。

## PinInput の入力配線（`pin-input` feature）

`pin-input` feature は PinInput の桁 input への入力・貼り付け・Backspace/Delete/矢印キー・IME 確定入力と、状態機械が決めた桁へのフォーカス移動を配線する。

設計の原則: 入力の受理・拒否と `focused` の位置は状態機械（`PinInput`）だけが決める。DOM 層は kind の判定・文字種の事前判定・大文字そろえ・ライブ `value` からの受理の推定を一切行わず、状態機械へ dispatch した後の状態（各桁の値と `focused`）を読み戻して DOM へ反映するだけ。

ホストが実装する読み戻し（`OwnedView::read_back` の予約 field）: `read_back` から `fandhe_frontend_wasm_full::pin_input::parse_field` で field 名を解釈し、`bound_value_for` へ委譲する。

```rust
impl OwnedView for MyHost {
    // REGIONS・value などは省略
    fn read_back(&self, field: &str) -> Option<BoundValue> {
        let (ordinal, field) = pin_input::parse_field(field)?;
        // ordinal は配線 root 配下の PinInput Root の文書順（0 起点）。
        (ordinal == 0).then(|| pin_input::bound_value_for(&self.pin, field))
    }
}
```

実装しない（`None` を返す）場合は fail-closed になり、状態機械への dispatch は行われるが、DOM の値の反映とフォーカス移動は行われない（見た目はアプリの再描画に委ねる）。**予約 field の実装は事実上必須。** 未実装だと拒否された文字が DOM の桁に残り、表示と状態がずれる。あわせて次を守る。

- 桁 input の `value` を JS から直接読まない（拒否された文字を含みうる）。
- フォーム送信値は `hidden_input`（状態機械の値）を使う。
- `pin-input.` は予約接頭辞。アプリ独自の field 名に使わず、`pin-input.<n>.digit.<i>` を表示用の束縛（`template!` の束縛点）に使わない（OTP が DOM へ露出する）。

`data-action-input` を持つ桁（アプリ所有の経路）: 桁（または配線 root 内の祖先）に `data-action-input` を付けた場合、`input` の dispatch はアプリの action が担い、配線は何も dispatch しない（汎用の `"focus"` も送らない）。アプリの契約は次のとおり。

- action 名で桁を識別する（桁ごとに別名を付け、`update` で `Focus(i)` → `Input(c)` を順に適用する等）。
- 桁の選択（クリック・Tab）の同期もアプリの責務。
- 予約 field を実装していれば、アプリの dispatch 後に値とフォーカスが読み戻しで反映される。
- 汎用経路（`data-action-input` なし）は 1 つの配線 root につき PinInput 1 つが前提（汎用の `"focus"` / `"input"` はインスタンス ID を持たないため）。同一 root に複数の PinInput を置く場合は、各桁へインスタンスと桁を識別する `data-action-input` を付け、`read_back` を `parse_field` が返す ordinal（PinInput Root の文書順）ごとに答える。

詳細な契約と設計判断は `crates/wasm-full/src/pin_input.rs` のモジュール doc を正とする。

本配線が触れない入力と挙動の注意:

- keydown の Backspace/Delete/ArrowLeft/ArrowRight は `preventDefault` したうえで `backspace` / `delete` / `prev` / `next` を dispatch する（修飾キー付き・変換中は何もしない）。`paste` は `clipboardData` のテキストを無加工で `paste` へ渡し、2 文字以上の `input`（autofill）も同じ。区切り除去・大文字そろえは状態機械の入力補助で、DOM 層は加工しない。256 文字（`MAX_PASTE_CHARS`）を超えるテキストは dispatch しない。
- 0 文字の `input`（モバイルの削除等）は `inputType` が後方削除系なら `backspace`、それ以外は `delete`。IME 確定入力は `compositionend` で受ける。
- `data-action-input` を持つ桁では keydown・paste・`compositionend` も dispatch しない。キー操作をアプリで扱うときは `data-action-keydown` を使う。
- DOM の値の書き込みは、1 文字入力・削除では操作のあった桁 1 つ、貼り付け・autofill では全桁。
- 配線は 1 root につき 1 回。入れ子の配線 root では内側だけが反映する。
- 1 イベントで `"focus"` と本体アクションの 2 回 dispatch するため、`on_update` も 2 回走る。

### OwnedRuntime の自動配線と注意（常に有効）

CSR は `OwnedRuntime`（`fandhe_frontend_wasm_full::owned_dom`）だけで、feature を持たない。型の一覧は [OwnedRuntime API](../api/owned-runtime-api.md)、旧 `Runtime` からの移行は [CSR ランタイム移行ガイド](./csr-runtime-migration.md)。

- `mount` は CSR、`hydrate` は SSR 出力の採用。状態の復元は呼び出し側が `hydration::restore_state` で行う。hydrate は部分木全体の等価（`isEqualNode`）を 1 回だけ検証し、不一致なら領域を作り直す（fail-closed）
- 領域の入れ子・コンテナ id の重複・ルート外のコンテナは `Err`。SSR は `render_template` の出力を領域のコンテナ直下に空白を挟まず置く。子一覧は `Region::NestedList` で 1 段だけ持てる
- `wire_headless_component` や `wire_*_component` を自分でも呼ぶと二重配線になる。配線が自分で DOM へ書く属性は束縛点にしない（headless のクリック配線は DOM を書かないため、状態で変わる `data-state` / `aria-expanded` などは束縛点にする）
- timer は `OwnedRuntime` の root 要素自身を Timer Root にしたときだけ働く。`template!` は svg を持てないため signature-pad の線は描画しない
- keyed 照合・自己修復・`MutationObserver` の監視・外部が付けた危険属性の除去はない。CSP で `script-src` に `'unsafe-inline'` を含めない
- 一覧の上限は 65,536 件（`MAX_KEYED_LIST_ITEMS`）・キー合計 4,194,304 バイトで、超過は `Err`（DOM は変えない）。`Component::view` は `Result` を返せないため `expect` / `unwrap` せず、ページングなどで上限前に絞る

## Notes

- 出典: https://fandhe-ai.github.io/fandhe-frontend/guides/wasm-full-features/
- 2 軸は独立。クリック操作のみで良い部品は当該 scope feature のみ、キーボード操作も使う部品は `keynav` + 当該 scope feature の両方を有効にする。既定はすべて on
- 常時有効な配線: `events::wire_events`（`data-action` 委譲）、`keynav::wire_readonly_click_guard`（readonly RadioGroup の click capture 保護。`radio-group` を off にしても失われない）。headless のクリック dispatch は `headless-wiring` がゲートする（scope feature 15 件と `sidebar` / `signature-pad` / `pin-input` の計 18 件が含意。`position` は含意しないため自動再配置には両方が要る。`wire_headless_component` の直接呼び出しは feature なしでも可能）
- `overlay` / `tooltip` / `position` / `focus_trap` / `headless_file_upload` / `headless_select` モジュール（`OwnedRuntime` の自動配線を経由せずアプリが直接呼ぶ公開 API）はいずれの feature でもゲートされない。`tooltip` / `select` / `menu` 等の feature 名は同名モジュールと同じ文字列だが、ゲートするのは `MAPPING_TABLE` 行と keynav の match arm のみ
- Cargo.toml の `[features]` には `default` に含まれない `perf-assert`（空 feature）も存在する。原文ガイドには記載がない
- `sidebar`（MAPPING_TABLE 2 行）・`signature-pad`（同 1 行）・`pin-input`（同 1 行、境界行）は配線群別 feature であり、同名 feature で MAPPING_TABLE 行も追加ゲートする
- 版: 本ページは `fandhe-frontend-wasm-full` 0.62.5 で確認。`dist-server` の最小構成は 8 feature、`default` 配列は 59 件（0.60.0 で `headless-wiring` を追加）。0.62.0 から wasm 出力は `snippets/` の JS を含むため `static/wasm/` を丸ごと配置する
- `default-features = false` の利用者は `default` 配列と同じ 59 件を `features` に明示すれば従来挙動を維持できる（`entry` を使わないアプリは `wasm-bindgen-exports` を省略可）。`owned-dom` は廃止されたため列挙から外す
- `wire_signature_pad_component` を `OwnedRuntime` の自動配線なしで直接呼ぶ構成は `signature-pad` feature の有効化だけでは救済されない。`headless::wire_headless_component` を同じ `root` / `component` へ明示的に呼ぶ
- `ViewTransitionPreset` は 0.34.0 で `Iris` / `Doors` / `Shutter` / `Blinds` / `Strips` / `Pixels` / `MaskWipe` / `MaskRadial` の 8 バリアントを追加（minor バンプ）。exhaustive な `match` を書いている利用者は feature の on/off に関わらずコンパイルが壊れる（`_ =>` か新バリアント対応が必要）
- `layout-animation`: 入れ子の FLIP リストでは最外側のリストがサブツリー全体を所有し、内側リストは自分では capture / play しない
- `presence`: 削除行は即座に除去されず、元座標へ `position: absolute` で list 末尾へ再挿入され `inert`・`aria-hidden="true"`・`data-state="exiting"` が付く（ゴースト方式）。除去は `animationend` に依存せず、computed `animation-duration` / `animation-delay` + 50ms のタイマーで行うため、`motion` feature 未読み込み・`prefers-reduced-motion: reduce`・`animation-duration: 0s` ではいずれも即時除去
- `scroll-driver`（0.29.0〜）: `data-fandhe-scroll-progress` の値 `""` / `"entry"` は entry 進捗、`"cover"` / `"contain"` は `SlotRecipe::parallax` / `sticky_progress` のネイティブ範囲に対応するフォールバック進捗、未知の値は `"entry"` へ fail-closed
- `cursor` は `prefers-reduced-motion: reduce` / `pointer: coarse` のいずれかが真なら配線自体を行わない。`text-animation` は typewriter / scramble のみで、split-text reveal（`chars` / `words`）は pre-styled-ui の `text_reveal`（`motion` feature、SSR + CSS のみ）の責務
- dist-server 最小構成の判断: REQ-11 ワークロード（カウンター・フォーム入力・動的リスト更新）は常時配線のみで成立。クリックで完結する collapsible / dialog / popover / tooltip（keynav に cfg 分岐なし）に、popover / tooltip の位置決め用 `position` を加える。`keynav` / `focus-visible` は REQ-11 実測でサイズへの影響が大きく除外。keynav の match arm を持つ他の scope feature は「キーボード操作を欠いた部品」を出荷しないため除外。`action-keydown` は追加依存がなく gzip 増分が小さく予算に余裕があるため最小構成に含める。実測（ローカル、wasm-opt 適用）`bundle-size: total_gzip_bytes=124556/200000 files=2 result=PASS`（余裕 75,444 バイト。CI は wasm-opt なしで数値が異なり、より小さくなる想定）
- 最小構成外の部品（accordion / menu / select 等）を使う選択肢は 2 つ: (1) `fandhe-frontend-wasm-full` を直接依存に追加し必要な feature を選ぶ（`examples/interactive-view-transitions` 参照）、(2) `fandhe-frontend-dist-server` を fork / vendor し `crates/dist-server/src/wasm_dist_features.rs` の `WASM_DIST_FEATURES` を変更する（`crates/wasm-full/tests/bundle_size.rs` の実測を併せて確認）
- 新規 feature 追加時の定型チェックリスト（Cargo.toml `[features]` と `default` 配列、lib.rs クレート doc、CLAUDE.md の件数、CI の `wasm-full-feature-matrix-wiring` / `-scope` ジョブへの 1 行追加〔新規ジョブは作らない〕、本ガイドの表、`cargo test -p fandhe-frontend-wasm-full --test bundle_size`、`WASM_DIST_FEATURES` へ追加しない）は開発者向けの内容で、原文 §11 に記載。`fandhe-frontend-animation` 由来 feature は `dep:fandhe-frontend-animation` で有効化し、`wasm-full` にアニメーション演算ロジックを書かない
- 原文の版数表は feature 追加履歴。0.41.0 で `dispatch_action`、0.43.0 で `action-keydown`、0.47.0 で `pin-input`、0.50.0 で旧 `owned-dom` の既定化、0.57.0 で `entry` の `mount` / `hydrate` が `OwnedRuntime` へ、0.58.0 で旧 `Runtime` と `owned-dom` を削除、0.60.0 で `headless-wiring` を追加
- `OwnedRuntime::dispatch_action`: `payload` は `data-payload` と同様に信頼できない入力として `Component::decode_action` に渡される。戻り値 `DispatchOutcome` は `Dispatched` / `UnknownAction` / `Reentrant`。`component()` の借用中・`update` 実行中・配線コールバック内部で呼ぶと `Reentrant`（action は捨てられる）。`Err` は状態更新後の DOM 更新の失敗。`postMessage` 等の外部由来入力は送信元 origin の検証が呼び出し側の責務
- Migration (v0.48 → v0.62): 旧 `Runtime`・`Runtime::rerender`・`stagger_index::sync_stagger_index`・`list_presence::{capture_before, play_exit_after, strip_selector, STRIPPED_ATTRS}`・`shared_layout::{capture_before, play_after, play_after_excluding}`・`render_component_html`・`dispatch_and_render_headless`・`wire_pin_input_component` を削除。`message_scroller` は `data-bind-list` ではなく `message_scroller::LIST_ATTR`（`data-message-list`）を見る
- 公式ガイドが引用するイシュー番号は本ページでは省略
- 出典: 公式 docs `guides/wasm-full-features`。機械可読な一次情報は `crates/wasm-full/src/lib.rs` クレート doc と `crates/wasm-full/Cargo.toml` の `[features]`（git SHA `0f24e2454`の `Fandhe-AI/fandhe-frontend` リポジトリ内パス。公開 crate には含まれない）。設計記録 `docs/design/wasm-full-feature-gating-evaluation.md`・`docs/design/wasm-full-architecture.md` も同リポジトリの GitHub パス（非公開参照のため本スキルには未収録）

## Related

- [CSR ランタイム移行ガイド](./csr-runtime-migration.md)
- [OwnedRuntime API](../api/owned-runtime-api.md)
- [コンポーネント記述ガイド](./component-authoring.md)
- [アニメーション機能ガイド](./animation.md)
- [fandhe-animation / fandhe-frontend-animation API ガイド](./animation-core.md)
- [pre-styled-ui motion feature ガイド](./pre-styled-ui-motion-feature.md)
- [View Transitions](./view-transitions.md)
