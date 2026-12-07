---
source: https://docs.grok.com/build/agents-window/cloud-agent/repo-access
---

# Access other repositories

Cloud Agents and Projects can get access to repos and environments beyond their own while they work, so a change to a web app and the API it calls can happen in one piece of work.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/agents-window/cloud-agent/setup (repository dependencies, the starting access every agent has):

```json
{
  "repositoryDependencies": ["github.com/acme/design-tokens"],
  "install": "[ -d ../design-tokens ] || git clone https://github.com/acme/design-tokens.git ../design-tokens; pnpm install"
}
```

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/repo-access (retrieved 2026-12-07)
- Every cloud agent starts with the repos in its environment: one repo, several repos, or repository dependencies.
- When a Cloud Agent or Project needs another repo or environment, it asks for access first. **Repos** are allowed automatically when you can push to them. **Environments** are allowed automatically when you can use them and they have a name in the Cloud Agents dashboard. **Self-hosted machines and pools** need your approval in the agent's chat, unless your team turns on **Automatically allow agents to use self-hosted machines**.
- Access covers the whole Cloud Agent or Project, including agents it starts later, and lasts until you remove it. To see or remove access, open the **Run on** menu next to the chat input in the Agents Window.
- Example: a Cloud Agent in `acme/web` needs a new endpoint in `acme/api`; it gets access to `acme/api`, then starts an agent there.
- Security: access is consent; a Cloud Agent or Project can reach any repo you can push to, so give them tasks from sources you trust. An agent started on another repo runs that repo's hooks, with the machine's git credentials and the environment's secrets.

## Related

- [setup.md](./setup.md)
- [settings.md](./settings.md)
- [self-hosted.md](./self-hosted.md)
