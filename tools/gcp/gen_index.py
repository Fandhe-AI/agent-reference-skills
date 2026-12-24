#!/usr/bin/env python3
"""gcp-services-index の references を実測データから生成する。 python -I gen_index.py <out_skill_dir>"""
import sys, os, re, json, glob, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from product_map import P, D, skill_for_api
from group_map import M
out = sys.argv[1]; data = os.path.join(HERE, 'data')
DATE = '2026-11-14'; IAM_DATE = '2026-12-23'; GCLOUD = '593.0.0'; DISC = 'googleapis/google-api-python-client@ff2498706a01'
OLD = {'cloudfunctions':'Cloud Functions','dataplex':'Dataplex Universal Catalog','dataproc':'Dataproc','composer':'Cloud Composer',
 'recaptchaenterprise':'reCAPTCHA Enterprise','discoveryengine':'Vertex AI Search','biglake':'BigLake','datastudio':'Looker Studio',
 'ces':'Gemini Enterprise for Customer Experience','aiplatform':'Vertex AI','cloudaicompanion':'Duet AI in Google Cloud','geminicloudassist':'Duet AI in Google Cloud'}
def cell(s): return re.sub(r'\s+', ' ', (s or '—').replace('|', '\\|')).strip() or '—'
def w(path, text):
    p = os.path.join(out, path); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w', encoding='utf-8').write(text)
# 製品情報
disc = collections.defaultdict(list)
for f in sorted(glob.glob(f'{data}/discovery/*.json')):
    d = json.load(open(f)); disc[d['name']].append(d)
ALIAS = {'cloudsql':'sql','cloudkms':'kms','cloudscheduler':'scheduler','cloudtasks':'tasks','cloudbuild':'builds','cloudfunctions':'functions',
 'securitycenter':'scc','artifactregistry':'artifacts','clouddeploy':'deploy','cloudasset':'asset','privilegedaccessmanager':'pam','secretmanager':'secrets',
 'cloudtrace':'trace','servicedirectory':'service-directory','networkmanagement':'network-management','networkconnectivity':'network-connectivity',
 'networksecurity':'network-security','networkservices':'network-services','apigateway':'api-gateway','vmwareengine':'vmware','certificatemanager':'certificate-manager',
 'accesscontextmanager':'access-context-manager','accessapproval':'access-approval','datamigration':'database-migration','managedkafka':'managed-kafka',
 'resourcemanager':'resource-manager','deploymentmanager':'deployment-manager','developerconnect':'developer-connect','securesourcemanager':'source-manager',
 'workloadmanager':'workload-manager','backupdr':'backup-dr','orgpolicy':'org-policies','cloudquotas':'quotas','serviceusage':'services','servicehealth':'service-health',
 'essentialcontacts':'essential-contacts','datacatalog':'data-catalog','oracledatabase':'oracle-database','recaptchaenterprise':'recaptcha','cloudsupport':'support',
 'appengine':'app','infra-manager':'infra-manager','config':'infra-manager','configdelivery':None,'cloudconfig':None,'clouderrorreporting':'error-reporting',
 'cloudidentity':'identity','cloudshell':'cloud-shell','composer':'composer','dataform':None,
 # gcloud ml は Cloud ML APIs（language / speech / video / vision）で、IAM の ml（AI Platform Training & Prediction）とは別
 'ml':None,'aiplatform':'ai','vectorsearch':'vector-search'}
prod = {}
bad = []
for svc, skill in P.items():
    t = open(f'{data}/iam_pages/{svc}.md.txt', encoding='utf-8', errors='replace').read()
    m = re.search(r'IAM roles and permissions for (.+?)\.\s+To\b', t.replace('\n', ' '))
    title = m.group(1) if m else svc
    if svc == 'generativelanguage':  # gcp-* が持つのは IAM ページだけ。API 本体は google-gemini-api スキル
        title = 'Gemini API (IAM roles only; for the API itself use the google-gemini-api skill)'
    if svc == 'jobfunctions':  # 製品のページではなく、見出しの文が他のページと違う
        title = 'Predefined roles for job functions (permission lists not included)'
    roles = set(re.findall(r'#### [^|]*?\(`(roles/[A-Za-z0-9_.\-/]+)`\)', t))
    prefixes = sorted({r.split('/')[1].split('.')[0] for r in roles})
    nroles = len(roles)
    ds = disc.get(svc, [])
    pref = None
    if ds:
        stable = [x for x in ds if not re.search(r'alpha|beta', x['version'])]
        pref = (stable or ds)[-1]
    cand = ALIAS.get(svc, svc if svc in M else None)
    grp = [cand] if cand and cand in M else []
    if svc == 'config': grp = ['infra-manager']
    for g in grp:
        if M[g] != skill: bad.append((svc, skill, g, M[g]))
    prod[svc] = dict(skill=skill, title=title, prefixes=prefixes, nroles=nroles, disc=pref, vers=sorted({x['version'] for x in ds}), grp=grp)
