"""読み取りのみ: rest / rest-schemas ページの表（Notes の行を除く）で、Discovery が `[...]` を落とした跡の型を数える。使い方: scan_brackets.py <dir>..."""
import sys, re, glob, os, collections
pats = {
 'quoted-key': re.compile(r"[A-Za-z0-9_)]'[A-Za-z0-9_-]+'"),
 'index0': re.compile(r"[a-z]Uris0\b|\.args0\b"),
 'pclass': re.compile(r"(?<!\\\])(?<!\])(?:\\p\{[A-Za-z]+\})+(?:\\?_|-)*\{\d+,\d+\}"),
 'bare-class': re.compile(r"(?<![\[\w\\])(?:a-zA-Z_\*|a-z\?\.|a-z0-9-\.|/a-z-/|`a-z\+`|`A-Z\+\[A-Z0-9\]`|a-zA-Z\*)"),
}
c = collections.Counter(); pages = collections.defaultdict(set)
for d in sys.argv[1:]:
    for f in sorted(glob.glob(os.path.join(d, '**', 'references', 'rest*', '**', '*.md'), recursive=True)):
        sk = f.split('/references/')[0].split('/')[-1]
        for l in open(f):
            if l.startswith('- '): continue
            for k, rx in pats.items():
                n = len(rx.findall(l))
                if n: c[(sk, k)] += n; pages[sk].add(f)
for k, v in sorted(c.items()): print(k, v)
print('pages', {k: len(v) for k, v in pages.items()})
