---
source: https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-cli-generate.html
---

# generate

## Signature / Usage

### Description

The `generate` command generates code based on the project and appropriate extension type schema.

### Synopsis

```sh
$ cfn generate
```

### Examples

The following command submits the resource to the registry in your CloudFormation account.

```sh
$ cfn generate && cfn submit --set-default --region us-east-1
```

### Output

```
Generated files for <{{type_name}}>
```

## Notes

- Source: https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-cli-generate.html (Markdown twin https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-cli-generate.md; retrieved 2026-12-02; guide Document history latest entry 2023-12-08)
- The `{{...}}` markers in the code blocks are placeholders from the source (values to replace), so the blocks are not valid as written until the markers are replaced.

## Related

- [extensions](./README.md)
- [init](./resource-type-cli-init.md)
- [validate](./resource-type-cli-validate.md)
