"""読み取りのみ: rest / rest-schemas ページの「REST JSON field name of the replacement ...」の出現を、(ページ, 行の種類, フィールド, 置換先) で列挙する。
使い方: list_repl.py <out.tsv> <dir>..."""
import sys, re, glob, os
out = open(sys.argv[1], 'w')
RX = re.compile(r'REST JSON field name of the replacement \(a separate field with its own type; see its row\): (.*?)\.(?= |\s*\||$)')
for d in sys.argv[2:]:
    for f in sorted(glob.glob(os.path.join(d, '**', 'references', 'rest*', '**', '*.md'), recursive=True)):
        rel = f.split('/references/')[0].split('/')[-1] + '/' + f.split('/references/')[1]
        for i, l in enumerate(open(f), 1):
            for m in RX.finditer(l):
                kind = 'notes' if l.startswith('- Deprecated:') else 'table'
                fld = (re.match(r'- Deprecated: `([^`]+)`', l) or re.match(r'\| `([^`]+)`', l))
                stated = 'NO-REPL' if 'states no replacement' in l else ('STATED' if 'Replacement or status stated' in l else '-')
                out.write('\t'.join([rel, str(i), kind, fld.group(1) if fld else '?', stated, ' '.join(re.findall(r'`([A-Za-z0-9]+)` \(', m.group(1)))]) + '\n')
out.close()
