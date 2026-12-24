---
source: https://dev.meta.ai/docs/muse-code/permissions#trust-scopes
---

# Grant trust at the right scope

When a stage holds, you choose how much trust to grant. The first time you open a workspace, Muse Code asks whether to trust it.

## Signature / Usage

```bash
--trust-workspace
```

## Options / Props

| Choice | Effect |
|--------|--------|
| Allow once | Run this stage one time only. Muse Code saves nothing |
| Always allow in this workspace | Save a rule for this command's prefix, scoped to this workspace root. The rule does not apply to other projects, and it does not cover a different command |
| Reject | Deny the whole command |

## Notes

- Prefix rules apply by specificity. A deny rule always overrides an allow rule, whatever the specificity.
- You cannot save an interpreter prefix such as `python`, `bash`, or `node` as a broad allow, because everything after the interpreter is arbitrary code.
- When you trust a workspace, Muse Code loads its project-local skills, rules, and hooks. Muse Code remembers this trust for each workspace root.
- The configuration page lists `--trust-workspace` as a permissions and sandbox launch flag. The changelog (1.4.4) says it only decides whether the workspace's skills and rules load. Whether the flag also saves the trust for later runs is not stated.
- Source: https://dev.meta.ai/docs/muse-code/permissions (retrieved 2026-12-24)
- Source: https://dev.meta.ai/docs/muse-code/configuration (retrieved 2026-12-24)
- Source: https://dev.meta.ai/docs/muse-code/changelog (retrieved 2026-12-24)

## Related

- [Shell command stage review](./shell-stage-review.md)
- [Project instructions with AGENTS.md](./project-instructions-agents-md.md)
