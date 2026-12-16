# base CI プローブの判定表と不成立時の扱い

本書は [automerge-design.md](../automerge-design.md)（索引）から分けた主題別ファイル。base CI プローブの判定表・集計対象・不成立時の扱い（3 択）・サーバー側 auto-merge の repo 設定を置く。他のファイルの節を指すときはファイル名と節名で書く。

### 補償策の成立確認（base CI プローブ）（続き: 判定表と不成立時の扱い）

  判定は以下の表に従う。

  各行は上から順に評価し、最初に条件が一致した行の判定を採用する（下の行の条件は
  「それより上のすべての行の条件が成立しなかった」ことを前提とする。特に `red` 行は
  `required_missing != []` の場合には成立せず、その場合は下の「補償策不成立」行が
  先に一致するため、`required_missing` が空でない状態のまま `red` 判定になることはない。
  同様に `failed >= 1` は `unknown` の値によらず `red` 行が先に一致する — `unknown` 行を
  `failed` 行より先に置くと、両方が正の場合に実測された失敗（`failed`）が「合否不明」に
  丸められ、実際に壊れている base を「再測すればよい」判定不能へ誤分類してしまうため、
  `failed`（実測された不合格）を `unknown`（合否に分類できない conclusion）より優先して
  評価する）。

  | 条件（上から順に評価） | 判定 | 意味 |
  |------|------|------|
  | `push_total == 0` | 補償策不成立 | push トリガ workflow が無い / `paths` フィルタで除外された（`push_total` は必須外を含む push run 全件で判定する。「push CI の構造的不在」検出はこの全件基準でのみ意味を持つ） |
  | 取得件数が 100 件に到達 | 判定不能 | 取得範囲外に失敗・未完了 run がある可能性を排除できない |
  | 権限・API 障害で判定に到達できない | 判定不能 | 記録して再測する（green にも不成立にも倒さない） |
  | `push_total >= 1` かつ `required_missing != []` | 補償策不成立 | push run はあるが必須 workflow の一部が起動していない（軽量 workflow のみ成功等）。`failed`/`incomplete`/`unknown` の値によらずこの行が優先し、green にも red にも倒さない |
  | `push_total >= 1` かつ `required_missing == []` かつ `incomplete >= 1` | 未完了 | 必須 workflow の run（`required_push_total` 件）に未完了が残る。完了を待って再測する（green と扱わない） |
  | `push_total >= 1` かつ `required_missing == []` かつ `incomplete == 0` かつ `failed >= 1` | red | 必須 workflow は全件起動しており補償策は成立するが、必須 workflow の run に失敗が含まれ base が壊れている。`unknown` が同時に正でもこの行が優先する（実測された失敗を合否不明へ丸めない） |
  | `push_total >= 1` かつ `required_missing == []` かつ `incomplete == 0` かつ `failed == 0` かつ `unknown >= 1` | 判定不能 | 必須 workflow の run に合否分類できない conclusion（`neutral`/`skipped` 等）が混在し、かつ実測された失敗はない。green へ倒さない |
  | `push_total >= 1` かつ `required_missing == []` かつ `failed == 0` かつ `incomplete == 0` かつ `unknown == 0` | green | 必須 workflow が全件起動し尽くし、その run（`required_push_total` 件）全件が健全に完了。**必須外 run の結果（skipped/neutral/失敗を問わず）は判定に影響しない**。補償策が成立し base は健全 |

  **集計対象は前段で `id` 解決した必須 workflow の run（`$rp`）に限る。** `failed`/`incomplete`/`unknown` はいずれも `$rp` のみを走査し、必須集合に含まれない run（必須外の `paths` フィルタ付き軽量 workflow 等）は `push_total`（全 push run件数。構造的不在検出専用）を除き集計に含めない。これにより、必須外の workflow が `skipped`/`neutral` で完了しても green 判定を妨げない。一方、**必須 workflow 自身**の run が `skipped`/`neutral` で完了した場合は `$rp` 内で引き続き `unknown` に計上し、厳格側の判定（green へ倒さない）を維持する。`push_total`（全 push run。`$p` の件数）と `required_push_total`（必須 run のみ。`$rp` の件数）は出力レベルで区別する。

  `failed` は `cancelled` / `timed_out` / `action_required` / `startup_failure` / `stale` を失敗側に数える。**合格（green への算入）は `success` のみに限定する**。`neutral` / `skipped` は失敗側にも算入しないが合格側にも入れず `unknown` 側へ計上する（意味的コンフリクト検出の補償策としては「本当に実行され成功した」ことの確認が目的であり、`neutral`/`skipped` は「実行されたが判定不能」を意味するため green へ倒さない。SKILL.md の CI 全 green 判定が任意チェックの `skipped`/`neutral` を許容するのとは前提が異なる — こちらは必須 workflow の健全完了を確認する補償策であるため厳格側に倒す）。`required_missing` は必須集合の各 workflow を、実際に push イベントで観測された run の `workflowDatabaseId` 集合と id 突き合わせした結果、対応する run が見つからなかった名前の一覧であり、空配列であることは「必須 workflow（同定済みの id が一致する run に限る）が全件起動した」ことの直接証拠になる（個々の workflow ごとの conclusion 追跡は不要 — 必須 run の `failed`/`incomplete`/`unknown` が 0 であれば、起動した必須 workflow の run 全件が `success` で完了したことを意味する）。
