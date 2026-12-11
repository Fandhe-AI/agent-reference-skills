"""data-catalog の help 例（SYNOPSIS の必須属性が欠けてパースできないもの）の FILE_FIXES を add_runnable.py に足す（1 回だけ実行）。
gcloud 593.0.0 で補正後の形のパースを確認済み（認証エラーまで到達）。"""
import sys

ar = sys.argv[1]
t = open(ar, encoding='utf-8').read()
anchor = "# Data Catalog: 検索・カタログ機能は廃止（2026-06-01 停止）、Policy Tag Manager（taxonomies）は存続\n"
assert t.count(anchor) == 1
LOC = ('the examples give only the `{arg}` placeholder; the SYNOPSIS requires `{syn}` and gcloud 593.0.0 rejects the example '
       'with "Error parsing [{attr}]", so the runnable form adds {added}')
add = r'''# gcp-bigquery: data-catalog の help 例（SYNOPSIS の必須属性が欠けている。gcloud 593.0.0 のパース検査で確認）
FILE_FIXES += [
    (re.compile(r'^data-catalog-tag-templates-(delete|describe|update)\.md$'), re.compile(r'^(gcloud data-catalog tag-templates (?:delete|describe|update) TEMPLATE)(?!.*--location)'), r'\1 --location=us-central1',
     ''' + repr(LOC.format(arg='TEMPLATE', syn='(TAG_TEMPLATE : --location=LOCATION)', attr='tag_template', added='`--location=us-central1`')) + r'''),
    (re.compile(r'^data-catalog-tag-templates-fields\.md$'), re.compile(r'^gcloud data-catalog tag-templates fields create create FIELD'), 'gcloud data-catalog tag-templates fields create FIELD',
     'the first `create` example repeats the word `create` (`fields create create FIELD`); gcloud 593.0.0 rejects it with "unrecognized arguments: FIELD", so the runnable form drops the second `create`'),
    (re.compile(r'^data-catalog-tag-templates-fields\.md$'), re.compile(r'^(gcloud data-catalog tag-templates fields (?:create|delete|rename|update) FIELD)(?!.*--tag-template)'), r'\1 --tag-template=TEMPLATE --location=us-central1',
     ''' + repr(LOC.format(arg='FIELD', syn='(FIELD : --location=LOCATION --tag-template=TAG_TEMPLATE)', attr='field', added='`--tag-template=TEMPLATE --location=us-central1`')) + r'''),
    (re.compile(r'^data-catalog-tag-templates-fields\.md$'), re.compile(r'^(gcloud data-catalog tag-templates fields enum-values rename +ENUM_VALUE)(?!.*--field)'), r'\1 --field=FIELD --tag-template=TEMPLATE --location=us-central1',
     ''' + repr(LOC.format(arg='ENUM_VALUE', syn='(ENUM_VALUE : --field=FIELD --location=LOCATION --tag-template=TAG_TEMPLATE)', attr='enum_value', added='`--field=FIELD --tag-template=TEMPLATE --location=us-central1`')) + r'''),
    (re.compile(r'^data-catalog-tags\.md$'), re.compile(r'^(gcloud data-catalog tags (?:create|list) --entry=ENTRY)(?!.*--entry-group)'), r'\1 --entry-group=ENTRY_GROUP --location=us-central1',
     ''' + repr(LOC.format(arg='--entry=ENTRY', syn='(--entry=ENTRY : --entry-group=ENTRY_GROUP --location=LOCATION)', attr='entry', added='`--entry-group=ENTRY_GROUP --location=us-central1`')) + r'''),
    (re.compile(r'^data-catalog-tags\.md$'), re.compile(r'^(gcloud data-catalog tags (?:delete|update) TAG)(?!.*--entry=)'), r'\1 --entry=ENTRY --entry-group=ENTRY_GROUP --location=us-central1',
     ''' + repr(LOC.format(arg='TAG', syn='(TAG : --entry=ENTRY --entry-group=ENTRY_GROUP --location=LOCATION)', attr='tag', added='`--entry=ENTRY --entry-group=ENTRY_GROUP --location=us-central1`')) + r'''),
    (re.compile(r'^data-catalog-entries\.md$'), re.compile(r'^(gcloud data-catalog entries create entry1 .*--gcs-file-patterns=\S+)(?!.*--type)(.*)$'), r'\1\2 --type=FILESET',
     'the first `create` example passes `--gcs-file-patterns` without `--type`; the SYNOPSIS groups them (`[--type=TYPE : --gcs-file-patterns=[GCS_FILE_PATTERNS,...]]`) and gcloud 593.0.0 rejects it with "argument --gcs-file-patterns: --type must be specified.", so the runnable form adds `--type=FILESET` as the second example does'),
]
'''
open(ar, 'w', encoding='utf-8').write(t.replace(anchor, add + anchor))
print('ok')
