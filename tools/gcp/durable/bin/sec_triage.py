"""sec-err.tsv の 369 行を分類して sec-examples-triage.tsv を書く。使い方: sec_triage.py <S>"""
import json, sys
S = sys.argv[1]
noproj = json.load(open(S + '/gcp/sec-noproj.json')); art = set(json.load(open(S + '/gcp/sec-art.json'))); files = json.load(open(S + '/gcp/sec-files.json'))
R = lambda a, b: list(range(a, b + 1))
M = {}
def put(ids, cat, act):
    for i in ids: M[i] = (cat, act)
put([10, 11, 12, 32], 2, 'property access_context_manager/policy (FLAGS mention it); no change')
put([13, 16] + R(20, 30), 2, 'property access_context_manager/organization (FLAGS mention it); no change')
put([93, 94, 95, 96, 97, 105, 106, 107, 109, 112, 117, 123], 1, 'placeholder PROJECT_ID/PROJECT; no change')
put([108], 1, 'placeholder PAGE_SIZE; no change')
put([113, 115, 118, 120, 122, 114, 119], 1, 'placeholder IAP_IAM_RESOURCE (parses with a real resource type); no change')
put([98, 99], 3, 'WARN iap-oauth-clients.md (NAME as an ID needs --brand; no property); deprecated note already present')
put(R(168, 178) + [181], 1, 'placeholder GRANT_NAME/ENTITLEMENT_NAME/OPERATION_NAME (help: full name); no change')
put([183, 187, 188, 189], 1, 'output redirection > file (not a gcloud argument); no change')
put([368], 1, 'secrets: pipe to tr/base64 (not a gcloud argument); not rewritten (secret example)')
put(R(3, 8), 3, 'WARN access-approval-* (f1/org1 rejected; FLAGS: number)')
put([9], 3, 'WARN access-context-manager-authorized-orgs.md')
put([35], 3, 'WARN access-context-manager-perimeters-create.md')
put([38], 3, 'FILE_FIXES add --organization=organizations/123 (same-page create value)')
put([43], 4, 'WARN assured-workloads-create.md (invalid key project_id; valid key not determinable)')
put([51, 52], 3, 'WARN beyondcorp-operations.md')
put([53, 54, 55, 57], 3, 'WARN beyondcorp-security-gateways-applications-1.md (re-check after regeneration)')
put([56], 3, 'FILE_FIXES add --security-gateway=my-security-gateway (same-page value)')
put([59], 3, 'WARN beyondcorp-security-gateways-applications-2.md (re-check after regeneration)')
put([60, 61, 62, 63, 65], 3, 'WARN beyondcorp-security-gateways-{create,delete,describe,list,update}.md')
put([68], 3, 'WARN certificate-manager-maps-entries.md')
put(R(88, 92), 3, 'WARN compliance-manager-operations.md')
put([31], 4, 'FILE_FIXES --session-length=0 -> 0s; PROSE for the description')
put([41], 4, 'FILE_FIXES positional -> --organization=123 --location=us-central1')
put([83, 84], 4, 'FILE_FIXES --controls -> --cloud-control-details')
put([104, 110, 116, 121], 4, 'FILE_FIXES remove space before description= in --condition (wrap join)')
put([111], 4, 'FILE_FIXES --dest-group== -> --dest-group= (PROJECT_ID placeholder remains, cat 1)')
put([130], 4, 'FILE_FIXES drop extra positional laplace (then core/project, cat 2)')
put([132], 4, 'WARN kms-ekm-connections.md (basic role with condition; replacement role not determinable)')
put([135], 3, 'WARN kms-key-handles.md')
put([138, 139], 4, 'FILE_FIXES run gcloud beta kms keys versions update (other-track flags)')
put([140], 3, 'WARN kms-raw-decrypt.md (key-material example not rewritten)')
put([141, 142], 3, 'WARN kms-raw-encrypt.md (key-material example not rewritten)')
put([143, 144, 145, 146], 4, 'FILE_FIXES remove space in singleTenantHsmInstances/ my_sthi')
put([147], 4, 'FILE_FIXES drop extra positional proposal_id=my_proposal')
put([182], 3, 'WARN parametermanager-parameters-versions.md')
put([196, 197], 4, 'FILE_FIXES describe PARENT --asset=5678')
put([205], 4, 'FILE_FIXES fix unclosed quote of the second resource_parent value')
put([208, 209], 4, 'FILE_FIXES drop --organization with full asset name')
put([250, 251, 260, 261, 266, 267, 268, 269], 4, 'FILE_FIXES drop backticks around testFinding (file regex ^scc-findings(?:-\\d+)?\\.md$)')
put([259], 4, 'PRE 1546304400000"" -> " (keys scc-findings.md / -1.md / -2.md); splits the joined list --location=eu example')
put([305], 4, 'FILE_FIXES drop extra positional 123456 (list --parent)')
put([306], 4, 'WARN scc-manage-custom-modules-sha.md (full module name positional; no parent flag determinable)')
put([311, 312, 313, 314], 4, 'FILE_FIXES drop extra positional 123456 (simulate); dummy files then OK-auth')
put([315], 4, 'WARN scc-manage-custom-modules-sha.md (full module name positional)')
put([320], 4, 'FILE_FIXES --module-list=[ABC, DEF] -> --filter-modules=ABC,DEF')
put([351, 352, 353, 357], 4, 'FILE_FIXES drop repeated "scc notifications update"')
put([58], 3, 'FILE_FIXES add --security-gateway=my-security-gateway (same-page value); file dummy then core/project')
out = open(S + '/gcp/sec-examples-triage.tsv', 'w')
out.write('file\texample(100)\tcategory\taction\n')
cnt = {}; np_ok = 0
for l in open(S + '/gcp/sec-err.tsv'):
    f = l.rstrip('\n').split('\t')
    if not f[0].isdigit(): continue
    i = int(f[0]); k = f[0]
    if noproj.get(k, {}).get('st') == 'OK-auth': np_ok += 1
    if i in M: cat, act = M[i]
    elif k in files and files[k]['st'] == 'OK-auth': cat, act = 1, 'missing local file (dummy file -> OK-auth); no change' + (' (secret/key example not rewritten)' if f[1].startswith(('secrets-', 'kms-')) else '')
    elif k in files: cat, act = 1, 'missing local file; dummy-file content error only; no change'
    elif noproj.get(k, {}).get('st') == 'OK-auth': cat, act = 1, ('--project=p artifact (OK-auth without it)' if k in art else 'OK-auth without --project=p') + '; no change'
    else: raise SystemExit(f'unclassified {i}')
    cnt[cat] = cnt.get(cat, 0) + 1
    out.write(f'{f[1]}\t{f[3][:100]}\t{cat}\t{act}\n')
H = [('model-armor-templates.md', 'gcloud model-armor templates create/delete/describe/list/sanitize-*/update (on the run: line)', 4, 'PRE line breaks; FILE_FIXES list list -> list, --*-data -> --*-data-text (hidden, not in try_all)'),
     ('scc-posture-deployments.md', 'gcloud scc posture-deployments update x2 (on the sentence line)', 4, 'PRE line breaks (hidden, not in try_all)'),
     ('scc-postures.md', 'gcloud scc postures update x2 (on the sentence line)', 4, 'PRE line breaks; FILE_FIXES update_mask= -> --update-mask= (hidden, not in try_all)')]
for h in H: out.write('\t'.join(map(str, h)) + '\n')
print(cnt, 'noproj OK-auth', np_ok, 'files', len(files))
