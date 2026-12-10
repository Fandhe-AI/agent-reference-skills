---
name: kotlin-multiplatform
description: >
  Kotlin Multiplatform (KMP) / Compose Multiplatform 1.13 の公式リファレンス。
  expect/actual, source set hierarchy, Gradle DSL, org.jetbrains.compose, Compose Resources (Res),
  Compose for iOS / Compose Desktop (Window, nativeDistributions, AppCDS/AOT) / Web (WebGL), iOS 統合 (SwiftPM export, CocoaPods),
  Navigation / ViewModel / Lifecycle / background tasks, PDF 表示, 共有 (share), Maven Central 公開, AGP 9 移行, 互換性表。
user-invocable: false
---

# Kotlin Multiplatform / Compose Multiplatform

JetBrains の `kotlin-multiplatform-dev-docs`（`kotlinlang.org/docs/multiplatform/**` と Compose Multiplatform ドキュメント）を蒸留したリファレンススキル。`kotlinlang.org/docs/**` のうち `multiplatform/` 以外は kotlin スキルの担当。

## 対象バージョン

- 原本: `JetBrains/kotlin-multiplatform-dev-docs` @ `0786b7cdaa9ce828bc12f6b630a1191ae05dd354`（2026-12-09、コミット "update: Shopping-By-KMP refactored with added Ktor server (#778)"）。タグ・リリースは存在せず、`master` 直参照は禁止。公開サイトと `llms.txt` は 2026-10-16 に取得。旧 pin `54ca714`（2026-11-12）との差分は 48 ファイル（`git diff --stat`）で、差分の無いページは再取得せず `54ca714` 時点の記述のまま（`v.list` の版数だけが変わったページは該当の版数を差し替え済み）。更新したページは Notes の `- Source:` に新 pin を記録
- Kotlin 2.5.0 / Compose Multiplatform 1.13.0（stable、2026-12-01）/ Kotlin Toolchain 0.14（Alpha）/ lifecycle 2.11.0 / navigation 2.10.0 / material3 1.13.0（`v.list` の値）
- 1.13 の What's new ページは `compatibility/whats-new-compose-1-13.md` に収録。EAP 側は Kotlin 2.5.0-RC2（`v.list` の `kotlinEapVersion`。SwiftPM import / export のページが参照する）/ Compose Multiplatform 1.13.0-rc01。公式の 1.13 ページ自身がリンクする変更一覧は `v1.13.0-beta01` のままで、stable は v1.13.0
- material3 adaptive 1.4.0-alpha01 は公式ドキュメント自身が pin するプレリリース（stable ではない）
- Gradle 8.14-9.8.1 / AGP 8.8.2-9.4.1 / Xcode 27.0（`v.list` 記載の対応範囲。2.4.x 以前の行は旧範囲のまま）
- 未追従・未収録: `54ca714` から `0786b7c` の間で原本が変わっていないページは旧 pin のまま。変更のあった `journal/*`・`overview/use-cases-examples.md` は本スキルに対応ページが無く未収録（resources overview は `compose-resources/resources-setup.md` の Notes に統合）

## ディレクトリ構成

