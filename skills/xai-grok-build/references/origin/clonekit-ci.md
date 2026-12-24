---
source: https://docs.grok.com/build/agents-window/origin/clonekit-ci
---

# CloneKit in CI (`origin repo clone-fast`)

`origin repo clone-fast` replaces `git clone` in CI jobs: it downloads a prebuilt clone kit (a packed snapshot of the repository) and fetches only the objects added since the kit was built.

## Signature / Usage

Buildkite `checkout` hook (token from the Buildkite Agent API, scoped to the pipeline's repository):

Adapted (not in the official docs): the request body is built with `jq -n --arg` instead of `printf`, so the repository URL is escaped as a JSON string.

```bash
#!/usr/bin/env bash
set -euo pipefail

body=$(jq -nc --arg repo_url "$BUILDKITE_REPO" '{repo_url: $repo_url}')
token=$(printf 'Authorization: Token %s\n' "$BUILDKITE_AGENT_ACCESS_TOKEN" \
  | curl -fsS -X POST -H @- \
      -H 'Content-Type: application/json' -H 'Accept: application/json' \
      --data "$body" \
      "${BUILDKITE_AGENT_ENDPOINT%/}/jobs/${BUILDKITE_JOB_ID}/cursor_origin_access_token" \
  | jq -er '.token')

# clone-fast takes owner/repo, not the clone URL.
repo=${BUILDKITE_REPO#https://origin.cursor.com/}
repo=${repo#git/}
repo=${repo%.git}

export CURSOR_AUTH_TOKEN="$token"
origin repo clone-fast "$repo" "$BUILDKITE_BUILD_CHECKOUT_PATH" --verify
origin auth setup-git
cd "$BUILDKITE_BUILD_CHECKOUT_PATH"
git fetch origin "$BUILDKITE_COMMIT"
git checkout -q "$BUILDKITE_COMMIT"
```

Origin App path (GitHub Actions and other CI): mint an installation token in the job.

```bash
origin_app_token() {
  b64url() { openssl base64 -A | tr '+/' '-_' | tr -d '='; }
  now=$(date +%s)
  header=$(printf '{"alg":"EdDSA","kid":"%s","typ":"JWT"}' "$ORIGIN_APP_ID" | b64url)
  claims=$(printf '{"iss":"%s","aud":"origin-apps","iat":%d,"exp":%d}' \
    "$ORIGIN_APP_ID" "$now" "$((now + 900))" | b64url)
  # openssl -rawin needs a seekable input; the signing input holds no secret.
  signing_input=$(mktemp)
  trap 'rm -f "$signing_input"' EXIT
  printf '%s.%s' "$header" "$claims" > "$signing_input"
  signature=$(openssl pkeyutl -sign -rawin -in "$signing_input" \
    -inkey <(printf '%s\n' "$ORIGIN_APP_PRIVATE_KEY") | b64url)
  app_jwt="$header.$claims.$signature"
  CURSOR_AUTH_TOKEN=$(printf 'Authorization: Bearer %s\n' "$app_jwt" \
    | curl -fsS -X POST -H @- -H 'Content-Type: application/json' \
        --data '{"scopes":["repository:contents:read"]}' \
        "https://api.cursor.com/v1/origin/app/installations/${ORIGIN_INSTALLATION_ID}/access_tokens" \
    | jq -er '.token')
  export CURSOR_AUTH_TOKEN
}
```

Call it immediately before the clone into an empty directory (replace `acme/widgets` and `COMMIT_SHA`):

```bash
set -euo pipefail

origin_app_token
origin repo clone-fast acme/widgets . --verify
origin auth setup-git
git fetch origin "$COMMIT_SHA"
git checkout -q "$COMMIT_SHA"
```

GitHub Actions workflow (save as `.github/workflows/ci.yml`; set `ORIGIN_REPO` to the mirror's `{owner}/{repo}` on Origin):

Adapted (not in the official docs): the official install step `curl -fsSL https://downloads.cursor.com/origin/install.sh | sh` is split into download, verify, run: the script is saved under `$RUNNER_TEMP` (so the clone destination `.` stays empty), checked against the SHA-256 of a copy you reviewed (repository variable `ORIGIN_INSTALL_SHA256`), run, and deleted; and the mirror sync request body is built with `jq -n --arg`, so a branch name with `"` or `\` stays valid JSON.

```yaml
name: ci

on:
  push:
    branches: [main]
  pull_request:

permissions: {}

jobs:
  build:
    runs-on: ubuntu-latest
    defaults:
      run:
        shell: bash
    steps:
      - name: Install the Origin CLI
        env:
          ORIGIN_INSTALL_SHA256: ${{ vars.ORIGIN_INSTALL_SHA256 }}
        run: |
          installer="$RUNNER_TEMP/origin-install.sh"
          curl -fsSL https://downloads.cursor.com/origin/install.sh -o "$installer"
          echo "$ORIGIN_INSTALL_SHA256  $installer" | sha256sum -c -
          sh "$installer"
          rm -f "$installer"
          echo "$HOME/.local/bin" >> "$GITHUB_PATH"

      - name: Clone from Origin with clone-fast
        env:
          ORIGIN_APP_ID: ${{ vars.ORIGIN_APP_ID }}
          ORIGIN_INSTALLATION_ID: ${{ vars.ORIGIN_INSTALLATION_ID }}
          ORIGIN_APP_PRIVATE_KEY: ${{ secrets.ORIGIN_APP_PRIVATE_KEY }}
          ORIGIN_REPO: acme/widgets
          BUILD_BRANCH: ${{ github.head_ref || github.ref_name }}
          BUILD_SHA: ${{ github.event.pull_request.head.sha || github.sha }}
        run: |
          set -euo pipefail

          origin_app_token() {
            b64url() { openssl base64 -A | tr '+/' '-_' | tr -d '='; }
            now=$(date +%s)
            header=$(printf '{"alg":"EdDSA","kid":"%s","typ":"JWT"}' "$ORIGIN_APP_ID" | b64url)
            claims=$(printf '{"iss":"%s","aud":"origin-apps","iat":%d,"exp":%d}' \
              "$ORIGIN_APP_ID" "$now" "$((now + 900))" | b64url)
            signing_input=$(mktemp)
            trap 'rm -f "$signing_input"' EXIT
            printf '%s.%s' "$header" "$claims" > "$signing_input"
            signature=$(openssl pkeyutl -sign -rawin -in "$signing_input" \
              -inkey <(printf '%s\n' "$ORIGIN_APP_PRIVATE_KEY") | b64url)
            app_jwt="$header.$claims.$signature"
            echo "::add-mask::$app_jwt"
            CURSOR_AUTH_TOKEN=$(printf 'Authorization: Bearer %s\n' "$app_jwt" \
              | curl -fsS -X POST -H @- -H 'Content-Type: application/json' \
                  --data '{"scopes":["repository:contents:read","repository:mirror:sync"]}' \
                  "https://api.cursor.com/v1/origin/app/installations/${ORIGIN_INSTALLATION_ID}/access_tokens" \
              | jq -er '.token')
            echo "::add-mask::$CURSOR_AUTH_TOKEN"
            export CURSOR_AUTH_TOKEN
          }

          origin_app_token

          # Origin mirrors GitHub with a delay. Wait up to about two minutes for this commit.
          body=$(jq -nc --arg ref "refs/heads/$BUILD_BRANCH" --arg sha "$BUILD_SHA" \
            '{ref: $ref, sha: $sha, wait: true}')
          printf 'Authorization: Bearer %s\n' "$CURSOR_AUTH_TOKEN" \
            | curl -fsS -X POST -H @- -H 'Content-Type: application/json' --data "$body" \
                "https://api.cursor.com/v1/origin/repos/${ORIGIN_REPO}:syncMirror" \
            | jq -e '.synced' > /dev/null \
            || { echo "Origin has not mirrored $BUILD_SHA from $BUILD_BRANCH yet" >&2; exit 1; }

          origin repo clone-fast "$ORIGIN_REPO" . --verify
          origin auth setup-git
          git fetch origin "$BUILD_SHA"
          git checkout -q "$BUILD_SHA"
```

## Options / Props

Network egress required:

| Host | Used for |
| --- | --- |
| `downloads.cursor.com` | Installing the CLI |
| `origin.cursor.com` | The kit manifest and git operations |
| `gitcdn.origin.cursor.com` | Kit downloads |
| `api.cursor.com` | Minting tokens and mirror sync requests from an Origin App |

Choose a path:

| CI system | Where the token comes from |
| --- | --- |
| Buildkite, hosted or self-hosted agents, with Origin connected as the repository provider | The Buildkite Agent API, in a `checkout` hook |
| GitHub Actions | Your Origin App, in a workflow step |
| GitLab CI, Jenkins, CircleCI, and self-hosted fleets | Your Origin App, in the job |

Flags named in the docs: `--verify` (check hashes while downloading), `--no-top-up` (checkout stays at the kit's tip), `--bare` (bare repository), `--fallback auto|never` (default `auto` falls back to plain `git clone` and prints `mode: git-clone`; `never` exits with status 1). `origin repo clone-fast --help` lists all options.

## Notes

- CloneKit is available on Enterprise plans.
- Tokens expire after at most 15 minutes and cannot be refreshed; mint one immediately before the clone. The CLI reads the token from `CURSOR_AUTH_TOKEN`. The clone ends on the default branch tip; to build a specific commit, `git fetch origin SHA` and `git checkout SHA`.
- The clone destination directory must be empty. Linux runners need glibc on x64 or arm64; Alpine and other musl images are not supported. Requires bash, git, jq, curl 7.55+ and openssl 1.1.1+ (`clone-fast` downloads with curl 7.75+; otherwise slower built-in download with a warning).
- Buildkite: you must be a Buildkite organization administrator (to connect Origin) and an Origin administrator (to install the Buildkite app); connect under **Settings** > **Repository Providers** > **Add Provider** > **Origin**. Send `$BUILDKITE_REPO` unchanged as `repo_url` (HTTP 400 otherwise). The token is read-only (`repository:contents:read`), 15 minutes. Retry on 503 using `Retry-After`.
- GitHub Actions: the workflow needs the **Sync mirrors from upstream** permission (`repository:mirror:sync`); store `ORIGIN_APP_PRIVATE_KEY` as a secret and `ORIGIN_APP_ID` / `ORIGIN_INSTALLATION_ID` as variables. On `pull_request`, build the pull request head, not the merge commit. Pull requests from forks are not mirrored. If Origin is the source of truth, delete the sync request.
- Verify first run with `--fallback never`. Success prints `mode: clone-kit`; `CO_DEBUG=1` prints diagnostics. Failures print `clone-kit-result: status=fallback phase=PHASE` or `status=failed phase=PHASE`.
- Troubleshooting: manifest 404 (`this repository has no fast-clone download`) means Origin has no clone kit for the repository, so `clone-fast` runs a plain `git clone`; 401 means expired/invalid token; 403 means the installation or Buildkite token doesn't cover the repository; `could not read Username for 'https://origin.cursor.com'` means the CLI is out of date or `CURSOR_AUTH_TOKEN` isn't exported (run `origin update`); `401 {"code":16,"message":"Issuer is not authorized"}` means `iss` is not a registered App ID or the key isn't registered. `origin auth status` `Token: valid` only means not expired. If the kit path still fails, send your Grok Build account team the job log with the `clone-kit-result` line, the repository, and `origin --version`.
- Source: https://docs.grok.com/build/agents-window/origin/clonekit-ci (retrieved 2026-12-24)
- Adapted from the official docs: in the GitHub Actions workflow the installer is downloaded to `$RUNNER_TEMP` and checked with `sha256sum -c` against `ORIGIN_INSTALL_SHA256` (the hash of a copy you reviewed; update it after reviewing a new installer) instead of being inspected with `less`, which does not review anything in a non-interactive job; a file left in the working directory would also make the clone destination `.` non-empty. The source builds the JSON bodies with `printf '{"repo_url":"%s"}'` and `printf '{"ref":"refs/heads/%s",...}'`; the examples use `jq -n --arg` so that values containing `"` or `\` (a pull request branch name can) are escaped.
- Adapted from the official docs: the piped one-line installers (`curl ... | bash` / `curl ... | sh` / `irm ... | iex`) are split into download, inspect, run so the script can be reviewed before it executes.

## Related

- [Install the CLI](./cli-install.md)
- [Build an Origin app](./build-app.md)
- [Origin API authentication](./api-authentication.md)
- [Mirror a GitHub repository](./mirror-github.md)
