#!/usr/bin/env python3
"""gcp-* の gcloud ページにある help 本文を、公式 gcloud の help と照合する CI 検査。

使い方(リポジトリのルートで): python3 -I .github/scripts/gcloud-help-check/check.py --base HEAD^1
  --base <ref>        この ref から HEAD までに変わったページを調べる
  --help-dir <v>=<d>  取得と生成をせず、生成済みの help を使う(手元の確認とテスト用。CI では使わない)
  --exceptions <tsv>  例外の一覧を差し替える(テスト用。CI では使わない)
この検査か ci.yml を変えたときは、対象のページが無くても、取得と生成が動くことを数コマンドで確かめる。
終了コード: 0 = 一致(対象なしを含む) / 1 = 原文に無い差がある / 2 = 検査そのものの失敗

照合するもの
  skills/gcp-*/references/gcloud/ のページ(README.md を除く)のうち、変わったページの help の囲み
  (```text で始まり、1 行目が NAME のもの)。GA のコマンドは全文、alpha / beta のコマンドは
  ページが載せる節(NAME・SYNOPSIS と、あれば EXAMPLES)。base から変わった囲みと、出典の版が変わった
  ページの全部の囲みは、差があれば落とす。変わっていない囲みの差は、件数を出すだけにする。
  版は、ページの Notes の「Text taken verbatim ... Google Cloud CLI <版>」の行から読む。ページごとに
  違う版でよいが、versions.json にある版でなければ落とす。

照合しないもの(従来どおりレビューで見る)
  gcloud ページの help の囲みの外(導入文、Adapted / Corrected などの注記、Options / Props の表、bash の例、
  Notes)、README、rest・rest-schemas・iam・rbac などの gcloud 以外の生成ページ、手書きのページ、SKILL.md。
  認めた差の理由が正しいか、例が実際に動くかも見ない。

認める差
  囲みの直前(Caution 行は飛ばす)が、決まった文で始まる Adapted 行のときだけ、次の形に限って認める。何を書いても、これ以外は通らない。
  1. 置き換え: gcloud のコマンド例の引数の値、ほかのプログラムのコマンド例の識別子の形の語、地の文の識別子の形の語(同じ help の
     コマンド例に出る値か、EXAMPLES の my-... だけ)が、大文字のプレースホルダーに替わったもの。残りの文字は原文どおり。
     プログラム名・gcloud のコマンド名・フラグ名は対象外(コマンド名は SDK の補完用の一覧で見分ける)
  2. 予約ドメイン: 実在ドメインのメールアドレス・ドメインが example.com に替わったもの
  3. フラグの追加: コマンド例への --flag=プレースホルダー。flag は同じ help にあるものか --project
  4. 引数の追加: コマンド例への、SYNOPSIS にある名前(_ID を足したものを含む)のプレースホルダー。コマンド名の途中や前には足せない
  5. 例の削除: set-iam-policy の EXAMPLES の中だけ
  6. 例の抜粋: alpha / beta で、EXAMPLES が最初の例だけのもの(決まった文の Adapted 行があるとき)
  使ったプレースホルダーは、ページの注記の行に名前が無ければ落とす。どれにも当たらない訂正は、exceptions.tsv に
  版・コマンド・原文・置き換え後・理由を書く(完全一致。ワイルドカードは無い)。認めた差は全部ログに出す。
  空白と行の折り返し、箇条書きの記号の違いは、差に数えない。

gcloud は公式の配布アーカイブ(本体と alpha / beta の部品)を取得し、versions.json の SHA-256 と一致したときだけ使う。隔離した HOME と
CLOUDSDK_CONFIG で `gcloud meta generate-help-docs` だけを実行し、認証と API の呼び出しはしない。"""
import argparse, ast, collections, difflib, hashlib, json, os, re, shutil, subprocess, sys, tarfile, tempfile, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = re.compile(r'skills/gcp-[a-z0-9-]+/references/gcloud/(?:[A-Za-z0-9._-]+/)*[A-Za-z0-9._-]+\.md')
VERSION = re.compile(r'^- Text taken verbatim .*Google Cloud CLI (\d+\.\d+\.\d+)', re.M)
NOTE = re.compile(r'(?:- )?(?:Adapted|Corrected|Note|Incomplete)\b')
FENCE = re.compile(r'^```text\nNAME\n(.*?)^```', re.S | re.M)
HEAD = re.compile(r'[A-Z][A-Z /-]+$')
PH = re.compile(r'(?<![A-Za-z0-9])[A-Z][A-Z0-9]*(?:_[A-Z0-9]+)*(?![A-Za-z0-9])')
PRE = ('alpha', 'beta')
ADAPTED = 'Adapted (not in the official docs): in this help text, '
FIRST = 'Adapted (not in the official docs): the EXAMPLES section at the end of this help text is the first example from the help of '
OFFICIAL = ('https://storage.googleapis.com/cloud-sdk-release/', 'https://dl.google.com/dl/cloudsdk/channels/rapid/')
SMOKE = ('compute networks list', 'beta compute networks list', 'alpha compute networks list', 'alpha run worker-pools revisions delete')  # 最後は grpc を使う
REMOVED = re.compile(r'`set-iam-policy` examples? (?:is|are) removed')