if bad:
    print('MISMATCH', bad); sys.exit(1)
cats = collections.defaultdict(list)
for svc, p in prod.items(): cats[p['skill']].append(svc)
STATUS = '未収録（予定）'
LIFE = {x['svc']: x for x in json.load(open(os.path.join(data, 'lifecycle.json'))) if x['status'] in ('shut-down', 'deprecated')}
LABEL = {'shut-down': 'Shut down', 'deprecated': 'Deprecated'}
DEPR = {'deploymentmanager': 'Deployment Manager is being retired: support ended 2026-04-01, new users cannot use it from 2026-06-30, and the service shuts down on or after 2027-06-30 (extended support ends at the latest 2027-03-31). The successor is Infrastructure Manager (`infra-manager`, `config.googleapis.com`). Source: https://docs.cloud.google.com/deployment-manager/docs/deprecations (retrieved 2026-11-14).'}
# 深層スキルを main に投入済みのもの。スキル PR では products/<skill>.md だけを差し替え、lookup / README / SKILL.md は波の完了時に更新する（計画 2-A (h)）
PUBLISHED = {'gcp-foundation', 'gcp-cli', 'gcp-run', 'gcp-storage', 'gcp-databases-relational', 'gcp-databases-nosql', 'gcp-gke', 'gcp-compute', 'gcp-networking', 'gcp-load-balancing', 'gcp-security', 'gcp-security-compliance', 'gcp-observability', 'gcp-integration', 'gcp-messaging-workflows', 'gcp-devops', 'gcp-iac', 'gcp-bigquery', 'gcp-knowledge-catalog', 'gcp-agent-platform', 'gcp-agent-search', 'gcp-gemini-enterprise-cx', 'gcp-data-pipelines', 'gcp-agent-platform-ml', 'gcp-ai-apis', 'gcp-dialogflow', 'gcp-media-apis', 'gcp-sdp-fraud-defense', 'gcp-architecture', 'gcp-api-management', 'gcp-apigee', 'gcp-apigee-ops', 'gcp-hybrid-migration', 'gcp-vmware-engine', 'gcp-sap', 'gcp-sap-apps'}
# 対象外（OUT）にした理由。out-of-scope.md の Notes に出す（再生成で消えないよう生成器に置く。gcp-ai-apis 系 4 スキルの選定、2026-11-28 の決定 3。
# 文面は durable/ai-apis/ai-apis-selection.md の「対象外にする製品」節、docs の所在は同ファイルの「製品名と docs の所在」節で 2026-11-28 に確認したもの）
OUT_REASON = {
 'cloudiot': 'shut down on 2023-08-16 (the `cloudiot` row of `../lifecycle/shutdown-and-deprecated.md`), and there are no docs (`https://docs.cloud.google.com/iot/docs` returns 404, checked 2026-11-28)',
 'contentwarehouse': 'shut down on 2025-01-16 (the `contentwarehouse` row of `../lifecycle/shutdown-and-deprecated.md`); the docs remain, but the product can no longer be used, so no REST or IAM pages are generated for it either',
 'fleetengine': 'the docs are on the Google Maps Platform side (https://developers.google.com/maps/documentation/mobility/fleet-engine/essentials ; `https://docs.cloud.google.com/fleet-engine/docs` returns 404, checked 2026-11-28), and Google Maps Platform is outside the scope of the gcp-* skills',
 'routeoptimization': 'the docs are on the Google Maps Platform side (https://developers.google.com/maps/documentation/route-optimization ; `https://docs.cloud.google.com/route-optimization/docs` returns 404, checked 2026-11-28), and Google Maps Platform is outside the scope of the gcp-* skills',
 'telcoautomation': 'an industry-specific API ("Industry Specific" in the product menu; the Networking section of the Services Summary, https://cloud.google.com/terms/services), and industry-specific APIs are outside the scope of the gcp-* skills; the docs (https://docs.cloud.google.com/telecom-network-automation/docs/overview ) have 12 pages, and the IAM roles are Beta (checked 2026-11-28)',
 'stream': 'Immersive Stream; there are no docs (the `stream` docs return 404, and `immersive-stream/docs` redirects to `/docs/ai-ml`), and the product is not in the current Services Summary, https://cloud.google.com/terms/services (checked 2026-11-28)',
 'speakerid': 'there are no docs (the `speaker-id` docs return 404, and `https://cloud.google.com/speaker-id` redirects to `/gemini-enterprise-cx`), and the product is not in the current Services Summary, https://cloud.google.com/terms/services (checked 2026-11-28)',
 'cloudoptimization': 'there are no docs (`https://docs.cloud.google.com/optimization/docs` returns 404, and `https://cloud.google.com/optimization` redirects to `/ai`, checked 2026-11-28); a migration to Route Optimization is not confirmed in the official text, and Route Optimization is a Google Maps Platform product too',
 # gcp-api-management / gcp-apigee / gcp-apigee-ops / gcp-hybrid-migration / gcp-vmware-engine の選定（durable/apimig/decisions.md、2026-11-30）
 'endpointsportal': 'deprecated on March 21, 2022 and shut down on March 21, 2023 (the `endpointsportal` row of `../lifecycle/shutdown-and-deprecated.md`); the IAM page has only the Endpoints Portal Service Agent role. Cloud Endpoints itself (OpenAPI / gRPC with ESP / ESPv2) is in `gcp-api-management`',
 'rapidmigrationassessment': 'reached end of sale on July 30, 2024 and was shut down on June 30, 2025 (the `rapidmigrationassessment` row of `../lifecycle/shutdown-and-deprecated.md`); Migration Center, which continues, is in `gcp-hybrid-migration`',
 'marketplacesolutions': 'the gcloud group is `mps`; there are no docs (`https://docs.cloud.google.com/marketplace-solutions/docs`, `ibm-power/docs` and `power-systems/docs` return 404, checked 2026-11-30); gcloud 593.0.0 has only `gcloud alpha mps`, whose subgroups are hidden, and all IAM roles are Beta',
 # 2026-12-24 に加えた IAM のサービスページ（所在は同日に確認）
 'roads': 'the docs are on the Google Maps Platform side (https://developers.google.com/maps/documentation/roads-management-insights/overview , checked 2026-12-24), and Google Maps Platform is outside the scope of the gcp-* skills',
 'navigationconnect': 'the docs are on the Google Maps Platform side (https://developers.google.com/maps/documentation/navigation/connect/overview , checked 2026-12-24), and Google Maps Platform is outside the scope of the gcp-* skills',
 'health': 'the Google Health API is the next generation of the Fitbit Web API, and its docs are on Google for Developers (https://developers.google.com/health , checked 2026-12-24), not in the Google Cloud docs; it is not the Cloud Healthcare API (`healthcare`)',
 'flow': 'there are no Google Cloud docs (`https://docs.cloud.google.com/flow/docs` returns 404, checked 2026-12-24); the description of `roles/flow.editor` on the IAM page refers to "Flow generated media"',
 'universalledger': 'an industry-specific API for financial institutions (under "Industry solutions" in the Google Cloud docs, https://docs.cloud.google.com/universal-ledger , checked 2026-12-24), and industry-specific APIs are outside the scope of the gcp-* skills',
 'automotivecustomdata': 'there are no docs (`https://docs.cloud.google.com/automotive-custom-data/docs` returns 404, checked 2026-12-24), and the IAM page has only the Automotive Custom Data Service Agent role',
}
# IAM のサービスページを持たない対象外の項目（gcloud グループ・docs のまとまり）。out-of-scope.md の Notes に出す（apimig の選定、2026-11-30）
EXTRA_OUT = [
 ('Cloud API Registry, gcloud group `api-registry` only (the IAM role page is in `gcp-api-management`)', 'every command of the group in gcloud 593.0.0 is removed, and the error message points to `gcloud alpha agent-registry` (the successor, owned by `gcp-agent-platform`); it is not Apigee Registry (`apigeeregistry`, owned by `gcp-api-management`)'),
 ('Google Distributed Cloud air-gapped', 'the docs under https://docs.cloud.google.com/distributed-cloud/hosted/docs/latest/ describe a product that uses its own `gdcloud` CLI and KRM API and has no matching IAM service page, gcloud group or Discovery document; it is out of scope in line with `gcp-gke`, which covers only Google Distributed Cloud (software only)'),
]
# 理由だけが残らないよう、OUT_REASON の svc が product_map で OUT であることを検査する
_ro = [k for k in OUT_REASON if P.get(k) != 'OUT']
if _ro: raise SystemExit(f'OUT_REASON: not OUT in product_map: {_ro}')
# Discovery の documentationLink が別製品のトップを指すもの（URL, Notes 行）
DOCS_FIX = {'datalineage': ('https://docs.cloud.google.com/knowledge-catalog/docs/about-data-lineage',
            'Docs (Data Lineage API): the Discovery document gives `https://cloud.google.com/data-catalog`, the top page of Data Catalog; the Docs column links the data lineage overview of Knowledge Catalog instead (retrieved 2026-11-21).'),
 'jobfunctions': ('https://docs.cloud.google.com/iam/docs/job-functions/roles-for-job-functions',
            'Predefined roles for job functions (`jobfunctions`) is not a product but a list of 9 `roles/iam.*` roles, such as `roles/iam.dataScientist` and `roles/iam.securityAuditor`. `gcp-foundation` lists their IDs, titles, and descriptions (`references/iam-guides/role-types/job-function-roles.md`), but not their permissions: see https://docs.cloud.google.com/iam/docs/roles-permissions/jobfunctions . The Docs column links the page that describes which role suits which job (checked 2026-12-24).')}
