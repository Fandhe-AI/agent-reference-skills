---
source: https://docs.aws.amazon.com/cli/latest/reference/agent-registry/uninstall-skill.html
---

# uninstall-skill

## Signature / Usage

### Description

Uninstalls a skill installed with `install-skill` from the skills folder of every detected AI coding agent, the agent named by `--agent`, or `--target-directory`.

Only a skill that `install-skill` installed is uninstalled, from any registry: the folder must be a direct child of the skills folder, must not be a symbolic link, and must have a `SKILL.md` and a readable `.agent-registry-skill.json` at its root. Any other folder is skipped. Symbolic links inside it are removed, never followed. The command asks once, listing every folder it will remove and where each came from, and exits non-zero if any folder was skipped, refused or could not be removed.

This command works on the local file system only. It makes no network calls and needs no credentials.

### Synopsis

```
  uninstall-skill
--name <value>
[--agent <value>]
[--target-directory <value>]
[--yes]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

### Examples

**Example 1: To uninstall a skill from every detected AI coding agent**

The following `uninstall-skill` example uninstalls the pdf-extract skill from every detected AI coding agent that it was installed for. The `--yes` option skips the confirmation prompt.

```bash
aws agent-registry uninstall-skill \
    --name pdf-extract \
    --yes
```

Output:

```
Claude Code: Uninstalled pdf-extract from /home/user/.claude/skills (installed from registry a1b2c3d4e5f6g7h8, record r1s2t3u4v5w6)
Kiro: Uninstalled pdf-extract from /home/user/.kiro/skills (installed from registry a1b2c3d4e5f6g7h8, record r1s2t3u4v5w6)
```

For more information, see [AWS Agent Registry](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/registry.html) in the *Amazon Bedrock AgentCore Developer Guide*.

**Example 2: To uninstall a skill from a specific AI coding agent**

The following `uninstall-skill` example uninstalls the pdf-extract skill only from Kiro, after asking for confirmation.

```bash
aws agent-registry uninstall-skill \
    --name pdf-extract \
    --agent kiro
```

Output:

```
Remove /home/user/.kiro/skills/pdf-extract (from registry a1b2c3d4e5f6g7h8, record r1s2t3u4v5w6)? [y/N]: y
Kiro: Uninstalled pdf-extract from /home/user/.kiro/skills (installed from registry a1b2c3d4e5f6g7h8, record r1s2t3u4v5w6)
```

For more information, see [AWS Agent Registry](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/registry.html) in the *Amazon Bedrock AgentCore Developer Guide*.

**Example 3: To uninstall a skill from a specific directory**

The following `uninstall-skill` example uninstalls the pdf-extract skill from a directory that it was installed into with `install-skill --target-directory`.

```bash
aws agent-registry uninstall-skill \
    --name pdf-extract \
    --target-directory /home/user/my-project/skills \
    --yes
```

Output:

```
Uninstalled pdf-extract from /home/user/my-project/skills (installed from registry a1b2c3d4e5f6g7h8, record r1s2t3u4v5w6)
```

For more information, see [AWS Agent Registry](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/registry.html) in the *Amazon Bedrock AgentCore Developer Guide*.

## Options / Props

### Options

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--name` | string | yes | The skill to uninstall: the name of its directory in the skills folder, as printed by `install-skill` . The name must be a valid skill name under the Agent Skills specification (at most 64 lowercase letters, digits and hyphens, with no hyphen at the start or end and no two hyphens in a row) or, for an older skill, at most 64 letters, digits, dots, underscores and hyphens, beginning with a letter or digit. The command refuses any other name before it looks at the file system. |
| `--agent` | string | no | The agentic tool to target. If not set, the operation applies to all detected tools. Valid values: claude-code, cline, codex, cursor, devin, gemini-cli, kiro, openclaw, opencode, pi, windsurf, universal. Cannot be combined with `--target-directory` . |
| `--target-directory` | string | no | Directory the skill was installed into with `install-skill --target-directory` , instead of the skills folders of the detected agents. Cannot be combined with `--agent` . |
| `--yes` | boolean | no | Uninstall without prompting for confirmation. Required when standard input is not a terminal. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/agent-registry/uninstall-skill.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/agent-registry/uninstall-skill.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are listed in `## Options / Props` as a table; the source lists them as prose, so the text is kept verbatim in the Description column (extra lines joined with `<br>`) and the syntax blocks follow the table.
- The `--agent` option names claude-code, codex and opencode, and the Agent Skills (`SKILL.md`) they load are covered by `anthropic-claude-code-extend`, `openai-codex` and `opencode-usage`; the Google Cloud Agent Registry is a different product, covered by `gcp-agent-platform`.
- This command deletes the installed skill folder (the source describes a confirmation prompt); check the target before running it.

## Related

- [cli-service-customizations](./README.md)
- [agent-registry-install-skill](./agent-registry-install-skill.md)
- [agent-registry-list-skills](./agent-registry-list-skills.md)
- [agent-registry-sign-out](./agent-registry-sign-out.md)
