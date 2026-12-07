---
source: https://docs.grok.com/build/agents-window/origin/create-repository
---

# Create an Origin repository

Create an empty Origin repository from the web UI, or ask a Grok Build agent to create one. Then clone it and push with git. If the code already lives on GitHub, mirror it instead.

## Signature / Usage

Push your first commit after creating an empty repo in the UI:

```bash
git clone https://origin.cursor.com/{owner}/{repo}.git
cd {repo}
# add your files
git add .
git commit -m "Initial commit"
git push -u origin main
```

If you already have a local project:

```bash
cd your-project
git remote add origin https://origin.cursor.com/{owner}/{repo}.git
git push -u origin main
```

### Create in the UI

From cursor.com/codebase:

1. Select **New**
2. In the **New Repo** dialog, enter a **Repo Name**. If the repo will be owned by a team codebase, also choose **Internal** or **Private** visibility. Repos owned by a personal account are always created as private, so the visibility chooser is not shown.
3. Select **Create Repo**

After creation, open the repo to copy the clone URL from the green **Code** button.

### Sync from GitHub

Select **Sync from GitHub** on the codebase home instead of **New**. Choose the GitHub organization and repository, then confirm the sync.

### Create with a Grok Build agent

Ask the agent in the Agents Window to create a repo on Origin; it can install the Origin CLI, sign in, create the repo, set the remote, and push. Agents use the same permissions as your Grok Build account. You need access to Origin code storage for the create to succeed.

### Team-owned repos

- **Internal**, visible to anyone on your team with access to the codebase
- **Private**, visible only to members granted access directly or through codebase permissions
- After creation, manage visibility and per-repo access from the repository **Settings** tab.

### Personal repos

- Always **Private** and visible only to you by default.
- To share a personal repo, open the repo, go to **Settings**, then **Collaborators**, and invite people.

## Notes

- Cloud agents can work against existing Origin repositories: clone, branch, commit, and push. On a repo created on Origin they can open Origin pull requests; on a mirrored GitHub repo they open GitHub pull requests.
- Source: https://docs.grok.com/build/agents-window/origin/create-repository (retrieved 2026-12-07)

## Related

- [Mirror a GitHub repository](./mirror-github.md)
- [Install the CLI](./cli-install.md)
- [Settings](./settings.md)