# 状態の表示。範囲の限定（scope）があれば括弧で添える（例: Data Catalog は検索・カタログ機能のみ停止）
def life_label(x): return LABEL[x['status']] + (f' ({x["scope"]})' if x.get('scope') else '')
def status(skill): return '対象外' if skill == 'OUT' else ('収録済み' if skill in PUBLISHED else STATUS)
# lifecycle.json には IAM のサービスページを持たない svc（Discovery だけの vision・videointelligence 等）も入りうる。prod は IAM の svc だけなので、
# その svc は Discovery の title と product_map の D（skill_for_api）から製品名・担当を引く（prod[svc] の KeyError を防ぐ）
def ltitle(svc): return prod[svc]['title'] if svc in prod else ((disc.get(svc) or [{}])[-1].get('title') or svc)
def lskill(svc):
    s = prod[svc]['skill'] if svc in prod else skill_for_api(svc)
    if not s: raise SystemExit(f'lifecycle.json: no owner skill for {svc}')
    return '対象外' if s == 'OUT' else f'`{s}`'
rows_index = []
for skill, svcs in sorted(cats.items()):
    name = 'out-of-scope' if skill == 'OUT' else skill
    groups = sorted(g for g, s in M.items() if s == skill)
    # 例に使うグループは GA コマンドを持つもの（alpha / beta 専用グループは `gcloud <g> --help` が GA では失敗する）
    _gc = {l.split('\t')[0]: int(l.split('\t')[1]) for l in list(open(f'{data}/groups.tsv'))[1:]}
    ex_g = [g for g in groups if _gc.get(g, 0) > 0]
    L = [f'---\nsource: https://docs.cloud.google.com/iam/docs/roles-permissions\n---\n',
         f'# {"Out-of-scope products" if skill == "OUT" else "Products owned by " + skill}\n',
         '## Signature / Usage\n',
         ('These products are not covered by any gcp-* skill (status: 対象外). Use the official documentation.\n' if skill == 'OUT' else f'Owner skill: `{skill}` (status: {status(skill)}). gcloud groups: ' + (', '.join(f'`{g}`' for g in groups) or '—') + '.\n'),
         '| Product | REST service (Discovery) | Overview | gcloud group | IAM role prefix | Roles | Former name | Lifecycle | Docs | Status |', '|---|---|---|---|---|---|---|---|---|---|']
    for svc in sorted(svcs, key=lambda s: prod[s]['title'].lower()):
        p = prod[svc]; dd = p['disc']
        svc_cell = f'`{dd["rootUrl"].split("//")[1].rstrip("/")}` ({", ".join(p["vers"])})' if dd else '—'
        ov = dd.get('description') if dd else None
        docs = (dd.get('documentationLink') if dd else None)
        if svc in DOCS_FIX: docs = DOCS_FIX[svc][0]
        if not docs or 'learnmoreurl' in docs or docs.rstrip('/') in ('https://cloud.google.com', 'https://docs.cloud.google.com'):
            docs = f'https://docs.cloud.google.com/iam/docs/roles-permissions/{svc}'
        L.append('| ' + ' | '.join([cell('Google Cloud Lakehouse' if svc == 'biglake' else p['title']), cell(svc_cell), cell(ov), cell(', '.join(f'`{g}`' for g in p['grp'])),
                 cell(', '.join(f'`{x}.`' for x in p['prefixes'])), str(p['nroles']), cell(OLD.get(svc)), cell(life_label(LIFE[svc]) if svc in LIFE else ('Deprecated' if svc in DEPR else None)), docs, status(skill)]) + ' |')
        rows_index.append((p['title'], skill, svc))
    L += ['', '```bash', 'gcloud --help', *([f'gcloud {ex_g[0]} --help'] if ex_g and skill != 'OUT' else []), '```', '',
          ('The first command shows the top-level help, which lists the GA command groups; the second lists the commands of one group (replace `' + ex_g[0] + '` with another group in the list above; a group without GA commands needs `gcloud alpha` or `gcloud beta` before its name).' if ex_g and skill != 'OUT' else 'The command shows the top-level help, which lists the GA command groups.')
          + ' Every top-level group, including the alpha- and beta-only groups, is listed with its owner skill in `../gcloud-groups/assignment.md` (from `gcloud meta list-commands`).', '',
          '## Notes', '', f'- Product list: IAM roles-permissions service pages ({len(prod)} services) as of {IAM_DATE}.',
          f'- REST service, version list, Overview and Docs come from Discovery documents ({DISC}); products without a Discovery document show "—".',
          f'- gcloud groups from `gcloud meta list-commands` ({GCLOUD}); the column is filled only where the group name equals the IAM service name. The full group assignment is in `references/gcloud-groups/assignment.md`.',
          *[f'- Deprecation ({prod[v]["title"]}): {DEPR[v]}' for v in svcs if v in DEPR],
          *[f'- {DOCS_FIX[v][1]}' for v in sorted(svcs) if v in DOCS_FIX],
          *[f'- Out-of-scope reason ({prod[v]["title"]}, `{v}`): {OUT_REASON[v]}.' for v in sorted(svcs, key=lambda s: prod[s]['title'].lower()) if skill == 'OUT' and v in OUT_REASON],
          *[f'- Out-of-scope reason ({n}): {r}.' for n, r in EXTRA_OUT if skill == 'OUT'],
          *[f'- Lifecycle ({prod[v]["title"]}): {life_label(LIFE[v])}. Dates: {LIFE[v]["dates"]}.' + (f' Successor: {LIFE[v]["successor"]}.' if LIFE[v].get("successor") else '') + f' Source: {LIFE[v]["url"]} (retrieved {LIFE[v].get("retrieved", DATE)}).' for v in svcs if v in LIFE],
          *(['- Licensing change (Google Cloud VMware Engine): effective June 30, 2027, a Bring Your Own License (BYOL) model is mandatory; see the Notes of `../lifecycle/shutdown-and-deprecated.md`. Source: https://docs.cloud.google.com/vmware-engine/docs/service-announcements (retrieved 2026-12-24).'] if skill == 'gcp-vmware-engine' else []),
          f'- Lifecycle information covers only products confirmed against official pages as of {DATE}' + ''.join(f' ({prod[v]["title"]}: {LIFE[v]["retrieved"]})' for v in sorted(svcs) if v in LIFE and LIFE[v].get('retrieved')) + ' (see `../lifecycle/shutdown-and-deprecated.md`); a product without a Lifecycle entry is not confirmed to be available. Check the official product page before use.',
          f'- Source: https://docs.cloud.google.com/iam/docs/roles-permissions (retrieved {IAM_DATE}; content licensed under CC BY 4.0, code samples under Apache 2.0, https://developers.google.com/site-policies).',
          '', '## Related', '', '- [assignment.md](../gcloud-groups/assignment.md)', '- [renamed-products.md](../renames/renamed-products.md)', '']
    w(f'references/products/{name}.md', '\n'.join(L))
