---
name: aws-ec2-compute
description: >
  AWS (Amazon Web Services) の EC2 RunInstances・TerminateInstances・DescribeSubnets・DescribeTags・型、Auto Scaling CreateAutoScalingGroup・UpdateAutoScalingGroup・PutScalingPolicy・StartInstanceRefresh・PutLifecycleHook、Application Auto Scaling RegisterScalableTarget・PutScheduledAction、Plans CreateScalingPlan、Batch CancelJob・ListJobs、dlm・ebs StartSnapshot・ec2-instance-connect SendSSHPublicKey。boto3・CLI 名。
user-invocable: false
---

# aws-ec2-compute

AWS (Amazon Web Services) の EC2・コンピュート系スキル（部分版）。現時点では Auto Scaling 系 3 モデル・AWS Batch・Amazon Data Lifecycle Manager・EBS direct APIs・EC2 Instance Connect を収録し、EC2・Elastic Beanstalk・Elastic Load Balancing（`elastic-load-balancing-v2`）は operation・データ型とも全部、`elastic-load-balancing` はデータ型のみを収録する。

- 収録済み: `application-auto-scaling` の 14 operation とデータ型（全部）
- 収録済み: `auto-scaling-plans` の 6 operation とデータ型（全部）
- 収録済み: `auto-scaling` の 68 operation とデータ型（全部）
- 収録済み: `batch` の 48 operation とデータ型（全部）
- 収録済み: `dlm` の 8 operation とデータ型（全部）
- 収録済み: `ebs` の 6 operation とデータ型（全部）
- 収録済み: `ec2-instance-connect` の 2 operation とデータ型（全部）
- 収録済み: `ec2` の 861 operation（`operations-1.md`〜`operations-19.md`）とデータ型（全部、`shapes-1.md`〜`shapes-15.md`）
- 収録済み: `elastic-beanstalk` の 47 operation（`operations-1.md`・`operations-2.md`）とデータ型（全部）
- 収録済み: `elastic-load-balancing-v2` の 51 operation（`operations-1.md`・`operations-2.md`）とデータ型（全部、`shapes-1.md`・`shapes-2.md`）
- 一部収録: `elastic-load-balancing` はデータ型のみ（`shapes-1.md`。operation は未収録）
- 未収録のモデル: `elb-proxy`・`evs`・`imagebuilder`・`lightsail`・`pcs`・`rbin`
- 未収録: IAM アクションのページ（`references/iam-actions/`）、手書きガイド

参照本文は英語（Smithy モデル由来）。

## ディレクトリ構成

```text
skills/aws-ec2-compute/
  SKILL.md
  LICENSE.md
  references/
    api/                     # 機械生成: Smithy モデル
      README.md
      application-auto-scaling/    # README.md、operations-1、shapes-1
      auto-scaling/                # README.md、operations-1〜3、shapes-1〜2
      auto-scaling-plans/          # README.md、operations-1、shapes-1
      batch/                       # README.md、operations-1〜2、shapes-1〜2
      dlm/                         # README.md、operations-1、shapes-1
      ebs/                         # README.md、operations-1、shapes-1
      ec2/                       # README.md、operations-1〜19、shapes-1〜15
      ec2-instance-connect/        # README.md、operations-1、shapes-1
      elastic-beanstalk/           # README.md、operations-1〜2、shapes-1
      elastic-load-balancing/      # README.md、shapes-1
      elastic-load-balancing-v2/   # README.md、operations-1〜2、shapes-1〜2
```

`samples/` と `scripts/` は無い。

## 探索手順

1. 下記マッピング表で目的のモデルを探す
2. そのモデルの README.md から operation またはデータ型のページを特定する
3. 該当ページを Read する

