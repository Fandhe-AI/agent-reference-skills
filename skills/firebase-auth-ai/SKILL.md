---
name: firebase-auth-ai
description: >
  Firebase Authentication/App Check/AI Logic（Gemini）。Web/Node.js。getAI、構造化出力、prompt template、Live API、enforceAppCheck、signInWithPopup、signInWithRedirect、onAuthStateChanged、verifyIdToken、createCustomToken、custom claims、session cookie、blocking functions、beforeUserCreated、TOTP/SMS MFA、電話・メールリンク・パスワード・匿名認証、OIDC/SAML、FirebaseUI、Google/GitHub/Yahoo/Facebookログイン、ユーザー管理・インポート、ID token失効、永続化、service worker
user-invocable: false
---

# Firebase Authentication / App Check / AI Logic（firebase-auth-ai）

Firebase の認証・AI 系スキル。分割作成の途中で、現在の収録は Authentication（`references/auth/`）、App Check（`references/app-check/`）、AI Logic の主要ページ（`references/ai-logic/`）。AI Logic の残り（モデル一覧、料金・割り当て、ロケーション、音声生成、Google Maps grounding、テンプレートの構文、Live API の設定、監視・本番チェックリストなど）と Extensions は未収録。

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
      overview.md / where-to-start.md / users.md / limits.md
      admin.md / admin-*.md          Admin SDK（トークン、claims、ユーザー管理、セッション、インポート）
      web-*.md                       Web SDK（各ログイン方式、電話番号、MFA、リンク、永続化、拡張機能、React）
      custom-email-handler.md / email-custom-domain.md / customize-auth-emails.md
      extend-with-blocking-functions.md / extend-with-functions.md
      configure-oauth-rest-api.md / configure-providers-cli.md / import-export-users-cli.md
      faq-and-troubleshooting.md
    app-check/
      README.md
      overview.md / cloud-functions.md / monitor-functions-metrics.md / custom-provider.md
      web-*.md                       Web の各プロバイダー、デバッグ、独自バックエンドへの送信
      custom-resource-backend.md / enable-enforcement.md / monitor-metrics.md / recaptcha-keys.md / cloud-audit-logs.md
    ai-logic/
      README.md
      overview.md / get-started.md / migrate-to-latest-sdk.md / faq-and-troubleshooting-*.md
      app-check.md / error-codes.md / chat.md / function-calling.md / input-file-requirements.md
      generate-text.md / generate-structured-output.md / generate-images-gemini.md
      control-content-gen.md / model-parameters.md / safety-settings.md / system-instructions.md / thinking.md
      count-tokens.md / context-caching.md
      url-context.md / code-execution.md / grounding-google-search.md
      server-prompt-templates-*.md   サーバー側のプロンプトテンプレート（Preview）
      solutions-*.md / change-model-name-remotely.md   Remote Config との連携
      analyze-images.md / analyze-audio.md / analyze-documents.md / analyze-video.md / generate-audio.md
      hybrid.md / hybrid-web-get-started.md / hybrid-web-generate-structured-output.md
      live-api.md / live-api-limits-and-specs.md
      imagen-models-migration.md / migrate-from-google-ai-client-sdks.md
