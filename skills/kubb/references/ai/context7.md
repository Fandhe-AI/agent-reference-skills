# Context7

Kubb のドキュメントは [Context7](https://context7.com) にライブラリ ID `/kubb-labs/kubb` で索引化されており、AI アシスタントが最新の Kubb ドキュメントを参照できる。

## セットアップ

対話式セットアップを実行し、使う AI アシスタントを選択する。

```shell
npx ctx7 setup
```

選択したオプションに応じて、Context7 を MCP で接続するか、ドキュメント用スキルをインストールする。

## Kubb ドキュメントの利用

プロンプトに `use context7` を含める。ライブラリの探索を省略したい場合は Kubb のライブラリ ID も添える。

```text
Create a kubb.config.ts that generates TypeScript types, a Fetch client, and React Query hooks
from ./petStore.yaml. Use Context7 library /kubb-labs/kubb.
```

## Notes

- アシスタントの指示にルールを書けば、Kubb に関する質問すべてで Context7 を使わせられる
- Moved upstream (5.40.0): `ai/context7.md` と `ai/llmstxt.md` は 1 ページ `ai/docs.md`（"Give an assistant the Kubb docs"）に統合された。内容は同じで、Context7 は `#context7` 節（[docs.md](./docs.md) 参照）
- Source: https://kubb.dev/docs/5.x/ai/docs#context7 （kubb@5.40.0 の docs/5.x/ai/docs.md、取得日 2026-12-10。旧パス ai/context7 は kubb@5.20.0）

## Related

- [llmstxt.md](./llmstxt.md)
- [mcp.md](./mcp.md)
