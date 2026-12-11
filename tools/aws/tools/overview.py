"""aws-services-index の概要文の選び方（2026-12-11、PR #2246 の Codex / Antigravity P1: 箇条書きの 1 項目や
リンクだけの行、注意書きを概要にしていた）。smithy.api#documentation を md() した段落列から:
- 「Note:」「Important:」のラベルとその直後の段落を飛ばす
- 箇条書きの行（リンクの URL を除いて "- " で始まる）を飛ばす
- 見出し（リンクの URL を除いて文末記号 . ! ? が無く、":" で終わる導入文でもないもの）を飛ばす。":" で終わる導入文は
  6 語以上で、4 文字以上の小文字始まりの語を含むものだけを文として扱う（"With Application Auto Scaling, you can configure
  automatic scaling for the following resources:"）
- SKIP_PARAS のモデルは、指定した段落を飛ばす（理由は Notes に出す）
最初に残った段落の最初の文（gen_ops.first_sentence）を返す。残らなければ、箇条書きと Note の段落を除いた最初の段落
（見出しだけの文書。verbatim）、それも無ければ None。"""
import re
# モデル id -> (飛ばす段落の先頭の文字列, Notes に出す理由)
SKIP_PARAS = {
    'auto-scaling': ('The [DescribeAutoScalingGroups]',
                     'the paragraph about throttling of `DescribeAutoScalingGroups` that precedes the service description '
                     'in the documentation is skipped'),
}


def _plain(x):
    return re.sub(r'\]\([^)]*\)', ']', x).strip()


def _is_text(x):
    p = _plain(x)
    if not p or p.startswith('- '):
        return False
    if re.search(r'[.!?]["\')\]]*(\s|$)', p):
        return True
    w = p.split()
    return p.endswith(':') and len(w) >= 6 and any(len(t) > 3 and t[0].islower() for t in w)


def overview(doc, sid, first_sentence):
    segs = doc.split('<br>')
    skip = SKIP_PARAS.get(sid)
    i = 0
    while i < len(segs):
        s = segs[i]
        if s in ('Note:', 'Important:'):
            i += 2; continue
        if skip and s.startswith(skip[0]):
            i += 1; continue
        if _is_text(s):
            return first_sentence(s), (skip[1] if skip else None)
        i += 1
    k = 0
    while k < len(segs):
        if segs[k] in ('Note:', 'Important:'):
            k += 2; continue
        if segs[k].strip() and not _plain(segs[k]).startswith('- '):
            return segs[k].strip(), None
        k += 1
    return None, None
