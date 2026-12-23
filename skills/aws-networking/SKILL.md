---
name: aws-networking
description: >
  AWS (Amazon Web Services) の Route 53 Domains RegisterDomain・TransferDomain、route-53 (DNS) HostedZone 型、CloudFront CreateDistribution・CreateInvalidation、Direct Connect CreateConnection・DirectConnectGateway、global-accelerator・vpc-lattice・network-firewall・servicediscovery (Cloud Map)・route53resolver・cloudfront-keyvaluestore、arc-region-switch CreatePlan、arc-zonal-shift autoshift StartZonalShift API・型。
user-invocable: false
---

# aws-networking

AWS (Amazon Web Services) のネットワーク系スキル。収録は下記ディレクトリ構成の 22 モデル。

- 収録済み: 各モデルの全 API operation（`operations-N.md`）とデータ型・エラー型（`shapes-N.md`、Smithy モデル由来）。各 operation に HTTP の要求行・CLI 名・boto3 メソッド名・IAM アクションの行がある
- 収録済み: IAM アクション・リソース型・condition key（`references/iam-actions/README.md` の表の全 27 プレフィックス。`arc-region-switch.md`〜`vpce.md`）
- 未収録: 手書きガイド（範囲は未定）

参照本文は英語（Smithy モデルからの生成物）。

## ディレクトリ構成

```text
skills/aws-networking/
  SKILL.md
  LICENSE.md                      # ライセンス・帰属表示（CC BY-SA 4.0 / MIT-0 / Apache-2.0）
  references/
    api/                          # 機械生成: api-models-aws の Smithy モデル
      README.md
      arc-region-switch/          # README.md / operations-1.md / shapes-1.md
      arc-zonal-shift/            # README.md / operations-1.md / shapes-1.md
      cloudfront-keyvaluestore/   # README.md / operations-1.md / shapes-1.md
      cloudfront/                 # README.md / operations-1.md〜operations-4.md / shapes-1.md〜shapes-4.md
      direct-connect/             # README.md / operations-1.md〜operations-2.md / shapes-1.md
      global-accelerator/         # README.md / operations-1.md / shapes-1.md
      interconnect/               # README.md / operations-1.md / shapes-1.md
      internetmonitor/            # README.md / operations-1.md / shapes-1.md
      network-firewall/           # README.md / operations-1.md〜operations-2.md / shapes-1.md〜shapes-2.md
      networkflowmonitor/         # README.md / operations-1.md / shapes-1.md
      networkmanager/             # README.md / operations-1.md〜operations-3.md / shapes-1.md〜shapes-2.md
      networkmonitor/             # README.md / operations-1.md / shapes-1.md
      route-53-domains/           # README.md / operations-1.md / shapes-1.md
      route-53/                   # README.md / operations-1.md〜operations-2.md / shapes-1.md〜shapes-2.md
      route53-recovery-cluster/ # README.md / operations-1.md / shapes-1.md
      route53-recovery-control-config/ # README.md / operations-1.md / shapes-1.md
      route53-recovery-readiness/ # README.md / operations-1.md / shapes-1.md
      route53globalresolver/      # README.md / operations-1.md〜operations-2.md / shapes-1.md
      route53profiles/            # README.md / operations-1.md / shapes-1.md
      route53resolver/            # README.md / operations-1.md〜operations-2.md / shapes-1.md
      servicediscovery/           # README.md / operations-1.md〜operations-2.md / shapes-1.md
      vpc-lattice/                # README.md / operations-1.md〜operations-2.md / shapes-1.md
    iam-actions/                  # 機械生成: Service Authorization Reference
      README.md
      arc-region-switch.md
      arc-zonal-shift.md
      cloudfront.md
      cloudfront-keyvaluestore.md
      directconnect.md
      globalaccelerator.md
      interconnect.md
      internetmonitor.md
      network-firewall.md
      network-security-director.md
      networkflowmonitor.md
      networkmanager.md
      networkmanager-chat.md
      networkmonitor.md
      route53.md
      route53-recovery-cluster.md
      route53-recovery-control-config.md
      route53-recovery-readiness.md
      route53domains.md
      route53globalresolver.md
      route53profiles.md
      route53resolver.md
      servicediscovery.md
      verified-access.md
      vpc-lattice.md
      vpc-lattice-svcs.md
      vpce.md
```

`samples/` と `scripts/` は本スキルに無い。

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する。

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの README.md を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

補足:

