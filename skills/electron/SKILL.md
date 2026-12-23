---
name: electron
description: >
  Electron (Chromium + Node.js 製クロスプラットフォームデスクトップアプリフレームワーク, v45) の
  リファレンス。main/renderer/preload/utilityProcess, ipcMain/ipcRenderer/contextBridge,
  BrowserWindow/BaseWindow/WebContentsView/webContents, Electron Forge, autoUpdater, safeStorage, fuses, ASAR,
  contextIsolation/sandbox, code signing, MAS, crashReporter, contentTracing, debugging, E2E testing,
  breaking changes, Prompt API, AppShimHost。
user-invocable: false
---

# Electron

対象バージョン Electron v45.8.2 (2026-12-18): GitHub tag v45.8.2 (electron/electron)。npm latest = 45.8.2。原本は `raw.githubusercontent.com/electron/electron/v45.8.2/docs/` から取得。v45.3.2 から差分のあったページ（`View.setLayout` と layout 構造体・`app` の single instance lock・`Extension.dynamicId`・`getAnimationSettings`・`CustomScheme`・`wasmTrapHandlers` fuse 等）のみ更新済みで、差分のないページは v45.3.2 のテキストのまま（v45.8.2 と内容は同一）。v46 は beta のため対象外。`main` および `45-x-y` ブランチは使用しない。公式サイトに `llms.txt` / `.md` twin は無い。

## ディレクトリ構成

主要ファイルのみ記載。全ページは各カテゴリの `README.md` の索引表を参照。

```text
skills/electron/
  SKILL.md
  references/
    getting-started/        # 導入・プロセスモデル・ESM・コマンドライン・環境変数・バージョニング
      README.md
      introduction.md
      process-model.md
      esm.md
      command-line-switches.md
      environment-variables.md
      electron-versioning.md
    app/                    # app モジュール（イベント・ライフサイクル・パス・ログイン項目・Jump List）
      README.md
      app-events-lifecycle.md
      app-lifecycle-methods.md
      app-paths-name-locale.md
      app-properties.md
      app-shim-host.md
    windows/                # BaseWindow / BrowserWindow / View / WebContentsView / WebPreferences
      README.md
      browser-window-overview.md
      base-window-overview.md
      window-options.md
      web-preferences.md
      web-contents-view.md
      window-open.md
    web-contents/           # webContents / webFrameMain / webview タグ / debugger / NavigationHistory
      README.md
      web-contents-overview.md
      web-contents-methods-loading.md
      web-frame-main.md
      webview-tag-overview-attributes.md
    ipc-preload/            # IPC・contextBridge・MessagePort・utilityProcess
      README.md
      ipc.md
      ipc-main.md
      ipc-renderer.md
      context-bridge.md
      context-isolation.md
      utility-process.md
      local-ai-handler.md
      language-model-utility.md
      local-ai-handler-guide.md
    menus-tray/             # Menu / MenuItem / Tray / Dock / globalShortcut / TouchBar
      README.md
      menu.md
      menu-item.md
      tray.md
      dock.md
      global-shortcut.md
    system/                 # dialog / clipboard / Notification / nativeTheme / screen / shell / safeStorage / powerMonitor
      README.md
      dialog-open-save.md
      clipboard.md
      notification-class-static.md
      native-theme.md
      safe-storage.md
      shell.md
    session-network/        # session / cookies / net / protocol / webRequest / permission / extensions
      README.md
      session-module.md
      cookies.md
      net.md
      protocol-handle.md
      web-request.md
    security-performance/   # security checklist / sandbox / fuses / ASAR integrity / performance
      README.md
      security-overview.md
      security-checklist-1-10.md
      sandbox.md
      fuses.md
      performance.md
    distribution-updates/   # packaging / Forge / code signing / autoUpdater / MAS / Microsoft Store / Snap / native modules
      README.md
      application-distribution.md
      forge-overview.md
      code-signing.md
      auto-updater.md
      updates.md
      using-native-node-modules.md
    debugging-testing/      # debugging / crashReporter / contentTracing / automated testing / headless CI
      README.md
      application-debugging.md
      debugging-main-process.md
      crash-reporter.md
      automated-testing.md
      testing-on-headless-ci.md
    breaking-changes/       # v2 から v45 までの breaking changes
      README.md
      breaking-changes-overview.md
      breaking-changes-v45.md
      breaking-changes-v44.md
      breaking-changes-v43.md
  samples/                  # 実例（1 ユースケース 1 ファイル）
    README.md
    first-app.md
    preload-script.md
    ipc-invoke-handle.md
    application-menu.md
    tray-menu.md
    notifications.md
    deep-links.md
    packaging-forge.md
    publishing-updating.md
    native-addon-cpp-win32.md
  scripts/                  # 実行コマンド集
    README.md
    install.md
    create-and-run.md
    forge.md
    debugging.md
    testing-ci.md
    native-modules.md
    asar-fuses.md
    platform-distribution.md
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの `references/{category}/README.md` を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する
4. 典型的な実装は `samples/README.md`、コマンドは `scripts/README.md` を引く

他スキルとの境界（Menu / Tray / dialog / Notification / session / protocol 等の同名 API）は各ページの `## Notes` に記載。

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| Electron の概要・プロセスモデル・ESM・バージョン方針・環境変数を知りたい | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| app の起動・終了・single instance・パス・ログイン項目・Jump List・app shim (AppShimHost) を扱いたい | app | [references/app/README.md](references/app/README.md) |
| ウィンドウ生成・オプション・WebPreferences・WebContentsView・window.open を制御したい | windows | [references/windows/README.md](references/windows/README.md) |
| ページのロード・ナビゲーション・print・executeJavaScript・webview を扱いたい | web-contents | [references/web-contents/README.md](references/web-contents/README.md) |
| main / renderer 間 IPC・contextBridge・MessagePort・utilityProcess・Prompt API (localAIHandler / LanguageModelUtility) を実装したい | ipc-preload | [references/ipc-preload/README.md](references/ipc-preload/README.md) |
| アプリメニュー・コンテキストメニュー・Tray・Dock・グローバルショートカットを作りたい | menus-tray | [references/menus-tray/README.md](references/menus-tray/README.md) |
| ネイティブダイアログ・クリップボード・通知・ダークモード・safeStorage・shell を使いたい | system | [references/system/README.md](references/system/README.md) |
| session・cookies・net・protocol・webRequest・権限ハンドラを設定したい | session-network | [references/session-network/README.md](references/session-network/README.md) |
| セキュリティチェックリスト・sandbox・fuses・ASAR integrity・性能改善を確認したい | security-performance | [references/security-performance/README.md](references/security-performance/README.md) |
| パッケージング・Forge・コード署名・autoUpdater・MAS / Microsoft Store 申請をしたい | distribution-updates | [references/distribution-updates/README.md](references/distribution-updates/README.md) |
| デバッグ・クラッシュレポート・E2E テスト・headless CI を整えたい | debugging-testing | [references/debugging-testing/README.md](references/debugging-testing/README.md) |
| バージョン更新で削除・変更された API を確認したい | breaking-changes | [references/breaking-changes/README.md](references/breaking-changes/README.md) |
| 典型的な使い方を知りたい | samples | [samples/README.md](samples/README.md) |
| インストール・CLI コマンドを知りたい | scripts | [scripts/README.md](scripts/README.md) |
