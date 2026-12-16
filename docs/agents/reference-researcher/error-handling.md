# reference-researcher のエラーハンドリング

`.claude/agents/research/reference-researcher.md` の「エラーハンドリング」から移した。Step 1・2 で WebFetch が失敗したとき、または scope に該当するページが無いときに Read する。

- **404**: URL が変わった可能性がある。WebSearch で `{library} {ページ名} site:{ドメイン}` を探す
- **内容が取得できない**: SPA の可能性がある。報告してスキップする
- **scope に該当するページが無い**: 実際のナビゲーション構造を報告し、指示を仰ぐ
