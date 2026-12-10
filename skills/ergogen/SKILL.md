---
name: ergogen
description: >
  Ergogen v4.3.0 (エルゴノミック自作キーボード設計ツール) リファレンス。
  YAML / JSON 設定で points, outlines (path / hull / svg), cases, pcbs を宣言し
  SVG / DXF / JSCAD / KiCad を出力。KLE 取り込み、$concat、tags 絞り込み、
  Anchors, Zones, Adjustments, Preprocessing, Footprints, バンドル拡張。
  キーレイアウト、ケース設計、PCB 生成。
user-invocable: false
---

# Ergogen リファレンス

Ergogen — エルゴノミックキーボードの設計を YAML/JSON 設定から自動生成するツール。
Points / Outlines / Cases / PCBs を宣言的に記述し、SVG / DXF / JSCAD / KiCad 形式で出力する。
公式ドキュメント (docs.ergogen.xyz) 全 13 ページ（Extending Ergogen を含む）を構造化。

対象バージョン: ergogen v4.3.0（タグ `v4.3.0`、commit `a154acd`、npm latest、2026-12-02 公開）。docs サイトの原本 `ergogen/ergogen-docs` は commit `00c7367`（取得日 2026-12-10）で v4.3.0 向けに刷新された版を反映している（outline `path` / `hull` / `svg`・ライブラリ outline・KLE 取り込み・Extending Ergogen ページ・終了コード等）。公式 docs と食い違う箇所（`extrude: 0`、pcb footprint の `asym` 既定値の旧記述など）はソース（`src/*.js`、タグ `v4.3.0`）を確認して各ページの Notes に記録している。samples の YAML は v4.2.1 時点の内容のまま（取得日 2026-11-14）で、v4.3.0 の docs と矛盾する記述のみ修正済み（`template: kicad5`、mirror 軸の説明など）。

## ディレクトリ構成

```text
skills/ergogen/
  SKILL.md
  references/
    guide/
      README.md
      getting-started.md
      next-steps.md
      usage.md
    config/
      README.md
      overview.md
      preprocessing.md
    sections/
      README.md
      metadata.md
      units.md
      points.md
      outlines.md
      cases.md
      pcbs.md
    formats/
      README.md
      extending.md
      file-formats.md
  samples/
    README.md
    basic-layout.md
    board-outline.md
    case-3d.md
    custom-units.md
    pcb-footprints.md
    preprocessing-inheritance.md
    split-mirror.md
    thumb-cluster.md
  scripts/
    README.md
    install.md
    cli.md
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する:

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの `references/{category}/README.md` を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| Ergogen の概要・最初の設定例を知りたい | guide | [references/guide/README.md](references/guide/README.md) |
| CLI・Web アプリでの実行方法を知りたい | guide | [references/guide/README.md](references/guide/README.md) |
| コミュニティ・実例リポジトリの導線を知りたい | guide | [references/guide/README.md](references/guide/README.md) |
| 6 トップレベルセクションの責務・設定ファイル構造を知りたい | config | [references/config/README.md](references/config/README.md) |
| `$extends` / `$params` / `$args` / `$skip` / `$unset` などの前処理を知りたい | config | [references/config/README.md](references/config/README.md) |
| `meta` / `units` / `points` / `outlines` / `cases` / `pcbs` セクションを知りたい | sections | [references/sections/README.md](references/sections/README.md) |
| Anchors / Zones / Adjustments / mirror などキー配置の詳細を知りたい | sections | [references/sections/README.md](references/sections/README.md) |
| footprints / nets / traces / KiCad 出力を知りたい | sections | [references/sections/README.md](references/sections/README.md) |
| 出力ファイル形式（SVG / DXF / JSCAD / KiCad）・KLE 入力・バンドルを知りたい | formats | [references/formats/README.md](references/formats/README.md) |
| カスタム footprint / PCB テンプレート / JS outline の書き方・`ergogen.inject` を知りたい | formats | [references/formats/README.md](references/formats/README.md) |
| 典型的なレイアウト・ケース・PCB の設定例を知りたい | samples | [samples/README.md](samples/README.md) |
| インストール・CLI コマンドを知りたい | scripts | [scripts/README.md](scripts/README.md) |
