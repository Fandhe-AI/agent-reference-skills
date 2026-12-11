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
- Moved upstream (5.40.0): `ai/context7.md` and `ai/llmstxt.md` were merged into a single page, `ai/docs.md` ("Give an assistant the Kubb docs"). The content is the same, and Context7 is in the `#context7` section (see [docs.md](./docs.md))
- Source: https://kubb.dev/docs/5.x/ai/docs#context7 (kubb@5.40.0, docs/5.x/ai/docs.md, retrieved 2026-12-10; the old path ai/context7 is from kubb@5.20.0)

## Related

- [llmstxt.md](./llmstxt.md)
- [mcp.md](./mcp.md)
