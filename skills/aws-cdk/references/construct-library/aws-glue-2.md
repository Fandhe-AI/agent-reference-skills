---
source: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_glue-readme.html
---

# AWS Glue Construct Library (part 2 of 2)

## Signature / Usage

### Data Quality Ruleset

A `DataQualityRuleset` defines a set of data quality rules — authored in Glue's
Data Quality Definition Language (DQDL) — that are evaluated against a table in
the Data Catalog.

```ts
declare const database: glue.IDatabase;
new glue.DataQualityRuleset(this, 'MyRuleset', {
  rulesetName: 'my_ruleset',
  dqdl: glue.Dqdl.fromString('Rules = [ RowCount > 100, IsComplete "order_id" ]'),
  targetTable: glue.DataQualityTargetTable.fromTableName(database, 'my_table'),
});
```

Build the DQDL document with `Dqdl.fromString(...)`. Glue parses and validates the
DQDL when the ruleset is deployed; see the
[DQDL reference](https://docs.aws.amazon.com/glue/latest/dg/dqdl.html) for the
full rule syntax.

### [Encryption](https://docs.aws.amazon.com/athena/latest/ug/encryption.html)

When the table creates its own S3 bucket (`S3TableStorage.managedBucket`, the default), that bucket enforces SSL: a bucket policy denies any request made over plain HTTP. If you bring your own bucket with `S3TableStorage.fromBucket`, enabling `enforceSSL` on it is your responsibility.

Server-side encryption applies only to a bucket the table manages. Choose it with
`storage: glue.S3TableStorage.managedBucket(...)`:

- [S3Managed](https://docs.aws.amazon.com/AmazonS3/latest/dev/UsingServerSideEncryption.html) - (default) Server side encryption (`SSE-S3`) with an Amazon S3-managed key.

```ts
declare const myDatabase: glue.Database;
new glue.S3Table(this, 'MyTable', {
  storage: glue.S3TableStorage.managedBucket(glue.S3TableEncryption.s3Managed()),
  // ...
  database: myDatabase,
  columns: [{
    name: 'col1',
    type: glue.Schema.STRING,
  }],
  dataFormat: glue.DataFormat.JSON,
});
```

- [Kms](https://docs.aws.amazon.com/AmazonS3/latest/dev/UsingKMSEncryption.html) - Server-side encryption (`SSE-KMS`) with an AWS KMS Key managed by the account owner.

```ts
declare const myDatabase: glue.Database;
// KMS key is created automatically
new glue.S3Table(this, 'MyTable', {
  storage: glue.S3TableStorage.managedBucket(glue.S3TableEncryption.kms()),
  // ...
  database: myDatabase,
  columns: [{
    name: 'col1',
    type: glue.Schema.STRING,
  }],
  dataFormat: glue.DataFormat.JSON,
});

// with an explicit KMS key
new glue.S3Table(this, 'MyTableWithKey', {
  storage: glue.S3TableStorage.managedBucket(glue.S3TableEncryption.kms(new kms.Key(this, 'MyKey'))),
  // ...
  database: myDatabase,
  columns: [{
    name: 'col1',
    type: glue.Schema.STRING,
  }],
  dataFormat: glue.DataFormat.JSON,
});
```

- [KmsManaged](https://docs.aws.amazon.com/AmazonS3/latest/dev/UsingKMSEncryption.html) - Server-side encryption (`SSE-KMS`), like `Kms`, except with an AWS KMS Key managed by the AWS Key Management Service.

```ts
declare const myDatabase: glue.Database;
new glue.S3Table(this, 'MyTable', {
  storage: glue.S3TableStorage.managedBucket(glue.S3TableEncryption.kmsManaged()),
  // ...
  database: myDatabase,
  columns: [{
    name: 'col1',
    type: glue.Schema.STRING,
  }],
  dataFormat: glue.DataFormat.JSON,
});
```

Client-side encryption ([CSE-KMS](https://docs.aws.amazon.com/AmazonS3/latest/dev/UsingClientSideEncryption.html#client-side-encryption-kms-managed-master-key-intro)) is independent of the bucket's server-side encryption and works with either a managed or an existing bucket. Configure it with `clientSideEncryption`:

```ts
declare const myDatabase: glue.Database;
// KMS key is created automatically
new glue.S3Table(this, 'MyTable', {
  clientSideEncryption: glue.TableClientSideEncryption.kms(),
  // ...
  database: myDatabase,
  columns: [{
    name: 'col1',
    type: glue.Schema.STRING,
  }],
  dataFormat: glue.DataFormat.JSON,
});

// with an explicit KMS key
new glue.S3Table(this, 'MyTableWithKey', {
  clientSideEncryption: glue.TableClientSideEncryption.kms(new kms.Key(this, 'MyKey')),
  // ...
  database: myDatabase,
  columns: [{
    name: 'col1',
    type: glue.Schema.STRING,
  }],
  dataFormat: glue.DataFormat.JSON,
});
```

To store the table's data in an existing bucket, use `glue.S3TableStorage.fromBucket(bucket)`. CDK does not manage that bucket's server-side encryption, so an encryption choice can never be paired with a provided bucket — but client-side encryption still applies.

#### Marking table data as encrypted

Both `S3Table` and `ExternalTable` set the `has_encrypted_data` table parameter, which
Athena reads when querying client-side (`CSE-KMS`) encrypted datasets. It defaults to `true`.
Set `hasEncryptedData` to `false` when the underlying data is not encrypted:

```ts
declare const myDatabase: glue.Database;
new glue.S3Table(this, 'MyTable', {
  hasEncryptedData: false,
  database: myDatabase,
  columns: [{
    name: 'col1',
    type: glue.Schema.STRING,
  }],
  dataFormat: glue.DataFormat.JSON,
});
```

Do not set `has_encrypted_data` through the free-form `parameters` map as well - a value
there that conflicts with `hasEncryptedData` is rejected at synthesis time.

### Types

A table's schema is a collection of columns, each of which have a `name` and a `type`. Types are recursive structures, consisting of primitive and complex types:

```ts
declare const myDatabase: glue.Database;
new glue.S3Table(this, 'MyTable', {
  columns: [{
    name: 'primitive_column',
    type: glue.Schema.STRING,
  }, {
    name: 'array_column',
    type: glue.Schema.array(glue.Schema.INTEGER),
    comment: 'array<integer>',
  }, {
    name: 'map_column',
    type: glue.Schema.map(
      glue.Schema.STRING,
      glue.Schema.TIMESTAMP),
    comment: 'map<string,timestamp>',
  }, {
    name: 'struct_column',
    type: glue.Schema.struct([{
      name: 'nested_column',
      type: glue.Schema.DATE,
      comment: 'nested comment',
    }]),
    comment: "struct<nested_column:date COMMENT 'nested comment'>",
  }],
  // ...
  database: myDatabase,
  dataFormat: glue.DataFormat.JSON,
});
```

For a type the `Schema` factories don't model, use `glue.Schema.custom('...')`, which takes the raw Glue input string.

### Public FAQ

#### What are we launching today?

We’re launching new features to an AWS CDK Glue L2 Construct to provide
best-practice defaults and convenience methods to create Glue Jobs, Connections,
Triggers, Workflows, and the underlying permissions and configuration.

#### Why should I use this Construct?

Developers should use this Construct to reduce the amount of boilerplate
code and complexity each individual has to navigate, and make it easier to
create best-practice Glue resources.

#### What’s not in scope?

Glue Crawlers and other resources that are now managed by the AWS LakeFormation
team are not in scope for this effort. Developers should use existing methods
to create these resources, and the new Glue L2 construct assumes they already
exist as inputs. While best practice is for application and infrastructure code
to be as close as possible for teams using fully-implemented DevOps mechanisms,
in practice these ETL scripts are likely managed by a data science team who
know Python or Scala and don’t necessarily own or manage their own
infrastructure deployments. We want to meet developers where they are, and not
assume that all of the code resides in the same repository, Developers can
automate this themselves via the CDK, however, if they do own both.

Validating Glue version and feature use per AWS region at synth time is also
not in scope. AWS’ intention is for all features to eventually be propagated to
all Global regions, so the complexity involved in creating and updating region-
specific configuration to match shifting feature sets does not out-weigh the
likelihood that a developer will use this construct to deploy resources to a
region without a particular new feature to a region that doesn’t yet support
it without researching or manually attempting to use that feature before
developing it via IaC. The developer will, of course, still get feedback from
the underlying Glue APIs as CloudFormation deploys the resources similar to the
current CDK L1 Glue experience.

## Notes

- Source: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_glue-readme.html (module README in the jsii assembly of the npm package aws-cdk-lib 2.278.0, tarball SHA-256 a4617464cad788ebbbd58fcdc856f4391c28494d985ad6bad18dc7c501f3f6ec; https://github.com/aws/aws-cdk tag v2.278.0; retrieved 2026-12-02)
- Part 2 of 2 of https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_glue-readme.html
- Mechanical change: heading levels are shifted under the template sections; `*` list markers are written as `-` (MD004); consecutive blank lines outside code blocks are collapsed to one (MD012); part 2 holds the source lines 1269-1483 (from "Data Quality Ruleset" to the end); the wording is unchanged.
- L1 constructs: the Cfn* classes of this module are generated one-to-one from CloudFormation resource types: CfnBlueprint ↔ AWS::Glue::Blueprint, CfnCatalog ↔ AWS::Glue::Catalog, CfnClassifier ↔ AWS::Glue::Classifier, CfnConnection ↔ AWS::Glue::Connection, CfnConnectionType ↔ AWS::Glue::ConnectionType, CfnCrawler ↔ AWS::Glue::Crawler, CfnCustomEntityType ↔ AWS::Glue::CustomEntityType, CfnDataCatalogEncryptionSettings ↔ AWS::Glue::DataCatalogEncryptionSettings, CfnDataQualityRuleset ↔ AWS::Glue::DataQualityRuleset, CfnDatabase ↔ AWS::Glue::Database, CfnDevEndpoint ↔ AWS::Glue::DevEndpoint, CfnIdentityCenterConfiguration ↔ AWS::Glue::IdentityCenterConfiguration, CfnIntegration ↔ AWS::Glue::Integration, CfnIntegrationResourceProperty ↔ AWS::Glue::IntegrationResourceProperty, CfnJob ↔ AWS::Glue::Job, CfnMLTransform ↔ AWS::Glue::MLTransform, CfnPartition ↔ AWS::Glue::Partition, CfnRegistry ↔ AWS::Glue::Registry, CfnSchema ↔ AWS::Glue::Schema, CfnSchemaVersion ↔ AWS::Glue::SchemaVersion, CfnSchemaVersionMetadata ↔ AWS::Glue::SchemaVersionMetadata, CfnSecurityConfiguration ↔ AWS::Glue::SecurityConfiguration, CfnSession ↔ AWS::Glue::Session, CfnTable ↔ AWS::Glue::Table, CfnTableOptimizer ↔ AWS::Glue::TableOptimizer, CfnTrigger ↔ AWS::Glue::Trigger, CfnUsageProfile ↔ AWS::Glue::UsageProfile, CfnUserDefinedFunction ↔ AWS::Glue::UserDefinedFunction, CfnWorkflow ↔ AWS::Glue::Workflow
- Corrected from the official docs: the official S3 server-side and client-side encryption examples create two `glue.S3Table` constructs with the same construct ID `'MyTable'` in one scope, which fails at synthesis with a duplicate ID error. The second table in each example uses the ID `'MyTableWithKey'`.
- Distance: Amazon Glue Data Catalog and ETL jobs correspond to the Google Cloud skills gcp-knowledge-catalog and gcp-data-pipelines; Amazon S3 and Lambda are the aws-s3 and aws-lambda skills. CDK is the AWS tool that synthesizes CloudFormation templates; Google Cloud IaC (Terraform / Infrastructure Manager) is the gcp-iac skill and CloudFormation template syntax is the aws-cloudformation skill.

## Related

- [construct-library](./README.md)
- [AWS Glue Construct Library (part 1 of 2)](./aws-glue-1.md)
- [The CloudFormation layer (L1 constructs)](../developing-cdk-applications/cfn-layer.md)