# README for products
rd = ['# Products', '', '| Name | Description | Path |', '|---|---|---|']
for skill in sorted(cats): 
    n = 'out-of-scope' if skill == 'OUT' else skill
    rd.append(f'| {n} | {"Out-of-scope products" if skill=="OUT" else "Products owned by this skill"} ({len(cats[skill])}) | [{n}.md](./{n}.md) |')
w('references/products/README.md', '\n'.join(rd) + '\n')
# product-name lookup
NEW = {'cloudfunctions':'Cloud Run functions','ces':'Gemini for customer experience','dataplex':'Knowledge Catalog','dataproc':'Managed Service for Apache Spark','composer':'Managed Service for Apache Airflow',
 'recaptchaenterprise':'Fraud Defense (reCAPTCHA Enterprise)','discoveryengine':'Agent Search','biglake':'Google Cloud Lakehouse','aiplatform':'Agent Platform (Gemini Enterprise Agent Platform)', 'datastudio':'Data Studio', 'cloudaicompanion':'Gemini for Google Cloud'}
for svc, nm in NEW.items():
    rows_index.append((f'{nm} (formerly {OLD[svc]})', prod[svc]['skill'], svc))
    rows_index.append((f'{OLD[svc]} (now {nm})', prod[svc]['skill'], svc))
