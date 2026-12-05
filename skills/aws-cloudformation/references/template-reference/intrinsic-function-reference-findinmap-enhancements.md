---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-findinmap-enhancements.html
---

# `Fn::FindInMap enhancements`

The `AWS::LanguageExtensions` transform enhances the functionality of the `Fn::FindInMap` intrinsic function in CloudFormation templates.

The standard `Fn::FindInMap` function supports only `Fn::FindInMap` and `Ref` as nested intrinsic functions. The `AWS::LanguageExtensions` transform removes this limitation, allowing you to use a wider range of intrinsic functions to define the parameters of `Fn::FindInMap`.

> [!NOTE]
> The `DefaultValue` parameter for `Fn::FindInMap` no longer requires the `AWS::LanguageExtensions` transform. You can use `DefaultValue` in any CloudFormation template. For more information, see [`Fn::FindInMap`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-findinmap.html).

## Signature / Usage

### Declaration

#### JSON

```json
{ "Fn::FindInMap" : [ "{{MapName}}", "{{TopLevelKey}}", "{{SecondLevelKey}}"] }
```

If you want to specify a fallback value for when a key isn't found in the mapping, include a `DefaultValue`:

```json
{ "Fn::FindInMap" : [ "{{MapName}}", "{{TopLevelKey}}", "{{SecondLevelKey}}", {"DefaultValue": "{{DefaultValue}}"}] }
```

#### YAML

Syntax for the full function name:

```yaml
Fn::FindInMap: [ {{MapName}}, {{TopLevelKey}}, {{SecondLevelKey}} ]
```

Syntax for the short form:

```yaml
!FindInMap [ {{MapName}}, {{TopLevelKey}}, {{SecondLevelKey}} ]
```

If you want to specify a fallback value for when a key isn't found in the mapping, include a `DefaultValue`:

Syntax for the full function name:

```yaml
Fn::FindInMap:
  - {{MapName}}
  - {{TopLevelKey}}
  - {{SecondLevelKey}}
  - DefaultValue: {{DefaultValue}}
```

Syntax for the short form:

```yaml
!FindInMap
  - {{MapName}}
  - {{TopLevelKey}}
  - {{SecondLevelKey}}
  - DefaultValue: {{DefaultValue}}
```

### Examples

The following examples demonstrate how to use intrinsic functions in the parameters of `Fn::FindInMap` when you add the `AWS::LanguageExtensions` transform.

#### Using intrinsic functions to define the top level key

The following is an example of using a `Fn::FindInMap` function with the `Fn::Select` and `Fn::Split` intrinsic functions embedded inside it to define the top level key.

##### JSON

```json
{
  //...
  "Transform": "AWS::LanguageExtensions",
  //...
      "Fn::FindInMap": [
        "MyMap",
        {
          "Fn::Select": [
            0,
            {
              "Fn::Split": [
                "|",
                { "Ref": "InputKeys" }
              ]
            }
          ]
        },
        "SecondKey"
      ]
//...
}
```

##### YAML

Adapted (not in the official docs): the outer function uses the full `Fn::FindInMap` key and the `|` delimiter is quoted, because the official example is not valid YAML.

```yaml
Transform: 'AWS::LanguageExtensions'
#...
    Fn::FindInMap: [MyMap, !Select [0, !Split ["|", !Ref InputKeys]], SecondKey]
#...
```

### Supported functions

You can use the following functions in the parameters of `Fn::FindInMap` with the `AWS::LanguageExtensions` transform:
- ``Fn::FindInMap``
- ``Fn::Join``
- ``Fn::Sub``
- ``Fn::If``
- ``Fn::Select``
- ``Fn::Length``
- ``Fn::ToJsonString``
- ``Fn::Split`` – Unless it's used for the default value, `Fn::Split` must be used in conjunction with intrinsic functions that produce a string, such as ``Fn::Join`` or ``Fn::Select``.
- ``Ref``

## Options / Props

| Parameter | Description |
| --- | --- |
| `MapName`, `TopLevelKey`, `SecondLevelKey`, `DefaultValue` | With the `AWS::LanguageExtensions` transform, each can be an intrinsic function, as long as it resolves to a valid value during the transform. |

## Notes

- Adapted from the official docs: the YAML example in "Using intrinsic functions to define the top level key" uses `Fn::FindInMap:` as the key and quotes `"|"`; the official text puts the short form `!FindInMap:` as a mapping key and leaves `|` unquoted, which is invalid YAML.
- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-findinmap-enhancements.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-findinmap-enhancements.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-25)
- Omitted: the closing list of related topics under "Related resources" (link list).

## Related

- [template-reference](./README.md)
- [Fn::FindInMap](./intrinsic-function-reference-findinmap.md)
- [AWS::LanguageExtensions transform](./transform-aws-languageextensions.md)