class Broken(Exception):
    """検査そのものの失敗(終了コード 2)"""


def words(s):
    """(語, 種別, 節) の列。種別は c = コマンド例の中、$ = コマンド例の始まり、p = それ以外"""
    s = re.sub(r'(?<=\S)\\\n\s*', '', re.sub(r'[ \t]+\\\n\s*', ' ', s))
    s = re.sub(r'(?m)^(\s+)(?:o|▪|▫|◆|◇) ', r'\1* ', s)
    out = []; cmd = False; ind = 0; sec = ''
    for l in s.split('\n'):
        if not l.strip(): cmd = False; continue
        if HEAD.match(l): sec = l; cmd = False
        i = len(l) - len(l.lstrip()); q = re.search(r'(?:^|\s)\$ \S', l)
        if cmd and i < ind: cmd = False
        k = len(l[:q.start()].split()) if q and not cmd else 0
        out += [(re.sub(r'`_([A-Z0-9_]+)_`', r'\1', w), '$' if q and not cmd and n == k else 'c' if cmd or (q and n >= k) else 'p', sec) for n, w in enumerate(l.split()) if w != '\\']
        if q and not cmd: cmd = True; ind = i
    return out


def toks(s, tree):
    """words() の種別を細かくする。x = プログラム名と gcloud のコマンド名(置き換えを許さない)、c = gcloud の引数、o = ほかのプログラムの引数"""
    out = []; start = False; prog = ''; path = None; quote = ''
    for w, k, sec in words(s):
        if k == 'p': prog = ''
        if k == '$': out.append((w, 'x', sec)); start = True; path = None; quote = ''; continue
        inside = quote
        for ch in w if k == 'c' else '':
            if ch in '"\'' and quote in ('', ch): quote = '' if quote else ch
        bare = w.lstrip('`\'"([{$<'); name = bare.rstrip('`\'".,;:)]}'); new = k
        if name == 'gcloud': new = 'x'; path = []; prog = 'gcloud'; start = False
        elif start and not re.match(r'[A-Za-z_][A-Za-z0-9_]*=', w): new = 'x'; prog = name; start = False
        elif path is not None and not name.startswith('-'):
            c = ' '.join(path + [name])
            if re.fullmatch(r'[a-z][a-z0-9-]*', name) and (c in tree or ' '.join(path) in tree.groups): new = 'x'; path.append(name)
            else: path = None
        if path is not None and bare != name: path = None
        if k == 'c' and (not inside and not quote and (w in SEP or w.endswith(';')) or re.search(r'\$\([a-z]', w)):
            start = not re.search(r'\$\([a-z]', w)
            if start and w in SEP: new = 'x'
            if not start and name != 'gcloud': new = 'x'; prog = name
        out.append((w, 'o' if new == 'c' and prog != 'gcloud' else new, sec))
    return out


class Tree(set):
    """コマンドのパスの集合。groups は下にコマンドを持つパスの集合"""
    def __init__(self, paths):
        super().__init__()
        for p in paths:
            q = p.split()
            for n in range(1, len(q) + 1): self.add(' '.join(q[:n]))
        self.groups = {''} | {p.rsplit(' ', 1)[0] for p in self if ' ' in p}


SEP = ('|', '&&', '||', ';')
PUNCT = '.,;:"\'()`'


def ident(w):
    w = w.strip(PUNCT)
    return bool(re.search(r'[0-9/@.:_<>]|[a-z]-[a-z]', w)) and not w.startswith('--')