rows_index.append(('Vertex AI Agent Engine (formerly LangChain on Vertex AI)', prod['aiplatform']['skill'], 'aiplatform'))
# Cloud Load Balancing / Cloud CDN / Media CDN は独立した IAM サービスを持たない（compute / networkservices の一部）ため、ガイドの担当スキルを別行で引けるようにする
if 'gcp-load-balancing' in PUBLISHED:
    for nm, svc in [('Cloud Load Balancing (guides; gcloud compute / REST in gcp-compute)', 'compute'), ('Cloud CDN (guides; gcloud compute / REST in gcp-compute)', 'compute'),
                    ('Media CDN (guides; gcloud edge-cache / REST in gcp-networking)', 'networkservices'), ('Service Extensions (guides; gcloud service-extensions / REST in gcp-networking)', 'networkactions')]:
        rows_index.append((nm, 'gcp-load-balancing', svc))
# Architecture Center / Well-Architected Framework は製品ではなく IAM サービスも持たないため、設計ガイドの担当スキルを別行で引けるようにする（IAM service id は —）
if 'gcp-architecture' in PUBLISHED:
    for nm in ['Cloud Architecture Center (design guides)', 'Google Cloud Well-Architected Framework (formerly Architecture Framework)',
               'Google Cloud Architecture Framework (now Well-Architected Framework)', 'Enterprise foundations blueprint (formerly security foundations blueprint)',
               'Security foundations blueprint (now enterprise foundations blueprint)']:
        rows_index.append((nm, 'gcp-architecture', None))
