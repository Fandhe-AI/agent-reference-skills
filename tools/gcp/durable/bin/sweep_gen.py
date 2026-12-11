"""生成ページの既知の誤りの型を総当たりする。使い方: python3 -I sweep_gen.py <references root>..."""
import re, sys, glob, os
REG = re.compile(r'--(?:location|region|zone)[= ]["\']?((?:us|europe|asia|australia|northamerica|southamerica|me|africa)-(?:central|east|west|north|south|northeast|southeast|southwest|northwest))(?![0-9a-z-])')
for root in sys.argv[1:]:
    for f in sorted(glob.glob(root + '/gcloud/**/*.md', recursive=True)):
        t = open(f, encoding='utf-8').read(); b = os.path.basename(f)
        for m in REG.finditer(t):
            ln = t[:m.start()].count('\n') + 1
            print(f'REGION {b}:{ln} {m.group(1)}')
        # EXAMPLES の "To <verb> ... <noun> X ..., run:" と直後の `$ gcloud ... <verb> POS`
        for m in re.finditer(r'\n {4}(To [^\n]*(?:\n {4}[^\n$][^\n]*)*?)\n\n {8}\$ (gcloud [^\n]*)', t):
            sent = ' '.join(m.group(1).split()); cmd = m.group(2)
            heads = sorted(set(re.findall(r'^### (gcloud [a-z0-9 -]+)$', t, re.M)), key=len, reverse=True)
            toks = cmd.split()
            path = next((h for h in heads if ' '.join(toks[:len(h.split())]) == h), None)
            if not path or len(toks) <= len(path.split()): continue
            pos = toks[len(path.split())]
            if pos.startswith('-') or pos == '\\': continue
            groups = path.split()[1:-1]
            if pos.strip('"\'') not in sent and not re.search(r'[A-Z_]{3,}', pos):
                print(f'POSABSENT {b}:{t[:m.start()].count(chr(10)) + 2} got={pos} | {sent[:140]}')
            noun = groups[-1].rstrip('s') if groups else ''
            nm = re.search(r'\b' + re.escape(noun) + r's? (?:named |called |with (?:the )?(?:ID|id|name) )?[`\'"]?([A-Za-z0-9][\w./@:-]*)', sent)
            if nm and nm.group(1).rstrip('.,') != pos and nm.group(1) not in ('in', 'with', 'within', 'of', 'for', 'to', 'from', 'and', 'that', 'the', 'a', 'an', 'is', 'by', 'resource', 'on', 'at', 'using', 'as'):
                ln = t[:m.start()].count('\n') + 2
                print(f'POS {b}:{ln} expected={nm.group(1)} got={pos} | {sent[:140]}')
    for f in sorted(glob.glob(root + '/rest/**/*.md', recursive=True)):
        t = open(f, encoding='utf-8').read(); b = os.path.basename(f)
        for m in re.finditer(r'### `([^`]+)`\n\n(?:- [^\n]*\n)*?- `(POST|PUT|PATCH) [^`]*`\n(?:- [^\n]*\n)*?- Request: —', t):
            print(f'NOBODY {b} {m.group(1)} {m.group(2)}')
