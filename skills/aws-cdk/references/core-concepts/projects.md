---
source: https://docs.aws.amazon.com/cdk/v2/guide/projects.html
---

# AWS CDK projects

## Signature / Usage

An AWS Cloud Development Kit (AWS CDK) project represents the files and folders that contain your CDK code. Contents will vary based on your programming language.

You can create your AWS CDK project manually or with the AWS CDK Command Line Interface (AWS CDK CLI) `cdk init` command. In this topic, we will refer to the project structure and naming conventions of files and folders created by the AWS CDK CLI. You can customize and organize your CDK projects to fit your needs.

> [!NOTE]
> Project structure created by the AWS CDK CLI may vary across versions over time.

### Universal files and folders

 `.git`   
If you have `git` installed, the AWS CDK CLI automatically initializes a Git repository for your project. The `.git` directory contains information about the repository.

 `.gitignore`   
Text file used by Git to specify files and folders to ignore.

 `README.md`   
Text file that provides you with basic guidance and important information for managing your AWS CDK project. Modify this file as necessary to document important information regarding your CDK project.

 `cdk.json`   
Configuration file for the AWS CDK. This file provides instruction to the AWS CDK CLI regarding how to run your app.

### Language-specific files and folders

The following files and folders are unique to each supported programming language.

**Example**  
The following is an example project created in the `my-cdk-ts-project` directory using the `cdk init --language typescript` command:  

```
my-cdk-ts-project
├── .git
├── .gitignore
├── .npmignore
├── README.md
├── bin
│   └── my-cdk-ts-project.ts
├── cdk.json
├── jest.config.js
├── lib
│   └── my-cdk-ts-project-stack.ts
├── node_modules
├── package-lock.json
├── package.json
├── test
│   └── my-cdk-ts-project.test.ts
└── tsconfig.json
```

 `.npmignore`   
File that specifies which files and folders to ignore when publishing a package to the `npm` registry. This file is similar to `.gitignore`, but is specific to `npm` packages.  
 `bin/my-cdk-ts-project.ts`   
The *application file* defines your CDK app. CDK projects can contain one or more application files. Application files are stored in the `bin` folder.  
The following is an example of a basic application file that defines a CDK app:  

```javascript
#!/usr/bin/env node
import 'source-map-support/register';
import * as cdk from 'aws-cdk-lib';
import { MyCdkTsProjectStack } from '../lib/my-cdk-ts-project-stack';

const app = new cdk.App();
new MyCdkTsProjectStack(app, 'MyCdkTsProjectStack');
```

 `jest.config.js`   
Configuration file for Jest. *Jest* is a popular JavaScript testing framework.  
 `lib/my-cdk-ts-project-stack.ts`   
The *stack file* defines your CDK stack. Within your stack, you define AWS resources and properties using constructs.  
The following is an example of a basic stack file that defines a CDK stack:  

```javascript
import * as cdk from 'aws-cdk-lib';
import { Construct } from 'constructs';

export class MyCdkTsProjectStack extends cdk.Stack {
 constructor(scope: Construct, id: string, props?: cdk.StackProps) {
  super(scope, id, props);

  // code that defines your resources and properties go here
 }
}
```

 `node_modules`   
Common folder in Node.js projects that contain dependencies for your project.  
 `package-lock.json`   
Metadata file that works with the `package.json` file to manage versions of dependencies.  
 `package.json`   
Metadata file that is commonly used in Node.js projects. This file contains information about your CDK project such as the project name, script definitions, dependencies, and other import project-level information.  
 `test/my-cdk-ts-project.test.ts`   
A test folder is created to organize tests for your CDK project. A sample test file is also created.  
You can write tests in TypeScript and use Jest to compile your TypeScript code before running tests.  
 `tsconfig.json`   
Configuration file used in TypeScript projects that specifies compiler options and project settings.
The following is an example project created in the `my-cdk-js-project` directory using the `cdk init --language javascript` command:  

```
my-cdk-js-project
├── .git
├── .gitignore
├── .npmignore
├── README.md
├── bin
│   └── my-cdk-js-project.js
├── cdk.json
├── jest.config.js
├── lib
│   └── my-cdk-js-project-stack.js
├── node_modules
├── package-lock.json
├── package.json
└── test
    └── my-cdk-js-project.test.js
```

 `.npmignore`   
File that specifies which files and folders to ignore when publishing a package to the `npm` registry. This file is similar to `.gitignore`, but is specific to `npm` packages.  
 `bin/my-cdk-js-project.js`   
The *application file* defines your CDK app. CDK projects can contain one or more application files. Application files are stored in the `bin` folder.  
The following is an example of a basic application file that defines a CDK app:  

