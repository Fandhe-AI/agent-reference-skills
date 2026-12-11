r"""機械生成ページから gcloud の例を抜き出す（reflect_extract.py の代わり。scratchpad の消失で原本が無いため、出力の形を前例の raw.jsonl / post.jsonl に合わせて作り直した）。
kind: text = ```text フェンス内で行頭が `$ gcloud` の行（行末の `\` で継続行を結合）、text-inline = 同フェンス内で行の途中の `$ gcloud ...`（"Run $ gcloud help for details." 等。参考）、
bash = ```bash / ```sh フェンス内の `gcloud` で始まる行（継続行を結合、`$ ` 接頭辞は外す、`|` / `&&` / `;` の後ろは外す）。
使い方: python3 -I extract_cmds.py <skill references dir>... -o <out.jsonl> [--prefix <page 接頭辞>]"""
import sys, os, re, json, glob, argparse
ap = argparse.ArgumentParser(); ap.add_argument('dirs', nargs='+'); ap.add_argument('-o', required=True); a = ap.parse_args()
n = 0
with open(a.o, 'w') as fo:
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
                    cur = None
                    for b in buf:
                        s = b.strip()
                        if cur is not None:
                            cur = cur + ' ' + s
                        elif lang == 'text':
                            if s.startswith('$ gcloud '):
                                cur = s[2:]
                            else:
                                for mm in re.finditer(r'\$ (gcloud [^\n]*)', s):
                                    fo.write(json.dumps({'page': page, 'kind': 'text-inline', 'cmd': mm.group(1).strip()}) + '\n'); n += 1
                                continue
                        elif lang in ('bash', 'sh', 'shell'):
                            if s.startswith('$ '): s = s[2:]
                            if s.startswith('gcloud '): cur = s
                            else: continue
                        else:
                            continue
                        if cur.endswith('\\'):
                            cur = cur[:-1].rstrip(); continue
                        c = cur.strip(); cur = None
                        if lang != 'text': c = re.split(r'\s(?:\||&&|;)\s', c)[0]
                        fo.write(json.dumps({'page': page, 'kind': 'text' if lang == 'text' else 'bash', 'cmd': c}) + '\n'); n += 1
                    continue
                if fence is not None: buf.append(l)
print('commands', n)