- **不成立時の扱い（3 択・順に推奨）**:
  1. マージ先ブランチへ push トリガの最低限のビルド/テストを追加する（`paths` フィルタで除外されないことをプローブで実測確認する）。これが本則。
  2. `autoMerge: true` を使わない（マージ可能状態で停止し人間がマージする）。補償策不成立のリポでは既定の非 opt-in 運用を推奨とする。
  3. やむを得ず `autoMerge: true` を使う場合は「補償策 適用外」であることを記録したうえで、ラン完了後に **base を最新化した状態での検証を最低 1 回** 実施する（例: マージ後の base から一時ブランチを切って PR CI を 1 回起動し、意味的コンフリクトの有無を確認する）。実施も記録もしない運用は選択肢に含めない。
- **実測記録の陳腐化に関する注意**: リポジトリ構成は変わるため、判断は測定日付とセットで記録し、`autoMerge` 運用を開始・再開するたびに再測する。

サーバー側 auto-merge 運用ではさらに **repo 設定で auto-merge を許可**する（Settings → General → Allow auto-merge）。なお upstream（Fandhe-AI/agent-cli-skills）の `https://github.com/Fandhe-AI/agent-cli-skills/blob/main/docs/implement-issue-tree/auto-merge-sample.yml`（`docs/implement-issue-tree/auto-merge-sample.yml`）は `branch-protection-strict.md` の「branch protection」節の要件のうち **required checks >= 1・非 author 必須承認 >= 1・dismiss stale reviews・適用全 ruleset の bypass actor ゼロ・required conversation resolution 有効・`REQUIRED_EXTERNAL_CHECKS`（外部レビュー App の check context 名 + App ID の組）の required checks への App 束縛付き包含、の 6 点を arm 前に API で実測検証し、未構成・検証不能なら arm しない（fail-closed）**（strict 適用は検証しない〔G8 は欠番〕。`branch-protection-strict.md` の「strict を G0 の要件にしない理由」参照）。classic branch protection は `enforce_admins` が有効かつ明示 bypass 経路（`bypass_pull_request_allowances` / `restrictions` の users / teams / apps）が存在しない場合のみ認可入力として採用し（G7。キー欠落または null = 未設定の正常応答のため通過（`restrictions` は未設定時 null が正常応答）、object は全リストが空配列の場合のみ通過）、また読み取り API が管理者権限を要求し workflow の `GITHUB_TOKEN` では読めないことがあるため、**ruleset での構成（bypass actor なし）を推奨**する（実効ルール API は読み取り権限で取得できる）。ruleset 運用ではさらにリポジトリ secret **`AUTOMERGE_RULESET_TOKEN`**（Administration: read のみの fine-grained PAT / GitHub App token。write 不要。org 継承 ruleset を使う場合は組織レベルの Administration: read も併せて付与）の設定が必要で、ruleset が 1 件以上適用されるのに未構成だと G4（ruleset 詳細の bypass actor 検証）が検証不能となり一切 arm されない（fail-closed）。適用 ruleset が 0 件（classic のみで G1〜G3 充足。enforce_admins 必須）の運用ではこの secret は不要（G4 は空充足で通過）。なお workflow のトリガーは `schedule`（cron）+ `workflow_dispatch` のみの cron スイープ方式とし、`pull_request` / `pull_request_target` は使わない（PR イベントを契機に secrets 付きジョブを起動する構造自体を排除する。`delegation-and-client-design.md` の「自動マージのサーバー側委譲と merge-guard hook」節参照）。加えてリポジトリ設定変数 **`TRUSTED_AUTHOR`**（automation identity の login。未設定ならスイープは何もしない）・**`AUTOMERGE_OPTIN`**（文字列 `true` を設定しない限り job ごとスキップされる明示 opt-in ゲート）・**`AUTOMERGE_RUNNER`**（runner ラベル。フォールバックなしのため未設定では job が起動しない）の 3 つの設定が必要で、いずれか未設定なら動かない（fail-closed）。workflow 内でリポジトリのコードを checkout・実行してはならない。
