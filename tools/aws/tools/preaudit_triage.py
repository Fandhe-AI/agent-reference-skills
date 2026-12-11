#!/usr/bin/env python3
"""preaudit.py の候補に判定を付ける（2026-12-02）。判定は 3 種類:
  confirmed     公式ページで誤りを確かめ、data/errata.tsv に行がある（行番号を書く）
  rejected      誤りではない（理由を書く。下の規則か、個別に読んだ結果）
  unverifiable  公式ページで確かめられなかった（理由を書く）
使い方: python3 -I preaudit_triage.py <preaudit dir（*.tsv）> <errata.tsv> <out tsv>
個別の判定（MANUAL）は、候補の model・shape と理由の語で引く。規則（RULES）は機械的に判定できる型だけ。"""
import sys, os, re, csv, glob, collections

# 個別に公式ページを読んで「誤りではない」と判断したもの: (model, shape, 理由に含まれる語) -> 理由
MANUAL_REJECT = {
    ('iam', 'PasswordPolicy', 'RequireLowercaseCharacters'): 'Lowercase / Uppercase are not lower / upper bounds (pairing rule misfire)',
    ('iam', 'UpdateAccountPasswordPolicyRequest', 'RequireLowercaseCharacters'): 'Lowercase / Uppercase are not lower / upper bounds (pairing rule misfire)',
    ('identitystore', 'ListGroupMembershipsForMemberRequest', 'ListGroupMemberships'): '`ListGroupMemberships` is an existing operation listed with ListUsers / ListGroups',
    ('identitystore', 'ListGroupMembershipsForMemberResponse', 'ListGroupMemberships'): '`ListGroupMemberships` is an existing operation listed with ListUsers / ListGroups',
    ('s3', '*', 'ListBucket'): '`ListBucket` here is the IAM permission `s3:ListBucket`, not an operation',
    ('s3', '*', 'PutBucketLifecycle'): 'legacy operation; https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketLifecycle.md returned 200 (2026-12-02)',
    ('s3', '*', 'GetBucketLifecycle'): 'legacy operation; https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketLifecycle.md returned 200 (2026-12-02)',
    ('s3', '*', 'PutBucketNotification'): 'legacy operation; https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketNotification.md returned 200 (2026-12-02)',
    ('s3', '*', 'GetBucketNotification'): 'legacy operation; https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketNotification.md returned 200 (2026-12-02)',
    ('s3', 'GetObjectRequest', 'GetObjectVersion'): '`GetObjectVersion` is the IAM permission `s3:GetObjectVersion`',
    ('cloudformation', 'RecordHandlerProgressInput', 'identical'): 'all members are "Reserved for use by the CloudFormation CLI." on purpose',
    ('s3', 'CopyObjectResult', 'Tag'): '`ETag` is an entity tag, not object tags',
    ('s3', 'EncryptionConfiguration', 'Source'): 'the member selects the replica key in the destination Region for a source key; consistent with its name',
    ('sso-admin', '*', 'identical'): 'both members are entity types of the assignment (principal and target); same wording, not contradictory',
    ('s3-control', '*', 'identical'): 'shared boilerplate ("Not currently used. Do not use this parameter." / "This functionality is not supported by directory buckets.") or a deprecated alias (`IdentityCenterArn`)',
    ('s3-control', 'JobOperation', 'ReplicateObject'): '`ReplicateObject` is the Batch Operations operation name, not an API operation',
    ('s3-control', 'S3InitiateRestoreObjectOperation', 'EXPEDITED'): 'the text says EXPEDITED is not supported, consistent with the enum',
    ('s3-control', 'ListJobsRequest', 'ListJobsResult'): '`ListJobsResult` is the output shape of ListJobs',
    ('cloudformation', 'ListHookResultsInput', 'HookRequestToken'): 'field of the Cloud Control API `ProgressEvent`, which the text cites',
    ('lambda', 'SourceAccessConfiguration', 'URI'): '`URI` is the member of SourceAccessConfiguration, not an enum value',
    ('lambda', 'SourceAccessConfiguration', 'OAUTHBEARER'): 'generic name of the OAUTHBEARER types, which are listed as `OAUTHBEARER_*`',
    ('lambda', 'KafkaSchemaValidationConfig', 'JSON'): '`JSON` is a value of `SchemaRegistryEventRecordFormat`, which the text names',
    ('lambda', 'CodeSigningPolicies', 'SignatureValidationErrors'): 'CloudWatch metric name',
    ('dynamodb', 'BulkOperationDescription', 'ERROR'): 'not an enum value: an `ERROR` output mentioned in the text; the enum values listed in the text match the model',
    ('dynamodb', 'TableDescription', 'StreamLabel'): '`StreamLabel` is a member of the DynamoDB Streams model',
    ('dynamodb-streams', '*', 'LatestStreamLabel'): '`LatestStreamLabel` is a member of the DynamoDB model',
    ('sts', '*', 'SessionDuration'): 'SAML / IAM role setting name, not a member of this model',
    ('s3', '*', 'PublicAccessBlock'): 'name of the configuration (XML element), not an operation',
    ('s3', '*', 'PUT'): 'HTTP method, not an enum value',
    ('cloudformation', '*', 'enum value `'): 'a value of another enum of the model that the text names (StackStatus, ChangeSetType, PermissionModels, ListHookResultsTargetType, RegistryType, Visibility)',
    ('iam', 'CreateOpenIDConnectProviderRequest', 'CreateOpenIDConnectProviderRequest'): 'names its own request shape',
    ('dynamodb', '*', 'Input` in the documentation'): 'names its own request shape',
    ('dynamodb', '*', 'Filter` in the documentation'): '`QueryFilter` / `ScanFilter` are legacy members of the same operation',
    ('s3', 'GetObjectOutput', 'GetObject'): 'names an existing related operation',
}
ERRCODE = re.compile(r'`[A-Za-z]*(Error|Exception|Exceeded|NotFound|AlreadyExists|TooLarge|NotImplemented|BadDigest|Required|NotSupported|'
                     r'Limit|PartOrder|NotAvailable|Pending|InProgress|Capabilities|PolicyDocument|AccessDenied\w*)`')
