---
source:
  - https://docs.slack.dev/tools/slack-cli/guides/setting-up-ci-cd-with-the-slack-cli
  - https://docs.slack.dev/tools/slack-cli/guides/deploying-the-slack-cli-with-github-actions
---

# CI/CD with the Slack CLI

Test on every push and deploy with a service token.

## Signature / Usage

1. Create the app (`slack create`) and run `slack deploy` once by hand, creating any link trigger.
2. Run `slack auth token` in the project root; the result starts with `xoxp-` and is tied to one workspace and organization.
3. Store it as a repository secret, for example `SLACK_SERVICE_TOKEN`.
4. Install the CLI in the job (for GitHub Actions see [CLI commands](../github-action/cli-commands.md)) and deploy:

Adapted (not in the official docs): the token variable is quoted in the `run` line.

```yml
env:
  SLACK_SERVICE_TOKEN: ${{ secrets.SLACK_SERVICE_TOKEN }}
run: |
  cd gh-actions-demo/
  slack deploy -s --token "$SLACK_SERVICE_TOKEN"
```

CI checks for a Deno app:

```yaml
- name: Verify formatting
  run: deno fmt --check

- name: Run linter
  run: deno lint

- name: Run tests
  run: deno task test

- name: Run type check
  run: deno check *.ts && deno check **/*.ts
```

## Notes

- Set `SLACK_SKIP_UPDATE=1` or pass `--skip-update` so the CLI does not check versions on every run.
- Allow the runner network to reach the [hosts used by CLI apps](https://docs.slack.dev/faq).
- A `.github` folder is not included when you clone a sample app; create it yourself.
- The CD example in the source runs on tags matching `*.*.*` and passes `--workspace`, which is not among the documented flags (`-w, --team` is).
- The deploy tutorial's install step refers to a `cache-slack` step that the workflow does not define.
- Corrected from the official docs: the deploy tutorial leaves `$SLACK_SERVICE_TOKEN` unquoted; a variable holding a credential is quoted so the shell passes it as one argument.
- Not from the official page: A token passed as an argument can show up in process listings and logs; `--token -` reads it from standard input instead ([global flags](./overview.md)).

## Related

- [Authorization and service tokens](./authorization.md)
- [platform](./platform.md)
