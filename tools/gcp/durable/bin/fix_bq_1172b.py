def ed(p, pairs):
    t = open(p, encoding='utf-8').read()
    for old, new, n in pairs:
        c = t.count(old); assert c == n, (p, old[:70], c)
        t = t.replace(old, new)
    open(p, 'w', encoding='utf-8').write(t)
def addnote(p, line, before='\n- Source: https://'):
    t = open(p, encoding='utf-8').read(); i = t.index(before)
    open(p, 'w', encoding='utf-8').write(t[:i] + '\n' + line + t[i:])
p = 'access-control-iam/authorized-views.md'
ed(p, [('and `sources[].resource` is a single string, not a list.\n\n```yaml\n- egressTo:',
        'and `sources[].resource` is a single string, not a list. `sourceRestriction: SOURCE_RESTRICTION_ENABLED` is added, which `egressFrom` requires when `sources` is set.\n\n```yaml\n- egressTo:', 1),
       ('  egressFrom:\n    identities:\n    - CALLER_R\n    sources:\n    - resource: projects/project_r\n',
        '  egressFrom:\n    identities:\n    - CALLER_R\n    sources:\n    - resource: projects/project_r\n    sourceRestriction: SOURCE_RESTRICTION_ENABLED\n', 1)])
addnote(p, '- Corrected from the official docs: the egress rule sets `egressFrom.sources` without `sourceRestriction`; when `sources` is not empty, `sourceRestriction` must be `SOURCE_RESTRICTION_ENABLED` (Access Context Manager `EgressFrom`).')
p = 'data-transfer-scheduled-queries/scheduling-queries.md'
ed(p, [('`iam.serviceAccounts.list` (to list your service accounts), `iam.serviceAccountUser` (to assign a service account to a scheduled query) |',
        '`iam.serviceAccounts.list` (to list your service accounts), `iam.serviceAccounts.actAs` (in the Service Account User role `roles/iam.serviceAccountUser`; to assign a service account to a scheduled query) |', 1)])
addnote(p, '- Corrected from the official docs: the console permission list names `iam.serviceAccountUser`, which is a role (`roles/iam.serviceAccountUser`), not a permission; the permission it grants for assigning a service account is `iam.serviceAccounts.actAs`.')
p = 'dataform/create-tables.md'
t = open(p, encoding='utf-8').read()
old = '```\n\n```sql\nconfig {\n  type: "table",\n  description: "Description of the table.",\n  columns: {\n    column1_name: "Description of the first column",\n    column2_name: "Description of the second column",\n    column3_name: "Description of the third column",'
new = '```\n\nAdapted (not in the official docs): the `columns` keys `column1_name`, `column2_name` and `column3_name` are written `column_1_name`, `column_2_name` and `column_3_name`, the column names the `SELECT` produces.\n\n```sql\nconfig {\n  type: "table",\n  description: "Description of the table.",\n  columns: {\n    column_1_name: "Description of the first column",\n    column_2_name: "Description of the second column",\n    column_3_name: "Description of the third column",'
assert t.count(old) == 1; open(p, 'w', encoding='utf-8').write(t.replace(old, new))
addnote(p, '- Corrected from the official docs: the column-description example documents `column1_name` to `column3_name` while its `SELECT` produces `column_1_name` to `column_3_name`; the `columns` keys are aligned with the `SELECT`.')
print('ok')
