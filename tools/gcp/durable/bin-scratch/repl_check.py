"""読み取りのみ: rest / rest-schemas の置換先の行（表のセルと Notes）が、新しい規則（移行先を述べる文の中の名前だけ）で残るかを調べ、
残らない（誤った置換先の）ページ・行を数える。使い方: repl_check.py <dir>..."""
import sys, re, glob, os, collections
REPL = re.compile(r'(?i)\b(?:use|instead|in favou?r of|replac(?:e|ed|es|ing|ement)|supersed(?:e|ed|es|ing)|migrate to|switch to|prefer)\b')
RX = re.compile(r'REST JSON field name of the replacement \(a separate field with its own type; see its row\): (.*?)\.(?= |\s*\||$)')
bad = collections.Counter(); pages = collections.defaultdict(set); ok = 0
for d in sys.argv[1:]:
    for f in sorted(glob.glob(os.path.join(d, '**', 'references', 'rest*', '**', '*.md'), recursive=True)):
        sk = f.split('/references/')[0].split('/')[-1]
        L = open(f).read().split('\n')
        desc = {}
        for l in L:
            m = re.match(r'\| `([^`]+)` \| [^|]* \| (.*) \|$', l)
            if m: desc.setdefault(m.group(1), []).append(m.group(2))
        for i, l in enumerate(L, 1):
            for m in RX.finditer(l):
                pairs = re.findall(r'`([A-Za-z0-9]+)` \(`([a-z0-9_\\]+)` in the description\)', m.group(1))
                if l.startswith('- Deprecated:'):
                    if 'states no replacement' in l:
                        bad[(sk, 'notes')] += 1; pages[sk].add(f); continue
                    fld = re.match(r'- Deprecated: `[^`]*?([A-Za-z0-9]+)`', l).group(1)
                    cells = desc.get(fld, [])
                    text = cells[0] if cells else ''
                    kind = 'notes'
                else:
                    text = l.split(' Deprecated (`deprecated: true')[0].split(' REST JSON field name')[0]; kind = 'table'
                t = re.sub(r'\\([_*\[\]`])', r'\1', text)
                rs = ' '.join(x for x in re.split(r'(?<=[.!?])\s+', t) if REPL.search(x))
                wrong = [cn for cn, sn in pairs if sn.replace('\\', '') not in rs]
                if wrong: bad[(sk, kind)] += 1; pages[sk].add(f)
                else: ok += 1
for k, v in sorted(bad.items()): print(k, v)
print('wrong lines', sum(bad.values()), 'pages', sum(len(v) for v in pages.values()), {k: len(v) for k, v in pages.items()}, '| kept lines', ok)
