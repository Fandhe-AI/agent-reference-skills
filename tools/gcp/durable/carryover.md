# gcp-* ファミリー横断の持ち越し（2026-12-01 作成）

各ファミリーの todo（apimig/todo.md、data-pipelines/final-todo.md、agent-platform-ml/audit-todo.md 等）から、
スキルの最終 PR 後も残っているものだけを集めた台帳。新しいファミリーに着手する前にここを見る。

## 本文の修正候補（安全・正しさ）
- `read -rs` を後続コマンドと同じ fence に置く型: gcp-devops 2 ページ、fandhe-frontend、inngest、cloudflare-pages（apimig 最終 PR で codex が指摘した型）
- `umask 077` で既存ファイルを上書きする型 → `mktemp` の新規ファイル（apimig で直した型。他スキルは未走査）
- gcp-security `vpc-service-controls-concepts/context-aware-access.md:49` の `accessLevel: \"*\"`（gcp-hybrid-migration は `"*"` に訂正済み）。揃えるか Notes
- gcp-services-index SKILL.md 探索手順 step 4 の文言、gcp-agent-search SKILL.md L82「予定を含む」
- 各 gcp-* SKILL.md の「alpha / beta は NAME と SYNOPSIS のみ」: GA の無いコマンドは EXAMPLES も載る（gcp-devops は #1483 で直した。他スキルは未修正）

## 生成器（次の再生成で他 gcp-* に反映）
- req_of() / pathform_notes の拡張（#1460 r2）。未点検の pathform 候補 149 件
- nextPageToken → pageToken、page_size → pageSize、非推奨の移行先句、HELP_TEXT_FIXES（apimig で追加）
- `esc()` が apigee resourcefiles の正規表現セルで `\!` `\-` のバックスラッシュを落とす（未対応）
- `out/gcp-devops` は device-run 以外 26 ファイルが main より古い。写す前に再生成する
- data-pipelines / agent-platform-ml / ai-apis で足した規則（MIDLINE_EX、_mail_fix、READONLY_NAME_FIXES 等）も他 gcp-* 未反映

## 道具
- quote_vars.py: `NAMES+=` の語全体のクォート、`${ENVS//,/ }` の分割（`$ ` プロンプトは rv/qv-apigee/quote_vars_noprompt.py で修正済み）
- 秘密情報ゲートは `bin-2026-12-01/secret_gate.py` を使う（旧 mkfinal の grep -i 版は fail-open）

## 判断待ち・指摘待ち
- apigee-ops: APIMExtensionPolicy / ApigeeBackendService の作成ページ（twin は落としたもの。今は公式 URL へのリンクのみ）
- apigee-ops #1439 r2 の未対応（decommission-org の helm delete 名、guardrails.image の適用チャート、cassandra nodeSelector）— 指摘されたら対応
- hybrid-migration: image-import / machine-image-import の CMEK ロール付与先（Suspected のまま）

## 2026-12-01 消化
- #1489（4a33ef485、1 ラウンドで指摘 0）: read -rs（gcp-devops 2 ページ。全 gcp-* でほかに該当なし）、gcp-security accessLevel（Notes）、hybrid-migration の five characters、services-index step 4・agent-search L82・gcp-devops の alpha/beta 文（device-run に限定）。umask は該当 0。詳細 `leftovers/report-hand.md`。
- 残: 非 gcp の read -rs 同型（fandhe-frontend 2・inngest 1）、gcp-foundation `workforce-oauth-apps.md` の「newly created」文言（判断待ち）、再生成で preview-examples 規則を広げるときは各 SKILL.md の alpha/beta 文も同じ PR で直す。
- 2026-12-01 regen 計測（leftovers/report-regen.md、道具は durable/regen/）: 全再生成は 3,539 ファイル・約 253 PR、後退 30 ファイル（regress-real.tsv）。**ユーザー決定: esc 修正だけ行い、全再生成は保留。** esc は gen_machine.py に適用（控え bak-leftover/gen_machine.py.20261201-esc）、main の 33 ファイル・66 行は #1490。CLAUDE.md の「次回再生成で反映」記述はそのまま。再開時は先に後退 30 件（(a) compute の <path-to-file> Caution 8 行、(b) 山括弧 3、(c) tensorboard の --labels 結合 3、(d) 引用符内折り返しの runnable form 17）を add_runnable で直す。
- 削除候補: durable/sap/todo.md.bak（main が誤って sed -i.bak を使った残り）、durable/sap/.writetest
- 2026-12-01: #1490（esc 修正、14 スキル 33 ファイル）を指摘 0・CI 全 pass でマージ（d3626636）。生成器 gen_machine.py の esc 修正はローカルに適用済み。
- 2026-12-01: #1491 merged fe88ba95 (read -s own fence), #1492 merged 1f3942d5 (gcp-foundation OAuth file wording). Both: all checks SUCCESS, 0 unresolved threads.
- gflags.py known false positives: `gcloud compute --project X ssh` (global flag before subcommand, verbatim twin) on netweaver-deployment-linux-tf / manual-vm.
