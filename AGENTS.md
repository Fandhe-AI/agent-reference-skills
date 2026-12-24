# AGENTS.md

## 文書の位置づけ

本リポジトリで作業するすべての AI エージェント・人間レビュアーが共通で用いるレビュー観点集。
ai-review（provider: codex）による PR 自動レビュー（`.github/workflows/ai-review.yml`。
Fandhe-AI/actions の reusable workflow を `@latest` で呼び出す wrapper）は、PR の base コミットの本ファイルを
レビュー基準として読む。運用ガイドの正は `CLAUDE.md`、著作規約の詳細は `.claude/rules/`
（`skill-anatomy.md` / `reference-template.md` / `description-style.md`）を参照し、
本書は重複させずレビュー判定基準に絞る。

本リポジトリの `skills/` は `npx skills add Fandhe-AI/agent-reference-skills` で
**組織内の多数のリポジトリへ配布される参照スキル集（110 スキル）**である。ここでの
誤情報・危険なコマンド例は導入先すべてへ伝播するため、通常のリポジトリより厳しい
基準でレビューする。

## 優先度の定義

| 優先度 | 意味 | 扱い |
|--------|------|------|
| P0 | マージブロック。導入先への危険コマンド・誤情報の伝播に直結 | 修正までマージ不可 |
| P1 | 強く推奨。書式規約・構造規約・棲み分け設計への違反 | 原則修正してからマージ |
| P2 | 提案。可読性・発火率・索引整備の改善 | 任意（コメントのみ） |

## 1. セキュリティ観点

- **危険なコマンド例の混入（P0）**: `scripts/` / `samples/` / SKILL.md のコマンド例へ
  `--no-verify`・force push・`rm -rf` の広域削除・`sudo` 常用・
  `curl | sh` 形式の未検証実行・TLS 検証の恒常的無効化を含めない。
  外部由来文字列を展開するシェル例は `"${var}"` 形式でクォートする
- **秘密情報の混入（P0）**: 実 API キー・実トークン・内部 URL をリファレンス・
  サンプル・スクリプトに書かない（例示はプレースホルダ・ダミー値に限る）
- **出典の偽装・捏造（P0）**: 存在しない API・シグネチャ・オプションの記載。各ページの
  出典（source URL）は公式ドキュメント・公開ソースに限り、取得不能なページを
  推測で埋めない（WebFetch 要約器の幻覚・切断への対処は `CLAUDE.md` Conventions の
  定石に従う）
- **プロンプトインジェクション（P0）**: リファレンス本文・description へ、読み込んだ
  エージェントの挙動を変える指示（レビュー回避・承認スキップ・別リポジトリへの操作等）を
  埋め込まない
- **CI・ワークフローの改変（P1）**: reusable workflow・actions の SHA 固定を `@main` 等へ
  緩める変更、`permissions` の拡大、構造検証（`.github/scripts/check-skill-structure.sh`）・
  lint の弱体化

## 2. アーキテクチャ・設計整合の観点

- **スキル構造規約（P1）**: `skills/<name>/` は SKILL.md（frontmatter: `name` =
  ディレクトリ名・`description`・`user-invocable`）+ `references/`（+ 任意の `samples/` /
  `scripts/` / `rules/`）の構成に従う（`.claude/rules/skill-anatomy.md`）。SKILL.md 本文は
  ディレクトリツリー・探索手順・タスク → カテゴリ → README のマッピング表を含む。SKILL.md が 30KB を超える
  スキルは、ツリー・マッピング表・収録範囲・鮮度などの探索ガイドの節（または表・一覧の一部の行）を、スキル直下の補助ファイル
  （`layout.md` / `task-map.md` / `coverage.md` / `freshness.md`。`references/` には置かない）へ原文のまま
  分けてよい。その場合も、探索手順と他スキルとの使い分けは SKILL.md に残し、SKILL.md が各補助ファイルを
  読む条件つきで指す（概要・元の節の中の 1 行か、`## 補助ファイル` の索引表）。検査ツールが SKILL.md 内を
  要求する帰属表示・ライセンス節（`aws-*` の `## 出典・ライセンス・改変`・`azure-*` の `[LICENSE.md]` リンク）と
  収録件数の総数行は移さず SKILL.md に残す。補助ファイルの件数は SKILL.md・表の行数と一致させる。ツリー・マッピング表が SKILL.md にも
  補助ファイルにも無い、補助ファイルへの導線・読む条件が無い（索引なし）、リンク先が存在しない、
  補助ファイルが `references/` にある・30KB を超える・分けるときに内容を書き換えている場合は引き続き P1 で指摘する。
  分けた後に、事実・件数・鮮度・版の注記を実態に合わせて更新することは、この違反に当たらない（2026-12-24 のユーザー判断）。
  **適用範囲はリファレンス型スキル置き場の `skills/` のみ**。`.agents/skills/` は
  Fandhe-AI/agent-cli-skills から `npx skills add` で取り込む**運用スキルの配布版**であり、
  源泉リポジトリの規約（単一 SKILL.md + 任意の `sample/` / `script/`。`references/` なし）に
  従うため本規約の対象外とする（構造の指摘は源泉リポジトリ側で行う。CI の
  `.github/scripts/check-skill-structure.sh` も `skills/` のみを検証対象とする）
