# Preprocessing

Ergogen runs a separate preprocessor pass on the config before interpreting it, in four steps, each working on the result of the one before: unnesting, inheritance, parameterization (which also handles `$skip`), and concatenation. String values that look like math expressions are evaluated later, when a field expects a number.

## Signature / Usage

```yaml
# 1. Unnesting — dot-notation keys are expanded
nested.key.definition: value
# → { nested: { key: { definition: value } } }

# 2. Inheritance — $extends copies fields from another declaration
top:
    parent:
        a: 1
        b: 2
child:
    $extends: top.parent
    c: 3
# child → { a: 1, b: 2, c: 3 }; top.parent stays in the config

# 3. Parameterization — regex-based placeholder replacement
top2:
    value: placeholder
    double_value: placeholder * 2
    $params: [placeholder]
    $args: [3]
# top2 → { value: '3', double_value: '3 * 2' } (both still work as numbers)

# 4. Concatenation — $concat joins quoted text and other fields' values
meta:
    name: tiny
    version: 2
    hotswap: true
    title: $concat(meta.name, ' v', meta.version, ', hotswap ', meta.hotswap)
# meta.title → tiny v2, hotswap true
```

Layering several targets with `$extends` (applied left to right, the child's own values last):

```yaml
key_defaults: {padding: 19, spread: 19}
thumb_defaults: {spread: 18, stagger: 3}
inner_thumb:
    $extends: [key_defaults, thumb_defaults]
    stagger: 5
# inner_thumb → {padding: 19, spread: 18, stagger: 5}
```

Skipping an abstract parent while a child supplies the remaining arguments:

```yaml
grandparent:
    a: placeholder1
    b: placeholder2
    $params: [placeholder1, placeholder2]
parent:
    $extends: grandparent
    $args: [value1]
    $skip: true
child:
    $extends: parent
    $args: [null, value2]
    $skip: false
# result contains only child, with a: value1 and b: value2
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `$extends` | string or list | Full absolute dot-notation path of the declaration to inherit from; a list applies the targets left to right. A numeric segment picks a list item (`some.list.0`) |
| `$unset` | sentinel | As a value, removes the key whatever the old value was |
| `$params` | array | Placeholder names (used as regular expressions) for parameterized declarations |
| `$args` | array | Argument values substituted for the corresponding `$params`; a `null` slot keeps the inherited argument |
| `$skip` | boolean | When `true`, skips ("comments out") the named declaration; inherited by children like any other key |
| `$concat(...)` | string value | Joins arguments into one string; the whole value has to be the call |

## Notes

- **Unnesting** applies to any object key containing a `.`.
- **Inheritance rules** (checked in order): (1) a missing or `null` new value keeps the old one (an empty YAML value `key:` is `null`); (2) a new value of `$unset` removes the key; (3) different types: the new value replaces the old; (4) two objects: same rules per key; (5) two arrays: same rules per index, so a `null` element keeps the old element in its slot (a shorter child list `[x]` over `[a, b, c]` gives `[x, b, c]`; a longer one makes the list longer); (6) two plain values of the same type: the new one wins.
- `$extends` works at any depth; Ergogen resolves a parent's nested `$extends` first. A declaration containing only `$extends` copies the target as-is, even a plain value or list. If you only use a parent as a template, give it `$skip: true`, and `$skip: false` on children you keep.
- Since v4.2.0 a circular `$extends` chain raises the error `leads to a circular dependency!` instead of looping.
- **Parameterization** turns the whole declaration into JSON text, uses each `$params` entry as a regular expression, and replaces every match, also inside keys and longer words (`size` → `10` turns `size_key` into `10_key`). Regex characters keep their meaning, so a parameter named `$width` never matches; use a distinctive name such as `__width__`. `$params` and `$args` can come from a parent declaration, since inheritance has already run.
- Errors and drops: `$params` without `$args` marks an unused template and the whole declaration is dropped; `$args` without `$params` is an error; `$params` and `$args` of different lengths is an error; a replacement that leaves invalid JSON (e.g. an argument containing `"`) is an error.
- **`$concat` arguments** are separated by commas; each is a quoted literal (`'single'` or `"double"`, backslash escapes the next character), a full dot-notation path to a string / number / boolean field, another `$concat(...)` call, or empty. Quotes tell text from paths: `meta.name` adds the name, `'meta.name'` adds the words themselves; an unquoted `2` is a path too and `'2'` adds the digit. Values are used as they stand after inheritance and parameterization; a referenced `$concat` field is worked out first regardless of order. `$concat(meta.name) v2` is an error (move the text inside the call); text before `$concat(` leaves the value as plain text. A path leading to an object or list is an error.
- Inside a YAML flow collection (`[...]`, `{...}`) quote the whole call, as commas split items: `['$concat(meta.name, "_a")']` becomes `[tiny_a]`.
- **Preprocessed config** is almost a plain JSON object; a formula such as `3 * 2` stays a string through preprocessing and, when a field expects a number, Ergogen evaluates it using the units defined so far as variables (see Units).
- Run `ergogen config.yaml -d` to write `source/raw.txt` (input as given) and `source/canonical.yaml` (config after all preprocessing steps). In `canonical.yaml` empty values such as `columns.pinky:` appear as `null`, `$extends` has been resolved, and `$unset` entries are gone.
- The official page walks through a wired/wireless pair: `pcbs.tiny_wireless` uses `$extends: pcbs.tiny`, `footprints.trrs: $unset` and adds a `jstph` battery footprint; `meta.version` built with `$concat(meta.name, ' rev ', meta.revision)` becomes the KiCad title block revision.
- Source: https://docs.ergogen.xyz/preprocessing (ergogen-docs commit `00c7367`, fetched 2026-12-10)
- Source: https://github.com/ergogen/ergogen/blob/v4.3.0/src/prepare.js (tag `v4.3.0`, commit `a154acd`; circular-dependency errors for `$extends` and `$concat` confirmed)

## Related

- [Config Overview](./overview.md)
- [Units](../sections/units.md)
