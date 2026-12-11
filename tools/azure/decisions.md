# Azure Phase 0 のユーザー決定

## 2026-12-02 ライセンス（phase0-B.md の tier 分類を受けて）

- 確認: `https://learn.microsoft.com/en-us/azure/aks/what-is-aks` の `original_content_git_url` は
  `https://github.com/MicrosoftDocs/azure-aks-docs-pr/...`（非公開）。`MicrosoftDocs/azure-databases-docs` / `azure-ai-docs` /
  `azure-aks-docs` / `azure-security-docs` / `architecture-center` / `azure-management-docs` は `gh api` で 404。
  対照の `MicrosoftDocs/azure-docs` は public / CC-BY-4.0。
- **tier 2（公開リポジトリ・明示ライセンスの無い原本。378 サービス中 112）: 機械生成だけで作る。** MIT の REST spec・az CLI・
  SDK と CC BY 4.0 の組み込みロール一覧から作る機械生成ページのみ収録し、ガイド本文は転記しない（URL と見出しのみ）。
  見積もりの e 案に相当。
- **tier 3: 厳しい方に合わせて転記する。** entra-docs は CC BY 4.0 と MIT の両方を表示、Terraform azurerm provider の docs は
  MPL-2.0 の表示（該当ページに出典とライセンスを明記）を付けて転記する。
- tier 1（公開リポジトリ、文書 CC BY 4.0 / コード MIT）は、描画済みページではなく公開リポジトリの Markdown を `git_commit_id`
  で pin して取る案（phase0-B 提案）を、part A の結果と合わせて確定する。

## 2026-12-02 コーディネーター決定（phase0-A の判断事項 5・6）

- 転記の取得元は Learn の en-us Markdown（`Accept: text/markdown`。`[!INCLUDE]` 展開済み）とし、版の固定・照合は公開ミラーの
  原本（`git_commit_id`）で行う。tier 2（ミラー無し）は転記しないため影響なし。
- 表・見出しを含むページだけ HTML も取得し、`<br>` の連結・H1 の不一致を復元する（全ページ取得はしない）。戻せない箇所は
  目視確認の対象として列挙する。Go のコードは転記しない（SDK 対象外、改行欠落）。版が混ざるページは `?view=` を必ず指定する。
- 未確認の退役状況（Anomaly Detector / Metrics Advisor / Content Moderator / LUIS）は収録前に公式で確認する。

## 2026-12-02 ユーザー決定（Phase 0 ゲート、phase0-summary.md の見積もり第 2 版を受けて）

- **規模: b 案・ガイド全ページ**（約 356 万行・861 PR。PR は 4,500 行 / 340,000 B、部分版 SKILL.md の予約 150 行 / 12,000 B）。
  Learn のガイドは転記可能な全ページ、az は拡張を含む全コマンド、REST は operation と型の表まで（x-ms-examples の JSON 例は入れない）。
  tier 2 の 112 サービスは機械生成のみ。
- **新設提案 14 スキルはすべて採用**（41 スキル、名前は part A の提案どおり）。Databricks は tier 2 のため機械生成のみ。
- **退役告知のあるサービス 13 件は索引のみ**（azure-services-index に退役日・移行先・公式告知文。退役済みは対象外）。
- **組み込みロールは各スキルに載せる**（GCP の iam ページと同型、約 12 万行）。
- コーディネーター決定: ARM テンプレートリファレンス（/azure/templates 44,330 ページ）は今回は対象外（REST 表・Bicep の担当範囲で代替、
  索引に URL）。azurerm docs は tier 3 の決定どおり MPL-2.0 表示付きで全件転記。巨大 az グループと confirm 付き 26 行は Phase 1 で
  公式と照合して確定。

## 2026-12-02 ユーザー決定（ガイド棚卸し・機械生成の結果を受けて）

- **規模: 約 1,370 PR で承認**（ガイド 963 + 機械生成 406 前後）。コーディネーター決定: 自動生成に近い一覧ページ
  （security-controls-policy、release notes、version history）は転記しない。KQL リファレンス（/kusto、1,166 ページ）は
  azure-monitor-insights。/stream-analytics-query は azure-analytics。/sql は Azure SQL として割り当て済みのページのみ（SQL Server
  一般の T-SQL リファレンスは対象外）。/azure/developer の 33 ページは各言語の azure-sdk-* か azure-developer-tools。
  Terraform azurerm provider の docs は azure-terraform（MPL-2.0 表示、機械転記）。
- **コード例の無いガイドページ: gcp-architecture と同じ例外**（公式にコードがある場合だけ載せ、借用・捏造しない）。
- **機械生成ページ: AWS と同じ例外**（REST は仕様から組んだ要求行 = メソッド・パス・api-version、値・本文なし、
  `Generated example (not in the official docs): ...` 行付き。RBAC・索引は公式例が無ければ fence を省く。無関係な借用はやめる）。
- 上の 2 つの例外は AGENTS.md / skill-update-pitfalls.md / CLAUDE.md に規約として足す PR が要る（#1484 の先例）。
- **C# / Java のコードは外す**（Go も外す。CLI・PowerShell・Bicep・JSON・YAML・KQL 等は残す）。
- コーディネーター決定: 担当の無いロール（Reader 等）は azure-rbac-identity。az help の破壊的な例（`--yes`、`az group delete`、
  公開 blob 等）は verbatim のまま、Notes に注意の 1 行を自動で出す。

## 2026-12-02 ユーザー決定（gen3 の結果を受けて）

- **tier 2 の docs 索引（45 サービス・161 ページ、URL と見出しのみ）は azure-services-index へ移す。** 担当スキルには置かない。
  #1506 の例外範囲（rbac・azure-services-index・Learn のガイド）に収まるため規約 PR は不要。check_skills の個別許可
  （kind=nofence）は docs 索引の分を外す。コードの無い azurerm の 1 ページは通常規則（担当範囲内の関連ページから
  `Snippet taken from` で借りる、無ければ統合）で扱う（コーディネーター決定）。
- **azurerm の例の秘密情報らしい値 72 種（228 箇所）はユーザー自身が確認する。** 一覧は `out/gen3-secret-review.tsv`
  （値は伏せた形のみ）。確認が済むまで、該当ページを含む PR は起票しない。

## 2026-12-02 コーディネーター決定（guides-units-v7 の未決点）

- 自動生成に近い一覧ページの除外（前の決定）を次にも適用する: `/policy-reference` の 33 ページ（組み込みポリシー定義の一覧）、
  `guest-configuration-baseline*`、`azure-sdk-library-package-index`。`tables-features` は生成物と確認できない限り残す。v8 を作る。
- 1 つのフェンスだけでページの目安（1,500 行）を超える 5 ページ（ACS の calling quickstart 2 件、Monitor の
  pipeline-configure-legacy / itsm-convert-servicenow-to-webhook、VM の vm-applications-how-to）は、フェンスを分割・省略せず
  1 ページのまま載せる。ページの目安は本リポジトリの慣行で、PR の上限（4,350 行 / 328,000 B）は満たすため。
- Agent Grid の 2 ページは、原本の `ms.service` 等のメタデータと公式の製品説明で担当スキルを決め直す（ネットワーク
  セキュリティ製品なら azure-networking）。azure-foundry-agents に転記できるガイドが残らなければ、機械生成のみのスキルとする
  （Foundry の docs 原本は tier 2）。
- `/stream-analytics-query` は原本が非公開（tier 2）のため転記しない（担当決定は機械生成・索引の担当として残る）。
- `/sql` の追加 0・除外 99、`/azure/developer` の Java / Go 26 ページ除外は既存の決定どおりとして確定。