# SAP on Google Cloud のソリューションガイドは専用の IAM サービス・gcloud グループ・Discovery document を持たないため、担当スキルを別行で引けるようにする（IAM service id は —）
if 'gcp-sap' in PUBLISHED:
    for nm, sk in [('SAP on Google Cloud (SAP HANA, SAP NetWeaver, HA, certified machine types)', 'gcp-sap'), ("Google Cloud's Agent for SAP (Backint, disk snapshot, monitoring)", 'gcp-sap'),
                   ('Bare Metal Solution for SAP', 'gcp-sap'), ('RISE with SAP on Google Cloud', 'gcp-sap'),
                   ('ABAP SDK for Google Cloud (on-premises or any cloud, SAP BTP)', 'gcp-sap-apps'), ('BigQuery Connector for SAP', 'gcp-sap-apps'),
                   ('Agent Platform SDK for ABAP (formerly Vertex AI SDK for ABAP)', 'gcp-sap-apps'), ('Vertex AI SDK for ABAP (now Agent Platform SDK for ABAP)', 'gcp-sap-apps'),
                   ('Google SecOps for SAP', 'gcp-sap-apps')]:
        rows_index.append((nm, sk, None))
rows_index.sort(key=lambda r: r[0].lower())
L = ['---\nsource: https://docs.cloud.google.com/iam/docs/roles-permissions\n---\n', '# Product name to owner skill', '', '## Signature / Usage', '',
     '| Product | Owner skill | IAM service id |', '|---|---|---|']
for t, s, svc in rows_index: L.append(f'| {cell(t)} | {"対象外" if s=="OUT" else "`"+s+"`"} | {"—" if svc is None else "`"+svc+"`"} |')
L += ['', '```bash', 'grep -i "<product>" references/lookup/product-to-skill.md', '```', '', '## Notes', '', f'- {len(prod)} IAM service ids as of {IAM_DATE}.', '- `—` in the IAM service id column marks design-guide entries (Architecture Center, Well-Architected Framework, enterprise foundations blueprint) and SAP solution guides that have no IAM service.',
      f'- Source: https://docs.cloud.google.com/iam/docs/roles-permissions (retrieved {IAM_DATE})', '', '## Related', '', '- [products/README.md](../products/README.md)', '']
w('references/lookup/product-to-skill.md', '\n'.join(L))
w('references/lookup/README.md', '# Lookup\n\n| Name | Description | Path |\n|---|---|---|\n| product-to-skill | Product name to owner skill | [product-to-skill.md](./product-to-skill.md) |\n')
# gcloud groups
gc = {}
for l in list(open(f'{data}/groups.tsv'))[1:]:
    g, a, b, c = l.rstrip('\n').split('\t'); gc[g] = (int(a), int(b), int(c))
L = ['---\nsource: https://docs.cloud.google.com/sdk/gcloud/reference\n---\n', '# Owner skill of each gcloud top-level group', '', '## Signature / Usage', '',
     f'All {len(gc)} top-level groups of gcloud {GCLOUD} ({sum(1 for v in gc.values() if v[0])} have GA commands).', '', '| Group | Owner skill | GA | alpha | beta |', '|---|---|---|---|---|']
