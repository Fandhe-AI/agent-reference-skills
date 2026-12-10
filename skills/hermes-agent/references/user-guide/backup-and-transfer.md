# Backup & Transfer

Settings -> Backup & Transfer in Hermes Desktop (and the Webapp) backs up your whole agent to one file, or replaces one of your Hermes Cloud agents with this agent (undoable); `hermes cloud` does the transfer over SSH.

## Signature / Usage

```bash
hermes cloud list                          # your Hermes Cloud agents
hermes cloud transfer                      # pick one to replace, or create a new one
hermes cloud transfer --agent my-agent     # replace this cloud agent
hermes cloud transfer --new my-agent       # create a cloud agent and move into it
hermes cloud undo --agent my-agent --archive <undo point>
```

By hand:

Adapted (not in the official docs): `--messaging-off --routines-paused` added to the restore, matching the flags the automatic transfer uses, so copied bot tokens and scheduled jobs do not run twice.

```bash
hermes backup -o my-agent.zip                 # on this computer
# copy my-agent.zip to the cloud agent, then on it:
hermes import my-agent.zip --keep-host --messaging-off --routines-paused   # prints the undo point
hermes import <undo point> --force --keep-host   # undo
```

## Options / Props

| Command / option | Description |
|------------------|-------------|
| `hermes backup` | Save the whole Hermes home to a zip (every agent, memory, persona, skills, conversations, scheduled jobs, settings, and keys and logins: `.env`, `auth.json`); keep it private |
| `hermes import <zip>` | Restore a backup |
| `hermes import --keep-host` | Replace an agent but keep its host's setup; the cloud restore also uses `--messaging-off --routines-paused` |
| `hermes cloud transfer --agent <name>` / `--new <name>` | Replace an existing cloud agent / create one and move into it (`--new` checks with Nous Portal that your team can create an agent, states the daily cost, waits until it runs) |
| `hermes cloud transfer --yes` | Skip the confirmation (scripts) |
| `hermes cloud undo --agent <name> --archive <undo point>` | Restore the cloud agent from its undo point |

## Notes

- Settings -> Backup & Transfer: **Back up** runs `hermes backup` on the agent Settings shows and asks where to save the zip. **Transfer to Hermes Cloud**: sign in to Nous Portal if asked, pick the agent to replace, tick **I understand this replaces <agent>**, click **Replace <agent>**. On a Webapp that Hermes Cloud itself serves the section is called **Backup** and has only the backup.
- Flow: Hermes checks the cloud agent can receive a transfer (an older one says it needs a Hermes update), backs up this agent, copies it a few megabytes at a time, and the cloud agent restores it with `hermes import --keep-host --messaging-off --routines-paused`. Once its gateway has finished what it was doing, and before changing anything, the cloud agent backs itself up; that backup is the undo point. **Cancel** is available while backing up and copying, not once the restore has started.
- Comes over: memory, persona (SOUL.md), skills, conversations, scheduled jobs, every agent, settings, and API keys and logins other than Nous Portal. It replaces the agent: what the backup lacks is removed (an agent that exists only on the cloud side stays). Never removed: the cloud agent's workspace and its own dotfiles (`.ssh`, `.gitconfig`, `.config`).
- The cloud agent keeps its Nous Portal sign-in, model and provider, Hermes Cloud tools (web, images, voice), dashboard sign-in and scheduler settings.
- Messaging bots arrive switched off on the cloud agent (a bot token can be used by only one running Hermes); switch each over on the **Messaging** page. Routines arrive paused; move each on the **Routines** page (a paused routine starts at its next scheduled time when resumed; missed runs are not caught up).
- **Undo** on the done screen restores the cloud agent from its undo point and removes what the transfer added; after a part-way failure the error screen offers **Undo** (always the first undo point) as well as **Retry**. **Start again** returns to the agent list.
- Webapp sign-in uses this install's own Nous Portal sign-in (Settings -> Providers). If the browser is on another computer, the sign-in ends on an address that computer cannot open; paste it into the field the section shows. **New cloud agent** opens Nous Portal; Desktop cannot create agents yet (`hermes cloud transfer --new` can).
- On a headless machine (VPS) `hermes cloud` uses this install's Nous Portal sign-in; if you signed in before the command existed, run `hermes auth add nous` again and keep **Open, create and start your Hermes Cloud machines** ticked. A stopped or sleeping cloud agent is started first; the command prints the undo point and the exact `hermes cloud undo` line when it finishes or when a restore fails part-way.
- Adapted from the official docs: the manual `hermes import` example omits `--messaging-off --routines-paused`, which the automatic transfer uses; the flags are added so a manual restore also leaves bots off and routines paused (resume them individually on the new agent).
- Source: https://hermes-agent.nousresearch.com/docs/user-guide/backup-and-transfer (v1.0.0, retrieved 2026-12-09)

## Related

- [desktop.md](./desktop.md)
- [profiles.md](./profiles.md)
