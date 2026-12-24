---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-layers.html
---

# Increase efficiency using Lambda layers with AWS SAM

## Signature / Usage

Using AWS SAM, you can include layers in your serverless applications. AWS Lambda layers allow you to extract code from a Lambda Event Function into a Lambda layer which can then be used across several Lambda functions. Doing this allows you to reduce the size of your deployment packages, separate core function logic from dependencies, and share dependencies across multiple functions. For more information about layers, see [Lambda layers](https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html) in the *AWS Lambda Developer Guide*.

This topic provides information about the following:
- Including layers in your application
- How layers are cached locally

For information about building custom layers, see [Building Lambda layers in AWS SAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/building-layers.html).

### Including layers in your application

To include layers in your application, use the `Layers` property of the [AWS::Serverless::Function](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-function.html) resource type.

Following is an example AWS SAM template with a Lambda function that includes a layer:

Adapted (not in the official docs): the runtime identifier is written in lowercase.

```
ServerlessFunction:
  Type: AWS::Serverless::Function
  Properties:
    CodeUri: .
    Handler: my_handler
    Runtime: python3.7
    Layers:
        - <LayerVersion ARN>
```

### How layers are cached locally

When you invoke your function using one of the `sam local` commands, the layers package of your function is downloaded and cached on your local host.

The following table shows the default cache directory locations for different operating systems.

| OS | Location |
| --- | --- |
| Windows 7 | `C:\Users\<user>\AppData\Roaming\AWS SAM` |
| Windows 8 | `C:\Users\<user>\AppData\Roaming\AWS SAM` |
| Windows 10 | `C:\Users\<user>\AppData\Roaming\AWS SAM` |
| macOS | `~/.aws-sam/layers-pkg` |
| Unix | `~/.aws-sam/layers-pkg` |

After the package is cached, the AWS SAM CLI overlays the layers onto a Docker image that's used to invoke your function. The AWS SAM CLI generates the names of the images it builds, as well as the LayerVersions that are held in the cache. You can find more details about the schema in the following sections.

To inspect the overlaid layers, execute the following command to start a bash session in the image that you want to inspect:

```
docker run -it --entrypoint=/bin/bash samcli/lambda:<Tag following the schema outlined in Docker Image Tag Schema> -i
```

**Layer Caching Directory name schema**

Given a LayerVersionArn that's defined in your template, the AWS SAM CLI extracts the LayerName and Version from the ARN. It creates a directory to place the layer contents in named `LayerName-Version-<first 10 characters of sha256 of ARN>`.

Example:

```
ARN = arn:aws:lambda:us-west-2:111111111111:layer:myLayer:1
Directory name = myLayer-1-926eeb5ff1
```

**Docker Images tag schema**

To compute the unique layers hash, combine all unique layer names with a delimiter of '-', take the SHA256 hash, and then take the first 25 characters.

Example:

Adapted (not in the official docs): the runtime identifier is written in lowercase.

```
ServerlessFunction:
  Type: AWS::Serverless::Function
  Properties:
    CodeUri: .
    Handler: my_handler
    Runtime: python3.7
    Layers:
        - arn:aws:lambda:us-west-2:111111111111:layer:myLayer:1
        - arn:aws:lambda:us-west-2:111111111111:layer:mySecondLayer:1
```

Unique names are computed the same as the Layer Caching Directory name schema:

```
arn:aws:lambda:us-west-2:111111111111:layer:myLayer:1 = myLayer-1-926eeb5ff1
arn:aws:lambda:us-west-2:111111111111:layer:mySecondLayer:1 = mySecondLayer-1-6bc1022bdf
```

To compute the unique layers hash, combine all unique layer names with a delimiter of '-', take the sha256 hash, and then take the first 25 characters:

Adapted (not in the official docs): the hash is written with all 25 characters.

```
myLayer-1-926eeb5ff1-mySecondLayer-1-6bc1022bdf = 2dd7ac5ffb30d515926aefffd
```

Then combine this value with the function's runtime and architecture, with a delimiter of '-':

```
python3.7-x86_64-2dd7ac5ffb30d515926aefffd
```

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-layers.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-layers.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; links are written as absolute URLs of the official pages; non-breaking spaces are written as spaces; the paths in the table are written as inline code; the wording is unchanged except for the correction below.
- Corrected from the official docs: the source says "take the first 10 characters" for the unique layers hash; https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-layers.html (retrieved 2026-12-24) shows "take the first 25 characters" in the later description of the same hash and 25 characters in the final tag.
- Adapted from the official docs: the source shows the hash as `2dd7ac5ffb30d515926aef` (22 characters) in one example; the final tag on the same page has `2dd7ac5ffb30d515926aefffd`, which is also the first 25 characters of the SHA256 hash of the string in the example.
- Adapted from the official docs: the source writes `Runtime: Python3.7`; https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html (retrieved 2026-12-24) lists the identifier as `python3.7`.
- Deprecated: https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html (retrieved 2026-12-24) states "| Python 3.7 |  python3.7  | Amazon Linux |  Dec 4, 2023  |  Jan 9, 2024  |  Aug 31, 2027  |" in its "Deprecated runtimes" table; `python3.7` is used in the examples on this page.

## Related

- [README](./README.md)
- [Reuse code and resources using nested applications in AWS SAM](./serverless-sam-template-nested-applications.md)
- [Manage time-based events with EventBridge Scheduler in AWS SAM](./using-eventbridge-scheduler.md)
