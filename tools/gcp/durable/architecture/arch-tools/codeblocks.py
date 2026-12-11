"""Usage: python3 -I codeblocks.py <twin dir> -> TSV: path lines fenced indented inline_cmd npx_skills（コード片の 3 分類の材料）。
fenced: 行頭（空白可）の ``` / ~~~ の開き。npx_skills: そのうち本文が `npx skills ...` だけのもの（WAF の google/skills 導入コマンド。コード片として数えない）。
indented: Markdown のインデントコードブロック（空行の後、直前のリスト項目の本文インデント + 4 以上。リスト外は 4 以上）の塊のうち、
先頭行がコマンド・コードの形（CODEISH: gcloud / kubectl / terraform / export / SQL / HCL / YAML / 代入 / コメント等）のものの数。
インデントされた散文（リストの続きの段落の誤検出）は数えない（showind.py で先頭行を目視確認した）。
inline_cmd: インラインコード `gcloud ...` / `kubectl ...` / `terraform ...` / `bq ...` / `gsutil ...` の出現数（参考。ブロックではない）。"""
import os, re, sys
d = sys.argv[1]
LI = re.compile(r"^(\s*)([-*+]|\d+[.)])\s+")
CODEISH = re.compile(r"^\s*(gcloud|kubectl|terraform|export |cd |git |curl|bq |gsutil|helm|docker|npm|npx|pip|python|java |go |sudo|mkdir|cat |echo|SELECT|WITH|INSERT|CREATE|UPDATE|DELETE|ALTER|GRANT|#|\{|\}|module |resource |variable |provider |data \"|output |locals|[A-Za-z_][A-Za-z0-9_.]*\s*[:=]|\$|<|\[|//|import |from |def |\"|-- |Set-|New-|Get-|Add-|Install-|Import-|Invoke-|\.\\|C:\\|dsquery|netdom|ldifde|nltest|repadmin|setspn|\w+\.(sh|py|ps1|exe)\b)")
for f in sorted(os.listdir(d)):
    if not f.endswith(".md"): continue
    ls = open(os.path.join(d, f), encoding="utf-8").read().split("\n")
    fenced = npx = ind = 0; inf = False; ch = None; body = []; ci = 0; prev_blank = True; in_ind = False
    for l in ls:
        m = re.match(r"^\s*(```+|~~~+)", l)
        if m:
            if not inf: inf, ch, body = True, m.group(1)[0], []
            elif m.group(1)[0] == ch:
                inf = False; fenced += 1
                if body and all(re.match(r"^\s*npx skills ", b) for b in body if b.strip()): npx += 1
            continue
        if inf: body.append(l); continue
        if not l.strip(): prev_blank = True; continue
        lead = len(l) - len(l.lstrip(" ")) if not l.startswith("\t") else 4
        mm = LI.match(l)
        if in_ind and lead >= ci + 4: prev_blank = False; continue
        in_ind = False
        if prev_blank and lead >= ci + 4 and not mm:
            in_ind = True
            if CODEISH.match(l): ind += 1
        elif mm: ci = len(mm.group(0))
        elif lead == 0: ci = 0
        prev_blank = False
    s = "\n".join(ls)
    inl = len(re.findall(r"`(?:gcloud|kubectl|terraform|bq|gsutil|helm|docker) [^`]+`", s))
    n = len(ls) - (1 if ls and ls[-1] == "" else 0)
    print(f[:-3].replace("__", "/"), n, fenced, ind, inl, npx, sep="\t")
