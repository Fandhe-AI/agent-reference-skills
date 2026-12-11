"""Check gcloud commands in hand pages' fences against help593.

usage: python3 -I gflags.py <hand-skill-dir> [category...]
Prints: unknown command paths, unknown flags, DEPRECATED flags used.
"""
import os
import re
import sys

HELP = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'help593')
TRACKS = {'alpha', 'beta'}


def fences(text):
    out, cur, inside = [], [], False
    for line in text.splitlines():
        s = line.lstrip(' >')
        if s.startswith('```') or s.startswith('~~~'):
            if inside:
                out.append('\n'.join(cur))
                cur = []
            inside = not inside
            continue
        if inside:
            cur.append(line)
    return out


def commands(block):
    joined = re.sub(r'\\\n', ' ', block)
    for line in joined.splitlines():
        i = line.find('gcloud ')
        if i < 0:
            continue
        yield line[i:]


def resolve(words):
    path = HELP
    used = []
    for w in words:
        if not re.fullmatch(r'[a-z][a-z0-9-]*', w):
            break
        nxt = os.path.join(path, w)
        if os.path.isdir(nxt) or os.path.isfile(nxt):
            path = nxt
            used.append(w)
            if os.path.isfile(nxt):
                break
        else:
            break
    if os.path.isdir(path):
        f = os.path.join(path, 'GROUP')
        return used, (f if os.path.isfile(f) else None), True
    return used, path, False


def main():
    root = sys.argv[1]
    cats = sys.argv[2:] or sorted(os.listdir(os.path.join(root, 'references')))
    probs = 0
    for c in cats:
        d = os.path.join(root, 'references', c)
        for fn in sorted(os.listdir(d)):
            if not fn.endswith('.md') or fn == 'README.md':
                continue
            text = open(os.path.join(d, fn), encoding='utf-8').read()
            for b in fences(text):
                for cmd in commands(b):
                    toks = cmd.split()[1:]
                    used, hf, isgroup = resolve(toks)
                    if isgroup:
                        if used:
                            print(f'{c}/{fn}: GROUP-ONLY gcloud {" ".join(used)} ({" ".join(toks[:4])})')
                            probs += 1
                        continue
                    help_text = open(hf, encoding='utf-8').read()
                    for t in toks[len(used):]:
                        if t == '--':
                            break
                        m = re.match(r'--(?:no-)?([a-z0-9][a-z0-9-]*)', t)
                        if not m:
                            continue
                        name = m.group(1)
                        if not re.search(r'--(\[no-\])?' + re.escape(name) + r'\b', help_text) and \
                                not re.search(r'--(no-)?' + re.escape(name) + r'\b', help_text):
                            print(f'{c}/{fn}: UNKNOWN-FLAG gcloud {" ".join(used)} --{name}')
                            probs += 1
                            continue
                        mm = re.search(r'\n {4,}--(\[no-\])?' + re.escape(name) + r'\b.*?\n((?: {8,}.*\n|\n)*)', help_text)
                        if mm and re.search(r'\(DEPRECATED\)|DEPRECATED', mm.group(0)[:300]):
                            print(f'{c}/{fn}: DEPRECATED-FLAG gcloud {" ".join(used)} --{name}')
                            probs += 1
    print('problems', probs)


main()
