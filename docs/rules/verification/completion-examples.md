# 完了宣言の例

`.claude/rules/verification.md` から移したもの（参照先のパスはリポジトリのルートからの表記に直した）。

証拠を明示して宣言する。例:

```
検証結果: `npm test` を実行。全22件パス、失敗0件（終了コード0）。
```

```
検証結果: `cargo test` を実行。test result: ok. 18 passed; 0 failed。
```

## 関連ルール

- `.claude/rules/debugging.md` — 修正前の根本原因調査規約
- `.claude/rules/security.md` — セキュリティ観点での完了条件
- `.claude/rules/conventional-commits.md` — コミット前の品質確認
