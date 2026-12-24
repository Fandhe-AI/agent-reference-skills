---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-using-build-typescript.html
---

# Building Node.js Lambda Event Functions with esbuild in AWS SAM

## Signature / Usage

To build and package Node.js AWS Lambda Event Functions, you can use the AWS SAM CLI with the esbuild JavaScript bundler. The esbuild bundler supports Lambda functions that you write in TypeScript.

To build a Node.js Lambda function with esbuild, add a `Metadata` object to your `AWS::Serverless::Function` resource and specify `esbuild` for the `BuildMethod`. When you run the **sam build** command, AWS SAM uses esbuild to bundle your Lambda function code.

You can also bundle an `AWS::Serverless::WebFunction` with esbuild. Its `EntryPoint` file is the entry point, and the built template points `EntryPoint` at the bundled file. For more information, see [Building and deploying Lambda Web Functions](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-deploy.html#deploying-webfunctions).

### Metadata properties

The `Metadata` object supports the following properties for esbuild.

#### BuildMethod

Specifies the bundler for your application. The only supported value is `esbuild`.

#### BuildProperties

Specifies the build properties for your Lambda function code.

The `BuildProperties` object supports the following properties for esbuild. All of the properties are optional. By default, AWS SAM uses your Lambda function handler for the entry point.

**EntryPoints**

Specifies entry points for your application.

**External**

Specifies the list of packages to omit from the build. For more information, see [External](https://esbuild.github.io/api/#external) in the *esbuild website*.

**Format**

Specifies the output format of the generated JavaScript files in your application. For more information, see [Format](https://esbuild.github.io/api/#format) in the *esbuild website*.

**Loader**

Specifies the list of configurations for loading data for a given file type.

**MainFields**

Specifies which `package.json` fields to try to import when resolving a package. The default value is `main,module`.

**Minify**

Specifies whether to minify the bundled output code. The default value is `true`.

**OutExtension**

Customize the file extension of the files that esbuild generates. For more information, see [Out extension](https://esbuild.github.io/api/#out-extension) in the *esbuild website*.

**Sourcemap**

Specifies whether the bundler produces a source map file. The default value is `false`.

When set to `true`, `NODE_OPTIONS: --enable-source-maps` is appended to the Lambda function's environment variables, and a source map is generated and included in the function.

Alternatively, when `NODE_OPTIONS: --enable-source-maps` is included in the function's environment variables, `Sourcemap` is automatically set to `true`.

When conflicting, `Sourcemap: false` takes precedence over `NODE_OPTIONS: --enable-source-maps`.

By default, Lambda encrypts all environment variables at rest with AWS Key Management Service (AWS KMS). When using source maps, for the deployment to succeed, your function's execution role must have permission to perform the `kms:Encrypt` action.

**SourcesContent**

Specifies whether to include your source code in your source map file. Configure this property when `Sourcemap` is set to `'true'`.
- Specify `SourcesContent: 'true'` to include all source code.
- Specify `SourcesContent: 'false'` to exclude all source code. This results in smaller source maps file sizes, which is useful in production by reducing start-up times. However, source code won't be available in the debugger.

The default value is `SourcesContent: true`.

For more information, see [Sources content](https://esbuild.github.io/api/#sources-content) in the *esbuild website*.

**Target**

Specifies the target ECMAScript version. The default value is `es2020`.

### TypeScript Lambda Event Function example

The following example AWS SAM template snippet uses esbuild to create a Node.js Lambda function from TypeScript code in `hello-world/app.ts`.

Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
Resources:
  HelloWorldFunction:
    Type: AWS::Serverless::Function
    Properties:
      CodeUri: hello-world/
      Handler: app.handler
      Runtime: nodejs20.x
      Architectures:
        - x86_64
      Events:
        HelloWorld:
          Type: Api
          Properties:
            Path: /hello
            Method: get
      Environment:
        Variables:
          NODE_OPTIONS: --enable-source-maps
    Metadata:
      BuildMethod: esbuild
      BuildProperties:
        Format: esm
        Minify: false
        OutExtension:
          - .js=.mjs
        Target: "es2020"
        Sourcemap: true
        EntryPoints:
          - app.ts
        External:
          - "<package-to-exclude>"
```

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-using-build-typescript.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-using-build-typescript.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; text after a line break made with trailing spaces starts a new paragraph; links are written as absolute URLs of the official pages; non-breaking spaces are written as spaces; trailing spaces in the code are removed; the wording is unchanged.
- Adapted from the official docs: the source Markdown twin wraps 1 placeholder value in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.
- Corrected from the official docs: the source writes `AWS:Serverless::Function` in the second paragraph; https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-using-build-typescript.html (retrieved 2026-12-24) shows `AWS::Serverless::Function` in the example.
- Deprecated: https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html (retrieved 2026-12-24) states "| Node.js 20 |  nodejs20.x  | Amazon Linux 2023 |  Apr 30, 2026  |  Jul 29, 2027  |  Aug 31, 2027  |" in its "Deprecated runtimes" table; `nodejs20.x` is used in the example on this page.

## Related

- [README](./README.md)
- [Building .NET Lambda Event Functions with Native AOT compilation in AWS SAM](./build-dotnet7.md)
- [Building Rust Lambda Event Functions with Cargo Lambda in AWS SAM](./building-rust.md)
