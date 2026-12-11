"""smithy.api#documentation の HTML で、タグとして扱う名前（2026-12-02、試行 PR #1487 の P0-2）。

これ以外のタグの形（<Region>、<account-id>、<my-bucket-name>、XML の例の <name> 等）は本文として残す（gen_ops._H2M）。
一覧は scan_doc_tags.py --all-tags の全モデルの出現（p 759,926、code 294,422、li 84,710、a 67,805、i 26,237 … fullname 212、
replaceable 182、strong 68、h2 30、u 12、br 10）から、HTML / DocBook の書式タグとして使われているものだけを選んだ。
link / examples / request / response / description / title / para 等は出現を見ると XML の例やプレースホルダーなので入れない。"""
KNOWN = {
    'p', 'code', 'li', 'a', 'i', 'ul', 'b', 'note', 'dd', 'dt', 'important', 'dl', 'ol', 'fullname', 'replaceable',
    'strong', 'em', 'u', 'br', 'pre', 'div', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'sup', 'sub', 'span',
    'table', 'thead', 'tbody', 'tr', 'td', 'th',
}
