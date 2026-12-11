"""Validate ```json / ```yaml fences in markdown files under the given roots. Prints file:line kind error."""
import sys, os, re, json
import yaml
bad = 0; n = 0
for root in sys.argv[1:]:
    for dp, _, fs in os.walk(root):
        for f in sorted(fs):
            if not f.endswith('.md'): continue
            p = os.path.join(dp, f)
            lines = open(p, encoding='utf-8').read().split('\n')
            i = 0
            while i < len(lines):
                m = re.match(r'^(\s*)(```+|~~~+)\s*([A-Za-z0-9_+-]*)', lines[i])
                if m:
                    ind, fence, lang = m.group(1), m.group(2), m.group(3).lower()
                    j = i + 1
                    while j < len(lines) and not lines[j].strip().startswith(fence[:3]): j += 1
                    body = '\n'.join(l[len(ind):] if l.startswith(ind) else l for l in lines[i+1:j])
                    if lang in ('json', 'yaml', 'yml'):
                        n += 1
                        try:
                            if lang == 'json': json.loads(body)
                            else: list(yaml.safe_load_all(body))
                        except Exception as e:
                            bad += 1
                            print(f"{p}:{i+1}\t{lang}\t{str(e).splitlines()[0][:120]}")
                    i = j + 1
                else:
                    i += 1
print(f"checked={n} bad={bad}", file=sys.stderr)
