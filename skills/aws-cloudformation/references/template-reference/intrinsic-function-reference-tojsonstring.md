---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-ToJsonString.html
---

# `Fn::ToJsonString`

The `Fn::ToJsonString` intrinsic function converts an object or array to its corresponding JSON string.

> [!IMPORTANT]
> You must use the [`AWS::LanguageExtensions` transform](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/transform-aws-languageextensions.html) to use the `Fn::ToJsonString` intrinsic function.

## Signature / Usage

### Declaration

#### JSON

```json
{ "Fn::ToJsonString": {{Object}} }
```

```json
{ "Fn::ToJsonString": {{Array}} }
```

#### YAML

```yaml
Fn::ToJsonString: {{Object}}
```

```yaml
Fn::ToJsonString: {{Array}}
```

### Return value

The object or array converted to a JSON string.

### Examples

#### Convert an object to a JSON string

This example snippet converts the object passed to the intrinsic function to a JSON string.

##### JSON

```json
{
//...
    "Transform": "AWS::LanguageExtensions"
    //...
        "Fn::ToJsonString": {
            "key1": "value1",
            "key2": { 
                "Ref": "ParameterName"
            }
        }
//...
}
```

##### YAML

```yaml
Transform: 'AWS::LanguageExtensions'
#...
  Fn::ToJsonString: 
    key1: value1
    key2: !Ref ParameterName
#...
```

In both of these examples, if the `Ref` to `ParameterName` resolves to `resolvedValue`, the function resolves to the following JSON string:

```json
"{\"key1\":\"value1\",\"key2\":\"resolvedValue\"}"
```

#### Convert an array to a JSON string

This example snippet converts the array passed to the intrinsic function to a JSON string.

##### JSON

```json
{
//...
    "Transform": "AWS::LanguageExtensions"
    //...
        "Fn::ToJsonString": [{
            "key1": "value1",
            "key2": { 
                "Ref": "ParameterName" 
            }
        }]
//...
}
```

##### YAML

```yaml
Transform: 'AWS::LanguageExtensions'
#...
  Fn::ToJsonString: 
    - key1: value1
      key2: !Ref ParameterName
#...
```

In both of these examples, if the `Ref` to `ParameterName` resolves to `resolvedValue`, the function resolves to the following JSON String:

```json
"[{\"key1\":\"value1\",\"key2\":\"resolvedValue\"}]"
```

### Supported functions

You can use the following functions in the `Fn::ToJsonString` intrinsic function or array:
- `Fn::Base64`
- `Fn::FindInMap`
- `Fn::GetAtt`
- `Fn::GetAZs`
- `Fn::If`
- `Fn::ImportValue`
- `Fn::Join`
- `Fn::Length`
- `Fn::Select`
- `Fn::Split`
- `Fn::Sub`
- `Fn::ToJsonString`
- `Ref`

## Options / Props

| Parameter | Description |
| --- | --- |
| `Object` | The object you want to convert to a JSON string. |
| `Array` | The array you want to convert to a JSON string. |

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-ToJsonString.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-ToJsonString.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-25)
- Corrected from the official docs: the array example resolves to a single-object array, `[{"key1":"value1","key2":"resolvedValue"}]`.

## Related

- [template-reference](./README.md)
