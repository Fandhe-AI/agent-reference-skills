#!/usr/bin/env python3
"""上流（aws/api-models-aws）が削除したモデルのページを残す（2026-12-26）。

使い方:
  python3 -I retain_removed.py prepare <api-models-aws clone> <out models dir（新規）> <removed_models.tsv>
  python3 -I retain_removed.py pages <main skills dir> <gen dir> <removed_models.tsv>

prepare は clone の models/・LICENSE・NOTICE を写し、削除コミットの親から削除されたモデルを足す（clone は履歴が要る）。
pages は生成した api/<model>/ と aws-services-index の services/<model>.md を main の内容に差し替え、`source:` のある
ページの ## Notes に削除の 1 行を足す（行があれば足さないので、何度実行しても同じ）。services/<model>.md は gen_index.py が
作り直すため、gen_index.py を再実行した後は pages をもう一度実行する。"""
import csv, io, pathlib, re, shutil, subprocess, sys, tarfile

PAGE_PIN = re.compile(r'^source: \S*api-models-aws/blob/([0-9a-f]{40})/', re.M)


def rows(tsv):
    with open(tsv, encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def add_note(text, row):
    pin = PAGE_PIN.search(text)
    if not pin or '\n- Removed upstream:' in text:
        return text
    line = (f"- Removed upstream: `aws/api-models-aws` deleted the model of this service on {row['date']} "
            f"(commit `{row['commit']}`, https://github.com/aws/api-models-aws/commit/{row['commit']}). "
            f"This page is kept as generated from commit `{pin[1]}` and is not regenerated from later commits.")
    m = re.search(r'^## Notes\n\n', text, re.M)
    if m:
        return text[:m.end()] + line + '\n' + text[m.end():]
    return text.rstrip('\n') + '\n\n## Notes\n\n' + line + '\n'


def prepare(clone, out, tsv):
    clone, out = pathlib.Path(clone), pathlib.Path(out)
    out.mkdir(parents=True)
    shutil.copytree(clone / 'models', out / 'models')
    for n in ('LICENSE', 'NOTICE'):
        shutil.copy(clone / n, out / n)
    for r in rows(tsv):
        if (out / 'models' / r['model']).exists():
            sys.exit(f"{r['model']} is still in the clone; remove its row from removed_models.tsv")
        tar = subprocess.run(['git', '-C', str(clone), 'archive', r['commit'] + '^', '--', 'models/' + r['model']],
                             check=True, capture_output=True).stdout
        with tarfile.open(fileobj=io.BytesIO(tar)) as t:
            t.extractall(out, filter='data')


def pages(main, gen, tsv):
    main, gen = pathlib.Path(main), pathlib.Path(gen)
    for r in rows(tsv):
        src = main / r['skill'] / 'references/api' / r['model']
        rels = [p.relative_to(main) for p in sorted(src.glob('*.md'))]
        if not rels:
            sys.exit(f'no pages to keep under {src}')
        rels.append(pathlib.Path('aws-services-index/references/services') / f"{r['model']}.md")
        dst = gen / r['skill'] / 'references/api' / r['model']
        if dst.exists():
            shutil.rmtree(dst)
        dst.mkdir(parents=True)
        for rel in rels:
            (gen / rel).parent.mkdir(parents=True, exist_ok=True)
            (gen / rel).write_text(add_note((main / rel).read_text(encoding='utf-8'), r), encoding='utf-8')
        print('kept', r['model'], len(rels))


if __name__ == '__main__':
    if len(sys.argv) != 5 or sys.argv[1] not in ('prepare', 'pages'):
        sys.exit(__doc__)
    {'prepare': prepare, 'pages': pages}[sys.argv[1]](*sys.argv[2:])
