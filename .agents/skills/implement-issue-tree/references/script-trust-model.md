# スクリプト実行の信頼モデル

本書は implement-issue-tree スキルの一部。全体は ../SKILL.md 参照。

本書は索引。スクリプトの契約（何を防ぎ、何を防がないか）を主題別のファイルに分けた。**全文を読まない**。下の表で該当するファイルだけを開き、`grep -n '^## '` で節を探す。位置を示す語（「上の」「末尾の」）と節名は分割前の位置関係を指す。

| 読む場面 | ファイル |
|---------|---------|
| 全体像・防ぐこと・防がないこと・lib（`scripts/lib/`）とホスト側の構成の表・関連 | [script-trust-overview.md](script-trust-overview.md) |
| どのスクリプトが何をするか（構成の表のスクリプト本体の行。lib の行は overview） | [script-trust-scripts.md](script-trust-scripts.md) |
| `<!-- iit-exec v1 ... -->` の仕様・対象の段・多層防御（Phase P6） | [script-trust-exec-spec.md](script-trust-exec-spec.md) |
| 観測の限界・イベント購読の副作用と前提・測定値の使い方（`optin-record` の例外）・レビュー履歴の取得・`repo-scan.sh`（外部チェック観測・対象外ラベル） | [script-trust-observe.md](script-trust-observe.md) |
| 衝突ゲート・opt-in 記録ゲート・方針パス・同じ行への指摘の連鎖・fix の指摘への対応の選び方 | [script-trust-observe-gates.md](script-trust-observe-gates.md) |
| base 側の失敗のゲート・monitor の CI 完了待ち（第 8 弾） | [script-trust-monitor-checks.md](script-trust-monitor-checks.md) |
| base 取り込みと push 後確認（第 3 弾・`base-merge.sh`） | [script-trust-base-merge.md](script-trust-base-merge.md) |
| `pr-push.sh` とハッシュ予検査（第 4 弾・`run-verified.sh --verify-only`） | [script-trust-pr-push.md](script-trust-pr-push.md) |
| 状態ファイルの書き込み（第 5 弾・`state.sh`・「従来との差」）と merge-exec の G0（第 6 弾・`merge-gate.sh`） | [script-trust-state-merge-gate.md](script-trust-state-merge-gate.md) |
| worktree の破棄・掃除（第 7 弾・`worktree-remove.sh`・「既知の挙動」。「残る限界」は下の gitlink） | [script-trust-worktree.md](script-trust-worktree.md) |
| Recover の機械手順（第 9 弾・`recover-prep.sh`） | [script-trust-recover.md](script-trust-recover.md) |
| 付属 worktree の中の git の照合（`wr_gitlink_check`・「残る限界」） | [script-trust-worktree-gitlink.md](script-trust-worktree-gitlink.md) |
| プロンプトの取得（`run-verified.sh --prompt`）・ハッシュ埋め込みと鮮度・運用 | [script-trust-prompt.md](script-trust-prompt.md) |
| ツリー取得（`fetch-tree.sh`）・人の作業の結果の判定（`human-result.sh`） | [script-trust-tree-human.md](script-trust-tree-human.md) |
