---
name: skill-anatomy
description: 配布スキルのディレクトリレイアウト・SKILL.md 構成・コンテンツ種別（references / samples / scripts）の役割分担。
paths:
  - "skills/**/*"
---

# スキル構造（解剖図）

配布スキル1つの構成要素と各ファイルの役割。

## ディレクトリレイアウト

```
skills/<library-name>/
  SKILL.md                          # エントリポイント（frontmatter + 探索ガイド）
  layout.md / task-map.md / coverage.md / freshness.md
                                    # 任意: SKILL.md が 30KB を超えるとき、探索ガイドの節だけを分けたもの（日本語可。「補助ファイル」節）
  references/
    <category>/
      README.md                     # カテゴリ索引表
      <page>.md                     # 個別リファレンスページ
  samples/                          # Claude の作業参考になる実例・典型ワークフロー（README 索引付き）
    README.md                       # サンプル索引表
    <use-case>.md                   # 個別サンプルファイル（1ユースケース1ファイル）
  scripts/                          # 実行可能コマンド集（インストール / CLI / 生成 / テスト等。README 索引付き）
    README.md                       # スクリプト索引表
    <category>.md                   # カテゴリ別コマンドファイル
  rules/                            # 任意: 強制ルール（feature-sliced-design 等）
    <rule>.md
```

## SKILL.md frontmatter 仕様

| フィールド | 値 | 備考 |
| --- | --- | --- |
| `name` | ディレクトリ名と一致 | `^[a-z0-9]+(-[a-z0-9]+)*$`・64 字以内（Agent Skills 標準 / OpenCode 推奨。`_` 不可） |
| `description` | 日本語・`>` ブロックスカラー | description-style.md 準拠 |
| `user-invocable` | 必須。`true` / `false` のみ（通常は `false`） | CI（`check-skill-structure.sh`）が検査する。Claude が自動参照する場合は false |

配布スキルは Claude Code（`.claude/skills/`）に加え Codex・OpenCode（`.agents/skills/`）にも導入されるため、以下を守る。

- frontmatter は上表の 3 キーのみ。`model` / `effort` / `allowed-tools` / `context` 等の Claude Code 固有の実行制御キーは書かない（Codex・OpenCode では無視され、Claude Code では `model` が自動読み込みのたびにそのターンのモデルを上書きする）
- `name` は各ツールの組み込みスキル ID と衝突させない。OpenCode は同じ ID を後勝ちで解決し、`.agents/skills` の同名スキルが組み込みを置き換える（実測: 組み込み `opencode`）。Codex は同名スキルをマージしない（公式 docs）。Codex 組み込みは `skill-creator` / `skill-installer` / `openai-docs` / `imagegen`（実測）。製品名そのものを名前にする場合は `<product>-usage` 等の接尾辞を付ける

## SKILL.md 本文の構成

1. **ディレクトリツリー** — `references/` `samples/` `scripts/` 配下のカテゴリと主要ファイルを列挙（存在するディレクトリのみ）
2. **探索手順** — タスクからカテゴリを引く手順（番号リスト）
3. **タスク→カテゴリ→README マッピング表** — references だけでなく samples / scripts も探索対象に含める

```markdown
| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| スキーマ定義 | schema | references/schema/README.md |
| バリデーション | validation | references/validation/README.md |
| 典型的な使い方を知りたい | samples | samples/README.md |
| インストール・CLI コマンドを知りたい | scripts | scripts/README.md |
```

SKILL.md が 30KB（30,000 バイト。`wc -c`）を超えるときは、下の「補助ファイル」節に従って 1〜3 を分けてよい。

## 補助ファイル（SKILL.md が 30KB を超えるとき）

context 予算のため SKILL.md を小さく保つ。30KB を超えるときだけ、探索ガイドの節をスキル直下の補助ファイルへ原文のまま移せる。`references/` は原典の言語に限る（`reference-template.md`）ので、補助ファイルは `references/` に置かない。