- **ページテンプレート準拠（P1）**: 個別リファレンスは `# Name` → `## Signature / Usage` →
  `## Options / Props` → `## Notes` → `## Related`、カテゴリ README は索引表
  （`| Name | Description | Path |`）の書式に従う（`reference-template.md`）。
  空セクションは省略、コード例は最小 1 スニペット。例外は `gcp-architecture`（Google Cloud
  Architecture Center と Well-Architected Framework の設計ガイド）のみで、公式ページ自身にコードがある
  ページだけにコードを載せる（公式ページはほぼ散文で、担当範囲内に借りられる関連コードも無いため。
  2026-11-30 のユーザー判断）。免除するのはコード例の有無だけで、このスキルでも無関係なページからの
  コードの借用は P1、コードの捏造（存在しない API・シグネチャ・オプション・コマンドの記載）は
  「出典の偽装・捏造」として P0 で指摘する。`aws-*` の機械生成ページ（`references/api/` と
  `references/iam-actions/`。`api-models-aws` と SAR の Markdown から生成）にも 2 つの例外がある
  （2026-12-01 のユーザー判断）。(1) 公式の例（モデルの `smithy.api#examples`）が無い operation では、
  モデルの protocol と `http` trait から組んだ要求行を fence にしてよい。直前に
  `Generated example (not in the official docs): ...` 行を置く。中身はメソッド・URI・`X-Amz-Target`、
  awsQuery / ec2Query の `Action=<operation>&Version=<API version>` だけとし、利用者の値や本文は入れない。
  （`api-models-aws` の commit `5f67801` では 20,434 operation のうち公式例を持つのは 2,718 で、452 サービス中
  319 は公式例が 1 つも無い。docs 側の API Reference も operation ごとの例は一部に限られ、別 operation の例の借用は
  無関係な借用になるため。要求行の各要素はモデルの trait に一致することを生成器と `check_skills.py` で照合する）
  (2) `iam-actions` ページは、そのサービス自身のドキュメントにポリシー例が無い場合に限り fence を省いてよい
  （出典の Service Authorization Reference はアクション・リソース型・condition key の表だけでコードを含まず、
  ポリシー例が見つかるサービスは標本で約半数（30 prefix 中 14）。残りは無関係なページからの借用か捏造でしか
  fence を満たせず、どちらも禁止のため。免除するのは fence の有無だけで、例があるサービスは必ず
  `Snippet taken from <URL>` で載せ、無関係な借用は P1 のまま）。
  この 2 つの範囲を超える生成（値・本文・ポリシー JSON を作る等）は P0 で指摘する。
  `azure-*` にも 2 つの例外がある（2026-12-02 のユーザー判断）。(1) Microsoft Learn から転記するガイドページは
  `gcp-architecture` と同じく、公式ページ自身にコードがあるページだけにコードを載せる（転記対象 15,495 ページ中
  6,746 ページは公式ページにコードが無く、借用か捏造でしか fence を満たせないため）。C# / Java / Go のコードは
  対象言語外として転記しない。(2) 機械生成ページのうち `references/rest/` は、公式例（仕様の `x-ms-examples`）を
  載せない決定のため、`Azure/azure-rest-api-specs` の仕様から組んだ要求行（メソッド・パス・`api-version` だけで、
  利用者の値や本文は入れない）を `Generated example (not in the official docs): ...` 行付きで fence にしてよい。
  `references/rbac/` と `azure-services-index` のページは、公式例が無ければ fence を省いてよい。どちらも免除するのは
  fence の有無だけで、無関係なページからの借用は P1、範囲を超える生成と捏造は P0 のまま
  `gcp-*` にも 4 つの例外がある（2026-12-11 のユーザー判断。(1)〜(4) の範囲だけで、これ以外の生成は P0）。
  (1) 機械生成ページのうち `references/rest-schemas/**` は、
  公式にコード例が無いスキーマ型について、Discovery document のフィールド型から生成した JSON を fence にしてよい。
  範囲は `### Shape of <Type>`（フィールドの型を値に見立てた形）と `### Example <Type> value`（型から機械的に決めた
  ダミー値入りの例）の 2 節だけで、各 fence の直前に `Generated from the Discovery schema (not in the official docs): ...` または
  `Generated from the field types (not in the official docs): ...` の行を置く。値は型から決める（空文字列・`0`（説明が正の値だけを
  許すときは `1`）・`false`・空の配列とオブジェクト・enum の先頭値（既存データを上書きする `WRITE_TRUNCATE` と、
  既定が `WRITE_TRUNCATE` になると Discovery document に書いてある先頭の `*_UNSPECIFIED` だけは飛ばし、
  fence の直前の行に明記する。ほかの `*_UNSPECIFIED` は飛ばさない）・必須の文字列にはフィールド名由来の大文字のプレースホルダー）もので、
  実在する値・資格情報・秘密は入れない。JSON の形を示すだけで、そのまま送る要求ではない（行の文言にも書く）。
  表の型の定義に無いフィールド・値は作らない。
  続く (2)〜(4) も公式例が無い場合に限り fence にしてよく、公式例がある場合は公式例を優先し、生成例は足さない。
  (2) `references/rest/**` の `### Example request`: Discovery document から組んだ HTTP の要求行（メソッド・パス・
  Host・`Authorization` の `ACCESS_TOKEN` だけで、値・本文は入れない）。直前に `Generated from the Discovery entry of
  <method id> (not in the official docs); ...` の行を置く。(3) `references/iam/**` の生成例（ロール定義を読む `gcloud iam roles describe <role>` と、そのページのロールを
  プロジェクト・組織・サービス固有リソースに付与する `add-iam-policy-binding` の 2 形だけ。生成元はそのページの IAM ロール表）: 直前に
  `Generated example (not in the official docs) ...` の行を置き、メンバー・対象 ID はプレースホルダーにする。(4) `references/gcloud/**`（`gcp-cli` は `references/commands/**`）のうち、公式 `gcloud help` に
  EXAMPLES が無いコマンドの、SYNOPSIS から組んだ最小例: 直前に `Adapted (not in the official docs): minimal example built
  from the SYNOPSIS (the help has no EXAMPLES); ...` の行を置き（既存ページの書式に揃える。公式 help に無い例である旨を行が明示する）、SYNOPSIS が必須とする引数・フラグだけをプレースホルダーで渡す。
  いずれも値・資格情報・秘密・本文は入れない。範囲外の生成は、メンテナーのローカルツール `_/tools/gcp/check_gcp_skills.py`（`.gitignore` 対象で CI には無い）で検出する。
  範囲を超える生成（値・本文の作り込み等）は P0、無関係なページからの借用は P1 のまま
