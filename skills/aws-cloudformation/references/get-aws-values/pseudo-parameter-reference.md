---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/pseudo-parameter-reference.html
---

# Get AWS values using pseudo parameters

## Signature / Usage

Pseudo parameters are built-in variables that provide access to important AWS environment information such as account IDs, Region names, and stack details that can change between deployments or environments.

You can use pseudo parameters instead of hard-coded values to make your templates more portable and easier to reuse across different AWS accounts and Regions.

### Syntax

You can reference pseudo parameters using either the `Ref` intrinsic function or the `Fn::Sub` intrinsic function.

#### Ref

The `Ref` intrinsic function uses the following general syntax. For more information, see [Ref](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-ref.html).

##### JSON

```json
{ "Ref" : "AWS::{{PseudoParameter}}" }
```

##### YAML

```yaml
!Ref AWS::{{PseudoParameter}}
```

#### Fn::Sub

The `Fn::Sub` intrinsic function uses a different format that includes the `${}` syntax around the pseudo parameter. For more information, see [Fn::Sub](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-sub.html).

##### JSON

```json
{ "Fn::Sub" : "${AWS::{{PseudoParameter}}}" }
```

##### YAML

```yaml
!Sub '${AWS::{{PseudoParameter}}}'
```

### Examples

#### Basic usage

The following examples create two resources: an Amazon SNS topic and a CloudWatch alarm that sends notifications to that topic. They use `AWS::StackName`, `AWS::Region`, and `AWS::AccountId` to dynamically insert the stack name, current AWS Region, and account ID into resource names, descriptions, and ARNs.

##### JSON

```json
{
    "Resources": {
        "MyNotificationTopic": {
            "Type": "AWS::SNS::Topic",
            "Properties": {
                "DisplayName": { "Fn::Sub": "Notifications for ${AWS::StackName}" }
            }
        },
        "CPUAlarm": {
            "Type": "AWS::CloudWatch::Alarm",
            "Properties": {
                "AlarmDescription": { "Fn::Sub": "Alarm for high CPU in ${AWS::Region}" },
                "AlarmName": { "Fn::Sub": "${AWS::StackName}-HighCPUAlarm" },
                "MetricName": "CPUUtilization",
                "Namespace": "AWS/EC2",
                "Statistic": "Average",
                "Period": 300,
                "EvaluationPeriods": 1,
                "Threshold": 80,
                "ComparisonOperator": "GreaterThanThreshold",
                "AlarmActions": [{ "Ref": "MyNotificationTopic" }]
            }
        }
    }
}
```

##### YAML

```yaml
Resources:
  MyNotificationTopic:
    Type: AWS::SNS::Topic
    Properties:
      DisplayName: !Sub Notifications for ${AWS::StackName}
  CPUAlarm:
    Type: AWS::CloudWatch::Alarm
    Properties:
      AlarmDescription: !Sub Alarm for high CPU in ${AWS::Region}
      AlarmName: !Sub ${AWS::StackName}-HighCPUAlarm
      MetricName: CPUUtilization
      Namespace: AWS/EC2
      Statistic: Average
      Period: 300
      EvaluationPeriods: 1
      Threshold: 80
      ComparisonOperator: GreaterThanThreshold
      AlarmActions:
        - !Ref MyNotificationTopic
```

#### Using AWS::NotificationARNs

The following examples configure an Auto Scaling group to send notifications for instance launch events and launch errors. The configuration uses the `AWS::NotificationARNs` pseudo parameter, which provides a list of Amazon SNS topic ARNs that were specified during stack creation. The `Fn::Select` function chooses the first ARN from that list.

##### JSON

```json
"myASG": {
   "Type": "AWS::AutoScaling::AutoScalingGroup",
   "Properties": {
      "LaunchTemplate": {
         "LaunchTemplateId": { "Ref": "myLaunchTemplate" },
         "Version": { "Fn::GetAtt": [ "myLaunchTemplate", "LatestVersionNumber" ] }
       },
       "MaxSize": "1",
       "MinSize": "1",
       "VPCZoneIdentifier": [
          "subnetIdAz1",
          "subnetIdAz2",
          "subnetIdAz3"
      ],
      "NotificationConfigurations" : [{
         "TopicARN" : { "Fn::Select" : [ "0", { "Ref" : "AWS::NotificationARNs" } ] },
         "NotificationTypes" : [ "autoscaling:EC2_INSTANCE_LAUNCH", "autoscaling:EC2_INSTANCE_LAUNCH_ERROR" ]
      }]
   }
}
```

##### YAML

```yaml
myASG:
  Type: AWS::AutoScaling::AutoScalingGroup
  Properties:
    LaunchTemplate:
      LaunchTemplateId: !Ref myLaunchTemplate
      Version: !GetAtt myLaunchTemplate.LatestVersionNumber
    MinSize: '1'
    MaxSize: '1'
    VPCZoneIdentifier:
      - subnetIdAz1
      - subnetIdAz2
      - subnetIdAz3
    NotificationConfigurations:
      - TopicARN:
          Fn::Select:
          - '0'
          - Ref: AWS::NotificationARNs
        NotificationTypes:
        - autoscaling:EC2_INSTANCE_LAUNCH
        - autoscaling:EC2_INSTANCE_LAUNCH_ERROR
```

#### Conditional properties with AWS::NoValue

Adapted (not in the official docs): `DBInstanceClass` `db.t2.small` and `EngineVersion` `5.5` are replaced with `db.t3.small` and `8.0` (and `Engine` `MySQL` with `mysql`), and `AllocatedStorage` `5` is raised to `20`, because MySQL 5.5 and the `db.t2` instance class are no longer offered by Amazon RDS and the default `gp2` storage requires at least 20 GiB when no snapshot is specified.

