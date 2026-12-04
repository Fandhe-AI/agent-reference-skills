---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition_examples-single-valued-context-keys.html
---

# Single-valued context key policy examples

## Signature / Usage

The following set of policy examples demonstrate how to create policy conditions with single-valued context keys.

### Example: Multiple condition blocks with single-valued context keys

When a condition block has multiple conditions, each with a single context key, all context keys must resolve to true for the desired `Allow` or `Deny` effect to be invoked. When you use negated matching condition operators, the evaluation logic of the condition value is reversed.

The following example lets users create EC2 volumes and apply tags to the volumes during volume creation. The request context must include a value for context key `aws:RequestTag/project`, and the value for context key `aws:ResourceTag/environment` can be anything except production. Note that `ec2:CreateVolume` is allowed without a condition in this example; the tag conditions apply only to the `ec2:CreateTags` statement, so they do not prevent creating a volume without a `project` tag.

#### JSON

Adapted (not in the official docs): the two `ec2:CreateTags` statements were merged into one statement with both conditions in one `Condition` block, because separate `Allow` statements are evaluated independently and do not combine as AND.

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": "ec2:CreateVolume",
      "Resource": "*"
    },
    {
      "Effect": "Allow",
      "Action": "ec2:CreateTags",
      "Resource": "arn:aws:ec2:us-east-1:123456789012:volume/*",
      "Condition": {
        "StringLike": {
          "aws:RequestTag/project": "*"
        },
        "StringNotEquals": {
          "aws:ResourceTag/environment": "production"
        }
      }
    }
  ]
}
```

For the `ec2:CreateTags` statement, the request context must include a project tag-value and the resource's existing `environment` tag cannot be `production` to invoke the `Allow` effect. The `ec2:CreateVolume` statement has no condition. The following EC2 volume is successfully created because the project name is `Feature3` with a `QA` resource tag.

```bash
aws ec2 create-volume \
    --availability-zone us-east-1a \
    --volume-type gp2 \
    --size 80 \
    --tag-specifications 'ResourceType=volume,Tags=[{Key=project,Value=Feature3},{Key=environment,Value=QA}]'
```

### Example: One condition block with multiple single-valued context keys and values

When a condition block contains multiple context keys and each context key has multiple values, each context key must resolve to true for at least one key value for the desired `Allow` or `Deny` effect to be invoked. When you use negated matching condition operators, the evaluation logic of the context key value is reversed.

The following example allows users to start and run tasks on Amazon Elastic Container Service clusters.
- The request context must include `production` **OR** `prod-backup` for the `aws:RequestTag/environment` context key **AND**.
- The `ecs:cluster` context key makes sure that tasks are run on either the `default1` **OR** `default2` ARN ECS clusters.

#### JSON

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "ecs:RunTask",
        "ecs:StartTask"
      ],
      "Resource": [
        "*"
      ],
      "Condition": {
        "StringEquals": {
          "aws:RequestTag/environment": [
            "production",
            "prod-backup"
          ]
        },
        "ArnEquals": {
          "ecs:cluster": [
            "arn:aws:ecs:us-east-1:{{111122223333}}:cluster/default1",
            "arn:aws:ecs:us-east-1:{{111122223333}}:cluster/default2"
          ]
        }
      }
    }
  ]
}
```

The following table shows how AWS evaluates this policy based on the condition key values in your request.

| Policy condition | Request context | Result | 
| --- | --- | --- | 
|  <pre>"StringEquals": {<br />  "aws:RequestTag/environment": [<br />    "production",<br />    "prod-backup"<br />  ]<br />},<br />"ArnEquals": {<br />  "ecs:cluster": [<br />    "arn:aws:ecs:us-east-1:111122223333:cluster/default1",<br />    "arn:aws:ecs:us-east-1:111122223333:cluster/default2"<br />  ]<br />}</pre>  | <pre>aws:RequestTag: environment:production<br />ecs:cluster:<br />  arn:aws:ecs:us-east-1:111122223333:cluster/default1</pre>  | Match | 
| <pre>"StringEquals": {<br />  "aws:RequestTag/environment": [<br />    "production",<br />    "prod-backup"<br />  ]<br />},<br />"ArnEquals": {<br />  "ecs:cluster": [<br />    "arn:aws:ecs:us-east-1:111122223333:cluster/default1",<br />    "arn:aws:ecs:us-east-1:111122223333:cluster/default2"<br />  ]<br />}</pre>  | <pre>aws:RequestTag: environment:prod-backup<br />ecs:cluster:<br />  arn:aws:ecs:us-east-1:111122223333:cluster/default2</pre>  | Match | 
| <pre>"StringEquals": {<br />  "aws:RequestTag/environment": [<br />    "production",<br />    "prod-backup"<br />  ]<br />},<br />"ArnEquals": {<br />  "ecs:cluster": [<br />    "arn:aws:ecs:us-east-1:111122223333:cluster/default1",<br />    "arn:aws:ecs:us-east-1:111122223333:cluster/default2"<br />  ]<br />}</pre>  | <pre>aws:RequestTag: webserver:production<br />ecs:cluster:<br />  arn:aws:ecs:us-east-1:111122223333:cluster/default2</pre>  | No match | 
| <pre>"StringEquals": {<br />  "aws:RequestTag/environment": [<br />    "production",<br />    "prod-backup"<br />  ]<br />},<br />"ArnEquals": {<br />  "ecs:cluster": [<br />    "arn:aws:ecs:us-east-1:111122223333:cluster/default1",<br />    "arn:aws:ecs:us-east-1:111122223333:cluster/default2"<br />  ]<br />}</pre>  | No `aws:RequestTag` in the request context.<pre>ecs:cluster<br />  arn:aws:ecs:us-east-1:111122223333:cluster/default2</pre> | No match | 

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition_examples-single-valued-context-keys.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition_examples-single-valued-context-keys.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Some example policies are intentionally broad (for example a wildcard `Resource`, `Principal` or `Action`) and must be narrowed for real use.
- Adapted (not in the official docs): the first JSON policy merges the two `ec2:CreateTags` `Allow` statements into one statement whose `Condition` block holds both the `aws:RequestTag/project` and the `aws:ResourceTag/environment` conditions; in the source they are separate statements, and separate `Allow` statements are evaluated independently (an `Allow` is granted when any statement matches), so they do not require both conditions together.
- Caution: in the first example `ec2:CreateVolume` is allowed without any condition, so a volume can be created without a `project` tag; the conditions apply only to `ec2:CreateTags`. `aws:RequestTag/project` is checked against tags in the `CreateTags` request, and `aws:ResourceTag/environment` against tags already on the volume. The sentences around the policy ("The request context must include a project tag-value and cannot be created for a production resource") describe the intent, not a guarantee for the unconditioned `ec2:CreateVolume` statement.

## Related

- [IAM JSON policy elements: Condition operators](./reference-policies-elements-condition-operators.md)
- [Conditions with multiple context keys or values](./reference-policies-condition-logic-multiple-context-keys-or-values.md)
- [Single-valued vs. multivalued context keys](./reference-policies-condition-single-vs-multi-valued-context-keys.md)
- [Multivalued context key examples](./reference-policies-condition-examples-multi-valued-context-keys.md)
- [IAM JSON policy elements: Condition](./reference-policies-elements-condition.md)
- [AWS global condition context keys (part 1 of 3)](./reference-policies-condition-keys-1.md)
- [Reference](./README.md)
