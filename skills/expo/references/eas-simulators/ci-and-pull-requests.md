---
source: https://docs.expo.dev/eas/simulators/how-to/run-in-ci/
---

# Run in CI and review pull requests

A CI job needs no macOS. Authenticate with `EXPO_TOKEN` (Expo Workflows provides it; elsewhere use a robot user with the Runner role), and always stop the session.

## Signature / Usage

```sh
npx --yes eas-cli@latest simulator:availability --json | jq -e '.available'
npx --yes eas-cli@latest simulator:start --platform ios --type agent-device \
    --build-fingerprint <fingerprint-hash> \
    --name "PR 1234 smoke test" --tag ci --tag pr-1234 \
    --max-duration-minutes 30 --non-interactive
npx --yes eas-cli@latest simulator:exec npx agent-device@latest open com.example.app --platform ios
npx --yes eas-cli@latest simulator:exec npx agent-device@latest screenshot ./artifacts/home.png
```

Cleanup step that runs even when an earlier step fails:

```sh
npx --yes eas-cli@latest simulator:stop
```

A create session link in a pull request starts a session for the reviewer:

```text
https://expo.dev/accounts/acme/projects/my-app/simulator-sessions/create?buildId=BUILD_UUID&name=PR%201234%20review
```

## Notes

- `simulator:availability` exits 0 even without access, so check `available` (the example uses `jq -e`).
- A finished CI job does not stop the session; set `--max-duration-minutes`. Do not print or upload `.env.eas-simulator` or `--json` output.
- Each click on a create session link starts a new session; reviewers need an account with access to the project and should stop it from its page.
- Maestro, Appium, and `@e2e-dev/eas` are covered in the other-tools page. Pin `eas-cli` and `agent-device` versions in CI instead of `@latest`.
- Source: https://docs.expo.dev/eas/simulators/how-to/run-in-ci/ (docs/pages/eas/simulators/how-to/run-in-ci.mdx at main commit 6c77f16, retrieved 2026-12-23).
- Source: https://docs.expo.dev/eas/simulators/how-to/review-a-pull-request/ (docs/pages/eas/simulators/how-to/review-a-pull-request.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Share and embed](./share-and-embed.md)
- [Other frameworks and tools](./works-with-other-tools.md)
