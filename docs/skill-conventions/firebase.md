# `firebase-*` の規約

対象スキルを作成・更新・レビューする前に読むこと。常時ロードされない。索引は [README.md](./README.md)。

- `firebase-*` ファミリー（4 スキル）は `firebase.google.com/docs` を製品で分けて収録する: `firebase-auth-ai`（Authentication / App Check / AI Logic / Extensions の利用・開発・公開・移行。Extensions は 2027-03-31 に終了）・`firebase-data`（Cloud Firestore / Realtime Database / Cloud Storage / SQL Connect / Security Rules）・`firebase-hosting-functions`（Cloud Functions 2nd gen / Hosting / App Hosting / Emulator Suite / Firebase CLI / プロジェクト管理 / SDK の導入）・`firebase-engage`（Cloud Messaging / Remote Config / Crashlytics / Analytics / Performance Monitoring / App Distribution / A/B Testing / In-App Messaging / Test Lab / AdMob 連携）
- 対象は Web（JavaScript / TypeScript）・Node.js・言語に依存しない内容。Apple / Android / Flutter / Unity / C++ と、Node.js 以外のサーバー言語のコード例は原則として転記しない（例外と詳細は各 SKILL.md の対象外の節）
- 公式ページにタグが無いため、取得日 2026-12-23 と SDK の版（`firebase` 13.5.1 / `firebase-admin` 14.7.0 / `firebase-functions` 7.4.1 / `firebase-tools` 16.0.1）で pin する
- Google Cloud 側の設定・運用は `gcp-*`（Firestore のサーバー側は `gcp-databases-nosql`、バケットは `gcp-storage`、Cloud Run functions は `gcp-run`、Identity Platform は `gcp-security`）、Gemini API の直接利用は `google-gemini-api` の担当

## 原文との照合

- 取得と検索には `.md.txt` を使えるが、表の見出しなどが崩れる。「公式が誤り」「公式に無い」と書くときは、表示用 HTML（`?hl=en`）の逐語引用を必須にする
- 指摘だけでなく、直し案の文も原文で確かめてから適用する
- SDK やプロバイダーの挙動は、ページが固定している版で確かめる
- 原文と同じ文を機械的に除いて照合するとき、表は行単位で一致を見る
- 要約した説明文は、執筆に関わっていない確認役が原文と照合する（`firebase-data` では 1,727 文中 21 件の誤りが見つかった）
