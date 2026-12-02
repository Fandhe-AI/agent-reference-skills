---
source: https://docs.aws.amazon.com/cdk/v2/guide/work-with.html
---

# Working with the AWS CDK library

## Signature / Usage

Import and use the AWS Cloud Development Kit (AWS CDK) library to define your AWS Cloud infrastructure with a [supported programming language](https://docs.aws.amazon.com/cdk/v2/guide/languages.html).

### Import the AWS CDK Library

The [AWS CDK Library](https://docs.aws.amazon.com/cdk/v2/guide/libraries.html) is often referred to by its TypeScript package name of `aws-cdk-lib`. The actual package name varies by language. The following is an example of how to install and import the CDK Library:

**Example**  

|  |  | 
| --- |--- |
|  **Install**  |  `npm install aws-cdk-lib`  | 
|  **Import**  |  `import * as cdk from 'aws-cdk-lib';`  | 

|  |  | 
| --- |--- |
|  **Install**  |  `npm install aws-cdk-lib`  | 
|  **Import**  |  `const cdk = require('aws-cdk-lib');`  | 

|  |  | 
| --- |--- |
|  **Install**  |  `python -m pip install aws-cdk-lib`  | 
|  **Import**  |  `import aws_cdk as cdk`  | 

The `construct` base class and supporting code is in the `constructs` library. Experimental constructs, where the API is still undergoing refinement, are distributed as separate modules.

### Using the AWS CDK API Reference

Use the [AWS CDK API reference](https://docs.aws.amazon.com/cdk/v2/guide/libraries.html#libraries-reference) as you develop with the AWS CDK.

Each module’s reference material is broken into the following sections.
- *Overview*: Introductory material you’ll need to know to work with the service in the AWS CDK, including concepts and examples.
- *Constructs*: Library classes that represent one or more concrete AWS resources. These are the "curated" (L2) resources or patterns (L3 resources) that provide a high-level interface with sane defaults.
- *Classes*: Non-construct classes that provide functionality used by constructs in the module.
- *Structs*: Data structures (attribute bundles) that define the structure of composite values such as properties (the `props` argument of constructs) and options.
- *Interfaces*: Interfaces, whose names all begin with "I", define the absolute minimum functionality for the corresponding construct or other class. The CDK uses construct interfaces to represent AWS resources that are defined outside your AWS CDK app and referenced by methods such as `Bucket.fromBucketArn()`.
- *Enums*: Collections of named values for use in specifying certain construct parameters. Using an enumerated value allows the CDK to check these values for validity during synthesis.
- *CloudFormation Resources*: These L1 constructs, whose names begin with "Cfn", represent exactly the resources defined in the CloudFormation specification. They are automatically generated from that specification with each CDK release. Each L2 or L3 construct encapsulates one or more CloudFormation resources.
- *CloudFormation Property Types*: The collection of named values that define the properties for each CloudFormation Resource.

### Interfaces compared with construct classes

The AWS CDK uses interfaces in a specific way that may not be obvious even if you are familiar with interfaces as a programming concept.

The AWS CDK supports using resources defined outside CDK applications using methods such as `Bucket.fromBucketArn()`. External resources cannot be modified and may not have all the functionality available with resources defined in your CDK app using e.g. the `Bucket` class. Interfaces, then, represent the bare minimum functionality available in the CDK for a given AWS resource type, *including external resources*.

When instantiating resources in your CDK app, then, you should always use concrete classes such as `Bucket`. When specifying the type of an argument you are accepting in one of your own constructs, use the interface type such as `IBucket` if you are prepared to deal with external resources (that is, you won’t need to change them). If you require a CDK-defined construct, specify the most general type you can use.

Some interfaces are minimum versions of properties or options bundles associated with specific classes, rather than constructs. Such interfaces can be useful when subclassing to accept arguments that you’ll pass on to your parent class. If you require one or more additional properties, you’ll want to implement or derive from this interface, or from a more specific type.

> [!NOTE]
> Some programming languages supported by the AWS CDK don’t have an interface feature. In these languages, interfaces are just ordinary classes. You can identify them by their names, which follow the pattern of an initial "I" followed by the name of some other construct (e.g. `IBucket`). The same rules apply.

### Managing dependencies

Dependencies for your AWS CDK app or library are managed using package management tools. These tools are commonly used with the programming languages.

Typically, the AWS CDK supports the language’s standard or official package management tool if there is one. Otherwise, the AWS CDK will support the language’s most popular or widely supported one. You may also be able to use other tools, especially if they work with the supported tools. However, official support for other tools is limited.

The AWS CDK supports the following package managers:

| Language | Supported package management tool | 
| --- | --- | 
| TypeScript/JavaScript | NPM (Node Package Manager) or Yarn | 
| Python | PIP (Package Installer for Python) | 

When you create a new project using the AWS CDK CLI `cdk init` command, dependencies for the CDK core libraries and stable constructs are automatically specified.

For more information on managing dependencies for supported programming languages, see the following:
- [Managing dependencies in TypeScript](https://docs.aws.amazon.com/cdk/v2/guide/work-with-cdk-typescript.html#work-with-cdk-typescript-dependencies).
- [Managing dependencies in JavaScript](https://docs.aws.amazon.com/cdk/v2/guide/work-with-cdk-javascript.html#work-with-cdk-javascript-dependencies).
- [Managing dependencies in Python](https://docs.aws.amazon.com/cdk/v2/guide/work-with-cdk-python.html#work-with-cdk-python-dependencies).

### Comparing AWS CDK in TypeScript with other languages

TypeScript was the first language supported for developing AWS CDK applications. Therefore, a substantial amount of example CDK code is written in TypeScript. If you are developing in another language, it might be useful to compare how AWS CDK code is implemented in TypeScript compared to your language of choice. This can help you use the examples throughout documentation.

### Importing a module

**Example**  
TypeScript supports importing either an entire namespace, or individual objects from a namespace. Each namespace includes constructs and other classes for use with a given AWS service.  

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
Like TypeScript, Python supports namespaced module imports and selective imports. Namespaces in Python look like **aws\_cdk.** *xxx*, where *xxx* represents an AWS service name, such as **s3** for Amazon S3. (Amazon S3 is used in these examples).  

```python
# Import main CDK library as cdk
import aws_cdk as cdk

# Selective import of specific core classes
from aws_cdk import Stack, App

# Import entire module as s3 into current namespace
import aws_cdk.aws_s3 as s3

# s3 can now be used to access classes it contains
bucket = s3.Bucket(...)

# Selective import of s3.Bucket into current namespace
from aws_cdk.aws_s3 import Bucket

# Bucket can now be used to instantiate a bucket
bucket = Bucket(...)
```

### Instantiating a construct

 AWS CDK construct classes have the same name in all supported languages. Most languages use the `new` keyword to instantiate a class (Python and Go do not). Also, in most languages, the keyword `this` refers to the current instance. (Python uses `self` by convention.) You should pass a reference to the current instance as the `scope` parameter to every construct you create.

The third argument to an AWS CDK construct is `props`, an object containing attributes needed to build the construct. This argument may be optional, but when it is required, the supported languages handle it in idiomatic ways. The names of the attributes are also adapted to the language’s standard naming patterns.

**Example**  

```javascript
// Instantiate default Bucket
const bucket = new s3.Bucket(this, 'amzn-s3-demo-bucket');

// Instantiate Bucket with bucketName and versioned properties
const bucket = new s3.Bucket(this, 'amzn-s3-demo-bucket', {
  bucketName: 'amzn-s3-demo-bucket',
   versioned: true,
});

// Instantiate Bucket with websiteRedirect, which has its own sub-properties
const bucket = new s3.Bucket(this, 'amzn-s3-demo-bucket', {
  websiteRedirect: {host: 'aws.amazon.com'}});
```
Python doesn’t use a `new` keyword when instantiating a class. The properties argument is represented using keyword arguments, and the arguments are named using `snake_case`.  
If a props value is itself a bundle of attributes, it is represented by a class named after the property, which accepts keyword arguments for the subproperties.  
In Python, the current instance is passed to methods as the first argument, which is named `self` by convention.  

```python
# Instantiate default Bucket
bucket = s3.Bucket(self, "amzn-s3-demo-bucket")

# Instantiate Bucket with bucket_name and versioned properties
bucket = s3.Bucket(self, "amzn-s3-demo-bucket", bucket_name="amzn-s3-demo-bucket", versioned=True)

# Instantiate Bucket with website_redirect, which has its own sub-properties
bucket = s3.Bucket(self, "amzn-s3-demo-bucket", website_redirect=s3.RedirectTarget(
            host_name="aws.amazon.com"))
```

### Accessing members

It is common to refer to attributes or properties of constructs and other AWS CDK classes and use these values as, for example, inputs to build other constructs. The naming differences described previously for methods apply here also. Furthermore, in Java, it is not possible to access members directly. Instead, a getter method is provided.

**Example**  
Names are `camelCase`.  

```javascript
bucket.bucketArn
```
Names are `snake_case`.  

```python
bucket.bucket_arn
```

### Enum constants

Enum constants are scoped to a class, and have uppercase names with underscores in all languages (sometimes referred to as `SCREAMING_SNAKE_CASE`). Since class names also use the same casing in all supported languages except Go, qualified enum names are also the same in these languages.

```javascript
s3.BucketEncryption.KMS_MANAGED
```

### Object interfaces

The AWS CDK uses TypeScript object interfaces to indicate that a class implements an expected set of methods and properties. You can recognize an object interface because its name starts with `I`. A concrete class indicates the interfaces that it implements by using the `implements` keyword.

**Example**  
JavaScript doesn’t have an interface feature. You can ignore the `implements` keyword and the class names following it.

```javascript
import { IAspect } from 'aws-cdk-lib';
import { IConstruct } from 'constructs';

class MyAspect implements IAspect {
  public visit(node: IConstruct) {
    console.log('Visited', node.node.path);
  }
}
```
Python doesn’t have an interface feature. However, for the AWS CDK you can indicate interface implementation by decorating your class with `@jsii.implements(interface)`.  

```python
from aws_cdk import IAspect
from constructs import IConstruct
import jsii

@jsii.implements(IAspect)
class MyAspect():
  def visit(self, node: IConstruct) -> None:
    print("Visited", node.node.path)
```

Go structs do not need to explicitly declare which interfaces they implement. The Go compiler determines implementation based on the methods and properties available on the structure. For example, in the following code, `MyAspect` implements the `IAspect` interface because it provides a `Visit` method that takes a construct.  

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/work-with.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/work-with.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)
- Dropped languages: csharp, go, java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- The Markdown twin flattened the language tabs of several examples into consecutive unlabeled blocks. The Java, C# and Go blocks, the prose written for those languages and their rows and links in the package-manager list were omitted; the remaining prose and code are verbatim.
- The "Import the AWS CDK Library" example was flattened into six unlabeled install / import tables. The first three (`npm install aws-cdk-lib` with `import * as cdk`, `npm install aws-cdk-lib` with `require`, and `python -m pip install aws-cdk-lib`) are kept; the `pom.xml`, `dotnet add package` and `go get` tables were omitted as language tabs.
- Corrected from the official docs: `IConstruct` is exported by the `constructs` package (not `aws-cdk-lib` / `aws_cdk`); the Python module is `aws_cdk.aws_s3` (not `aws_cdk.s3`); `versioned=True` uses the Python boolean; the `website_redirect` property takes `s3.RedirectTarget(host_name=...)` (there is no `s3.WebsiteRedirect`).
- Corrected from the official docs: the JavaScript / TypeScript examples instantiate constructs with `new` (`new s3.Bucket(...)`, `new Bucket(...)`); the source omits it.

## Related

- [getting-started](./README.md)
- [work-with-cdk-typescript](./work-with-cdk-typescript.md)
- [work-with-cdk-javascript](./work-with-cdk-javascript.md)
- [work-with-cdk-python](./work-with-cdk-python.md)
- [work-with-cdk-go](./work-with-cdk-go.md)
- [Getting started with the AWS CDK](../overview/getting-started.md)
