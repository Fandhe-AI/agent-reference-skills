# 対象範囲と同梱スクリプトの事前検証

SKILL.md の「前提条件」「同梱スクリプトの場所」の詳細。

## 対象範囲（単一リポジトリ）

- 対象ツリーは**単一リポジトリ内**で完結していること。GitHub の sub-issues はリポジトリを
  跨いで紐付けられるが、本スキルは cross-repository sub-issue を**対象外**とする。
  親リポジトリへの書き込みは本スキルの前提条件（対象リポジトリへの書き込み権限）の
  外側にあり、誤ったリポジトリの同番号 issue を操作する事故を構造的に防ぐため。この契約の実装は `scripts/reassign-sub-issue.sh` の **exit 2 による
  fail-closed**（references/reassign-details.md の「終了コードと result= 行」の表を参照）。exit 2 は gh/jq 不在・未認証・issue
  取得失敗（解消可能な前提不備）とも共有するため、このケースだけ stderr に
  `reason=cross-repository-parent` の安定マーカー行が追加で出る（同じ表を参照）

## 書き込み前の事前検証

- **最初の GitHub 書き込みの前に止める。** 書き込みは、Step 3・4 の `scripts/reassign-sub-issue.sh`、Step 5 の `gh issue create`、Step 6 のラベル付与、Step 7 の分解、Step 7.5 の `scripts/apply-owner-relabel.sh`（承認された owner ラベルの除去と前提の追記）、Step 8 の `scripts/update-root-body.sh`（管理ブロックの初回移行・棚卸し履歴の追記で `gh issue edit` を実行し得る）のうち、最初に実行するものである。Step 3〜7 がすべて対象外でも Step 8 が最初の書き込みになり得るので、Step 8 に入る直前にも同じ事前検証を行う（Step 8 の経路で必要な同梱ファイルは `SKILL.md` と `scripts/update-root-body.sh`）。その直前に、取得元を識別できること、および読み取りだけで行う次の事前検証に通ることを確かめ、通らなければ書き込まずに止めて報告する。Step 5〜7 は素の `gh` のため、Step 8 で初めて `SKILL_DIR` の不備が分かると、ルート本文だけ更新されない途中の状態が残るからである。
  - 事前検証: フェンスと同じ形式の検証（末尾の `/` は 1 つだけ落とす）、`SKILL.md` と `scripts/update-root-body.sh` が、`-f` で通常ファイルであり、かつ `-r` で実行ユーザーが読めること（後続で `bash` が読むため。実行ビットは確認しない）。付け替え用の `scripts/reassign-lib.sh`・`scripts/reassign-sub-issue.sh` は、Step 3 または Step 4 を実行する経路でだけ、その Step のフェンスが確かめる。Step 8 だけで済む経路（付け替えをしない棚卸し）では、この 2 ファイルの欠落・読み取り不可でルート本文の更新を止めない。`scripts/apply-owner-relabel.sh` と、それが読む `scripts/declared-deps-filter.jq` は、Step 7.5 を実行する経路でだけ、そのフェンスとスクリプト自身が確かめる（不備は GitHub への書き込みの前に exit 1 または 2 で止まる）。承認された適用が無い棚卸しでは、この 2 ファイルの欠落で Step 8 を止めない。実行するフェンスを置いた `references/` と `references/fence-*.md` も、`-L` で symlink でないことを確かめ、symlink なら止める。
  - Step 2 の (a)（書き込みに進まない経路）では書き込みが無いので、この事前検証は要らない。
  - `human-blockers.sh` が読む `tree-lib.sh`・`declared-deps-filter.jq` は、スクリプト自身が実体のディレクトリ基準で確かめる（不備は `human-blockers.sh` 内のツリー取得の前に exit 2 となり、Step 9 の報告は「未計測」になる。ただし Step 9 のフェンスは `human-blockers.sh` を起動する前に対象リポジトリを決めるため `gh api "repos/{owner}/{repo}"` を呼ぶので、同梱ファイルの検証で防げるのはスクリプト内のツリー取得だけで、フェンスによる対象リポジトリの読み取りは先に行われる）。Step 9 は読み取りだけなので事前検証には含めない（`human-blockers.sh` 自体の欠落も Step 9 のフェンスが exit 1 で検出し、報告を「未計測」にする。Step 8 までの更新は止めない）。
