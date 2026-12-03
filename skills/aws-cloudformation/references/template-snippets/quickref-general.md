---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/quickref-general.html
---

# General template snippets

## Signature / Usage

The following examples show different CloudFormation template features that aren't specific to an AWS service.

### Base64 encoded UserData property

This example shows the assembly of a `UserData` property using the `Fn::Base64` and `Fn::Join` functions. The references `MyValue` and `MyName` are parameters that must be defined in the `Parameters` section of the template. The literal string `Hello World` is just another value this example passes in as part of the `UserData`.

#### JSON

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```json
"UserData" : {
    "Fn::Base64" : {
        "Fn::Join" : [ ",", [
            { "Ref" : "MyValue" },
            { "Ref" : "MyName" },
            "Hello World" ] ]
    }
}
```

#### YAML

Adapted (not in the official docs): the source's YAML wrote `Ref: MyValue` and `Ref: MyName` as literal text inside a `!Sub |` block (no parameter is referenced); this block is the JSON example above written in YAML (`Fn::Join` with `Ref`).

```yaml
UserData:
  Fn::Base64:
    Fn::Join:
      - ","
      - - Ref: MyValue
        - Ref: MyName
        - Hello World
```

### Parameters section with one literal string parameter

The following example depicts a valid Parameters section declaration in which a single `String` type parameter is declared.

#### JSON

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```json
"Parameters" : {
    "UserName" : {
        "Type" : "String",
        "Default" : "nonadmin",
        "Description" : "Assume a vanilla user if no command-line spec provided"
    }
}
```

#### YAML

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```yaml
Parameters:
  UserName:
    Type: String
    Default: nonadmin
    Description: Assume a vanilla user if no command-line spec provided
```

### Parameters section with string parameter with regular expression constraint

The following example depicts a valid Parameters section declaration in which a single `String` type parameter is declared. The `AdminUserAccount` parameter has a default of `admin`. The parameter value must have a minimum length of 1, a maximum length of 16, and contains alphabetical characters and numbers but must begin with an alphabetical character.

#### JSON

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```json
"Parameters" : {
    "AdminUserAccount": {
      "Default": "admin",
      "NoEcho": "true",
      "Description" : "The admin account user name",
      "Type": "String",
      "MinLength": "1",
      "MaxLength": "16",
      "AllowedPattern" : "[a-zA-Z][a-zA-Z0-9]*"
    }
}
```

#### YAML

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```yaml
Parameters:
  AdminUserAccount:
    Default: admin
    NoEcho: true
    Description: The admin account user name
    Type: String
    MinLength: 1
    MaxLength: 16
    AllowedPattern: '[a-zA-Z][a-zA-Z0-9]*'
```

### Parameters section with number parameter with MinValue and MaxValue constraints

The following example depicts a valid Parameters section declaration in which a single `Number` type parameter is declared. The `WebServerPort` parameter has a default of 80 and a minimum value 1 and maximum value 65535.

#### JSON

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```json
"Parameters" : {
    "WebServerPort": {
      "Default": "80",
      "Description" : "TCP/IP port for the web server",
      "Type": "Number",
      "MinValue": "1",
      "MaxValue": "65535"
    }
}
```

#### YAML

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```yaml
Parameters:
  WebServerPort:
    Default: 80
    Description: TCP/IP port for the web server
    Type: Number
    MinValue: 1
    MaxValue: 65535
```

### Parameters section with number parameter with AllowedValues constraint

The following example depicts a valid Parameters section declaration in which a single `Number` type parameter is declared. The `WebServerPort` parameter has a default of 80 and allows only values of 80 and 8888.

#### JSON

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```json
"Parameters" : {
    "WebServerPortLimited": {
      "Default": "80",
      "Description" : "TCP/IP port for the web server",
      "Type": "Number",
      "AllowedValues" : ["80", "8888"]
    }
}
```

#### YAML

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```yaml
Parameters:
  WebServerPortLimited:
    Default: 80
    Description: TCP/IP port for the web server
    Type: Number
    AllowedValues:
    - 80
    - 8888
```

### Parameters section with one literal CommaDelimitedList parameter

The following example depicts a valid `Parameters` section declaration in which a single `CommaDelimitedList` type parameter is declared. The `NoEcho` property is set to `TRUE`, which will mask its value with asterisks (\*\*\*\*\*) in the **describe-stacks** output, except for information stored in the locations specified below.

