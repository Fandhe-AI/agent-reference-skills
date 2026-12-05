---
source: https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-cli-init.html
---

# init

## Signature / Usage

### Description

The `init` command launches a wizard that walks you through setting up your project. Once your project is specified, the command generates a new extension project with stub source files.

While the specific folder structure and files generated varies project and by language, in general the project includes the following:
- Schema file.
- Handler function source files.
- Unit test files.
- Build files for the specified language.

By default, `init` generates the extension project in the current directory.

### Synopsis

```sh
$ cfn init [--force]
```

### Options

`--force`

Force project files to be overwritten.

### Output

The `init` command launches a wizard that walks you through setting up the project, including specifying the extension name.

```text
Initializing new project
Do you want to develop a new resource(r) or a module(m) or a hook(h)?
```

### Global parameters

The following parameters can be used with any CloudFormation CLI command.

`-h`, `--help`

Shows the help message and exits.

`-v`, `--verbose`

Increase the output verbosity and can specify multiple times.

## Notes

- Source: https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-cli-init.html (Markdown twin https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-cli-init.md; retrieved 2026-12-02; guide Document history latest entry 2023-12-08)
- Source: https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-cli-global-parameters.html (Markdown twin https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-cli-global-parameters.md; retrieved 2026-12-02; guide Document history latest entry 2023-12-08): merged as "Global parameters" (decision 2026-12-02).
- Layout: the source page gives these as a definition list, not a table, so they are kept verbatim in the source form under `### Options` and `### Global parameters` in `## Signature / Usage`; `## Options / Props` is used only for tables that the source page itself contains (rule of issue #1636: "Options / Props: reference tables ... Markdown tables only").

## Related

- [extensions](./README.md)
- [Publishing extensions in multiple Regions using StackSets](./publish-extension-stacksets.md)
- [generate](./resource-type-cli-generate.md)
