# 最小埋め込みガイド

既存の静的 HTML ページの `<div>` へコンポーネントを部分的にマウントする手順。SSR 構成と同じ描画関数を共有できる点が特徴で、最小埋め込み構成とフルスタック構成（SSR＋ルーティング）はコンポーネントロジックに一切分岐を持たない同一関数を呼び出す。

## Signature / Usage

```html
<!-- 既存ページに追加するマウントポイント -->
<div id="app-list"></div>

<script type="module">
  import init, { mount_csr } from "./wasm/fandhe_frontend_wasm_client.js";
  async function main() {
    await init();
    mount_csr("app-list");
  }
  main();
</script>
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `mount_csr(root_id: &str)` | function | 指定 ID の要素に `fandhe_frontend_app` のページ関数 → `fandhe_frontend_core::render()` の既定エスケープ済み出力を反映する（`fandhe-frontend-wasm-client` クレートが提供） |
| `fw new <project-name> --template embed` | CLI | 正典テンプレート（`embed.html` + `structure.toml`）を決定的に生成する |

## Notes

- 最小埋め込みは次の 3 要素で成立する: (1) マウントポイントとなる `<div id="...">` を置く、(2) `<script type="module">` から WASM を `init()` し `mount_csr("...")` を呼ぶ、(3) WASM モジュールをビルドしページと同一オリジンで配信する
- ビルドターゲットは `wasm32-unknown-unknown`（`cargo build --target wasm32-unknown-unknown -p fandhe-frontend-wasm-client`）。生成物はページと同一オリジンで配信する
- `mount_csr` が DOM へ反映する内容は `fandhe_frontend_app` のページ関数 → `fandhe_frontend_core::render()` を経由した既定エスケープ済みの HTML のみ。`format!` によるタグ文字列の直接組み立てや、ユーザー入力を直接 `innerHTML` に代入するコードは禁止
- `fandhe_frontend_core::raw_html()` は既定エスケープを迂回する明示的オプトイン API。信頼できない入力を渡してはいけない（フルスタック構成と同一の制約）
- 責務境界: フレームワークが安全性を保証するのはフレームワークが管理する `<div>`（マウントポイント）の内側だけ。埋め込みページの残りの部分（素の HTML・他の `<script>` タグ・CSP 設定等）はフレームワークの管理下になく、ページ作者の責務
- フルスタック構成へ移行する際、呼び出し元が `fandhe-frontend-wasm-client` の `mount_csr` から `fandhe-frontend-server` の SSR/SSG エントリに変わるだけで、コンポーネントの記述（`crates/app/src/lib.rs` 相当）を書き直す必要はない。公式ガイド本文は SSR 側を「axum ハンドラ想定」と記すが、実装（server 0.2.12）では axum は採用されず、`fandhe_frontend_server::ssr::respond` が HTTP レスポンス相当（`SsrResponse`）を返す純関数で、ソケット層は `fandhe-frontend-dist-server` が担う（[fandhe-frontend-server API](../api/server-api.md) 参照）
- `fw new <project-name> --template embed` は `embed.html`（正典テンプレートとバイト一致）と `structure.toml`（`fw gate` が読む静的専用マニフェスト）を生成し、生成直後に `fw gate --project <project-name>` が無編集で PASS する。cargo パッケージを持たない静的単一ファイル構成
- `fandhe-frontend-server` を使わず、既存サーバー（fandhe-backend 等）のハンドラから SSR で HTML を返す場合は、SSR 組み込みガイド（[ssr-embedding](./ssr-embedding.md)）を参照。server クレート自体のエントリは本書の対象外だが、既存サーバーのハンドラから `Document` で SSR する方法は ssr-embedding で扱う（公式ガイド docs/guides/embedding-guide.md、pin SHA 7256504）
- v1 の共通コアはパスマッチングによる基本的なルート解決までを提供する。ネストレイアウト・データローディング・高度なルーティング等は対象外

## Related

- [クイックスタート](../getting-started/quickstart.md)
- [コンポーネント記述ガイド](./component-authoring.md)
