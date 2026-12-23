# Tests

ZMK's tests build the firmware for a simulated board, feed it a scripted sequence of virtual key events, and compare the filtered log output against an expected "snapshot". If the output differs from the snapshot, the test fails. There are two suites, regular tests and BLE tests, driven by two scripts in the `app` directory.

## Signature / Usage

### Run the regular tests

Tests should be run from within the `app` directory:

```sh
cd zmk/app
```

The regular test suite is run via the `west test` command:

```sh
# Runs all regular tests
west test
# Runs a particular regular test
west test tests/toggle-layer/normal
# Runs all tests for a particular test set
west test tests/toggle-layer
```

### Set up BabbleSim (BLE tests)

BabbleSim is fetched via west as an optional module group, then built locally. West checks it out into `tools/bsim` inside the west workspace (the zmk root if you followed the [local setup](./setup.md) instructions). Run `make` from the root of the west workspace (use `west topdir` if uncertain).

```sh
west update --group-filter +babblesim

# From the root of your West workspace - use west topdir if uncertain
make -C tools/bsim everything
```

Point the test runner at it with two environment variables; both should be absolute paths.

```sh
export BSIM_OUT_PATH=/absolute/path/to/tools/bsim
export BSIM_COMPONENTS_PATH=/absolute/path/to/tools/bsim/components
```

### Run the BLE tests

Run `./run-ble-test.sh` from the `app` directory:

```sh
# A single test case
./run-ble-test.sh tests/ble/split/basic

# All BLE tests
./run-ble-test.sh all
```

### Mock key events

Mock key presses are defined on the `kscan` node using the `ZMK_MOCK_PRESS(row, col, msec)` and `ZMK_MOCK_RELEASE(row, col, msec)` macros from `dt-bindings/zmk/kscan_mock.h`, where `msec` is a delay that is scheduled after that event fires.

```dts
&kscan {
    events =
        <ZMK_MOCK_PRESS(0,0,10)
        ZMK_MOCK_RELEASE(0,0,10)>;
};
```

### Generate snapshots

Instead of editing a snapshot file by hand, the test scripts can generate it. For a regular test:

```sh
ZMK_TESTS_AUTO_ACCEPT=1 ./run-test.sh tests/none/normal
```

For a BLE test:

```sh
ZMK_TESTS_AUTO_ACCEPT=1 ./run-ble-test.sh tests/ble/split/basic
```

## Options / Props

### Test suites

