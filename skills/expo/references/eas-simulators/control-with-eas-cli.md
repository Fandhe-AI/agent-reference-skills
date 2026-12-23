---
source: https://docs.expo.dev/eas/simulators/how-to/control-with-eas-cli/
---

# Control iOS with eas simulator:control

Direct actions on a running iOS session through its preview server, including `web-preview-only` and private links. Android sessions use a controller.

## Signature / Usage

```sh
eas simulator:get --id <session-id> --json
eas simulator:control --id <session-id>
eas simulator:control --id <session-id> --json
```
```sh
eas simulator:control appearance.set dark --id <session-id>
eas simulator:control hardwareKeyboard.set off --id <session-id>
eas simulator:control reduceMotion.set on --id <session-id>
eas simulator:control permissions.set grant camera com.example.app --id <session-id>
```
```sh
eas simulator:control tap 0.5 0.5 --id <session-id>
eas simulator:control type "hello@example.com" --id <session-id>
```
```sh
eas simulator:control screenshot.capture --output ./screen.png --id <session-id>
```

## Options / Props

| Action | Purpose |
| --- | --- |
| `appearance.set`, `reduceMotion.set`, `hardwareKeyboard.set`, `permissions.set` | settings and app permissions (matching `get` / `list` actions) |
| `tap`, `type`, `gesture`, `button`, `rotate`, `hinge.set` | input (coordinates 0 to 1; `gesture` takes a JSON event array) |
| `clipboard.write`, `clipboard.paste`, `location.set`, `location.clear` | clipboard and location |
| `app.install`, `app.launch`, `app.stop`, `app.openUrl`, `app.approveUrlScheme` | app lifecycle and deep links |
| `media.add`, `app.file.upload`, `app.file.list`, `app.file.read` | files (app data up to 10 MiB, `overwrite=true` to replace) |
| `screenshot.capture` | screenshot to `--output` (`display=1` / `3` on iPhone Duo) |

## Notes

- Omit the action to list the catalog; it depends on the serve-sim version in the session, so updating EAS CLI does not change it.
- `type` is ASCII only; paste Unicode through the clipboard. Keep passwords and tokens out of arguments and shell history.
- `app.launch` takes `'launchArgs=["..."]'` (all strings), `openUrl=`, and `restart=false`. Arguments are not reused from earlier launches.
- Run state-changing commands one at a time; after a timeout inspect before retrying.
- Source: https://docs.expo.dev/eas/simulators/how-to/control-with-eas-cli/ (docs/pages/eas/simulators/how-to/control-with-eas-cli.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [CLI reference](./cli.md)
- [Evidence and network](./evidence-and-network.md)
