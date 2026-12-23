---
source: https://docs.grok.com/build/agents-window/cloud-agent/setup
---

# Cloud environment setup

Cloud agents run on isolated Ubuntu machines. Configure the environment so the agent has the same repos, tools, dependencies, secrets, and network access a developer would use. Create a new environment in the Cloud Agents dashboard (https://grok.com/dashboard/cloud-agents).

## Signature / Usage

Recommended `.cursor/environment.json` for most Node repos on the default Ubuntu image (`baseInstall` for system tools, `install` for repo dependencies):

```json
{
  "baseInstall": "sudo apt-get update && sudo apt-get install -y build-essential",
  "install": "npm ci",
  "start": "sudo service docker start"
}
```

Point at a prebuilt registry image when the base OS and toolchains are already baked in:

```json
{
  "image": "public.ecr.aws/docker/library/node:22-bookworm",
  "install": "npm ci"
}
```

Adapted (not in the official docs): the official example also sets `"start": "sudo service docker start"`; it is omitted here because that registry image ships neither `sudo` nor a Docker service. Add `start` only for an image that has them.

Repository dependencies (git access to extra repos without cloning them):

```json
{
  "repositoryDependencies": ["github.com/acme/design-tokens"],
  "install": "[ -d ../design-tokens ] || git clone https://github.com/acme/design-tokens.git ../design-tokens; pnpm install"
}
```

The full schema is defined at https://www.cursor.com/schemas/environment.schema.json.

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/setup (retrieved 2026-12-24)
- This is the Grok Build Cloud Agents environment; it is unrelated to Claude Code on the web environments (skill `anthropic-claude-code-surfaces`) and OpenAI Codex cloud environments (skill `openai-codex`).

### Environment setup options

1. Let Grok Build's agent set up its own environment from the Cloud Agents dashboard. The agent installs dependencies, verifies the environment, and creates its first Build. Guided setup also starts from the Agents Window in the desktop app; takes under 10 minutes; you connect GitHub, GitLab, Azure DevOps, or Bitbucket, select repositories, and provide env vars and secrets; progress is visible in a shared terminal session; the environment is saved after a verified, successful Build. Commit the configuration to `.cursor/environment.json` so your whole team benefits.
2. Manually configure the environment with a Dockerfile, specified in a `.cursor/environment.json` file.

Both options let you specify an install script. Grok Build runs it while creating a Build.

### Multi-repo environments

Select multiple repositories when you create the environment. Grok Build clones each selected repo into the agent machine and reuses the environment for future agent runs and automations that use the same repo group. The agent can inspect the full workspace, make coordinated changes, run tests across repos, and open pull requests in the repos it changes. See [repo-access.md](./repo-access.md) for how agents get access to other repos.

### Repository dependencies

List extra repos in `repositoryDependencies` in `.cursor/environment.json`; Grok Build adds them to the agent's git credentials. Your install script or the agent clones the ones it needs. Grok Build adds an entry only when:

- It's on the same host as the environment's main repo, such as `github.com`.
- On GitHub, it has the same owner as that repo, and you can push to it.

Other entries are skipped without an error, so cloning them later fails. Anyone who can edit the file can add repos to every agent's git credentials, so review changes to it like CI configuration.

### Environment resolution order

Grok Build resolves environment configuration by repository or repo group, using the first match:

1. A personal saved environment
2. A team saved environment
3. `.cursor/environment.json` in the repository (single-repo runs only)

A saved environment runs with the configuration saved in it. It reads `.cursor/environment.json` from a repository only when its **environment.json location** points at that file. Environments you create start with the location set to **None (skip environment.json)**. When a cloud agent start creates a saved environment for a single repository that doesn't have one yet, it checks that repository for a committed `.cursor/environment.json`; if valid, the new environment's location points at it. Environment configuration applies to managed Cloud Agents; a run on Self-Hosted Machines uses only the environment's repositories and never reads `.cursor/environment.json`.

### Manual setup with a Dockerfile (advanced)

- Create a Dockerfile to install system-level dependencies, use specific compiler versions, install debuggers, or switch the base OS image.
- Do not `COPY` the full project; Grok Build manages the workspace and checks out the correct commit.
- Edit `.cursor/environment.json` directly to configure runtime settings.
- Use build secrets for private package registries or build-time credentials.
- You configure the environment with a Dockerfile; you do not get direct access to the remote machine.
- Dockerfile builds use layer caching.

Path behavior: the `dockerfile` and `context` paths in `build` are relative to the repository's `.cursor` folder, wherever the environment file lives. A path that already starts with `.cursor`, such as `.cursor/Dockerfile`, is used as written. When you omit `context`, it defaults to `.cursor`. The values `.`, `./`, and `..` are special-cased to mean the repository root rather than `.cursor`, so to `COPY` files that live in `.cursor` with bare filenames, omit `context`. The `install` command runs from your project root.

Builds use the configuration from the environment's default branch. For feature branch changes, commit and push the configuration, then start an agent on the branch.

### Dockerfiles that Grok Build configures (private beta)

Grok Build can configure a Dockerfile-based environment for you by inspecting your repos. Private beta for Enterprise teams; contact your Grok Build account representative or email support@x.ai from your team admin's email address. Computer use is supported for repos with Dockerfiles based on Debian/Ubuntu-based Linux distributions.

### Resource limits

Each cloud agent runs on a default VM profile with limited memory and CPU. On an Enterprise plan, contact support to increase limits for your workspace. Self-serve custom resource configuration is coming soon.

### Start from scratch

Source: https://docs.grok.com/build/agents-window/cloud-agent/setup#start-from-scratch

You can start a cloud agent without a repository or a connected source control provider. Select **Start from scratch** in the repository picker at cursor.com/agents or in the Agents Window, then send your prompt. Grok Build creates a draft Origin repository for the agent in the background, and the agent works in it from the first turn. Needs a plan that includes Cloud Agents and Origin (not Free or Plus); if your team hasn't set up Origin yet, Grok Build points you to Origin setup first; if an admin has turned Origin off, the agent starts without a repository.

- **Save the work to a repository**: select **Create repo** above the agent input. Pick a suggested name or choose **Other** (letters, digits, hyphens, underscores, up to 100 characters). On a team choose **Private** (only you) or **Internal** (anyone on your team can view and edit), then **Create Origin repo**. The repository appears at cursor.com/codebase.
- **Preview the running app**: in the Agents Window open the **Forwarded Ports** menu in the editor panel. Ports appear under **Detected**; turn on **Auto-Forward Ports** or enter a port number. Select **Open in internal browser** to preview, and use Design Mode to point at elements.
- **Publish to a live URL**: connect a Vercel account and select **Publish** above the agent input (**Add Vercel** is offered if the plugin isn't added). The agent links the repository to a Vercel project, deploys the default branch, and replies with the deployment URL; later commits to the default branch deploy on their own. Requires a Vercel account; on a team, a Vercel team on a plan above Hobby.

### Install script

The install script was previously called the update script in the dashboard and docs. Grok Build runs the install script (`install` in `environment.json`) when it creates a Build, so work like installing dependencies, generating code, compiling artifacts, and warming disk caches is ready before an agent starts. Install scripts can read agent metadata (see [agent-metadata.md](./agent-metadata.md)) and mint OIDC tokens (see [identity-oidc.md](./identity-oidc.md)).

- The install script must be idempotent. It runs for every Build and may run on previously prepared disk state.
- Builds preserve disk state only. Running processes, exported shell variables, and in-memory caches don't continue into an agent run. Start services with `start` or `terminals`.
- A failed Build doesn't replace the active Build; agents continue to start from the most recent successful environment. Open the environment's **Builds** tab to inspect logs, start an agent from the failed Build, or select another successful Build.
- Keep long-running processes out of `install`. Put Docker, databases, tunnels, and dev servers in startup commands.

### Startup commands

After an agent boots from a Build, Grok Build runs the `start` command and then any configured `terminals`. You can skip `start` in many repos. If your environment depends on Docker, add `sudo service docker start` in `start`. `terminals` are for app code processes; these run in a `tmux` session shared by you and the agent.

### Add cloud-specific instructions to AGENTS.md

Cloud agents read `AGENTS.md` files. Add a dedicated section for Cloud-only setup and testing instructions, with a title such as `Cursor Cloud specific instructions`. `AGENTS.md` here is read by Grok Build; other tools such as Codex (`openai-codex`) and OpenCode (`opencode-usage`) also read the file name but are separate products.

## Related

- [setup-secrets-iam.md](./setup-secrets-iam.md)
- [setup-network-recipes.md](./setup-network-recipes.md)
- [builds.md](./builds.md)
- [repo-access.md](./repo-access.md)
