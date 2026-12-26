# Submitting to the Plugin Catalog

The plugin catalog is a human-reviewed directory of Hermes plugins; users install a catalog plugin by name at the exact commit a maintainer read. Canonical admission rules live in `plugin-catalog/README.md` in the `NousResearch/hermes-agent` repository.

## Signature / Usage

```bash
hermes plugins validate /path/to/your-plugin --install-deps
```

Open a PR adding **one** file, `plugin-catalog/<name>.yaml`, to `NousResearch/hermes-agent`. Pin `sha` to a full 40-character commit and quote `version`.

## Options / Props

Before you submit:

| Requirement | Detail |
|-------------|--------|
| Public repository | `repo` is an `https://` URL anyone can clone (GitHub or GitLab) |
| Loadable plugin at the pinned commit | `plugin.yaml` plus an entrypoint: `__init__.py`, `desktop/plugin.js`, `plugin.json` or `dashboard/manifest.json`; monorepo: set `subdir` |
| Public surfaces only | hooks, middleware, `ctx.register_*`, provider plugins, Desktop plugin SDK; never patch Hermes code or Desktop markup |
| Local validation passes | checks manifest / `requires_hermes`, loading, declared `capabilities`, `config_schema`, `requires_env`, Python dependencies, install security scan, `desktop surface`, `no core override` |

Admission rules (summary of rules 1-18; rules 19-21 are in Notes):

