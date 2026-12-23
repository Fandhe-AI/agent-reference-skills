---
name: firebase-auth-ai
description: >
  Firebase Authentication（Web JS SDK / Admin Node.js SDK）リファレンス。signInWithPopup、signInWithRedirect、
  onAuthStateChanged、verifyIdToken、createCustomToken、custom claims、session cookie、blocking functions
  （beforeUserCreated）、TOTP MFA。メールリンク認証、匿名認証、Google / GitHub / Yahoo ログイン、
  ユーザー管理とインポート、ID token 失効確認、永続化、service worker。
user-invocable: false
---

# Firebase Authentication（firebase-auth-ai）

Firebase の認証・AI 系スキル。分割作成の途中で、現在の収録は Authentication（`references/auth/`）のみ。App Check、AI Logic、Extensions は未収録。

- 対象: Web（JavaScript / TypeScript、modular API）、Node.js（Admin SDK / Cloud Functions）、言語に依存しない内容
- 版: `firebase` 13.5.1、`firebase-admin` 14.7.0、`firebase-functions` 7.4.1、`firebase-tools` 16.0.1
- 取得日: 2026-12-23（公式 docs にタグが無いため取得日で pin）

## ディレクトリ構成

```text
firebase-auth-ai/
  SKILL.md
  references/
    auth/
      README.md
      overview.md / where-to-start.md
      admin.md / admin-*.md          Admin SDK（トークン、claims、ユーザー管理、セッション、インポート）
      web-*.md                       Web SDK（各ログイン方式、永続化、MFA、service worker）
      custom-email-handler.md / email-custom-domain.md
      extend-with-blocking-functions.md / configure-oauth-rest-api.md
```

## 探索手順

1. 下のマッピング表でタスクに当たるページを選ぶ
2. 当たらなければ `references/auth/README.md` の索引から選ぶ
3. 長いページは `grep -n '^#'` で見出しを出し、必要な節だけ読む

## タスク → ページ

| タスク | カテゴリ | 参照 README / ページ |
| --- | --- | --- |
| 全体像・方式の選び方 | auth | references/auth/README.md（overview、where-to-start） |
| Google / GitHub / Yahoo ログイン | auth | references/auth/README.md（web-google-signin、web-github-auth、web-yahoo-oauth） |
| メールリンク・匿名ログイン | auth | references/auth/README.md（web-email-link-auth、web-anonymous-auth） |
| `signInWithRedirect` が動かない・Cordova | auth | references/auth/README.md（web-redirect-best-practices、web-cordova） |
| 永続化・サーバーへの ID token 受け渡し | auth | references/auth/README.md（web-auth-state-persistence、web-service-worker-sessions） |
| MFA | auth | references/auth/README.md（web-totp-mfa、admin-manage-mfa-users） |
| ID token 検証・失効・session cookie | auth | references/auth/README.md（admin-verify-id-tokens、admin-manage-sessions、admin-manage-cookies） |
| カスタムトークン・custom claims | auth | references/auth/README.md（admin-create-custom-tokens、admin-custom-claims） |
| ユーザー管理・移行 | auth | references/auth/README.md（admin-manage-users、admin-import-users） |
| 登録・ログインの制御（blocking functions） | auth | references/auth/README.md（extend-with-blocking-functions） |
| 認証メールのリンク・ハンドラー・ドメイン | auth | references/auth/README.md（admin-email-action-links、custom-email-handler、email-custom-domain） |
| OAuth プロバイダー設定の API 化 | auth | references/auth/README.md（configure-oauth-rest-api） |
| Admin SDK の概要・エラーコード | auth | references/auth/README.md（admin、admin-errors） |

## 対象外

- iOS / Android / Flutter / Unity / C++ の専用ページと言語タブ
- Java / Python / Go / C# / PHP / Ruby のサンプル
- `samples/`・`scripts/`（今後追加予定）

## 他スキルとの使い分け

- `gcp-security`（`identity-platform`）: Identity Platform の製品としての設定・運用。本スキルは Firebase SDK / Admin SDK から使う視点
- `google-gemini-api`: Gemini Developer API。本スキルの対象外

## 出典・ライセンス

- 出典: 各ページの `source` / `Source:` の Firebase 公式ドキュメント（<https://firebase.google.com/docs/auth>）
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（<https://developers.google.com/site-policies>）
- 改変: 要約・表への整理・対象外言語の除去を行った。公式コードを直した箇所は `Adapted (not in the official docs)` 行と各ページの `## Notes` に記した
