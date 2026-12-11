#!/usr/bin/env python3
"""api-models-aws（Smithy JSON AST）からサービス一覧 services.tsv を作る。
使い方: python3 -I models.py <api-models-aws dir> <botocore/data dir> <out services.tsv> [cli_commands_v2.txt]
（cli_commands_v2.txt を渡すと、CLI v2 リファレンスの索引に無い名前を cli 列から外す。例: sms-voice）
列: id(モデルのディレクトリ名) sdkId title ops shapes cli arnNamespace endpointPrefix sigv4 cfnName version file
- ops: service シェイプから operations / collectionOperations / resources（lifecycle 含む、再帰）で到達できる operation 数
- shapes: 同ファイル内の全シェイプ数（service / operation を含む）
- cli: botocore の data ディレクトリ名（metadata.serviceId == sdkId で突合）に AWS CLI の改名
  （s3->s3api, codedeploy->deploy, config->configservice。awscli customizations の rename_command）を適用したもの。
  botocore に無いサービスは '-'
- iam prefix はここでは出さない（Service Reference JSON から別途 iam_prefix.tsv を作る）"""
import sys, os, json, glob, gzip

CLI_RENAME = {'s3': 's3api', 'codedeploy': 'deploy', 'config': 'configservice',
              # awscli v1 1.46.3 のソースに無い改名。CLI v2 リファレンス（2.42.7）の eventsv2 ページの説明が
              # EventBridgeV2（event bus API）と一致することを 2026-12-01 に確認
              'eventbridgev2': 'eventsv2'}


def reachable_ops(sh, sid):
    seen = set()

    def walk(ref):
        t = sh[ref]
        for key in ('operations', 'collectionOperations'):
            for o in t.get(key, []):
                seen.add(o['target'])
        for k in ('create', 'put', 'read', 'update', 'delete', 'list'):
            if k in t:
                seen.add(t[k]['target'])
        for r in t.get('resources', []):
            walk(r['target'])
    walk(sid)
    return seen


def botocore_ids(data_dir):
    m = {}
    for d in sorted(os.listdir(data_dir)):
        vers = sorted(glob.glob(os.path.join(data_dir, d, '*', 'service-2.json*')))
        if not vers:
            continue
        p = vers[-1]
        op = gzip.open if p.endswith('.gz') else open
        with op(p, 'rt', encoding='utf-8') as f:
            meta = json.load(f)['metadata']
        m.setdefault(meta.get('serviceId'), []).append(d)
    return m


def load(model_dir):
    out = []
    for f in sorted(glob.glob(os.path.join(model_dir, 'models', '*', 'service', '*', '*.json'))):
        d = json.load(open(f, encoding='utf-8'))
        sh = d['shapes']
        sids = [k for k, v in sh.items() if v['type'] == 'service']
        assert len(sids) == 1, f
        s = sh[sids[0]]
        tr = s.get('traits', {})
        api = tr.get('aws.api#service', {})
        out.append(dict(id=f.split(os.sep)[-4], file=os.path.relpath(f, model_dir), sid=sids[0], sh=sh,
                        sdkId=api.get('sdkId', ''), title=tr.get('smithy.api#title', ''),
                        arn=api.get('arnNamespace', ''), ep=api.get('endpointPrefix', ''),
                        sigv4=tr.get('aws.auth#sigv4', {}).get('name', ''), cfn=api.get('cloudFormationName', ''),
                        version=s.get('version', ''), ops=reachable_ops(sh, sids[0])))
    return out


if __name__ == '__main__':
    model_dir, data_dir, out = sys.argv[1:4]
    v2 = set(open(sys.argv[4]).read().split()) if len(sys.argv) > 4 else None
    bc = botocore_ids(data_dir)
    rows = load(model_dir)
    with open(out, 'w', encoding='utf-8') as w:
        w.write('id\tsdkId\ttitle\tops\tshapes\tcli\tarnNamespace\tendpointPrefix\tsigv4\tcfnName\tversion\tfile\n')
        for r in rows:
            names = bc.get(r['sdkId'], [])
            cands = [CLI_RENAME.get(n, n) for n in names]
            if v2 is not None:
                cands = [c for c in cands if c in v2]
            cli = ','.join(cands) or '-'
            w.write('\t'.join(map(str, [r['id'], r['sdkId'], r['title'], len(r['ops']), len(r['sh']), cli, r['arn'],
                                       r['ep'], r['sigv4'], r['cfn'], r['version'], r['file']])) + '\n')
    print('services', len(rows), 'operations', sum(len(r['ops']) for r in rows),
          'no-cli', sum(1 for r in rows if not bc.get(r['sdkId'])))
