#!/usr/bin/env python3
"""SAR Markdown の action 表で、action 名のリンク先が API Reference の operation ページかを判定する（2026-12-02）。

呼び出し元: md_ops.opmap（operation -> IAM action の対応の検証）、check_op_actions.py、measure_op_links.py。

SAR の「Actions defined by <service>」表では、多くの action 名が API Reference の operation ページにリンクしている
（例: s3:PutAccountPublicAccessBlock -> https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutPublicAccessBlock.html）。
このリンクは「その action がどの API のどの operation の権限か」を SAR 自身が示す、operation 単位の明示の対応になる。
ページ名は API_<operation>.html か API_<名前空間>_<operation>.html（同じ API Reference に複数の API が同居する場合。
S3 の control_ = S3 Control、waf の wafRegional_ 等）。ここでは (URL のディレクトリ, 名前空間) を「名前空間キー」とし、
operation 名と組で返す。ディレクトリが無い相対リンク（API_GetBlobDifferences.html）や ${APIReferenceDocPage} の
プレースホルダーは、その文字列をそのままディレクトリとして扱う（同じ書き方どうしだけが同じキーになる）。"""
import re

_PAGE = re.compile(r'^(?P<dir>.*?)API_(?P<rest>[A-Za-z0-9_-]+)\.html?(?:#.*)?$')


def link_of(url):
    """(名前空間キー, operation 名) か None。名前空間キーは (ディレクトリ, 名前空間)。operation 名は大文字で始まる語。"""
    if not url:
        return None
    m = _PAGE.match(url.strip())
    if not m:
        return None
    rest = m.group('rest')
    ns, _, op = rest.rpartition('_')
    if not re.fullmatch(r'[A-Z][A-Za-z0-9]*', op):
        return None
    return (m.group('dir'), ns), op
