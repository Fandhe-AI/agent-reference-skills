---
description: スキル・Agent のセキュリティチェックリスト。OWASP Top 10・ハードコード秘密情報・コマンドインジェクション等を定義し、問題発見時はマージ/PR をブロックする。security-auditor Agent が本ファイルを基準とする。
applies_to: create-pr, implement-issue, implement-review, implement-review-pr, security-auditor
---

# セキュリティチェックリスト

## OWASP Top 10 観点

A01 `gh` / `git` の認証・権限スコープ／A02 トークン・パスワードの平文ログ・コミット／A03 シェルへの外部入力のクォート・エスケープ／A04 最小権限（Agent の tools リスト等）／A05 デフォルト認証情報・デバッグ出力の残留／A06 外部スクリプトの無検証実行／A07 `gh auth` の状態確認・トークン期限／A08 スクリプト・設定ファイルの改ざん検知／A09 エラー・失敗の報告／A10 SSRF（`WebFetch` のドメイン制限・外部 URL の検証）。各観点の確認文は `docs/rules/security/owasp-table.md`。

## ハードコード秘密情報

チェック対象:

- `.env`・`.env.local`・`*.env` ファイルのコミット混入
- `GITHUB_TOKEN`・`GH_TOKEN`・API キーの直書き
- パスワード・秘密鍵の変数への代入（`password=`・`secret=`・`token=` 等）
- 認証情報を埋め込んだ接続文字列（`scheme://user:pass@host`）・JWT
- 構造化ファイル（`config.yml`・`settings.json`・`*.tf`・k8s manifest 等）に直接書かれた実値

検出は `create-commit` Step 2 と同じ ERE で、追加行だけを対象にする。**マッチ行は出力せず `grep -c` の件数と終了コードだけで判定し、終了コード 2 以上は「検出なし」ではなく検査失敗として中止する（fail-closed）。** 検出側・除外側を既知サンプルで自己テストしてから本検査を走らせる。コマンド全文・除外パターン・自己テストの期待値は `docs/rules/security/secret-detection.md`。

**パターン照合は網羅的な検出ではない。** 任意の変数名に代入された認証情報、値の形式に規則性が
無い自社発行トークン、除外パターンに偶然一致する実値は原理的に拾えない。したがって
**パターンが何も検出しなかった場合でも、staged 差分の追加行を秘密情報の観点で目視レビューする**
（手順の詳細は `.agents/skills/create-commit/SKILL.md` の Step 2 (b)）。

GitHub の secret scanning / push protection を有効化している場合、それは push 時点の**追加の**
防御線であり、この手順の代替にはならない（ローカルコミット時点では働かない）。

発見した場合は**コミット・PR 作成を中止**し、ユーザーに警告する。

## コマンドインジェクション

`gh`・`git`・シェルコマンドへ外部入力を渡す場合:

- 変数は `"${var}"` でクォートする
- ユーザー入力をそのままコマンドに展開しない
- HEREDOC（`<<'EOF'`）でシングルクォートをエスケープなしに使用する

悪い例（未クォート展開・`bash -c` での文字列組み立て）・良い例（HEREDOC）と、クォート済み展開の注記は `docs/rules/security/command-injection-examples.md`。

## SSRF（Server-Side Request Forgery）

`WebFetch` ツールを使用する場合:

- 許可ドメインを明示する（例: `github.com`・`docs.github.com`）
- ユーザー入力の URL をそのまま `WebFetch` に渡さない
- 内部ネットワーク・特殊用途アドレス（RFC 1918・loopback・link-local・IPv6 ULA・クラウドメタデータ）へのアクセスを禁止する。一覧は `docs/rules/security/ssrf-denylist.md`
- 上記の拒否はホスト名の字面だけでなく、**名前解決後の IP とリダイレクト先の URL** にも同じ基準で適用する（DNS リバインディング・リダイレクト経由の迂回を防ぐ）

## フック回避禁止

```bash
git commit --no-verify   # 禁止
git push --no-verify     # 禁止
```

pre-commit フックはセキュリティ・品質ゲートの役割を担うため、**いかなる理由があっても迂回しない**。フックが失敗した場合は原因を調査・修正してから再実行する（詳細は `./conventional-commits.md`）。

## 問題発見時のアクション

| 重大度 | アクション |
|--------|-----------|
| 高（秘密情報露出・インジェクション） | 処理を即座に中止。ユーザーに警告して修正を要求 |
| 中（設定ミス・権限過剰） | ユーザーに警告。修正確認後に再試行 |
| 低（ログ不足・改善提案） | レポートに記載して続行 |

セキュリティ問題が**未解決**の場合、PR 作成・マージをブロックする。
