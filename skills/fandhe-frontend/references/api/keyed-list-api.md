# keyed 一覧の上限とエラー

`fandhe-frontend-core::keyed` に残る、keyed 一覧の上限定数と `KeyedListError`。一覧の差分適用は `fandhe-frontend-wasm-client` の `TemplateList` か、`fandhe-frontend-wasm-full` の `OwnedRuntime`（`Region::List` / `Region::NestedList`）が担う。

## Signature / Usage

```rust
// fandhe-frontend-core::keyed
pub const MAX_KEYED_LIST_ITEMS: usize = 65_536;
pub const MAX_KEYED_LIST_KEY_BYTES: usize = 4_194_304;

#[non_exhaustive]
#[derive(Debug, Clone, PartialEq, Eq)]
pub enum KeyedListError {
    TooManyItems { count: usize },
    KeyBytesExceeded { total_bytes: usize },
    EmptyKey { index: usize },
    DuplicateKey { first_index: usize, duplicate_index: usize },
}
```

```rust
// fandhe-frontend-wasm-client（wasm32 のみ）の公開型
// ParsedTemplate / TemplateInstance / TemplateList / TemplateListError { Key(KeyedListError), Dom(JsValue) }
// KeyList (len / is_empty / get / iter / to_vec) / KeyListIter / RowRecord
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `MAX_KEYED_LIST_ITEMS` | const | 1 一覧の最大件数（`65_536`） |
| `MAX_KEYED_LIST_KEY_BYTES` | const | 1 一覧のキー文字列の合計バイト上限（`4_194_304`） |
| `KeyedListError::TooManyItems` / `KeyBytesExceeded` | variant | 件数 / キー総バイトの上限超過 |
| `KeyedListError::EmptyKey` / `DuplicateKey` | variant | 空キー / 重複キー（いずれも添字のみを持ち、キー値は含まない） |
| `TemplateList` | struct | `new(container, parsed)` / `from_adopted` / `check_keys` / `keys()`（`&KeyList`）/ `rows` / `len` / `is_empty` / `clear` / `update` / `update_batched` |

## Notes

- `Display` のメッセージは固定文言と添字・件数のみ
- Migration (v0.4 → v0.8): `keyed_list` / `KeyedOp` / `diff_keys` / `diff_keyed_items` / `keyed::template`（`ItemTemplate` / `derive_item_template` / `text_values`）/ `BIND_LIST_ATTR` / `KEY_ATTR` は削除。上限は `4_096` / `262_144` から `65_536` / `4_194_304` へ変更。variant `ReservedAttr` / `KeyHashCollision` は削除
- Migration (wasm-client v0.6 → v0.15): `keyed_diff` / `keyed_dom` / `apply_keyed_list` / `apply_keyed_list_with_previous` は削除。0.14.0 で `TemplateList::keys()` の戻り値は `&[String]` から `&KeyList` へ変更
- 公式 docs の API Reference 索引には対応ページが無い（crate ソース由来）
- Source: https://docs.rs/fandhe-frontend-core/0.8.1/fandhe_frontend_core/keyed/index.html （`src/keyed.rs`、git SHA `0f1c59706`、wasm-client 0.15.4、取得 2026-12-22）

## Related

- [テンプレート API](./template-api.md)
- [OwnedRuntime API](./owned-runtime-api.md)