def replaced(page, orig):
    """page のプレースホルダーを任意の文字とみなすと orig に一致するとき、使った名前を返す"""
    names = set(PH.findall(page)) - set(PH.findall(orig))
    if not names: return None
    rx = ''; k = 0
    for m in PH.finditer(page):
        if m[0] in names: rx += re.escape(page[k:m.start()]) + r'[^\s=,]+?'; k = m.end()
    return names if re.fullmatch(rx + re.escape(page[k:]), orig) else None


def reserved(page, orig):
    d = r'(?:[a-z0-9-]+\.)+(?:com|net|org|dev|io)(?![A-Za-z0-9-])'
    x = re.sub(rf'(?<=@){d}|(?<=domain:){d}', 'example.com', orig)
    y = re.sub(r'(?<=serviceAccount:)[^\s@,]+@[a-z0-9.-]+[a-z0-9]', 'SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com', x)
    return page != orig and page in (x, y)


def compare(page, orig, note, cmd, tree):
    """(認めない差, 使ったプレースホルダー, 認めた差)"""
    P, H = toks(page, tree), toks(orig, tree); used_in_example = ' '.join(w for w, k, _ in H if k in 'co'); flags = set(re.findall(r'--[a-z0-9][a-z0-9-]*', orig)) | {'--project'}
    syn = set(re.findall(r'[A-Z][A-Z0-9_]*', pick(orig, ['SYNOPSIS'], False).split('\n', 1)[-1])); syn |= {x + '_ID' for x in syn}
    used = set(); bad = []; allowed = []
    for op, a, b, c, d in difflib.SequenceMatcher(None, [x[0] for x in H], [x[0] for x in P], autojunk=False).get_opcodes():
        if op == 'equal': continue
        h, p = H[a:b], P[c:d]; i = j = 0; kinds = set()
        if note.startswith(ADAPTED):
            if not p and cmd.endswith(' set-iam-policy') and h[0][2] == h[-1][2] == 'EXAMPLES' and REMOVED.search(note):
                i = len(h); kinds.add('例の削除')
            while j < len(p):
                w, k, _ = p[j]
                if i < len(h):
                    v, hk, _ = h[i]; n = replaced(w, v)
                    if hk == 'c': ok = not v.startswith('-') or ('=' in v and w.split('=')[0] == v.split('=')[0])  # gcloud の引数の値
                    elif hk == 'o': ok = ident(v)  # ほかのプログラムの引数は、値と分かる形だけ
                    else: ok = hk == 'p' and ident(v) and (v.strip(PUNCT) in used_in_example or h[i][2] == 'EXAMPLES' and re.match(r'my-[a-z]', v.strip(PUNCT)))  # 地の文は、コマンド例に出る値と、例の説明の my-... だけ
                    if n and ok and k == hk: used |= n; kinds.add('置き換え'); i += 1; j += 1; continue
                    if reserved(w, v): kinds.add('予約ドメイン'); i += 1; j += 1; continue
                nx = h[i] if i < len(h) else H[b] if b < len(H) else ('', '', '')
                if nx[1] == 'x' and nx[0] not in ('$', *SEP): break  # コマンド名の途中や前には足せない
                m = re.fullmatch(r'(--[a-z0-9-]+)=(["\']?)([A-Z][A-Z0-9_]*)\2', w)
                if k == 'c' and m and m[1] in flags: used.add(m[3]); kinds.add('フラグの追加'); j += 1; continue
                if k == 'c' and w in syn: used.add(w); kinds.add('引数の追加'); j += 1; continue
                break
        x = (' '.join(t[0] for t in h)[:300], ' '.join(t[0] for t in p)[:300], (p or h)[0][2])
        if i < len(h) or j < len(p): bad.append(x)
        else: allowed.append(x + ('・'.join(sorted(kinds)),))
    return bad, used, allowed


def sections(s): return [l for l in s.split('\n') if HEAD.match(l)]


def pick(h, names, first):
    """help から、名前が names にある節だけを取り出す。first なら EXAMPLES は最初のコマンド例まで"""
    out = []; on = False; sec = ''; seen = done = False
    for l in h.split('\n'):
        if HEAD.match(l): sec = l; on = l in names; done = False
        if sec == 'EXAMPLES' and first:
            if re.search(r'(?:^|\s)\$ \S', l):
                if seen: done = True
                seen = True
            elif seen and not l.strip(): done = True
        if on and not done: out.append(l)
    return '\n'.join(out)


