---
name: aws-networking
description: >
  AWS (Amazon Web Services) の Route 53 Domains RegisterDomain・TransferDomain、route-53 (DNS) HostedZone 型、CloudFront CreateDistribution・CreateInvalidation・UpdateVpcOrigin、Direct Connect CreateConnection・CreateLag・VirtualInterface・DirectConnectGateway、cloudfront-keyvaluestore GetKey・PutKey、arc-region-switch CreatePlan・StartPlanExecution、arc-zonal-shift autoshift StartZonalShift・StartPracticeRun API・型。
user-invocable: false
---

# aws-networking

AWS (Amazon Web Services) のネットワーク系スキル。収録は下記ディレクトリ構成の 20 モデル。

- 収録済み: 各モデルの全 operation（`operations-N.md`）とデータ型・エラー型（`shapes-N.md`）。各 operation に HTTP 要求行・CLI 名・boto3 メソッド名・IAM アクションの行がある
- データ型のみ: `route53resolver`（`shapes-1.md`、operation は未収録）
- 未収録: 上記以外のネットワーク系モデル、`route53resolver` の operation、IAM アクション（`references/iam-actions/`）、手書きガイド

参照本文は英語（Smithy モデル由来）。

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
      route53resolver/            # README.md / shapes-1.md
```

## 探索手順

1. 下記マッピング表でカテゴリを探す
2. その README.md から目的のページを特定する
3. 該当ページを Read する

補足:

- operation は各 `README.md` の表から `operations-N.md#<operation 名の小文字>` へ。データ型・エラー型は `shapes-N.md` の `### <型名>` 見出しで引ける（N は各 README の Path 列のとおり。`route53resolver` は `shapes-1.md` のみ）

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| モデルの一覧から探す | api | [references/api/README.md](references/api/README.md) |
| リージョン切り替えの plan・plan execution・承認ステップ・Route 53 ヘルスチェックの API  | api (arc-region-switch) | [references/api/arc-region-switch/README.md](references/api/arc-region-switch/README.md) |
| zonal shift・zonal autoshift・practice run・managed resource の API  | api (arc-zonal-shift) | [references/api/arc-zonal-shift/README.md](references/api/arc-zonal-shift/README.md) |
| CloudFront KeyValueStore のキー取得・登録・一括更新の API  | api (cloudfront-keyvaluestore) | [references/api/cloudfront-keyvaluestore/README.md](references/api/cloudfront-keyvaluestore/README.md) |
| CloudFront の distribution・invalidation・cache policy・function・origin access control などの operation（CreateDistribution 等）とデータ型 | api (cloudfront) | [references/api/cloudfront/README.md](references/api/cloudfront/README.md) |
| Direct Connect の connection・LAG・virtual interface・Direct Connect gateway・interconnect などの operation（CreateConnection 等）とデータ型 | api (direct-connect) | [references/api/direct-connect/README.md](references/api/direct-connect/README.md) |
| Global Accelerator の accelerator・listener・endpoint group・custom routing・BYOIP・cross-account attachment の operation（CreateAccelerator 等）とデータ型 | api (global-accelerator) | [references/api/global-accelerator/README.md](references/api/global-accelerator/README.md) |
| パートナーネットワークとの managed connection・connection proposal・environment・attach point の operation（AcceptConnectionProposal 等）とデータ型（Direct Connect の interconnect とは別） | api (interconnect) | [references/api/interconnect/README.md](references/api/interconnect/README.md) |
| CloudWatch Internet Monitor の monitor・health event・internet event・query の operation（CreateMonitor 等）とデータ型 | api (internetmonitor) | [references/api/internetmonitor/README.md](references/api/internetmonitor/README.md) |
| AWS Network Firewall の firewall・firewall policy・rule group・TLS inspection configuration・analysis report・flow capture の operation（CreateFirewall 等）とデータ型 | api (network-firewall) | [references/api/network-firewall/README.md](references/api/network-firewall/README.md) |
| Network Flow Monitor の monitor・scope・performance monitor・top contributors / workload insights の query の operation（CreateMonitor 等）とデータ型 | api (networkflowmonitor) | [references/api/networkflowmonitor/README.md](references/api/networkflowmonitor/README.md) |
| AWS Network Manager の Cloud WAN core network・Transit Gateway ネットワークの operation（CreateGlobalNetwork 等）とデータ型 | api (networkmanager) | [references/api/networkmanager/README.md](references/api/networkmanager/README.md) |
| CloudWatch Network Monitor の monitor・probe の operation（CreateMonitor 等）とデータ型 | api (networkmonitor) | [references/api/networkmonitor/README.md](references/api/networkmonitor/README.md) |
| Route 53 のドメイン登録・移管・更新・ネームサーバー・DS (delegation signer) レコードの operation（RegisterDomain 等）とデータ型（`route-53` とは別） | api (route-53-domains) | [references/api/route-53-domains/README.md](references/api/route-53-domains/README.md) |
| Route 53（DNS）の hosted zone・resource record set・health check・DNSSEC key-signing key・traffic policy の operation（CreateHostedZone 等）とデータ型 | api (route-53) | [references/api/route-53/README.md](references/api/route-53/README.md) |
| Route 53 Application Recovery Controller のデータプレーン（routing control の状態取得・更新、GetRoutingControlState・UpdateRoutingControlState 等）の operation・データ型 | api (route53-recovery-cluster) | [references/api/route53-recovery-cluster/README.md](references/api/route53-recovery-cluster/README.md) |
| Route 53 ARC のコントロールプレーン（cluster・control panel・routing control・safety rule、CreateCluster・CreateSafetyRule 等）の operation・データ型 | api (route53-recovery-control-config) | [references/api/route53-recovery-control-config/README.md](references/api/route53-recovery-control-config/README.md) |
| Route 53 ARC readiness check の recovery group・cell・resource set・readiness check の operation（CreateRecoveryGroup 等）とデータ型 | api (route53-recovery-readiness) | [references/api/route53-recovery-readiness/README.md](references/api/route53-recovery-readiness/README.md) |
| Route 53 Global Resolver の resolver・DNS view・firewall rule・access source / token の operation（CreateGlobalResolver 等）とデータ型 | api (route53globalresolver) | [references/api/route53globalresolver/README.md](references/api/route53globalresolver/README.md) |
| Route 53 Profiles の profile・VPC との association・resource association の operation（CreateProfile 等）とデータ型 | api (route53profiles) | [references/api/route53profiles/README.md](references/api/route53profiles/README.md) |
| Route 53 Resolver のデータ型を知りたい（operation は未収録） | api (route53resolver) | [references/api/route53resolver/README.md](references/api/route53resolver/README.md) |

