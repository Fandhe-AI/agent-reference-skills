---
name: expo
description: >
  Expo (React Native フレームワーク, Expo SDK 58 / EAS) のリファレンス。
  Expo Observe / Simulators, Expo Router (file-based routing, expo-server, data loaders, +api.ts),
  app.json / app.config, config plugins, Expo Modules API, expo-* SDK, Expo UI, EAS Build / Update / Submit / Workflows,
  eas.json, expo-updates (OTA), CNG / prebuild, Expo CLI (npx expo), development build (dev-client), expo-notifications push。
user-invocable: false
---

# Expo

Expo SDK 58 と EAS のリファレンススキル。references は公式ドキュメント英語原文の蒸留、samples は公式チュートリアル・ガイド由来の実例、scripts は CLI コマンド集。

## 対象バージョン

- Expo SDK 58（npm `expo` latest 58.1.5、2026-12-22 公開。2026-12-23 に `npm view expo dist-tags` で `latest` = 58.1.5、`next` = 59.0.7 を確認）。公開済み tarball（expo 58.1.5）の `bundledNativeModules.json` と `package.json` 基準で expo-router ~58.1.2 / @expo/cli ^58.1.27 / expo-updates ~58.0.25 / expo-notifications ~58.1.12 / expo-file-system ~58.0.18 / expo-media-library ~58.0.15 / @expo/ui ~58.2.1 / expo-server ~58.1.2 / React Native 0.88.2 / React 19.3.0
- SDK / config ページは URL `/versions/v58.0.0/` で pin（本文は `/versions/latest/` と同一、camera で差分確認済み）
- バージョン無し URL のガイドページ（router / eas / build / eas-update / modules / config-plugins）は取得日 2026-10-17 で pin。2026-12-10 の更新で内容が変わっていたページ（45 ページ）は `expo/expo` の `main` の commit `baaa7e6` の docs（live の `docs.expo.dev/<path>.md` と一致を確認）で再照合し、各 Notes の Source に `at main commit baaa7e6 (retrieved 2026-12-10)` と併記した。それ以外のページは `expo@58.0.25` タグの docs と main で差分なし（`diff -rq` で確認）のため Source は tag 併記のまま。各ソースに `modificationDate` frontmatter あり
- eas-cli 28.5.0（Expo SDK とは別バージョニング、npm latest 2026-12-16 公開。2026-12-23 に公開版の tarball と CHANGELOG で確認。28.0.0 の破壊的変更は `eas whoami` / `eas account:view` が `--json` / `--non-interactive` を持ち、未知のフラグと余分な引数を拒否すること。25.0.0 → 27.x の破壊的変更は 27.0.0 の「失敗理由を stderr へ出力」と 26.0.0 の内部 artifact 型の削除。コマンド一覧は 28.5.0 の公開物と照合し、28.2.0 に無かった `eas integrations:github:*` は収録済み）
- GitHub 照合ソースは https://github.com/expo/expo/tree/6c77f1637604607146dc59a8d66f205afff6d116/docs/pages（`main` の commit pin、2026-12-23 取得。`troubleshooting/windows-long-paths.mdx` だけは 2026-12-26 に commit `01bd5f1` で再照合し、raw パスは `raw.githubusercontent.com/expo/expo/01bd5f1a1a9c20803368dca50005d3f04d150e95/docs/pages/troubleshooting/windows-long-paths.mdx`。ほかのページの raw パスは `raw.githubusercontent.com/expo/expo/6c77f1637604607146dc59a8d66f205afff6d116/docs/pages/**.mdx`）。2026-12-23 の更新で再照合していないページと、SDK 59 前提の書き換えを取り込まなかった `samples/module-native-settings.md` の Source は旧 pin（`baaa7e6403dbaf70c57329d5afe3a91f4536fa8b` または `expo@58.0.25`、commit `4697afa4df85f0f908016c415c084fa667ad747a`）のまま。注意: タグ `expo@58.1.2`（commit `51c3769f`）の docs は release ブランチ由来で、当時の 58.0.25 タグ（main 由来）や live サイトより古かった（"EAS Build" 表記への巻き戻り、Expo UI ・ SDK ページの記述欠落）ため本文の根拠にしない。main は docs が公開パッケージより先行するため、型・同梱ファイル・CLI のオプションは公開 tarball で確認し、食い違いは各ページの Notes に記録した
- npm 版: https://www.npmjs.com/package/expo/v/58.1.5
- 監視対象（対象外）: npm `expo` の `next` dist-tag は 59.x（latest ではない）。`latest` が 59.x になった時点で `/update-skill expo check`。`eas-cli` の次の major（29.0.0）も同様。Expo Modules API 2.0（beta、SDK 59 以降）は `references/modules-api-v2/` と `samples/module-native-settings-v2.md` に収録（このスキルの対象は SDK 58 のまま）。その他の SDK 59 前提の記述は未収録
- Modules API 2.0 / Observe / Simulators のページは `main` の commit `6c77f16`（2026-12-23 取得）が根拠。SDK 58 の公開版（`expo-observe` 58.1.2、`expo-modules-cli` 0.5.0）に無い機能は各ページの Notes に版を記した。Simulators は公式 docs が `preview/eas-simulator/` から `eas/simulators/` へ移設済み（`_redirects`）
- 未収録: `preview/agent-sessions/`・Agentic workflows・Expo Hosting の個別ページ・AI エージェント向けプロンプト（`<AgentPrompt>`）・SDK ページ `versions/v58.0.0/sdk/observe`。公式は EAS Build / Update / Hosting を Expo Build / Update / Hosting に改称済みで、更新したページは新名称に追従（`eas` コマンド名・`EAS_*` 環境変数は不変）
- canary / next dist-tag と v55〜v57 のバージョン別ドキュメントは対象外