> [!IMPORTANT]
> Using the `NoEcho` attribute does not mask any information stored in the following:  
> The `Metadata` template section. CloudFormation does not transform, modify, or redact any information you include in the `Metadata` section. For more information, see [Metadata](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/metadata-section-structure.html).
> The `Outputs` template section. For more information, see [Outputs](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/outputs-section-structure.html).
> The `Metadata` attribute of a resource definition. For more information, see [`Metadata` attribute](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-attribute-metadata.html).
> We strongly recommend you do not use these mechanisms to include sensitive information, such as passwords or secrets.

> [!IMPORTANT]
> Rather than embedding sensitive information directly in your CloudFormation templates, we recommend you use dynamic parameters in the stack template to reference sensitive information that is stored and managed outside of CloudFormation, such as in the AWS Systems Manager Parameter Store or AWS Secrets Manager.  
> For more information, see the [Do not embed credentials in your templates](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/security-best-practices.html#creds) best practice.

#### JSON

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```json
"Parameters" : {
    "UserRoles" : {
        "Type" : "CommaDelimitedList",
        "Default" : "guest,newhire",
        "NoEcho" : "TRUE"
    }
}
```

#### YAML

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```yaml
Parameters:
  UserRoles:
    Type: CommaDelimitedList
    Default: "guest,newhire"
    NoEcho: true
```

### Parameters section with parameter value based on pseudo parameter

The following example shows commands in the EC2 user data that use the pseudo parameters `AWS::StackName` and `AWS::Region`. For more information about pseudo parameters, see [Get AWS values using pseudo parameters](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/pseudo-parameter-reference.html).

#### JSON

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```json
          "UserData"       : { "Fn::Base64" : { "Fn::Join" : ["", [
             "#!/bin/bash -xe\n",
             "yum install -y aws-cfn-bootstrap\n",

             "/opt/aws/bin/cfn-init -v ",
             "         --stack ", { "Ref" : "AWS::StackName" },
             "         --resource LaunchConfig ",
             "         --region ", { "Ref" : "AWS::Region" }, "\n",

             "/opt/aws/bin/cfn-signal -e $? ",
             "         --stack ", { "Ref" : "AWS::StackName" },
             "         --resource WebServerGroup ",
             "         --region ", { "Ref" : "AWS::Region" }, "\n"
        ]]}}
      }
```

#### YAML

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```yaml
UserData:
  Fn::Base64: !Sub |
     #!/bin/bash -xe
     yum update -y aws-cfn-bootstrap
     /opt/aws/bin/cfn-init -v --stack ${AWS::StackName} --resource LaunchConfig --region ${AWS::Region}
     /opt/aws/bin/cfn-signal -e $? --stack ${AWS::StackName} --resource WebServerGroup --region ${AWS::Region}
```

### Mapping section with three mappings

The following example depicts a valid `Mapping` section declaration that contains three mappings. The map, when matched with a mapping key of `Stop`, `SlowDown`, or `Go`, provides the RGB values assigned to the corresponding `RGBColor` attribute.

#### JSON

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```json
"Mappings" : {
    "LightColor" : {
        "Stop" : {
            "Description" : "red",
            "RGBColor" : "RED 255 GREEN 0 BLUE 0"
        },
        "SlowDown" : {
            "Description" : "yellow",
            "RGBColor" : "RED 255 GREEN 255 BLUE 0"
        },
        "Go" : {
            "Description" : "green",
            "RGBColor" : "RED 0 GREEN 128 BLUE 0"
        }
    }
}
```

#### YAML

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```yaml
Mappings:
  LightColor:
    Stop:
      Description: red
      RGBColor: "RED 255 GREEN 0 BLUE 0"
    SlowDown:
      Description: yellow
      RGBColor: "RED 255 GREEN 255 BLUE 0"
    Go:
      Description: green
      RGBColor: "RED 0 GREEN 128 BLUE 0"
```

### Description based on literal string

The following example depicts a valid `Description` section declaration where the value is based on a literal string. This snippet can be for templates, parameters, resources, properties, or outputs.

#### JSON

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```json
"Description" : "{{Replace this value}}"
```

#### YAML

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```yaml
Description: "{{Replace this value}}"
```

### Outputs section with one literal string output

This example shows a output assignment based on a literal string.

#### JSON

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```json
"Outputs" : {
    "MyPhone" : {
        "Value" : "Please call 555-5555",
        "Description" : "A random message for aws cloudformation describe-stacks"
    }
}
```

#### YAML

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```yaml
Outputs:
  MyPhone:
    Value: Please call 555-5555
    Description: A random message for aws cloudformation describe-stacks
```

### Outputs section with one resource reference and one pseudo reference output

This example shows an `Outputs` section with two output assignments. One is based on a resource, and the other is based on a pseudo reference.

#### JSON

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```json
"Outputs" : {
   "SNSTopic" : { "Value" : { "Ref" : "MyNotificationTopic" } },
   "StackName" : { "Value" : { "Ref" : "AWS::StackName" } }
}
```

#### YAML

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```yaml
Outputs:
  SNSTopic:
    Value: !Ref MyNotificationTopic
  StackName:
    Value: !Ref AWS::StackName
```

### Outputs section with an output based on a function, a literal string, a reference, and a pseudo parameter

This example shows an Outputs section with one output assignment. The Join function is used to concatenate the value, using a percent sign as the delimiter.

#### JSON

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```json
"Outputs" : {
    "MyOutput" : {
        "Value" : { "Fn::Join" :
            [ "%", [ "A-string", {"Ref" : "AWS::StackName" } ] ]
        }
    }
}
```

#### YAML

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed; the `%` delimiter is quoted (`'%'`); an unquoted `%` cannot start a YAML plain scalar.

```yaml
Outputs:
  MyOutput:
    Value: !Join [ '%', [ 'A-string', !Ref 'AWS::StackName' ]]
```

### Template format version

The following snippet depicts a valid `AWSTemplateFormatVersion` section declaration.

#### JSON

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```json
"AWSTemplateFormatVersion" : "2010-09-09"
```

#### YAML

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```yaml
AWSTemplateFormatVersion: '2010-09-09'
```

### AWS Tags property

This example shows an AWS `Tags` property. You would specify this property within the Properties section of a resource. When the resource is created, it will be tagged with the tags you declare.

#### JSON

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```json
"Tags" : [
      {
        "Key" : "keyname1",
        "Value" : "value1"
      },
      {
        "Key" : "keyname2",
        "Value" : "value2"
      }
    ]
```

#### YAML

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed.

```yaml
Tags: 
  - 
    Key: "keyname1"
    Value: "value1"
  - 
    Key: "keyname2"
    Value: "value2"
```

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/quickref-general.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/quickref-general.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Omitted: the "Base64 encoded UserData property with AccessKey and SecretKey" example, which passes long-term access keys through `UserData` (readable from the instance and by anyone allowed to view the instance's user data); this page's own Important note says "Rather than embedding sensitive information directly in your CloudFormation templates, we recommend you use dynamic parameters in the stack template to reference sensitive information that is stored and managed outside of CloudFormation, such as in the AWS Systems Manager Parameter Store or AWS Secrets Manager."
- Adapted (not in the official docs): the Markdown twin of the source puts display line numbers (`1.`, `2.`, ...) at the start of every line of 27 code blocks; they are removed so the templates can be copied as they are (the rendered page shows the same code without them). The code is otherwise unchanged unless another Adapted line says so.
- Adapted (not in the official docs): "Base64 encoded UserData property" (YAML): the source's YAML is `Fn::Base64: !Sub |` followed by the lines `Ref: MyValue`, `Ref: MyName` and `Hello World`, which `Fn::Sub` passes through as literal text; it is replaced by the `Fn::Join` / `Ref` structure of the JSON example on the same page.
- Adapted (not in the official docs): "Outputs section with an output based on a function, a literal string, a reference, and a pseudo parameter" (YAML): `!Join [ %, ...]` becomes `!Join [ '%', ...]`; `%` is a YAML indicator character and cannot start a plain scalar (YAML 1.2.2, https://yaml.org/spec/1.2.2/#53-indicator-characters), and the JSON example on the same page uses the string `"%"`.

## Related

- [template-snippets](./README.md)
- [CloudFormation template snippets](./template-snippets.md)
- [Configure Amazon EC2 Auto Scaling resources with CloudFormation](./quickref-ec2-auto-scaling.md)
- [Configure Application Auto Scaling resources with CloudFormation](./quickref-application-auto-scaling.md)
- [AWS Billing Console template snippets](./quickref-billingconductor.md)
- [CloudFormation template snippets](./quickref-cloudformation.md)
- [Amazon CloudFront template snippets](./quickref-cloudfront.md)
- [Amazon CloudWatch template snippets](./quickref-cloudwatch.md)
- [Amazon CloudWatch Logs template snippets (part 1 of 2)](./quickref-cloudwatchlogs-1.md)
