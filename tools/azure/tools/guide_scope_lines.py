#!/usr/bin/env python3 -I
"""整形済み入力のうち、issue テンプレートの規則で転記に残る部分の行数・バイト数（in-scope）を数える（PR 単位の見積もりの元）。

試行（azure-functions-host-2）で出力 ÷ 入力の比が 0.27〜1.14 とばらつき、低いページは C# / Java 等の pivot を落としたページだった。
そこで「落とす部分を除いた入力」を数え、比 1.0（+ ページの固定部分）で見積もる。落とす部分（テンプレート v2 の規則）:
  - C# / Java / Go の pivot ブロック（`<!-- pivot: ... -->` の名前が csharp / dotnet / java / go で終わるもの。範囲の全部が該当するときだけ）
  - SDK 対象外の言語のタブ（太字ラベル `**C#**` 等から次のラベルか `<!-- tabs-end -->` まで）
  - csharp / cs / java / go / golang のフェンス
  - 画像の行、`## Next steps` / `## Related content` / `## Additional resources` / `## See also` / `## Next step` の節
Usage: python3 -I guide_scope_lines.py <page.md> [...]   （関数 scope_size(path) は guide_units.py から使う）
"""
import re
import sys

# 名前の末尾の語で判定（javascript を java と誤認しない）。PowerShell の pivot（Functions の言語としての PowerShell を含む）は残す
OUT_LANG_PIVOT = re.compile(r"(^|-)(csharp|dotnet|java|go|golang)$", re.I)  # PowerShell は残す（2026-12-02 決定）
OUT_TAB = re.compile(r"^\*\*(C#.*|\.NET.*|Java( .*)?|Go|In-process.*|Isolated worker.*)\*\*$")
OUT_FENCE = {"csharp", "cs", "c#", "java", "go", "golang"}  # 2026-12-02 決定: C# / Java / Go のコードは外す
DROP_SECTION = re.compile(r"^## (Next steps?|Related content|Additional resources|See also)\s*$", re.I)
FENCE = re.compile(r"^\s*(```+|~~~+)\s*([A-Za-z0-9_+#.-]*)")
LABEL = re.compile(r"^\*\*[^*]{1,60}\*\*$")


def scope_size(path):
    return scope_stats(path)[:2]


def scope_stats(path, start=None, end=None):
    """(残る行, 残るバイト, 残るフェンスの数, 範囲内のフェンスの総数)。フェンスが 0 のページはコードの無いページ
    （gcp-architecture と同じ例外）。start / end（1 始まり、両端を含む）を渡すと、pivot・タブ・節の状態はファイル全体で追い、
    数えるのはその行範囲だけにする（分割した長いページの part 行用。guide_check_unit.py の範囲の判定と揃える）。"""
    lines = open(path, encoding="utf-8").read().split("\n")
    lo, hi = (start or 1), (end or len(lines))
    keep_l = keep_b = keep_f = raw_f = 0
    in_f = drop_f = False
    pivot_stack = []
    tab_drop = False
    sec_drop = False
    f_open_in = True
    for no, ln in enumerate(lines, 1):
        b = len(ln.encode("utf-8")) + 1
        inr = lo <= no <= hi
        if not inr:
            # 範囲外の行は数えないが、フェンス・pivot・タブ・節の状態だけは追う
            b = 0
        m = FENCE.match(ln)
        if m:
            if not in_f:
                in_f = True
                drop_f = m.group(2).lower() in OUT_FENCE
                f_open_in = inr
            else:
                in_f = False
                d = drop_f
                drop_f = False
                if f_open_in:
                    raw_f += 1
                if d or tab_drop or sec_drop or any(pivot_stack):
                    continue
                if f_open_in:
                    keep_f += 1
                if inr:
                    keep_l += 1
                    keep_b += b
                continue
        if not in_f:
            s = ln.strip()
            if s.startswith("## "):
                sec_drop = bool(DROP_SECTION.match(s))
                tab_drop = False
            if s.startswith("<!-- pivot:") or s.startswith("<!-- moniker:"):
                # 範囲に複数の pivot が並ぶ（`a,b` / `a || b`）ときは、全部が対象外のときだけ落とす
                names = [x for x in re.split(r"[,|\s]+", s[len("<!-- pivot:"):].replace("-->", "").replace("<!-- moniker:", "")) if x]
                pivot_stack.append(bool(names) and s.startswith("<!-- pivot:") and all(OUT_LANG_PIVOT.search(x) for x in names))
                continue
            if s == "<!-- end -->":
                if pivot_stack:
                    pivot_stack.pop()
                continue
            if s == "<!-- tabs-end -->":
                tab_drop = False
                continue
            if LABEL.match(s) and s.strip("*") not in ("Note", "Tip", "Important", "Warning", "Caution"):
                tab_drop = bool(OUT_TAB.match(s))
            if re.match(r"^\s*!\[", ln) or re.match(r"^\s*\[!\[", ln):
                continue
        if drop_f or tab_drop or sec_drop or any(pivot_stack):
            continue
        if inr:
            keep_l += 1
            keep_b += b
    return keep_l, keep_b, keep_f, raw_f


if __name__ == "__main__":
    for p in sys.argv[1:]:
        print(p, *scope_stats(p))
