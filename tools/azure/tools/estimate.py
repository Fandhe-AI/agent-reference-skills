"""azure-* スキルの規模・PR 数・期間の見積もり（Azure Phase 0-5 / brief B の 6）。

Usage:
  python3 -I estimate.py DATA_DIR [ASSIGN_TSV]
  （ASSIGN_TSV は make_assign_b.py の出力: kind, id, skill。rest の id は spec_path、rbac は provider、az はグループ）

DATA_DIR: $Z/data（rest_providers.tsv / rest_measure.tsv / az_commands.tsv / rbac_roles.tsv / rbac_ops_by_provider.tsv）
ASSIGN_TSV: part A の assign.tsv（列 kind, id, skill を想定）。無ければ本ファイルの PROVISIONAL 規則（名前の正規表現）で
            仮に割り当て、出力に「provisional」と明記する。

行数の式（GCP の機械生成ページの実測で校正。phase0-B.md の 6 章に根拠のコマンド出力）:
  REST operation  = 9 + パラメーター数        （GCP rest: 179,542 行 / 17,134 method = 10.5 行/method）
  REST 定義（型） = 6 + プロパティ数          （GCP rest-schemas: 349,360 行 / 40,256 型 = 8.7 行/型）
  REST 例         = 先頭 x-ms-examples の JSON 行数（indent=2）+ 3（フェンスと説明行）
  az コマンド     = 12 + 2 × パラメーター数 + 5 × 例の数（構文行 + フラグ表 + 例）
  RBAC ロール     = 10 + 権限数（Actions / NotActions / DataActions / NotDataActions の表）
  RBAC operation  = 1 行 / operation + 6 行 / provider 節
  手書きガイド    = GCP gcp-* の手書き行数のスキル中央値 15,012 行 / スキル（AWS 見積もりと同じ値）
PR: 1 PR の上限を brief の 1,500 行 / 340KB（バイトは GCP 実測 60.2 B/行）と、GCP 実績の平均 PR（手書き 3,192 行 / 機械生成 3,002 行）の
    2 通りで割る。ラウンド: GCP 抽出 30 件の中央値（手書き 4 / 機械生成 2）と brief の 2〜5。期間は GCP 実績の 119.6 rounds/day。
"""
import collections
import csv
import os
import re
import sys

D = sys.argv[1]
ASSIGN = sys.argv[2] if len(sys.argv) > 2 and os.path.isfile(sys.argv[2]) else None

SKILLS = ["azure-services-index", "azure-cli-azd", "azure-bicep-arm", "azure-rbac-identity", "azure-functions-host",
          "azure-app-service-swa", "azure-container-apps-acr", "azure-storage-account", "azure-sdk-js",
          "azure-sdk-python", "azure-sdk-rust", "azure-cosmos-db-nosql", "azure-sql-relational",
          "azure-service-bus-events", "azure-monitor-insights", "azure-foundry-models", "azure-foundry-agents",
          "azure-networking", "azure-aks", "azure-governance-cost", "azure-key-vault-security",
          "azure-ai-search-services", "azure-virtual-machines", "azure-apim-integration", "azure-terraform",
          "azure-architecture", "azure-analytics"]
# 公開ミラーの無い原本（tier 2）が主のスキル（phase0-B.md 1 章の標本から）
TIER2 = {"azure-aks", "azure-foundry-models", "azure-foundry-agents", "azure-ai-search-services",
         "azure-cosmos-db-nosql", "azure-key-vault-security", "azure-architecture"}