## 他スキルとの使い分け

- IAM / IAM Identity Center / STS は `aws-iam`
- VPC・EC2 のネットワーク API は `aws-ec2-compute`
- サービス名から担当スキルの逆引きは `aws-services-index`
- Google Cloud のネットワークは `gcp-networking`、ロードバランサー・CDN は `gcp-load-balancing`

## 出典・ライセンス・改変

出典（各ページの `source:` に pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。`models/<model>/service/<version>/<model>-<version>.json`（`arc-region-switch` 2022-07-26・`arc-zonal-shift` 2022-10-30・`cloudfront-keyvaluestore` 2022-07-26・`cloudfront` 2020-05-31・`direct-connect` 2012-10-25・`global-accelerator` 2018-08-08・`interconnect` 2022-07-26・`internetmonitor` 2021-06-03・`network-firewall` 2020-11-12・`networkflowmonitor` 2023-04-19・`networkmanager` 2019-07-05・`networkmonitor` 2023-08-01・`route-53-domains` 2014-05-15・`route-53` 2013-04-01・`route53-recovery-cluster` 2019-12-02・`route53-recovery-control-config` 2020-11-02・`route53-recovery-readiness` 2019-12-02・`route53globalresolver` 2022-09-27・`route53profiles` 2018-05-10・`route53resolver` 2018-04-01）
- operation と IAM アクションの対応（`IAM actions` 行）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`）、取得 2026-12-01（CC BY-SA 4.0）。`references/iam-actions/` は未収録
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）の `service-2.json` から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）に載るコマンドのみ

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/api/` ページの「IAM actions」行）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコードは MIT-0（`docs.aws.amazon.com` のコードを収録する際に適用。現在は該当なし）
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE は `LICENSE.md`）
- Service Authorization Reference の JSON はライセンス不明のため収録しない

改変内容: 抜粋、トピック単位のページへの再構成、`Snippet taken from` による転記、Markdown 表への変換（Smithy JSON AST の変換、`smithy.api#documentation` の Markdown 化を含む）。

AWS does not endorse this skill（Amazon Web Services, Inc. またはその関連会社の承認・推奨は受けていない）。
