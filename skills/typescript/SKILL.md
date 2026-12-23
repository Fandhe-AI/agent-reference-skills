---
name: typescript
description: >
  TypeScript (tsc, 6.0 / 7.0 / 7.1 Go 製ネイティブ版) リファレンス。
  content mappers, typescript/sync API, tsconfig.json compilerOptions, strict, moduleResolution, project references (tsc -b),
  generics, conditional / mapped / template literal types, utility types, narrowing,
  .d.ts, checkJs, ESM / CJS interop, --checkers / --builders。
user-invocable: false
---

# TypeScript

## 対象バージョン

- tsc 本体: TypeScript 7.1.2（npm latest、Go 製ネイティブ版）。原本は microsoft/TypeScript のタグ `v7.1.2` の [README.md](https://github.com/microsoft/TypeScript/blob/v7.1.2/README.md) / [tsc/CHANGES.md](https://github.com/microsoft/TypeScript/blob/v7.1.2/tsc/CHANGES.md) と公式ブログ [Announcing TypeScript 7.1](https://devblogs.microsoft.com/typescript/announcing-typescript-7-1/)（取得日 2026-12-23）
- `project-config`・`content-mappers`・`scripts`・`samples` のうち再取得したページ（取得日を記載したページ）: microsoft/TypeScript-Website の commit [`0f42ac73308b35e5d595f1a6d8c593e59be05054`](https://github.com/microsoft/TypeScript-Website/tree/0f42ac73308b35e5d595f1a6d8c593e59be05054)（取得日 2026-12-23）
- `tsconfig`・`reference`・handbook 系（未追従、後続で更新）: TypeScript 6.0 記述。同リポジトリの commit [`04569788cf46f97e2f16356639bc9635c88c0a61`](https://github.com/microsoft/TypeScript-Website/tree/04569788cf46f97e2f16356639bc9635c88c0a61)（取得日 2026-10-16）
- 7.0 の型・エラーの挙動は、おおむね 6.0 と同じ（typescript-go `typescript/v7.0.2` の README）。ただし意図的な差がある: テンプレートリテラル型の推論、JS / JSDoc の型検査、`"strict": false` での引数の省略、競合する宣言のエラー報告など。一覧は [references/versions/typescript-7-0.md](references/versions/typescript-7-0.md) と上記の `tsc/CHANGES.md`。7.1 の差は [references/versions/typescript-7-1.md](references/versions/typescript-7-1.md)

## ディレクトリ構成

```text
skills/typescript/
  SKILL.md
  references/
    handbook/
      README.md
      basics.md
      everyday-types.md
      narrowing.md
      more-on-functions.md
      object-types.md
      classes.md
      modules.md
      type-declarations.md
      understanding-errors.md
    type-manipulation/
      README.md
      creating-types-from-types.md
      generics.md
      keyof-type-operator.md
      typeof-type-operator.md
      indexed-access-types.md
      conditional-types.md
      mapped-types.md
      template-literal-types.md
      utility-types.md
    reference/
      README.md
      advanced-types.md
      declaration-merging.md
      decorators.md
      enums.md
      iterators-and-generators.md
      jsx.md
      mixins.md
      namespaces.md
      namespaces-and-modules.md
      symbols.md
      triple-slash-directives.md
      type-compatibility.md
      type-inference.md
      variable-declarations.md
    modules/
      README.md
      introduction.md
      theory.md
      module-syntax.md
      module-option.md
      module-resolution-option.md
      esm-cjs-interop.md
      choosing-compiler-options.md
    declaration-files/
      README.md
      introduction.md
      by-example.md
      library-structures.md
      dos-and-donts.md
      deep-dive.md
      consumption.md
      publishing.md
      templates.md
      template-global.md
      template-global-modifying-module.md
      template-global-plugin.md
      template-module.md
      template-module-class.md
      template-module-function.md
      template-module-plugin.md
    javascript/
      README.md
      intro-to-js-with-ts.md
      type-checking-javascript-files.md
      jsdoc-types.md
      jsdoc-classes.md
      jsdoc-documentation-and-other.md
      creating-dts-from-js.md
    tsconfig/
      README.md
      top-level.md
      type-checking.md
      modules.md
      emit.md
      javascript-support.md
      editor-support.md
      interop-constraints.md
      backwards-compatibility.md
      language-and-environment.md
      compiler-diagnostics.md
      projects.md
      output-formatting.md
      completeness.md
      watch-options.md
      type-acquisition.md
    content-mappers/
      README.md
      introduction.md
      implementation.md
    project-config/
      README.md
      tsconfig-json.md
      compiler-options-cli.md
      compiler-options-in-msbuild.md
      configuring-watch.md
      integrating-with-build-tools.md
      project-references.md
    versions/
      README.md
      typescript-5-0.md
      typescript-5-1.md
      typescript-5-2.md
      typescript-5-3.md
      typescript-5-4.md
      typescript-5-5.md
      typescript-5-6.md
      typescript-5-7.md
      typescript-5-8.md
      typescript-5-9.md
      typescript-6-0.md
      typescript-6-0-deprecations.md
      typescript-7-0.md
      typescript-7-1.md
      typescript-7-1-api.md
  samples/
    README.md
    babel-with-typescript.md
    dom-manipulation.md
    migrating-from-javascript.md
    side-by-side-typescript-6-and-7.md
    ts-for-functional-programmers.md
    ts-for-js-programmers.md
    ts-for-oop-programmers.md
    typescript-tooling-in-5-minutes.md
  scripts/
    README.md
    install.md
    nightly-builds.md
    parallelism-ts7.md
    tsc-build.md
    tsc-cli.md
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する:

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの `references/<category>/README.md` を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| 基本型・関数・クラス・オブジェクト型・narrowing を知りたい | handbook | [references/handbook/README.md](references/handbook/README.md) |
| generics・conditional / mapped / template literal types・utility types を使いたい | type-manipulation | [references/type-manipulation/README.md](references/type-manipulation/README.md) |
| enum・decorators・declaration merging・JSX・mixins・型の互換性を調べたい | reference | [references/reference/README.md](references/reference/README.md) |
| ESM / CJS・module / moduleResolution の選び方を知りたい | modules | [references/modules/README.md](references/modules/README.md) |
| .d.ts の書き方・公開・型パッケージ利用を知りたい | declaration-files | [references/declaration-files/README.md](references/declaration-files/README.md) |
| JS ファイルの型検査・JSDoc 注釈・.d.ts 生成をしたい | javascript | [references/javascript/README.md](references/javascript/README.md) |
| compilerOptions（strict・target・outDir・paths 等）を引きたい | tsconfig | [references/tsconfig/README.md](references/tsconfig/README.md) |
| tsconfig.json の構成・project references・watch・ビルドツール連携を設定したい | project-config | [references/project-config/README.md](references/project-config/README.md) |
| 各バージョンの新機能・6.0 の非推奨・7.0 ネイティブ版と 7.1（新 API）の変更点を知りたい | versions | [references/versions/README.md](references/versions/README.md) |
| `.vue` 等を型検査する content mappers の設定・実装 | content-mappers | [references/content-mappers/README.md](references/content-mappers/README.md) |
| 典型的な使い方・JS からの移行・6.0 と TypeScript 7 の併用を知りたい | samples | [samples/README.md](samples/README.md) |
| インストール・tsc CLI・tsc -b・並列化フラグ・nightly を知りたい | scripts | [scripts/README.md](scripts/README.md) |
