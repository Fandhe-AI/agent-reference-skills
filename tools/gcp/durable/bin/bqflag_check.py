"""手書きページの bash / shell フェンス中の bq コマンドのフラグを、同梱 bq（gcloud SDK 593.0.0）の help と静的に照合する。
使い方: python3 -I bqflag_check.py <bq binary> <help cache dir> <root>...
- コマンド名: `bq` の後の最初の非フラグ語。フラグ: `--name` / `--noname`（`[no]` 形式の否定）/ `-x` 短縮は対象外。
- 定義集合: `bq help <cmd>` のフラグ + `bq --helpfull` のグローバルフラグ（キャッシュする）。
- 出力: UNKNOWN <page>:<fence 行> <cmd> --flag [ADAPTED]。最後に件数。実行はしない（help の表示だけ）。"""
import os, re, subprocess, sys

B, CACHE, roots = sys.argv[1], sys.argv[2], sys.argv[3:]
ENV = dict(os.environ, HOME=os.path.join(os.path.dirname(CACHE.rstrip('/')), 'sdk', 'home'),
           CLOUDSDK_CONFIG=os.path.join(os.path.dirname(CACHE.rstrip('/')), 'sdk', 'cfg'), CLOUDSDK_CORE_DISABLE_PROMPTS='1')
FLAG = re.compile(r'^\s*(?:-[A-Za-z0-9],)?--(\[no\])?([A-Za-z0-9_\-]+)[:=]', re.M)


def helptext(key, args):
    p = os.path.join(CACHE, key + '.txt')
    if not os.path.isfile(p):
        r = subprocess.run([B] + args, env=ENV, capture_output=True, text=True, timeout=120, stdin=subprocess.DEVNULL)
        open(p, 'w').write(r.stdout + r.stderr)
    return open(p).read()


def flags(txt):
    s = set()
    for neg, n in FLAG.findall(txt):
        s.add(n)
        if neg:
            s.add('no' + n)
    return s


GLOBAL = flags(helptext('_helpfull', ['--helpfull']))
COMMANDS = set(re.findall(r'^([a-z][a-z\-]+)\s{2,}\S', helptext('_help', ['help']), re.M))
cmdflags = {}
c = {'checked': 0, 'unknown': 0, 'nocmd': 0}
for root in roots:
    for d, _, fs in os.walk(root):
        for f in sorted(fs):
            if not f.endswith('.md'):
                continue
            p = os.path.join(d, f)
            L = open(p, encoding='utf-8').read().split('\n')
            i = 0
            while i < len(L):
                m = re.match(r'^(`{3,}|~{3,})(\S*)', L[i])
                if not m:
                    i += 1
                    continue
                j = i + 1
                while j < len(L) and not L[j].startswith(m.group(1)):
                    j += 1
                k = i - 1
                while k >= 0 and not L[k].strip():
                    k -= 1
                ad = ' ADAPTED' if k >= 0 and L[k].startswith('Adapted (not in the official docs)') else ''
                if m.group(2) in ('bash', 'sh', 'shell', 'console', ''):
                    body = '\n'.join(L[i + 1:j]).replace('\\\n', ' ')
                    for line in body.split('\n'):
                        line = re.sub(r'^\s*\$\s', '', line)
                        for seg in re.split(r'\|\||&&|;|\|', line):
                            t = seg.split()
                            if not t or t[0] != 'bq':
                                continue
                            cmd = next((x for x in t[1:] if not x.startswith('-')), None)
                            if cmd not in COMMANDS:
                                c['nocmd'] += 1
                                print('NOCMD', os.path.relpath(p, root) + ':' + str(i + 1), ' '.join(t)[:120] + ad)
                                continue
                            if cmd not in cmdflags:
                                cmdflags[cmd] = flags(helptext(cmd, ['help', cmd]))
                            for x in t[1:]:
                                fm = re.match(r'^--([A-Za-z0-9_\-]+)', x)
                                if not fm:
                                    continue
                                c['checked'] += 1
                                n = fm.group(1)
                                if n not in cmdflags[cmd] and n not in GLOBAL:
                                    c['unknown'] += 1
                                    print('UNKNOWN', os.path.relpath(p, root) + ':' + str(i + 1), cmd, '--' + n + ad)
                i = j + 1
print(c, 'global', len(GLOBAL), 'commands', len(COMMANDS))
