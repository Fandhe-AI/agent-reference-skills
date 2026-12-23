<!-- source: https://platform.claude.com/docs/en/managed-agents/self-hosted/git-repositories / last verified: 2026-12-23 -->

# Git repositories

A session can start with your Git repository cloned in its sandbox. Your server relays the Git traffic and adds your access token on the way, so the token never enters the sandbox. Sessions can use only the Git hosts that you allow.

## Signature / Usage

```yaml
git:
  allowed_hostnames:
    - github.com
  allowed_push_refs:
    - refs/heads/agent/
```

An entry ending in `/` covers every branch under it, so this allows `agent/fix-tests` but not `main`. For read-only access, leave out `allowed_push_refs`. Then, when you create a session, add a `github_repository` resource with the repository's HTTPS URL and an access token (use this type for any Git host; token rotation works as in Accessing GitHub).

## Options / Props

| Need | What to do |
| --- | --- |
| Host resolves to a private address and you control its DNS | Also add it to `git.private_hostnames` without a port |
| Someone else controls its DNS | Use the host's IP address in the allowlist and repository URLs |
| Private certificate authority | Trust the authority, then apply the change |
| Stop pointing agents to `.claude/skills` | `git.repository_skills: false` (agents can still read the files) |

## Notes

- Agents can force push to any branch you allow, which can erase its history. Only your Git host can block a force push, so protect important branches there.
- Anyone who can commit to a repository can instruct the agent through the skills in its `.claude/skills` directory. Check who can commit before you attach it.
- Tell the agent which branch to push to; the server names the allowed branches to the agent only after it refuses a push. The server doesn't refresh a session's clone, so tell the agent to fetch newer commits.
- Check the branch on your Git host before you treat an agent's work as saved: the server's `git push ref` log line can show an `outcome` of `ok` for a push the host rejected.
- Git traffic doesn't use `HTTPS_PROXY`. No SSH or Git LFS; agents can't push tags or delete branches.
- Source: https://platform.claude.com/docs/en/managed-agents/self-hosted/git-repositories.md (fetched 2026-12-23).

## Related

- [Accessing GitHub](../sessions/github.md)
- [Configuration reference](./configuration-reference.md)
- [Troubleshooting](./troubleshooting.md)
