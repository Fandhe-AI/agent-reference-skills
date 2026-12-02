---
source: https://docs.aws.amazon.com/cdk/v2/guide/skill.html
---

# AWS CDK Agent Skill

## Signature / Usage

The *AWS CDK agent skill* teaches a coding agent how to work in a CDK codebase: bootstrapping and project setup, construct patterns, compliance, drift, importing and migrating existing resources, safe refactors, troubleshooting, and v1–v2 migration. It is published by AWS in the [Agent Toolkit for AWS on GitHub](https://github.com/aws/agent-toolkit-for-aws) under Apache-2.0.

### Installation

The skill can be installed using the `skills` command:

```bash
npx skills add https://github.com/aws/agent-toolkit-for-aws --skill aws-cdk
```

For other install methods (plugin install, per-agent skills directories, and MCP runtime discovery), refer to the the [upstream skills README on GitHub](https://github.com/aws/agent-toolkit-for-aws/tree/main/skills).

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/skill.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/skill.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)
- Boundary: the command above installs the AWS-published agent skill that is also named `aws-cdk`. It is a different skill from this reference skill (`aws-cdk` in this repository), which holds the AWS CDK Developer Guide pages.
- The source text contains the typo "the the" in the last sentence; it is kept as published.
- Mechanical change (MD037): spaces just inside emphasis markers (`* text*`, `**text **`) were removed; the wording is unchanged.

## Related

- [overview](./README.md)
- [What is the AWS CDK?](./home.md)
- [Troubleshooting common AWS CDK issues](./troubleshooting.md)