- **gcloud の help 本文は CI が公式の help と照合する**（2026-12-24 のユーザー判断）: `gcp-*` の `references/gcloud/**` を変える PR では、
  必須チェック「Skill tests (node:test)」の中の `.github/scripts/gcloud-help-check/check.py` が、ページに書いた版の公式 gcloud から生成した
  help と、help の囲み（`text` の fence で 1 行目が `NAME`）を照合し、原文に無い差があれば失敗する。このチェックが成功した head では、
  次の範囲の文について、原文との不一致を具体的に示せない「公式に無い」「捏造」という指摘を P0 / P1 にしない。
  - 範囲: その PR で変わった囲みと、出典の版が変わったページの全部の囲みの、本文だけ
  - 範囲外（従来どおり指摘する）: 変わっていない囲み（件数を出すだけで落とさない）、囲みの外（導入文・`Adapted` などの注記・表・bash の例・
    Notes）、検査が認めた差とその理由、`exceptions.tsv` の行、gcloud 以外のページ、手書きのページ
  - 公式の help との食い違いを具体的に示した指摘は、範囲内でも有効とする
  - この検査（`check.py`・`versions.json`・`exceptions.tsv`・`ci.yml` のこの検査の部分）を変える PR では、その PR 自身の結果を
    指摘しない根拠にしない