The following examples create an Amazon RDS DB instance that uses a snapshot only if a snapshot ID is provided. If the `UseDBSnapshot` condition evaluates to true, CloudFormation uses the `DBSnapshotName` parameter value for the `DBSnapshotIdentifier` property. If the condition evaluates to false, CloudFormation removes the `DBSnapshotIdentifier` property.

##### JSON

```json
"MyDB" : {
  "Type" : "AWS::RDS::DBInstance",
  "Properties" : {
    "AllocatedStorage" : "20",
    "DBInstanceClass" : "db.t3.small",
    "Engine" : "mysql",
    "EngineVersion" : "8.0",
    "MasterUsername" : { "Ref" : "DBUser" },
    "MasterUserPassword" : { "Ref" : "DBPassword" },
    "DBParameterGroupName" : { "Ref" : "MyRDSParamGroup" },
    "DBSnapshotIdentifier" : {
      "Fn::If" : [
        "UseDBSnapshot",
        {"Ref" : "DBSnapshotName"},
        {"Ref" : "AWS::NoValue"}
      ]
    }
  }
}
```

##### YAML

```yaml
MyDB:
  Type: AWS::RDS::DBInstance
  Properties:
    AllocatedStorage: '20'
    DBInstanceClass: db.t3.small
    Engine: mysql
    EngineVersion: '8.0'
    MasterUsername:
      Ref: DBUser
    MasterUserPassword:
      Ref: DBPassword
    DBParameterGroupName:
      Ref: MyRDSParamGroup
    DBSnapshotIdentifier:
      Fn::If:
        - UseDBSnapshot
        - Ref: DBSnapshotName
        - Ref: AWS::NoValue
```

## Options / Props

| Pseudo parameter | Description |
| --- | --- |
| `AWS::AccountId` | Returns the AWS account ID of the account in which the stack is being created, such as `123456789012`. |
| `AWS::NotificationARNs` | Returns the list of Amazon Resource Names (ARNs) for the Amazon SNS topics that receive stack event notifications. You can specify these ARNs through the `--notification-arns` option in the AWS CLI or through the console as you are creating or updating your stack. |
| `AWS::NoValue` | Removes the corresponding resource property when specified as a return value in the `Fn::If` intrinsic function. For more information, see [Fn::If](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-conditions.html#intrinsic-function-reference-conditions-if). |
| `AWS::Partition` | Returns the partition that the resource is in. For standard AWS Regions, the partition is `aws`. For resources in other partitions, the partition is `aws-`{{partitionname}}. For example, the partition for resources in the China (Beijing and Ningxia) Regions is `aws-cn` and the partition for resources in the AWS GovCloud (US-West) Region is `aws-us-gov`. |
| `AWS::Region` | Returns a string representing the Region in which the encompassing resource is being created, such as `us-west-2`. |
| `AWS::StackId` | Returns the ID (ARN) of the stack, such as `arn:aws:cloudformation:us-west-2:123456789012:stack/teststack/51af3dc0-da77-11e4-872e-1234567db123`. |
| `AWS::StackName` | Returns the name of the stack, such as `teststack`. |
| `AWS::URLSuffix` | Returns the suffix for the AWS domain in the AWS Region where the stack is deployed. The suffix is typically `amazonaws.com`, but for the China (Beijing) Region, the suffix is `amazonaws.com.cn`. |

## Notes

### Usage notes per pseudo parameter

#### `AWS::AccountId`

This pseudo parameter is commonly used when defining IAM roles, policies, and other resource policies that involve account-specific ARNs.

#### `AWS::NotificationARNs`

Unlike other pseudo parameters that return a single value, `AWS::NotificationARNs` returns a list of ARNs. To access a specific ARN in the list, use the `Fn::Select` intrinsic function. For more information, see [Fn::Select](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-select.html).

#### `AWS::NoValue`

This pseudo parameter is particularly useful for creating conditional resource properties that should only be included under certain conditions.

#### `AWS::Partition`

The partition forms part of the ARN for resources. Using `AWS::Partition` ensures your templates work correctly across different AWS partitions.

#### `AWS::Region`

This is one of the most commonly used pseudo parameters, as it allows templates to adapt to different AWS Regions without modification.

#### `AWS::StackName`

The stack name is commonly used to create unique resource names that are easily identifiable as belonging to a specific stack.

#### `AWS::URLSuffix`

This parameter is particularly useful when constructing URLs for AWS service endpoints.

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/pseudo-parameter-reference.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/pseudo-parameter-reference.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted from the official docs: the `AWS::NoValue` RDS examples use `db.t3.small` / `mysql` / `8.0` instead of `db.t2.small` / `MySQL` / `5.5` (no longer available in RDS), and `AllocatedStorage` is `20` instead of `5` (gp2 minimum is 20 GiB); the pseudo parameter behavior is unchanged.
- Omitted: the Topics link list (page navigation).
- Adapted (not in the official docs): the `AlarmActions` examples in the CloudWatch alarm example use `Ref` on the `AWS::SNS::Topic` resource directly, because `Ref` on an `AWS::SNS::Topic` returns the topic ARN; the source builds an ARN from `${MyNotificationTopic}`, which would duplicate the ARN prefix.

## Related

- [get-aws-values](./README.md)
- [Get exported outputs from a deployed CloudFormation stack](./using-cfn-stack-exports.md)
