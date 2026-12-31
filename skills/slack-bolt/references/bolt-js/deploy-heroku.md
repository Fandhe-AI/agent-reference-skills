---
source: https://docs.slack.dev/tools/bolt-js/deployments/heroku
---

# Deploying to Heroku

Add a `Procfile`, set the credentials as config vars and push with Git.

## Signature / Usage

`Procfile` for an HTTP app:

```yaml
web: node app.js
```

For Socket Mode (no listening port):

```yaml
worker: node app.js
```

Create, configure and deploy, replacing the `<...>` placeholders with your values:

Adapted (not in the official docs): the placeholder arguments are quoted.

```shell
heroku login
heroku create my-unique-bolt-app-name
heroku config:set SLACK_SIGNING_SECRET="<your-signing-secret>"
heroku config:set SLACK_BOT_TOKEN="xoxb-<your-bot-token>"
git push heroku main
heroku ps:scale web=1
heroku info
```

## Notes

- Corrected from the official docs: unquoted `<` and `>` are shell redirections, so the `config:set` lines failed as written.
- Heroku deploys pushes to `master` or `main` only.
- The Request URL is the web address plus `/slack/events`; set it under **Interactivity & Shortcuts** and **Event Subscriptions**.
- Sleeping Eco dynos can make URL verification fail; retry immediately.
- Dynos incur usage; destroy the app when finished.
- Existing apps must listen on Heroku's port.
- Secrets typed into `heroku config:set` can stay in shell history; keep real values out of scripts and shared logs.
- The commands above scale the HTTP (`web`) process; the Socket Mode `Procfile` declares a `worker` process instead.

## Related

- [Getting started](./getting-started.md)
