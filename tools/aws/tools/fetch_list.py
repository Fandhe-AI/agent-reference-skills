#!/usr/bin/env python3
"""URL 一覧を並列度を段階的に上げて取得し、429 / 503 の出た並列度を記録する（レート実測用）。
使い方: python3 -I fetch_list.py <urls.tsv: name<TAB>url> <out_dir> <log.tsv> <stages 例: 1:20,2:40,4:80,8:-> [--interval 1.0]
- stage は「並列度:件数」。並列度 1 は --interval 秒ごとに 1 件（1 req/s）。'-' は残り全件。
- 429 / 503 / 接続エラーが出たら、その stage を最後に並列度の引き上げをやめ、以後は 1 つ前の並列度で続ける。
- 既に out_dir にあるファイルはスキップ（再実行で続きから取る。ファイルは削除しない）。
- User-Agent は汎用値のみ（個人・組織名を入れない）。"""
import sys, os, time, urllib.request, urllib.error, concurrent.futures as cf

UA = 'Mozilla/5.0 (docs-research)'


def get(name, url, out_dir):
    path = os.path.join(out_dir, name)
    t0 = time.time()
    try:
        req = urllib.request.Request(url, headers={'User-Agent': UA})
        with urllib.request.urlopen(req, timeout=60) as r:
            data = r.read()
            code = r.status
        with open(path, 'wb') as f:
            f.write(data)
        return name, code, len(data), time.time() - t0
    except urllib.error.HTTPError as e:
        return name, e.code, 0, time.time() - t0
    except Exception as e:  # 接続エラーは 0 として記録し、レート制限の兆候として扱う
        return name, 0, 0, time.time() - t0


def main():
    urls_tsv, out_dir, log = sys.argv[1:4]
    stages = [(int(a), (None if b == '-' else int(b))) for a, b in (s.split(':') for s in sys.argv[4].split(','))]
    interval = float(sys.argv[sys.argv.index('--interval') + 1]) if '--interval' in sys.argv else 1.0
    os.makedirs(out_dir, exist_ok=True)
    todo = [l.rstrip('\n').split('\t') for l in open(urls_tsv, encoding='utf-8') if l.strip()]
    todo = [(n, u) for n, u in todo if not os.path.exists(os.path.join(out_dir, n))]
    lg = open(log, 'a', encoding='utf-8')
    i = 0
    safe = 1
    for par, cnt in stages:
        if i >= len(todo):
            break
        batch = todo[i:] if cnt is None else todo[i:i + cnt]
        i += len(batch)
        bad = 0
        t0 = time.time()
        if par == 1:
            res = []
            for n, u in batch:
                res.append(get(n, u, out_dir))
                time.sleep(interval)
        else:
            with cf.ThreadPoolExecutor(par) as ex:
                res = list(ex.map(lambda x: get(x[0], x[1], out_dir), batch))
        for n, c, sz, dt in res:
            lg.write(f'{par}\t{n}\t{c}\t{sz}\t{dt:.2f}\n')
            if c in (0, 429, 503):
                bad += 1
        codes = {}
        for _, c, _, _ in res:
            codes[c] = codes.get(c, 0) + 1
        print(f'stage par={par} n={len(batch)} codes={codes} elapsed={time.time() - t0:.1f}s', flush=True)
        if bad:
            print(f'throttling at par={par}; continue remaining with par={safe}', flush=True)
            rest = todo[i:]
            with cf.ThreadPoolExecutor(safe) as ex:
                res = list(ex.map(lambda x: get(x[0], x[1], out_dir), rest))
            for n, c, sz, dt in res:
                lg.write(f'{safe}\t{n}\t{c}\t{sz}\t{dt:.2f}\n')
            i = len(todo)
            break
        safe = par
    print('safe parallelism (no 429/503/conn error):', safe)


if __name__ == '__main__':
    main()
