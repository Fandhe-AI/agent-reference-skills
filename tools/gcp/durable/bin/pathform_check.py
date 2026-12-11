"""Discovery の path パラメータ説明に書かれたリソース名の書式と、pattern の固定セグメントを比べる。
使い方: python3 -I pathform_check.py <discovery.json>..."""
import json, re, sys
FORM = re.compile(r'(?:form|format|Format|form of|pattern)[^`:]*[:]?\s*`?((?:projects|organizations|folders|locations)/[^\s`"\']+)')
def segs_pattern(p):
    p = p.strip('^$').replace('[^/]+', '*').replace('.*', '*')
    return ['*' if s.startswith('[') or s == '.*' else s for s in p.split('/')]
def segs_desc(d):
    d = d.rstrip('.,;)}`')
    return ['*' if (s in ('*', '-') or s.startswith('{') or s.startswith('<') or s.isupper() or '{' in s) else s for s in d.split('/')]
def walk(r, api):
    for v in r.get('resources', {}).values():
        for mm in v.get('methods', {}).values():
            for pn, pp in mm.get('parameters', {}).items():
                if pp.get('location') != 'path' or 'pattern' not in pp:
                    continue
                for m in FORM.finditer(pp.get('description', '')):
                    d = m.group(1)
                    a, b = segs_desc(d), segs_pattern(pp['pattern'])
                    lit = lambda xs: [x for x in xs if x != '*']
                    if lit(a) != lit(b) or len(a) != len(b) or any('}' in s and '{' not in s for s in d.split('/')):
                        print(f"{api}\t{mm['id']}\t{pn}\t{d}\t{pp['pattern']}")
        walk(v, api)
for f in sys.argv[1:]:
    j = json.load(open(f)); walk(j, j['name'])
