---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/template-description-structure.html
---

# CloudFormation template Description syntax

The `Description` section (optional) enables you to include a text string that describes the template. This section must always follow the template format version section.

The value for the description declaration must be a literal string that is between 0 and 1024 bytes in length. You cannot use a parameter or function to specify the description. The following snippet is an example of a description declaration:

> [!IMPORTANT]
> During a stack update, you cannot update the `Description` section by itself. You can update it only when you include changes that add, modify, or delete resources.

## Signature / Usage

### JSON

```json
"Description" : "Here are some details about the template."
```

### YAML

Adapted (not in the official docs): the value is a quoted string; the official example put text on the same line as the `>` block scalar indicator, which is invalid YAML.

```yaml
Description: "Here are some details about the template."
```

## Notes

- Corrected from the official docs: the YAML example `Description: > Here are ...` is not valid YAML (block scalar indicator followed by text on the same line); a quoted string is used.
- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/template-description-structure.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/template-description-structure.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)

## Related

- [template-sections](./README.md)