EXAMPLE = re.compile(r'`(My[A-Z]\w*|TaxDocs|DurableContext|ByteStream|StringLike|OneOf|PostObject|SubjectConfirmationData|SessionNotOnOrAfter|'
                     r'InternalAccess|ExternalAccess|UnusedPermission)`')


def main():
    pdir, errata, out = sys.argv[1:4]
    E = list(csv.DictReader(open(errata, encoding='utf-8'), delimiter='\t'))
    rows = []
    for f in sorted(glob.glob(os.path.join(pdir, '*.tsv'))):
        cls = os.path.basename(f)[:-4]
        for r in csv.reader(open(f, encoding='utf-8'), delimiter='\t'):
            if r[0] == 'model':
                continue
            model, shape, member, reason = r[0], r[1], r[2], r[3]
            verdict, why = None, ''
            for i, e in enumerate(E, 2):
                mem_ok = e['member'] in member.split(' / ') or e['member'] == member or (e['member'] == '-' and member == '-')
                if e['model'] == model and e['shape'] in ('*', shape) and (mem_ok or e['shape'] == '*' and e['member'] == member):
                    verdict, why = 'confirmed', f'errata.tsv line {i}'
                    break
            if not verdict:
                for (m, s, w), reason2 in MANUAL_REJECT.items():
                    if m == model and s in ('*', shape) and w in (reason + ' ' + member):
                        verdict, why = 'rejected', reason2
                        break
            if not verdict and cls == 'd_names' and ERRCODE.search(reason):
                verdict, why = 'rejected', 'error code / status string named in the text, not a model name'
            if not verdict and cls == 'd_names' and EXAMPLE.search(reason):
                verdict, why = 'rejected', 'example value, external name or concept, not a model name'
            if not verdict:
                verdict, why = 'unverifiable', 'not checked against an official page in this pass'
            rows.append((cls, model, shape, member, reason, verdict, why))
    with open(out, 'w', encoding='utf-8') as w:
        w.write('class\tmodel\tshape\tmember\treason\tverdict\twhy\n')
        for x in rows:
            w.write('\t'.join(x) + '\n')
    c = collections.Counter((x[0], x[5]) for x in rows)
    for cls in sorted({x[0] for x in rows}):
        print(cls, 'candidates', sum(v for (k, _), v in c.items() if k == cls),
              {v: c[(cls, v)] for v in ('confirmed', 'rejected', 'unverifiable')})
    bym = collections.defaultdict(collections.Counter)
    for x in rows:
        bym[x[1]][x[5]] += 1
    print('by model', {m: dict(v) for m, v in sorted(bym.items())})
    for x in rows:
        if x[5] == 'unverifiable':
            print('  UNVERIFIED', x[0], x[1], x[2], x[3], x[4][:120])


if __name__ == '__main__':
    main()
