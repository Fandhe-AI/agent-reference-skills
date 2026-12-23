---
name: firebase-auth-ai
description: >
  Firebase Authentication/App Check/AI Logic/Gemini/Extensions。Web/Node Admin SDK。getAI、構造化出力、prompt template、Live API、enforceAppCheck、signInWithPopup/Redirect、onAuthStateChanged、verifyIdToken・失効、createCustomToken、custom claims、session cookie、blocking functions、beforeUserCreated、TOTP/SMS MFA、電話・メールリンク・パスワード・匿名認証、OIDC/SAML、FirebaseUI、Google/GitHub/Yahoo/Facebookログイン、ユーザー管理・インポート、永続化、service worker
user-invocable: false
---

# Firebase Authentication / App Check / AI Logic / Extensions（firebase-auth-ai）

Firebase の認証・AI 系スキル。収録は Authentication（`references/auth/`）、App Check（`references/app-check/`）、AI Logic（`references/ai-logic/`）、Extensions（`references/extensions/`。導入、管理、開発・公開、公式拡張、移行）。Extensions は非推奨で 2027-03-31 に終了するので、新規には使わず Cloud Functions / function kit を選ぶ。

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
      models.md / locations.md / pricing.md / quotas.md
      monitoring.md / cloud-audit-logs.md / production-checklist.md / security-checklist.md / auth-mode.md
      pre-and-post-request-scripts.md   リクエスト前後のサーバー側スクリプト（Preview）
      app-check.md / error-codes.md / chat.md / function-calling.md / input-file-requirements.md
      generate-text.md / generate-structured-output.md / generate-images-gemini.md
      control-content-gen.md / model-parameters.md / safety-settings.md / system-instructions.md / thinking.md
      count-tokens.md / context-caching.md
      url-context.md / code-execution.md / grounding-google-search.md / grounding-google-maps.md
      server-prompt-templates-*.md   サーバー側のプロンプトテンプレート（Preview）
      solutions-*.md / change-model-name-remotely.md   Remote Config・Cloud Storage との連携
      analyze-images.md / analyze-audio.md / analyze-documents.md / analyze-video.md / generate-audio.md / generate-speech.md
      hybrid.md / hybrid-web-get-started.md / hybrid-web-generate-structured-output.md / hybrid-web-configuration-options.md
      live-api.md / live-api-*.md
      imagen-models-migration.md / migrate-from-google-ai-client-sdks.md / migrate-from-preview.md
    extensions/
      README.md
      overview.md / install-extensions.md / manage-installed-extensions.md / manifest.md
      overview-use-extensions.md / permissions-granted-to-extension.md
      faq-and-troubleshooting.md / migration-best-practices.md / users-migrate*.md / publishers-migrate.md   終了の告知と function kit への移行
      official-*.md                  公式拡張（Delete User Data、Bundle Builder、Trigger Email）
      publishers*.md                 拡張機能の開発・公開
  samples/                           README.md と、ログイン・session cookie・AI Logic の実例
  scripts/                           README.md と、導入・認証・Extensions の CLI コマンド