for g in sorted(gc): L.append(f'| `{g}` | {"対象外" if M[g]=="OUT" else "`"+M[g]+"`"} | {gc[g][0]} | {gc[g][1]} | {gc[g][2]} |')
L += ['', '```bash', 'gcloud meta list-commands | awk \'{print $2}\' | sort -u', '```', '', '## Notes', '',
      f'- Counts are the numbers of commands listed by `gcloud meta list-commands` ({GCLOUD}, {DATE}); `alpha` / `beta` are command tracks counted per group.',
      '- The standalone `bq` and `gsutil` programs are separate CLIs, not part of gcloud; `bq` is owned by `gcp-bigquery`, and `gcloud storage` (which replaces `gsutil`) is owned by `gcp-storage`. The `bq` row above is the `gcloud bq` group inside gcloud, which is a different thing from the standalone `bq` program.',
      '- Later removals, not reflected in the counts above. gcloud 595.0.0 (2026-12-08) removed `gcloud notebooks runtimes`, `gcloud notebooks instances` and `gcloud notebooks environments`; use `gcloud workbench instances` instead. Only `gcloud notebooks locations` remains in the group, and the alpha and beta `notebooks` groups are marked deprecated.',
      '- gcloud 596.0.0 (2026-12-15) removed the `entries`, `entry-groups`, `tag-templates`, `tags` and `search` commands of `gcloud data-catalog`; use `gcloud dataplex` (`entries`, `entry-groups`, `aspect-types`) instead. `taxonomies` remains in all tracks, and `crawlers` and `crawler-runs` remain in alpha.',
      '- gcloud 595.0.0 also deprecated `gcloud container fleet policycontroller` (and its `gcloud container hub` alias); see the `anthospolicycontroller` row of `../lifecycle/shutdown-and-deprecated.md`.',
      '- After March 2027, `gsutil` will no longer be included in the default Google Cloud CLI installation package. Migrate to `gcloud storage`, or install `gsutil` separately from PyPI (https://docs.cloud.google.com/storage/docs/gsutil, retrieved 2026-12-24).',
      f'- Source: https://docs.cloud.google.com/sdk/gcloud/reference (retrieved {DATE}); removals and deprecations: https://docs.cloud.google.com/sdk/docs/release-notes (retrieved 2026-12-24)', '', '## Related', '', '- [products/README.md](../products/README.md)', '']
w('references/gcloud-groups/assignment.md', '\n'.join(L))
w('references/gcloud-groups/README.md', '# gcloud groups\n\n| Name | Description | Path |\n|---|---|---|\n| assignment | Owner skill of every gcloud group | [assignment.md](./assignment.md) |\n')
# lifecycle
L = ['---\nsource: https://docs.cloud.google.com/terms/deprecation\n---\n', '# Shut-down and deprecated products', '', '## Signature / Usage', '',
     '| IAM service id | Product | Status | Dates | Successor | Owner skill | Evidence |', '|---|---|---|---|---|---|---|']
for svc, x in sorted(LIFE.items()):
    L.append(f'| `{svc}` | {cell(ltitle(svc))} | {cell(life_label(x))} | {cell(x["dates"])} | {cell(x.get("successor"))} | {lskill(svc)} | {x["url"]} |')
L += ['| `deploymentmanager` | Cloud Deployment Manager | Deprecated | support ended 2026-04-01; new users blocked from 2026-06-30; shutdown on or after 2027-06-30 | Infrastructure Manager | `gcp-iac` | https://docs.cloud.google.com/deployment-manager/docs/deprecations |', '',
      '```bash', 'grep -i "<product>" references/lifecycle/shutdown-and-deprecated.md', '```', '', '## Notes', '',
      f'- Confirmed against official pages on {DATE}' + ''.join(f' ({ltitle(v)}: {x["retrieved"]})' for v, x in sorted(LIFE.items()) if x.get('retrieved')) + '; each entry cites the page that states the dates. A date that has already passed is shown as stated by the page.',
      '- Google Cloud VMware Engine continues and is not listed as deprecated, but its licensing changes: effective June 30, 2027, it transitions to a mandatory Bring Your Own License (BYOL) model. Existing on-demand (pay-as-you-go) nodes need a valid customer-managed VMware Cloud Foundation (VCF) license key before July 1, 2027, and license-included committed use discounts need valid license keys when each commitment expires. License-included VCF usage cannot be added after October 15, 2025 (https://docs.cloud.google.com/vmware-engine/docs/service-announcements, retrieved 2026-12-24).',
      '- `gsutil` is a CLI, not a product with an IAM service id, so it has no row: after March 2027 it is no longer part of the Google Cloud CLI installation package and is distributed only through PyPI (https://docs.cloud.google.com/storage/docs/gsutil, retrieved 2026-12-24).',
      '- gcloud commands of the shut-down features were also removed: see the Notes of `../gcloud-groups/assignment.md` for `notebooks` (595.0.0) and `data-catalog` (596.0.0).',
      '- Not exhaustive: products whose lifecycle could not be confirmed are not listed here and are not claimed to be available.',
      '- Source: https://docs.cloud.google.com/terms/deprecation', '', '## Related', '', '- [products/README.md](../products/README.md)', '']
