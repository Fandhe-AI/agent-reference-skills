#!/bin/bash
# 使い方: hand_pcheck.sh <out-dir> <category dir>...
# 手書きページの bash フェンスから gcloud コマンド（行継続を結合）を抜き出し、reflect_pcheck.py（同梱 gcloud 593.0.0 の
# パーサーだけ。Run を差し替えて実行しない・API に送らない）で検査する。結果は <out-dir>/pc.out.jsonl と集計。
set -euo pipefail
SS=<SCRATCH>
OUT=$1; shift
mkdir -p "$OUT" "$SS/rv/reflect-work/pc-home" "$SS/rv/reflect-work/pc-cfg"
python3 -I - "$OUT/pc.jsonl" "$@" <<'EOF'
import sys, json, re, glob, os
out = sys.argv[1]; n = 0
with open(out, 'w') as fo:
    for d in sys.argv[2:]:
        for f in sorted(glob.glob(os.path.join(d, '**', '*.md'), recursive=True)):
            L = open(f).read().split('\n'); inb = False; lang = ''; start = 0; buf = []
            for i, l in enumerate(L):
                m = re.match(r'^\s*```(\w*)', l)
                if m and not inb:
                    inb = True; lang = m.group(1); start = i + 1; buf = []; continue
                if inb and re.match(r'^\s*```\s*$', l):
                    inb = False
                    if lang in ('bash', 'sh', 'shell', ''):
                        cur = ''; cl = 0
                        for j, b in enumerate(buf):
                            s = b.strip()
                            if s.startswith('$ '): s = s[2:]
                            if not cur:
                                cl = start + j + 1
                            cur = (cur + ' ' + s) if cur else s
                            if cur.endswith('\\'):
                                cur = cur[:-1].rstrip(); continue
                            c = cur.strip(); cur = ''
                            mm = re.search(r'(?:^|\s)(gcloud\s.*)$', c)
                            if mm and not c.startswith('#'):
                                cmd = mm.group(1)
                                cmd = re.split(r'\s(?:\||&&|;)\s', cmd)[0]
                                fo.write(json.dumps({'file': f, 'line': cl, 'cmd': cmd}) + '\n'); n += 1
                    continue
                if inb: buf.append(l)
print('commands', n)
EOF
env HOME=$SS/rv/reflect-work/pc-home CLOUDSDK_CONFIG=$SS/rv/reflect-work/pc-cfg CLOUDSDK_CORE_DISABLE_PROMPTS=1 \
  CLOUDSDK_COMPONENT_MANAGER_DISABLE_UPDATE_CHECK=1 CLOUDSDK_CORE_DISABLE_USAGE_REPORTING=true \
  /opt/homebrew/bin/timeout 1800 $SS/gcp/sdk/venv2/bin/python -I $SS/rv/tools/reflect_pcheck.py \
  $SS/gcp/sdk593r7/google-cloud-sdk/lib "$OUT/pc.jsonl" "$OUT/pc.out.jsonl" >/dev/null 2>&1 || true
python3 -I - "$OUT/pc.out.jsonl" <<'EOF'
import sys, json, collections
c = collections.Counter(); rows = []
for l in open(sys.argv[1]):
    j = json.loads(l); c[j['res']] += 1
    if j['res'] not in ('OK', 'SKIP'): rows.append(j)
print(dict(c))
for j in rows: print(j['res'], j['file'] + ':' + str(j['line']), j['cmd'][:160], '|', str(j.get('msg', ''))[:220])
EOF
