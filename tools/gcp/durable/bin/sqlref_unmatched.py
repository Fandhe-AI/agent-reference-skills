"""Usage: python3 -I sqlref_unmatched.py <gen_sqlref.py dir> <twin_dir> <html_dir> <name> [max]
照合できなかった twin のコードブロックと、最も近い HTML <pre> を並べて表示する（変換器の調整用）。"""
import difflib
import sys
sys.path.insert(0, sys.argv[1])
import gen_sqlref as G  # noqa: E402

tw, ht, nm = sys.argv[2], sys.argv[3], sys.argv[4]
mx = int(sys.argv[5]) if len(sys.argv) > 5 else 4
twin = open(f'{tw}/{nm}.md', encoding='utf-8').read()
pres, _ = G.html_pres(f'{ht}/{nm}.html')
pn = [G.norm(t) for t, _ in pres]
shown = 0
for kind, v in G.parse_blocks(twin.split('\n')):
    if kind != 'code':
        continue
    key = G.norm('\n'.join(v['lines']))
    if key in pn:
        continue
    best = max(range(len(pn)), key=lambda k: difflib.SequenceMatcher(None, key[:400], pn[k][:400]).ratio()) if pn else None
    print('=== TWIN (indent', v['indent'], 'fence', v['fence'], ')')
    print('\n'.join(v['raw'][:12]))
    if best is not None:
        print('--- HTML best', round(difflib.SequenceMatcher(None, key[:400], pn[best][:400]).ratio(), 2))
        print(pres[best][0][:700])
    shown += 1
    if shown >= mx:
        break
