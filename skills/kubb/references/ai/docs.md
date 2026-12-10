# AI アシスタントに Kubb のドキュメントを渡す

Context7 または `llms.txt` / `llms-full.txt` で AI アシスタントに最新の Kubb ドキュメントを読ませ、v5 向けの正しい `kubb.config.ts` を書かせる。

## Signature / Usage

| Option | Works with | Context it loads |
| --- | --- | --- |
| Context7 | Context7 MCP サーバーまたは skill を持つアシスタント | プロンプトに一致するページ |
| `llms.txt` | URL または貼り付けテキストを読むアシスタント | 索引、または全ドキュメントを 1 ファイル |

### Context7

Context7 は Kubb のドキュメントをライブラリ ID `/kubb-labs/kubb` で索引化している。セットアップでアシスタントを選ぶ。

```shell
npx ctx7 setup
```

MCP で Context7 を接続するか、ドキュメント用 skill をインストールする（選択による）。プロンプトに `use context7` を含める。ライブラリ ID でライブラリ検索を省略できる。

```text
Create a kubb.config.ts that generates TypeScript types, a Fetch client, and React Query hooks
from ./petStore.yaml. Use Context7 library /kubb-labs/kubb.
```

### llms.txt

| File | Holds |
| --- | --- |
| `https://kubb.dev/llms.txt` | ページごとに 1 行説明を付けた目次 |
| `https://kubb.dev/llms-full.txt` | 全ドキュメントを 1 ファイルにしたもの |

網羅したいときは full ファイルを使う。

```text
Read https://kubb.dev/llms-full.txt and answer questions about Kubb.
```

コンテキストが小さいときは索引を使い、アシスタントに必要なページを取得させる。

```text
Use https://kubb.dev/llms.txt to find relevant pages, then read them.
```

## Notes

- アシスタントの指示に、Kubb に関する質問すべてで Context7 を使うルールを足すとよい。
- Migration (5.20 → 5.40): 旧 `ai/context7` と `ai/llmstxt` を 1 ページに統合した。表・プロンプトの内容は同じ（[context7.md](./context7.md) / [llmstxt.md](./llmstxt.md) は旧パスの記録として残す）。
- Source: https://kubb.dev/docs/5.x/ai/docs （kubb@5.40.0 の docs/5.x/ai/docs.md、取得日 2026-12-10）

## Related

- [context7.md](./context7.md)
- [llmstxt.md](./llmstxt.md)
- [studio.md](./studio.md)
