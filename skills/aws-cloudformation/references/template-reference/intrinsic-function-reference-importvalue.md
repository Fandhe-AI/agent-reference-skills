---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-importvalue.html
---

# `Fn::ImportValue`

The intrinsic function `Fn::ImportValue` returns the value of an output exported by another stack. You typically use this function to create cross-stack references. For more information, see [Walkthrough: Refer to resource outputs in another CloudFormation stack](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/walkthrough-crossstackref.html) in the *AWS CloudFormation User Guide*.

> [!TIP]
> To reference stack outputs across AWS accounts or Regions without requiring explicit exports, use [`Fn::GetStackOutput`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-getstackoutput.html). `Fn::GetStackOutput` creates a weak reference that is resolved at stack create or update time and does not require the referenced stack to declare an `Export`.

In the following example template snippets, Stack A exports VPC security group values and Stack B imports them.

> [!NOTE]
> The following restrictions apply to cross-stack references:  
> For each AWS account, `Export` names must be unique within a Region.  
> When using `Export` and `Fn::ImportValue`, cross-stack references are limited to the same account and Region. To reference stack outputs across accounts or Regions, use `Fn::GetStackOutput`.  
> For outputs, the value of the `Name` property of an `Export` can't use `Ref` or `GetAtt` functions that depend on a resource.  
> Similarly, the `ImportValue` function can't include `Ref` or `GetAtt` functions that depend on a resource.  
> After another stack imports an output value, you can't delete the stack that is exporting the output value or modify the exported output value. All the imports must be removed before you can delete the exporting stack or modify the output value.

## Signature / Usage

### JSON

Stack A Export

```json
"Outputs" : {
  "PublicSubnet" : {
    "Description" : "The subnet ID to use for public web servers",
    "Value" :  { "Ref" : "PublicSubnet" },
    "Export" : { "Name" : {"Fn::Sub": "${AWS::StackName}-SubnetID" }}
  },
  "WebServerSecurityGroup" : {
    "Description" : "The security group ID to use for public web servers",
    "Value" :  { "Fn::GetAtt" : ["WebServerSecurityGroup", "GroupId"] },
    "Export" : { "Name" : {"Fn::Sub": "${AWS::StackName}-SecurityGroupID" }}
  }
}
```

### YAML

Stack A Export

```yaml
Outputs:
  PublicSubnet:
    Description: The subnet ID to use for public web servers
    Value:
      Ref: PublicSubnet
    Export:
      Name:
        'Fn::Sub': '${AWS::StackName}-SubnetID'
  WebServerSecurityGroup:
    Description: The security group ID to use for public web servers
    Value:
      'Fn::GetAtt':
        - WebServerSecurityGroup
        - GroupId
    Export:
      Name:
        'Fn::Sub': '${AWS::StackName}-SecurityGroupID'
```

### JSON

Stack B Import

```json
"Resources" : {
  "WebServerInstance" : {
    "Type" : "AWS::EC2::Instance",
    "Properties" : {
      "InstanceType" : "t2.micro",
      "ImageId" : "ami-a1b23456",
      "NetworkInterfaces" : [{
        "GroupSet" : [{"Fn::ImportValue" : {"Fn::Sub" : "${NetworkStackNameParameter}-SecurityGroupID"}}],
        "AssociatePublicIpAddress" : "true",
        "DeviceIndex" : "0",
        "DeleteOnTermination" : "true",
        "SubnetId" : {"Fn::ImportValue" : {"Fn::Sub" : "${NetworkStackNameParameter}-SubnetID"}}
      }]
    }
  }
}
```

### YAML

Stack B Import

```yaml
Resources:
  WebServerInstance:
    Type: AWS::EC2::Instance
    Properties:
      InstanceType: t2.micro
      ImageId: ami-a1b23456
      NetworkInterfaces:
        - GroupSet:
            - Fn::ImportValue:
                'Fn::Sub': '${NetworkStackNameParameter}-SecurityGroupID'
          AssociatePublicIpAddress: 'true'
          DeviceIndex: '0'
          DeleteOnTermination: 'true'
          SubnetId:
            Fn::ImportValue:
              'Fn::Sub': '${NetworkStackNameParameter}-SubnetID'
```

### Declaration

#### JSON

```json
{ "Fn::ImportValue" : {{sharedValueToImport}} }
```

#### YAML

You can use the full function name:

```yaml
Fn::ImportValue: {{sharedValueToImport}}
```

Alternatively, you can use the short form:

```yaml
!ImportValue {{sharedValueToImport}}
```

> [!IMPORTANT]
> You can't use the short form of `!ImportValue` when it contains the short form of `!Sub`.

```yaml
# do not use
!ImportValue
  !Sub '${NetworkStack}-SubnetID'
```
Instead, you must use the full function name, for example:  

```yaml
Fn::ImportValue:
  !Sub "${NetworkStack}-SubnetID"
```

### Parameters

sharedValueToImport  
The stack output value that you want to import.

### Return value

The stack output value.

### Example

#### JSON

```json
{ "Fn::ImportValue" : {"Fn::Sub": "${NetworkStackNameParameter}-SubnetID" } }
```

#### YAML

```yaml
Fn::ImportValue:
  !Sub "${NetworkStackName}-SecurityGroupID"
```

### Supported functions

You can use the following functions in the `Fn::ImportValue` function. The value of these functions can't depend on a resource.
- `Fn::Base64`
- `Fn::FindInMap`
- `Fn::If`
- `Fn::Join`
- `Fn::Select`
- `Fn::Sub`
- `Ref`

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-importvalue.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-importvalue.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-25)
- Corrected from the official docs: the source YAML example for Stack B wrote `SubnetId: Fn::ImportValue:` on one line and placed `'Fn::Sub'` at the same level as `Fn::ImportValue` (so the argument would be null); `Fn::Sub` is nested under `Fn::ImportValue` for both `GroupSet` and `SubnetId`.

## Related

- [template-reference](./README.md)
- [`Fn::GetStackOutput`](./intrinsic-function-reference-getstackoutput.md)
