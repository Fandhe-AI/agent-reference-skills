"""usage: python3 -I prod.py <all.tsv> <out.tsv>  core の各パスに製品軸（path / slug 規則）と slug タグを付け、製品別・タグ別に集計する。"""
import sys,csv,re,collections
rows=[r for r in csv.DictReader(open(sys.argv[1]),delimiter='\t') if r['class']=='core']
def prod(p):
    s=p[len('sap/docs/'):] if p.startswith('sap/docs/') else ''
    if p=='sap/docs': return 'index'
    if s.startswith('abap-sdk/'): 
        if '/vertex-ai-sdk/' in s or 'vertex-ai' in s: return 'ABAP SDK: Agent Platform (Vertex AI) SDK for ABAP'
        if 'bq-toolkit' in s or 'bq-ai-ml' in s or 'bigquery-ai' in s or 'bqml' in s: return 'ABAP SDK: BigQuery toolkit / AI・ML SDK'
        return 'ABAP SDK: core (install / auth / client / toolkits)'
    if s.startswith('architectures/abap-sdk'): return 'ABAP SDK: reference architectures'
    if s.startswith('agent-for-sap'): return "Agent for SAP"
    if s.startswith('bq-connector'): return 'BigQuery Connector for SAP'
    if s.startswith('secops/'): return 'Google SecOps for SAP'
    if s.startswith('architectures/'): return 'Reference architectures (SAP 本体)'
    if re.search(r'datasphere|sds|cdf-plugin|bigquery-replication|data-integration|ai-data-integrations',s): return 'Data integration (Datasphere / SDS / CDF / SLT)'
    if re.search(r'hana|angi|bare-metal|backup-recovery-for-hana',s): return 'SAP HANA'
    if s.startswith('netweaver') or 'netweaver' in s or 'web-dispatcher' in s or 'lama' in s: return 'SAP NetWeaver (+ Web Dispatcher / LaMa)'
    if re.search(r'ase|ibm-db2|maxdb|oracle',s): return 'Other DBs (ASE / Db2 / MaxDB / Oracle)'
    if 'business-one' in s: return 'SAP Business One'
    if re.search(r'getting-support|troubleshooting|known-issues',s): return 'Support / troubleshooting'
    if re.search(r'checklist|rise|overview|resilience|compliance|certifications|sap-on-gc-versions|security-for-sap|filers|scp/',s): return 'Overview / planning / RISE / security / certifications'
    if re.search(r'dm-templates|tf-for-sap|automation',s): return 'Automation (Terraform / DM / WLM)'
    return 'Operations (common tasks)'
def tags(p):
    s=p.split('/')[-1]; t=[]
    for k,pat in (('ha',r'(^|-)ha(-|$)|high-availability|vip'),('tf',r'(^|-)tf(-|$)|terraform'),('dm',r'(^|-)dm(-|$)|dm-templates|dmt'),('manual',r'manual'),('planning',r'planning'),('deployment',r'deploy'),('operations',r'operations'),('dr/backup',r'(^|-)dr(-|$)|backup|backint|snapshot'),('rhel',r'rhel'),('sles',r'sles|suse')):
        if re.search(pat,s): t.append(k)
    return ','.join(t)
out=open(sys.argv[2],'w'); out.write('path\tproduct\ttags\tnav1\tnav2\tlines\tchars\n')
agg=collections.defaultdict(lambda:[0,0,0]); tg=collections.defaultdict(lambda:[0,0])
for r in rows:
    pr=prod(r['path']); tt=tags(r['path'])
    out.write('\t'.join([r['path'],pr,tt,r['nav1'],r['nav2'],r['lines'],r['chars']])+'\n')
    a=agg[pr]; a[0]+=1; a[1]+=int(r['lines']); a[2]+=int(r['chars'])
    for x in tt.split(','):
        if x: tg[x][0]+=1; tg[x][1]+=int(r['lines'])
for k,a in sorted(agg.items(),key=lambda x:-x[1][1]): print(f'{a[0]}\t{a[1]}\t{a[2]}\t{k}')
print('total',sum(a[0] for a in agg.values()),sum(a[1] for a in agg.values()),sum(a[2] for a in agg.values()))
print('tags', {k:tuple(v) for k,v in sorted(tg.items())})
