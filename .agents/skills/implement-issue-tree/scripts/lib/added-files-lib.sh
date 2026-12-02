#!/usr/bin/env bash
# added-files-lib.sh — observe-pr.sh の added-files モードの判定だけを持つ純関数（source 専用）
#
# PR が新規に追加したファイルを、同じランの先行 PR の追加ファイルと base の既存ファイルに突き合わせ、パスと連番の衝突を数える。
# - 契約: exit せず、git・gh・ネットワークを呼ばない。結果は標準出力と return 値。set -e / set -u / trap / exit は置かない
# - 入力（標準入力の JSON 1 つ）: files {self: {pr, state, added, deleted, truncated}, peers: [{pr, state, added, truncated}…]}、
#   base {"<ディレクトリ>": [名前…]…}（ルートは ""）
# - 連番: basename 先頭の 3 桁以上の数字 + `-` か `_`。日付接頭辞（YYYY-MM-DD 等）は連番にしない。幹: 最初の `.` より前
# - samePath: OPEN の先行 PR が同じパスを新規追加している件数。seqPeer: 同じディレクトリ・同じ連番・別の幹の追加件数
# - seqBase: base の同じディレクトリに同じ連番・別の幹のファイルがある件数（自分が削除する base のファイルは比べない）
# - MERGED / CLOSED の先行 PR は比べない
# - 互換: macOS（bash 3.2）と Linux。jq だけを使う。E2BIG を避けるため JSON は引数でなく標準入力で渡す
# 単体実行しない。run-verified.sh のハッシュ照合は scripts/lib/*.sh も対象。読み込み済み変数でのガードは置かない
# （環境から継承した変数で定義が飛ばされ、偽の関数が使われるのを防ぐ）。

ADDED_FILES_JQ_DEFS='
  def bname: split("/") | last;
  def dname: split("/") | .[:-1] | join("/");
  def datepre: bname | test("^(?:(?:19|20)[0-9]{2}[-_](?:0[1-9]|1[0-2])[-_](?:0[1-9]|[12][0-9]|3[01])|(?:19|20)[0-9]{2}(?:0[1-9]|1[0-2])(?:0[1-9]|[12][0-9]|3[01]))(?:[-_.]|$)");
  def seqno: if datepre then null else [bname | capture("^(?<n>[0-9]{3,})[-_]") | .n] | first // null end;
  def stem: bname | split(".") | first;
  def strs: type == "array" and all(.[]; type == "string");
  def shape: type == "object"
    and (.self | type) == "object" and (.self.pr | type) == "number"
    and (.self.added | strs) and (.self.deleted | strs)
    and (.peers | type) == "array"
    and all(.peers[]; type == "object" and (.pr | type) == "number" and (.state | type) == "string" and (.added | strs));
'

# added_files_numbered_dirs
#   標準入力: files の形の JSON。自分の追加ファイルのうち連番ファイルのディレクトリを重複なく並べた配列を 1 行で出す。
#   形が違う入力は何も出力せず return 1。
added_files_numbered_dirs() {
  jq -ce "${ADDED_FILES_JQ_DEFS}"' if shape then [.self.added[] | select(seqno != null) | dname] | unique else error("shape") end' 2>/dev/null || return 1
}

# added_files_classify
#   標準入力: {files: <files の形>, base: <base の形>}。次のキーを持つ JSON を 1 行で出す（どれも整数か整数の配列）:
#     added（自分の追加ファイル数）・numbered（そのうち連番ファイル数）・samePath・seqPeer・seqBase・
#     pathPeers / seqPeers（samePath / seqPeer が 1 以上の先行 PR の番号。昇順）・truncated（files が 100 件で切れた PR の数）
#   形が違う入力は何も出力せず return 1。
added_files_classify() {
  jq -ce "${ADDED_FILES_JQ_DEFS}"'
    if (.files | shape) and (.base | type) == "object" and all(.base[]; strs) then
      .files as $f | .base as $b
      | $f.self.added as $S
      | [$S[] | select(seqno != null)] as $N
      | [$f.peers[] | select(.state == "OPEN" and .pr != $f.self.pr)] as $P
      | [$P[] | . as $q | {
          pr: $q.pr,
          path: ([$S[] | . as $s | select(any($q.added[]; . == $s))] | length),
          seq: ([$N[] | . as $s | select(any($q.added[];
                    . != $s and dname == ($s | dname) and seqno == ($s | seqno) and stem != ($s | stem)))] | length)
        }] as $per
      | {
          added: ($S | length),
          numbered: ($N | length),
          samePath: ([$per[].path] | add // 0),
          seqPeer: ([$per[].seq] | add // 0),
          seqBase: ([$N[] | . as $s
                    | ($s | dname) as $d
                    | [$f.self.deleted[] | select(dname == $d) | bname] as $del
                    | select(any(($b[$d] // [])[];
                        . as $nm | ($del | index([$nm]) | not) and seqno == ($s | seqno) and stem != ($s | stem)))] | length),
          pathPeers: ([$per[] | select(.path > 0) | .pr] | sort),
          seqPeers: ([$per[] | select(.seq > 0) | .pr] | sort),
          truncated: ([$f.self.truncated, ($f.peers[] | .truncated)] | map(select(. == 1)) | length)
        }
    else error("shape") end' 2>/dev/null || return 1
}
