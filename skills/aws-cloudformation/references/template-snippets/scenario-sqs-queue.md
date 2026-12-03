---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/scenario-sqs-queue.html
---

# Amazon SQS template snippets

## Signature / Usage

This example shows an Amazon SQS queue.

### JSON

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed; placeholder markers written as double braces around example values were removed (the values are examples to replace; `{{resolve:ssm:...}}` dynamic references are kept).

```json
"MyQueue" : {
    "Type" : "AWS::SQS::Queue",
    "Properties" : {
        "VisibilityTimeout" : "value"
    }
}
```

### YAML

Adapted (not in the official docs): the display line numbers at the start of each line of the source code are removed; placeholder markers written as double braces around example values were removed (the values are examples to replace; `{{resolve:ssm:...}}` dynamic references are kept).

```yaml
MyQueue:
  Type: AWS::SQS::Queue
  Properties:
    VisibilityTimeout: value
```

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/scenario-sqs-queue.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/scenario-sqs-queue.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Adapted (not in the official docs): the Markdown twin of the source puts display line numbers (`1.`, `2.`, ...) at the start of every line of 2 code blocks; they are removed so the templates can be copied as they are (the rendered page shows the same code without them). The code is otherwise unchanged unless another Adapted line says so.
- Adapted (not in the official docs): the source marks example values with double braces (for example `{{value}}`); the markers were removed from the code blocks, because an unquoted `{{...}}` in YAML is parsed as a flow mapping and in UserData it would end up in the script. The values are examples to replace; the `{{resolve:ssm:...}}` dynamic references are real CloudFormation syntax and are kept.

## Related

- [template-snippets](./README.md)
- [CloudFormation template snippets](./template-snippets.md)
- [Amazon SNS template snippets](./quickref-sns.md)
- [AWS Identity and Access Management template snippets](./quickref-iam.md)