def blocks(t, f):
    """(コマンド, 囲みの中身, 直前の行) の列"""
    out = []
    for m in FENCE.finditer(t):
        body = 'NAME\n' + m[1]; c = re.match(r'NAME gcloud ((?:[a-z0-9-]+ )+)- ', ' '.join(body.split()) + ' ')
        if not c: raise Broken(f'{f}: help の囲みからコマンド名を読めない')
        note = [l for l in t[:m.start()].rsplit('\n#', 1)[-1].split('\n')[1:] if l and not l.startswith('Caution (not in the official docs)')]
        out.append((c[1].strip(), body, note[-1] if note else ''))
    # 囲みの種類や 1 行目を変えて照合から外す書き方を許さない
    if len(re.findall(r'(?m)^NAME[ \t]*$', t)) != len(out) or len(re.findall(r'(?m)^### gcloud .*$', t.split('\n## Options / Props')[0])) != len(out):
        raise Broken(f'{f}: 見出し(### gcloud ...)・NAME の行・help の囲みの数が合わない')
    if len(re.findall(r'(?m)^```(?!bash$|json$|yaml$|$)', t.split('\n## Options / Props')[0])) != len(out):
        raise Broken(f'{f}: help の囲み以外に、bash・json・yaml でない囲みがある(help のように見える文を照合の外に置けない)')
    return out


def page_version(t, f, known):
    v = set(VERSION.findall(t))
    if len(v) != 1: raise Broken(f'{f}: 出典の gcloud の版が 1 つに決まらない({sorted(v)})')
    v = v.pop()
    if v not in known: raise Broken(f'{f}: gcloud {v} は versions.json に無い')
    return v


def load_exceptions(path):
    out = collections.defaultdict(list)
    for n, l in enumerate(open(path, encoding='utf-8').read().split('\n'), 1):
        if not l or l.startswith('#'): continue
        x = l.split('\t')
        if len(x) != 5 or not all(y.strip() for y in x): raise Broken(f'exceptions.tsv {n} 行目: 5 列(版・コマンド・原文・置き換え後・理由)でない')
        out[x[0], x[1]].append((x[2], x[3]))
    return out


def check_page(f, t, old, ver, helpdir, tree, exc, st, log):
    """差のある囲みの数を返す"""
    bs = blocks(t, f); ng = 0
    if not bs: print(f'::error file={f}::help の囲み(```text、1 行目が NAME)が無い'); return 1
    same_ver = old is not None and set(VERSION.findall(old)) == {ver}
    try: was = [] if old is None else blocks(old, f)
    except Broken as e: was = []; print(f'::notice file={f}::base 側のページを読めないので、全部の囲みを照合する: {e}')
    before = collections.Counter(was) if same_ver else {}
    notes = '\n'.join(l for l in t.split('\n') if NOTE.match(l))
    gone = sorted({c for c, _, _ in was} - {c for c, _, _ in bs})
    if gone: st['消えたコマンド'] += len(gone); print(f'::notice file={f}::ページから消えたコマンド(照合の対象外。レビューで見る): {", ".join(gone)[:600]}')
    for cmd, body, note in bs:
        touched = not before or not before[cmd, body, note]; errs = []; allowed = []
        p = os.path.join(helpdir, *cmd.split())
        if os.path.isdir(p) and not os.path.isfile(p): p = os.path.join(p, 'GROUP')  # コマンドのグループの help
        if not os.path.isfile(p): errs.append(('', f'gcloud {cmd}', f'gcloud {ver} に無いコマンド'))
        else:
            h = open(p, encoding='utf-8').read(); s = sections(body); part = s in (['NAME', 'SYNOPSIS'], ['NAME', 'SYNOPSIS', 'EXAMPLES'])
            if part and cmd.split()[0] not in PRE: errs.append(('', ' '.join(s), 'GA のコマンドなのに help が全文でない'))
            else:
                if part: h = pick(h, s, note.startswith(FIRST))
                for a, b in exc.get((ver, cmd), []) if note.startswith(ADAPTED) else []:
                    h, n = re.subn(r'\s+'.join(re.escape(x) for x in a.split()), lambda m: b, h)
                    if n and touched: log.append((f, cmd, 'exceptions.tsv', a, b))
                if part and note.startswith(FIRST): note = ADAPTED + note
                errs, used, allowed = compare(body, h, note, cmd, tree)
                errs += [('', x, 'ページの注記の行に無いプレースホルダー') for x in sorted(used) if not re.search(rf'(?<![A-Z0-9_]){x}(?![A-Z0-9_])', notes)]
        st['語'] += len(body.split()) if touched else 0
        st['照合した囲み' if touched else '変えていない囲み'] += 1
        if not touched: st['変えていない囲みの差'] += len(errs); continue
        log += [(f, cmd, x[3], x[0], x[1]) for x in allowed]
        for a, b, w in errs: print(f'::error file={f}::gcloud {cmd} [{w}] 原文 {a!r} / ページ {b!r}')
        st['差'] += len(errs); ng += bool(errs)
    return ng