- IAM アクション・リソース型・condition key → `references/iam-actions/README.md` からプレフィックスごとのページへ
- operation → 各モデルの `README.md` の表から `operations-N.md#<operation 名の小文字>` へ。データ型・エラー型は `shapes-N.md` の `### <型名>` 見出しで引ける（N は各モデルの README の Path 列のとおり）

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| 収録済みのモデルから目的のものを探したい | api | [references/api/README.md](references/api/README.md) |
| リージョン切り替えの plan・plan execution・承認ステップ・Route 53 ヘルスチェックの API を知りたい | api (arc-region-switch) | [references/api/arc-region-switch/README.md](references/api/arc-region-switch/README.md) |
| zonal shift・zonal autoshift・practice run・managed resource の API を知りたい | api (arc-zonal-shift) | [references/api/arc-zonal-shift/README.md](references/api/arc-zonal-shift/README.md) |
| CloudFront KeyValueStore のキー取得・登録・一括更新の API を知りたい | api (cloudfront-keyvaluestore) | [references/api/cloudfront-keyvaluestore/README.md](references/api/cloudfront-keyvaluestore/README.md) |
| CloudFront の distribution・invalidation・cache policy・function・origin access control などの operation（CreateDistribution・CreateInvalidation・DescribeFunction・ListDistributionsByOwnedResource 等）とデータ型（構造体・enum・エラー型）を知りたい | api (cloudfront) | [references/api/cloudfront/README.md](references/api/cloudfront/README.md) |
| Direct Connect の connection・LAG・virtual interface・Direct Connect gateway・interconnect などの operation（CreateConnection・CreateLag・CreatePrivateVirtualInterface・CreateDirectConnectGateway 等）とデータ型（構造体・enum・エラー型）を知りたい | api (direct-connect) | [references/api/direct-connect/README.md](references/api/direct-connect/README.md) |
| Global Accelerator の accelerator・listener・endpoint group・custom routing・BYOIP・cross-account attachment の operation（CreateAccelerator・CreateListener・CreateEndpointGroup 等）とデータ型を知りたい | api (global-accelerator) | [references/api/global-accelerator/README.md](references/api/global-accelerator/README.md) |
| パートナーネットワークとの managed connection・connection proposal・environment・attach point の operation（AcceptConnectionProposal 等）とデータ型を知りたい（Direct Connect の interconnect とは別のモデル `interconnect`） | api (interconnect) | [references/api/interconnect/README.md](references/api/interconnect/README.md) |
| CloudWatch Internet Monitor の monitor・health event・internet event・query の operation（CreateMonitor・GetHealthEvent・StartQuery 等）とデータ型を知りたい | api (internetmonitor) | [references/api/internetmonitor/README.md](references/api/internetmonitor/README.md) |
| AWS Network Firewall の firewall・firewall policy・rule group・TLS inspection configuration・analysis report・flow capture の operation（CreateFirewall・CreateFirewallPolicy・CreateRuleGroup・CreateTLSInspectionConfiguration・StartAnalysisReport 等）とデータ型（構造体・enum・エラー型）を知りたい | api (network-firewall) | [references/api/network-firewall/README.md](references/api/network-firewall/README.md) |
| Network Flow Monitor の monitor・scope・performance monitor・top contributors / workload insights の query の operation（CreateMonitor・CreateScope・CreatePerformanceMonitor・StartQueryMonitorTopContributors 等）とデータ型を知りたい | api (networkflowmonitor) | [references/api/networkflowmonitor/README.md](references/api/networkflowmonitor/README.md) |
| AWS Network Manager の Cloud WAN core network・Transit Gateway ネットワークの operation（CreateGlobalNetwork・CreateCoreNetwork・CreateVpcAttachment・StartRouteAnalysis 等）とデータ型を知りたい | api (networkmanager) | [references/api/networkmanager/README.md](references/api/networkmanager/README.md) |
| CloudWatch Network Monitor の monitor・probe の operation（CreateMonitor・CreateProbe・UpdateProbe 等）とデータ型を知りたい | api (networkmonitor) | [references/api/networkmonitor/README.md](references/api/networkmonitor/README.md) |
| Route 53 のドメイン登録・移管・更新・ネームサーバー・DS (delegation signer) レコードの operation（RegisterDomain・TransferDomain・CheckDomainAvailability・UpdateDomainNameservers 等）とデータ型を知りたい（`route-53` とは別のモデル） | api (route-53-domains) | [references/api/route-53-domains/README.md](references/api/route-53-domains/README.md) |
| Route 53（DNS）の hosted zone・resource record set・health check・DNSSEC key-signing key・traffic policy の operation（CreateHostedZone・ChangeResourceRecordSets・CreateHealthCheck 等）とデータ型を知りたい | api (route-53) | [references/api/route-53/README.md](references/api/route-53/README.md) |
| Route 53 Application Recovery Controller のデータプレーン（routing control の状態取得・更新、GetRoutingControlState・UpdateRoutingControlState 等）の operation とデータ型を知りたい | api (route53-recovery-cluster) | [references/api/route53-recovery-cluster/README.md](references/api/route53-recovery-cluster/README.md) |
| Route 53 ARC のコントロールプレーン（cluster・control panel・routing control・safety rule、CreateCluster・CreateControlPanel・CreateSafetyRule 等）の operation とデータ型を知りたい | api (route53-recovery-control-config) | [references/api/route53-recovery-control-config/README.md](references/api/route53-recovery-control-config/README.md) |
| Route 53 ARC readiness check の recovery group・cell・resource set・readiness check の operation（CreateRecoveryGroup・CreateReadinessCheck・GetReadinessCheckStatus 等）とデータ型を知りたい | api (route53-recovery-readiness) | [references/api/route53-recovery-readiness/README.md](references/api/route53-recovery-readiness/README.md) |
| Route 53 Global Resolver の resolver・DNS view・firewall rule・access source / token の operation（CreateGlobalResolver・CreateDNSView・CreateFirewallRule 等）とデータ型を知りたい | api (route53globalresolver) | [references/api/route53globalresolver/README.md](references/api/route53globalresolver/README.md) |
| Route 53 Profiles の profile・VPC との association・resource association の operation（CreateProfile 等）とデータ型を知りたい | api (route53profiles) | [references/api/route53profiles/README.md](references/api/route53profiles/README.md) |
| Route 53 Resolver の endpoint・rule・query logging・DNS Firewall の operation（CreateResolverEndpoint・CreateResolverRule・CreateFirewallRule 等）とデータ型を知りたい | api (route53resolver) | [references/api/route53resolver/README.md](references/api/route53resolver/README.md) |
| AWS Cloud Map の namespace・service・instance の登録と検出の operation（CreateService・RegisterInstance・DiscoverInstances 等）とデータ型を知りたい | api (servicediscovery) | [references/api/servicediscovery/README.md](references/api/servicediscovery/README.md) |
| Amazon VPC Lattice の service network・service・listener・rule・target group・resource configuration の operation（CreateServiceNetwork・CreateService・CreateListener・CreateTargetGroup 等）とデータ型を知りたい | api (vpc-lattice) | [references/api/vpc-lattice/README.md](references/api/vpc-lattice/README.md) |
| `arc-region-switch:` から `vpce:` まで（`cloudfront:`・`directconnect:`・`route53:`・`networkmanager:`・`vpc-lattice:`・`vpce:` ほか README の表のプレフィックス）の IAM アクション・リソース型・condition key と operation の対応を知りたい | iam-actions | [references/iam-actions/README.md](references/iam-actions/README.md) |

