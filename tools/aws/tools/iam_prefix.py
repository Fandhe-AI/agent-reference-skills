#!/usr/bin/env python3
"""services.tsv（api-models-aws 由来）の各サービスに IAM サービス prefix（Service Reference JSON の Name）を対応付ける。
使い方: python3 -I iam_prefix.py <services.tsv> <sar json dir (v1/<prefix>.json)> <out iam_prefix.tsv> [botocore/data dir]
対応付けの優先順:
  1) sdk  : SAR の Operations[].SDK[].Name（boto3 のサービス名 = botocore data ディレクトリ名）が、そのサービスの
            botocore 名（serviceId == sdkId）と一致する SAR ファイルの prefix 全部（operation 名の照合はしない）
  2) sigv4: aws.auth#sigv4 の name が SAR prefix と一致
  3) arn  : arnNamespace が SAR prefix と一致
  4) none : 見つからない
method=sdk で複数の SAR ファイルが同じ boto 名を載せていれば ',' 区切りで全部出す
（operation の AuthorizedActions の Service 集合ではなく、その operation が載っている SAR ファイルの prefix）。
逆に SAR 側で、どのモデルにも対応付かない prefix は out の末尾に '#unmatched' 行として出す。"""
import sys, os, json, glob, csv, gzip, collections


def main():
    svc_tsv, sar_dir, out = sys.argv[1:4]
    data_dir = sys.argv[4] if len(sys.argv) > 4 else None
    rows = list(csv.DictReader(open(svc_tsv, encoding='utf-8'), delimiter='\t'))
    sar = {}
    for f in glob.glob(os.path.join(sar_dir, '*.json')):
        d = json.load(open(f, encoding='utf-8'))
        sar[d['Name']] = d
    # botocore 名 -> {prefix: set(operation)}
    by_boto = collections.defaultdict(lambda: collections.defaultdict(set))
    for p, d in sar.items():
        for o in d.get('Operations', []):
            for s in o.get('SDK', []):
                by_boto[s['Name']][p].add(o['Name'])
    boto_of = {}
    if data_dir:
        for dname in os.listdir(data_dir):
            vers = sorted(glob.glob(os.path.join(data_dir, dname, '*', 'service-2.json*')))
            if not vers:
                continue
            op = gzip.open if vers[-1].endswith('.gz') else open
            with op(vers[-1], 'rt', encoding='utf-8') as fh:
                boto_of.setdefault(json.load(fh)['metadata'].get('serviceId'), []).append(dname)
    used = set()
    cnt = collections.Counter()
    with open(out, 'w', encoding='utf-8') as w:
        w.write('id\tiam_prefix\tmethod\n')
        for r in rows:
            pref, method = [], 'none'
            for b in boto_of.get(r['sdkId'], []):
                for p in sorted(by_boto.get(b, {})):
                    if p not in pref:
                        pref.append(p)
            if pref:
                method = 'sdk'
            elif r['sigv4'] in sar:
                pref, method = [r['sigv4']], 'sigv4'
            elif r['arnNamespace'] in sar:
                pref, method = [r['arnNamespace']], 'arn'
            used.update(pref)
            cnt[method] += 1
            w.write(f"{r['id']}\t{','.join(pref) or '-'}\t{method}\n")
        un = sorted(set(sar) - used)
        for p in un:
            w.write(f'#unmatched\t{p}\t{sar[p]["ServiceName"]}\n')
    print('methods', dict(cnt), 'sar prefixes', len(sar), 'unmatched sar prefixes', len(un))


if __name__ == '__main__':
    main()