| # | Rule |
|---|------|
| 1 | Human-merged gate: entries only via a maintainer-merged PR |
| 2 | Exact 40-character SHA pins (branches, tags, short SHAs rejected) |
| 3 | No self-updating code (updates only via SHA-bump PR + `hermes plugins update <name>`) |
| 4 | SHA bumps are new PRs, re-reviewed over the commit range |
| 5 | Owner or major-contributor submissions, or maintainer-curated sweeps |
| 6 | Declared `capabilities` must match what is registered at the pinned commit |
| 7 | Install scanner runs at admission (`dangerous` fails; `caution` warns) |
| 8 | Desktop plugins stay inside the SDK surface (no prototype patching of renderer or browser objects (checked by hand, not by the lint), `eval`, foreign `import()`, script injection, DOM reaching; `hermes plugins validate` also warns on raw `window.hermesDesktop` bridge calls and on the app's markup selected any other way) |
| 9 | No runtime overrides of Hermes core (`hermes plugins validate` also warns on each call to a private method of a core object the plugin is handed, e.g. `db._execute_write(...)`) |
| 10 | Dependency security policy is the plugin's (bounds, oldest compatible floor) |
| 11 | Credentials come through Hermes (`agent.secret_scope.get_secret`, `credentialed_provider_request`), never from files; a third-party OAuth client is declared under `oauth:` in `plugin.yaml` (`https` only `authorize_url` / `token_url` / `hosts`), signed in with `hermes auth add <plugin>:<id>` |
| 12 | Approvals and unattended runs respected (no auto-approve, no hanging under cron/gateway) |
| 13 | Risky behaviour disclosed in PR description and README; telemetry opt-in |
| 14 | Compatibility metadata truthful (`requires_hermes` is a SemVer floor such as `">=0.21.5"`, never CalVer, never newer than current release; the catalog entry's `requires_hermes` is enforced on install by catalog name and on `hermes plugins update`; declare the same floor in `plugin.yaml` too; a portable `plugin.json` package has no such field, so the catalog entry is its only floor) |
| 15 | No skins or forks of bundled plugins |
| 16 | One listing per plugin lineage (forks only if materially different; name origin as `Derived from <entry>`) |
| 17 | No unscannable executable payloads (compiled binaries, `.pyc`, opaque archives); native components need public GitHub Actions build with `actions/attest-build-provenance` |
| 18 | Password managers come from their vendor: a plugin registering a `browser_vault` login backend (`ctx.register_login_backend`) is listed only at `tier: verified` (submitted by the vendor from its own repository) or `tier: official`; community-tier, fork and third-party listings are declined. Hermes enforces it at load: only a bundled plugin or a catalog install at `verified` / `official` tier at the reviewed pin is accepted; local-directory, Git URL, `--ref`, `--allow-removed`, project and pip installs are refused |

## Notes

- Rules 3 and 9 problems are declines, not bug-fix requests: the design must change.
- Wait for the catalog CI job (clones the repo at the pinned commit and runs `hermes plugins validate`) before review.
- Updating an entry: new PR bumping `sha`, bump `version` in the same PR, re-pin `image` / `screenshots` URLs embedding the old sha. `hermes plugins list --json` reports `update_available`.
- Delisting deletes the entry file (existing installs keep the plugin); removal adds it to `plugin-catalog/removed.yaml` (blocklist for security/policy incidents; installers refuse it).
- If a needed hook is missing, open an issue on `NousResearch/hermes-agent` rather than patching.
- The plugin page is at `/marketplace/<name>` (https://hermesagent.com/marketplace), built from the same catalog file; the README at the pinned commit renders there and `screenshots:` fills the gallery.
- Self-updater rule: downloading a separate third-party tool pinned by checksum is not a self-updater; a maintainer allows such a file by repo, pinned sha and file hash in `scripts/ci/catalog_self_updater_allowlist.json`.
- Maintainer-only `reviewed_scan_findings`: when a maintainer reads a scan finding at the pin and judges it harmless (e.g. a vendor key sent to that vendor's own API), they record one item per `pattern_id` and `file` with the exact 1-based `lines` and a one-line `reason`. Only a finding matching `pattern_id`, `file` and one of those lines leaves the verdict, and only in catalog CI for the entry and in installs/updates from the catalog at the entry's `sha` (each is still printed as "reviewed by catalog maintainers"); the same code installed from a URL, local path or another commit is judged on every finding. Authors do not add the field; a PR that changes an entry carrying it beyond display-only keys needs the same named approval as a trusted tier. A listed line where the finding no longer occurs is a CI warning.
- `hermes plugins validate --install-deps` is what CI runs, on the PR's own Hermes; for an entry whose `requires_hermes` excludes that Hermes (such as a cap below it), only the capability probe that imports the plugin may fail there, and every other check still has to pass.
- Additional rules (19, 20; full wording on the official page): 19. no plugins built to reach infringing content (piracy aggregators, unofficial mirrors, cracked-release indexes; general-purpose browsers, downloaders and media players are fine unless they ship those sources built in or point users at them); 20. no coin or token promotion (a plugin built around one coin, token or NFT collection that is not a broadly adopted asset, or used to promote its maker's own token; stablecoins, payments such as x402, multi-coin wallets, exchanges, price tickers, safety checks and broadly adopted assets such as Bitcoin, Ethereum and Solana are fine).
- Dead entries are delisted automatically: if the repository is deleted or the pinned commit disappears (e.g. a force-push), a weekly check opens a PR deleting the entry. Keep the pinned commit reachable; to return, resubmit with a live repository and pin.
- `credentialed_provider_request` with `requires_auth` also covers Nous Portal sign-in (v1.0.8): Hermes attaches the token itself and redacts it from echoed responses.
- v1.1.1 (use public APIs): legacy `register(ctx)` is deprecated for new Python plugins. Import Hermes code only through `hermes_sdk`, run `hermes plugins manifest PATH` locally, commit the result and check it with `hermes plugins validate PATH --require-sdk`. For one week, until a Hermes release ships `hermes_sdk`, catalog CI only warns about a new non-SDK Python entry (`--warn-sdk-for-added`); afterwards it rejects it (`--require-sdk-for-added`). Adopting the SDK before that release: set `requires_hermes`. Existing native entries keep their compatibility path.
- v1.1.1 rule 21: an entry is `plugin-catalog/<name>.yaml` where `<name>` is exactly its `name:` field; `scripts/validate_plugin_catalog.py` fails any other file name. `removed.yaml` is not an entry, so `removed` cannot name one.
- Source: https://hermesagent.com/docs/developer-guide/plugins/catalog-submission (pinned to v1.0.3, retrieved 2026-12-13; rule 18 added since v0.22.2). The rule text above is abbreviated; the full wording is in the source page. (updated to v1.0.8, 2026-12-23; v1.0.8 -> v1.1.1 differences applied 2026-12-26)

## Related

- [Build a Hermes Plugin](./plugins.md)
- [Application declarations](./plugins-application-declarations.md)
- [Desktop Plugin SDK](./desktop-plugin-sdk.md)