| 項目 | 規則 |
| --- | --- |
| 対象 | SKILL.md が 30KB（30,000 バイト。`wc -c`）を超えるとき。移すのは探索ガイドの節（収録一覧・ディレクトリツリー・タスク → カテゴリ表・対象外・鮮度とライセンス等）、または節の中の長い表・一覧の一部の行だけ。frontmatter・探索手順・他スキルとの使い分けは SKILL.md に残す。検査ツールが SKILL.md 内を要求するもの（下の「移さないもの」）も残す |
| 置き場所 | スキル直下（SKILL.md と同じ階層）。日本語可。`references/` `samples/` `scripts/` には置かない |
| 命名 | 主題名。`layout.md`（ディレクトリツリー）・`task-map.md`（タスク → カテゴリ表）・`coverage.md`（収録範囲・対象外）・`freshness.md`（鮮度・既知の制約。ライセンス節は「移さないもの」に従う）。検査ツールはこの 4 つだけ許可する。足すときはツールの許可リストも直す |
| 先頭 | H1（`# <スキル名>: <主題>`）と、SKILL.md から分けた旨の 1 行（移した範囲を書いてよい）。frontmatter は付けない。本文は原文のまま移す |
| SKILL.md 側 | 分けた各ファイルを、「〇〇のときは `<file>.md` を読む」の読む条件つきで指す。形は 2 つ: (A) 概要または元の節（`## ディレクトリ構成` 等）の中の 1 行。(B) `## 補助ファイル` の索引表（`| 読む条件 | ファイル |`）に全ファイルを並べる。3 ファイル以上は (B)。節ごと移して元の見出しが無くなるときも、(A) か (B) で導線を残す |
| 残すもの | 探索手順と他スキルとの使い分けは SKILL.md に残す。探索手順が「下記マッピング表」「上記カテゴリ」等で補助ファイルの内容を指すときは、どのファイルかが分かる書き方にする |
| 移さないもの | 検査ツールが SKILL.md 内を要求するものは移さない。(1) 帰属表示・ライセンス節: `aws-*` は `## 出典・ライセンス・改変` 節（`license_problems()` が節と必須語を SKILL.md 内で検査する）、`azure-*` は `[LICENSE.md](LICENSE.md)` へのリンク。(2) 収録件数の総数・カテゴリ数などの行（`N operations`・IAM アクション `N 件` 等）。`freshness.md` に移してよいのは、検査が SKILL.md 内を要求しない鮮度・既知の制約とライセンスの補足説明だけ |
| 件数の一致 | 補助ファイルに件数を書くときは、SKILL.md の件数と、スキルの表・README の行数に一致させる。`aws-*` の `check_skills.py` の `count_problems()` は SKILL.md と補助ファイル 4 つの件数を表の行数と照合する |
| 大きさ | 補助ファイル 1 つ 30KB 以内（`wc -c`）。超えるなら主題で分ける |
| 禁止 | SKILL.md から指されていない・読む条件の無い補助ファイル。存在しない補助ファイルへのリンク。他スキルの階層（`../`）へのリンク。移すときの内容の書き換え |

## コンテンツ種別

各ディレクトリの役割分担:

| ディレクトリ | 役割 | 情報源 |
| --- | --- | --- |
| `references/` | 公式ドキュメントを蒸留した API リファレンス。シグネチャ・オプション・動作を正確に記述 | 公式ドキュメント |
| `samples/` | 動く実例・典型ワークフロー。「実際にこう使う」を示す最小コード断片 | 公式ドキュメント・公式サンプル |
| `scripts/` | コピペで実行できるコマンド集。インストール・CLI・生成・テスト・運用等 | 公式ドキュメント・公式 README |

3つは互いに補完する関係: references は「何か」、samples は「どう使うか」、scripts は「どう実行するか」を担う。

## 例外パターン

| パターン | 例スキル | 説明 |
| --- | --- | --- |
| references/ を持たず SKILL.md に埋め込む | tsdoc | ページ数が少なくガイドライン型のスキル |
| `rules/` を持つ | feature-sliced-design | 「何であるか（references）」と「どう強制するか（rules）」を分離 |

## パス規約

`skill_dir` / `category_dir` / `output_dir` 等のパスパラメータは末尾 `/` を補って解決する。末尾スラッシュが無い入力（例: `skills/zod`）を受け取った場合も `skills/zod/` に正規化してから `{skill_dir}SKILL.md` のように連結する（`skills/zodSKILL.md` のような誤連結を防ぐ）。

## 関連

- `.claude/rules/reference-template.md`
- `.claude/rules/description-style.md`
