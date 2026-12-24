---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/branch/index.html
---

# branch

## Signature / Usage

### Description

Inspect and delete the branches of an app environment’s backend. A branch holds its own copy of the backend data.

Amplify names and creates branches, so there is no `create`. A deployment runs against the branch Amplify picks for it, and Amplify creates that branch the first time a deployment needs it: `production` in the production environment, and in any other environment `source-upload` for a source upload (every `deploy` from this CLI) and, for a git push, the sanitized git branch name of the push. `deploy --branch-arn` deploys against a branch that already exists instead. Use `list` to see them, `get` for one branch’s detail and backend URL, and `delete` to remove a branch and its data.

### Synopsis

```
branch
```

### Options

*None*

### Available Commands

- [delete](./branch-delete.md)
- [get](./branch-get.md)
- [list](./branch-list.md)

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/branch/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/branch/index.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The links under `### Available Commands` are rewritten to the files of this skill.

## Related

- [amplifygen3](./amplifygen3.md)
- [branch-delete](./branch-delete.md)
- [branch-get](./branch-get.md)
- [branch-list](./branch-list.md)
