---
source: https://docs.cloud.google.com/migrate/containers/docs/services-config
---

# Using services-config.yaml

When you use the simplified Linux service manager to perform a migration, Migrate to Containers creates a new artifact file, `services-config.yaml`, that controls application initialization on a deployed container. After you migrate the container you can edit the file to remove applications, add applications, or edit the initialization properties of an application.

## Signature / Usage

### Example services-config.yaml

```yaml
version: v1beta1
env:
  - name: KEY1
    value: VALUE1
  - name: KEY2
    value: VALUE2
applications:
    - name: nginx
      type: forking
      envfile: /path/to/file.txt
      env:
        - name: KEY3
          value: VALUE3
      start:
      - cmd: /usr/sbin/nginx -g 'daemon on; master_process on;'
      pidfile: /run/nginx.pid
    - name: ssh@
      type: simple
      start:
      - cmd: /usr/sbin/sshd -i $SSHD_OPTS
        ignore_errors: true
      runtime_directories:
        mode: "0755"
        paths:
          - /run/sshd
        preserve: true
    - name: suitecrm
      type: exec
      start:
      - cmd: /etc/init.d/suitecrm start
      status:
        cmd: /etc/init.d/suitecrm status
    - name: phpsessionclean
      type: oneshot
      start:
        - cmd: /usr/lib/php/sessionclean
      timers:
        - name: phpsessionclean.timer
          on_calendar:
            - cron: 09,39 * * * *
    - name: mariadb
      type: notify
      prestart:
        - cmd: /usr/bin/install -m 755 -o mysql -g root -d /var/run/mysqld
        - cmd: /bin/sh -c "systemctl unset-environment _WSREP_START_POSITION"
        - cmd: /bin/sh -c "[ ! -e /usr/bin/galera_recovery ] && VAR= || VAR=`cd /usr/bin/..; /usr/bin/galera_recovery`; [ $? -eq 0 ] && systemctl set-environment _WSREP_START_POSITION=$VAR || exit 1"
      start:
      - cmd: /usr/sbin/mysqld $MYSQLD_OPTS $_WSREP_NEW_CLUSTER $_WSREP_START_POSITION
      poststart:
        - cmd: /bin/sh -c "systemctl unset-environment _WSREP_START_POSITION"
        - cmd: /etc/mysql/debian-start
      user: mysql
      group: mysql
```

### Application-level environment file

Use `envfile` to point at a text file with lines in this form:

```text
# Comments allowed
KEY=VALUE
```

### Command form

The `prestart`, `start`, `poststart` and `status` commands have this form:

```yaml
  command-type:
    cmd: command
    shell: /bin/sh
    ignore_errors: false
    ignore_environment_variables: false
```

### Timers

Adapted (not in the official docs): `Applications:` is written `applications:`, the key the rest of the file uses.

```yaml
version: v1beta1
env: []
applications:
- name: service_name
  type: service_type
  start:
    - cmd: service_exec_command
  timers:
    - name: timer_name
      on_calendar:
        - cron: realtime_time
      on_startup:
        - duration: monotonic_time
      on_service_start:
        - duration: monotonic_time
      on_service_stop:
        - duration: monotonic_time
```

`cron` takes the cron format, for example:

Adapted (not in the official docs): `@daily` is quoted; a YAML plain scalar cannot start with `@`.

```text
cron: 0 0 * * *
cron: "@daily"
```

`duration` takes the duration format, for example:

```text
duration: 30m
duration: 1sec
```

### Add a service

Open the file, go to the `applications` attribute and add the service starting with the `name` field, with the mandatory `name`, `type` and `start` fields:

```text
version: v1beta1
env:
 - name: KEY1
 ...
applications:
- name:
  type:
  start:
    - cmd:
  ...
```

To remove a service, delete its entry starting with the `name` field and save the file. The source shows before / after fragments of the same layout.

## Options / Props

### Top-level and application keys

| Key | Description |
|---|---|
| `env` | Environment variables at the global level or the application level, each a `name`/`value` pair. If the same variable is set at both levels, the application level takes precedence. Names can contain ASCII letters, digits, and the underscore character, and cannot start with a digit. |
| `envfile` (application) | Path to a text file of `KEY=VALUE` lines. A definition that duplicates one specified by `env` loses to the one in `env`. |
| `applications` | List of applications to start when you deploy the container, with their initialization properties. |
| `name` | Name of the application. |
| `type` | Type of the application (see the next table). |
| `prestart`, `start`, `poststart`, `status` | Commands for the service. Migrate to Containers runs `prestart` (if any), then `start`, then `poststart` (if any). If a command fails and `ignore_errors` is not set, the service is stopped and an error message appears in the service's status. |
| `pidfile` | Pid file with the process ID of the service, used to check whether the process is still running. |
| `chdir` | Working directory of the started process. |
| `user` | User name under which the new process is started. |
| `group` | Group name under which the new process is started. |
| `timers` | Timers of the application; the application is activated whenever any of the specified timers elapse. |