```

## 探索手順

1. 下のマッピング表でタスクに当たるページを選ぶ
2. 当たらなければ `references/auth/README.md`、`references/app-check/README.md`、`references/ai-logic/README.md`、`references/extensions/README.md` の索引から選ぶ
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
| 対応モデル・モデル名・停止日・ロケーション | ai-logic | references/ai-logic/README.md（models、locations） |
| 料金・割り当て・ユーザーごとの上限 | ai-logic | references/ai-logic/README.md（pricing、quotas） |
| 監視・監査ログ・本番前の確認 | ai-logic | references/ai-logic/README.md（monitoring、cloud-audit-logs、production-checklist） |
| テキスト生成・ストリーミング | ai-logic | references/ai-logic/README.md（generate-text） |
| JSON / enum の構造化出力 | ai-logic | references/ai-logic/README.md（generate-structured-output） |
| 画像の生成・編集（Nano Banana） | ai-logic | references/ai-logic/README.md（generate-images-gemini） |
| 生成パラメーター・安全設定・システム指示・thinking | ai-logic | references/ai-logic/README.md（control-content-gen、model-parameters、safety-settings、system-instructions、thinking） |
| トークン数・コスト・コンテキストキャッシュ | ai-logic | references/ai-logic/README.md（count-tokens、context-caching） |
| URL / Google 検索 / Google Maps / コード実行のツール | ai-logic | references/ai-logic/README.md（url-context、grounding-google-search、grounding-google-maps、code-execution） |
| 音声合成（TTS） | ai-logic | references/ai-logic/README.md（generate-speech） |
| プロンプトをサーバーに置く | ai-logic | references/ai-logic/README.md（server-prompt-templates-get-started、server-prompt-templates-manage-templates、server-prompt-templates-advanced-workflows） |
| テンプレートの構文・チャット・版の切り替え・強制 | ai-logic | references/ai-logic/README.md（server-prompt-templates-syntax-and-examples、server-prompt-templates-multi-turn-interactions、server-prompt-templates-versioning-with-remote-config、server-prompt-templates-template-only-mode、server-prompt-templates-best-practices-and-considerations） |
| モデル名や設定をリリースなしで変える（Remote Config） | ai-logic | references/ai-logic/README.md（change-model-name-remotely、solutions-overview、solutions-remote-config） |
| AI Logic の FAQ（レート制限、モデル停止、API key） | ai-logic | references/ai-logic/README.md（faq-and-troubleshooting-1、faq-and-troubleshooting-2） |
| AI Logic の保護（App Check、replay protection、ログイン必須化） | ai-logic | references/ai-logic/README.md（app-check、security-checklist、auth-mode） |
| リクエスト前後の検査・記録（`beforeGenerateContent`） | ai-logic | references/ai-logic/README.md（pre-and-post-request-scripts） |
| AI Logic のチャット・ストリーミング | ai-logic | references/ai-logic/README.md（chat） |
| 画像 / 音声 / 動画 / PDF の解析 | ai-logic | references/ai-logic/README.md（analyze-images、analyze-audio、analyze-video、analyze-documents） |
| 入力ファイルの形式と上限・`gs://` URL | ai-logic | references/ai-logic/README.md（input-file-requirements、solutions-cloud-storage） |
| function calling | ai-logic | references/ai-logic/README.md（function-calling） |
| Live API・音声対話・制限 | ai-logic | references/ai-logic/README.md（live-api、live-api-capabilities、live-api-configuration、live-api-sessions、live-api-limits-and-specs、generate-audio） |
| ハイブリッド推論・オンデバイス推論 | ai-logic | references/ai-logic/README.md（hybrid、hybrid-web-get-started、hybrid-web-generate-structured-output、hybrid-web-configuration-options） |
| AI Logic のエラー対処 | ai-logic | references/ai-logic/README.md（error-codes） |
| Imagen・旧 Google AI SDK・Vertex AI in Firebase からの移行 | ai-logic | references/ai-logic/README.md（imagen-models-migration、migrate-from-google-ai-client-sdks、migrate-to-latest-sdk、migrate-from-preview） |
| Firebase Extensions の導入・管理・構成の共有（2027-03-31 終了） | extensions | references/extensions/README.md（overview、install-extensions、manage-installed-extensions、manifest、overview-use-extensions、permissions-granted-to-extension） |
| Extensions の終了への対応・function kit への移行 | extensions | references/extensions/README.md（faq-and-troubleshooting、migration-best-practices、users-migrate、users-migrate-self-created、publishers-migrate） |
| 公式拡張（ユーザーデータ削除、メール送信、Firestore bundle） | extensions | references/extensions/README.md（official-delete-user-data、official-firestore-send-email、official-firestore-send-email-delivery-status、official-firestore-send-email-templates、official-firestore-bundle-builder） |
| 既存の拡張機能の保守（`extension.yaml`、関数、パラメーター、公開） | extensions | references/extensions/README.md（publishers、publishers-get-started、publishers-functions、publishers-parameters、publishers-access、publishers-lifecycle-events、publishers-user-hooks、publishers-user-documentation、publishers-register、publishers-upload-and-publish） |
| 典型的な使い方の実例 | samples | samples/README.md |
| 導入・CLI コマンド | scripts | scripts/README.md |

## 対象外

- iOS / Android / Flutter / Unity / C++ の専用ページと言語タブ
- Java / Python / Go / C# / PHP / Ruby のサンプル

## 他スキルとの使い分け

- `gcp-security`（`identity-platform`）: Identity Platform の製品としての設定・運用。本スキルは Firebase SDK / Admin SDK から使う視点
- `google-gemini-api`: Gemini API を直接呼ぶ視点。本スキルは Firebase AI Logic の Web SDK（`firebase/ai`）から呼ぶ視点

## 出典・ライセンス

- 出典: 各ページの `source` / `Source:` の Firebase 公式ドキュメント（<https://firebase.google.com/docs/auth>、<https://firebase.google.com/docs/app-check>、<https://firebase.google.com/docs/ai-logic>、<https://firebase.google.com/docs/extensions>）
- ライセンス: docs 本文は CC BY 4.0、コードサンプルは Apache 2.0（<https://developers.google.com/site-policies>）
- 改変: 要約・表への整理・対象外言語の除去を行った。公式コードを直した箇所は `Adapted (not in the official docs)` 行と各ページの `## Notes` に記した