| Suite | Runner script | Target board | Typical contents |
| --- | --- | --- | --- |
| Regular tests | `run-test.sh` (via `west test`) | `native_sim//zmk_test_mock` | behaviors, layers, keymaps |
| BLE tests with [BabbleSim](https://babblesim.github.io/) | `run-ble-test.sh` | `nrf52_bsim//zmk_test_mock` | profiles/bonding, split keyboards |

### Regular test case files

Any folder under `app/tests` containing a `native_sim.keymap` file is picked up as a test case.

| File | Purpose |
| --- | --- |
| `native_sim.keymap` | The devicetree keymap for the test. Usually includes a shared `behavior_keymap.dtsi` from the test set directory and adds a list of mock key events. |
| `events.patterns` | A [sed](https://www.gnu.org/software/sed/manual/sed.html) script that extracts the relevant lines from the test run's log output. |
| `keycode_events.snapshot` | The expected filtered log output. |
| `native_sim.conf` | (Optional) Extra Kconfig fragments for the test. |
| `extra-cmake-args` | (Optional) Extra CMake arguments, one per line, passed to `west build`. |
| `pending` | (Optional) Marks the test as "pending"; a mismatching snapshot is reported as `PENDING` instead of `FAILED`. |

### BLE test case files

| File | Purpose |
| --- | --- |
| `nrf52_bsim.keymap` | The devicetree keymap for the (primary) ZMK device under test, including mock key events. |
| `nrf52_bsim.conf` | (Optional) Extra Kconfig fragments for the test, e.g. `CONFIG_ZMK_SPLIT=y`. |
| `peripheral*.overlay` | (Optional) Devicetree overlays describing additional split peripherals. If present, the main device is built as the split central (`CONFIG_ZMK_SPLIT_ROLE_CENTRAL=y`) and one image is built per overlay. |
| `siblings.txt` | One line per additional simulated device. Each line is a command executed inside `$BSIM_OUT_PATH/bin`, e.g. `./ble_test_central.exe -d=2 -disconnect_and_reconnect`. The `-d=<n>` argument assigns the BabbleSim device number. |
| `events.patterns` | An extended-regex sed script that extracts the relevant lines from the simulation's log output. |
| `snapshot.log` | The expected filtered log output. |
| `pending` | (Optional) Marks the test as "pending"; a mismatching snapshot is reported as `PENDING` instead of `FAILED`. |

### BLE test directories

BLE tests live under `app/tests/ble`.

| Directory | Contents |
| --- | --- |
| `central/` | The BLE central test application. A helper used by the other tests, not a test itself. |
| `profiles/` | Profile/bond management (`&bt` behaviors, profile selection, reconnects, etc.) |
| `security/` | Pairing/security behavior. |
| `split/` | Split keyboard behavior (central/peripheral communication, multiple peripherals, HID indicators, ...). |

### BLE central options

The simulated BLE host (`tests/ble/central`) scans, connects, pairs, and subscribes to the ZMK device's HID reports, logging what it observes. It can be steered with command line options in `siblings.txt`, including those below. The full list is defined in `app/tests/ble/central/src/main.c`.

| Option |
| --- |
| `-disconnect_and_reconnect` |
| `-halt_after_bonding` |
| `-clear_bond_on_disconnect` |
| `-skip_set_security_on_connect` |
| `-read_hid_report_on_connect` |
| `-subscribe_to_pointer_report` |
| `-skip_discovery_on_connect` |
| `-read_directly_on_discovery` |
| `-write_hid_indicators_on_discovery` |
| `-wait_on_start=<ms>` |

## Notes

- Running the regular tests requires native posix support; see [Native POSIX Board Target](./posix-board.md).
- Build failures and log mismatches are reported as `FAILED`; otherwise the test `PASS`es. Some tests may be reported as `PENDING`: these fail, but the failure is currently accepted.
- For the regular tests, results of a full run are collected in `app/build/tests/pass-fail.log`, and per-test artifacts (including `build.log`, `keycode_events_full.log`, and `keycode_events.log`) are kept in `app/build/tests/<testcase>/`.
- In the [ZMK devcontainer](./setup-container.md), `.bashrc` sets `BSIM_OUT_PATH` and `BSIM_COMPONENTS_PATH` automatically once `tools/bsim` exists.
- On the first run of the BLE tests (and whenever `tests/ble/central` changes), the runner builds the central test app and copies the resulting executables into `$BSIM_OUT_PATH/bin`.
- If a snapshot is generated automatically, read it carefully to validate that the test is working as expected.

### Writing a new test or test set

Copying and modifying an existing one is the recommended way.

1. Copy the test set that most closely resembles the tests you will be creating.
2. Rename the newly created test set to the behavior you're testing e.g, toggle-layer
3. Modify `behavior_keymap.dtsi` to create a keymap using the behavior and related behaviors
4. Modify `test_case/native_sim.keymap` for a simulated use case
5. Modify `test_case/events.patterns` to collect relevant logs to the test (see the [sed manual](https://www.gnu.org/software/sed/manual/sed.html) and [tutorial](https://www.digitalocean.com/community/tutorials/the-basics-of-using-the-sed-stream-editor-to-manipulate-text-in-linux))
6. Modify `test_case/keycode_events.snapshot` to include the expected output
7. Rename the `test_case` folder to describe the test.
8. Repeat steps 4 to 7 for every test case

For BLE tests, follow the same process but name the keymap `nrf52_bsim.keymap`, store the expected output in `snapshot.log`, and add a `siblings.txt` file. When creating a split BLE test, add a `peripheral*.overlay` file per peripheral describing its (mocked) key events, and reference the resulting peripheral executables from `siblings.txt`.

### Version differences and source

- In the v0.3.0 release, `run-test.sh` looks for `native_posix_64.keymap` and builds for the `native_posix_64` board.
- Source: https://github.com/zmkfirmware/zmk/blob/v0.3.0/app/run-test.sh (tag v0.3.0, fetched 2026-12-23).
- Source: https://zmk.dev/docs/development/local-toolchain/tests (zmkfirmware/zmk `main`, pinned commit 603bc3c75759ae59ead26d7e772f91157833a2e8, committed 2026-12-06, fetched 2026-12-23; not tied to a release tag, latest release v0.3.0).

## Related

- [Native POSIX Board Target](./posix-board.md)
- [IDE Integration](./ide-integration.md)
- [Build and Flash](./build-flash.md)
- [New Behavior](../development/new-behavior.md)
