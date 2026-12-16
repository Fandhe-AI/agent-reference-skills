---
description: .claude/agents/ 配下の Agent ファイル著作規約。frontmatter・ツール最小権限・カテゴリ配置・本文骨子を定める。
paths:
  - ".claude/agents/**"
applies_to: .claude/agents/ を作成・編集する全作業（専任 agent-author Agent は本リポ未設置のため main が担う）
---

# Agent 著作規約

## frontmatter 規約

```yaml
---
name: kebab-case-name          # subagent_type の解決キー。カテゴリ移動に強いよう frontmatter で解決する
description: "役割の説明。委譲される場面を具体的に記載。"
model: haiku | sonnet | opus   # 選定基準は下記
tools:                         # 最小権限の原則に従う
  - Read
  - Glob
  - Grep
  # 編集系のみ追加:
  # - Edit
  # - Write
  # - Bash
---
```

description の書き方の詳細（トリガー語・略語・YAML 落とし穴・良い例/悪い例）は `./description-style.md` を参照する。

### model 選定基準

| ユースケース | model |
|-----------|-------|
| 機械的・集計・lint・frontmatter 検証 | `haiku` |
| 読解・生成・レビュー・調査 | `sonnet` |
| 複雑な設計判断・アーキテクチャ | `opus` |

### tools 最小権限

許可ツールは**カテゴリではなく責務**で決める。カテゴリごとの基本形は以下のとおり:

| Agent カテゴリ | 基本の許可ツール |
|-------------|-----------|
| 調査（research/）— 基本は読み取り専用 | `Read`・`Glob`・`Grep` |
| 品質・検証（quality/）— 読み取り専用 | `Read`・`Glob`・`Grep` |
| 作成・編集（author/） | 上記 + `Edit`・`Write`・`Bash` |

ただし **資料収集の成果物をスキルファイルへ書き込む責務を持つ調査 Agent**（例: `reference-researcher`・`reference-updater`。公式ドキュメントを収集して `skills/<name>/references/` 等を作成・更新する）は、research/ 配下でも `Write`・`Edit` を保持してよい。この場合も `Bash` は責務に不要な限り付与しない。

書き込み責務を持たない読み取り専用 Agent は `Edit`・`Write`・`Bash` を **tools リストに含めない**。

#### 例外: Bash を許可する読み取り専用 Agent

以下の場合は、読み取り専用カテゴリ（research/・quality/）でも `Bash` を許可する:

- **機械的検証 Agent** — `ls`・`find`・`readlink` 等のファイルシステム確認コマンドのみ使用。外部サービスへの接続や副作用コマンド（`git commit`・`gh` 等）は禁止。
- **CLI 失敗調査 Agent** — `git`・`gh` コマンドの診断的実行（`--dry-run`・`status`・`log` 等）のみ使用。破壊的操作は禁止。

（本リポジトリの既存 quality 系 Agent — `skill-structure-validator`・`reference-linter`・`plan-verifier` — は Bash を持たない。新設時にこの例外を適用する場合のみ上記に従う。）

このような例外 Agent は本文内に「Bash は〇〇コマンドの診断目的のみ（破壊的操作禁止）」と明記すること。

#### WebFetch / WebSearch を許可する調査 Agent

調査系 Agent（research/）が WebFetch を使用する場合、本文内に **許可ドメイン一覧** を明示すること。共通の許可ドメインは以下のとおり:

- `platform.claude.com` / `code.claude.com`（Claude Code / Claude API 公式）
- `github.com` / `cli.github.com` / `docs.github.com`（GitHub 公式）

これに加えて、**Agent ごとに調査対象ライブラリの公式ドメインを許可リストへ明示して追加できる**（例: `docs.rs`・`developer.android.com`・`reactrouter.com` 等）。追加するドメインは対象ライブラリの公式ドキュメントサイトに限定し、Agent 本文の許可ドメイン一覧に列挙する。

- 内部ネットワーク・特殊用途アドレス（RFC 1918 全域・loopback・link-local・IPv6 ULA・クラウドメタデータエンドポイント）へのアクセスは禁止。範囲の詳細と、名前解決後の IP・リダイレクト先へ同じ拒否を適用する方針は `./security.md` の SSRF 節に従う。

外部 WebFetch より先に、リポ内に公式仕様参照スキル（`anthropic-claude-code`・`anthropic-claude-code-extend` 等）を導入している場合はその `references/` を一次情報として優先参照する。未導入の場合は Anthropic 公式ドキュメントを直接参照する。

## カテゴリ配置

| カテゴリ | パス | 役割 |
|---------|-----|------|
| research/ | `.claude/agents/research/<name>.md` | 調査・情報収集 |
| author/ | `.claude/agents/author/<name>.md` | 作成・編集 |
| quality/ | `.claude/agents/quality/<name>.md` | レビュー・検証 |

## 本文骨子

```markdown
# <Agent 名>

一行の役割説明。

## 役割

（委譲される場面・担当スコープ）

## 対象スコープ

（操作対象パスの一覧）

## 遵守する規約

- `./rule-name.md`（内容）
- `./other-rule.md`（内容）

## 手順 / 観点

### Step 1: ...

## 完了条件

（コマンドは `&&` で繋がず個別実行し、各結果を確認してから次へ進む）

## 報告フォーマット

（markdown テーブル・箇条書きなど）
```

## .claude/ 配下の扱い

`.claude/agents/` 配下のファイルを**作成・編集する Agent 自身**も `./dotclaude-via-temp.md` に従い、`_/dotclaude/agents/` で作成する。直接 `.claude/agents/` へ書き込まず、配置の `mv` は呼び出し元に任せる。

## subagent_type での呼び出し

```
subagent_type: <name>
prompt: |
  目的: ...
  入力: ...
  出力先: ...
```

`name` は Agent frontmatter の `name:` フィールドで解決される。カテゴリパスに依存しないため、カテゴリ間移動後も呼び出しコードの変更が不要。

## 日本語出力

報告・レポートは日本語で記述する（詳細は `./japanese-style.md`）。