```javascript
#!/usr/bin/env node

const cdk = require('aws-cdk-lib');
const { MyCdkJsProjectStack } = require('../lib/my-cdk-js-project-stack');

const app = new cdk.App();
new MyCdkJsProjectStack(app, 'MyCdkJsProjectStack');
```

 `jest.config.js`   
Configuration file for Jest. *Jest* is a popular JavaScript testing framework.  
 `lib/my-cdk-js-project-stack.js`   
The *stack file* defines your CDK stack. Within your stack, you define AWS resources and properties using constructs.  
The following is an example of a basic stack file that defines a CDK stack:  

```javascript
const { Stack, Duration } = require('aws-cdk-lib');

class MyCdkJsProjectStack extends Stack {
 constructor(scope, id, props) {
  super(scope, id, props);

  // code that defines your resources and properties go here
 }
}

module.exports = { MyCdkJsProjectStack }
```

 `node_modules`   
Common folder in Node.js projects that contain dependencies for your project.  
 `package-lock.json`   
Metadata file that works with the `package.json` file to manage versions of dependencies.  
 `package.json`   
Metadata file that is commonly used in Node.js projects. This file contains information about your CDK project such as the project name, script definitions, dependencies, and other import project-level information.  
 `test/my-cdk-js-project.test.js`   
A test folder is created to organize tests for your CDK project. A sample test file is also created.  
You can write tests in JavaScript and use Jest to compile your JavaScript code before running tests.
The following is an example project created in the `my-cdk-py-project` directory using the `cdk init --language python` command:  

```
my-cdk-py-project
├── .git
├── .gitignore
├── .venv
├── README.md
├── app.py
├── cdk.json
├── my_cdk_py_project
│   ├── __init__.py
│   └── my_cdk_py_project_stack.py
├── requirements-dev.txt
├── requirements.txt
├── source.bat
└── tests
    ├── __init__.py
    └── unit
```

 `.venv`   
The CDK CLI automatically creates a virtual environment for your project. The `.venv` directory refers to this virtual environment.  
 `app.py`   
The *application file* defines your CDK app. CDK projects can contain one or more application files.  
The following is an example of a basic application file that defines a CDK app:  

```python
#!/usr/bin/env python3
import os

import aws_cdk as cdk

from my_cdk_py_project.my_cdk_py_project_stack import MyCdkPyProjectStack

app = cdk.App()
MyCdkPyProjectStack(app, "MyCdkPyProjectStack")

app.synth()
```

 `my_cdk_py_project`   
Directory that contains your *stack files*. The CDK CLI creates the following here:  
- \_\_init\_\_.py – An empty Python package definition file.
- `my_cdk_py_project` – File that defines your CDK stack. You then define AWS resources and properties within the stack using constructs.
The following is an example of a stack file:  

```python
from aws_cdk import Stack

from constructs import Construct

class MyCdkPyProjectStack(Stack):
 def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
  super().__init__(scope, construct_id, **kwargs)

  # code that defines your resources and properties go here
```

 `requirements-dev.txt`   
File similar to `requirements.txt`, but used to manage dependencies specifically for development purposes rather than production.  
 `requirements.txt`   
Common file used in Python projects to specify and manage project dependencies.  
 `source.bat`   
Batch file for Windows that is used to set up the Python virtual environment.  
 `tests`   
Directory that contains tests for your CDK project.  
The following is an example of a unit test:  

```python
import aws_cdk as core
import aws_cdk.assertions as assertions

from my_cdk_py_project.my_cdk_py_project_stack import MyCdkPyProjectStack

def test_sqs_queue_created():
 app = core.App()
 stack = MyCdkPyProjectStack(app, "my-cdk-py-project")
 template = assertions.Template.from_stack(stack)

 template.has_resource_properties("AWS::SQS::Queue", {
  "VisibilityTimeout": 300
 })
```

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/projects.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/projects.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)
- Dropped languages: csharp, go, java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- The Markdown twin flattened some language tabs into consecutive unlabeled blocks. Only the blocks for JavaScript / TypeScript, Python and shell were kept; the Java, C# and Go blocks, their one-line labels and their one-line prose were omitted.
- The Java, C# and Go project trees, the file descriptions written only for those languages (`pom.xml`, `src/main`, `.csproj`, `go.mod`, etc.) and their code blocks were omitted.
- Mechanical change (MD037): spaces just inside emphasis markers (`* text*`, `** text**`) were removed; the wording is unchanged.

## Related

- [core-concepts](./README.md)
- [Supported programming languages for the AWS CDK](./languages.md)
- [The AWS CDK libraries](./libraries.md)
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
