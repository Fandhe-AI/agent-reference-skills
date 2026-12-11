"""data-pipelines の lifecycle 候補を data/lifecycle.json に足す（main の決定を反映）。使い方: lc_update.py <lifecycle.json> <candidates.json>"""
import json, sys
lf, cf = sys.argv[1:3]
s = open(lf, encoding='utf-8').read(); L = json.loads(s)
assert json.dumps(L, indent=1, ensure_ascii=False) == s
C = {e['svc']: e for e in json.load(open(cf, encoding='utf-8'))}
have = {e['svc'] for e in L}
assert not (have & set(C)), have & set(C)
CAUTION = (' CAUTION: gen_index keys LIFE by svc; this scoped entry would label the whole product. '
           'Use only if the index can show `scope`; otherwise keep it as Notes text.')
def strip_caution(n):
    assert n.endswith(CAUTION), n[-200:]
    return n[:-len(CAUTION)]
order = ['dataflow', 'composer', 'dataproc', 'metastore', 'datafusion', 'datastream']
new = []
for svc in order:
    e = dict(C[svc]); e['notes'] = strip_caution(e['notes'])
    if svc == 'composer':
        e['status'] = 'deprecated'
        e['scope'] = ('Managed Airflow (Legacy Gen 1) (formerly Cloud Composer 1) environments, and Managed Airflow (Gen 2) '
                      '(formerly Cloud Composer 2) environments with versions 2.0.x only; Managed Airflow (Gen 2) 2.1.x and later '
                      'and Managed Airflow (Gen 3) are not affected')
        e['dates'] = ('Legacy Gen 1: "On September 15, 2026 , all Managed Airflow (Legacy Gen 1) environments will reach their planned '
                      'end of life, and you won\'t be able to use them." (post-maintenance mode since March 25, 2024; no new Cloud Composer 1 '
                      'environments starting September 15, 2025); Gen 2 2.0.x: "On September 15, 2026 , versions 2.0.x of Managed Airflow '
                      '(Gen 2) will reach their planned end of life, and you won\'t be able to use them." (as stated on the page retrieved 2026-11-28)')
        old = ('Status: the planned end-of-life date is before the retrieval date (2026-11-28), so shut-down is used; however the pages '
               'retrieved on 2026-11-28 (composer-versioning-overview, composer-versions "approaching their end of life") still use the future '
               'tense, and no post-date statement was found.')
        assert old in e['notes'], 'composer status sentence not found'
        e['notes'] = e['notes'].replace(old, (
            'Status: deprecated (not shut-down) and limited by `scope`: the planned end-of-life date (September 15, 2026) is before the retrieval '
            'date (2026-11-28), but the pages retrieved on 2026-11-28 (composer-versioning-overview, composer-versions "approaching their end of '
            'life") still use the future tense, and no post-date statement was found; the dates are given as the source states them '
            '(same treatment as the translationhub entry).'))
    if svc == 'datafusion':
        old = ' This is a version-support policy, not a product deprecation; main decision whether to record it in lifecycle.json or only in Notes.'
        assert old in e['notes']
        e['notes'] = e['notes'].replace(old, ' This is a version-support policy, not a product deprecation; recorded here with `scope` limited to the unsupported versions.')
    # キーの順序を既存（scope 付きの aiplatform）にそろえる
    keys = ['svc', 'status', 'scope', 'dates', 'successor', 'url', 'quote', 'notes', 'retrieved']
    assert set(e) == set(keys), set(e) ^ set(keys)
    new.append({k: e[k] for k in keys})
for e in L:
    if e['svc'] == 'dataprocrm':
        old = 'IAM title "Managed Service for Apache Spark Resource Manager"; no specific docs page or notice found (parent product is active in Services Summary).'
        assert e['notes'] == old, e['notes']
        e['notes'] = ('IAM title "Managed Service for Apache Spark Resource Manager". Docs page: https://docs.cloud.google.com/managed-spark/docs/guides/dataprocrm-audit-logging '
                      '("Cloud Audit Logs for Dataproc Resource Manager let you track administrative and data-access operations on your resources"; '
                      'query `protoPayload.serviceName="dataprocrm.googleapis.com"`; in the Managed Service for Apache Spark navigation under serverless monitoring, '
                      'retrieved 2026-11-28). No deprecation notice found (parent product is active in Services Summary).')
        e['retrieved'] = '2026-11-28'
L += new
open(lf, 'w', encoding='utf-8').write(json.dumps(L, indent=1, ensure_ascii=False))
print('added', [e['svc'] for e in new], 'total', len(L))
