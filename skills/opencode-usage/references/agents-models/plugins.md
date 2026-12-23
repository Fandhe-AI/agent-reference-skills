---
source: https://opencode.ai/docs/plugins/
---

# Plugins

Add published packages, versioned packages, scoped packages, or local plugin directories to `opencode.json(c)`. This page covers installing and controlling plugins as a user.

## Signature / Usage

### Configure

```jsonc
// opencode.jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "plugins": [
    "opencode-acme-plugin",
    "opencode-acme-plugin@1.2.0",
    "@acme/opencode-plugin",
    "./plugins/local",
    "../shared/plugin",
    "/absolute/path/plugin",
    "file:///home/me/plugins/local",
    {
      "package": "@acme/opencode-plugin",
      "options": {
        "agent": "reviewer",
        "strict": true,
      },
    },
  ],
}
```

Relative paths resolve from the config file containing the entry.

Configured local paths must be directories. A path to a single file is skipped. See [Load](https://opencode.ai/docs/build/plugins/#load) for how OpenCode finds each part in a directory.

Plugin arrays from applicable config files are applied from lowest to highest precedence instead of replacing one another.

```text
~/.config/opencode/opencode.jsonc
./opencode.jsonc
./.opencode/opencode.jsonc
```

### Discover

OpenCode also loads direct `.ts` and `.js` files and immediate plugin package directories from every discovered `.opencode/plugins/` directory.

```text
.opencode/
└── plugins/
    ├── concise.ts
    ├── reviewer.js
    └── acme-package/
```

Global plugins use the same discovery layout under the OpenCode config directory.

```text
~/.config/opencode/plugins/
```

A `plugins/` directory beside a project-root `opencode.json(c)` is not discovered automatically; configure its plugin directories explicitly or move it under `.opencode/`.

```jsonc
// opencode.jsonc
{
  "plugins": ["./plugins/local"]
}
```

### Control

Plugin entries are processed in order. Prefix an ID or wildcard with `-` to disable it, use `*` for every plugin, and use `.*` to match an ID prefix. A later ID re-enables a plugin.

```jsonc
// opencode.jsonc
{
  "plugins": ["*", "-opencode.provider.*", "opencode.provider.openai", "-acme.reviewer"]
}
```

To disable the notice added to new forks, add `"-opencode.fork-notice"` to `plugins`.

Two built-in plugins ignore removals so that a repository cannot switch off [policy](https://opencode.ai/docs/policies/) enforcement: `opencode.config.policy` and `opencode.provider.opencode`, the Console connection that delivers organization policy.

### Manage

Install, list, check, update, or remove global package plugins with the CLI.

```sh
opencode plugin add opencode-acme-plugin@1.2.0
opencode plugin list
opencode plugin list --builtin
opencode plugin check
opencode plugin update
opencode plugin update opencode-acme-plugin
opencode plugin remove opencode-acme-plugin@1.2.0
```

`plugin check` checks server, GUI-only, and TUI-only package plugins for updates. `plugin update` updates every outdated package; pass a configured package target to check or update only that package. Local plugins and exact package revisions are skipped.

Package installation accepts npm names with versions, tags, or ranges, plus npm-compatible Git package specifications. Git repositories can use hosted shortcuts, HTTPS, or SSH, including private repositories available through your existing Git credentials.

```sh
opencode plugin add @acme/opencode-plugin@latest
opencode plugin add github:acme/opencode-plugin
opencode plugin add git+ssh://git@github.com/acme/opencode-plugin.git#main
opencode plugin add 'github:acme/plugins#main::path:packages/opencode-plugin'
```

Branches, tags, complete commit hashes, and npm's `::path:` repository-subdirectory selectors are supported. Configure local paths directly; tarball and npm alias targets are not accepted by `plugin add`.

A package updates itself when it names what to follow: `name@latest`, a version range such as `name@^1.2.0`,
`name@~1.2.0`, `name@1.x` or `name@>=1.2.0 <2`, a Git branch such as `github:acme/plugin#main`, or a Git `semver:` range.
OpenCode checks it on startup and every 24 hours, installs a newer version, and reloads it. A range only moves to versions
inside it. If the new version fails to load, the previous one keeps running and stays installed.

A bare name (`name`) or repository (`github:acme/plugin`) stays on the version it installed. So do other npm tags such as
`name@next` and Git tags. `plugin check` still reports their updates and `plugin update` installs them. Exact versions and
commit hashes are pinned.

### Reload

Changes under watched config directories reload automatically. Server startup loads cached package plugins immediately, installs missing packages in the background, and checks unpinned npm and Git plugins for updates. Exact npm versions and full Git commit hashes stay pinned. Changes to unwatched local dependencies may still require restarting OpenCode.

```sh
touch .opencode/plugins/concise/index.ts
opencode service restart
```

### Desktop

A plugin that exports `./gui-experimental` pointing at `plugin.toml` also adds panels, commands, or settings to OpenCode
Desktop. The app loads GUI plugins from your global `opencode.json(c)`, from active local project `opencode.json(c)`
files after you approve them, and from local folders such as `~/.config/opencode/plugins`.

```jsonc
// ~/.config/opencode/opencode.jsonc
{
  "plugins": ["opencode-acme-plugin"],
}
```

**Settings > Extensions > Plugins** lists them when the app's own server is selected. A plugin's switch turns off only its desktop UI, and **Reload** loads it again after a failure. To turn off the whole plugin, add `-` and its ID to `plugins`, for example `"-acme"`.

### Terminal

TUI-only plugins are configured separately and remain active when connected to a remote server.

```json
{
  "plugins": ["opencode-acme-cli"]
}
```

(File: `cli.json`.)

## Notes

- Source: https://opencode.ai/docs/plugins/ (tag v2.6.7, commit e78283a, retrieved 2026-12-23)
- Plugin development (tools, hooks, integrations, commands, agents, and the plugin API) is out of scope for this skill; see the official guide at https://opencode.ai/docs/build/plugins/.
- Plugins run with your user privileges; install only packages and Git sources you trust.
- OpenCode plugins are distinct from Claude Code plugins (anthropic-claude-code-extend).

## Related

- [Providers](./providers.md)
- [Agents](./agents.md)
- [Commands](./commands.md)
