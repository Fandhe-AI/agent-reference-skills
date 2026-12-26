---
name: tanstack-form
description: >
  TanStack Form (@tanstack/react-form v1、React) のヘッドレス型安全フォームリファレンス。
  useForm、form.Field、FormApi/FieldApi、validators (onChange/onBlur/onSubmit/Async)、useAppForm、createFormHook、
  withForm、form.Subscribe、useSelector、formOptions、FormGroup、onDynamic/revalidateLogic、listeners、配列フィールド、
  Standard Schema (Zod/Valibot/ArkType)、SSR (TanStack Start/Next.js/Remix)、React Native、Devtools。
  react-hook-form (RHF) とは別。
user-invocable: false
---

# TanStack Form リファレンス

TanStack Form (`@tanstack/react-form`) v1 の React 向け公式ドキュメントを蒸留したスキル。
ユーザーのタスクに応じて適切な README.md を読み、そこから個別ファイルへ辿ること。

対象: `@tanstack/react-form` 1.33.6（取得 2026-12-23）
出典: タグ `@tanstack/react-form@1.33.6`（commit `9e4588b8109c52bb37f378367f10434116d5a27d`）の `docs/` と `examples/react/`。例外として Standard Schema の promise に関する注意は、タグ後の main の docs（commit `2b46221`、2026-12-26 取得）を出典にする

## ディレクトリ構成

```text
skills/tanstack-form/
  SKILL.md
  LICENSE.md
  references/
    getting-started/
      README.md
      overview.md
      installation.md
      philosophy.md
      comparison.md
      typescript.md
      quick-start.md
    guides/
      README.md
      basic-concepts.md
      validation.md
      dynamic-validation.md
      custom-errors.md
      reactivity.md
      listeners.md
      linked-fields.md
      arrays.md
      form-groups.md
      form-composition.md
      submission-handling.md
      async-initial-values.md
      focus-management.md
      ui-libraries.md
      react-native.md
      ssr.md
      debugging.md
      devtools.md
    api-core/
      README.md
      classes-FormApi.md
      classes-FieldApi.md
      functions-formOptions.md
      functions-mergeForm.md
      interfaces-FormOptions.md
      interfaces-FormValidators.md
      interfaces-FieldOptions.md
      interfaces-FieldApiOptions.md
      interfaces-FieldValidators.md
      type-aliases-BaseFormState.md
      type-aliases-DerivedFormState.md
      type-aliases-AnyFieldMeta.md
      type-aliases-DeepKeys.md
      type-aliases-DeepValue.md
      type-aliases-Updater.md
      type-aliases-UpdaterFn.md
      type-aliases-ValidationError.md
      type-aliases-ValidationMeta.md
    api-react/
      README.md
      functions-useForm.md
      functions-useField.md
      variables-Field.md
      type-aliases-FieldComponent.md
      type-aliases-UseField.md
  samples/
    README.md
    simple.md
    array.md
    large-form.md
    dynamic.md
    standard-schema.md
    multi-step-wizard.md
    query-integration.md
    tanstack-start.md
    next-server-actions.md
  scripts/
    README.md
    install.md
```

## 探索手順

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README（`references/{category}/README.md`、`samples/README.md`、`scripts/README.md`）を読んで目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| 導入・インストール・Quick Start・TypeScript 要件を知りたい | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| 設計思想、他のフォームライブラリとの比較を知りたい | getting-started | [references/getting-started/README.md](references/getting-started/README.md) |
| 基本概念（`formOptions`・`form.Field`・field state）を知りたい | guides | [references/guides/README.md](references/guides/README.md) |
| バリデーション（同期・非同期・debounce・schema・`onDynamic`）、エラー表示を知りたい | guides | [references/guides/README.md](references/guides/README.md) |
| 再レンダリングの購読（`useSelector` / `form.Subscribe`）、listeners、連動フィールドを知りたい | guides | [references/guides/README.md](references/guides/README.md) |
| 配列フィールド、`FormGroup` による段階フォーム、送信処理を知りたい | guides | [references/guides/README.md](references/guides/README.md) |
| `createFormHook` / `withForm` / `withFieldGroup` による共通化を知りたい | guides | [references/guides/README.md](references/guides/README.md) |
| TanStack Start / Next.js / Remix の SSR、React Native、UI ライブラリ連携を知りたい | guides | [references/guides/README.md](references/guides/README.md) |
| フォーカス制御、非同期の初期値、デバッグ、Devtools を知りたい | guides | [references/guides/README.md](references/guides/README.md) |
| `FormApi` / `FieldApi` のメソッド、options・validators・form state の型を知りたい | api-core | [references/api-core/README.md](references/api-core/README.md) |
| `useForm` / `useField` / `Field` のシグネチャを知りたい | api-react | [references/api-react/README.md](references/api-react/README.md) |
| 動く実例（配列、大規模フォーム、ウィザード、Query / SSR 連携）を見たい | samples | [samples/README.md](samples/README.md) |
| インストールコマンドを知りたい | scripts | [scripts/README.md](scripts/README.md) |

## 対象外

- Preact / Vue / Angular / Solid / Lit / Svelte の各アダプター
- 2.0 の alpha 版
- llms.txt に載っていない型 reference（`FormState`・`FieldMeta`・`ReactFormExtendedApi` 等）

## 他スキルとの使い分け

- `react-hook-form`: React Hook Form（RHF）。`useForm` / `Field` の名前が同じでも別ライブラリ
- `tanstack-query`: 非同期の初期値に使うデータ取得
- `tanstack-start` / `nextjs-app`: SSR 側のフレームワーク機能
- `zod` / `shadcn-ui` / `chakra-ui`: スキーマ・UI コンポーネント本体

## 出典・ライセンス

本スキルは TanStack Form（MIT License、Copyright (c) 2021-present Tanner Linsley）の公式ドキュメントと公式サンプルから、
React 向けの部分を抜粋・再構成し、一部のコード例を修正（`Adapted` と明記）して作成した。
詳細と許諾文は [LICENSE.md](LICENSE.md) を参照。