補足:
- operation の入出力・エラーは `operations-*.md`（`auto-scaling` は PutScalingPolicy が `operations-2.md`、StartInstanceRefresh が `operations-3.md` のように分割されるため README の表で operation 名から引く）、型は `shapes-*.md`
- `batch` の operation は `operations-1.md`・`operations-2.md`（README の表で operation 名から引く）、データ型は `shapes-1.md`・`shapes-2.md`
- `ec2` の operation は `operations-1.md`〜`operations-19.md`（README の表で operation 名から引く）、データ型は `shapes-1.md`〜`shapes-15.md`
- `elastic-beanstalk` の operation は `operations-1.md`・`operations-2.md`（`ListPlatformVersions` 以降は `operations-2.md`。README の表で operation 名から引く）、データ型は `shapes-1.md`
- `elastic-load-balancing-v2` の operation は `operations-1.md`・`operations-2.md`（`DescribeTargetGroups` 以降は `operations-2.md`）、データ型は `shapes-1.md`・`shapes-2.md`。`elastic-load-balancing` はデータ型（`shapes-1.md`）のみ
- `IAM actions` / `boto3:` / `CLI:` の行は operation ごとに付く

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| 収録モデルの索引 | api | [api](references/api/README.md) |
| RegisterScalableTarget・PutScalingPolicy・PutScheduledAction・DescribeScalingActivities・GetPredictiveScalingForecast の入出力・エラー、データ型 | api (application-auto-scaling) | [application-auto-scaling](references/api/application-auto-scaling/README.md) |
| CreateScalingPlan・UpdateScalingPlan・DescribeScalingPlans・GetScalingPlanResourceForecastData の入出力・エラー、ScalingPlan・ScalingInstruction などのデータ型 | api (auto-scaling-plans) | [auto-scaling-plans](references/api/auto-scaling-plans/README.md) |
| CreateAutoScalingGroup・UpdateAutoScalingGroup・StartInstanceRefresh・PutScalingPolicy・PutLifecycleHook・DescribeAutoScalingGroups の入出力・エラー、AutoScalingGroup・LaunchTemplateSpecification・MixedInstancesPolicy・WarmPoolConfiguration などのデータ型 | api (auto-scaling) | [auto-scaling](references/api/auto-scaling/README.md) |
| CreateComputeEnvironment・CreateJobQueue・DescribeJobs・ListJobs・CancelJob・SubmitJob・TerminateJob・RegisterJobDefinition の入出力・エラー、JobSummary・JobDependency・RetryStrategy・EksProperties などのデータ型 | api (batch) | [batch](references/api/batch/README.md) |
| CreateLifecyclePolicy・GetLifecyclePolicies・UpdateLifecyclePolicy の入出力・エラー、データ型 | api (dlm) | [dlm](references/api/dlm/README.md) |
| StartSnapshot・PutSnapshotBlock・CompleteSnapshot・ListChangedBlocks の入出力・エラー、データ型 | api (ebs) | [ebs](references/api/ebs/README.md) |
| SendSSHPublicKey・SendSerialConsoleSSHPublicKey の入出力・エラー、データ型 | api (ec2-instance-connect) | [ec2-instance-connect](references/api/ec2-instance-connect/README.md) |
| AllocateAddress・AttachVolume・AssociateRouteTable・AuthorizeSecurityGroupEgress・AuthorizeSecurityGroupIngress・CopyImage・CopySnapshot・CreateFleet・CreateImage・CreateDefaultVpc・RunInstances・StartInstances・StopInstances・TerminateInstances・RevokeSecurityGroupIngress・ReplaceRoute・DescribeKeyPairs・DescribeLaunchTemplates・DescribeNetworkInterfaces・DescribeSecurityGroups・DescribeSubnets・DescribeRouteTables・DescribeSnapshots・DescribeTags・DescribeVpcs・DescribeVolumes・DetachVolume・DisassociateAddress・EnableEbsEncryptionByDefault・GetConsoleOutput・GetLaunchTemplateData・GetEbsEncryptionByDefault・GetPasswordData・ImportKeyPair・ImportImage・ModifyImageAttribute・ModifyInstanceAttribute・ModifyLaunchTemplate・ModifyNetworkInterfaceAttribute・ModifySecurityGroupRules・ModifySubnetAttribute・ModifyVolume・ModifyVpcAttribute・RebootInstances・RegisterImage・ReleaseAddress・CreateInternetGateway・CreateKeyPair・CreateLaunchTemplate・CreateLaunchTemplateVersion・CreateNatGateway・CreateNetworkAcl・CreateNetworkInterface・CreatePlacementGroup・CreateRoute・CreateRouteTable・CreateManagedPrefixList・CreateIpam・CreateSecurityGroup・CreateSnapshot・CreateSubnet・CreateVpc・CreateVpcEndpoint・DeleteNatGateway・DeleteSecurityGroup・DeleteSubnet・DeleteVpc・DeleteVolume・DeleteSnapshot・DeregisterImage・DescribeAddresses・DescribeAvailabilityZones・DescribeInstances・DescribeImages・DescribeInstanceTypes・DescribeInstanceStatus の入出力・エラー、データ型（全部、part 1–15/15） | api (ec2) | [ec2](references/api/ec2/README.md) |
| CreateApplication・CreateApplicationVersion・CreateEnvironment・UpdateEnvironment・DescribeEnvironments・DescribeEvents・SwapEnvironmentCNAMEs・TerminateEnvironment の入出力・エラー、データ型 | api (elastic-beanstalk) | [elastic-beanstalk](references/api/elastic-beanstalk/README.md) |
| Elastic Load Balancing（`elastic-load-balancing`）のデータ型（operation は未収録） | api (elastic-load-balancing) | [elastic-load-balancing](references/api/elastic-load-balancing/README.md) |
| CreateLoadBalancer・CreateListener・CreateRule・CreateTargetGroup・RegisterTargets・DeregisterTargets・DescribeTargetHealth・ModifyLoadBalancerAttributes・ModifyTargetGroupAttributes・SetSecurityGroups の入出力・エラー、データ型 | api (elastic-load-balancing-v2) | [elastic-load-balancing-v2](references/api/elastic-load-balancing-v2/README.md) |