### Application types

| `type` | Description |
|---|---|
| `forking` | Run the file specified by `start` without forking. The service executable is expected to fork. Setting `pidfile` is recommended. |
| `exec` | Fork to run the service. The service is considered started after `exec` has been called on the executable. |
| `simple` | Same as `exec`. A `simple` service behaves differently from the `systemd` definition because it waits for both `fork` and `exec` instead of for `fork`. |
| `notify` | Same as `exec` except that for `systemd` the `NOTIFY_SOCKET` environment variable is not set so `sd_notify systemd` calls do not work. The enhanced runtime overview says instead that notify sockets are supported for `sd_notify()` `READY=1` messages only (see Notes); do not rely on `sd_notify` for readiness. |
| `oneshot` | The service is considered started after `exec` is called on the executable. The status is `error` if the service exits with an error code not equal to 0. |

### Command fields

| Field | Description |
|---|---|
| `command-type` | `prestart`, `start`, `poststart`, or `status`. For `start`, you can have a single command unless the `type` is `oneshot`. If `type=forking` or `type=oneshot`, the `poststart` commands run after the `start` command forks; otherwise immediately after executing `start`. |
| `cmd` | Command to run. Not everything supported by `/bin/sh` is supported; only basic environment substitution is supported. |
| `shell` (optional) | Default `/bin/sh`; can be set to `/bin/bash`. |
| `ignore_errors` (optional) | If `true`, an exit code normally considered a failure is recorded, but the command is considered to have succeeded. Default `false`. Migrate to Containers sets it to `true` for any `systemd` executable with the "-" prefix. |
| `ignore_environment_variables` (optional) | If `true`, environment variable substitution is not applied. Default `false`. Migrate to Containers sets it to `true` for any `systemd` executable with the ":" prefix. |

### Timer fields

| Field | Description |
|---|---|
| `name` | Name of the timer. |
| `on_calendar` | List of calendar events; `cron` is a time in cron format. |
| `on_startup` | List of durations relative to when you deploy your container. |
| `on_service_start` | List of durations relative to when the application's status changes to active. |
| `on_service_stop` | List of durations relative to when the application's status changes to inactive. |

### Directory properties

| Property | Description |
|---|---|
| `runtime_directories` | `paths` to directories created in `/run/` before starting the service. |
| `state_directories` | `paths` to directories created in `/var/lib/`. |
| `cache_directories` | `paths` to directories created in `/var/cache/`. |
| `logs_directories` | `paths` to directories created in `/var/log/`. |
| `configuration_directories` | `paths` to directories created in `/etc/`. |
| `mode` | File mode of each directory property. The default is 0755. |
| `preserve` | If `false` the directory is cleaned up when the service is stopped. The default is `true`. |

## Notes

- `services-config.yaml` is only created when you perform a new migration using Migrate to Containers version 1.15.0; it is not created when you convert an existing migration from a previous version to 1.15.0.
- Source inconsistency: the page title and intro say `services-config.yaml`, while the "Add or remove a service" section says "`services.yaml` file" and "the `services.yaml` definition above"; both are the same file in context.
- Indentation and spacing in `.yaml` documents can cause warnings and errors.
- Corrected from the official docs: the timers fragment writes `Applications:`, while the file structure and the "Add a service" section use `applications` ("go to the `applications` attribute"); YAML keys are case-sensitive, so the fragment uses `applications:`.
- Corrected from the official docs: the source writes `cron: @daily`. `@` is a reserved indicator that cannot start a YAML plain scalar (PyYAML 6 `safe_load` fails with "while scanning for the next token"), so the value is quoted.
- Source inconsistency: the services-config page (https://docs.cloud.google.com/migrate/containers/docs/services-config) says "`notify`: Same as `exec` except that for `systemd` the `NOTIFY_SOCKET` environment variable is not set so `sd_notify systemd` calls do not work.", while the enhanced runtime overview (https://docs.cloud.google.com/migrate/containers/docs/autopilot-overview) says "Notify sockets are supported for `sd_notify()` for `READY=1` messages only." and "If needed, you can provide other readiness checks. For example, HTTP check or other types of check." Do not rely on `sd_notify` for the readiness of a `notify` service; use another readiness check.
- Distance line: `gcp-gke` holds GKE; `gcp-run` holds Cloud Run, where the simplified Linux service manager is used.
- Source: https://docs.cloud.google.com/migrate/containers/docs/services-config (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [convert-runtime.md](./convert-runtime.md)
- [deploy-autopilot.md](./deploy-autopilot.md)
- [deploy-run.md](./deploy-run.md)
