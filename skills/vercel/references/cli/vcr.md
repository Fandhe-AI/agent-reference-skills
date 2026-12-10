# vercel vcr

Entry point for managing Vercel Container Registry (VCR) from the CLI: list, inspect, create, and delete repositories, browse tags, and manage images.

## Signature / Usage

```bash
vercel vcr ls
vercel vcr login docker
vercel vcr build docker . --push
vercel vcr build docker ./app my-api:1.2.3 --push
vercel vcr add my-repository
vercel vcr image ls my-repository --untagged
vercel vcr tag inspect my-repository latest
```

## Options / Props

| Name | Description |
|------|-------------|
| `login <docker\|podman\|buildah>` | Authenticate the tool with VCR using a short-lived OIDC token |
| `build docker [dir] [repo:tag] --push` | Build the directory with Docker and, with `--push`, push it in one step (to the linked project's repository when no repo is given) |
| `push` | Publish images |
| `add <repository>` | Create a repository explicitly (repositories are also created on first push) |
| `ls` | List repositories in the linked project |
| `tag` | Browse a repository's tags; `tag inspect <repository> <tag>` inspects one |
| `image` | List, inspect, or delete images; `image ls <repository> [--untagged]` lists images, optionally only untagged ones |
| `permissions` | Manage which teams a repository is shared with |

## Notes

- Full subcommand surface is documented in the Container Registry CLI Reference (`/docs/container-registry/cli-reference`); this page is the entry-point summary
- Use Docker-compatible tooling to push/pull images, e.g. `docker push vcr.vercel.com/<team>/<project>/<repository>:latest` after `vercel vcr login docker`
- The `vercel vcr add`, `image ls --untagged` and `tag inspect` forms come from the 2026-08-20 changelog; the CLI docs page itself lists only the entry-point summary (`login`, `build`, `push`, `tag`, `image`, `permissions`)
- GitHub Actions: `vercel/vcr-action/login@v1` (changelog 2026-09-25) authenticates a workflow to `vcr.vercel.com` via GitHub OIDC without long-lived credentials (it exchanges the workflow's OIDC token for a short-lived Vercel token and revokes it when the job ends). Needs an OIDC policy on the Vercel team granting read-write access to VCR and `id-token: write` on the workflow or job; Docker is the default engine, pass `engines` for Podman or Buildah. See the GitHub Actions guide in the Container Registry docs
- `vercel vcr permissions` manages which teams a repository is shared with (see Container Registry docs, public and shared repositories); the docs page does not detail a public-repository flow, so check `vercel vcr --help`
- Release notes (vercel@68.1.0): `vercel vcr image delete` now takes an approval that names the image, `--confirm-name <ID>`, in place of `--yes`. Before it asks, it shows the image and the repository it is deleted from. Agents can no longer delete an image with `--yes`. Without `--confirm-name` they get `confirmation_required` (exit 2), with the preview in `data.effects` and the command to run once the user approves. People and scripts keep today's exit codes, JSON, and piped answers, and `--yes` still works for them with a deprecation warning until the next major.
- Release notes (vercel@67.0.0): `vercel.json` accepts `image` in `services.<name>` and `daemons.<name>` to run a prebuilt Vercel Container Registry image instead of building one. An image without a tag or digest runs `:latest`, written explicitly into the Build Output; a tag, a digest, or both are kept as written. An image service or daemon needs no root or entrypoint, cannot set build settings or functions, and runs its image even when a Dockerfile is in the same folder. `vercel dev` pulls an image service's image; when the pull fails it runs a local copy with a warning, and with no local copy it fails and asks you to run `vercel vcr login docker` when the pull is not authorized.
- Release notes (vercel@68.3.0 / 68.7.0): the `publishContainerImages` option in `vercel.json` (top-level, `services.<name>`, `schedules.<name>`, and `builds[].config`) pushes Dockerfile images to Vercel Container Registry when OCI layout output is enabled (68.3.0); it also pushes the container images of Next.js `route.go` handlers (68.7.0; the same release supports prebuilt VCR images on command schedules).
- After VCR prepares a `linux/amd64` image it can be used as a custom Vercel Sandbox image (changelog 2026-09-25)
- Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-10)

## Related

- [dev.md](./dev.md)
