# テストの流し方と変異テスト

本書は implement-issue-tree スキルの一部。全体は ../SKILL.md 参照。

`dev/implement-issue-tree/tests/` のテストを速く確かめ、検査が弱くなっていないことを変異で確かめるための手引き。
テストの本数は多い。全スキルの `dev/*/tests`（テストと開発専用ファイルは配布物 `skills/` の外の `dev/<name>/` にある）を `testing/run-and-mutation.md` の「流し方」の手順で単独に流すと、3685 件・約 118 秒（Node 24・16 コア・2026-10-26 実測）で終わる。

本書は索引。本文は主題別のファイルに分けた。**全文を読まない**。下の表で必要な節のファイルを引き、そのファイルだけを開く（見出しは `grep -n '^#'` で探す）。ファイル内の「上の」「下の」「前述」などの位置を示す語は、同じファイル内の位置を指す。別のファイルの節を指すときは、ファイル名と節名で書いてある。

| 読む場面・主題 | ファイル | 節名・項目 |
|---|---|---|
| テストの流し方・速いテストの書き方・変異テスト（`mutate.mjs`） | [testing/run-and-mutation.md](testing/run-and-mutation.md) | 「流し方」、「速いテストの書き方（…）」、「変異テスト（…）」 |
| opt-in テスト記録ゲート・外部チェック観測（`repo-scan.sh`）・`state.sh verify` の観測のテスト・偽 gh の `gh event listen`・イベント待ちのライブラリと `observe-pr.sh` のイベント待ち | [testing/observation-tests.md](testing/observation-tests.md) | 「opt-in テスト記録ゲートの観測（Issue #603）」、「外部チェック観測と対象外ラベルの取得（…）」、「状態ファイルのハッシュ取得 `state.sh verify`（…）」、「偽 gh の `gh event listen`（…）」、「イベント待ちのライブラリ `observe-event-lib.sh`（…）」、「`observe-pr.sh` のイベント待ち（Issue #1426）」、「`wait-pr-merge.sh`（Issue #1440）」 |
| ツリー取得のテスト・止まった PR の停止と分類のテスト | [testing/tree-fetch-and-stranded.md](testing/tree-fetch-and-stranded.md) | 「ツリー取得（Issue #668）」、「PR を取り残さないための停止と分類」 |
