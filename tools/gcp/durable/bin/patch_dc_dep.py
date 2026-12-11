"""Data Catalog の廃止注記を gen_machine.py / add_runnable.py に入れる（1 回だけ実行）。
出典: https://docs.cloud.google.com/data-catalog/docs/deprecations（twin 2026-11-19 取得）。"""
import sys

gm, ar = sys.argv[1], sys.argv[2]

DC_Q = ('the Data Catalog deprecations page lists Data Catalog with deprecated date "February 3, 2025" and shutdown date "June 1, 2026", '
        'and says "This deprecation applies to Data Catalog metadata search and cataloging features (such as custom entries, entry groups, and tag templates). '
        'The Policy Tag Manager service (taxonomies and policy tags), which is used for column-level access control and dynamic data masking in BigQuery, '
        'isn\'t deprecated and continues to be served under the `datacatalog.googleapis.com` API endpoint. The `datacatalog.googleapis.com` API must remain '
        'enabled for projects that use BigQuery policy tags."; for metadata search and cataloging it points to Knowledge Catalog '
        '(https://docs.cloud.google.com/dataplex/docs/transition-to-dataplex-catalog) (https://docs.cloud.google.com/data-catalog/docs/deprecations, retrieved 2026-11-19)')


def rep(s, old, new):
    assert s.count(old) == 1, old[:80]
    return s.replace(old, new)


s = open(gm, encoding='utf-8').read()
s = rep(s, "DM_DEP = (", "DC_DEP = (" + repr(DC_Q) + ")\nDM_DEP = (")
s = rep(s, "    # Pub/Sub Lite は非推奨（2027-01-31 停止、2024-09-24 以降は新規不可）。REST・スキーマの全ページに出す（PSL_DEP）",
        "    # Data Catalog は検索・カタログ機能のみ廃止（2026-06-01 停止）、Policy Tag Manager は存続。REST・スキーマの全ページに出す（DC_DEP）\n"
        "    ('datacatalog', re.compile(r'\\A'), 'Deprecated (partly): ' + DC_DEP + '. Both the deprecated methods (entry groups, entries, tags, tag templates, search) '\n"
        "     'and the Policy Tag Manager methods (taxonomies, policy tags) are still in the Discovery documents'),\n"
        "    # Pub/Sub Lite は非推奨（2027-01-31 停止、2024-09-24 以降は新規不可）。REST・スキーマの全ページに出す（PSL_DEP）")
s = rep(s, "IAM_NOTES = {", "IAM_NOTES = {\n    'datacatalog': ['- Deprecated (partly): ' + DC_DEP + '. The Policy Tag Manager roles (for example `roles/datacatalog.categoryAdmin` and `roles/datacatalog.categoryFineGrainedReader`) are still used by BigQuery column-level access control.'],")
open(gm, 'w', encoding='utf-8').write(s)

t = open(ar, encoding='utf-8').read()
add = '''
# Data Catalog: 検索・カタログ機能は廃止（2026-06-01 停止）、Policy Tag Manager（taxonomies）は存続
_DC_Q = ''' + repr(DC_Q) + '''
for _p in ('data-catalog-crawler-runs.md', 'data-catalog-crawlers.md', 'data-catalog-entries.md', 'data-catalog-entry-groups.md', 'data-catalog-search.md',
           'data-catalog-tag-templates-add-iam-policy-binding.md', 'data-catalog-tag-templates-create.md', 'data-catalog-tag-templates-delete.md',
           'data-catalog-tag-templates-describe.md', 'data-catalog-tag-templates-fields.md', 'data-catalog-tag-templates-get-iam-policy.md',
           'data-catalog-tag-templates-remove-iam-policy-binding.md', 'data-catalog-tag-templates-set-iam-policy.md', 'data-catalog-tag-templates-update.md',
           'data-catalog-tags.md'):
    WARN[_p] = 'Deprecated: ' + _DC_Q + '. The commands on this page belong to the deprecated metadata search and cataloging features; they are still in the gcloud 593.0.0 help'
for _p in ('data-catalog-taxonomies-add-iam-policy-binding.md', 'data-catalog-taxonomies-describe.md', 'data-catalog-taxonomies-export.md',
           'data-catalog-taxonomies-get-iam-policy.md', 'data-catalog-taxonomies-import.md', 'data-catalog-taxonomies-list.md',
           'data-catalog-taxonomies-policy-tags.md', 'data-catalog-taxonomies-remove-iam-policy-binding.md', 'data-catalog-taxonomies-set-iam-policy.md'):
    WARN[_p] = 'Not deprecated: the commands on this page manage Policy Tag Manager taxonomies and policy tags; ' + _DC_Q
'''
anchor = "for _p in ('deployment-manager-deployments.md',"
t = rep(t, anchor, add.lstrip('\n') + anchor)
open(ar, 'w', encoding='utf-8').write(t)
print('ok')
