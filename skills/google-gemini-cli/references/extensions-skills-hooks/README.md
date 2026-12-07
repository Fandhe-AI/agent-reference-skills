# extensions-skills-hooks

| Name | Description | Path |
| --- | --- | --- |
| gemini extensions commands | The gemini extensions group: install, update, enable, disable, scaffold, and link extensions | [extension-manage-commands.md](./extension-manage-commands.md) |
| gemini-extension.json manifest | Manifest each extension needs in its root directory | [extension-manifest.md](./extension-manifest.md) |
| Extension settings and environment sanitization | User-provided settings such as API keys stored in an extension .env file, with environment sanitization | [extension-settings.md](./extension-settings.md) |
| Extension contents: commands, hooks, skills, sub-agents | What an extension directory can bundle, and how command name conflicts resolve | [extension-contents.md](./extension-contents.md) |
| Extension policy engine rules | Policy rules and safety checkers an extension contributes via .toml files in a policies directory | [extension-policy-engine.md](./extension-policy-engine.md) |
| Extension themes | Custom themes an extension provides in the themes array of gemini-extension.json | [extension-themes.md](./extension-themes.md) |
| Extension best practices | Guidance for developing, securing, releasing, testing, and troubleshooting extensions | [extension-best-practices.md](./extension-best-practices.md) |
| Release extensions | Releasing through a Git repository or GitHub Releases, and listing in the extension gallery | [extension-releasing.md](./extension-releasing.md) |
| Migrate an extension repository and how updates work | Moving users to a new repository with migratedTo, and how extension updates are detected | [extension-migrate-and-updates.md](./extension-migrate-and-updates.md) |
| Agent Skills overview | Agent Skills extend the CLI with on-demand expertise and workflows, based on the Agent Skills open standard | [agent-skills-overview.md](./agent-skills-overview.md) |
| Managing Agent Skills | Managing skills with /skills in a session or gemini skills in the terminal | [agent-skills-management.md](./agent-skills-management.md) |
| Creating Agent Skills | Creating a skill with the built-in skill-creator or manually, with SKILL.md and optional resources | [creating-agent-skills.md](./creating-agent-skills.md) |
| Agent Skill best practices | Design principles for high-quality, reliable Agent Skills | [agent-skills-best-practices.md](./agent-skills-best-practices.md) |
| activate_skill tool | Loads specialized expertise and resources when they are relevant to a request | [activate-skill-tool.md](./activate-skill-tool.md) |
