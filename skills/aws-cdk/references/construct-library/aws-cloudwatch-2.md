---
source: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_cloudwatch-readme.html
---

# Amazon CloudWatch Construct Library (part 2 of 2)

## Signature / Usage

### CloudWatch Omni

[CloudWatch Omni](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/cloudwatch-omni.html) is an observability
experience for applications and AI agents that users reach through a sign-in URL, with identities they already have in IAM
or IAM Identity Center. Its resources form a tree: a domain configures sign-in, and the spaces under a domain give access to
the telemetry of one account and Region.

#### Domains

A domain is the root of CloudWatch Omni in an account. Users reach it at two URLs: one based on the domain ID,
`https://<domain-id>.cloudwatch-omni.global.app.aws`, and one based on the domain name,
`https://<domain-name>.cloudwatch-omni.global.app.aws`. `identityProviders` sets how users sign in: with IAM users and
roles, through IAM Identity Center, or both. An account has at most one domain across all Regions.

```ts
const domain = new cloudwatch.Domain(this, 'Domain', {
  domainName: 'observability',
  identityProviders: [cloudwatch.IdentityProvider.IAM],
  tags: { Team: 'observability' },
});

// The ID-based URL of the domain
new CfnOutput(this, 'DomainUrl', { value: domain.domainEndpointUrl! });
```

Sign-in through IAM Identity Center needs the Identity Center instance. Give it by ARN, or pass an L1 `CfnInstance`
with `IdentityCenterInstance.fromInstance()`:

```ts
new cloudwatch.Domain(this, 'Domain', {
  domainName: 'observability',
  identityProviders: [cloudwatch.IdentityProvider.IDC, cloudwatch.IdentityProvider.IAM],
  identityCenterInstance: cloudwatch.IdentityCenterInstance.fromInstanceArn(
    'arn:aws:sso:::instance/ssoins-1a2b3c4d5e6f7a8b'),
});
```

`IdentityProvider.of()` names a provider that has no static member yet.

By default the domain is retained when it is removed from the stack. Set `removalPolicy: RemovalPolicy.DESTROY` to delete it
with the stack.

To reference an existing domain, use `Domain.fromDomainArn()`, or `Domain.fromDomainId()` when only the ID is known. A domain
referenced by ID has no known ARN, and reading its `domainArn` throws.

```ts
const byArn = cloudwatch.Domain.fromDomainArn(this, 'ByArn',
  'arn:aws:cloudwatch:us-east-1:123456789012:domain/d-abc456');
const byId = cloudwatch.Domain.fromDomainId(this, 'ById', 'd-abc456');
```

#### Spaces

A space gives access to the telemetry of the account and Region it is created in, and controls who can see it. A domain can
contain many spaces, but an account has at most one space per Region, so teams that need separate spaces use separate
accounts or Regions.

A space names its domain with a `DomainIdentifier`. Pass a domain from the same app with `DomainIdentifier.fromDomain()`:

```ts
declare const domain: cloudwatch.Domain;

const space = new cloudwatch.Space(this, 'Space', {
  domain: cloudwatch.DomainIdentifier.fromDomain(domain),
  spaceName: 'observability',
  tags: { Team: 'observability' },
});
```

In a member account of an organization, the space belongs to the organization domain that the management account created.
That domain is defined in another app, so use its ID. `DomainIdentifier.fromDomainForOrganization()` takes an organization
domain defined in the same app, such as a `CfnDomainForOrganization`. The management account itself cannot create a space
in its organization domain.

```ts
const space = new cloudwatch.Space(this, 'Space', {
  domain: cloudwatch.DomainIdentifier.fromDomainId('d-abc456'),
  spaceName: 'payments',
});
```

Every space defined in the app knows its domain ID, as `space.domainId`.

##### Data access role

CloudWatch Omni assumes the space's data access role when it gives the space's users access to telemetry. When
`dataAccessRole` is omitted, the construct creates a role that trusts `cloudwatch.amazonaws.com` for `sts:AssumeRole`,
`sts:TagSession`, `sts:SetSourceIdentity` and `sts:SetContext`, on the condition that `aws:SourceAccount` is the stack's
account, and attaches the AWS managed policy `CloudWatchOmniSpaceAccessPolicy`. A role you supply needs the same trust and
permissions. The role is available as `space.dataAccessRole`.

```ts
declare const domain: cloudwatch.Domain;

new cloudwatch.Space(this, 'Space', {
  domain: cloudwatch.DomainIdentifier.fromDomain(domain),
  spaceName: 'observability',
  dataAccessRole: iam.Role.fromRoleArn(this, 'DataAccessRole', 'arn:aws:iam::123456789012:role/MySpaceDataAccessRole'),
});
```

`agentCoreEvaluationRole` sets the role that Amazon Bedrock AgentCore assumes to evaluate the space's agent telemetry. The
construct never creates or changes this role; see the AgentCore
[evaluations prerequisites](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/evaluations-prerequisites.html) for
the trust policy it needs.