## 他スキルとの使い分け

- IAM / IAM Identity Center / STS は `aws-iam`
- VPC・EC2 のネットワーク API は `aws-ec2-compute`
- AWS サービス名から担当スキルの逆引きは `aws-services-index`
- Google Cloud のネットワークは `gcp-networking`、ロードバランサー・CDN は `gcp-load-balancing`

## 出典・ライセンス・改変

出典（各ページの `source:` に pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `b62fee37db08daa9e8155b8217b59c755bf40ea0` または `5f67801665323ce243c208079783ed895324e99a`（ページごと）（Apache-2.0）。`models/<model>/service/<version>/<model>-<version>.json`（`arc-region-switch` 2022-07-26・`arc-zonal-shift` 2022-10-30・`cloudfront-keyvaluestore` 2022-07-26・`cloudfront` 2020-05-31・`direct-connect` 2012-10-25・`global-accelerator` 2018-08-08・`interconnect` 2022-07-26・`internetmonitor` 2021-06-03・`network-firewall` 2020-11-12・`networkflowmonitor` 2023-04-19・`networkmanager` 2019-07-05・`networkmonitor` 2023-08-01・`route-53-domains` 2014-05-15・`route-53` 2013-04-01・`route53-recovery-cluster` 2019-12-02・`route53-recovery-control-config` 2020-11-02・`route53-recovery-readiness` 2019-12-02・`route53globalresolver` 2022-09-27・`route53profiles` 2018-05-10・`route53resolver` 2018-04-01・`servicediscovery` 2017-03-14・`vpc-lattice` 2022-11-30）
- IAM アクション・リソース型・condition key（`references/iam-actions/`）と operation と IAM アクションの対応（`IAM actions` 行）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`）の Markdown twin `full.md`、取得 2026-12-01 または 2026-12-23（ページごと）（CC BY-SA 4.0）
- IAM ポリシー例（`cloudfront.md`・`directconnect.md`・`interconnect.md`・`network-firewall.md`・`networkmanager.md`・`route53.md`・`servicediscovery.md`・`verified-access.md`・`vpc-lattice-svcs.md`）: 各ページの Notes の `Source:` 行にある AWS ガイドのページ、取得 2026-12-01（`route53.md` の Amazon Route 53 Developer Guide のみ 2026-12-15）（MIT-0）。cloudfront は Amazon CloudFront Developer Guide `https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/security_iam_id-based-policy-examples.html`
- boto3 メソッド名: `boto/botocore` 1.44.15 または 1.45.7（版はページごと。Apache-2.0）の `<model>/<version>/service-2.json` から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）または 2.44.7（取得 2026-12-23。ページごと）に載るコマンドのみ

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/api/` ページの「IAM actions」行と `references/iam-actions/`）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（ポリシー例等）は MIT-0（`docs.aws.amazon.com` のコードを収録する追加時に適用。現在は 9 ページのポリシー例が該当し、他の 18 ページの Notes は No policy example）
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: 抜粋、トピック単位のページへの再構成、`Snippet taken from` による転記（`network-firewall.md`・`networkmanager.md` は Markdown twin が置き換え用の値を囲む `{{` `}}` を除去。各ページの Adapted 行）、Markdown 表への変換（Smithy JSON AST の変換、`smithy.api#documentation` の HTML の Markdown 化を含む）。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