## 他スキルとの使い分け

- IAM / STS は `aws-iam`、サービス名から担当スキルを引くには `aws-services-index`
- サーバーレス関数は `aws-lambda`、CloudFormation は `aws-cloudformation`
- SDK の一般的な使い方は `aws-sdk-js`・`aws-sdk-python`・`aws-sdk-rust`
- CloudFront・Route 53・Direct Connect 等は `aws-networking`（VPC・サブネット・セキュリティグループの operation は本スキルの `ec2` モデル側。ELB は `elastic-load-balancing*` モデル側。現時点で `elastic-load-balancing` は operation 未収録）
- App Mesh・App Runner 等のコンテナ系は `aws-containers`、EKS は `aws-eks`
- Google Cloud の Compute Engine は `gcp-compute`

## 出典・ライセンス・改変

出典（各ページの `source:` と `## Notes` の `- Source:` 行に、取得日または pin を記載）:

- API operation・データ型: `aws/api-models-aws` の Smithy モデル、commit `5f67801665323ce243c208079783ed895324e99a`（Apache-2.0）。`models/<model>/service/<version>/<model>-<version>.json`（`application-auto-scaling` 2016-02-06・`auto-scaling` 2011-01-01・`auto-scaling-plans` 2018-01-06・`batch` 2016-08-10・`dlm` 2018-01-12・`ebs` 2019-11-02・`ec2` 2016-11-15・`ec2-instance-connect` 2018-04-02・`elastic-beanstalk` 2010-12-01・`elastic-load-balancing` 2012-06-01・`elastic-load-balancing-v2` 2015-12-01）
- operation と IAM アクションの対応（`IAM actions` 行）: Service Authorization Reference（`https://docs.aws.amazon.com/service-authorization/latest/reference/`）の Markdown twin `full.md`、取得 2026-12-01（CC BY-SA 4.0）
- boto3 メソッド名: `boto/botocore` 1.44.15（Apache-2.0）から `xform_name` で導出
- AWS CLI コマンド名: AWS CLI v2 command reference 2.42.7（取得 2026-12-01）の `application-autoscaling`・`autoscaling`・`autoscaling-plans`・`batch`・`dlm`・`ebs`・`ec2`・`ec2-instance-connect`・`elasticbeanstalk`・`elbv2` ページに載るもの

ライセンスの全文と帰属表示は [LICENSE.md](LICENSE.md) を参照する。要点:

- AWS ドキュメントの本文由来の内容（`references/api/` ページの「IAM actions」行）は CC BY-SA 4.0。本スキル中の改変後の本文も CC BY-SA 4.0 で提供する
- AWS ドキュメントのコード（ポリシー例、ガイドのコード例）は MIT-0。現時点のページにこれらは無い（ページの fence は Smithy モデルの抜粋で Apache-2.0）
- Smithy モデル由来の `references/api/` と botocore 由来の boto3 メソッド名は Apache-2.0（NOTICE とライセンス本文は `LICENSE.md` に収録）
- Service Authorization Reference の JSON ファイルはライセンスが明記されていないため、内容を収録していない

改変内容: Markdown 表への変換（Smithy モデルの変換を含む）、ページへの再構成。

本スキルは Amazon Web Services, Inc. またはその関連会社による承認・推奨を受けていない（AWS does not endorse this skill）。
