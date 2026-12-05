---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-base64.html
---

# `Fn::Base64`

The intrinsic function `Fn::Base64` returns the Base64 representation of the input string. This function is typically used to pass encoded data to Amazon EC2 instances by way of the `UserData` property.

## Signature / Usage

### Declaration

#### JSON

```json
{ "Fn::Base64" : {{valueToEncode}} }
```

#### YAML

Syntax for the full function name:

```yaml
Fn::Base64: {{valueToEncode}}
```

Syntax for the short form:

```yaml
!Base64 {{valueToEncode}}
```

> [!NOTE]
> If you use the short form and immediately include another function in the `valueToEncode` parameter, use the full function name for at least one of the functions. For example, the following syntax isn't valid:

```yaml
!Base64 !Sub {{string}}
!Base64 !Ref {{logical_ID}}
```
Instead, use the full function name for at least one of the functions, as shown in the following examples:  

```yaml
!Base64
  "Fn::Sub": {{string}}

Fn::Base64:
  !Sub {{string}}
```

### Parameters

valueToEncode  
The string value you want to convert to Base64.

### Return value:

The original string, in Base64 representation.

### Examples

#### JSON

```json
{ "Fn::Base64" : "AWS CloudFormation" }
```

#### YAML

```yaml
Fn::Base64: AWS CloudFormation
```

### Supported functions

You can use any function that returns a string inside the `Fn::Base64` function.

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-base64.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-base64.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-25)

## Related

- [template-reference](./README.md)
