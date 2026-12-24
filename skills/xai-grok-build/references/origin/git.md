---
source: https://docs.grok.com/build/agents-window/origin/git
---

# Clone, push & pull

Origin works with standard git over HTTPS or SSH. On mirrored repos, `origin push local` writes Origin-only `origin/*` branches.

## Signature / Usage

HTTPS clone URL and example:

```text
https://origin.cursor.com/{owner}/{repo}.git
```

```bash
git clone https://origin.cursor.com/acme/checkout.git
```

SSH clone URL and example:

```text
git@origin.cursor.com:{owner}/{repo}.git
```

```bash
git clone git@origin.cursor.com:acme/checkout.git
```

SSH authenticates with a public key registered on your Origin account:

```bash
origin ssh-key add ~/.ssh/id_ed25519.pub -t work-laptop
```

Authenticate for HTTPS:

```bash
origin auth login
```

Add a remote to an existing repo:

```bash
git remote add origin https://origin.cursor.com/{owner}/{repo}.git
git push -u origin main
```

Keep GitHub and Origin in parallel while you evaluate:

```bash
git remote set-url --add --push origin https://github.com/acme/checkout.git
git remote set-url --add --push origin https://origin.cursor.com/acme/checkout.git
```

Pull latest:

```bash
git pull origin main
```

### SSH host key fingerprints

Origin serves one host key, ED25519. Check the fingerprint in the first-connection prompt against these before answering `yes`:

- `SHA256:EgIVKsf8fXGd7oj12nE0juHrGGPU8QLVfpGM3ymunGM` (ED25519)
- `MD5:15:84:8d:05:5f:4f:cd:3b:37:19:3b:19:c5:02:30:6f` (ED25519)

If the prompt shows a fingerprint not listed here, answer `no`. To skip the prompt, add Origin's public host key to `~/.ssh/known_hosts` (the same line works in a CI runner's `known_hosts`):

```text
origin.cursor.com ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIFaMKo6HCtmngBwlSH2ATs8+A6eTr+cCON5RKZX/3/MO
```

Origin also publishes its host key in `known_hosts` format at `https://origin.cursor.com/.well-known/ssh-known-hosts`. To have OpenSSH fetch it on each connection, add this to `~/.ssh/config`:

```text
Host origin.cursor.com
    CheckHostIP no
    KnownHostsCommand /usr/bin/curl -fsS https://origin.cursor.com/.well-known/ssh-known-hosts
```

### Forge-local branches on mirrored repos

On a mirrored repo, `origin/*` branches are your workspace on the Origin copy. They never sync from GitHub and never sync to GitHub. `origin push local`:

1. Confirms the checkout's `origin` remote is an inbound-mirrored Origin repo
2. Creates or updates a git remote named `origin-local` at `https://origin.cursor.com/{owner}/{repo}.git/local`
3. Scopes that remote's fetch and push refspecs to `refs/heads/origin/*`
4. Pushes every local `origin/*` branch to `/local`

```bash
git branch origin/my-state HEAD
origin push local
```

After the first run, `git remote -v` includes:

```text
origin-local    https://origin.cursor.com/{owner}/{repo}.git/local (fetch)
origin-local    https://origin.cursor.com/{owner}/{repo}.git/local (push)
```

`origin push local --dry-run` prints the push without sending it. `--remote <name>` picks a different remote name. Do not pass `--remote origin` or `--remote github`.

## Notes

- On a repo mirrored from GitHub, `git push` to the Origin clone URL goes to GitHub (the source of truth); Origin updates after GitHub accepts it. This includes `git push origin origin/my-state`, which sends the branch to GitHub. When GitHub is unavailable, `/local` is the supported write path; Git LFS batch does not fail over.
- Inbound mirrors accept only `origin/<name>` refs at `/local`; on repos created directly on Origin, push any branch to `origin`.
- Origin does not rename `origin/` branches: `origin/my-state` is stored as `refs/heads/origin/my-state`. `git fetch origin-local` tracks them as `origin-local/origin/<name>`.
- A branch named exactly `origin` is reserved and is not pushable to `/local`. Only `origin/<name>` refs are accepted at `/local`; inbound sync skips `origin` and `origin/*` from GitHub.
- `/local` exists only on inbound mirrors and is enabled per repository. If git reports the repository as not found, the endpoint is not enabled for that repo yet.
- Git also uses `origin/` for remote-tracking refs; create the local branch with an explicit name (`git branch origin/my-state HEAD` or `git switch -c origin/my-state`).
- Troubleshooting: for HTTPS failures confirm `origin auth login`; for SSH confirm the key with `origin ssh-key list`; if `command not found: origin`, add `~/.local/bin` to `PATH`.
- A `REMOTE HOST IDENTIFICATION HAS CHANGED` warning with no announced rotation means the connection is not reaching Origin; stop and don't update `known_hosts`.
- Source: https://docs.grok.com/build/agents-window/origin/git (retrieved 2026-12-24)

## Related

- [Install the CLI](./cli-install.md)
- [Mirror a GitHub repository](./mirror-github.md)
- [Commands](./cli-commands.md)
