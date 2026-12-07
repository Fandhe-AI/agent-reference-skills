---
source: https://docs.grok.com/build/agents-window/origin/pull-requests
---

# Origin pull requests

Open a repository at cursor.com/codebase and select the **Pull Requests** tab to see open pull requests and review one.

## Signature / Usage

Push a branch to Origin, then open a pull request against the base branch:

```bash
git checkout -b my-change
git push -u origin my-change
```

From the repository **Code** tab, use the create-pull-request flow after your branch is on Origin. Grok Build cloud agents can also open pull requests as part of a task.

### Pull request page tabs

- **Activity**: opens, comments, reviews, status changes, and other activity in order
- **Commits**: commits in the pull request; open one to inspect its diff
- **Checks**: check runs and status for the branch; results appear as checks report for the head commit
- **Changes**: the file diff; comment on lines and leave reviews from the diff, or switch to **Tour** for a guided walkthrough with Code Tours

You can request reviewers, leave reviews, comment on the pull request or on individual lines, and merge once reviews and CI are satisfied. Origin surfaces merge conflicts so you can resolve them before merging.

## Notes

- When the repository's rules require reviews, a **Request Changes** review from someone with write access blocks merging. To unblock it, that reviewer approves, or someone with write access dismisses the review.
- On a repository mirrored from GitHub, the **Pull Requests** tab shows GitHub pull requests, reviewable in the Agents Window; GitHub stays the source of truth. Cloud agents attached to a mirrored repo open GitHub pull requests. Branches named `origin/...` stay on Origin and are not GitHub pull request heads; push those with `origin push local`.
- Pull requests opened on a repository created directly on Origin stay on Origin and are not mirrored anywhere.
- Source: https://docs.grok.com/build/agents-window/origin/pull-requests (retrieved 2026-12-07)

## Related

- [Code tours](./code-tours.md)
- [Pull request CLI commands](./cli-pull-requests.md)
- [Clone, push & pull](./git.md)
