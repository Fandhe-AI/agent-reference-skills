---
source: https://docs.aws.amazon.com/cli/latest/reference/agent-registry/sign-out.html
---

# sign-out

## Signature / Usage

### Description

Signs out of registries that use a custom JWT authorizer. For each cached `--authorizer JWT` sign-in, the command revokes the refresh token at the identity provider and then deletes the sign-in from the token cache in `~/.aws/agent-registry/cache`.

If the sign-in has no refresh token, or the identity provider does not advertise a revocation endpoint, the command deletes the sign-in, reports why it did not revoke the refresh token, and succeeds. If a revocation request fails, the command still deletes the sign-in, so later commands sign in again, but keeps the refresh token in `~/.aws/agent-registry/cache/pending-revocation` and exits with status 1. The CLI never signs in or refreshes with a kept refresh token. Each later `sign-out` for the registry first retries the revocations kept for it, removes each refresh token it revokes, and exits with status 1 if it cannot revoke one. If the command cannot keep the refresh token, it leaves the sign-in in place so that a later `sign-out` can retry the revocation. With `--all`, the command retries every kept revocation, signs out of every registry, and exits with status 1 if any revocation fails. The command never deletes a file of kept refresh tokens that it cannot read, or whose contents don’t match its name, and reports it instead. Such a file makes `--all` exit with status 1, and makes `--registry-id` exit with status 1 if the file is named for that registry, at any endpoint, even with `--endpoint-url`. For any other such file, `--registry-id` only warns. The command does not affect a token that you export as `AWS_BEARER_TOKEN_AGENT_REGISTRY`.

This command sends no requests to AWS and needs no AWS credentials.

### Synopsis

```
  sign-out
[--registry-id <value>]
[--all]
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

**Example 1: To sign out of a registry**

The following `sign-out` example revokes the refresh token of the cached sign-in for the specified registry at its identity provider, and then deletes the sign-in from this computer.

```bash
aws agent-registry sign-out \
    --registry-id a1b2c3d4e5f6g7h8
```

Output:

```
Registry a1b2c3d4e5f6g7h8 at https://agent-registry.us-west-2.api.aws: revoked the refresh token; removed the sign-in.
```

For more information, see [AWS Agent Registry](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/registry.html) in the *Amazon Bedrock AgentCore Developer Guide*.

**Example 2: To sign out of every registry**

The following `sign-out` example signs out of every registry that has a cached sign-in on this computer.

```bash
aws agent-registry sign-out \
    --all
```

Output:

```
Registry a1b2c3d4e5f6g7h8 at https://agent-registry.us-west-2.api.aws: revoked the refresh token; removed the sign-in.
Registry b9c8d7e6f5g4h3i2 at https://agent-registry.us-west-2.api.aws: revoked the refresh token; removed the sign-in.
```

For more information, see [AWS Agent Registry](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/registry.html) in the *Amazon Bedrock AgentCore Developer Guide*.

**Example 3: To retry a revocation that failed**

The following `sign-out` example signs out of a registry when the request to revoke the refresh token fails. The command still deletes the sign-in, keeps the refresh token so that the revocation can be retried, and exits with status 1.

```bash
aws agent-registry sign-out \
    --registry-id a1b2c3d4e5f6g7h8
```

Output:

```
Registry a1b2c3d4e5f6g7h8 at https://agent-registry.us-west-2.api.aws: could not revoke the refresh token (HTTP 503 from the identity provider). Removed the sign-in from this machine and kept the refresh token so the revocation can be retried: run aws agent-registry sign-out --registry-id a1b2c3d4e5f6g7h8 again.
```

Running the same command again retries the revocation. When it succeeds, the command deletes the kept refresh token and exits with status 0.

```bash
aws agent-registry sign-out \
    --registry-id a1b2c3d4e5f6g7h8
```

Output:

```
Registry a1b2c3d4e5f6g7h8 at https://agent-registry.us-west-2.api.aws: revoked a refresh token that an earlier sign-out could not revoke.
```

For more information, see [AWS Agent Registry](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/registry.html) in the *Amazon Bedrock AgentCore Developer Guide*.

## Options / Props

### Options

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--registry-id` | string | no | The id or ARN of the registry to sign out of. The command retries every revocation kept for the registry and removes every cached sign-in for it, whatever the endpoint. With `--endpoint-url` , it acts only on the endpoint that the URL resolves to. Specify either this or `--all` . |
| `--all` | boolean | no | Retry every kept revocation, sign out of every registry, and delete any cache file that an unfinished write left behind. Specify either this or `--registry-id` . |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/agent-registry/sign-out.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/agent-registry/sign-out.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are listed in `## Options / Props` as a table; the source lists them as prose, so the text is kept verbatim in the Description column (extra lines joined with `<br>`) and the syntax blocks follow the table.
- The `--agent` option names claude-code, codex and opencode, and the Agent Skills (`SKILL.md`) they load are covered by `anthropic-claude-code-extend`, `openai-codex` and `opencode-usage`; the Google Cloud Agent Registry is a different product, covered by `gcp-agent-platform`.
- This command removes the cached sign-in, as described in the source.

## Related

- [cli-service-customizations](./README.md)
- [agent-registry-install-skill](./agent-registry-install-skill.md)
- [agent-registry-list-skills](./agent-registry-list-skills.md)
- [agent-registry-uninstall-skill](./agent-registry-uninstall-skill.md)
