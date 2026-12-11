"""architecture の対象接頭辞（navcrawl / links / denom で共用）。docs.cloud.google.com/architecture/** のみ（Architecture Center と Well-Architected Framework）。"""
import re
TGT = re.compile(r"^architecture(/|$)")
COUNT_ONLY = re.compile(r"^$^")
