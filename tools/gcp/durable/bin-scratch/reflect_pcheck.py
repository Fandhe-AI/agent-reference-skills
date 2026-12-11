"""同梱 gcloud 593.0.0 のパーサーだけで例を検査する（backend.Command.Run を差し替え、コマンドは実行しない・API に送らない）。
auth / init / config / components / emulators / ai-platform local は実行系のため検査せず SKIP に数える。
--project / --region / --location / --zone の大文字プレースホルダーは実在しうる値に置き換える（gcloud は不正な値を引数解析の前に弾くため）。
使い方: python3 reflect_pcheck.py <sdk lib> <in.jsonl> <out.jsonl>（HOME / CLOUDSDK_CONFIG は呼び出し側で隔離する）"""
import sys, os, io, json, re, shlex, contextlib
lib, inp, outp = sys.argv[1:4]
sys.path[:0] = [lib, os.path.join(lib, 'third_party')]
from googlecloudsdk import gcloud_main
from googlecloudsdk.calliope import backend
from googlecloudsdk.core import config as _cfg
assert _cfg.CLOUD_SDK_VERSION == '593.0.0', _cfg.CLOUD_SDK_VERSION
STATE = {}
class Stop(Exception):
    pass
def fake_run(self, cli, args):
    STATE['parsed'] = self.dotted_name
    raise Stop()
backend.Command.Run = fake_run
cli = gcloud_main.CreateCLI([])
PH = re.compile(r'[A-Z][A-Z0-9_]*')
SUB = {'--project': 'my-project', '--region': 'us-central1', '--location': 'us-central1', '--zone': 'us-central1-a'}
SKIP = re.compile(r'^gcloud (?:alpha |beta )?(?:auth|init|config|components|emulators)\b|^gcloud (?:alpha |beta )?ai-platform local\b')
def subst(a):
    o = []; i = 0
    while i < len(a):
        x = a[i]; k, eq, v = x.partition('=')
        if k in SUB and eq and PH.fullmatch(v): o.append(k + '=' + SUB[k])
        elif x in SUB and i + 1 < len(a) and PH.fullmatch(a[i + 1]): o += [x, SUB[x]]; i += 1
        else: o.append(x)
        i += 1
    return o
with open(outp, 'w') as fo:
    for line in open(inp):
        j = json.loads(line); c = j['cmd']
        if SKIP.match(c):
            j['res'] = 'SKIP'; fo.write(json.dumps(j) + '\n'); continue
        try:
            a = shlex.split(c)[1:]
            # リダイレクト（引用符の外の `>` / `2>`）以降はシェルの指定なので外す
            for _i, _t in enumerate(a):
                if re.fullmatch(r'[12]?>{1,2}', _t) or re.match(r'[12]?>', _t):
                    a = a[:_i]; break
        except ValueError as e:
            j['res'] = 'SHLEX'; j['msg'] = str(e); fo.write(json.dumps(j) + '\n'); continue
        STATE.clear(); err = io.StringIO()
        # gcloud のエラー出力は fd 2 に直接書かれることがあるため、fd ごと一時ファイルへ向ける
        sys.stderr.flush(); saved = os.dup(2); tmp = open(outp + '.err.tmp', 'w+'); os.dup2(tmp.fileno(), 2)
        try:
            with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
                cli.Execute(subst(a))
        except Stop:
            pass
        except SystemExit:
            pass
        except BaseException as e:
            err.write(f'{type(e).__name__}: {e}')
        finally:
            sys.stderr.flush(); os.dup2(saved, 2); os.close(saved); tmp.seek(0); fdtxt = tmp.read(); tmp.close()
        txt = (err.getvalue() + '\n' + fdtxt).strip()
        if STATE.get('parsed'):
            j['res'] = 'OK'
        else:
            j['res'] = 'ERR'; j['msg'] = ' | '.join(x for x in txt.split('\n') if x.startswith('ERROR'))[:400] or txt[-300:]
        fo.write(json.dumps(j) + '\n'); fo.flush()
