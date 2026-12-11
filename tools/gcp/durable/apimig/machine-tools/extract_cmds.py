r"""機械生成ページから gcloud の例を抜き出す（reflect_extract.py の代わり。scratchpad の消失で原本が無いため、出力の形を前例の raw.jsonl / post.jsonl に合わせて作り直した。v1 は extract_cmds.v1.py）。
kind:
- text = ```text フェンス内で、行頭の `$ gcloud`、または行の途中の `$ gcloud` で行末が `\` のもの（"Run:        $ gcloud ... \" の形の例）。行末の `\` で継続行を結合し、
  引用符が閉じないまま行が終わるとき（help が引用符の中で折り返した値）は、空行・次の `$` 行の手前まで次の行を空白 1 つで結合する
- text-inline = 同フェンス内で行の途中の `$ gcloud ...` で行末が `\` でないもの（"Run $ gcloud help for details." 等。例ではない）
- bash = ```bash / ```sh フェンス内の `gcloud` で始まる行（継続行を結合、`$ ` 接頭辞は外す、` | ` / ` && ` / ` ; ` の後ろは外す）
使い方: python3 -I extract_cmds.py <skill references dir>... -o <out.jsonl>"""
import sys, os, re, json, glob, argparse, shlex
ap = argparse.ArgumentParser(); ap.add_argument('dirs', nargs='+'); ap.add_argument('-o', required=True); a = ap.parse_args()

def unclosed(c):
    try:
        shlex.split(c); return False
    except ValueError as e:
        return 'No closing quotation' in str(e)

n = 0
with open(a.o, 'w') as fo:
    def emit(page, kind, cmd):
        global n
        fo.write(json.dumps({'page': page, 'kind': kind, 'cmd': cmd}) + '\n'); n += 1
    for d in a.dirs:
        skill = os.path.basename(os.path.dirname(os.path.abspath(d)))
        for f in sorted(glob.glob(os.path.join(d, '**', '*.md'), recursive=True)):
            page = skill + '/' + os.path.relpath(f, d)
            L = open(f, encoding='utf-8').read().split('\n'); fence = None; lang = ''; buf = []
            for l in L:
                m = re.match(r'^(`{3,})(\w*)\s*$', l)
                if m and fence is None:
                    fence = m.group(1); lang = m.group(2); buf = []; continue
                if fence is not None and l.strip() == fence:
                    fence = None
                    i = 0
                    while i < len(buf):
                        s = buf[i].strip(); i += 1
                        if lang == 'text':
                            if s.startswith('$ gcloud '):
                                cur = s[2:]
                            else:
                                mm = re.search(r'\$ (gcloud .*)$', s)
                                if not mm:
                                    continue
                                if not s.endswith('\\'):
                                    emit(page, 'text-inline', mm.group(1).strip()); continue
                                cur = mm.group(1)
                        elif lang in ('bash', 'sh', 'shell'):
                            if s.startswith('$ '): s = s[2:]
                            if not s.startswith('gcloud '): continue
                            cur = s
                        else:
                            continue
                        while True:
                            if cur.endswith('\\') and i < len(buf):
                                cur = cur[:-1].rstrip() + ' ' + buf[i].strip(); i += 1; continue
                            if unclosed(cur) and i < len(buf) and buf[i].strip() and not buf[i].strip().startswith('$'):
                                cur = cur + ' ' + buf[i].strip(); i += 1; continue
                            break
                        c = cur.strip()
                        if lang != 'text': c = re.split(r'\s(?:\||&&|;)\s', c)[0]
                        emit(page, 'text' if lang == 'text' else 'bash', c)
                    continue
                if fence is not None: buf.append(l)
print('commands', n)
