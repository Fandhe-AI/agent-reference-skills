# kubb search

`kubb search <query>` は Kubb registry から plugin / adapter / parser を探すコマンド。クエリの各単語が id・パッケージ名・表示名・description のいずれかに含まれる必要がある（大文字小文字は区別しない）。

## Signature / Usage

```shell
kubb search react query
```

```text
ID                              VERSION  DESCRIPTION
plugin-react-query (installed)  5.14.4   Generates typed TanStack Query helpers for React from your Open…
```

単語を減らすと検索が広がる（例: `kubb search query`）。

## Arguments

| Name | Required | Description |
| --- | --- | --- |
| `<query>` | `true` | 検索する単語。複数語はすべて一致が必要 |

## Columns

| Name | Description |
| --- | --- |
| `ID` | `kubb add` に渡す id。`(installed)` はプロジェクトの `package.json` が既に載せているパッケージ |
| `VERSION` | registry が pin するバージョン |
| `DESCRIPTION` | description の最初の文（64 文字で切る） |

## Environment variables

| Name | Default | Description |
| --- | --- | --- |
| `KUBB_REGISTRY` | `https://kubb.dev/registry` | registry のベース URL。`https://`、または `localhost` / `127.0.0.1` / `[::1]` の `http://` のみ |

## Exit codes

| Code | When |
| --- | --- |
| `0` | 検索が実行された（一致が無くても） |
| `1` | registry が読めない、または `KUBB_REGISTRY` が上記の形式でない |
| `2` | クエリが無い、または未知のフラグ |

## Notes

- 一致は id 順で最大 20 件を表示し、超える場合は `and <n> more. Add a word to narrow the search.` を出す。一致が無いと `No extensions match "<query>". Try one word, such as zod.`
- `(installed)` は [list](./list.md) と同じ規則（カレントフォルダーの `package.json` の dependency）。
- Migration (5.20 → 5.40): `kubb search` は 5.34.0 で追加された（@kubb/cli, #4912）。
- Source: https://kubb.dev/docs/5.x/reference/commands/search （kubb@5.40.0 の docs/5.x/reference/commands/search.md、取得日 2026-12-10）

## Related

- [add](./add.md)
- [list](./list.md)
