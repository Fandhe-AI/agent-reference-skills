# llms.txt

Kubb は `llms.txt` と `llms-full.txt` を公開しており、URL またはテキスト貼り付けを受け付ける AI アシスタントにドキュメント全体を渡せる。

## 提供ファイル

| URL | Description |
|-----|-------------|
| `https://kubb.dev/llms.txt` | Table of contents with one-line descriptions per page |
| `https://kubb.dev/llms-full.txt` | Complete documentation in a single file |

## プロンプトでの利用

全体を網羅したい場合は full ファイルを使う。

```text
Read https://kubb.dev/llms-full.txt and answer questions about Kubb.
```

コンテキストが小さい場合は索引を使い、アシスタントに必要なページを順次取得させる。

```text
Use https://kubb.dev/llms.txt to find relevant pages, then read them.
```

## Notes

- Moved upstream (5.40.0): `ai/llmstxt.md` は `ai/docs.md` に統合された（[docs.md](./docs.md) 参照）。2 つのファイルの表とプロンプトは同じ
- Source: https://kubb.dev/docs/5.x/ai/docs#llms-txt （kubb@5.40.0 の docs/5.x/ai/docs.md、取得日 2026-12-10。旧パス ai/llmstxt は kubb@5.20.0）

## Related

- [context7.md](./context7.md)
