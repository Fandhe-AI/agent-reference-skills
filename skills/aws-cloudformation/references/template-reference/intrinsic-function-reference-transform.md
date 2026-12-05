---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-transform.html
---

# `Fn::Transform`

The intrinsic function `Fn::Transform` specifies a macro to perform custom processing on part of a stack template. Macros enable you to perform custom processing on templates, from simple actions like find-and-replace operations to extensive transformations of entire templates. For more information, see [Using CloudFormation macros to perform custom processing on templates](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/template-macros.html) in the *AWS CloudFormation User Guide*.

You can also use `Fn::Transform` to call the [`AWS::Include` transform](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/transform-aws-include.html) transform, which is a macro hosted by CloudFormation.

## Signature / Usage

### Declaration

#### JSON

Syntax for the full function name:

```json
{
    "Fn::Transform": {
        "Name": "{{macro name}}",
        "Parameters": {
            "{{Key}}": "{{value}}"
        }
    }
}
```

Syntax for the short form:

```json
{
    "Transform": {
        "Name": "{{macro name}}",
        "Parameters": {
            "{{Key}}": "{{value}}"
        }
    }
}
```

#### YAML

Syntax for the full function name:

```yaml
Fn::Transform:
  Name : {{macro name}}
  Parameters :
    {{Key}} : {{value}}
```

Syntax for the short form:

```yaml
!Transform
  Name: {{macro name}}
  Parameters:
    {{Key}}: {{value}}
```

### Return value

The processed template snippet to be included in the processed stack template.

### Examples

The following example calls the `AWS::Include` transform, specifying that the location to retrieve a template snippet from is passed in the `InputValue` parameter.

#### JSON

```json
{
    "Fn::Transform": {
        "Name": "AWS::Include",
        "Parameters": {
            "Location": {
                "Ref": "InputValue"
            }
        }
    }
}
```

#### YAML

```yaml
Fn::Transform:
  Name: AWS::Include
  Parameters:
    Location: !Ref InputValue
```

### Supported functions

None.

CloudFormation passes any intrinsic function calls included in `Fn::Transform` to the specified macro as literal strings.

## Options / Props

| Parameter | Description |
| --- | --- |
| `Name` | The name of the macro you want to perform the processing. |
| `Parameters` | The list parameters, specified as key-value pairs, to pass to the macro. |

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-transform.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-transform.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-25)

## Related

- [template-reference](./README.md)
