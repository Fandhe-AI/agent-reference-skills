#!/usr/bin/env python3
"""モデル照合の対象外領域（Phase 0-9）の一覧の件数を数える。ダウンロード済みファイルを読むだけ（ネットワークに出ない）。
使い方: python3 -I enum_nonmodel.py <dir>
<dir> の中身（取得 2026-12-01）:
  cli_index.html / cli_s3.html / cli_configure.html … CLI v2 リファレンス（docs.aws.amazon.com/cli/latest/reference/）
  cli_commands_v2.txt（$A）とモデルの CLI 名前空間の差 = モデルに無いトップレベルコマンド（手書き対象）
  cfn_spec.json.gz … CloudFormation resource specification（ResourceTypes / PropertyTypes）
  cfn_tr_llms.txt … TemplateReference の llms.txt（AWS:: 名前空間ごとのページ）
  sdkref_llms.txt … AWS SDKs and Tools Reference Guide の llms.txt（SDK 共通の設定・機能）
  cdk.jsii(.gz) … aws-cdk-lib の jsii アセンブリ（あれば。型の一覧）"""
import sys, os, re, json, gzip, collections

d = sys.argv[1]


def rd(n):
    p = os.path.join(d, n)
    return open(p, encoding='utf-8', errors='replace').read() if os.path.exists(p) else ''


for n in ('cli_s3.html', 'cli_configure.html'):
    t = rd(n)
    sub = sorted(set(re.findall(r'href="([a-z0-9-]+)\.html"', t)) - {'index'})
    print(n, 'subcommands', len(sub), sub)
p = os.path.join(d, 'cfn_spec.json.gz')
if os.path.exists(p):
    raw = open(p, 'rb').read()
    j = json.loads(gzip.decompress(raw) if raw[:2] == b'\x1f\x8b' else raw)
    rt = j['ResourceTypes']
    ns = collections.Counter(k.split('::')[1] for k in rt)
    print('cfn spec version', j.get('ResourceSpecificationVersion'), 'resource types', len(rt), 'property types',
          len(j['PropertyTypes']), 'service namespaces', len(ns))
t = rd('cfn_tr_llms.txt')
if t:
    links = re.findall(r'\]\((https://[^)]+\.md)\)', t)
    aws = [l for l in links if re.search(r'/AWS_[A-Za-z0-9]+\.md$', l)]
    res = [l for l in links if re.search(r'/aws-resource-[a-z0-9-]+\.md$', l)]
    print('cfn TemplateReference llms.txt links', len(links), 'AWS_<Service> namespace pages', len(aws),
          'aws-resource-* pages', len(res))
t = rd('sdkref_llms.txt')
if t:
    links = re.findall(r'^- \[([^\]]+)\]\((https://[^)]+)\)', t, re.M)
    feat = [x for x in links if '/feature-' in x[1]]
    print('sdkref llms.txt pages', len(links), 'feature-* pages', len(feat))
    for x in feat:
        print('  ', x[0])
for n in ('cdk.jsii', 'cdk.jsii.gz'):
    p = os.path.join(d, n)
    if os.path.exists(p):
        raw = open(p, 'rb').read()
        j = json.loads(gzip.decompress(raw) if raw[:2] == b'\x1f\x8b' else raw)
        types = j.get('types', {})
        kinds = collections.Counter(v.get('kind') for v in types.values())
        cfn = sum(1 for k in types if re.search(r'\.Cfn[A-Z]', k))
        sub = collections.Counter(k.split('.')[1] for k in types if k.count('.') >= 2)
        print('cdk jsii', j.get('name'), j.get('version'), 'types', len(types), dict(kinds), 'Cfn* (L1)', cfn,
              'L2+ (non-Cfn classes)', sum(1 for k, v in types.items() if v.get('kind') == 'class' and not re.search(r'\.Cfn[A-Z]', k)),
              'submodules', len(sub))
