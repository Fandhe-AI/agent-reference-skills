---
source: https://docs.aws.amazon.com/cdk/v2/guide/node-versions.html
---

# Supported Node.js versions for the AWS CDK

## Signature / Usage

The AWS Cloud Development Kit (AWS CDK) runs on Node.js. This includes the AWS CDK CLI (`aws-cdk-cli`), AWS Construct Library (`aws-cdk-lib`), as well as broader ecosystem tools such as JSII, Projen, and CDK8s.

### Version support policy

The AWS CDK supports Node.js Long Term Support (LTS) versions. When a Node.js version reaches its community End-of-Life (EOL), the AWS CDK continues to support it for an additional 6 months before ending support.

After support ends, the AWS CDK team will no longer provide security patches, bug fixes, or compatibility updates for that Node.js version. Using the AWS CDK with an unsupported Node.js version may result in unexpected behavior, errors, or security vulnerabilities.

For upcoming Node.js release and EOL dates, see the [Node.js release schedule](https://github.com/nodejs/Release#release-schedule).

Snippet taken from https://docs.aws.amazon.com/cdk/v2/guide/versioning.html

```
Cloud assembly schema version mismatch: Maximum schema version supported is 3.0.0, but found 4.0.0.
    Please upgrade your CLI in order to interact with this app.
```

## Options / Props

### Supported Node.js versions

The following table lists Node.js versions currently supported by the AWS CDK.

| Node.js version | Node.js EOL date | CDK support end date |
| --- | --- | --- |
| 24.x | 2028-04-30 | 2028-10-30 |
| 22.x | 2027-04-30 | 2027-10-30 |
| 20.x | 2026-04-30 | 2026-10-30 |

### Node.js versions no longer supported

The following Node.js versions are no longer supported by the AWS CDK.

| Node.js version | Node.js EOL date | CDK support ended |
| --- | --- | --- |
| 18.x | 2025-05-30 | 2025-11-30 |
| 16.x | 2023-09-11 | 2025-05-30 |
| 14.x | 2023-04-30 | 2025-05-30 |

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/node-versions.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/node-versions.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)
- Snippet taken from https://docs.aws.amazon.com/cdk/v2/guide/versioning.html (retrieved 2026-12-02): the source page has no code, so the version-compatibility error message from the "AWS CDK versioning and stability" page (see `../overview/versioning.md`) is shown here as an example of what a version mismatch between CDK components looks like.
- Source inconsistency: the table above lists 20.x as supported, but the `prerequisites` page (https://docs.aws.amazon.com/cdk/v2/guide/prerequisites.html, retrieved 2026-12-02) states that all AWS CDK developers require Node.js 22.x or later. Both texts are kept as published; see `../getting-started/prerequisites.md`.
- Caution: the 20.x row gives a CDK support end date of 2026-10-30, which is earlier than the retrieval date 2026-12-02, yet the row is in the "currently supported" table as published. Prefer 22.x or later.
- This topic is kept as its own page instead of being merged into the versioning page, because that page is in the `overview` category (outside this part of the guide).

## Related

- [versioning-and-stability](./README.md)
- [AWS CDK versioning and stability](../overview/versioning.md)
- [AWS CDK prerequisites](../getting-started/prerequisites.md)