def fetch(url, path):
    for n in range(3):
        try:
            with urllib.request.urlopen(url, timeout=60) as r, open(path, 'wb') as o: shutil.copyfileobj(r, o)
            return
        except OSError as e:
            print(f'取得に失敗({n + 1}/3): {type(e).__name__}: {e}'); time.sleep(5 * (n + 1))
    raise Broken(f'取得できない: {url}')


def load_tree(sdk):
    """SDK に入っている補完用のコマンド木を、実行せずに読む"""
    m = ast.parse(open(os.path.join(sdk, 'data/cli/gcloud_completions.py'), encoding='utf-8').read()); out = []
    def walk(n, p):
        for k, x in n.get('commands', {}).items(): out.append(' '.join(p + [k])); walk(x, p + [k])
    walk(ast.literal_eval(next(n.value for n in m.body if isinstance(n, ast.Assign))), [])
    if 'compute networks list' not in out: raise Broken('コマンドの一覧を読めない')
    return out


def dir_tree(d):
    return [' '.join(os.path.relpath(os.path.join(r, f), d).split(os.sep)) for r, _, fs in os.walk(d) for f in fs if f != 'GROUP']


def generate(ver, spec, cmds, tmp):
    """公式アーカイブを取得して検証し、必要なコマンドの help だけを生成する。(help のディレクトリ, コマンドの一覧) を返す"""
    if not cmds: raise Broken(f'gcloud {ver}: 生成するコマンドが無い')  # 空のまま呼ぶと全コマンドを生成する
    root = os.path.join(tmp, 'sdk-' + ver); sdk = os.path.join(root, 'google-cloud-sdk')
    for n, x in enumerate(spec['archives']):
        # 先頭は本体(google-cloud-sdk/ を含む)、残りは alpha / beta の部品(google-cloud-sdk/ の中身)
        if not x['url'].startswith(OFFICIAL): raise Broken(f'versions.json の {ver}: 公式の配布元でない')
        arc = os.path.join(tmp, f'{ver}-{n}.tar.gz'); h = hashlib.sha256()
        fetch(x['url'], arc)
        with open(arc, 'rb') as r:
            while (y := r.read(1 << 20)): h.update(y)
        if h.hexdigest() != x['sha256']: raise Broken(f'gcloud {ver}: SHA-256 が versions.json と一致しない({x["url"]})')
        with tarfile.open(arc) as t:  # 同梱の Python は Linux 用。大文字小文字を区別しない環境では展開もできない
            t.extractall(sdk if n else root, members=[m for m in t if sys.platform == 'linux' or '/bundledpythonunix/' not in m.name], filter='data')
    out = os.path.join(tmp, 'help-' + ver); home = os.path.join(tmp, 'home-' + ver); cfg = os.path.join(tmp, 'cfg-' + ver)
    for d in (out, home, cfg): os.mkdir(d)
    env = {'PATH': '/usr/bin:/bin', 'HOME': home, 'CLOUDSDK_CONFIG': cfg, 'CLOUDSDK_CORE_DISABLE_PROMPTS': '1', 'CLOUDSDK_CORE_DISABLE_USAGE_REPORTING': 'true',
            'CLOUDSDK_COMPONENT_MANAGER_DISABLE_UPDATE_CHECK': '1', 'CLOUDSDK_SURVEY_DISABLE_PROMPTS': '1', 'CLOUDSDK_CORE_CHECK_GCE_METADATA': 'false'}
    env['CLOUDSDK_PYTHON_SITEPACKAGES'] = '1'  # 同梱の Python に入っている grpc を使う(bin/gcloud が同梱の Python を選ぶときと同じ)
    env['CLOUDSDK_PYTHON'] = os.path.join(sdk, 'platform/bundledpythonunix/bin/python3') if sys.platform == 'linux' else sys.executable
    # コマンド名は blocks() の正規表現で英小文字・数字・ハイフンだけに絞ってある。シェルは使わない
    q = subprocess.run([os.path.join(sdk, 'bin/gcloud'), 'meta', 'generate-help-docs', '--help-text-dir=' + out, *sorted('gcloud.' + c.replace(' ', '.') for c in cmds)],
                        env=env, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=480)
    if q.returncode: raise Broken(f'gcloud {ver} の help の生成に失敗: {q.stderr[-800:]}')
    return out, load_tree(sdk)


