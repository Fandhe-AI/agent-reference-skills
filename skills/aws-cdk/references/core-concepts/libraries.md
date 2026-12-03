---
source: https://docs.aws.amazon.com/cdk/v2/guide/libraries.html
---

# The AWS CDK libraries

## Signature / Usage

Learn about the core libraries that you will use with the AWS Cloud Development Kit (AWS CDK).

### The AWS CDK Library

The AWS CDK Library, also referred to as `aws-cdk-lib`, is the main library that you will use to develop applications with the AWS CDK. It is developed and maintained by AWS. This library contains base classes, such as [`App`](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.App.html) and [`Stack`](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.Stack.html). It also contains the libraries you will use to define your infrastructure through constructs.

### The AWS Construct Library

The AWS Construct Library is a part of the AWS CDK Library. It contains a collection of [constructs](https://docs.aws.amazon.com/cdk/v2/guide/constructs.html) that are developed and maintained by AWS. It is organized into various modules for each AWS service. Each module includes constructs that you can use to define your AWS resources and properties.

### The Constructs library

The Constructs library, commonly referred to as `constructs`, is a library for defining and composing cloud infrastructure components. It contains the core [`Construct`](https://docs.aws.amazon.com/cdk/api/v2/docs/constructs.Construct.html) class, which represents the construct building block. This class is the foundational base class of all constructs from the AWS Construct Library. The Constructs library is a separate general-purpose library that is used by other construct-based tools such as *CDK for Terraform* and *CDK for Kubernetes*.

### The AWS CDK API reference

The [AWS CDK API reference](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-construct-library.html) contains official reference documentation for the AWS CDK Library, including the AWS Construct Library and Constructs library. A version of the API reference is provided for each supported programming language.
- For AWS CDK Library (`aws-cdk-lib`) documentation, see [aws-cdk-lib module](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib-readme.html).
- Documentation for constructs in the AWS Construct Library are organized by AWS service in the following format: `aws-cdk-lib.<service>`. For example, construct documentation for Amazon Simple Storage Service (Amazon S3), can be found at [aws-cdk-lib.aws\_s3 module](https://docs.aws.amazon.com/cdk/api/v2/docs/aws-cdk-lib.aws_s3-readme.html).
- For Constructs library (constructs) documentation, see [constructs module](https://docs.aws.amazon.com/cdk/api/v2/docs/constructs-readme.html).

#### Contribute to the AWS CDK API reference

The AWS CDK is open-source and we welcome you to contribute. Community contributions positively impact and improve the AWS CDK. For instructions on contributing specifically to AWS CDK API reference documentation, see [Documentation](https://github.com/aws/aws-cdk/blob/main/CONTRIBUTING.md#documentation) in the *aws-cdk GitHub repository*.

Snippet taken from https://docs.aws.amazon.com/cdk/v2/guide/work-with.html

```javascript
// Import main CDK library as cdk
import * as cdk from 'aws-cdk-lib';   // ES6 import preferred in TS
const cdk = require('aws-cdk-lib');   // Node.js require() preferred in JS

// Import specific core CDK classes
import { Stack, App } from 'aws-cdk-lib';
const { Stack, App } = require('aws-cdk-lib');

// Import AWS S3 namespace as s3 into current namespace
import { aws_s3 as s3 } from 'aws-cdk-lib';   // TypeScript
const s3 = require('aws-cdk-lib/aws-s3');     // JavaScript

// Having imported cdk already as above, this is also valid
const s3 = cdk.aws_s3;

// Now use s3 to access the S3 types
const bucket = new s3.Bucket(...);

// Selective import of s3.Bucket
import { Bucket } from 'aws-cdk-lib/aws-s3';        // TypeScript
const { Bucket } = require('aws-cdk-lib/aws-s3');   // JavaScript

// Now use Bucket to instantiate an S3 bucket
const bucket = new Bucket(...);
```

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/libraries.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/libraries.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)
- Snippet taken from https://docs.aws.amazon.com/cdk/v2/guide/work-with.html (retrieved 2026-12-02): the page has no code, so the "Importing a module" example of the library guide (`getting-started/work-with.md`) is shown here to illustrate how the `aws-cdk-lib` library and its classes (`App`, `Stack`, the `aws_s3` namespace) are imported.
- Corrected from the official docs: `new` was added to the JavaScript `s3.Bucket(...)` and `Bucket(...)` instantiation examples.

## Related

- [core-concepts](./README.md)
- [Supported programming languages for the AWS CDK](./languages.md)
- [AWS CDK projects](./projects.md)
- [AWS CDK apps](./apps.md)
- [Introduction to AWS CDK stacks](./stacks.md)
- [Introduction to AWS CDK stages](./stages.md)
- [AWS CDK Constructs](./constructs.md)
- [Mixins](./mixins.md)
- [Facades](./facades.md)
- [Environments for the AWS CDK](./environments.md)
- [AWS CDK bootstrapping](./bootstrapping.md)
- [Resources and the AWS CDK](./resources.md)
- [Identifiers and the AWS CDK](./identifiers.md)
