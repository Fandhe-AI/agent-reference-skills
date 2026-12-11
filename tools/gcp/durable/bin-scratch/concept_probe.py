"""同梱 gcloud 593.0.0 のパーサーで引数を解析し、Run の代わりに args.CONCEPTS の各リソースの Parse() だけを呼ぶ（API には送らない）。
リソースの属性（--location / --private-connection 等）が足りないときに gcloud が出すエラーを確かめる。使い方: concept_probe.py <sdk lib> <cmd>..."""
import sys, os, io, shlex, contextlib
lib = sys.argv[1]; sys.path[:0] = [lib, os.path.join(lib, 'third_party')]
from googlecloudsdk import gcloud_main
from googlecloudsdk.calliope import backend
OUT = {}
class Stop(Exception): pass
def fake_run(self, cli, args):
    res = []
    for n in sorted(x for x in dir(args.CONCEPTS) if not x.startswith('_')):
        try:
            r = getattr(args.CONCEPTS, n).Parse()
            res.append(f'{n}: OK {r.RelativeName() if r is not None and hasattr(r, "RelativeName") else r}')
        except Exception as e:
            res.append(f'{n}: {type(e).__name__}: {str(e).splitlines()[0][:160]}')
    OUT['r'] = res
    raise Stop()
backend.Command.Run = fake_run
cli = gcloud_main.CreateCLI([])
for c in sys.argv[2:]:
    OUT.clear()
    try:
        with contextlib.redirect_stderr(io.StringIO()) as er, contextlib.redirect_stdout(io.StringIO()):
            cli.Execute(shlex.split(c)[1:])
    except Stop:
        pass
    except BaseException as e:
        OUT['r'] = [f'{type(e).__name__}: {e}'[:200]]
    print(c); [print('   ', x) for x in OUT.get('r', ['(no result)'])]