def git(*a):
    q = subprocess.run(['git', *a], capture_output=True)
    if q.returncode: raise Broken(f'git {a[0]} に失敗: {q.stderr.decode(errors="replace")[-300:]}')
    return q.stdout.decode('utf-8')


def smoke(known, tmp):
    """取得・検証・生成が動くことを、版ごとに GA・beta・alpha のコマンドで確かめる"""
    for v in sorted(known):
        d, _ = generate(v, known[v], SMOKE, tmp)
        for c in SMOKE:
            p = os.path.join(d, *c.split())
            if not os.path.isfile(p) or f'gcloud {c} - ' not in ' '.join(open(p, encoding='utf-8').read().split()): raise Broken(f'gcloud {v}: {c} の help を生成できない')
        print(f'gcloud {v}: 取得・SHA-256 の検証・help の生成を確認({", ".join(SMOKE)})')


def run(base, helpdirs, excfile):
    git('rev-parse', '--verify', '--quiet', base + '^{commit}')
    changed = [x for x in git('diff', '--name-only', '--no-renames', '-z', '--diff-filter=d', base, 'HEAD').split('\0') if x]
    pages = [f for f in changed if PAGE.fullmatch(f) and not f.endswith('/README.md')]
    odd = [f for f in changed if re.match(r'skills/gcp-[^/]+/references/gcloud/', f) and f not in pages and not f.endswith('/README.md')]
    if odd: raise Broken(f'gcloud のディレクトリに、名前の形が違うファイルか .md でないファイルがある: {odd[:3]!r}')
    print(f'変わったファイル {len(changed)}、対象の gcloud ページ {len(pages)}')
    known = json.load(open(os.path.join(HERE, 'versions.json'), encoding='utf-8')); exc = load_exceptions(excfile)
    if not helpdirs and any(f.startswith('.github/scripts/gcloud-help-check/') or f == '.github/workflows/ci.yml' for f in changed):
        with tempfile.TemporaryDirectory() as tmp: smoke(known, tmp)
    if not pages: return 0
    old = set(git('ls-tree', '-r', '-z', '--name-only', base, '--', 'skills').split('\0'))
    text = {f: git('show', 'HEAD:' + f) for f in pages}; ver = {f: page_version(text[f], f, known) for f in pages}
    st = collections.Counter(); log = []; ng = 0
    with tempfile.TemporaryDirectory() as tmp:
        for v in sorted(set(ver.values())):
            cmds = {c for f in pages if ver[f] == v for c, _, _ in blocks(text[f], f)}
            if not cmds: d, tree = tmp, []  # help の囲みが無いページだけ。check_page() が失敗にする
            elif helpdirs: d = helpdirs.get(v); tree = dir_tree(d) if d else []
            else: d, tree = generate(v, known[v], cmds, tmp)
            if not d or not os.path.isdir(d): raise Broken(f'gcloud {v} の help が無い')
            tree = Tree([*tree, *cmds])
            for f in pages:
                if ver[f] == v: ng += check_page(f, text[f], git('show', f'{base}:{f}') if f in old else None, v, d, tree, exc, st, log)
    print('::group::認めた差(原文 → ページ)')
    for x in log: print(f'{x[0]}: gcloud {x[1]} [{x[2]}] {x[3]!r} → {x[4]!r}')
    print('::endgroup::')
    print('版ごとのページ数', dict(collections.Counter(ver.values()))); print('認めた差の件数', len(log), dict(collections.Counter(x[2] for x in log)))
    print('照合した囲み', st['照合した囲み'], '語', st['語'], '原文に無い差', st['差'], '/ 変えていない囲み', st['変えていない囲み'], 'そのうち既存の差', st['変えていない囲みの差'])
    return 1 if ng else 0


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--base', required=True); ap.add_argument('--help-dir', action='append', default=[]); ap.add_argument('--exceptions', default=os.path.join(HERE, 'exceptions.tsv')); a = ap.parse_args()
    try: return run(a.base, dict(x.split('=', 1) for x in a.help_dir), a.exceptions)
    except Exception as e:  # 判定できないときは必ず失敗にする
        print(f'::error::検査に失敗: {type(e).__name__}: {e}'); return 2


if __name__ == '__main__': sys.exit(main())
