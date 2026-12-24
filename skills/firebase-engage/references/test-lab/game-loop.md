---
source: https://firebase.google.com/docs/test-lab/game-loop
---

# Game Loop tests

Run a scripted play-through of a game, one or more numbered loops, on iOS devices.

## Signature / Usage

Run loops 1, 4, 6, 7, and 8 on an iPhone 8 Plus.

Adapted (not in the official docs): line continuations are added, and `--device-model`, which the gcloud reference does not list, is replaced by `--device`.

```bash
gcloud beta firebase test ios run \
  --type game-loop --app path/to/my/App.ipa --scenario-numbers 1,4,6-8 \
  --device model=iphone8plus
```

Run the app locally in a simulator:

```bash
xcrun simctl openurl SIMULATOR_UDID firebase-game-loop://
```

Run one loop locally.

Adapted (not in the official docs): the URL is quoted, because zsh treats `?` as a pattern and stops with "no matches found".

```bash
xcrun simctl openurl SIMULATOR_UDID "firebase-game-loop://?scenario=1"
```

## Options / Props

| Flag | Meaning |
| --- | --- |
| `--type` | `game-loop`; the default is `xctest` |
| `--app` | Required: IPA file, local or `gs://` |
| `--scenario-numbers` | Loops, such as `1-3,5`; default `1` |
| `--device` | `model=…,version=…,locale=…,orientation=…`; repeat it for more devices |
| `--timeout` | Seconds, or a value such as `5m` or `1h` |

| URL scheme | Purpose |
| --- | --- |
| `firebase-game-loop` | Register it in the app; Test Lab starts the app with `scenario=<number>` |
| `firebase-game-loop-complete` | The app opens it to end the current loop early |

## Notes

- Without `firebase-game-loop-complete://` the test runs until the timeout of five minutes, even if all loops are done.
- Write custom results to `Documents/GameLoopResults`. Test Lab uploads all files of this directory. The page also spells it `GameLoopsResults` once; the code uses `GameLoopResults`. Use one file per loop.
- `booted` can replace the UDID if only one simulator runs.
- Test Lab signs the IPA again with its own provisioning profile.
- The iOS command is beta. For Android see [the Android guide](https://firebase.google.com/docs/test-lab/android/game-loop).
- The preview of the Developer Device Platform supports only instrumentation tests and XCTest, so there is no direct replacement for this test type yet. See [Migrate](./migrate.md).
- The Swift and Objective-C examples are not copied. Flags were compared with the gcloud reference; the commands were not run.
- Source: https://firebase.google.com/docs/test-lab/game-loop (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Overview](./overview.md)
- [Troubleshooting](./troubleshooting.md)
