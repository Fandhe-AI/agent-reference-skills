---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-getavailabilityzones.html
---

# `Fn::GetAZs`

The intrinsic function `Fn::GetAZs` returns an array that lists Availability Zones for a specified Region. Because customers have access to different Availability Zones, the intrinsic function `Fn::GetAZs` enables template authors to write templates that adapt to the calling user's access. That way you don't have to hard-code a full list of Availability Zones for a specified Region.

> [!IMPORTANT]
> `Fn::GetAZs` returns a list of the Availability Zones in a Region that are available to your account. Starting December 31, 2026, the first time you use `Fn::GetAZs` in a stack operation in a given account and Region, the list is in alphabetical order. After that, each time AWS adds an Availability Zone to the Region, `Fn::GetAZs` returns the new Availability Zone at the end of the list. As a result, the list might not be in alphabetical order.  
> Similarly to the response from the `describe-availability-zones` AWS CLI command, the order of the results from the `Fn::GetAZs` function isn't guaranteed and can change when an Availability Zone is retired. If AWS plans to retire an Availability Zone, AWS notifies you in advance.

> [!IMPORTANT]
> The `Fn::GetAZs` function returns only Availability Zones that have a default subnet unless none of the Availability Zones has a default subnet; in that case, all Availability Zones are returned.

IAM permissions

The permissions that you need in order to use the `Fn::GetAZs` function depend on the platform in which you're launching Amazon EC2 instances. For both platforms, you need permissions to the Amazon EC2 `DescribeAvailabilityZones` and `DescribeAccountAttributes` actions. For EC2-VPC, you also need permissions to the Amazon EC2 `DescribeSubnets` action.

## Signature / Usage

### Declaration

#### JSON

```json
{ "Fn::GetAZs" : "{{region}}" }
```

#### YAML

Syntax for the full function name:

```yaml
Fn::GetAZs: {{region}}
```

Syntax for the short form:

```yaml
!GetAZs {{region}}
```

### Parameters

region
The name of the Region for which you want to get the Availability Zones.  
You can use the `AWS::Region` pseudo parameter to specify the Region in which the stack is created. Specifying an empty string is equivalent to specifying `AWS::Region`.

### Return value

The list of Availability Zones for the Region.

### Examples

#### Evaluate a Region

For these examples, CloudFormation evaluates `Fn::GetAZs` to the following array—assuming that the user has created the stack in the `us-east-1` Region:

`[ "us-east-1a", "us-east-1b", "us-east-1c", "us-east-1d", "us-east-1e" ]`

##### JSON

```json
{ "Fn::GetAZs" : "" }
{ "Fn::GetAZs" : { "Ref" : "AWS::Region" } }
{ "Fn::GetAZs" : "us-east-1" }
```

##### YAML

```yaml
Fn::GetAZs: ""
Fn::GetAZs:
  Ref: "AWS::Region"
Fn::GetAZs: us-east-1
```

#### Specify a subnet's Availability Zone

The following example uses `Fn::GetAZs` to specify a subnet's Availability Zone:

##### JSON

```json
"mySubnet" : {
  "Type" : "AWS::EC2::Subnet",
  "Properties" : {
    "VpcId" : { 
      "Ref" : "VPC"   
    },
    "CidrBlock" : "10.0.0.0/24",
    "AvailabilityZone" : {
      "Fn::Select" : [ 
        0, 
        { 
          "Fn::GetAZs" : "" 
        } 
      ]
    }
  }
}
```

##### YAML

```yaml
mySubnet: 
  Type: AWS::EC2::Subnet
  Properties: 
    VpcId: 
      !Ref VPC
    CidrBlock: 10.0.0.0/24
    AvailabilityZone: 
      Fn::Select: 
        - 0
        - Fn::GetAZs: ""
```

#### Nested functions with short form YAML

The following examples show valid patterns for using nested intrinsic functions using short form YAML. You can't nest short form functions consecutively, so a pattern like `!GetAZs !Ref` isn't valid.

##### YAML

```yaml
AvailabilityZone: !Select
  - 0
  - !GetAZs
    Ref: 'AWS::Region'
```

##### YAML

```yaml
AvailabilityZone: !Select
  - 0
  - Fn::GetAZs: !Ref 'AWS::Region'
```

### Supported functions

You can use the `Ref` function in the `Fn::GetAZs` function.

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-getavailabilityzones.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-getavailabilityzones.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-17)

## Related

- [template-reference](./README.md)