```

## 探索手順

1. 下のマッピング表でタスクに当たるページを選ぶ
2. 当たらなければ `references/auth/README.md`、`references/app-check/README.md`、`references/ai-logic/README.md` の索引から選ぶ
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
| パスワード認証・最初の一歩 | auth | references/auth/README.md（web-start、web-password-auth、web-manage-users） |
| 電話番号認証・SMS MFA | auth | references/auth/README.md（web-phone-auth、web-multi-factor） |
| Facebook / Twitter / Microsoft ログイン | auth | references/auth/README.md（web-facebook-login、web-twitter-login、web-microsoft-oauth） |
| OIDC / SAML プロバイダー | auth | references/auth/README.md（web-openid-connect、web-saml） |
| アカウントのリンク・解除 | auth | references/auth/README.md（web-account-linking、users） |
| 独自認証システムとの連携（カスタム認証） | auth | references/auth/README.md（web-custom-auth） |
| Chrome 拡張 | auth | references/auth/README.md（web-chrome-extension） |
| ドロップイン UI（FirebaseUI） | auth | references/auth/README.md（web-firebaseui） |
| React への組み込み | auth | references/auth/README.md（web-get-started-react） |
| バンドルサイズの削減・DOM の無い環境 | auth | references/auth/README.md（web-custom-dependencies） |
| CLI でのプロバイダー設定・インポート / エクスポート | auth | references/auth/README.md（configure-providers-cli、import-export-users-cli） |
| 認証メールの文面・continue URL | auth | references/auth/README.md（customize-auth-emails、web-passing-state-in-email-actions） |
| 上限・クォータ | auth | references/auth/README.md（limits） |
| FAQ・エラー対処 | auth | references/auth/README.md（faq-and-troubleshooting） |
| 作成・削除をきっかけにした非同期処理（`onUserCreated`） | auth | references/auth/README.md（extend-with-functions） |
| App Check の概要・独自プロバイダー | app-check | references/app-check/README.md（overview、custom-provider） |
| App Check の適用とメトリクス（callable functions） | app-check | references/app-check/README.md（cloud-functions、monitor-functions-metrics） |
| App Check の Web 初期化（reCAPTCHA Enterprise / v3 / custom） | app-check | references/app-check/README.md（web-recaptcha-enterprise-provider、web-recaptcha-provider、web-custom-provider） |
| デバッグトークン・localhost・CI | app-check | references/app-check/README.md（web-debug-provider） |
| App Check の適用と指標（Google サービス） | app-check | references/app-check/README.md（enable-enforcement、monitor-metrics） |
| 自前バックエンドの保護・トークン検証 | app-check | references/app-check/README.md（web-custom-resource、custom-resource-backend） |
| reCAPTCHA キーの作成 | app-check | references/app-check/README.md（recaptcha-keys） |
| App Check の監査ログ | app-check | references/app-check/README.md（cloud-audit-logs） |
| AI Logic の概要・最初の一歩・利用規約 | ai-logic | references/ai-logic/README.md（overview、get-started） |
| テキスト生成・ストリーミング | ai-logic | references/ai-logic/README.md（generate-text） |
| JSON / enum の構造化出力 | ai-logic | references/ai-logic/README.md（generate-structured-output） |
| 画像の生成・編集（Nano Banana） | ai-logic | references/ai-logic/README.md（generate-images-gemini） |
| 生成パラメーター・安全設定・システム指示・thinking | ai-logic | references/ai-logic/README.md（control-content-gen、model-parameters、safety-settings、system-instructions、thinking） |
| トークン数・コスト・コンテキストキャッシュ | ai-logic | references/ai-logic/README.md（count-tokens、context-caching） |
| URL / Google 検索 / コード実行のツール | ai-logic | references/ai-logic/README.md（url-context、grounding-google-search、code-execution） |
| プロンプトをサーバーに置く | ai-logic | references/ai-logic/README.md（server-prompt-templates-get-started、server-prompt-templates-manage-templates、server-prompt-templates-advanced-workflows） |
| モデル名や設定をリリースなしで変える（Remote Config） | ai-logic | references/ai-logic/README.md（change-model-name-remotely、solutions-overview、solutions-remote-config） |
| AI Logic の FAQ（レート制限、モデル停止、API key） | ai-logic | references/ai-logic/README.md（faq-and-troubleshooting-1、faq-and-troubleshooting-2） |
| AI Logic の保護（App Check、replay protection） | ai-logic | references/ai-logic/README.md（app-check） |
| AI Logic のチャット・ストリーミング | ai-logic | references/ai-logic/README.md（chat） |
| 画像 / 音声 / 動画 / PDF の解析 | ai-logic | references/ai-logic/README.md（analyze-images、analyze-audio、analyze-video、analyze-documents） |
| 入力ファイルの形式と上限 | ai-logic | references/ai-logic/README.md（input-file-requirements） |
| function calling | ai-logic | references/ai-logic/README.md（function-calling） |
| Live API・音声対話・制限 | ai-logic | references/ai-logic/README.md（live-api、live-api-limits-and-specs、generate-audio） |
| ハイブリッド推論・オンデバイス推論 | ai-logic | references/ai-logic/README.md（hybrid、hybrid-web-get-started、hybrid-web-generate-structured-output） |
| AI Logic のエラー対処 | ai-logic | references/ai-logic/README.md（error-codes） |
| Imagen・旧 Google AI SDK・Vertex AI in Firebase からの移行 | ai-logic | references/ai-logic/README.md（imagen-models-migration、migrate-from-google-ai-client-sdks、migrate-to-latest-sdk） |

## 対象外

- iOS / Android / Flutter / Unity / C++ の専用ページと言語タブ
- Java / Python / Go / C# / PHP / Ruby のサンプル
- `samples/`・`scripts/`（今後追加予定）

## 他スキルとの使い分け

- `gcp-security`（`identity-platform`）: Identity Platform の製品としての設定・運用。本スキルは Firebase SDK / Admin SDK から使う視点
- `google-gemini-api`: Gemini API を直接呼ぶ視点。本スキルは Firebase AI Logic の Web SDK（`firebase/ai`）から呼ぶ視点

## 出典・ライセンス

- 出典: 各ページの `source` / `Source:` の Firebase 公式ドキュメント（<https://firebase.google.com/docs/auth>、<https://firebase.google.com/docs/app-check>、<https://firebase.google.com/docs/ai-logic>）
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（<https://developers.google.com/site-policies>）
- 改変: 要約・表への整理・対象外言語の除去を行った。公式コードを直した箇所は `Adapted (not in the official docs)` 行と各ページの `## Notes` に記した
