"""main（mainsnap）と再生成木の差分を、規則ごとの目印の出現数の増減で数える（ファイル数 = 目印が増えたファイル、行 = 増えた目印の行数の合計）。
使い方: types.py <regen> <main skills>"""
import os,sys,re,collections
gen,main=sys.argv[1],sys.argv[2]
T=[('rest','REST: パラメータ表を ## Options / Props へ移す', r'^## Options / Props'),
   ('rest','REST: 例を HTTP の要求行にする（### Example request）', r'^### Example request$'),
   ('rest','REST: path 変数の書式（Format for this method）', r'Format for this method \(from its'),
   ('rest|rest-schemas','pageToken / nextPageToken の Notes', r'as the `pageToken` parameter of the next request'),
   ('rest-schemas','非推奨フィールドの移行先（replacement の句）', r'(?i)REST JSON field name of the replacement|states no replacement'),
   ('rest|rest-schemas','Discovery の訂正（Corrected from the Discovery document）', r'Corrected from the Discovery document'),
   ('rest|rest-schemas','Source inconsistency', r'Source inconsistency'),
   ('gcloud|commands','--project=PROJECT_ID を足す', r'--project=PROJECT_ID'),
   ('gcloud|commands','gcloud の ## Options / Props 表', r'^## Options / Props'),
   ('gcloud|commands','alpha/beta のみのコマンドの EXAMPLES（add_preview_examples）', r'^- The EXAMPLES of alpha / beta commands that have no GA version'),
   ('gcloud|commands','SYNOPSIS からの最小例', r'minimal example built from the SYNOPSIS'),
   ('gcloud|commands','実在ドメインのメールを example.com に（_mail_fix）', r'email addresses (and domains )?on|@example\.com'),
   ('gcloud|commands','set-iam-policy の例の除去（Removed from）', r'^- Removed from the official examples'),
   ('gcloud|commands','確認用の describe 等（examples for checking before a change）', r'examples for checking before a change'),
   ('gcloud|commands','非推奨フラグ・コマンドの引用（Deprecated (quoted）', r'^- Deprecated \(quoted'),
   ('gcloud|commands','実行可能形（runnable form）', r'runnable form of the example'),
   ('gcloud|commands','前の文と同じ行の例を分ける（MIDLINE_EX、wraps some example lines inside an argument）', r'wraps some example lines inside an argument|example lines that .{0,40} wr'),
   ('gcloud|commands','SYNOPSIS が求める --location / --region を足す', r'which the SYNOPSIS requires'),
   ('iam','IAM ページ', r'.'),
]
res=collections.OrderedDict((t[1],[0,0,0]) for t in T)
def rd(p): return open(p,encoding='utf-8').read() if os.path.exists(p) else ''
for sk in sorted(os.listdir(gen)):
    if not sk.startswith('gcp-'): continue
    for cat in ('gcloud','commands','rest','rest-schemas','iam'):
        b=os.path.join(gen,sk,'references',cat); a=os.path.join(main,sk,'references',cat)
        if not os.path.isdir(b): continue
        for r,_,fs in os.walk(b):
            for f in fs:
                pb=os.path.join(r,f); pa=os.path.join(a,os.path.relpath(pb,b)); tb=rd(pb); ta=rd(pa)
                if ta==tb: continue
                for cats,name,rx in T:
                    if cat not in cats.split('|') or name=='IAM ページ': continue
                    nb=len(re.findall(rx,tb,re.M)); na=len(re.findall(rx,ta,re.M))
                    if nb>na: res[name][0]+=1; res[name][1]+=nb-na
                    elif na>nb: res[name][2]+=na-nb
print('| 種類 | 目印が増えたファイル | 増えた目印 | 減った目印 |'); print('|---|---|---|---|')
for k,v in res.items():
    if k!='IAM ページ': print(f'| {k} | {v[0]} | {v[1]} | {v[2]} |')