## ディレクトリ構成

```text
skills/expo/
  SKILL.md
  references/
    router/                    # Expo Router 基礎（22 ページ）
      README.md
      introduction.md
      core-concepts.md
      navigation.md
      stack.md
      tabs.md
      native-tabs.md
      authentication.md
      protected-routes.md
      ...
    router-reference/          # Router API・移行・型付きルート
      README.md
      router-api.md
      router-link.md
      router-stack.md
      router-native-tabs.md
      typed-routes.md
      url-parameters.md
      migrate-sdk-57-to-58.md
      ...
    router-web/                # Web・サーバー・API Routes・DOM components
      README.md
      web.md
      server.md
      api-routes.md
      server-runtime.md
      middleware.md
      data-loaders.md
      static-rendering.md
      server-rendering.md
      dom-components.md
      ...
    configuration/             # app config・config plugins・Metro・Babel
      README.md
      app-config.md
      config-plugins.md
      mods.md
      metro-config.md
      environment-variables.md
      new-architecture.md
      ...
    workflow/                  # 開発ワークフロー・Expo CLI・CNG・dev build
      README.md
      workflow-overview.md
      expo-cli.md
      continuous-native-generation.md
      development-builds.md
      upgrading-expo-sdk.md
      ...
    modules-api/               # Expo Modules API（Swift / Kotlin）
      README.md
      overview.md
      get-started.md
      module-api.md
      module-config.md
      autolinking.md
      ...
    modules-api-v2/            # Expo Modules API 2.0（beta、SDK 59+）
      README.md
      overview.md
      modules.md
      migrate-from-v1.md
      ...
    sdk-app/                   # アプリ基盤系 SDK（Constants・Linking・Font 等）
      README.md
      expo.md
      constants.md
      linking.md
      securestore.md
      splash-screen.md
      ...
    sdk-device-data/           # デバイス・データ系 SDK（Location・SQLite・FileSystem 等）
      README.md
      filesystem.md
      sqlite.md
      location.md
      auth-session.md
      ...
    sdk-media-ui/              # メディア・UI 系 SDK（Camera・Image・Video・Expo UI 等）
      README.md
      camera.md
      image.md
      video.md
      audio.md
      expo-ui.md
      ...
    notifications/             # expo-notifications・push・background task
      README.md
      notifications.md
      push-overview.md
      push-notifications-setup.md
      sending-notifications.md
      ...
    eas-build/                 # EAS Build・eas.json・credentials
      README.md
      build-introduction.md
      eas-json.md
      app-credentials.md
      internal-distribution.md
      ...
    eas-update/                # EAS Update・expo-updates・runtime version
      README.md
      introduction.md
      updates.md
      runtime-versions.md
      rollbacks.md
      ...
    eas-submit-workflows/      # EAS Submit・Metadata・環境変数・Workflows
      README.md
      eas-cli.md
      submit-ios.md
      submit-android.md
      workflows-syntax.md
      workflows-pre-packaged-jobs.md
      ...
    eas-observe/               # Expo Observe（性能監視・エラー・トレース）
      README.md
      get-started.md
      eas-cli.md
      configuration.md
      ...
    eas-simulators/            # Expo Simulators（クラウドの Android / iOS シミュレーター）
      README.md
      get-started.md
      cli.md
      security.md
      ...
  samples/
    README.md
    eas-development-build-setup.md
    eas-production-build-submit.md
    workflow-pr-preview-update.md
    module-native-settings.md
    module-native-settings-v2.md
    jest-expo-unit-testing.md
    tutorial-image-picker.md
    ...
  scripts/
    README.md
    install.md
    expo-cli.md
    eas-cli.md
    create-expo-module.md
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する:

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの `references/{category}/README.md` を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する
4. 使い方の実例は `samples/README.md`、コマンドは `scripts/README.md` を引く

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| ファイルベースルーティング・レイアウト・ナビゲーション・認証ルートを理解したい | router | [references/router/README.md](references/router/README.md) |
| Stack / Tabs / NativeTabs / Drawer / Modal を構成したい | router | [references/router/README.md](references/router/README.md) |
| Link / useRouter / Stack 等の API・型付きルート・URL パラメータを調べたい | router-reference | [references/router-reference/README.md](references/router-reference/README.md) |
| React Navigation や SDK 57 からの移行・テスト・リダイレクトを知りたい | router-reference | [references/router-reference/README.md](references/router-reference/README.md) |
| Web 出力・SSR・静的レンダリング・サーバー実行基盤を設定したい | router-web | [references/router-web/README.md](references/router-web/README.md) |
| API Routes・サーバーランタイム・サーバーミドルウェア・データローダー・DOM components を使いたい | router-web | [references/router-web/README.md](references/router-web/README.md) |
| app.json / app.config・環境変数・Metro・Babel・TypeScript を設定したい | configuration | [references/configuration/README.md](references/configuration/README.md) |
| config plugin・mods を作りたい、モノレポ・New Architecture・React Compiler を設定したい | configuration | [references/configuration/README.md](references/configuration/README.md) |
| 開発フロー・Expo CLI・CNG / prebuild・development build・SDK アップグレードを知りたい | workflow | [references/workflow/README.md](references/workflow/README.md) |
| Swift / Kotlin でネイティブモジュールを書きたい (Expo Modules API) | modules-api | [references/modules-api/README.md](references/modules-api/README.md) |
| 既存ライブラリへの Expo Modules API 統合・autolinking・モック化を知りたい | modules-api | [references/modules-api/README.md](references/modules-api/README.md) |
| Modules API 2.0 (beta, SDK 59+) の `@ExpoModule` / `@JS`・型生成・1.0 からの移行を知りたい | modules-api-v2 | [references/modules-api-v2/README.md](references/modules-api-v2/README.md) |
| Constants / Linking / Font / SecureStore / SplashScreen / StatusBar を使いたい | sdk-app | [references/sdk-app/README.md](references/sdk-app/README.md) |
| deep link・Universal Links・App Links を設定したい | sdk-app | [references/sdk-app/README.md](references/sdk-app/README.md) |
| FileSystem / SQLite / Location / Contacts / Calendar / Sensors を使いたい | sdk-device-data | [references/sdk-device-data/README.md](references/sdk-device-data/README.md) |
| 認証 (AuthSession / AppleAuthentication / LocalAuthentication)・Clipboard・Sharing を使いたい | sdk-device-data | [references/sdk-device-data/README.md](references/sdk-device-data/README.md) |
| Camera / Image / ImagePicker / Video / Audio / MediaLibrary を使いたい | sdk-media-ui | [references/sdk-media-ui/README.md](references/sdk-media-ui/README.md) |
| Expo UI・BlurView・LinearGradient・Symbols・Maps・Widgets を使いたい | sdk-media-ui | [references/sdk-media-ui/README.md](references/sdk-media-ui/README.md) |
| push 通知の設定・送信・受信ハンドリングをしたい | notifications | [references/notifications/README.md](references/notifications/README.md) |
| FCM / APNs 資格情報・バックグラウンドタスク (TaskManager / BackgroundTask) を設定したい | notifications | [references/notifications/README.md](references/notifications/README.md) |
| EAS Build の設定 (eas.json)・credentials・内部配布・CI ビルドをしたい | eas-build | [references/eas-build/README.md](references/eas-build/README.md) |
| シミュレーター / APK ビルド・ローカルビルド・キャッシュ・カスタムビルドを知りたい | eas-build | [references/eas-build/README.md](references/eas-build/README.md) |
| OTA アップデート (EAS Update / expo-updates)・runtime version・ロールバックを扱いたい | eas-update | [references/eas-update/README.md](references/eas-update/README.md) |
| コード署名・ロールアウト・bundle diffing・アップデートのデバッグをしたい | eas-update | [references/eas-update/README.md](references/eas-update/README.md) |
| ストア提出 (EAS Submit)・TestFlight・EAS Metadata を設定したい | eas-submit-workflows | [references/eas-submit-workflows/README.md](references/eas-submit-workflows/README.md) |
| EAS Workflows の YAML・pre-packaged jobs・EAS 環境変数・webhooks を使いたい | eas-submit-workflows | [references/eas-submit-workflows/README.md](references/eas-submit-workflows/README.md) |
| Expo Observe で起動・描画性能、エラー、トレースを監視したい | eas-observe | [references/eas-observe/README.md](references/eas-observe/README.md) |
| Expo Simulators（`eas simulator:*`、REST API、エージェント・CI からのクラウドシミュレーター操作）を使いたい | eas-simulators | [references/eas-simulators/README.md](references/eas-simulators/README.md) |
| 典型的な使い方を知りたい | samples | [samples/README.md](samples/README.md) |
| インストール・CLI コマンドを知りたい | scripts | [scripts/README.md](scripts/README.md) |
