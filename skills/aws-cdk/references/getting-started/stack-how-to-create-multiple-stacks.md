---
source: https://docs.aws.amazon.com/cdk/v2/guide/stack-how-to-create-multiple-stacks.html
---

# Example: Create a CDK app with multiple stacks

## Signature / Usage

You can create an AWS Cloud Development Kit (AWS CDK) application containing multiple [stacks](https://docs.aws.amazon.com/cdk/v2/guide/stacks.html). When you deploy the AWS CDK app, each stack becomes its own AWS CloudFormation template. You can also synthesize and deploy each stack individually using the AWS CDK CLI `cdk deploy` command.

In this example, we cover the following:
- How to extend the `Stack` class to accept new properties or arguments.
- How to use properties to determine which resources the stack contains and their configuration.
- How to instantiate multiple stacks from this class.

The example in this topic uses a Boolean property, named `encryptBucket` (Python: `encrypt_bucket`). It indicates whether an Amazon S3 bucket should be encrypted with an AWS KMS key. If so, the stack enables encryption using a key managed by AWS Key Management Service (AWS KMS). The app creates two instances of this stack, one with SSE-KMS encryption and one with the S3 default encryption.

### Prerequisites

This example assumes that all [getting started](https://docs.aws.amazon.com/cdk/v2/guide/getting-started.html) steps have been completed.

### Create a CDK project

First, we create a CDK project using the CDK CLI:

**Example**  

```
mkdir multistack
cd multistack
cdk init --language=typescript
```

```
mkdir multistack
cd multistack
cdk init --language=javascript
```

```
mkdir multistack
cd multistack
cdk init --language=python
source .venv/bin/activate # On Windows, run `.venv\Scripts\activate.bat` (cmd) or `.venv\Scripts\Activate.ps1` (PowerShell) instead
pip install -r requirements.txt
```

### Add an optional parameter

The `props` argument of the `Stack` constructor fulfills the interface `StackProps`. In this example, we want the stack to accept an additional property to tell us whether to encrypt the Amazon S3 bucket. To do this, we create an interface or class that includes the property. This allows the compiler to make sure that the property has a Boolean value and enables auto-completion for it in your IDE.

We open our *stack file* in our IDE or editor and add the new interface, class, or argument. New lines are highlighted in bold:

**Example**  
File: `lib/multistack-stack.ts`   

```javascript
import * as cdk from 'aws-cdk-lib';
import { Construct } from 'constructs';

interface MultiStackProps extends cdk.StackProps {
  encryptBucket?: boolean;
}

export class MultistackStack extends cdk.Stack {
  constructor(scope: Construct, id: string, props?: MultiStackProps) {
    super(scope, id, props);

    // The code that defines our stack goes here
  }
}
```
File: `lib/multistack-stack.js`   
JavaScript doesn’t have an interface feature; we don’t need to add any code.  

```javascript
const cdk = require('aws-cdk-lib');

class MultistackStack extends cdk.Stack {
  constructor(scope, id, props) {
    super(scope, id, props);

    // The code that defines our stack goes here
  }
}

module.exports = { MultistackStack }
```
File: `multistack/multistack_stack.py`   
Python does not have an interface feature, so we’ll extend our stack to accept the new property by adding a keyword argument.  

```python
import aws_cdk as cdk
from constructs import Construct

class MultistackStack(cdk.Stack):

    # The Stack class doesn't know about our encrypt_bucket parameter,
    # so accept it separately and pass along any other keyword arguments.
    def __init__(self, scope: Construct, id: str, *, encrypt_bucket=False,
                 **kwargs) -> None:
        super().__init__(scope, id, **kwargs)

        # The code that defines our stack goes here
```

The new property is optional. If `encryptBucket` (Python: `encrypt_bucket`) is not present, its value is `undefined`, or the local equivalent. The bucket will use the default S3 server-side encryption (SSE-S3) rather than SSE-KMS.

### Define the stack class

Next, we define our stack class, using our new property. New code is highlighted in bold:

**Example**  
File: `lib/multistack-stack.ts`   

```javascript
import * as cdk from 'aws-cdk-lib';
import { Construct } from 'constructs';
import * as s3 from 'aws-cdk-lib/aws-s3';

interface MultistackProps extends cdk.StackProps {
  encryptBucket?: boolean;
}

export class MultistackStack extends cdk.Stack {
  constructor(scope: Construct, id: string, props?: MultistackProps) {
    super(scope, id, props);

    // Add a Boolean property "encryptBucket" to the stack constructor.
    // If true, creates a bucket encrypted with SSE-KMS. Otherwise, the S3 default encryption (SSE-S3) applies.
    // Encrypted bucket uses KMS-managed keys (SSE-KMS).
    if (props && props.encryptBucket) {
      new s3.Bucket(this, "MyGroovyBucket", {
        encryption: s3.BucketEncryption.KMS_MANAGED,
        removalPolicy: cdk.RemovalPolicy.DESTROY
      });
    } else {
      new s3.Bucket(this, "MyGroovyBucket", {
        removalPolicy: cdk.RemovalPolicy.DESTROY});
    }
  }
}
```
File: `lib/multistack-stack.js`   

```javascript
const cdk = require('aws-cdk-lib');
const s3 = require('aws-cdk-lib/aws-s3');

class MultistackStack extends cdk.Stack {
  constructor(scope, id, props) {
    super(scope, id, props);

    // Add a Boolean property "encryptBucket" to the stack constructor.
    // If true, creates a bucket encrypted with SSE-KMS. Otherwise, the S3 default encryption (SSE-S3) applies.
    // Encrypted bucket uses KMS-managed keys (SSE-KMS).
    if ( props && props.encryptBucket) {
      new s3.Bucket(this, "MyGroovyBucket", {
        encryption: s3.BucketEncryption.KMS_MANAGED,
        removalPolicy: cdk.RemovalPolicy.DESTROY
      });
    } else {
      new s3.Bucket(this, "MyGroovyBucket", {
        removalPolicy: cdk.RemovalPolicy.DESTROY});
    }
  }
}

module.exports = { MultistackStack }
```
File: `multistack/multistack_stack.py`   

```python
import aws_cdk as cdk
from constructs import Construct
from aws_cdk import aws_s3 as s3

class MultistackStack(cdk.Stack):

    # The Stack class doesn't know about our encrypt_bucket parameter,
    # so accept it separately and pass along any other keyword arguments.
    def __init__(self, scope: Construct, id: str, *, encrypt_bucket=False,
                 **kwargs) -> None:
        super().__init__(scope, id, **kwargs)

        # Add a Boolean property "encryptBucket" to the stack constructor.
        # If true, creates a bucket encrypted with SSE-KMS. Otherwise, the S3 default encryption (SSE-S3) applies.
        # Encrypted bucket uses KMS-managed keys (SSE-KMS).
        if encrypt_bucket:
            s3.Bucket(self, "MyGroovyBucket",
                      encryption=s3.BucketEncryption.KMS_MANAGED,
                      removal_policy=cdk.RemovalPolicy.DESTROY)
        else:
            s3.Bucket(self, "MyGroovyBucket",
                     removal_policy=cdk.RemovalPolicy.DESTROY)
```

### Create two stack instances

In our *application file*, we add the code to instantiate two separate stacks. We delete the existing `MultistackStack` definition and define our two stacks. New code is highlight in bold:

**Example**  
File: `bin/multistack.ts`   

```javascript
#!/usr/bin/env node
import 'source-map-support/register';
import * as cdk from 'aws-cdk-lib';
import { MultistackStack } from '../lib/multistack-stack';

const app = new cdk.App();

new MultistackStack(app, "MyWestCdkStack", {
    env: {region: "us-west-1"},
    encryptBucket: false
});

new MultistackStack(app, "MyEastCdkStack", {
    env: {region: "us-east-1"},
    encryptBucket: true
});

app.synth();
```
File: `bin/multistack.js`   

```javascript
#!/usr/bin/env node
const cdk = require('aws-cdk-lib');
const { MultistackStack } = require('../lib/multistack-stack');

const app = new cdk.App();

new MultistackStack(app, "MyWestCdkStack", {
    env: {region: "us-west-1"},
    encryptBucket: false
});

new MultistackStack(app, "MyEastCdkStack", {
    env: {region: "us-east-1"},
    encryptBucket: true
});

app.synth();
```
File: `./app.py`   

```python
#!/usr/bin/env python3

import aws_cdk as cdk

from multistack.multistack_stack import MultistackStack

app = cdk.App()
MultistackStack(app, "MyWestCdkStack",
                env=cdk.Environment(region="us-west-1"),
                encrypt_bucket=False)

MultistackStack(app, "MyEastCdkStack",
                env=cdk.Environment(region="us-east-1"),
                encrypt_bucket=True)

app.synth()
```

This code uses the new `encryptBucket` (Python: `encrypt_bucket`) property on the `MultistackStack` class to instantiate the following:
- One stack with an encrypted Amazon S3 bucket in the `us-east-1` AWS Region.
- One stack with an Amazon S3 bucket that uses the S3 default encryption (SSE-S3) in the `us-west-1` AWS Region.

### Synthesize and deploy the stack

Next, we can deploy stacks from the app. First, we synthesize an AWS CloudFormation template for `MyEastCdkStack`. This is the stack in `us-east-1` with the encrypted Amazon S3 bucket.

```
$ cdk synth MyEastCdkStack
```

To deploy this stack to our AWS environment, we can issue one of the following commands. The first command uses our default AWS profile to obtain the credentials to deploy the stack. The second uses a profile that we specify. For `PROFILE_NAME`, we can substitute the name of an AWS CLI profile that contains appropriate credentials for deploying to the `us-east-1` AWS Region.

```
$ cdk deploy MyEastCdkStack
```

```
$ cdk deploy MyEastCdkStack --profile=<PROFILE_NAME>
```

### Clean up

To avoid charges for resources that we deployed, we destroy the stack using the following command:

```
cdk destroy MyEastCdkStack
```

The destroy operation fails if there is anything stored in the stack’s bucket. There shouldn’t be, since we only created the bucket. If we did put something in the bucket, we must delete the bucket contents before destroying the stack. We can use the AWS Management Console or the AWS CLI to delete the bucket contents.

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/stack-how-to-create-multiple-stacks.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/stack-how-to-create-multiple-stacks.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)
- Dropped languages: csharp, java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- The Markdown twin flattened some language tabs into consecutive unlabeled blocks. Only the blocks for JavaScript / TypeScript, Python and shell were kept; the Java, C# and Go blocks, their one-line labels ("Located in ...", "File: ...") and their one-line prose were omitted.
- Destructive: the example sets `RemovalPolicy.DESTROY` (`removal_policy=RemovalPolicy.DESTROY`) on the S3 bucket, so deleting the stack deletes the bucket, and `cdk destroy MyEastCdkStack` deletes the resources of that stack. Run them only in a test account.
- Corrected from the official docs: the JavaScript example requires `aws-cdk-lib` (the source says `aws-cdk-stack`, which is not a CDK package); the TypeScript import quotes the module (`'constructs'`). `encryptBucket: false` does not create an unencrypted bucket: Amazon S3 applies SSE-S3 to all new objects by default, so the example contrasts SSE-KMS with that default (the source calls the bucket "unencrypted").
- Corrected from the official docs: the Windows virtual environment path is `.venv\Scripts\...` (the source writes `.\venv\Scripts\activate`; `cdk init` creates `.venv`), with the cmd and PowerShell scripts shown separately.

## Related

- [getting-started](./README.md)
- [Getting started with the AWS CDK](../overview/getting-started.md)
