# Step 2 の子の照合のヘルパー

```bash
# 取得した sub-issues と total の照合用ヘルパー。呼び出し元は Step 2 の再判定（Step 7.5 の前のやり直しを含む）。
# 入力は fetch_tree の出力のその親の .children（fetch_sub_issues の出力と同じ REST 形の配列）で、非信頼データのため jq だけで扱い、シェルへ展開しない。

# 子のうち repository_url がルートと同じもの（大小無視）の number を 1 行 1 件で出す。
# ROOT_REPO_URL が空・入力が配列でなければ非ゼロ。repository_url が無い・文字列でない子は出さない（fail-closed）。
same_repo_numbers() {
  local ROOT_RU="${1:-}"
  [ -n "${ROOT_RU}" ] || return 1
  jq -r -s --arg ru "${ROOT_RU}" '
    if all(.[]; type == "array") then
      .[][] | select((.repository_url | type) == "string" and (.repository_url | ascii_downcase) == ($ru | ascii_downcase)) | .number
    else error("not an array") end'
}

# 取得した子が全件か。引数 total は、取得の前と後に読んだ値が一致したときだけ渡す。
# total が非負整数でない・id が数値でない・重複がある・件数が total と違えば非ゼロ。
children_complete() {
  local TOTAL="${1:-}"
  [[ "${TOTAL}" =~ ^(0|[1-9][0-9]*)$ ]] || return 1
  jq -e -s --argjson t "${TOTAL}" '
    if all(.[]; type == "array") then
      ([.[][]] | (all(.[]; (.id | type) == "number") and (map(.id) | unique | length) == length and length == $t))
    else error("not an array") end'
}
```