# 仮割り当て（PROVISIONAL）: 小文字化・`microsoft.` 除去した識別子に順に当てる。最初に当たった規則が勝つ。
AZ_RULES = [
    (r"^(config|login|logout|extension|cloud|find|interactive|upgrade|version|init|rest|survey|feedback|self-test|"
     r"next|cache|account)$", "azure-cli-azd"),
    (r"^(functionapp|durabletask)$", "azure-functions-host"),
    (r"^(webapp|appservice|staticwebapp|spring|spring-cloud)$", "azure-app-service-swa"),
    (r"^(containerapp|acr|container|connection|devcenter)$", "azure-container-apps-acr"),
    (r"^(aks|k8s-|aro|fleet|k8s)", "azure-aks"),
    (r"^(deployment|group|resource|bicep|ts|stack|feature|provider|managedapp|tag|lock|deployment-scripts)$",
     "azure-bicep-arm"),
    (r"^(role|identity|ad)$", "azure-rbac-identity"),
    (r"^(vm|vmss|disk|image|sig|snapshot|batch|sf|ppg|capacity|restore-point|disk-access|disk-encryption-set|"
     r"sshkey|backup|dataprotection|site-recovery)$", "azure-virtual-machines"),
    (r"^(storage|netappfiles|hpc-cache|storagesync|storage-mover|elastic-san|databox|import-export|dls)$",
     "azure-storage-account"),
    (r"^(cosmosdb|managed-cassandra|redis|redisenterprise)$", "azure-cosmos-db-nosql"),
    (r"^(sql|mysql|postgres|mariadb)$", "azure-sql-relational"),
    (r"^(servicebus|eventhubs|eventgrid|relay|signalr|webpubsub|notification-hub)$", "azure-service-bus-events"),
    (r"^(monitor|log-analytics|grafana|load|application-insights|amg)$", "azure-monitor-insights"),
    (r"^(cognitiveservices|ml)$", "azure-foundry-models"),
    (r"^(keyvault|security|attestation|confidentialledger|dedicated-hsm|trustedsigning)$", "azure-key-vault-security"),
    (r"^(network|afd|cdn|private-link)$", "azure-networking"),
    (r"^(policy|costmanagement|consumption|billing|advisor|graph|quota|support|automation|blueprint|account|"
     r"managementgroups|maintenance|reservations|resourcemanagement|managedservices|chaos)$", "azure-governance-cost"),
    (r"^(apim|logic|appconfig|apic)$", "azure-apim-integration"),
    (r"^(synapse|datafactory|databricks|hdinsight|kusto|stream-analytics|datashare|dla|dls)$", "azure-analytics"),
    (r"^(search|communication|maps|bot)$", "azure-ai-search-services"),
]
NS_RULES = [
    (r"^(azsadmin|azurestack|hybrid|connectedvmware|scvmm|edge|iot|devices|deviceupdate|deviceprovisioning|"
     r"deviceregistry|digitaltwins|desktopvirtualization|avs|vmwarecloudsimple|networkcloud|managednetworkfabric|"
     r"powerbi|powerplatform|dynamics|customerinsights|m365|securityandcompliance|purview|securityinsights|intune|"
     r"aad|azureactivedirectory|adhybridhealth|devops|education|extendedlocation|resourceconnector|azurearcdata|"
     r"kubernetesruntime|azuresphere|windowsiot|windowsesu|agfood|agrifood|agriculture|manufacturing|orbital|mission|"
     r"liftr|awsconnector|gcpconnector|dell|purestorage|nginx|datadog|dynatrace|newrelic|elastic$|confluent|"
     r"informatica|anyscale|paloalto|splitio|weightsandbiases|oracle|azure-native|github-network|napster|"
     r"contoso|widget|kubernetes$|healthcareapis|healthbot|healthdata|openenergy|syntex|graphservices|"
     r"fabric$|sovereign|verifiedid|engagementfabric|digitalassets|testbase|platformvalidation|providerhub|"
     r"marketplace|saas|programenrollment|professionalservice|community|aiinfra|quantum|"
     r"offazurespringboot|timeseriesinsights|datalake-analytics|mariadb|blueprint|scheduler)", "OUT"),
    (r"^(authorization|managedidentity)$", "azure-rbac-identity"),
    (r"^(resources|features|solutions|customproviders|management$)", "azure-bicep-arm"),
    (r"^(durabletask)$", "azure-functions-host"),
    (r"^(web|certificateregistration|domainregistration|appplatform)$", "azure-app-service-swa"),
    (r"^(app|containerregistry|containerinstance|servicelinker|devhub|devcenter|devopsinfrastructure|app/)",
     "azure-container-apps-acr"),
    (r"^(storage|storagesync|storagecache|storagemover|storageactions|storagediscovery|storagepool|elasticsan|netapp|"
     r"datalakestore|datalake-store|databox|importexport|fileshares|azuredatatransfer|containerstorage|"
     r"storage/)", "azure-storage-account"),
    (r"^(documentdb|cosmos-db|cache)", "azure-cosmos-db-nosql"),
    (r"^(sql|dbfor|databasewatcher|databasefleetmanager|horizondb|mysqldiscovery|datamigration)",
     "azure-sql-relational"),
    (r"^(servicebus|eventhub|eventgrid|relay|signalrservice|webpubsub|notificationhubs|schemaregistry)",
     "azure-service-bus-events"),
    (r"^(insights|operationalinsights|operationsmanagement|alertsmanagement|monitor|applicationinsights|"
     r"workloadmonitor|dashboard|cloudhealth|loadtest|scom|onlineexperimentation|changeanalysis)", "azure-monitor-insights"),
    (r"^(ai/aiagents|ai/aiprojects|ai/openaiassistants)", "azure-foundry-agents"),
    (r"^(cognitiveservices|ai/|translation|machinelearning|inferenceservice)", "azure-foundry-models"),
    (r"^(keyvault|security$|attestation|confidentialledger|hardwaresecuritymodules|codesigning|artifactsigning|"
     r"secretsynccontroller|customerlockbox|easm|riskiq|security/)", "azure-key-vault-security"),
    (r"^(network|cdn|networksecurity|servicenetworking|peering|delegatednetwork|managednetwork|networkfunction|"
     r"edgezones|imds)", "azure-networking"),
    (r"^(containerservice|kubernetesconfiguration|redhatopenshift)", "azure-aks"),
    (r"^(compute|azurefleet|batch|virtualmachineimages|standbypool|serialconsole|baremetal|azurelargeinstance|"
     r"hanaonazure|workloads|recoveryservices|dataprotection|datareplication|servicefabric|guestconfiguration|"
     r"automanage|maintenance)", "azure-virtual-machines"),
    (r"^(apimanagement|apicenter|logic|integrationspaces|appconfiguration)", "azure-apim-integration"),
    (r"^(policyinsights|costmanagement|consumption|billing|capacity|quota|advisor|resourcegraph|subscription|"
     r"managedservices|managementpartner|commerce|carbon|support|resourcehealth|impact|chaos|automation|portal|"
     r"relationships|appcomplianceautomation|help|azureresiliencemanagement|dependencymap|migrate|offazure)",
     "azure-governance-cost"),
    (r"^(datafactory|synapse|databricks|hdinsight|kusto|streamanalytics|datashare|analysisservices|datacatalog)",
     "azure-analytics"),
    (r"^(search|communication|maps|botservice|videoindexer|enterpriseknowledgegraph|fluidrelay|recommendationsservice|"
     r"discovery|apicenter)", "azure-ai-search-services"),
    (r"^(azureterraform)", "azure-terraform"),
]


