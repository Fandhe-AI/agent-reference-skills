# 注意事項の補足

SKILL.md の「注意事項」の補足。API・取得・付け替え・ルート本文に関する注意。

- **棚卸し前に変更内容をユーザーに提示して確認を取る**（Step 2 参照）
- ページネーション: GraphQL の `subIssues` は 100 件・ラベルは 20 件までなので、超える親は `fetch_tree` が REST の `per_page=100&page=N` へ戻して全件取得する（Step 1 のツリー全体取得と検証に適用。`reassign-sub-issue.sh` は対象 issue の `parent_issue_url` を直接参照するため、付け替え判定自体にはページネーションが不要）
- シェルコマンドの変数は必ず `"${var}"` でクォートする（コマンドインジェクション対策）
- **`gh issue create` は `--json` 非対応**。issue URL を stdout に出力するため、`| grep -oE '([0-9]+$)'` で末尾の番号を抽出する
- **sub_issues API（POST / DELETE）の `sub_issue_id` は issue 番号ではなく database id**（GitHub 仕様）。`gh api "repos/{owner}/{repo}/issues/<number>" --jq '.id'` で id を取得してから渡す。番号をそのまま渡すと誤った issue を操作する／404 になる（`reassign-sub-issue.sh` はこれを内部で解決するため、Step 3/4 で手動取得する必要はない）
- 孤児 issue の Phase が判断できない場合は推測せずにユーザーへ確認する（非対話時の扱いは Step 4）
- sub_issues の DELETE API（付け替え時に旧親から外す操作）はパスが単数形 `sub_issue` である点に注意し、操作対象の issue 番号を必ず確認してから実行する
- ツリー更新後は implement-issue-tree が post-order DFS で正しく消化できる構造になっているか確認する
- Step 3 / Step 4 の付け替え処理は `scripts/reassign-sub-issue.sh` を使う。SKILL.md 本文へ素の `gh api` DELETE/POST を書き戻さない（状態変数の受け渡しがコードフェンス境界で壊れるクラスの欠陥に戻るため。詳細は `scripts/reassign-sub-issue.sh` 冒頭コメントを参照）
- Step 8 は `scripts/update-root-body.sh` を使う。`gh issue edit --body` でルート本文全体を書き戻さない（手書きの本文が消えるため。詳細は `scripts/update-root-body.sh` 冒頭コメントを参照）。誤更新時は GitHub の本文編集履歴から復元できる

- Step 7 の分解は owner を sub-issue ごとに判定し、分解元のラベルを複写しない。題名と本文はシェルに評価させず、検証が済むまで `gh` を呼ばない。作成に失敗したらラベル無しで作り直さない

- 同梱スクリプトは `SKILL_DIR` 基準で実行し、作業ディレクトリの 3 レイアウトを探索する形に戻さない（理由は「同梱スクリプトの場所」節を参照）