w('references/lifecycle/shutdown-and-deprecated.md', '\n'.join(L))
w('references/lifecycle/README.md', '# Lifecycle\n\n| Name | Description | Path |\n|---|---|---|\n| shutdown-and-deprecated | Shut-down and deprecated products | [shutdown-and-deprecated.md](./shutdown-and-deprecated.md) |\n')
# renames
R = [('Cloud Run functions','Cloud Functions','2024-08-21','https://docs.cloud.google.com/functions/docs/release-notes'),
 ('Knowledge Catalog','Dataplex Universal Catalog','2026-04-10','https://docs.cloud.google.com/dataplex/docs/release-notes'),
 ('Managed Service for Apache Spark','Dataproc','2026-04-22','https://docs.cloud.google.com/dataproc/docs/release-notes'),
 ('Managed Service for Apache Airflow','Cloud Composer','2026-04-15','https://docs.cloud.google.com/composer/docs/release-notes'),
 ('Fraud Defense (reCAPTCHA remains a part)','reCAPTCHA Enterprise','2026-04-22','https://docs.cloud.google.com/recaptcha/docs/release-notes'),
 ('Agent Search','Vertex AI Search','2026-04-22','https://docs.cloud.google.com/generative-ai-app-builder/docs/release-notes'),
 ('Google Cloud Lakehouse','BigLake','2026-04-22','https://docs.cloud.google.com/bigquery/docs/release-notes'),
 ('Data Studio','Looker Studio','2026-04-22','https://docs.cloud.google.com/bigquery/docs/release-notes'),
 ('Gemini for Google Cloud','Duet AI in Google Cloud','2024-03-26','https://docs.cloud.google.com/gemini/docs/release-notes')]
OWN = {'Cloud Functions':'cloudfunctions','Dataplex Universal Catalog':'dataplex','Dataproc':'dataproc','Cloud Composer':'composer','reCAPTCHA Enterprise':'recaptchaenterprise','Vertex AI Search':'discoveryengine','BigLake':'biglake','Looker Studio':'datastudio','Duet AI in Google Cloud':'cloudaicompanion'}
L = ['---\nsource: https://docs.cloud.google.com/functions/docs/release-notes\n---\n', '# Renamed products', '', '## Signature / Usage', '',
     '| Current name | Former name | Owner skill | Date | Evidence |', '|---|---|---|---|---|'] + [f'| {a} | {b} | {("対象外" if prod[OWN[b]]["skill"]=="OUT" else "`"+prod[OWN[b]]["skill"]+"`")} | {c} | {d} |' for a, b, c, d in R]
L += ['', '```bash', 'gcloud functions --help', '```', '', '## Notes', '', '- Cloud Run functions is still managed through the `gcloud functions` group.',
      '- Product name lookups for the current names are in `../lookup/product-to-skill.md`.', '- Dates are from each product\'s official release notes retrieved 2026-11-14; the BigQuery release notes were checked only up to their first 100k characters.',
      '- Not confirmed in the official release notes: the former name of Customer Experience Insights. The release notes entry of January 12, 2026 says "This product has a new name. The same product with the same features is now called Customer Experience Insights, or CX Insights for short." without naming the former name; the entries before it call the product Conversational Insights (2025) and CCAI Insights (2022), and the API keeps the name Contact Center AI Insights API (`contactcenterinsights`) (https://docs.cloud.google.com/gemini-enterprise-cx/insights/release-notes, retrieved 2026-11-27).',
      '- Not confirmed in the official release notes: the rename of Vertex AI to Gemini Enterprise Agent Platform (the docs body already uses the new name; gcloud keeps the `ai` and `ai-platform` groups).',
      '- Deployment Manager: support ended 2026-04-01, new users blocked from 2026-06-30, service shutdown on or after 2027-06-30, successor Infrastructure Manager (https://docs.cloud.google.com/deployment-manager/docs/deprecations).',
      f'- Source: https://docs.cloud.google.com/functions/docs/release-notes (retrieved {DATE})', '', '## Related', '', '- [products/README.md](../products/README.md)', '']
w('references/renames/renamed-products.md', '\n'.join(L))
w('references/renames/README.md', '# Renames\n\n| Name | Description | Path |\n|---|---|---|\n| renamed-products | Current and former product names | [renamed-products.md](./renamed-products.md) |\n')
print('products', len(prod), 'categories', len(cats))