def norm(x):
    x = x.lower()
    return re.sub(r"^microsoft\.", "", x)


def assign(kind, ident, table):
    if table is not None:
        return table.get((kind, ident.lower() if kind == "rbac" else ident), "UNASSIGNED")
    rules = AZ_RULES + NS_RULES if kind == "az" else NS_RULES
    for pat, sk in rules:
        if re.search(pat, norm(ident)):
            return sk
    return "UNASSIGNED"


def rows(fn):
    return list(csv.DictReader(open(os.path.join(D, fn), encoding="utf-8"), delimiter="\t"))


def main():
    table = None
    if ASSIGN:
        table = {}
        for r in csv.DictReader(open(ASSIGN, encoding="utf-8"), delimiter="\t"):
            k = r.get("kind", "")
            table[(k, r["id"].lower() if k == "rbac" else r["id"])] = r.get("skill", "UNASSIGNED")
    mode = f"assign.tsv ({ASSIGN})" if ASSIGN else "PROVISIONAL regex mapping (part A assign.tsv not present)"
    L = collections.defaultdict(collections.Counter)
    prov = {r["spec_path"]: r for r in rows("rest_providers.tsv")}
    for r in rows("rest_measure.tsv"):
        p = prov[r["spec_path"]]
        ident = p["provider"] if p["plane"] == "resource-manager" else p["spec_path"].split("/")[0] + "/" + \
            (p["spec_path"].split("/")[2] if len(p["spec_path"].split("/")) > 2 else "")
        sk = assign("rest", p["spec_path"] if table is not None else ident, table)
        ops, params, defs, props = int(r["ops"]), int(r["params"]), int(r["defs"]), int(r["props"])
        L[sk]["rest_ops"] += ops
        L[sk]["rest_op_lines"] += 9 * ops + params
        L[sk]["rest_def_lines"] += 6 * defs + props
        L[sk]["rest_ex_lines"] += int(r["example_lines"]) + 3 * int(r["ops_with_example"])
    for r in rows("az_commands.tsv"):
        sk = assign("az", r["group"], table)
        n = 12 + 2 * int(r["n_params"]) + 5 * int(r["n_examples"])
        key = "az_core" if r["source"] == "Core" else "az_ext"
        L[sk][key + "_cmds"] += 1
        L[sk][key + "_lines"] += n
        L[sk][key + "_sig_lines"] += 6 + 2 * int(r["n_params"])  # 縮退: 構文 + フラグ表のみ（例なし）
    for r in rows("rbac_roles.tsv"):
        ps = [p for p in r["providers"].split(",") if p and norm(p) not in
              ("authorization", "resources", "insights", "support", "resourcehealth", "features")]
        sk = assign("rbac", ps[0] if ps else "Microsoft.Authorization", table)
        n = sum(int(r[k]) for k in ("n_actions", "n_not_actions", "n_data_actions", "n_not_data_actions"))
        L[sk]["rbac_roles"] += 1
        L[sk]["rbac_role_lines"] += 10 + n
        L[sk]["rbac_role_list_lines"] += 1
    for r in rows("rbac_ops_by_provider.tsv"):
        sk = assign("rbac", r["provider"], table)
        L[sk]["rbac_op_lines"] += 6 + int(r["n_actions"]) + int(r["n_data_actions"])
    global SKILLS
    if table is not None:
        # part A が計画外のスキル（azure-machine-learning 等）を提案しているため、表に出るスキルを全て数える
        SKILLS = SKILLS + sorted({v for v in table.values() if v not in SKILLS and v not in ("OUT", "UNASSIGNED")})
    GUIDE = 15012
    BPL = 60.2
    for sk in SKILLS:
        L[sk]["guide_lines"] = GUIDE

    def prs(lines, per):
        return max(lines / per, lines * BPL / 340_000) if lines else 0.0

    def scen(name, fn, per_hand, per_mach, rh=4, rm=2):
        th = tm = 0.0
        out = []
        for sk in SKILLS:
            h, m = fn(sk)
            th += h
            tm += m
            out.append((sk, h, m, prs(h, per_hand) + prs(m, per_mach)))
        p = prs(th, per_hand) + prs(tm, per_mach)
        p_sum = sum(x[3] for x in out)
        rounds = prs(th, per_hand) * rh + prs(tm, per_mach) * rm
        return th, tm, p, p_sum, rounds, out

    full = lambda sk: (L[sk]["guide_lines"], L[sk]["rest_op_lines"] + L[sk]["rest_def_lines"] + L[sk]["rest_ex_lines"]
                       + L[sk]["az_core_lines"] + L[sk]["az_ext_lines"] + L[sk]["rbac_role_lines"] + L[sk]["rbac_op_lines"])
    noex = lambda sk: (full(sk)[0], full(sk)[1] - L[sk]["rest_ex_lines"])
    coreonly = lambda sk: (noex(sk)[0], noex(sk)[1] - L[sk]["az_ext_lines"])
    degr = lambda sk: (L[sk]["guide_lines"], L[sk]["rest_op_lines"] + L[sk]["az_core_sig_lines"] + L[sk]["az_ext_sig_lines"]
                       + L[sk]["rbac_role_list_lines"] + L[sk]["rbac_op_lines"])
    # tier 2 の割合: part A の services.tsv（license_tier）と assign.tsv（service → skill）があれば、スキルごとの
    # 「tier 1 のサービス数 / 対象内サービス数」を手書きガイドに掛ける。無ければ TIER2（標本 36 ページ由来の固定集合）を 0 にする
    frac = {}
    sp, ap = os.path.join(D, "services.tsv"), os.path.join(D, "assign.tsv")
    if os.path.isfile(sp) and os.path.isfile(ap):
        tier = {r["service"]: r.get("license_tier", "") for r in rows("services.tsv")}
        cnt = collections.defaultdict(collections.Counter)
        for r in rows("assign.tsv"):
            if r.get("skill") and r["skill"] != "OUT" and r["service"] in tier:
                cnt[r["skill"]]["all"] += 1
                cnt[r["skill"]]["t1"] += tier[r["service"]].startswith("1")
        frac = {k: v["t1"] / v["all"] for k, v in cnt.items() if v["all"]}
        print("tier-1 service share per skill (part A services.tsv):",
              ", ".join(f"{k} {v['t1']}/{v['all']}" for k, v in sorted(cnt.items())))
    tier2 = (lambda sk: (noex(sk)[0] * frac.get(sk, 1.0), noex(sk)[1])) if frac else \
        (lambda sk: (0 if sk in TIER2 else noex(sk)[0], noex(sk)[1]))
    print(f"mapping: {mode}")
    un = L["UNASSIGNED"]
    out_ = L["OUT"]
    print(f"UNASSIGNED: rest_ops {un['rest_ops']} az cmds {un['az_core_cmds']}+{un['az_ext_cmds']} rbac roles {un['rbac_roles']}"
          f" | OUT: rest_ops {out_['rest_ops']} az cmds {out_['az_core_cmds']}+{out_['az_ext_cmds']} rbac roles {out_['rbac_roles']}")
    hdr = f"{'skill':28s} {'guides':>7s} {'rest_ops':>8s} {'rest_op':>8s} {'rest_def':>8s} {'rest_ex':>8s} {'az_core':>8s} " \
          f"{'az_ext':>8s} {'rbac':>7s} {'total':>9s} {'PR@1.5k':>7s} {'PR@3k':>6s}"
    print(hdr)
    tot = collections.Counter()
    for sk in SKILLS:
        c = L[sk]
        rb = c["rbac_role_lines"] + c["rbac_op_lines"]
        t = c["guide_lines"] + c["rest_op_lines"] + c["rest_def_lines"] + c["rest_ex_lines"] + c["az_core_lines"] + \
            c["az_ext_lines"] + rb
        p15 = prs(c["guide_lines"], 1500) + prs(t - c["guide_lines"], 1500)
        p3 = prs(c["guide_lines"], 3192) + prs(t - c["guide_lines"], 3002)
        print(f"{sk:28s} {c['guide_lines']:7d} {c['rest_ops']:8d} {c['rest_op_lines']:8d} {c['rest_def_lines']:8d} "
              f"{c['rest_ex_lines']:8d} {c['az_core_lines']:8d} {c['az_ext_lines']:8d} {rb:7d} {t:9d} {p15:7.0f} {p3:6.0f}")
        for k in ("guide_lines", "rest_op_lines", "rest_def_lines", "rest_ex_lines", "az_core_lines", "az_ext_lines"):
            tot[k] += c[k]
        tot["rbac"] += rb
        tot["total"] += t
    print(f"{'TOTAL (' + str(len(SKILLS)) + ' skills)':28s} {tot['guide_lines']:7d} {'':8s} {tot['rest_op_lines']:8d} {tot['rest_def_lines']:8d} "
          f"{tot['rest_ex_lines']:8d} {tot['az_core_lines']:8d} {tot['az_ext_lines']:8d} {tot['rbac']:7d} {tot['total']:9d}")
    print()
    for name, fn in (("a: full (guides + REST ops/defs/1 example per op + az core+ext + RBAC roles/ops)", full),
                     ("b: a without REST examples", noex),
                     ("c: b with az core only (extensions out)", coreonly),
                     ("d: degraded (REST op tables only, az signature+flags only, RBAC role list + ops)", degr),
                     ("e: b with hand-written guides scaled by the tier-1 service share (tier-2 docs not transcribed)", tier2)):
        for lim, ph, pm in (("1.5k/PR", 1500, 1500), ("GCP-mean (3,192 hand / 3,002 machine)", 3192, 3002)):
            th, tm, p, p_sum, rounds, _ = scen(name, fn, ph, pm)
            r2 = (prs(th, ph) + prs(tm, pm)) * 2
            r5 = (prs(th, ph) + prs(tm, pm)) * 5
            print(f"({name}) [{lim}] lines hand {th:.0f} + machine {tm:.0f} = {th + tm:.0f}; PRs {p:.0f} "
                  f"(per-skill ceil sum {sum(int(-(-x[3] // 1)) for x in scen(name, fn, ph, pm)[5])}); rounds "
                  f"median-based {rounds:.0f} (2/PR {r2:.0f}, 5/PR {r5:.0f}); days at 119.6 rounds/day "
                  f"{rounds / 119.6:.1f} (2/PR {r2 / 119.6:.1f}, 5/PR {r5 / 119.6:.1f})")


if __name__ == "__main__":
    main()