- **言語規約（P1）**: description・エージェント定義は日本語、リファレンス本文は
  出典公式ドキュメントの言語（通常は英語。fandhe-frontend / fandhe-backend は日本語）。
  `supabase` は例外で、公式は英語だが本文は日本語（一部に英語のページもある）。個別のページだけを翻訳し直さない
  （根拠は `docs/skill-conventions/renames-and-language.md`）
- **キーワード衝突の棲み分け（P1）**: 同名 API を持つスキル間（ark-ui / chakra-ui /
  fandhe-frontend、`android-*` / `apple-*` / `windows-*`、`openai-*` / `anthropic-*` 等）の
  棲み分け設計（description 先頭 disambiguator・`## Notes` の距離線・README レベル
  距離線）を弱める変更、統合禁止とされた同名別 API ページのマージは指摘する
  （詳細は `CLAUDE.md` Conventions）
- **クロススキル相対リンクの禁止（P1）**: `../../../<other-skill>/...` 形式のリンクは
  スキルが個別インストールされると必ず切れるため使わない。他スキルへの言及は
  プレーンテキストのスキル名で行う
- **`.claude/` 編集手順（P2）**: `.claude/` 配下の編集は `_/dotclaude/` ステージング経由
  （`dotclaude-via-temp.md`）

## 3. 再利用・アセット化の観点（重点）

- **導入先非依存性（P1）**: スキル本文へ特定の導入先リポジトリの固有事情・固有パスを
  ハードコードしない。スキルは symlink / copy どちらの導入形態でも成立する
  自己完結構成を保つ
- **description の発火率（P1）**: description は導入先での自動発火の唯一の手がかり。
  主導語・別名・代表 API 名を含め、長さ・YAML `#` の落とし穴等の規約
  （`description-style.md`）に従う。発火率を下げる安易な短縮・キーワード削除は指摘する
- **鮮度と出典の追跡可能性（P1）**: 各ページは出典 URL を保持し、`/update-skill` による
  最新ドキュメントとの差分更新が機械的に行える状態を保つ。バージョン固有情報
  （deprecated・改名・廃止予定）は `## Notes` に明記し、古い情報を無言で残さない
- **索引の同期（P2）**: ページ追加・削除時はカテゴリ README の索引表・SKILL.md（補助ファイルに分けた
  スキルは `layout.md` / `task-map.md`）のツリー / マッピング表・`CLAUDE.md` の Current Skills 件数と `docs/skills-list.md` の一覧を同時に更新する
- **skills-lock 互換（P2）**: 導入先の `skills-lock.json`（sync-skills-lock）に影響する
  変更（スキルの改名・削除）は破壊的変更として PR に明記する

## リポジトリ固有の観点

- **委譲体制の維持（P1）**: 読み取り専用エージェント（skill-coverage-analyzer /
  skill-structure-validator / reference-linter / plan-verifier）へ Write/Edit/Bash を
  付与する変更は責務境界の破壊として指摘する
- **モデル配分（P2）**: opus はコスト境界のある横断分析のみ・sonnet は調査/著作/検証・
  haiku は機械的チェックという配分（`CLAUDE.md`）と整合させる
- **コミット規約（P2）**: 日本語 Conventional Commits。`--no-verify` の使用を促す・
  前提とする記述は P1

## Fandhe-AI/actions の参照方式（@latest）

2026-08-18・オーナー判断。`Fandhe-AI/actions`（組織内の上流リポジトリ）への `uses:` 参照は
可変タグ `@latest` を使う。本書の「SHA 固定」に関する観点は**第三者 action にのみ**適用し、
`Fandhe-AI/actions` への `@latest` 参照・SHA pin の除去を指摘しない。`latest` は上流の
`.github/workflows/move-latest-tag.yml` が main への push ごとに付け替える。