The identity that deploys the stack passes the space's roles to the service, so it needs `iam:PassRole` on the data access
role (with `iam:PassedToService` equal to `cloudwatch.amazonaws.com`) and, if set, on the evaluation role (with
`iam:PassedToService` equal to `bedrock-agentcore.amazonaws.com`). The default CDK bootstrap execution role already allows
this.

##### Encryption

By default a space is encrypted with an AWS owned key. Set `encryptionKey` to use a customer managed key:

```ts
declare const domain: cloudwatch.Domain;

const key = new kms.Key(this, 'Key');

new cloudwatch.Space(this, 'Space', {
  domain: cloudwatch.DomainIdentifier.fromDomain(domain),
  spaceName: 'observability',
  encryptionKey: key,
});
```

For a key defined in the app, the construct:

- adds a key-policy statement that allows `cloudwatch.amazonaws.com` to call `kms:Decrypt` and `kms:GenerateDataKey`, on the
  conditions that `aws:SourceAccount` is the stack's account and that both `aws:SourceArn` and the encryption context key
  `aws:cloudwatch:arn` match `arn:<partition>:cloudwatch:<region>:<account>:space/*`;
- allows the data access role to call `kms:Decrypt` and `kms:GenerateDataKey` on the key through
  `cloudwatch.<region>.amazonaws.com`, for the same encryption context; a role imported with `mutable: false` gets no
  statement for an L2 key, so grant it these permissions yourself;
- tags the key with `cw-omni=true`, so that the key permissions in `CloudWatchOmniSpaceAccessPolicy` apply to it.

`encryptionKey` must be a key, not an alias. An L1 `CfnKey` must have an explicit `keyPolicy` that keeps account access,
because adding the statements replaces the default key policy. For a referenced key, such as one from
`kms.Key.fromKeyArn()`, the construct changes nothing: add these statements and the tag to the key yourself. The identity that deploys the stack also needs `kms:DescribeKey`, `kms:Decrypt` and
`kms:GenerateDataKey` on the key, which the default key policy allows to the account.

Removing `encryptionKey` from an existing space moves the space to an AWS owned key in the same deployment, and removes the
key-policy statements, the role statement and the tag that the construct added.

##### Removal and replacement

By default the space is retained when it is removed from the stack or the stack is deleted. Set
`removalPolicy: RemovalPolicy.DESTROY` to delete it with the stack.

The space's `domain` and `dataAccessRole` are create-only. CloudFormation replaces a space by creating the new space before
it deletes the old one, and an account has at most one space per Region, so changing either of them, including switching
between the default data access role and a role you supply, fails the deployment and rolls it back, and the old space
stays as it was. To move a space to another domain or data access role, delete the space in one deployment and create it
again in the next. Deleting a space deletes everything in it, such as its dashboards, alerts, access profiles and access
grants.

To reference an existing space, use `Space.fromSpaceArn()`, or `Space.fromSpaceAttributes()` to also give its domain ID,
which an access grant on the space needs:

```ts
const byArn = cloudwatch.Space.fromSpaceArn(this, 'ByArn',
  'arn:aws:cloudwatch:us-east-1:123456789012:space/abcd1234-5678-90ab-cdef-1234567890ab');
const withDomain = cloudwatch.Space.fromSpaceAttributes(this, 'WithDomain', {
  spaceArn: 'arn:aws:cloudwatch:us-east-1:123456789012:space/abcd1234-5678-90ab-cdef-1234567890ab',
  domainId: 'd-abc456',
});
```

## Notes

- Source: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_cloudwatch-readme.html (module README in the jsii assembly of the npm package aws-cdk-lib 2.279.0, tarball SHA-256 cf72720f30a837c4b0ab5ca59ca36ca7157dc6ecf9d8ad9c2d6c1538346559ca; https://github.com/aws/aws-cdk tag v2.279.0; retrieved 2026-12-24)
- Part 2 of 2 of https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_cloudwatch-readme.html
- Mechanical change: heading levels are shifted under the template sections; consecutive blank lines outside code blocks are collapsed to one (MD012); the wording is unchanged. Part 2 holds the source lines 1334-1501 (the "CloudWatch Omni" section).
- Caution: `removalPolicy: RemovalPolicy.DESTROY` deletes the domain or space with the stack; as the source says, deleting a space deletes everything in it.
- Distance: CDK is the AWS tool that synthesizes CloudFormation templates; Google Cloud IaC (Terraform / Infrastructure Manager) is the gcp-iac skill and CloudFormation template syntax is the aws-cloudformation skill.

## Related

- [construct-library](./README.md)
- [Amazon CloudWatch Construct Library (part 1 of 2)](./aws-cloudwatch.md)
- [The CloudFormation layer (L1 constructs)](../developing-cdk-applications/cfn-layer.md)
