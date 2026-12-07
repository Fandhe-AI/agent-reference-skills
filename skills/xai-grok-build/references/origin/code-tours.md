---
source: https://docs.grok.com/build/agents-window/origin/code-tours
---

# Code tours

Code Tours walk you through a pull request in the order that makes sense to review it. Grok Build reads the diff, groups related changes, and explains each group next to its code. Every pull request on Origin has a tour on its **Changes** tab.

## Signature / Usage

Open a tour: open the pull request at cursor.com/codebase (**Pull Requests**), then on the **Changes** tab select **Tour** in the **Diff** / **Tour** control, or press `T`. Press `T` again to go back to the diff.

Ask Grok Build about a tour: select **+** next to a section heading, or select text and choose **Add to chat**, or press `Cmd I` / `Ctrl I`.

```text
Cmd I
Ctrl I
```

### Customize a tour

Open the **Generate custom tour** menu next to the tour's title to start with the highlights, choose which files the tour covers, set the depth, and add your own instructions. For GitHub pull requests in a mirrored repository, everything except highlights is available. To tour part of the history, pick a version, a commit, or a range in the version picker; **Changes since your last review** shows only what changed since you last reviewed.

### Navigation

- Jump to a section with the short lines at the top left of the tour.
- Copy a section link with the link icon next to a heading.
- Mark a section reviewed with its checkbox (the **Diff** view keeps the same progress).
- Test files start collapsed; deleted, generated, and binary files may too.

## Notes

- Tours are written ahead of time only for repositories created on Origin and owned by a team: in the background when a pull request opens (including drafts) and when new commits are pushed. Otherwise Grok Build writes it on the spot when opened. Pull requests too large show **Too large for a tour** with a **View files** button.
- New commits: a new tour is written in the background and **Updating…** appears; select **See latest** when viewing an earlier version.
- Usage and billing: pre-written tours don't count toward usage. A tour written because you opened it or asked counts toward Grok Build usage like an agent request; reading an existing one doesn't. Writing a tour on demand requires a paid Grok Build plan (free or trial plans can read existing tours). A cloud agent editing a tour counts toward the agent's usage.
- Privacy: follows the Privacy Mode of the repository owner. To write a tour, Grok Build sends the pull request's diff and description to a model. The tour is saved with the pull request and anyone who can see the pull request can read it.
- GitHub pull requests in a mirrored repository get tours too, with fewer features. A cloud agent working on the pull request can also edit the tour.
- Source: https://docs.grok.com/build/agents-window/origin/code-tours (retrieved 2026-12-07)

## Related

- [Pull requests](./pull-requests.md)
- [Browse & search](./browse.md)
- [Origin overview](./overview.md)
