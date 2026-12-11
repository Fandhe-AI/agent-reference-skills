#!/usr/bin/env python3 -I
"""既存スキル（skills/*/）に散在する AWS の話題を正規表現で数え、Phase 4-3 の双方向距離線の対象候補を出す境界調査。

読み取り専用（リポジトリは変更しない）。話題ごとの正規表現は誤検出を減らすため製品名・ARN・パッケージ名に寄せており、
裸の "lambda"（言語機能の無名関数）や "IAM"（GCP の IAM）は数えない。数は「一致した箇所の数」で、行数ではない。

Usage: python3 -I a_boundary_grep.py <repo>/skills <out boundary.tsv> <out summary.txt>
boundary.tsv: skill, page_path（skills/ からの相対）, topic, hits
"""
import os
import re
import sys
from collections import Counter, defaultdict

TOPICS = {
    "bedrock": r"\bBedrock\b|bedrock-runtime|@ai-sdk/amazon-bedrock",
    "lambda": r"AWS Lambda|Amazon Lambda|Lambda@Edge|\baws-lambda\b|lambda\.amazonaws\.com|@aws-sdk/client-lambda|aws_lambda|Lambda function URL|\bLambda (function|handler|layer)s?\b",
    "s3": r"Amazon S3|AWS S3|\bS3\b|s3://|s3\.amazonaws\.com|@aws-sdk/client-s3|aws_sdk_s3",
    "ec2": r"\bEC2\b",
    "eks": r"\bEKS\b",
    "iam-sts-oidc": r"arn:aws:|sts:AssumeRole|AssumeRoleWith(WebIdentity|SAML)|AWS STS|configure-aws-credentials|AWS IAM|IAM Identity Center|AWS_ROLE_ARN|role-to-assume|sts\.amazonaws\.com",
    "dynamodb": r"DynamoDB",
    "cloudfront": r"CloudFront",
    "sqs-sns": r"\bSQS\b|\bSNS\b",
    "rds-aurora": r"Amazon RDS|\bRDS\b|\bAurora\b",
    "ecr-ecs": r"\bECR\b|\bECS\b|\bFargate\b",
    "cfn-cdk": r"CloudFormation|\bAWS CDK\b|aws-cdk|aws-cdk-lib|\bcdk (deploy|synth|bootstrap)\b",
    "aws-sdk": r"\baws-sdk\b|@aws-sdk/|\baws_sdk_|AWS SDK",
    "boto3": r"\bboto3\b|\bbotocore\b",
    "aws-cli": r"\bAWS CLI\b|\baws (configure|s3|sts|iam|lambda|ecr|ecs|eks|cloudformation|dynamodb|sso|bedrock)\b",
    "elasticache-memorydb": r"ElastiCache|MemoryDB",
    "other-aws-services": r"Amazon API Gateway|AWS API Gateway|\bAWS KMS\b|AWS Secrets Manager|\bCognito\b|EventBridge|Step Functions|CloudWatch|CloudTrail|Route 53|AWS Organizations|AWS AppSync|Amplify|SageMaker|Kinesis|Amazon MSK|Redshift|Athena",
    "aws-general": r"\bAWS\b|Amazon Web Services",
}
RX = {k: re.compile(v) for k, v in TOPICS.items()}


def main():
    root, out_tsv, out_sum = sys.argv[1:4]
    rows = []
    for skill in sorted(os.listdir(root)):
        sdir = os.path.join(root, skill)
        if not os.path.isdir(sdir):
            continue
        for dp, _, fns in os.walk(sdir):
            for fn in fns:
                if not fn.endswith((".md", ".mdx", ".txt", ".json", ".yml", ".yaml", ".ts", ".js", ".mjs", ".py", ".rs", ".toml")):
                    continue
                p = os.path.join(dp, fn)
                try:
                    t = open(p, encoding="utf-8", errors="replace").read()
                except OSError:
                    continue
                rel = os.path.relpath(p, root)
                for k, rx in RX.items():
                    n = len(rx.findall(t))
                    if n:
                        rows.append((skill, rel, k, n))
    with open(out_tsv, "w", encoding="utf-8") as f:
        f.write("skill\tpage_path\ttopic\thits\n")
        for r in rows:
            f.write("\t".join(map(str, r)) + "\n")
    spec = [r for r in rows if r[2] != "aws-general"]
    per_skill = defaultdict(Counter)
    per_file = defaultdict(Counter)
    for s, p, k, n in spec:
        per_skill[s][k] += n
        per_file[s][p] += n
    with open(out_sum, "w", encoding="utf-8") as f:
        f.write(f"rows_total={len(rows)} rows_specific={len(spec)} skills_with_specific={len(per_skill)} "
                f"files_with_specific={len({(s, p) for s, p, _, _ in spec})} hits_specific={sum(r[3] for r in spec)}\n")
        f.write("topic totals (hits / files): " + ", ".join(
            f"{k}={sum(r[3] for r in rows if r[2] == k)}/{len({r[1] for r in rows if r[2] == k})}" for k in TOPICS) + "\n\n")
        for s in sorted(per_skill, key=lambda x: -sum(per_skill[x].values())):
            tot = sum(per_skill[s].values())
            f.write(f"## {s}  hits={tot} files={len(per_file[s])}  topics=" +
                    ", ".join(f"{k}:{v}" for k, v in per_skill[s].most_common()) + "\n")
            for p, n in per_file[s].most_common(6):
                f.write(f"   {n:5d}  {p}\n")
    print(f"rows={len(rows)} specific_rows={len(spec)} skills={len(per_skill)}")


if __name__ == "__main__":
    main()
