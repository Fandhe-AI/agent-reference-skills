---
source: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.cloud_assembly_schema-readme.html
---

# Cloud Assembly Schema

## Signature / Usage

This module is part of the [AWS Cloud Development Kit](https://github.com/aws/aws-cdk) project.

### Cloud Assembly

The _Cloud Assembly_ is the output of the synthesis operation. It is produced as part of the
[`cdk synth`](https://github.com/aws/aws-cdk/tree/main/packages/aws-cdk#cdk-synthesize)
command, or the [`app.synth()`](https://github.com/aws/aws-cdk/blob/main/packages/@aws-cdk/core/lib/app.ts#L135) method invocation.

Its essentially a set of files and directories, one of which is the `manifest.json` file. It defines the set of instructions that are
needed in order to deploy the assembly directory.

> For example, when `cdk deploy` is executed, the CLI reads this file and performs its instructions:
>
> - Build container images.
> - Upload assets.
> - Deploy CloudFormation templates.

Therefore, the assembly is how the CDK class library and CDK CLI (or any other consumer) communicate. To ensure compatibility
between the assembly and its consumers, we treat the manifest file as a well defined, versioned schema.

### Schema

This module contains the typescript structs that comprise the `manifest.json` file, as well as the
generated [_json-schema_](https://github.com/cdklabs/cloud-assembly-schema/blob/main/schema/cloud-assembly.schema.json).

### Versioning

The schema version is specified my the major version of the package release. It follows semantic versioning, but with a small twist.

When we add instructions to the assembly, they are reflected in the manifest file and the _json-schema_ accordingly.
Every such instruction, is crucial for ensuring the correct deployment behavior. This means that to properly deploy a cloud assembly,
consumers must be aware of every such instruction modification.

For this reason, every change to the schema, even though it might not strictly break validation of the _json-schema_ format,
is considered `major` version bump. All changes that do not impact the schema are considered a `minor` version bump.

### How to consume

If you'd like to consume the [schema file](https://github.com/cdklabs/cloud-assembly-schema/blob/main/schema/cloud-assembly.schema.json) in order to do validations on `manifest.json` files,
simply download it from this repo and run it against standard _json-schema_ validators, such as [jsonschema](https://www.npmjs.com/package/jsonschema).

Consumers must take into account the `major` version of the schema they are consuming. They should reject cloud assemblies
with a `major` version that is higher than what they expect. While schema validation might pass on such assemblies, the deployment integrity
cannot be guaranteed because some instructions will be ignored.

> For example, if your consumer was built when the schema version was 2.0.0, you should reject deploying cloud assemblies with a
> manifest version of 3.0.0.

### Contributing

The source code for this file has been moved to CDKLabs.

See [Contribution Guide](https://github.com/cdklabs/cloud-assembly-schema/blob/main/CONTRIBUTING.md)

Snippet taken from https://docs.aws.amazon.com/cdk/v2/guide/toolkit-library-configure-ca.html

```typescript
import { Toolkit, StackSelectionStrategy } from '@aws-cdk/toolkit-lib';

// Create a toolkit instance
const toolkit = new Toolkit();

// Use an existing cloud assembly directory
const cloudAssemblySource = await toolkit.fromAssemblyDirectory("cdk.out");

// Deploy using the cloud assembly source
await toolkit.deploy(cloudAssemblySource, {
    stacks: {
      strategy: StackSelectionStrategy.PATTERN_MUST_MATCH,
      patterns: ['MyStack'],
    }
});
```

## Notes

- Source: https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.cloud_assembly_schema-readme.html (module README in the jsii assembly of the npm package aws-cdk-lib 2.278.0, tarball SHA-256 a4617464cad788ebbbd58fcdc856f4391c28494d985ad6bad18dc7c501f3f6ec; https://github.com/aws/aws-cdk tag v2.278.0; retrieved 2026-12-02)
- Mechanical change: heading levels are shifted under the template sections; `*` list markers are written as `-` (MD004); consecutive blank lines outside code blocks are collapsed to one (MD012); the first-level heading of the source is used as the page title; the wording is unchanged.
- Snippet taken from https://docs.aws.amazon.com/cdk/v2/guide/toolkit-library-configure-ca.html (retrieved 2026-12-02): the source README has no code; this example consumes a pre-synthesized cloud assembly directory (`cdk.out`, which contains `manifest.json`), the output that the schema describes.
- Corrected from the official docs: the source says "./schema/cloud-assembly.schema.json"; that path is relative to the aws-cdk-lib source tree and does not resolve inside this skill, so the two links point to https://github.com/cdklabs/cloud-assembly-schema/blob/main/schema/cloud-assembly.schema.json instead. The source says the schema's source code has moved to CDKLabs, and that repository has the `schema/cloud-assembly.schema.json` file on its main branch (checked 2026-12-06). No release tag matching the `@aws-cdk/cloud-assembly-schema` 55.x dependency of aws-cdk-lib 2.278.0 was found in the repository, so the link follows its main branch and may describe a newer schema version than the one in aws-cdk-lib 2.278.0.
- Distance: CDK is the AWS tool that synthesizes CloudFormation templates; Google Cloud IaC (Terraform / Infrastructure Manager) is the gcp-iac skill and CloudFormation template syntax is the aws-cloudformation skill.
- Corrected from the snippet source: the `stacks` option of `Toolkit.deploy` takes a `StackSelector` object (`strategy` and `patterns`), not a string array; the example uses `StackSelectionStrategy.PATTERN_MUST_MATCH` as in the cdk-toolkit-library skill page `toolkit-library-configure-ca.md`.

## Related

- [construct-library](./README.md)
- [Toolkit library: configure a cloud assembly source](../cdk-toolkit-library/toolkit-library-configure-ca.md)
- [cdk synth](../aws-cdk-cli-command-reference/ref-cli-cmd-synth.md)
- [Configure and perform CDK stack synthesis](../deploying-cdk-applications/configure-synth.md)