```text
skills/kotlin-multiplatform/
  SKILL.md
  references/
    getting-started/
      README.md
      kmp-overview.md
      supported-platforms.md
      compose-and-jetpack-compose.md
      jetpack-libraries.md
      platform-differences.md
    project-structure/
      README.md
      targets-and-source-sets.md
      hierarchy.md
      advanced-project-structure.md
      share-on-platforms.md
      project-configuration.md
      module-configurations.md
      repository-configurations.md
      code-sharing-workflow.md
      recommended-structure.md
      expect-actual.md
      platform-specific-apis.md
      add-dependencies.md
      android-dependencies.md
      ios-dependencies.md
    gradle-dsl/
      README.md
      dsl-overview.md
      dsl-targets.md
      dsl-source-sets.md
      dsl-compilations.md
      dsl-compiler-options.md
      dsl-dependencies.md
      dsl-language-settings.md
      compose-compiler.md
    build-test-publish/
      README.md
      configure-compilations.md
      native-binaries.md
      run-tests.md
      publish-apps.md
      publish-lib-setup.md
      publish-to-maven.md
      publish-to-npm.md
    tooling/
      README.md
      build-and-run.md
      kotlin-toolchain.md
      compose-hot-reload.md
      github-actions.md
      teamcity.md
      ios-ci-cd-teamcity.md
    compose-ui/
      README.md
      entry-points.md
      layout-basics.md
      layout-modifiers.md
      adaptive-layouts.md
      popups.md
      drag-and-drop.md
      accessibility.md
      previews.md
      testing.md
      pdf.md
      sharing-content.md
      android-only-components.md
      web-css-styles.md
      webgl-interop.md
    compose-architecture/
      README.md
      lifecycle.md
      viewmodel.md
      navigation.md
      navigation-routing.md
      navigation-deep-links.md
      navigation-3.md
      background-tasks.md
    compose-resources/
      README.md
      resources-setup.md
      resources-usage.md
      localize-strings.md
      regional-format.md
      resource-environment.md
      rtl-languages.md
      localization-tests.md
      web-resources.md
    compose-ios/
      README.md
      swiftui-integration.md
      uikit-integration.md
      touch-with-native-ui.md
      ios-accessibility.md
      ios-migration.md
      liquid-glass.md
      ios-text-input.md
    compose-desktop/
      README.md
      windows-management.md
      menu-bar.md
      tray.md
      context-menus.md
      tooltips.md
      scrollbars.md
      images.md
      keyboard.md
      mouse-events.md
      tab-navigation.md
      swing-interoperability.md
      desktop-accessibility.md
      ui-testing-junit.md
      native-distribution.md
    ios-integration/
      README.md
      integration-overview.md
      umbrella-module-placement.md
      spm-export.md
      spm-import.md
      spm-local-integration.md
      direct-integration.md
      privacy-manifest.md
      cocoapods-overview.md
      cocoapods-libraries.md
      cocoapods-xcode.md
      cocoapods-dsl-reference.md
      cocoapods-to-spm-migration.md
    compatibility/
      README.md
      version-compatibility.md
      compose-compatibility-and-versioning.md
      whats-new-compose-1-13.md
      whats-new-compose-1-12.md
      plugin-releases.md
      agp-9-migration.md
      android-source-set-layout.md
      changes-kotlin-1-7-1-8.md
      changes-kotlin-1-9.md
      changes-kotlin-2-0-and-later.md
  samples/
    README.md
    quickstart.md
    compose-multiplatform-new-project.md
    create-multiplatform-library.md
    integrate-in-existing-android-app.md
    migrate-advanced-android-app.md
    ktor-sqldelight-data-layer.md
    upgrade-app-native-ui.md
    official-samples.md
  scripts/
    README.md
    gradle-tasks.md
    kotlin-toolchain-cli.md
    hot-reload.md
    native-distribution.md
    ios-integration.md
    publish.md
    ci.md
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する:

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの `references/{category}/README.md` を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する
4. 実例は `samples/README.md`、実行コマンドは `scripts/README.md` を引く

他スキルとの棲み分け:

- Android 共通の `androidx.compose.*` API（Material3 コンポーネント・アニメーション・Navigation・ViewModel・テスト・AGP/Gradle）は android-* スキルの担当。本スキルは `org.jetbrains.compose` アーティファクトとマルチプラットフォーム固有の差分を扱う
- iOS 側のネイティブ API（SwiftUI / UIKit / SwiftPM / App Store 配布）は apple-* スキルの担当。本スキルは Compose との相互運用と Kotlin 側の統合設定を扱う
- Kotlin 言語本体（expect/actual の言語仕様・コンパイラオプション・Kotlin/Native バイナリ）は kotlin スキルの担当。本スキルは KMP プロジェクト構成の文脈で扱う

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| KMP の概要・対応プラットフォームの安定度・Jetpack Compose との関係を知りたい | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| source set・階層・targets・モジュール構成・リポジトリ構成・コード共有ワークフロー（ローカル / リモート依存）を決めたい | project-structure | [references/project-structure/README.md](references/project-structure/README.md) |
| expect/actual、プラットフォーム固有 API、依存関係（Android / iOS / 共通）を追加したい | project-structure | [references/project-structure/README.md](references/project-structure/README.md) |
| `kotlin { }` ブロックの targets / sourceSets / compilations / compilerOptions を書きたい | gradle-dsl | [references/gradle-dsl/README.md](references/gradle-dsl/README.md) |
| Compose compiler プラグインの更新方法を知りたい | gradle-dsl | [references/gradle-dsl/README.md](references/gradle-dsl/README.md) |
| compilation 設定・ネイティブバイナリ・テスト実行・ライブラリ / アプリ公開 | build-test-publish | [references/build-test-publish/README.md](references/build-test-publish/README.md) |
| ビルド・実行、Hot Reload、Kotlin Toolchain、CI（GitHub Actions / TeamCity）を設定したい | tooling | [references/tooling/README.md](references/tooling/README.md) |
| 共通 UI の entry point・レイアウト・modifier・popup・drag-and-drop・preview・テスト・PDF 表示・コンテンツ共有（share） | compose-ui | [references/compose-ui/README.md](references/compose-ui/README.md) |
| Web（ComposeViewport）の viewport / CSS、WebGL interop、Android 専用コンポーネントの扱い | compose-ui | [references/compose-ui/README.md](references/compose-ui/README.md) |
| lifecycle・ViewModel・Navigation・deep link・Navigation 3・バックグラウンドタスク（KMP WorkManager）を使いたい | compose-architecture | [references/compose-architecture/README.md](references/compose-architecture/README.md) |
| 画像・文字列・フォントなどの multiplatform resources とローカライズ | compose-resources | [references/compose-resources/README.md](references/compose-resources/README.md) |
| Compose と SwiftUI / UIKit の相互運用、iOS のタッチ・テキスト入力（PlatformImeOptions・パスワード自動入力）・アクセシビリティ・Liquid Glass | compose-ios | [references/compose-ios/README.md](references/compose-ios/README.md) |
| desktop のウィンドウ・メニューバー・トレイ・キーボード・マウス・パッケージング・起動高速化（AppCDS / AOT） | compose-desktop | [references/compose-desktop/README.md](references/compose-desktop/README.md) |
| 共有モジュールを iOS アプリへ統合（SwiftPM / CocoaPods / direct integration）、umbrella module の置き場所、privacy manifest | ios-integration | [references/ios-integration/README.md](references/ios-integration/README.md) |
| Kotlin / Compose / Gradle / AGP の対応版、AGP 9 移行、リリース内容、非互換変更 | compatibility | [references/compatibility/README.md](references/compatibility/README.md) |
| 典型的な使い方を知りたい | samples | [samples/README.md](samples/README.md) |
| インストール・CLI・Gradle タスクのコマンドを知りたい | scripts | [scripts/README.md](scripts/README.md) |
